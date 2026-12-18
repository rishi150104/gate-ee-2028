"""C3. Half-life regression (Settles & Meeder 2016) on the ✗-log recall history.

  p(recall after D days) = 2^(-D / h),   h = 2^(theta . x)   (days)
  x = [1, sqrt(1 + #correct recalls so far), sqrt(1 + #failed recalls so far), subject one-hot, cause one-hot]
Fit: Bernoulli log-likelihood on each recall (binary outcomes, so the log-loss form of HLR) + L2 (lambda=0.1).
The first row of each item is the original ✗ (learning event): it starts the clock, it is not predicted.

CSV (recall_template.csv): item,date,correct,subject,cause
  item = ✗-log id (e.g. EE2019-Q34 or V-14-p32-Q5); date YYYY-MM-DD; correct 1/0 (first row = the ✗, correct 0);
  subject e.g. Circuits; cause one of Concept/Formula/Silly-calc/Misread/Slow/Bad-guess (guide §5.2).

Usage: py -3.13 forgetting.py recalls.csv [--target 0.85] [--today 2027-05-01]
       py -3.13 forgetting.py           (synthetic demo + self-check)
"""
import argparse, datetime as dt, sys
import numpy as np, pandas as pd
from scipy import optimize

LAM = 0.1; HMIN, HMAX = 0.25, 2000.0
FIXED_GAPS = (30, 91, 182)   # the guide's 1/3/6-month subject revisits (days)


def events(df):
    df = df.copy(); df["date"] = pd.to_datetime(df.date); df = df.sort_values(["item", "date"])
    ev, last = [], {}
    for item, g in df.groupby("item", sort=False):
        nr = nw = 0; prev = None
        for _, r in g.iterrows():
            if prev is not None:
                ev.append(dict(item=item, delta=max((r.date - prev).days, 0.5), y=int(r.correct), nr=nr, nw=nw,
                               subject=r.subject, cause=r.cause))
            if prev is not None and r.correct: nr += 1
            elif prev is not None: nw += 1
            prev = r.date
        last[item] = dict(date=prev, nr=nr, nw=nw, subject=g.subject.iloc[-1], cause=g.cause.iloc[-1])
    return pd.DataFrame(ev), last


class HLR:
    def __init__(self, subjects, causes): self.S, self.C = list(subjects), list(causes)

    def X(self, nr, nw, subj, cause):
        nr, nw = np.atleast_1d(nr), np.atleast_1d(nw)
        cols = [np.ones(len(nr)), np.sqrt(1 + nr), np.sqrt(1 + nw)]
        cols += [(np.atleast_1d(subj) == s).astype(float) for s in self.S] + [(np.atleast_1d(cause) == c).astype(float) for c in self.C]
        return np.column_stack(cols)

    def fit(self, ev):
        X = self.X(ev.nr.values, ev.nw.values, ev.subject.values, ev.cause.values); d = ev.delta.values; y = ev.y.values
        def f(th):
            lh = np.clip(X @ th, np.log2(HMIN), np.log2(HMAX)); h = 2 ** lh
            p = np.clip(2 ** (-d / h), 1e-6, 1 - 1e-6)
            nll = -np.sum(y * np.log(p) + (1 - y) * np.log(1 - p))
            # d nll / d lh :  dp/dlh = p ln2 * (d/h) ln2
            dp = p * np.log(2) ** 2 * d / h
            g = X.T @ ((-(y / p) + (1 - y) / (1 - p)) * dp)
            reg = th.copy(); reg[0] = 0
            return nll + LAM * reg @ reg, g + 2 * LAM * reg
        th0 = np.zeros(X.shape[1]); th0[0] = 2
        self.th = optimize.minimize(f, th0, jac=True, method="L-BFGS-B").x
        return self

    def h(self, nr, nw, subj, cause):
        return 2 ** np.clip(self.X(nr, nw, subj, cause) @ self.th, np.log2(HMIN), np.log2(HMAX))


def schedule(model, last, target=0.85, today=None):
    rows = []
    for item, s in last.items():
        h = float(model.h(s["nr"], s["nw"], s["subject"], s["cause"])[0]); gap = -h * np.log2(target)
        due = s["date"] + pd.Timedelta(days=gap)
        rows.append(dict(item=item, subject=s["subject"], cause=s["cause"], n_ok=s["nr"], n_fail=s["nw"], half_life_d=h,
                         last=s["date"].date(), due=due.date(), gap_d=gap,
                         **{f"p@{g}d": 2 ** (-g / h) for g in FIXED_GAPS}, retired=s["nr"] >= 3))
    out = pd.DataFrame(rows).sort_values("due")
    if today is not None: out["overdue"] = out.due <= today
    return out


def demo():
    rng = np.random.default_rng(5)
    subjects, causes = ["Circuits", "Maths", "Machines"], ["Concept", "Formula", "Silly-calc"]
    true = dict(b=1.0, r=2.2, w=-0.6, S={"Circuits": 0.0, "Maths": -0.4, "Machines": 0.3}, C={"Concept": -0.5, "Formula": 0.0, "Silly-calc": 0.6})
    rows = []
    for k in range(400):
        s, c = rng.choice(subjects), rng.choice(causes); d = dt.date(2027, 1, 1) + dt.timedelta(int(rng.integers(0, 60)))
        rows.append((f"I{k}", d, 0, s, c)); nr = nw = 0
        for _ in range(int(rng.integers(3, 7))):
            gap = int(rng.choice([1, 3, 7, 14, 21, 45, 90]) * rng.uniform(.7, 1.4)) + 1; d = d + dt.timedelta(gap)
            h = 2 ** (true["b"] + true["r"] * np.sqrt(1 + nr) + true["w"] * np.sqrt(1 + nw) + true["S"][s] + true["C"][c])
            ok = int(rng.random() < 2 ** (-gap / h)); rows.append((f"I{k}", d, ok, s, c)); nr += ok; nw += 1 - ok
    df = pd.DataFrame(rows, columns=["item", "date", "correct", "subject", "cause"])
    ev, last = events(df); m = HLR(subjects, causes).fit(ev)
    print("theta:", dict(zip(["bias", "sqrt(1+ok)", "sqrt(1+fail)"] + subjects + causes, m.th.round(2))))
    print("Personal half-life (days) by # correct recalls, Circuits/Formula:",
          {n: round(float(m.h(n, 1, "Circuits", "Formula")[0]), 1) for n in range(5)})
    sch = schedule(m, last, today=pd.Timestamp("2027-06-01").date()); print(sch.head(8).to_string(float_format=lambda v: f"{v:.2f}"))
    assert m.th[1] > 0.8 and m.th[2] < 0.2                                  # more correct recalls -> longer half-life
    hs = [float(m.h(n, 1, "Circuits", "Formula")[0]) for n in range(5)]; assert all(np.diff(hs) > 0)
    assert m.h(1, 1, "Circuits", "Silly-calc")[0] > m.h(1, 1, "Circuits", "Concept")[0]   # recovered cause ordering
    # calibration: predicted vs observed recall on the training events
    ev["p"] = 2 ** (-ev.delta / m.h(ev.nr.values, ev.nw.values, ev.subject.values, ev.cause.values))
    cal = ev.groupby(pd.cut(ev.p, [0, .3, .6, .8, .9, 1])).agg(pred=("p", "mean"), obs=("y", "mean"), n=("y", "size"))
    print(cal.round(2).to_string()); assert np.nanmax(np.abs(cal.pred - cal.obs)) < 0.12
    print("forgetting self-check OK")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("csv", nargs="?"); ap.add_argument("--target", type=float, default=0.85)
    ap.add_argument("--today"); a = ap.parse_args()
    if not a.csv: demo(); sys.exit()
    df = pd.read_csv(a.csv); ev, last = events(df)
    if len(ev) < 30: print(f"warning: only {len(ev)} recall events; estimates lean on the L2 prior (log2 h ~ 2 -> 4 days)")
    m = HLR(sorted(df.subject.unique()), sorted(df.cause.unique())).fit(ev)
    print("theta:", dict(zip(["bias", "sqrt(1+ok)", "sqrt(1+fail)"] + m.S + m.C, m.th.round(2))))
    today = pd.Timestamp(a.today).date() if a.today else dt.date.today()
    print(schedule(m, last, a.target, today).to_string(float_format=lambda v: f"{v:.2f}"))
