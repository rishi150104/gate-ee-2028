"""Cross-analysis: GATE marks/score/AIR (PSU_Guide_EE.md) x IIT cutoffs (iit_stats.py data) x PYQs (classified.json)."""
import json, sys, numpy as np, pandas as pd
from scipy import stats
src = open(sys.argv[1], encoding="utf-8").read(); exec(src[:src.index("out = []")])   # loads cut, pl, df, YEARS, marks, score
REPO = sys.argv[2]
rng = np.random.default_rng(7)
def H(t): print(f"\n======== {t} ========")

# ---- marks -> AIR and score -> AIR tables (PSU_Guide_EE.md) ----
AIR = [1, 10, 50, 100, 200, 300, 500, 1000, 2000, 5000]
MK = {2022: [92.67, 88, 79.7, 78.1, 74.8, 71.5, 68.1, 62.0, 54.8, 41.5], 2023: [66, 60.7, 53.7, 50.3, 46.7, 44.9, 41.3, 36.7, 31.3, 24.5],
      2024: [77, 72.2, 64.7, 59.9, 56.5, 53.0, 49.4, 44.0, 37.6, 29.5], 2025: [81.67, 76.5, 69.1, 64.8, 60.3, 57.7, 53.6, 47.5, 40.7, 30.8],
      2026: [92, 82, 71.4, 66.2, 61.3, 57.9, 55.1, 48.8, 43.2, 35.3]}
SC = {2022: [None, 970, 872, 855, 819, 784, 755, 689, 611, 467], 2023: [None, 959, 839, 782, 720, 690, 629, 549, 450, 342],
      2024: [None, 962, 863, 800, 755, 709, 662, 591, 507, 400], 2025: [None, 958, 871, 820, 767, 736, 688, 616, 535, 419],
      2026: [None, 975, 853, 793, 735, 697, 666, 593, 528, 438]}
APPEARED = {2022: 69734, 2023: 55292, 2024: 59599, 2025: 67701, 2026: 65801}
M = pd.DataFrame(MK, index=AIR); S = pd.DataFrame(SC, index=AIR).iloc[1:].astype(float)

H("A1 Which currency is stable across years: marks, score or percentile?")
cvm = (M.std(axis=1) / M.mean(axis=1)).iloc[1:]; cvs = S.std(axis=1) / S.mean(axis=1)
print(pd.DataFrame({"marks_mean": M.mean(axis=1).iloc[1:], "marks_sd": M.std(axis=1).iloc[1:], "cv_marks": cvm,
                    "score_mean": S.mean(axis=1), "score_sd": S.std(axis=1), "cv_score": cvs}).round(3).to_string())
print(f"median CV: marks {cvm.median():.3f}, score {cvs.median():.3f} -> score is {cvm.median() / cvs.median():.1f}x more stable")

H("A2 log(AIR) vs marks per year: ranks per mark and difficulty")
fits = {}
for y in MK:
    m = np.array(MK[y][1:]); a = np.log(AIR[1:]); sl, ic, r, *_ = stats.linregress(m, a); fits[y] = (sl, ic)
    print(f"{y}: log AIR = {ic:.2f} {sl:+.4f}*marks (r2 {r * r:.3f}); one mark = {(np.exp(-sl) - 1) * 100:.1f}% fewer ranks; "
          f"marks for AIR 100 = {(np.log(100) - ic) / sl:.1f}, AIR 300 = {(np.log(300) - ic) / sl:.1f}")
# marginal ranks per mark near AIR 100-500 via interpolation of average table
avgm = M.mean(axis=1)
for lo, hi in ((10, 50), (50, 100), (100, 200), (200, 300), (300, 500), (500, 1000), (1000, 2000)):
    print(f"AIR {lo}-{hi}: {avgm[lo] - avgm[hi]:.1f} marks -> {(hi - lo) / (avgm[lo] - avgm[hi]):.0f} ranks per mark")
print("score points per raw mark by year:", {y: round(550 / (YEARS[y][1] - YEARS[y][0]), 1) for y in YEARS})
print("percentile of AIR 100/300/1000 (avg appeared %.0f):" % np.mean(list(APPEARED.values())),
      [f"{100 * (1 - a / np.mean(list(APPEARED.values()))):.2f}" for a in (100, 300, 1000)])

H("A3 What makes a year hard? Mt vs paper features 2022-2026 (n=5, descriptive only)")
Q = pd.DataFrame(json.load(open(f"{REPO}/ocr_text/classified.json", encoding="utf-8")))
Q["mcq"] = Q.text.str.contains(r"\(A\).*\(B\)", regex=True)
Q["len"] = Q.text.str.len()
SUB = {"Engineering Mathematics": "Maths", "Electric Circuits": "Circuits", "Electrical Machines": "Machines", "Signals & Systems": "S&S",
       "Power Systems": "PS", "Control Systems": "Control", "Analog Electronics": "Analog", "Power Electronics": "PE",
       "Electromagnetic Fields": "EMF", "Digital Electronics": "Digital", "Electrical & Electronic Measurements": "Meas", "General Aptitude": "GA"}
Q["s"] = Q.subject.map(SUB)
R = Q[Q.year.between(2022, 2026)]
feat = R.groupby("year").apply(lambda g: pd.Series({"nat_share": 1 - g.mcq.mean(), "median_len": g[g.section == "CORE"].len.median(),
                               **{s: g[g.s == s].marks.sum() for s in ["Maths", "Circuits", "S&S", "Machines", "PE", "Analog", "Control", "PS"]}}), include_groups=False)
feat["Mt"] = [YEARS[y][1] for y in feat.index]; feat["topper"] = [MK[y][0] for y in feat.index]
print(feat.round(2).to_string())
for c in feat.columns[:-2]:
    r = stats.spearmanr(feat[c], feat.Mt)[0]; print(f"  Spearman {c:10s} vs Mt: {r:+.2f}")

H("A4 IIT courses: AIR and percentile needed (last round, General) via 5-year score->AIR curve")
sa = S.mean(axis=1)  # score at AIR (avg)
def air_for(sc):  # interpolate log AIR on score
    xs = sa.values[::-1]; ys = np.log(np.array(sa.index[::-1], float)); return float(np.exp(np.interp(sc, xs, ys)))
g = cut.dropna(subset=["gen_last"]).copy()
g["air"] = g.gen_last.map(air_for); g["avg_marks"] = g.gen_last.map(lambda s: np.mean([marks(s, y) for y in YEARS]))
for lab, sub in (("all 147", g), ("Great/Good targets", g[(g.iit+"|"+g.course).isin(["Hyderabad|Micro&VLSI", "Hyderabad|AI", "Hyderabad|Smart Mobility", "Madras|EE2 PS&PE", "Madras|EE7 Control&Opt", "Jodhpur|AI", "Guwahati|Power Engg", "Guwahati|SP&ML", "Delhi|EES Power",
                                                                        "Madras|EE4 ESDI", "Madras|EE6 IC&S", "Kanpur|Power Engg", "Kanpur|Control&Automation"])])):
    print(lab, "AIR quantiles 10/25/50/75/90:", np.round(sub.air.quantile([.1, .25, .5, .75, .9]).values).astype(int))
show = ["Madras|EE6 IC&S", "Madras|EE4 ESDI", "Hyderabad|Micro&VLSI", "Hyderabad|AI", "Madras|EE2 PS&PE", "Madras|EE7 Control&Opt", "Jodhpur|AI",
        "Kanpur|Control&Automation", "Kanpur|Power Engg", "Delhi|EES Power", "Guwahati|SP&ML", "Guwahati|Power Engg", "Palakkad|SoC Design",
        "Hyderabad|Smart Mobility"]
g["key"] = g.iit + "|" + g.course
print(g[g.key.isin(show)].sort_values("gen_last", ascending=False)[["key", "gen_last", "avg_marks", "air"]].round(0).to_string(index=False))

H("A5 How many IIT courses each extra mark unlocks (last round, General, 5-yr avg mapping)")
for m in range(40, 76, 5):
    n = (g.avg_marks <= m).sum(); n1 = (g.avg_marks <= m + 1).sum()
    print(f"{m} marks: {n:3d} of {len(g)} courses open; the next mark adds {n1 - n}")
dens = np.histogram(g.avg_marks, bins=range(25, 80, 5))
print("courses per 5-mark band:", dict(zip([f"{a}-{a + 5}" for a in dens[1][:-1]], dens[0])))

H("A6 Who rewards waiting: R1 -> last drop by IIT and category")
d = cut.dropna(subset=["gen_r1", "gen_last"]).copy(); d["drop"] = d.gen_r1 - d.gen_last
print(d.groupby("iit").drop.agg(["count", "mean", "median"]).sort_values("mean", ascending=False).round(0).to_string())
print(d.groupby("cat").drop.agg(["count", "mean"]).sort_values("mean", ascending=False).round(0).to_string())
print("drop in marks (5-yr avg):", round(np.mean([marks(800, y) - marks(800 - d["drop"].mean(), y) for y in YEARS]), 1))

H("A7 EWS gap by tier and category")
e = cut.dropna(subset=["gen_last", "ews_last"]).copy(); e["gap"] = e.gen_last - e.ews_last
print(e.groupby("tier").gap.agg(["count", "median", "mean"]).round(0).to_string())
print(e.groupby("cat").gap.agg(["count", "median"]).sort_values("median").round(0).to_string())
print("KW gap by tier p =", round(stats.kruskal(*[e[e.tier == t].gap for t in ("top", "mid", "new")]).pvalue, 3))

H("A8 Madras TA vs non-TA (from Last_Round_Cutoffs_EE.md)")
for c, ta, no in (("EE2 PS&PE", 730, 672), ("ED1 EV", 751, 584), ("AM2 Biomedical", 811, 744)):
    dm = np.mean([marks(ta, y) - marks(no, y) for y in YEARS])
    print(f"{c}: TA {ta} vs no-TA {no}: {ta - no} points ~ {dm:.1f} marks; AIR {air_for(ta):.0f} vs {air_for(no):.0f}")
print("TA stipend 12,400/month x 24 = Rs 2.98 lakh forgone by a non-TA seat (plus full fees)")

H("A9 Salary per mark: what a mark is worth in salary terms")
# from iit_stats WLS: +18%/100 points ; points per mark avg
ppm = np.mean([550 / (YEARS[y][1] - YEARS[y][0]) for y in YEARS])
print(f"avg {ppm:.1f} score points per mark -> +{(1.18 ** (ppm / 100) - 1) * 100:.1f}% median salary per extra mark (course-selection effect)")
print(f"at a 15 LPA median that is Rs {15e5 * ((1.18 ** (ppm / 100)) - 1):,.0f} a year per mark; 10 marks ~ +{(1.18 ** (10 * ppm / 100) - 1) * 100:.0f}%")

H("A10 End to end: solve rate -> marks -> score -> AIR -> P(seat), random year difficulty")
papers = [gp for _, gp in Q[Q.year >= 2016].groupby("set")]
def sim_marks(p, n=3000, silly=0.07):
    out = np.empty(n)
    for i in range(n):
        gp = papers[rng.integers(len(papers))]; m = gp.marks.values.astype(float); mcq = gp.mcq.values
        solve = rng.random(len(m)) < p; ok = rng.random(len(m)) > silly
        out[i] = (np.where(solve & ok, m, 0) - np.where(solve & ~ok & mcq, m / 3, 0)).sum() / m.sum() * 100
    return out
# solve rate is relative to an average-difficulty paper; difficulty enters via the year's Mt/Mq: marks scale with Mt / mean(Mt)
mt_mean = np.mean([YEARS[y][1] for y in YEARS])
targets = {"Smart Mobility 487": 487, "Guwahati Power 559": 559, "Kanpur Power 618": 618, "Kanpur C&A 682": 682,
           "Madras EE2 730": 730, "Jodhpur AI 739": 739, "Hyd AI 772": 772, "Hyd VLSI 808": 808, "Madras EE4 851": 851}
print("solve | mean score | AIR median (p10-p90) | P(seat): " + " | ".join(targets))
for p in (0.6, 0.65, 0.7, 0.75, 0.8, 0.85):
    mk = sim_marks(p); yrs = rng.choice(list(YEARS), len(mk))
    mk = mk * np.array([YEARS[y][1] / mt_mean for y in yrs])          # hard year: everyone (you too) scores less
    sc = np.array([score(m, y) for m, y in zip(mk, yrs)]); shift = rng.normal(27, 50, len(sc))
    airs = np.array([air_for(s) for s in sc])
    pr = [np.mean(sc >= t + shift) for t in targets.values()]
    print(f"{p:.2f} | {sc.mean():.0f} | {np.median(airs):.0f} ({np.percentile(airs, 10):.0f}-{np.percentile(airs, 90):.0f}) | " + " | ".join(f"{x:.0%}" for x in pr))

H("A11 Marks per question by topic (2016-26): where one learned method pays 2 marks")
c = Q[(Q.year >= 2016) & (Q.section == "CORE")]
mq = c.groupby("topic").agg(qs=("marks", "size"), marks_per_q=("marks", "mean"), nat=("mcq", lambda x: 1 - x.mean()))
print(mq[mq.qs >= 8].sort_values("marks_per_q", ascending=False).round(2).to_string())

H("A12 GA: the fixed 15 - what it is worth")
print(f"GA = 15 marks = {15 * ppm:.0f} score points on average; going 11/15 -> 14/15 = {3 * ppm:.0f} points, AIR ~{air_for(700):.0f} -> ~{air_for(700 + 3 * ppm):.0f} from a 700 base")
