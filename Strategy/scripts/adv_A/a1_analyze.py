"""A1 step 2: calibrated near-repeat rates, coverage value, trend, recycled families. Needs a1_sim.pkl."""
import pickle, numpy as np, pandas as pd, scipy.sparse as sp
from scipy import stats
from scipy.sparse.csgraph import connected_components
from statsmodels.stats.proportion import proportion_confint
import statsmodels.formula.api as smf

ee, ot = pickle.load(open("a1_sim.pkl", "rb"))
# Hand labels of the 48 pairs in a1_pairs.txt (R = same problem, new numbers / near-identical; C = same concept; U = unrelated)
LAB = "CCCCU RCU URRRR RCR CRCRC CCC RRRRR CCC RRRRC RRR RRRRR RRU".replace(" ", "")
SIMS = [0.252, 0.255, 0.243, 0.240, 0.262, 0.250, 0.250, 0.222, 0.303, 0.310, 0.317, 0.333, 0.338, 0.312, 0.297, 0.334,
        0.350, 0.385, 0.340, 0.340, 0.349, 0.368, 0.357, 0.381, 0.421, 0.461, 0.403, 0.414, 0.408, 0.476, 0.458, 0.421,
        0.552, 0.490, 0.520, 0.501, 0.523, 0.493, 0.494, 0.544, 0.759, 0.694, 0.631, 0.603, 0.713, 0.599, 0.837, 0.583]
assert len(LAB) == len(SIMS) == 48
cal = pd.DataFrame({"sim": SIMS, "lab": list(LAB)})
BANDS = [0, 0.28, 0.40, 2]; NAMES = ["0.22-0.28", "0.28-0.40", ">=0.40"]
cal["band"] = pd.cut(cal.sim, BANDS, labels=NAMES)
print("== Calibration ==")
prec = {}
for b, g in cal.groupby("band", observed=True):
    k = (g.lab == "R").sum(); n = len(g); lo, hi = proportion_confint(k, n, method="wilson")
    kc = (g.lab != "U").sum()
    prec[b] = k / n
    print(f"{b}: n={n} R={k} ({k/n:.0%}, 95% CI {lo:.0%}-{hi:.0%}); R or C={kc/n:.0%}; U={(g.lab=='U').mean():.0%}")
print("Spearman sim vs R:", stats.spearmanr(cal.sim, cal.lab == "R"))

ee["simA"] = ee[["simE", "simO"]].max(axis=1)
def p_rep(s):  # calibrated probability of a true near-repeat; below 0.22 taken as 0 (see caveat)
    return np.select([s >= 0.40, s >= 0.28, s >= 0.22], [prec[">=0.40"], prec["0.28-0.40"], prec["0.22-0.28"]], 0.0)
for c in ("E", "O", "A"):
    ee["p" + c] = p_rep(ee["sim" + c].fillna(0)); ee["h" + c] = ee["sim" + c] >= 0.40
nset = ee.groupby("year").set.nunique()
R = ee[ee.year >= 2016].copy(); R["w"] = R.marks / R.year.map(nset)   # marks per paper

print("\n== Per year (2016-26) ==")
Y = R.groupby("year").agg(n=("q", "size"), hitE=("hE", "mean"), hitO=("hO", "mean"), hitA=("hA", "mean"), expA=("pA", "mean"))
Y["cov_marks"] = R.assign(v=R.w * R.pA).groupby("year").v.sum()
Y["hit_marks"] = R.assign(v=R.w * R.hA).groupby("year").v.sum()
pool = ee.groupby("year").size().cumsum().shift(1)
print(Y.round(3).to_string())
print("Kendall trend of hit share (any, >=0.40) 2016-26: tau %.2f p %.3f" % stats.kendalltau(Y.index, Y.hitA))
print("Kendall trend of expected coverage marks: tau %.2f p %.3f" % stats.kendalltau(Y.index, Y.cov_marks))
A = ee[ee.year >= 2010].copy(); A["hit"] = A.hA.astype(int); A["pool"] = np.log(A.year.map(pool))
m1 = smf.logit("hit ~ year", A).fit(disp=0, cov_type="cluster", cov_kwds={"groups": A.year})
m2 = smf.logit("hit ~ year + pool", A).fit(disp=0, cov_type="cluster", cov_kwds={"groups": A.year})
print("logit hit~year 2010-26: b=%.3f se=%.3f p=%.3f" % (m1.params.year, m1.bse.year, m1.pvalues.year))
print("logit hit~year+log(pool): year b=%.3f p=%.3f, pool b=%.3f p=%.3f" % (m2.params.year, m2.pvalues.year, m2.params.pool, m2.pvalues.pool))
print("Mean per paper 2016-26: hit share any %.1f%% (EE-only %.1f%%, other-papers-only-adds %.1f pts); calibrated coverage %.1f marks; hard-hit marks %.1f"
      % (100 * R.hA.mean(), 100 * R.hE.mean(), 100 * (R.hA.mean() - R.hE.mean()), Y.cov_marks.mean(), Y.hit_marks.mean()))
yb = Y.cov_marks.values; bs = [np.random.default_rng(i).choice(yb, len(yb)).mean() for i in range(2000)]
print("coverage marks 95%% bootstrap CI over years: %.1f-%.1f; 2022-26 mean %.1f" % (*np.quantile(bs, [.025, .975]), Y.loc[2022:, "cov_marks"].mean()))

print("\n== By subject 2016-26 ==")
S = R.groupby("s").apply(lambda g: pd.Series({"qs": len(g), "hit_any": g.hA.mean(), "hit_EE": g.hE.mean(), "hit_oth": g.hO.mean(),
        "exp_rep": g.pA.mean(), "cov_marks_per_paper": (g.w * g.pA).sum() / 11, "subj_marks": g.w.sum() / 11}), include_groups=False)
S["cov_share"] = S.cov_marks_per_paper / S.subj_marks
ct = pd.crosstab(R.s, R.hA); print("chi2 subjects differ: chi2 %.1f df %d p %.4f" % tuple(stats.chi2_contingency(ct)[i] for i in (0, 2, 1)))
print(S.sort_values("exp_rep", ascending=False).round(3).to_string())
print("\n== By topic 2016-26 (>=8 questions) ==")
T = R.groupby("t").apply(lambda g: pd.Series({"qs": len(g), "hit_any": g.hA.mean(), "exp_rep": g.pA.mean(),
        "cov_marks_per_paper": (g.w * g.pA).sum() / 11}), include_groups=False)
print(T[T.qs >= 8].sort_values("exp_rep", ascending=False).round(3).to_string())

# calibration uncertainty -> coverage marks (Beta posterior per band, Jeffreys prior)
rng = np.random.default_rng(1); kn = {b: ((g.lab == "R").sum(), len(g)) for b, g in cal.groupby("band", observed=True)}
band = np.select([R.simA >= 0.40, R.simA >= 0.28, R.simA >= 0.22], [2, 1, 0], -1)
draws = []
for _ in range(4000):
    pr = [rng.beta(kn[b][0] + .5, kn[b][1] - kn[b][0] + .5) for b in NAMES]
    p = np.where(band >= 0, np.take(pr, np.maximum(band, 0)), 0)
    draws.append((R.w * p).sum() / 11)
print("coverage marks/paper with calibration uncertainty: mean %.1f, 95%% %.1f-%.1f" % (np.mean(draws), *np.quantile(draws, [.025, .975])))
print("questions per band 2016-26 (share):", pd.Series(band).value_counts(normalize=True).sort_index().round(3).to_dict())

# recycled families: EE + EC/IN/CE nodes, edges sim >= 0.40, connected components with >=2 EE questions in distinct years
V = sp.load_npz("a1_V.npz"); n = len(ee)
Sm = (V @ V.T).tocsr(); Sm.data[Sm.data < 0.40] = 0; Sm.setdiag(0); Sm.eliminate_zeros()
k, lab = connected_components(Sm, directed=False); ee["fam"] = lab[:n]; ot["fam"] = lab[n:]
F = ee.groupby("fam").agg(size=("q", "size"), years=("year", lambda y: sorted(set(y))), t=("t", lambda x: x.mode()[0]),
                          marks=("marks", "sum"), txt=("text", lambda x: x.iloc[-1][:120].replace("\n", " ")))
F["oth"] = ot.groupby("fam").size().reindex(F.index).fillna(0).astype(int)
F["ny"] = F.years.map(len); F = F[F.ny >= 2].sort_values(["ny", "size"], ascending=False)
print("\n== Recycled families (sim>=0.40 components, EE in >=2 distinct years) ==", len(F), "families;", (F.ny >= 3).sum(), "with >=3 years; biggest", F["size"].max())
for _, r in F.head(30).iterrows():
    print(f"{r.ny} yrs | {r['size']} EE qs + {r.oth} other | {r.t} | {','.join(str(y) for y in r.years)} | {r.txt}")
ee.to_pickle("a1_ee.pkl")
