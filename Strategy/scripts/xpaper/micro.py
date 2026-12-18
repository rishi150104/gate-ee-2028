import json, re, collections, math, warnings
import numpy as np, pandas as pd, statsmodels.api as sm
warnings.filterwarnings("ignore")
R = "C:/Users/Prince MSI1/Desktop/New folder/GATE EE/ocr_text/"
src = open(R + "scripts/microtopics.py", encoding="utf-8").read()
ns = {}; exec(src[:src.index("norm = lambda")], ns); M = ns["M"]
norm = lambda t: re.sub(r"[^a-z0-9]", "", t.lower())
words = lambda t: re.sub(r"[^a-z0-9]+", " ", t.lower())
def match(kws, n, w): return any(re.search(rf"\b{k}\b", w) if len(k) < 5 else k in n for k in map(norm, kws) if k)
rows = [r for r in json.load(open(R + "classified.json", encoding="utf-8")) if r["subject"] != "General Aptitude"]
OTHER = "Other / mixed"
for r in rows:
    n, w = norm(r["text"][:900]), words(r["text"][:900])
    r["micro"] = next((mt for mt, kws in M.get(r["subject"], {}).get(r["topic"], []) if match(kws, n, w)), OTHER)
df = pd.DataFrame(rows)
nsets = df.groupby("year")["set"].nunique()
years = sorted(nsets.index)
df["w"] = df.marks / df.year.map(nsets)  # marks per paper-equivalent
key = ["subject", "topic", "micro"]
g = df[df.micro != OTHER].groupby(key)
yrmarks = df[df.micro != OTHER].pivot_table(index=key, columns="year", values="w", aggfunc="sum").reindex(columns=years, fill_value=0).fillna(0)
hl = 4.0; wts = np.array([0.5 ** ((2026 - y) / hl) for y in years])
res = pd.DataFrame({
  "q_all": g.size(), "q16": df[(df.micro != OTHER) & (df.year >= 2016)].groupby(key).size(),
  "avg16": yrmarks[[y for y in years if y >= 2016]].mean(1),
  "ewma": (yrmarks.values * wts).sum(1) / wts.sum(),
  "yrs16": (yrmarks[[y for y in years if y >= 2016]] > 0).sum(1),
  "last": g.year.max(), "r3": (yrmarks[[2024, 2025, 2026]] > 0).sum(1),
  "first": g.year.min()}).fillna(0)
res["p_appear"] = (res.yrs16 + 1) / (11 + 2)
# Poisson trend on yearly question counts (offset = sets)
cnt = df[df.micro != OTHER].pivot_table(index=key, columns="year", values="q", aggfunc="count").reindex(columns=years, fill_value=0).fillna(0)
X = sm.add_constant(np.array(years) - 2016.5); off = np.log(nsets.reindex(years).values)
sl, pv = [], []
for k, c in cnt.iterrows():
    try:
        f = sm.GLM(c.values, X, family=sm.families.Poisson(), offset=off).fit(); sl.append(f.params[1]); pv.append(f.pvalues[1])
    except Exception: sl.append(np.nan); pv.append(np.nan)
res["trend"] = sl; res["trend_p"] = pv
res["score"] = 0.5 * res.avg16 + 0.5 * res.ewma
res = res.sort_values("score", ascending=False)
pd.set_option("display.width", 250); pd.set_option("display.max_rows", 300); pd.set_option("display.max_colwidth", 55)
out = res.reset_index()
out["sub"] = out.subject.str.replace("Electrical & Electronic ", "").str[:14]
print("n micro", len(out), "other share", (df.micro == OTHER).mean().round(3))
print(out[["sub", "micro", "q_all", "q16", "yrs16", "r3", "last", "avg16", "ewma", "p_appear", "trend", "trend_p"]].head(45).round(2).to_string())
print("\n== top by repetition (q_all)")
print(out.sort_values("q_all", ascending=False)[["sub", "micro", "q_all", "yrs16", "last"]].head(15).to_string())
print("\n== asked in all 3 of 2024-26")
print(out[out.r3 == 3][["sub", "micro", "q16", "avg16"]].to_string())
print("\n== never since 2016 (last<2016)")
print(out[out["last"] < 2016][["sub", "micro", "q_all", "first", "last"]].sort_values("q_all", ascending=False).to_string())
print("\n== significant trends p<0.05")
print(out[out.trend_p < 0.05][["sub", "micro", "q_all", "trend", "trend_p", "last"]].sort_values("trend").to_string())
top40 = out.head(40); print("\ntop40 expected marks sum", top40.score.sum().round(1), "avg16 sum", top40.avg16.sum().round(1), "of core", (df[df.year >= 2016].groupby('year').w.sum().mean()).round(1))
out.to_csv("micro_rank.csv", index=False)
# concepts.json
c = json.load(open(R + "concepts.json", encoding="utf-8"))
print("\nconcepts.json top 15:", [(x["c"], x["years"], x["q"]) for x in c[:15]])
