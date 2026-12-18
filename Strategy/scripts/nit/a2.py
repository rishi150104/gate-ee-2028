import numpy as np, pandas as pd, scipy.stats as st, statsmodels.api as sm
from scipy.special import betaln
import data as D
rng = np.random.default_rng(2)
df = pd.read_pickle("df.pkl")

rows = []
for (i, p), (yrs, lvl, ver) in D.P.items():
    if not yrs: continue
    k = sum(y[0] for y in yrs[:2]); n = sum(y[1] for y in yrs[:2])
    meds = [y[2] for y in yrs[:2] if y[2] is not None]
    rows.append(dict(inst=i, prog=p, k=k, n=n, k1=yrs[0][0], n1=yrs[0][1], med=np.mean(meds) if meds else np.nan,
                     med_latest=yrs[0][2], lvl=lvl, ver=ver, nyrs=len(yrs)))
pl = pd.DataFrame(rows).merge(df, on=["inst", "prog"], how="left")
print("placement rows:", len(pl), "with median:", pl.med.notna().sum(), "course-level:", (pl.lvl == "C").sum())

# --- empirical Bayes beta-binomial on distinct units (dedupe dept rows shared by several programmes)
u = pl.drop_duplicates(subset=["inst", "k", "n", "lvl"])
u = u[u.n > 0]
def nll(t):
    a, b = np.exp(t)
    return -np.sum(betaln(u.k + a, u.n - u.k + b) - betaln(a, b))
from scipy.optimize import minimize
res = minimize(nll, [0, 0], method="Nelder-Mead"); a, b = np.exp(res.x)
print("units %d pooled rate %.3f ; EB prior Beta(%.2f, %.2f) mean %.3f strength a+b=%.1f" % (len(u), u.k.sum() / u.n.sum(), a, b, a / (a + b), a + b))
pl["p_raw"] = pl.k / pl.n
pl["p_eb"] = (pl.k + a) / (pl.n + a + b)
pl["p_iitprior"] = (pl.k + 2.3) / (pl.n + 3.4)
pl["exp_sal"] = pl.p_eb * pl.med
pl["exp_sal_iit"] = pl.p_iitprior * pl.med

# --- salary vs cutoff (programme-level; dept rows counted once per dept via weights)
s = pl.dropna(subset=["med", "r1o"]).copy()
# weight: 1 for course, 1/(programmes sharing the row) for dept
s["w"] = 1 / s.groupby(["inst", "k", "n", "lvl"]).prog.transform("count")
r = st.spearmanr(s.r1o, s.med); print("\nSpearman R1 vs median, n=%d: rho %.2f p %.3g" % (len(s), r.correlation, r.pvalue))
sc = s[s.lvl == "C"]; r2 = st.spearmanr(sc.r1o, sc.med); print(" course-level only n=%d rho %.2f p %.3g" % (len(sc), r2.correlation, r2.pvalue))
X = sm.add_constant(s.r1o / 100); y = np.log(s.med)
m = sm.WLS(y, X, weights=s.w * np.sqrt(s.n)).fit()
print(" WLS log(med) = %.2f + %.3f*(R1/100), +100 pts -> %+.0f%% salary, p=%.3g, R2 %.2f" %
      (m.params.iloc[0], m.params.iloc[1], 100 * (np.exp(m.params.iloc[1]) - 1), m.pvalues.iloc[1], m.rsquared))
ci = m.conf_int().iloc[1]; print("  95%% CI per +100: %+.0f%% to %+.0f%%" % tuple(100 * (np.exp(ci) - 1)))
s["elec"] = s.type.isin(["elec", "ai"]).astype(int)
X2 = sm.add_constant(pd.DataFrame({"r1": s.r1o / 100, "elec": s.elec}))
m2 = sm.WLS(y, X2, weights=s.w * np.sqrt(s.n)).fit()
print(" + elec dummy:", m2.params.round(3).to_dict(), "p", m2.pvalues.round(4).to_dict())
s["pred"] = np.exp(m.predict(X)); s["resid_pct"] = 100 * (s.med / s.pred - 1)
cols = ["inst", "prog", "r1o", "lo", "med", "pred", "resid_pct", "k", "n", "p_eb", "exp_sal", "lvl", "ver"]
print("\nResiduals (pays more/less than cutoff predicts):")
print(s.sort_values("resid_pct", ascending=False)[cols].round(2).to_string(index=False))

# salary group comparisons
core = s[s.type == "core"].med; el = s[s.elec == 1].med
print("\nMedian salary core %.1f (n=%d, CI %s) vs elec/ai %.1f (n=%d, CI %s) MWU p=%.3g" % (
    core.median(), len(core), np.percentile([np.median(rng.choice(core, len(core))) for _ in range(5000)], [2.5, 97.5]).round(1),
    el.median(), len(el), np.percentile([np.median(rng.choice(el, len(el))) for _ in range(5000)], [2.5, 97.5]).round(1),
    st.mannwhitneyu(core, el).pvalue))
# tier effect on salary (NIRF institute medians, all NITs)
nf = pd.DataFrame([(i, *v) for i, v in D.NIRF.items()], columns=["inst", "k", "n", "med"]).dropna()
nf["tier"] = nf.inst.map(D.tier)
print("NIRF inst median by tier:", nf.groupby("tier").med.median().to_dict(), "KW p=%.3g" % st.kruskal(*[g.med for _, g in nf.groupby("tier")]).pvalue)
nf["rate"] = nf.k / nf.n
print("NIRF placed rate by tier:", nf.groupby("tier").rate.median().round(2).to_dict(), "KW p=%.3g" % st.kruskal(*[g.rate for _, g in nf.groupby("tier")]).pvalue)
# core salary by tier
cs = s[s.type == "core"]; print("core median by tier:", cs.groupby("tier").med.median().to_dict(), cs.groupby("tier").size().to_dict())

# --- Expected salary ranking (EB)
print("\nExpected salary ranking (EB-shrunk % x median):")
e = pl.dropna(subset=["med"]).sort_values("exp_sal", ascending=False)
print(e[["inst", "prog", "type", "r1o", "lo", "le", "k", "n", "p_raw", "p_eb", "med", "exp_sal", "exp_sal_iit", "lvl", "ver"]].round(2).to_string(index=False))

# --- year-to-year placement change (course level, two years)
ch = []
for (i, p), (yrs, lvl, ver) in D.P.items():
    if len(yrs) >= 2 and lvl == "C" and yrs[0][1] >= 3 and yrs[1][1] >= 3:
        ch.append((i, p, yrs[1][0] / yrs[1][1], yrs[0][0] / yrs[0][1], yrs[1][1], yrs[0][1]))
ch = pd.DataFrame(ch, columns=["inst", "prog", "prev", "latest", "nprev", "nlatest"])
print("\nCourse-level placed%% prev->latest, n=%d: median prev %.2f latest %.2f; Wilcoxon p=%.3g; fell in %d" % (
    len(ch), ch.prev.median(), ch.latest.median(), st.wilcoxon(ch.prev, ch.latest).pvalue, (ch.latest < ch.prev).sum()))
# pooled chi2: Warangal EEE 24-25 vs 25-26
print(" pooled course counts prev %d/%d latest %d/%d" % ((ch.prev * ch.nprev).sum(), ch.nprev.sum(), (ch.latest * ch.nlatest).sum(), ch.nlatest.sum()))
# salary CV year-to-year
cv = []
for (i, p), (yrs, lvl, ver) in D.P.items():
    m_ = [y[2] for y in yrs[:2] if y[2] is not None]
    if len(m_) == 2 and lvl == "C": cv.append((i, p, np.std(m_, ddof=1) / np.mean(m_)))
cv = pd.DataFrame(cv, columns=["inst", "prog", "cv"]); print(" salary CV median %.2f (n=%d)" % (cv.cv.median(), len(cv)), cv.sort_values("cv").round(2).values.tolist())
# Rourkela EE trend
for lab, ks, ns in [("Rourkela EE", [50, 36, 29], [68, 76, 76]), ("Rourkela EC", [63, 38, 43], [65, 84, 84])]:
    t = st.chi2_contingency([[k, n - k] for k, n in zip(ks, ns)]); print(" %s 22-23..24-25 chi2 p=%.3g" % (lab, t[1]))
print(" Calicut PS 17/20 -> 3/8 fisher p=%.3g" % st.fisher_exact([[17, 3], [3, 5]])[1])
print(" Warangal EEE 56/69 (24-25) vs 69/105 (25-26) fisher p=%.3g" % st.fisher_exact([[56, 13], [69, 36]])[1])

# --- highest vs median
h = pd.DataFrame(D.HIGH, columns=["c", "hi", "med"]); h["ratio"] = h.hi / h.med
print("\nHighest/median: n=%d median ratio %.2f (IQR %.2f-%.2f) max %.2f; spearman(hi,med) rho %.2f p %.3g" % (
    len(h), h.ratio.median(), h.ratio.quantile(.25), h.ratio.quantile(.75), h.ratio.max(), *st.spearmanr(h.hi, h.med)))
print(" core rows ratio median", h[h.c.str.contains("PE|PSE|SEG|I&C|PS |IPA")].ratio.median())
# avg/median skew from course rows that report both (Warangal, Kurukshetra, SVNIT, Jalandhar, VNIT)
am = [(14.28, 13), (14.39, 12.5), (10.92, 9.3), (9.18, 8), (13.63, 11), (10.34, 9), (10.55, 11), (29.09, 26), (22.59, 24), (28.72, 26), (28.97, 26.73),
      (24.93, 26), (18.06, 13.5), (10.1, 10), (11.4, 10.4), (10.3, 10.5), (8.89, 9.25), (7.4, 7), (23.34, 24), (21.05, 18.41), (25.02, 22.8),
      (24.6, 24), (23.28, 21.46), (23.72, 22.3), (9.5, 10), (7.71, 7), (8.25, 7), (19.57, 22), (16.22, 15.11), (6.94, 6.875), (7.75, 8), (8.04, 10), (10.83, 12.42),
      (9.71, 11.95), (17.6, 20), (14.66, 13.5)]
am = np.array(am); rr = am[:, 0] / am[:, 1]
print(" avg/median ratio across %d course-years: median %.3f mean %.3f; avg>median in %d" % (len(rr), np.median(rr), rr.mean(), (rr > 1).sum()))
pl.to_pickle("pl.pkl"); s.to_pickle("s.pkl")
print("\nEB params", a, b)
