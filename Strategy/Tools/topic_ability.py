"""C2. Hierarchical Rasch (1PL IRT) estimate of per-topic ability from the attempt log, plus a
'next topic to study' ranking by expected marks gained per hour.

Model (logit scale):  P(correct) = sigmoid(theta_topic - b_item - e_source)
  theta_g ~ N(0, 1.5^2); theta_topic ~ N(theta_g, TAU^2)                      (topics borrow strength)
  mu_class ~ N(m_class, 0.5^2) for class = marks(1/2) x type(MCQ/MSQ/NAT); b_item ~ N(mu_class, SB^2)
  e_source ~ N(0, 0.5^2) (PYQ is the reference, e = 0)
No public PYQ difficulty data exists, so item difficulties start at the class prior and update with every attempt.
Fit: MAP (L-BFGS) + Laplace posterior (analytic sparse Hessian).

Attempt log CSV (attempts_template.csv): date,topic,qid,correct,time_min,marks,qtype,source
  topic must match a 'topic' in topic_weights.csv; qid any stable id (e.g. EE2019-Q34); correct 1/0;
  marks 1/2; qtype MCQ/MSQ/NAT; source PYQ / ECIN / video / twist / mock.
Weights CSV (topic_weights.csv, built from the repo PYQ bank): topic,subject,forecast_marks,hours,target
  forecast_marks = 2016-26 within-subject topic share x guide §3.2 subject forecast for 2028;
  hours = A: hours still needed on the topic (default 3 + 2 x marks; overwrite with your own video+PYQ hours);
  target = solve-rate target (default 0.80).

Usage: py -3.13 topic_ability.py attempts.csv [--weights topic_weights.csv] [--timed]
       py -3.13 topic_ability.py --build-weights <repo>/Strategy/PYQ_Analysis/PYQ_Question_Bank_by_Topic.csv
       py -3.13 topic_ability.py            (synthetic demo + self-check)
"""
import argparse, os, sys
import numpy as np, pandas as pd
from scipy import optimize, sparse
from scipy.special import expit

HERE = os.path.dirname(os.path.abspath(__file__))
TAU, SB = 1.0, 1.0                                       # A: spread of topic abilities / item difficulties (logits)
CLASS_PRIOR = {(1, "MCQ"): -0.5, (1, "MSQ"): 0.0, (1, "NAT"): 0.0,
               (2, "MCQ"): 0.3, (2, "MSQ"): 0.7, (2, "NAT"): 0.8}   # A: 2-mark and NAT harder
EXAM_MIX = {(1, "MCQ"): .30 * .45, (1, "MSQ"): .30 * .10, (1, "NAT"): .30 * .45,
            (2, "MCQ"): .70 * .45, (2, "MSQ"): .70 * .10, (2, "NAT"): .70 * .45}  # A: marks-weighted GATE mix
TIME_LIMIT = {1: 3.0, 2: 5.0}                            # minutes (AI_Practice_Method skill 2)
UNTESTED_SOLVE = 0.30                                    # A: solve rate of a topic with no attempts yet
SUBJ_FORECAST = {"Engineering Mathematics": 13.6, "Electrical Machines": 10.4, "Signals & Systems": 10.3,
                 "Power Electronics": 9.4, "Power Systems": 9.0, "Electric Circuits": 8.4, "Analog Electronics": 7.0,
                 "Control Systems": 6.0, "Electromagnetic Fields": 4.6, "Digital Electronics": 2.6,
                 "Electrical & Electronic Measurements": 1.9, "General Aptitude": 15.0}   # guide §3.2


def build_weights(bank_csv, out=os.path.join(HERE, "topic_weights.csv")):
    d = pd.read_csv(bank_csv, encoding="utf-8-sig"); d = d[d.Year >= 2016]
    d["w"] = d.Marks / d.groupby("Year").Marks.transform("sum") * 100      # normalise each year (2016-17 had 2 sets)
    t = d.groupby(["Subject", "Topic"]).w.sum() / d.Year.nunique()
    share = t / t.groupby(level=0).transform("sum")
    w = pd.DataFrame({"subject": share.index.get_level_values(0), "topic": share.index.get_level_values(1),
                      "forecast_marks": [round(s * SUBJ_FORECAST[sub], 2) for (sub, _), s in share.items()]})
    w["hours"] = (3 + 2 * w.forecast_marks).round(1); w["target"] = 0.80
    w.sort_values("forecast_marks", ascending=False)[["topic", "subject", "forecast_marks", "hours", "target"]].to_csv(out, index=False)
    print(f"wrote {out} ({len(w)} topics, {w.forecast_marks.sum():.1f} marks)")


def fit(att, timed=False):
    a = att.copy(); a["marks"] = a.marks.astype(int); a["qtype"] = a.qtype.str.upper().str.strip()
    a["y"] = a.correct.astype(int)
    if timed: a["y"] = a.y * (a.time_min <= a.marks.map(TIME_LIMIT)).astype(int)
    topics = sorted(a.topic.unique()); items = sorted(a.qid.unique()); classes = list(CLASS_PRIOR)
    srcs = sorted(a.source.unique())
    first = a.drop_duplicates("qid").set_index("qid")
    cls_of_item = np.array([classes.index((first.marks[q], first.qtype[q])) for q in items])
    T, I, C, S = len(topics), len(items), len(classes), len(srcs)
    o_t, o_i, o_c, o_s, o_g = 0, T, T + I, T + I + C, T + I + C + S; npar = o_g + 1
    ti = a.topic.map({t: k for k, t in enumerate(topics)}).values; ii = a.qid.map({q: k for k, q in enumerate(items)}).values
    si = a.source.map({s: k for k, s in enumerate(srcs)}).values; n = len(a); y = a.y.values.astype(float)
    A = sparse.csr_matrix((np.r_[np.ones(n), -np.ones(n), -np.ones(n)],
                           (np.tile(np.arange(n), 3),np.r_[o_t + ti, o_i + ii, o_s + si])), shape=(n, npar))
    # prior as rows of D (each row a linear contrast), mean m, precision lam
    rows, cols, vals, m, lam = [], [], [], [], []
    def row(entries, mean, sd):
        r = len(m); m.append(mean); lam.append(1 / sd ** 2)
        for c, v in entries: rows.append(r); cols.append(c); vals.append(v)
    row([(o_g, 1)], 0, 1.5)
    for k in range(T): row([(o_t + k, 1), (o_g, -1)], 0, TAU)
    for k, c in enumerate(classes): row([(o_c + k, 1)], CLASS_PRIOR[c], 0.5)
    for k in range(I): row([(o_i + k, 1), (o_c + cls_of_item[k], -1)], 0, SB)
    for k, s in enumerate(srcs): row([(o_s + k, 1)], 0, 0.01 if s.upper() == "PYQ" else 0.5)
    D = sparse.csr_matrix((vals, (rows, cols)), shape=(len(m), npar)); m = np.array(m); lam = np.array(lam)

    def f(x):
        eta = A @ x; p = expit(eta); dv = D @ x - m
        nll = np.sum(np.logaddexp(0, eta) - y * eta) + 0.5 * np.sum(lam * dv ** 2)
        return nll, A.T @ (p - y) + D.T @ (lam * dv)
    x0 = np.zeros(npar); x0[o_c:o_c + C] = [CLASS_PRIOR[c] for c in classes]; x0[o_i:o_i + I] = x0[o_c + cls_of_item]
    x = optimize.minimize(f, x0, jac=True, method="L-BFGS-B").x
    p = expit(A @ x); Hm = (A.T @ sparse.diags(p * (1 - p)) @ A + D.T @ sparse.diags(lam) @ D).toarray()
    cov = np.linalg.inv(Hm)
    return dict(x=x, cov=cov, topics=topics, items=items, classes=classes, srcs=srcs, o=(o_t, o_i, o_c, o_s, o_g),
                n_att=a.groupby("topic").size().to_dict(), item_class=cls_of_item)


def topic_table(fr, weights, n=4000, seed=0):
    rng = np.random.default_rng(seed); o_t, o_i, o_c, o_s, o_g = fr["o"]; C = len(fr["classes"])
    w = weights.copy(); out = []
    for _, r in w.iterrows():
        if r.topic in fr["topics"]:
            k = fr["topics"].index(r.topic); idx = [o_t + k] + list(range(o_c, o_c + C))
            dr = rng.multivariate_normal(fr["x"][idx], fr["cov"][np.ix_(idx, idx)], n)
            th, mu = dr[:, 0], dr[:, 1:]
            sol = sum(wt * expit(th - (mu[:, j] + rng.normal(0, SB, n))) for j, (c, wt) in enumerate(zip(fr["classes"], [EXAM_MIX[c] for c in fr["classes"]])))
            q = np.percentile(sol, [5, 50, 95]); m_ = sol.mean(); th_m, th_sd = fr["x"][o_t + k], np.sqrt(fr["cov"][o_t + k, o_t + k])
            na = fr["n_att"][r.topic]
        else:
            m_, q, th_m, th_sd, na = UNTESTED_SOLVE, (np.nan,) * 3, np.nan, np.nan, 0
        gain = r.forecast_marks * max(0.0, r.target - m_)
        out.append(dict(topic=r.topic, n=na, theta=th_m, theta_sd=th_sd, solve=m_, solve_lo=q[0], solve_hi=q[2],
                        marks=r.forecast_marks, target=r.target, exp_marks_gain=gain, hours=r.hours, gain_per_h=gain / r.hours))
    return pd.DataFrame(out).sort_values("gain_per_h", ascending=False).reset_index(drop=True)


def show(tab, k=15):
    pd.set_option("display.width", 200)
    print(tab.head(k).to_string(float_format=lambda v: f"{v:.2f}"))
    print(f"\nExpected marks now (sum marks x solve): {(tab.marks * tab.solve).sum():.1f}; "
          f"at targets: {(tab.marks * np.maximum(tab.solve, tab.target)).sum():.1f}")


def demo():
    rng = np.random.default_rng(11)
    wpath = os.path.join(HERE, "topic_weights.csv")
    weights = pd.read_csv(wpath) if os.path.exists(wpath) else pd.DataFrame(
        dict(topic=[f"T{k}" for k in range(25)], subject="x", forecast_marks=rng.uniform(.5, 6, 25).round(2), hours=10.0, target=.8))
    topics = weights.topic.tolist()[:25]
    true_th = dict(zip(topics, rng.normal(0.8, 1.0, len(topics))))
    classes = list(CLASS_PRIOR); true_mu = {c: CLASS_PRIOR[c] + rng.normal(0, .3) for c in classes}
    items = [(f"Q{j}", topics[j % len(topics)], classes[rng.integers(len(classes))]) for j in range(500)]
    true_b = {q: true_mu[c] + rng.normal(0, SB) for q, _, c in items}
    src_eff = {"PYQ": 0.0, "ECIN": 0.2, "twist": 0.4}
    rows = []
    for _ in range(1500):
        q, t, c = items[rng.integers(len(items))]; s = rng.choice(list(src_eff))
        pr = expit(true_th[t] - true_b[q] - src_eff[s])
        rows.append(("2027-03-01", t, q, int(rng.random() < pr), rng.uniform(1, 6), c[0], c[1], s))
    att = pd.DataFrame(rows, columns=["date", "topic", "qid", "correct", "time_min", "marks", "qtype", "source"])
    fr = fit(att); tab = topic_table(fr, weights[weights.topic.isin(topics)]); show(tab, 10)
    est = tab.set_index("topic").theta; tt = pd.Series(true_th)
    big = [t for t in topics if fr["n_att"].get(t, 0) >= 40]
    r = np.corrcoef(est[big], tt[big])[0, 1]; print(f"corr(theta_hat, theta_true) on {len(big)} topics = {r:.2f}")
    assert r > 0.8
    o_c = fr["o"][2]; mu_hat = dict(zip(classes, fr["x"][o_c:o_c + len(classes)]))
    assert mu_hat[(2, "NAT")] > mu_hat[(1, "MCQ")]
    assert tab.gain_per_h.is_monotonic_decreasing
    print("topic_ability self-check OK")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("csv", nargs="?"); ap.add_argument("--weights", default=os.path.join(HERE, "topic_weights.csv"))
    ap.add_argument("--timed", action="store_true"); ap.add_argument("--build-weights")
    a = ap.parse_args()
    if a.build_weights: build_weights(a.build_weights); sys.exit()
    if not a.csv: demo(); sys.exit()
    att = pd.read_csv(a.csv); w = pd.read_csv(a.weights)
    bad = set(att.topic) - set(w.topic)
    if bad: sys.exit(f"topics not in {a.weights}: {sorted(bad)}")
    show(topic_table(fit(att, a.timed), w), 20)
