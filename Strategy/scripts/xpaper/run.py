import json, re, collections, math
import numpy as np, pandas as pd
from scipy.stats import chi2_contingency
from scipy.spatial.distance import jensenshannon
import mathcls as mc, eeclassify as ec
P = ["EE", "EC", "IN", "ME", "CE", "CH"]
TOP = ["Calculus", "Linear Algebra", "Probability & Statistics", "Complex Variables", "Differential Equations", "Vector Calculus", "Numerical Methods", "Transforms"]
COMM = ["modulation", "!am", "!fm", "noise", "channel", "bits", "entropy", "antenna", "waveguide", "qpsk", "bpsk", "pcm", "snr", "carrier", "sideband", "receiver", "transmitter", "bitrate", "symbol", "matchedfilter", "randomprocess", "powerspectraldensity", "autocorrelation"]
SENS = ["straingauge", "thermocouple", "rtd", "thermistor", "lvdt", "piezo", "flowmeter", "orifice", "venturi", "rotameter", "accelerometer", "optical", "laser", "fiber", "fibre", "photodiode", "spectro", "!ph", "chromatograph", "transducer", "sensor", "wavelength", "lens", "refractive"]
def kwn(lst): return [(re.sub(r"[^a-z0-9]", "", k.lstrip("!")), k.startswith("!")) for k in lst]
COMM, SENS = kwn(COMM), kwn(SENS)
def has(lst, text):
    n = ec.norm(text); w = re.sub(r"[^a-z0-9]+", " ", text.lower())
    return sum(ec.hits(k, n, w) for k, _ in lst)
out = {}
allrows = []
for p in P:
    rows = json.load(open(f"q_{p}.json", encoding="utf-8"))
    for r in rows:
        r["paper"] = p
        t = r["text"][:900]
        if r["section"] == "GA":
            r["cat"] = "GA"; continue
        is_m, top, m, o = mc.classify(t, p)
        if is_m:
            r["cat"], r["mtop"] = "MATH", top; continue
        r["cat"] = "CORE"
        if p in ("EC", "IN", "EE"):
            s, tp, conf, _ = ec.classify(t)
            sc = ec.score(t)[s][0] if s else 0
            tag = None
            if p == "EC" and has(COMM, t) >= 2: tag = "EC-only (Communications)"
            if p == "IN" and has(SENS, t) >= 1: tag = "IN-only (Sensors/Optics)"
            r["eesub"], r["eetop"], r["eesc"], r["eeconf"] = (tag, None, sc, conf) if tag else (s, tp, sc, conf)
    allrows += rows
json.dump(allrows, open("all_rows.json", "w", encoding="utf-8"), ensure_ascii=False)
df = pd.DataFrame(allrows)
df["nsets"] = df.groupby(["paper", "year"])["set"].transform("nunique")
print("== coverage: sets & questions per paper")
print(df.groupby("paper").agg(years=("year", "nunique"), sets=("set", "nunique"), qs=("q", "size"), y0=("year", "min"), y1=("year", "max")))
print("== Maths & GA counts per paper (all sets)")
print(pd.crosstab(df.paper, df.cat, margins=True))
print("== Maths Qs per set by paper, year (avg per set)")
ms = df[df.cat == "MATH"].groupby(["paper", "year"]).size() / df.groupby(["paper", "year"])["set"].nunique()
print(ms.unstack(0).round(1).to_string())
print("== GA per set by paper/year")
gs = df[df.cat == "GA"].groupby(["paper", "year"]).size() / df.groupby(["paper", "year"])["set"].nunique()
print(gs.unstack(0).round(1).to_string())
mt = pd.crosstab(df[df.cat == "MATH"].paper, df[df.cat == "MATH"].mtop).reindex(columns=TOP, fill_value=0)
mt.to_csv("math_topic_counts.csv")
print("== maths topic counts (detected)"); print(mt)
print("== maths topic share %"); print((mt.div(mt.sum(1), axis=0) * 100).round(1))
# marks-weighted too
mm = df[df.cat == "MATH"].pivot_table(index="paper", columns="mtop", values="marks", aggfunc="sum").reindex(columns=TOP, fill_value=0).fillna(0)
print("== maths marks"); print(mm)
T7 = TOP[:7]
ee = mt.loc["EE", T7].values.astype(float)
print("== similarity to EE (7 common topics; counts)")
for p in P[1:]:
    v = mt.loc[p, T7].values.astype(float)
    cos = v @ ee / np.linalg.norm(v) / np.linalg.norm(ee)
    js = jensenshannon(v / v.sum(), ee / ee.sum(), base=2)
    tab = np.vstack([ee, v]); tab = tab[:, tab.sum(0) > 0]
    chi, pv, dof, _ = chi2_contingency(tab)
    # Cramer's V
    V = math.sqrt(chi / tab.sum() / (min(tab.shape) - 1))
    print(f"{p}: n={int(v.sum())} cos={cos:.3f} JSdist={js:.3f} chi2={chi:.1f} dof={dof} p={pv:.3g} V={V:.2f}")
# overall chi-square across papers with enough data
tab = mt.loc[["EE", "EC", "IN", "CE"], T7].values
chi, pv, dof, _ = chi2_contingency(tab); print("4-paper chi2", round(chi, 1), dof, pv)
# standardized residuals EC/IN/CE vs EE per topic
for p in ["EC", "IN", "CE", "ME", "CH"]:
    tab = np.vstack([mt.loc["EE", T7], mt.loc[p, T7]]).astype(float)
    chi, pv, dof, exp = chi2_contingency(tab)
    res = (tab - exp) / np.sqrt(exp)
    print(p, "adj resid (paper row):", dict(zip(T7, res[1].round(2))))
# recent window 2016+
r16 = df[(df.cat == "MATH") & (df.year >= 2016)]
mt16 = pd.crosstab(r16.paper, r16.mtop).reindex(columns=TOP, fill_value=0)
print("== maths topic counts 2016+"); print(mt16)
ee16 = mt16.loc["EE", T7].values.astype(float)
for p in ["EC", "IN", "CE"]:
    v = mt16.loc[p, T7].values.astype(float)
    print(p, "2016+ cos=%.3f JS=%.3f" % (v @ ee16 / np.linalg.norm(v) / np.linalg.norm(ee16), jensenshannon(v / v.sum(), ee16 / ee16.sum(), base=2)))
# bootstrap CI for JS distance EC vs EE etc
rng = np.random.default_rng(0)
for p in ["EC", "IN", "CE"]:
    a = df[(df.cat == "MATH") & (df.paper == "EE")].mtop.values; b = df[(df.cat == "MATH") & (df.paper == p)].mtop.values
    js = []
    for _ in range(2000):
        x = pd.Series(rng.choice(a, len(a))).value_counts().reindex(T7, fill_value=0).values + .5
        y = pd.Series(rng.choice(b, len(b))).value_counts().reindex(T7, fill_value=0).values + .5
        js.append(jensenshannon(x / x.sum(), y / y.sum(), base=2))
    print(p, "JS bootstrap 95% CI", np.percentile(js, [2.5, 97.5]).round(3))
