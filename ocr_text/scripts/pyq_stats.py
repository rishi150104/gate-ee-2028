"""Advanced statistics on GATE EE PYQs (2007-2026) from ocr_text/classified.json.
Run from the repo root:  py -3.13 ocr_text/scripts/pyq_stats.py
Needs numpy, scipy, pandas, statsmodels. Prints every table used in
Strategy/PYQ_Analysis/PYQ_Advanced_Statistics.md.
Unit: marks per paper on the 85-mark core (GA excluded, so 2007-09 compare
with later years); multi-session years averaged. GA is a fixed 15 since 2010.
"""
import json, re, sys, numpy as np, pandas as pd
from scipy import stats
from scipy.cluster.hierarchy import linkage, fcluster
import statsmodels.api as sm

rng = np.random.default_rng(2028)
SRC = sys.argv[1] if len(sys.argv) > 1 else "ocr_text/classified.json"
Q = pd.DataFrame(json.load(open(SRC, encoding="utf-8")))
Q["mcq"] = Q.text.str.contains(r"\(A\).*\(B\)", regex=True)
core = Q[Q.section == "CORE"].copy()
SUBJ = {"Engineering Mathematics": "Maths", "Electric Circuits": "Circuits", "Electrical Machines": "Machines",
        "Signals & Systems": "S&S", "Power Systems": "PS", "Control Systems": "Control",
        "Analog Electronics": "Analog", "Power Electronics": "PE", "Electromagnetic Fields": "EMF",
        "Digital Electronics": "Digital", "Electrical & Electronic Measurements": "Meas"}
core["s"] = core.subject.map(SUBJ)
core["t"] = core.s + ": " + core.topic

def year_matrix(col):
    per_set = core.groupby(["year", "set", col]).marks.sum().unstack(fill_value=0)
    per_set = per_set.div(per_set.sum(axis=1), axis=0) * 85
    return per_set.groupby(level="year").mean()

S, T = year_matrix("s"), year_matrix("t")
YRS = S.index.values
def hdr(x): print(f"\n{'=' * 8} {x} {'=' * 8}")

# 1. Trends: Mann-Kendall (Kendall tau vs year), Sen slope, Pettitt change point, BH-FDR
def pettitt(x):
    n = len(x); U = [sum(np.sign(x[j] - x[i]) for i in range(k + 1) for j in range(k + 1, n)) for k in range(n - 1)]
    k = int(np.argmax(np.abs(U))); K = abs(U[k])
    return k + 1, min(1, 2 * np.exp(-6 * K ** 2 / (n ** 3 + n ** 2)))

def trends(M, lo):
    rows = []
    for c in M.columns:
        x = M.loc[lo:, c].values; yr = M.loc[lo:].index.values
        if x.mean() < 0.4: continue
        tau, p = stats.kendalltau(yr, x); sl = stats.theilslopes(x, yr)[0]
        cp, pp = pettitt(x)
        rows.append((c, x.mean(), tau, p, sl * 10, yr[cp], pp))
    R = pd.DataFrame(rows, columns=["item", "mean", "tau", "p", "sen_per_decade", "break_year", "pettitt_p"])
    R["q_fdr"] = stats.false_discovery_control(R.p)
    return R.sort_values("p")

hdr("1a Subject trends 2007-2026"); print(trends(S, 2007).round(3).to_string(index=False))
hdr("1b Subject trends 2014-2026"); print(trends(S, 2014).round(3).to_string(index=False))
hdr("1c Topic trends 2007-2026 (p<0.1)"); tt = trends(T, 2007); print(tt[tt.p < 0.1].round(3).to_string(index=False))

# 2. Mean reversion: does a heavy year predict a lighter next year?
def reversion(M, lo=2010, lag=1):
    X = M.loc[lo:]; dev = X - X.mean()
    a, b, g = [], [], []
    for c in X.columns:
        if X[c].mean() < 0.4: continue
        d = dev[c].values; a += list(d[:-lag]); b += list(d[lag:]); g += [c] * (len(d) - lag)
    a, b, g = map(np.array, (a, b, g))
    fit = sm.OLS(b, a).fit(cov_type="cluster", cov_kwds={"groups": pd.factorize(g)[0]})
    return fit.params[0], fit.bse[0], fit.pvalues[0], len(a)
hdr("2 Mean reversion (slope of next-year deviation on this-year deviation; 0 = no memory, <0 = reverts past mean)")
for name, M in (("subject", S), ("topic", T)):
    for lag in (1, 2):
        r, se, p, n = reversion(M, lag=lag); print(f"{name:8s} lag{lag}: slope {r:+.3f} (se {se:.3f}, p {p:.3g}, n {n})")
sd = S.loc[2010:]; hi = (sd - sd.mean()) > sd.std()
nxt = (sd.shift(-1) - sd.mean())[hi].stack().dropna()
print(f"after a >1 sd heavy year, next year is {nxt.mean():+.2f} marks vs mean (n {len(nxt)}); "
      f"{(nxt < 0).mean():.0%} of cases below mean")

# 3. Forecast 2028 (2 years ahead). Rolling-origin backtest picks the method.
def methods(x, yrs):
    out = {"mean_all": x.mean(), "mean_10": x[-10:].mean(), "mean_5": x[-5:].mean(), "last": x[-1],
           "trend_10": stats.theilslopes(x[-10:], yrs[-10:])[1] + stats.theilslopes(x[-10:], yrs[-10:])[0] * (yrs[-1] + 2)}
    for al in (0.1, 0.2, 0.3, 0.5):
        w = (1 - al) ** np.arange(len(x))[::-1]; out[f"ewma_{al}"] = (w * x).sum() / w.sum()
    out["blend"] = 0.5 * out["mean_10"] + 0.5 * out["trend_10"]
    return out

def backtest(M, lo=2010, test=range(2016, 2027)):
    err = {}
    for c in M.columns:
        for t in test:
            h = M.loc[lo:t - 2, c]; f = methods(h.values, h.index.values)
            for k, v in f.items(): err.setdefault(k, []).append((c, t, M.loc[t, c] - max(v, 0)))
    return {k: pd.DataFrame(v, columns=["c", "t", "e"]) for k, v in err.items()}

hdr("3a Backtest MAE, 2-year-ahead forecasts 2016-2026")
bt = {}
for name, M in (("subject", S), ("topic", T)):
    bt[name] = backtest(M); mae = {k: v.e.abs().mean() for k, v in bt[name].items()}
    print(name, "  ".join(f"{k} {v:.3f}" for k, v in sorted(mae.items(), key=lambda z: z[1])))
best = min(bt["subject"], key=lambda k: bt["subject"][k].e.abs().mean())
best_t = min(bt["topic"], key=lambda k: bt["topic"][k].e.abs().mean())

def forecast(M, meth, errs):
    rows = []
    for c in M.columns:
        h = M.loc[2010:, c]; f = max(methods(h.values, h.index.values)[meth], 0)
        e = errs[errs.c == c].e.values
        lo, mid, hi = np.quantile(f + e, [0.1, 0.5, 0.9]) if len(e) else (f, f, f)
        rows.append((c, f, max(mid, 0), max(lo, 0), hi, M.loc[2016:, c].mean(), M.loc[2024:, c].mean()))
    return pd.DataFrame(rows, columns=["item", "raw", "f2028", "p10", "p90", "avg16_26", "avg24_26"]).sort_values("f2028", ascending=False)

hdr(f"3b Subject forecast 2028 (method {best}), 80% interval from backtest errors")
FS = forecast(S, best, bt["subject"][best]); print(FS.round(2).to_string(index=False))
hdr(f"3c Topic forecast 2028 (method {best_t})")
FT = forecast(T, best_t, bt["topic"][best_t]); print(FT[FT.f2028 >= 0.3].round(2).to_string(index=False))

# 4. P(topic appears in 2028): logistic on base rate + appearance 2 and 3 years earlier
A = (T > 0).astype(int); rows = []
for c in T.columns:
    for t in range(2013, 2027):
        base = (A.loc[t - 11:t - 2, c].sum() + 0.5) / (len(A.loc[t - 11:t - 2]) + 1)
        rows.append((c, t, np.log(base / (1 - base)), A.loc[t - 2, c], A.loc[t - 3, c], A.loc[t, c]))
P = pd.DataFrame(rows, columns=["c", "t", "lb", "l2", "l3", "y"])
tr, te = P[P.t <= 2021], P[P.t > 2021]
lg = sm.Logit(tr.y, sm.add_constant(tr[["lb", "l2", "l3"]])).fit(disp=0)
pb = 1 / (1 + np.exp(-te.lb)); pl = lg.predict(sm.add_constant(te[["lb", "l2", "l3"]]))
hdr("4 Appearance model")
print(lg.summary2().tables[1].round(3).to_string())
print(f"Brier out-of-sample 2022-26: base rate {np.mean((pb - te.y) ** 2):.4f}, logistic {np.mean((pl - te.y) ** 2):.4f}")
lg = sm.Logit(P.y, sm.add_constant(P[["lb", "l2", "l3"]])).fit(disp=0)
nw = []
for c in T.columns:
    base = (A.loc[2017:2026, c].sum() + 0.5) / 11
    nw.append((c, np.log(base / (1 - base)), A.loc[2026, c], A.loc[2025, c]))
NW = pd.DataFrame(nw, columns=["c", "lb", "l2", "l3"])
NW["p2028"] = lg.predict(sm.add_constant(NW[["lb", "l2", "l3"]], has_constant="add"))
print(NW.sort_values("p2028", ascending=False)[["c", "p2028"]].round(2).to_string(index=False))

# 5. Concentration over time
hdr("5 Concentration per year (topics)")
def gini(x):
    x = np.sort(x); n = len(x); return (2 * np.arange(1, n + 1) - n - 1).dot(x) / (n * x.sum())
conc = pd.DataFrame({"gini": T.apply(gini, axis=1),
                     "entropy_bits": T.apply(lambda r: -(r[r > 0] / 85 * np.log2(r[r > 0] / 85)).sum(), axis=1),
                     "topics_asked": (T > 0).sum(axis=1),
                     "topics_for_80pct": T.apply(lambda r: int(np.searchsorted(np.cumsum(np.sort(r)[::-1]) / 85, 0.8) + 1), axis=1)})
print(conc.round(3).to_string())
for c in conc: print(c, "Kendall trend tau %.2f p %.3f" % stats.kendalltau(conc.index, conc[c]))
avg = T.loc[2016:].mean().sort_values(ascending=False); cum = avg.cumsum() / avg.sum()
print("2016-26 avg: topics needed for 50/70/80/90/95% of core:", [int(np.searchsorted(cum, q) + 1) for q in (.5, .7, .8, .9, .95)], "of", len(avg))

# 6. Paper similarity, eras, PCA on centred log-ratio
hdr("6 Similarity of papers (subject mix)")
Sp = S.loc[2010:] / 85
def jsd(p, q):
    m = (p + q) / 2; f = lambda a, b: np.sum(a[a > 0] * np.log2(a[a > 0] / b[a > 0])); return np.sqrt((f(p, m) + f(q, m)) / 2)
print("JS distance to previous year:", {int(y): round(jsd(Sp.loc[y].values, Sp.loc[y - 1].values), 3) for y in Sp.index[1:]})
D = np.array([[jsd(Sp.loc[a].values, Sp.loc[b].values) for b in Sp.index] for a in Sp.index])
print("most typical paper (lowest mean distance):", Sp.index[D.mean(1).argmin()], " most unusual:", Sp.index[D.mean(1).argmax()])
print("nearest to 2026:", sorted(zip(D[-1], Sp.index))[1:4])
cl = fcluster(linkage(Sp.values, "ward"), 3, "maxclust"); print("Ward clusters:", dict(zip(Sp.index, cl)))
clr = np.log(Sp + 0.005); clr = clr.sub(clr.mean(axis=1), axis=0); clr = clr - clr.mean()
U, sv, Vt = np.linalg.svd(clr.values, full_matrices=False)
print("PCA variance explained:", np.round(sv ** 2 / (sv ** 2).sum(), 3)[:3])
print("PC1 loadings:", dict(zip(Sp.columns, np.round(Vt[0], 2)))); print("PC1 scores:", dict(zip(Sp.index, np.round(U[:, 0] * sv[0], 2))))

# 7. Substitution: subject correlations vs the multinomial null
hdr("7 Subject pairs that trade off (2010-2026)")
X = S.loc[2010:]; p = X.mean() / 85; rows = []
for i, a in enumerate(X.columns):
    for b in X.columns[i + 1:]:
        r, pv = stats.spearmanr(X[a], X[b])
        null = -np.sqrt(p[a] * p[b] / ((1 - p[a]) * (1 - p[b])))
        rows.append((a, b, r, pv, null))
C = pd.DataFrame(rows, columns=["a", "b", "rho", "p", "null"]); C["excess"] = C.rho - C.null
print(C[C.p < 0.1].sort_values("p").round(3).to_string(index=False))

# 8. Question format
hdr("8 Format by subject, 2016-2026")
rec = core[core.year >= 2016]
fmt = rec.groupby("s").agg(qs=("marks", "size"), two_mark_share=("marks", lambda m: (m == 2).mean()),
                           nat_share=("mcq", lambda m: 1 - m.mean()))
print(fmt.sort_values("nat_share", ascending=False).round(2).to_string())
yr = Q[Q.year >= 2010].groupby("year").agg(nat=("mcq", lambda m: 1 - m.mean()))
print(yr.round(2).T.to_string()); print("NAT share trend tau %.2f p %.3f" % stats.kendalltau(yr.index, yr.nat))
print("MCQ guessing: break-even P(correct) = 0.25 for both 1 and 2 marks. EV of a guess per mark:")
for k in (4, 3, 2): print(f"  {k} options left: EV {1 / k - (1 - 1 / k) / 3:+.3f}")

# 9. Variability and skip risk (empirical over 2016-2026 papers)
hdr("9 Subject variability 2016-26 and risk of skipping")
R = S.loc[2016:]
sk = pd.DataFrame({"mean": R.mean(), "sd": R.std(), "cv": R.std() / R.mean(), "min": R.min(), "p90": R.quantile(.9), "max": R.max()})
print(sk.sort_values("mean", ascending=False).round(2).to_string())
RT = T.loc[2016:]
st = pd.DataFrame({"mean": RT.mean(), "P_ge2": (RT >= 2).mean(), "P_ge4": (RT >= 4).mean(), "p90": RT.quantile(.9), "max": RT.max()})
print(st[st["mean"] >= 0.4].sort_values("mean").round(2).to_string())

# 10. Hours allocation (concave returns, greedy = optimal for concave). HOURS are assumptions; edit them.
HOURS = {"Maths": 90, "Circuits": 90, "S&S": 70, "Control": 70, "Machines": 110, "PS": 100, "PE": 70,
         "Analog": 70, "Digital": 50, "EMF": 45, "Meas": 40}
F = FS.set_index("item").f2028; CEIL = 0.85
hdr("10 Marks per hour and best allocation (assumed full-prep hours per subject)")
roi = pd.DataFrame({"forecast": F, "hours_full": pd.Series(HOURS)}); roi["marks_per_100h"] = F * CEIL * 0.9 / roi.hours_full * 100
print(roi.sort_values("marks_per_100h", ascending=False).round(2).to_string())
def allocate(B, step=5):
    tau = {s: HOURS[s] / np.log(10) for s in HOURS}; h = {s: 0.0 for s in HOURS}
    gain = lambda s, x: F[s] * CEIL * (1 - np.exp(-x / tau[s]))
    for _ in range(int(B / step)):
        s = max(h, key=lambda s: gain(s, h[s] + step) - gain(s, h[s])); h[s] += step
    return h, sum(gain(s, h[s]) for s in h)
for B in (500, 650, 800, sum(HOURS.values())):
    h, m = allocate(B); print(f"budget {B} h -> expected core marks {m:.1f}/85 :", {k: int(v) for k, v in h.items()})

# 11. Score simulation on real papers: what preparation reaches 55 / 65 / 70?
hdr("11 Monte Carlo score on real 2016-2026 papers")
papers = [g for _, g in Q[Q.year >= 2016].groupby("set")]
def simulate(know, n=4000, silly=0.07):
    """know: P(student can solve) per subject incl. 'GA'. Unknown MCQs skipped, unknown NAT left blank."""
    out = np.empty(n)
    for i in range(n):
        g = papers[rng.integers(len(papers))]
        s = g.subject.map(SUBJ).fillna("GA").values; m = g.marks.values.astype(float); mcq = g.mcq.values
        tot = m.sum(); k = np.array([know.get(x, 0) for x in s])
        solve = rng.random(len(m)) < k; ok = rng.random(len(m)) > silly
        sc = np.where(solve & ok, m, 0) - np.where(solve & ~ok & mcq, m / 3, 0)
        out[i] = sc.sum() / tot * 100
    return out
base = dict.fromkeys(list(SUBJ.values()) + ["GA"], 0)
def uni(p, **ov): d = {k: p for k in base}; d.update(ov); return d
print("uniform P(solve) -> score mean, P>=55, P>=65, P>=70")
for p in (0.6, 0.65, 0.7, 0.75, 0.8, 0.85, 0.9):
    x = simulate(uni(p)); print(f"  {p:.2f}: {x.mean():5.1f}  {np.mean(x >= 55):.0%}  {np.mean(x >= 65):.0%}  {np.mean(x >= 70):.0%}")
ref = uni(0.78, GA=0.9, Maths=0.9); x0 = simulate(ref)
print(f"reference plan (GA/Maths 0.90, rest 0.78): mean {x0.mean():.1f}, P>=65 {np.mean(x0 >= 65):.0%}")
print("cost of skipping one subject from the reference plan:")
for s in SUBJ.values():
    x = simulate({**ref, s: 0.0}, n=2500); print(f"  skip {s:8s}: mean {x.mean():5.1f} ({x.mean() - x0.mean():+.1f}), P>=65 {np.mean(x >= 65):.0%}")
x = simulate({**ref, "Digital": 0.4, "Meas": 0.4, "EMF": 0.5}); print(f"half-prep Digital/Meas/EMF: mean {x.mean():.1f}, P>=65 {np.mean(x >= 65):.0%}")
x = simulate({**ref, "GA": 0.95, "Maths": 0.95}); print(f"GA/Maths to 0.95: mean {x.mean():.1f}, P>=65 {np.mean(x >= 65):.0%}")
x = simulate(ref, silly=0.03); print(f"silly-error rate 7% -> 3%: mean {x.mean():.1f}, P>=65 {np.mean(x >= 65):.0%}")
