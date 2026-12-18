"""A5: survival / hazard analysis of microtopic reappearance (EE core, microtopics from ocr_text/scripts/microtopics.py)."""
import re, json, numpy as np, pandas as pd
import statsmodels.formula.api as smf
from scipy import stats
from common import REPO

src = open(REPO + "/ocr_text/scripts/microtopics.py", encoding="utf-8").read()
ns = {}; exec(src[: src.index("norm = lambda")], ns)          # only the rule table M; the module itself writes files
M = ns["M"]
norm = lambda t: re.sub(r"[^a-z0-9]", "", t.lower()); words = lambda t: re.sub(r"[^a-z0-9]+", " ", t.lower())
def match(kws, n, w): return any(re.search(rf"\b{k}\b", w) if len(k) < 5 else k in n for k in map(norm, kws) if k)
OTHER = "Other / mixed (no keyword match)"
rows = [r for r in json.load(open(REPO + "/ocr_text/classified.json", encoding="utf-8")) if r["subject"] != "General Aptitude"]
for r in rows:
    n, w = norm(r["text"][:900]), words(r["text"][:900])
    r["micro"] = next((mt for mt, kws in M.get(r["subject"], {}).get(r["topic"], []) if match(kws, n, w)), OTHER)
D = pd.DataFrame(rows); D = D[D.micro != OTHER]; D["mt"] = D.subject + " | " + D.micro
YEARS = list(range(2007, 2027)); NS = pd.DataFrame(rows).groupby("year").set.nunique().reindex(YEARS)
A = pd.crosstab(D.mt, D.year).reindex(columns=YEARS, fill_value=0) > 0           # appeared in year (any session)
Aw = (D.groupby(["mt", "year"]).set.nunique() / D.groupby("year").set.nunique().reindex(YEARS).fillna(1).rename_axis("year")).unstack().reindex(index=A.index, columns=YEARS).fillna(0)
nS = pd.DataFrame(rows).groupby("year").set.nunique(); Aw = Aw.mul(1, axis=1); Aw = (pd.crosstab([D.mt], [D.year, D.set]) > 0).T.groupby(level=0).mean().T.reindex(index=A.index, columns=YEARS, fill_value=0)
# Aw = share of the year's sessions that asked the microtopic (single-paper units, so multi-session years do not inflate rates)
nsets = pd.DataFrame(rows).groupby("year").size() / 55   # exposure: core questions in the year / 55 (sessions, and the longer 2007-09 papers)
marks16 = D[D.year >= 2016].groupby("mt").apply(lambda g: (g.marks / g.year.map(NS)).sum() / 11, include_groups=False)
print("microtopics:", len(A), "| questions matched:", len(D), "of", len(rows))

# --- Kaplan-Meier of gap to next appearance, by frequency class (rate over 2007-26)
rate = A.mean(axis=1)
cls = pd.cut(rate, [0, 0.3, 0.6, 1.01], labels=["rare (<30% of years)", "mid (30-60%)", "frequent (>60%)"])
def km(durs, ev):
    durs, ev = np.asarray(durs), np.asarray(ev); out = []; S = 1.0
    for t in sorted(set(durs[ev == 1])):
        n = (durs >= t).sum(); d = ((durs == t) & (ev == 1)).sum(); S *= 1 - d / n; out.append((t, S, n))
    return out
gaps = []
for mt, row in A.iterrows():
    yrs = [y for y, a in row.items() if a]
    for a, b in zip(yrs, yrs[1:]): gaps.append((mt, b - a, 1))
    if yrs: gaps.append((mt, 2026 - yrs[-1] + 0.5, 0)) if yrs[-1] < 2026 else None   # censored at end of follow-up
G = pd.DataFrame(gaps, columns=["mt", "gap", "ev"]); G["cls"] = G.mt.map(cls)
print("\n== Kaplan-Meier: P(still not re-asked) after k years, by frequency class ==")
for c, g in G.groupby("cls", observed=True):
    k = dict((t, S) for t, S, n in km(g.gap, g.ev)); s = lambda x: min([v for t, v in k.items() if t <= x] or [1.0])
    med = next((t for t, S, n in km(g.gap, g.ev) if S <= 0.5), np.nan)
    print(f"{c}: gaps {len(g)} ({g.ev.sum()} events) S(1)={s(1):.2f} S(2)={s(2):.2f} S(3)={s(3):.2f} S(5)={s(5):.2f} median gap {med}")
# log-rank-style check of memorylessness inside each class: discrete hazard by gap length
print("\n== Empirical discrete hazard h(k) = P(re-asked k years after last | not before) ==")
H = []
for mt, row in A.iterrows():
    last = None
    for y in YEARS:
        if last is not None: H.append((mt, y, y - last, int(row[y])))
        if row[y]: last = y
H = pd.DataFrame(H, columns=["mt", "year", "since", "y"]); H["cls"] = H.mt.map(cls)
print(H.assign(k=H.since.clip(upper=5)).pivot_table(index="cls", columns="k", values="y", aggfunc="mean", observed=True).round(2).to_string())

# --- discrete-time logistic hazard with covariates known at time t
def features(H, A, upto):
    """long-run rate = smoothed appearance rate in years strictly before 'year' (Jeffreys, from 2007)."""
    cum = Aw.T.cumsum().shift(1).fillna(0).T; nyr = pd.Series(range(len(YEARS)), index=YEARS)
    H = H.copy(); H["lr"] = [(cum.loc[m, y] + 0.5) / (nyr[y] + 1) for m, y in zip(H.mt, H.year)]
    H["llr"] = np.log(H.lr / (1 - H.lr)); H["ls"] = np.log(H.since); H["k"] = H.since.clip(upper=4).astype(str)
    r10 = Aw.T.rolling(10, min_periods=1).sum().shift(1).fillna(0).T; n10 = pd.Series([min(10, i) for i in range(len(YEARS))], index=YEARS)
    H["lr10"] = [(r10.loc[m, y] + 0.5) / (n10[y] + 1) for m, y in zip(H.mt, H.year)]; H["llr10"] = np.log(H.lr10 / (1 - H.lr10))
    H["sets"] = np.log(H.year.map(nsets)); return H
F = features(H[H.year >= 2015], A, 2026)   # >= 8 years of history, so the long-run rate is not noise-attenuated
base = smf.logit("y ~ llr + sets", F).fit(disp=0, cov_type="cluster", cov_kwds={"groups": pd.factorize(F.mt)[0]})
mem1 = smf.logit("y ~ llr + sets + ls", F).fit(disp=0, cov_type="cluster", cov_kwds={"groups": pd.factorize(F.mt)[0]})
mem2 = smf.logit("y ~ llr + sets + C(k)", F).fit(disp=0, cov_type="cluster", cov_kwds={"groups": pd.factorize(F.mt)[0]})
print("\n== Hazard models (2015-26, n=%d microtopic-years, cluster-robust SE by microtopic) ==" % len(F))
for nm, m in (("base: logit-rate + log(sessions)", base), ("+ log(years since last)", mem1), ("+ years-since dummies", mem2)):
    print(nm, "| AIC %.1f" % m.aic, "|", "; ".join(f"{k} {v:+.3f} (p {p:.3g})" for k, v, p in zip(m.params.index, m.params, m.pvalues)))
lr = 2 * (mem2.llf - base.llf); print("LR test memory dummies vs base: chi2 %.2f df %d p %.3g (naive, ignores clustering)" % (lr, mem2.df_model - base.df_model, stats.chi2.sf(lr, mem2.df_model - base.df_model)))
wald = mem2.wald_test(" , ".join(f"{c} = 0" for c in mem2.params.index if c.startswith("C(k)")), scalar=True)
print("cluster-robust Wald test of the memory dummies: chi2 %.2f p %.3g" % (wald.statistic, wald.pvalue))

# --- rolling-origin 2-year-ahead backtest (forecast year t from data <= t-2), Brier
def predict2(model, Ftr_end, A, t):
    """P(appear in t) given data up to t-2: mixture over appearance in t-1 (single-session year assumed)."""
    out = {}
    cum = Aw.loc[:, :t - 2].sum(axis=1); n = t - 2 - 2007 + 1
    for mt in A.index:
        yrs = [y for y in YEARS if y <= t - 2 and A.loc[mt, y]]
        if not yrs: continue
        lr1 = (cum[mt] + 0.5) / (n + 1); s1 = t - 1 - yrs[-1]
        c10 = Aw.loc[mt, t - 11:t - 2].sum(); c10b = Aw.loc[mt, t - 10:t - 2].sum()   # windows ending t-2 (for t-1) and t-2..t-10 (+ t-1)
        lg = lambda p: np.log(p / (1 - p))
        e1, e2 = np.log(nsets.get(t - 1, 1.0)), np.log(nsets.get(t, 1.0))
        d = lambda since, lr, l10, e: pd.DataFrame({"llr": [lg(lr)], "llr10": [lg(l10)], "sets": [e], "ls": [np.log(since)], "k": [str(min(since, 4))]})
        p1 = float(model.predict(d(s1, lr1, (c10 + 0.5) / 11, e1)).iloc[0])
        lr_a = (cum[mt] + 1.5) / (n + 2); lr_b = (cum[mt] + 0.5) / (n + 2)
        p2 = p1 * float(model.predict(d(1, lr_a, (c10b + 1.5) / 11, e2)).iloc[0]) + (1 - p1) * float(model.predict(d(s1 + 1, lr_b, (c10b + 0.5) / 11, e2)).iloc[0])
        out[mt] = (p2, lr1, (Aw.loc[mt, max(2007, t - 11):t - 2].sum() + 0.5) / (len(range(max(2007, t - 11), t - 1)) + 1))
    return out
bt = []
for t in range(2018, 2027):
    Ftr = F[F.year <= t - 2]; g = pd.factorize(Ftr.mt)[0]
    mb = smf.logit("y ~ llr + sets", Ftr).fit(disp=0); mm = smf.logit("y ~ llr + sets + C(k)", Ftr).fit(disp=0)
    mr = smf.logit("y ~ llr + llr10 + sets", Ftr).fit(disp=0) if t - 2 >= 2018 else mb   # before 2017 the 10-yr and all-years rates coincide
    pb, pm, pr = predict2(mb, t - 2, A, t), predict2(mm, t - 2, A, t), predict2(mr, t - 2, A, t)
    for mt in pb:
        y = int(A.loc[mt, t]); bt.append((t, mt, y, pb[mt][0], pm[mt][0], pr[mt][0], pb[mt][1], pb[mt][2]))
B = pd.DataFrame(bt, columns=["t", "mt", "y", "p_base", "p_mem", "p_recent", "rate_all", "rate_10"])
B = B[B.t.map(nsets) == 1] if False else B
br = {c: ((B[c] - B.y) ** 2).mean() for c in ("p_base", "p_mem", "p_recent", "rate_all", "rate_10")}
B["clim"] = B.y.groupby(B.t).transform("mean")  # oracle climatology: that year's overall hit rate
print("reference Brier, same-year overall rate (oracle, no microtopic info): %.4f" % ((B.clim - B.y) ** 2).mean())
print("Brier on single-session targets 2018-26:", {c: round(((B[c] - B.y) ** 2)[B.t >= 2018].mean(), 4) for c in ("p_base", "p_mem", "p_recent", "rate_all", "rate_10")})
B["bin"] = pd.cut(B.p_base, [0, .2, .3, .4, .5, .6, .8, 1])
print("calibration of p_base:", B.groupby("bin", observed=True).agg(n=("y", "size"), pred=("p_base", "mean"), obs=("y", "mean")).round(3).to_string())
print("\n== Backtest 2018-26 (2-yr ahead), Brier ==", {k: round(v, 4) for k, v in br.items()}, "n", len(B))
for c in ("p_mem", "p_recent", "rate_all", "rate_10"):
    d = ((B[c] - B.y) ** 2 - (B.p_base - B.y) ** 2).groupby(B.t).mean()
    print(f"{c} minus base, per-year mean diff {d.mean():+.4f} (se {d.std(ddof=1)/np.sqrt(len(d)):.4f})")
print("note: 2016/2017 have two sessions; base model includes log(sessions)")

# --- 2028 forecast, top 60 microtopics by 2016-26 marks
fin = smf.logit("y ~ llr + sets", F).fit(disp=0); finm = smf.logit("y ~ llr + llr10 + sets", F).fit(disp=0)
print("recent-rate model:", smf.logit("y ~ llr + llr10 + sets", F).fit(disp=0, cov_type="cluster", cov_kwds={"groups": pd.factorize(F.mt)[0]}).summary2().tables[1].round(3).to_string())
P28 = predict2(fin, 2026, A, 2028); P28m = predict2(finm, 2026, A, 2028)
top = marks16.sort_values(ascending=False).head(60)
R = pd.DataFrame([(mt.split(" | ")[0], mt.split(" | ")[1], top[mt], int(A.loc[mt, 2016:].sum()), max(y for y in YEARS if A.loc[mt, y]),
                   P28[mt][0], P28m[mt][0], (Aw.loc[mt].sum() + 0.5) / 21, (Aw.loc[mt, 2017:].sum() + 0.5) / 11) for mt in top.index],
                 columns=["subject", "microtopic", "marks16_26", "yrs_of_11", "last", "P2028_logit", "P2028_logit_recent", "P2028_rate_all", "P2028_rate_10"])
pd.set_option("display.width", 250); pd.set_option("display.max_colwidth", 70)
print(R.round(2).to_string()); R.to_csv("a5_p2028.csv", index=False)

# --- check: 2028 probabilities vs observed frequency in the single-session era 2018-26
obs = A.loc[top.index, 2018:2026].mean(axis=1).values
print("\ntop-60 mean P2028 %.3f vs observed 2018-26 single-session frequency %.3f (sum of P2028 = expected count %.1f of 60)"
      % (R.P2028_rate_all.mean(), obs.mean(), R.P2028_rate_all.sum()))
# all-microtopic check: expected number of distinct microtopics in a single paper vs observed 2018-26
allp = np.array([(Aw.loc[m].sum() + 0.5) / 21 for m in P28])
print("expected distinct (matched) microtopics in a 2028 paper %.1f; observed 2018-26 mean %.1f" % (allp.sum(), A.loc[:, 2018:2026].sum().mean()))
