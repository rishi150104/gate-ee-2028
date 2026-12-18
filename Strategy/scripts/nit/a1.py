import numpy as np, pandas as pd, scipy.stats as st, statsmodels.formula.api as smf
from data import *
rng = np.random.default_rng(1)
df = pd.DataFrame(C, columns="inst prog type pool r1o r1e lo lor le ler".split())
df["tier"] = df.inst.map(tier); del C
print("n programmes with R1 OPEN:", len(df), "| institutes:", df.inst.nunique())
print(df.groupby("type").size().to_dict(), df.groupby("tier").size().to_dict(), df.groupby("pool").size().to_dict())

def boot(x, f=np.mean, B=10000):
    x = np.asarray(x); b = [f(rng.choice(x, len(x))) for _ in range(B)]
    return np.percentile(b, [2.5, 97.5])

# 1 round drop
df["drop"] = df.r1o - df.lo
d = df["drop"]
print("\n[drop R1->last regular OPEN] mean %.1f median %.1f CI %s, range %d-%d, zero-drop %d/%d" %
      (d.mean(), d.median(), boot(d).round(1), d.min(), d.max(), (d == 0).sum(), len(d)))
print(" pct of R1: median %.1f%%" % (100 * (d / df.r1o).median()))
for g in ["tier", "type"]:
    print(" by", g, df.groupby(g)["drop"].agg(["mean", "median", "count"]).round(1).to_dict("index"))
print(" KW drop~type p=%.3g" % st.kruskal(*[g["drop"] for _, g in df.groupby("type")]).pvalue)
print(" KW drop~tier p=%.3g" % st.kruskal(*[g["drop"] for _, g in df.groupby("tier")]).pvalue)
r = st.spearmanr(df.r1o, d); print(" spearman drop vs R1: rho %.2f p %.3g" % (r.correlation, r.pvalue))
m = smf.ols("drop ~ r1o", df).fit(); print(" OLS drop = %.1f + %.3f*R1, p=%.3g R2=%.2f" % (*m.params, m.pvalues.iloc[1], m.rsquared))
print(" last round distribution:", df.lor.value_counts().to_dict())
# zero-drop programmes = filled/locked in R1 (low demand, all non-top)
z = df[d == 0]; print(" zero-drop list:", list(zip(z.inst, z.prog, z.r1o)))
nz = df[d > 0]; print(" drop among those that moved: mean %.1f median %.1f CI %s" % (nz["drop"].mean(), nz["drop"].median(), boot(nz["drop"]).round(1)))

# 2 EWS gap
e = df.dropna(subset=["r1e"]); g = e.r1o - e.r1e
print("\n[EWS gap R1] n %d median %.0f mean %.1f CI %s ; EWS>=OPEN %d ; wilcoxon p %.2g" %
      (len(g), g.median(), g.mean(), boot(g).round(1), (g <= 0).sum(), st.wilcoxon(g[g != 0]).pvalue))
el = df.dropna(subset=["le"]); gl = el.lo - el["le"]
print("[EWS gap last] n %d median %.0f mean %.1f ; EWS>=OPEN %d" % (len(gl), gl.median(), gl.mean(), (gl <= 0).sum()))
print(" no EWS seat at all in R1-R3:", df.r1e.isna().sum(), "of", len(df))
print(" EWS gap by tier", e.assign(g=g).groupby("tier").g.median().to_dict(), "by type", e.assign(g=g).groupby("type").g.median().to_dict())
print(" R1 OPEN -> last EWS gap: median %.0f mean %.1f" % ((el.r1o - el["le"]).median(), (el.r1o - el["le"]).mean()))

# 3 tier / type / pool effects on R1 cutoff
print("\n[R1 by tier]", df.groupby("tier").r1o.agg(["median", "mean", "count"]).round(0).to_dict("index"))
print(" KW tier p=%.2g" % st.kruskal(*[g.r1o for _, g in df.groupby("tier")]).pvalue)
for t in ["top", "old", "new"]:
    print("  ", t, "median CI", boot(df[df.tier == t].r1o, np.median).round(0))
print("[R1 by type]", df.groupby("type").r1o.agg(["median", "count"]).to_dict("index"), "KW p=%.2g" % st.kruskal(*[g.r1o for _, g in df.groupby("type")]).pvalue)
print("[R1 by pool]", df.groupby("pool").r1o.agg(["median", "count"]).to_dict("index"))
core = df[df.type == "core"]
print("[core only R1 by pool]", core.groupby("pool").r1o.agg(["median", "mean", "count"]).round(0).to_dict("index"))
print(" core E vs non-E MWU p=%.3g" % st.mannwhitneyu(core[core.pool == "E"].r1o, core[core.pool != "E"].r1o).pvalue)
m2 = smf.ols("r1o ~ C(tier, Treatment('top')) + C(type, Treatment('core'))", df).fit()
print(m2.params.round(1).to_dict(), "R2 %.2f adjR2 %.2f" % (m2.rsquared, m2.rsquared_adj))
print(" pvals", m2.pvalues.round(4).to_dict())
m3 = smf.ols("r1o ~ C(tier, Treatment('top')) + C(type, Treatment('core')) + C(pool, Treatment('E'))", df).fit()
print(" +pool", m3.params.round(1).to_dict(), "adjR2 %.2f" % m3.rsquared_adj, "F-test pool p=%.3g" % m3.compare_f_test(m2)[1])
# top-NIT core vs old-NIT core
print(" core top median", core[core.tier == "top"].r1o.median(), "old", core[core.tier == "old"].r1o.median(), "new", core[core.tier == "new"].r1o.median())
# opening-closing spread
df.to_pickle("df.pkl")
