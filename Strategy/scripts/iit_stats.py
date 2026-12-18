"""Advanced stats on the repo's IIT M.Tech data (GATE EE). Data transcribed from
Strategy/Admissions/Last_Round_Cutoffs_EE.md and Strategy/Placements/IIT_MTech_Placements_EE.md."""
import io, numpy as np, pandas as pd
from scipy import stats
import statsmodels.formula.api as smf

rng = np.random.default_rng(42)
TIER = {**{k: 'top' for k in 'Bombay Delhi Madras Kanpur Kharagpur Roorkee Guwahati'.split()},
        **{k: 'mid' for k in 'BHU ISM Hyderabad Indore Gandhinagar Ropar Bhubaneswar Patna Jodhpur Mandi'.split()},
        **{k: 'new' for k in 'Tirupati Palakkad Dharwad Bhilai Goa Jammu'.split()}}

# GATE year params (PSU_Guide_EE.md): Mq (Gen qualifying), Mt (top 0.1% mean)
YEARS = {2022: (30.7, 81.6), 2023: (25.0, 57.2), 2024: (25.7, 67.48), 2025: (25.0, 71.55), 2026: (27.7, 75.45)}
def marks(score, yr):  # invert Score = 350 + 550 (M-Mq)/(Mt-Mq)
    mq, mt = YEARS[yr]; return mq + (score - 350) * (mt - mq) / 550
def score(m, yr):
    mq, mt = YEARS[yr]; return np.minimum(1000, 350 + 550 * (m - mq) / (mt - mq))
def roorkee(norm):  # normalised marks /100 -> score, 2026 topper 92
    return float(score(norm * 0.92, 2026))

# ---------------- cutoffs: iit, course, cat, gen_r1, gen_last, ews_last ----------------
CUT_CSV = """iit,course,cat,gen_r1,gen_last,ews_last
Madras,EE2 PS&PE,core,,730,622
Madras,EE4 ESDI,elec,,851,742
Madras,EE5 RF&Photonics,elec,,723,686
Madras,EE6 IC&S,elec,,901,844
Madras,EE7 Control&Opt,core,,718,614
Madras,ED1 EV,ev,,751,588
Madras,ED2 Robotics,robo,,722,
Madras,AM2 Biomedical,bio,,811,689
Madras,CL1 Clinical,bio,,742,674
Madras,MA1 Ind Maths,ai,,879,
Madras,ME3 Manufacturing,ind,,674,
Madras,MM2 Semicond Mat,elec,,717,
Madras,PH1 Func Materials,mat,,710,
Delhi,EES Power,core,,582,504
Delhi,EEP PE,core,,614,519
Delhi,EEA Sys Learning Ctrl,core,,635,543
Delhi,EEN Integ Electronics,elec,,772,788
Delhi,JOP Opto,elec,,531,479
Delhi,CRF RF,elec,,630,600
Delhi,MEE Industrial,ind,,715,700
Delhi,AIB Machine Intel,ai,,720,680
Delhi,JTM Telecom,comm,,616,622
Delhi,JCS Cyber,ai,,761,731
Delhi,BMT Biomedical,bio,,450,450
Delhi,ESN Energy Env,energy,,363,373
Delhi,PHA Applied Optics,mat,,403,423
Delhi,JRB Robotics,robo,,675,
Kanpur,Power Engg,core,728,618,555
Kanpur,Control&Automation,core,799,682,596
Kharagpur,EE1 Drives&PE,core,,480,448
Kharagpur,EE2 Control,core,,460,448
Kharagpur,EE3 Power&Energy,core,,425,413
Kharagpur,EE4 Instr&IntegElec,elec,,569,523
Kharagpur,EE5 SP&ML,comm,,551,496
Kharagpur,AT2 Elec Transport,ev,,452,452
Kharagpur,AT3 CPS,ai,,617,585
Kharagpur,RE1 Reliability,ind,,596,522
Kharagpur,AI,ai,,649,504
Kharagpur,ES Renewable,energy,,687,488
Kharagpur,IM Ind Engg Mgmt,ind,,618,610
Kharagpur,IM1 OR&Data,ai,,668,
Kharagpur,PH3 Func Materials,mat,,448,323
Kharagpur,SE Safety,ind,,486,452
Roorkee,Drives&PE,core,,R53.99,R48.16
Roorkee,Power System,core,,R48.57,R47.47
Roorkee,EV Tech,ev,,R50.00,R46.01
Roorkee,Systems&Control,core,,R52.90,
Roorkee,Instr&AI,core,,R58.70,
Roorkee,RF&Microwave,elec,,R58.78,
Roorkee,Micro&VLSI,elec,,R70.61,R65.59
Roorkee,CNSP,comm,,R63.44,R58.78
Roorkee,Terahertz,elec,,R57.71,
Roorkee,Semicond Tech,elec,,R69.21,
Roorkee,Renewable&Hydro,energy,,R49.99,R38.35
Roorkee,Photonics,mat,,R77.45,R52.39
Roorkee,Nanoscience,mat,,R57.25,R52.82
Roorkee,AI,ai,,R71.85,R68.68
Roorkee,Data Science,ai,,R69.75,R69.01
Roorkee,Solid State Elec,elec,,R52.86,
Roorkee,Env Rivers Lakes,energy,,R61.83,R44.82
Roorkee,Water Resources,energy,,R52.89,R49.44
Roorkee,Geospatial,ind,,R75.10,
Roorkee,Applied Maths,ai,,R65.28,
Roorkee,Transportation,ind,,R70.55,
Roorkee,Space Sci,robo,,R48.81,
Guwahati,Power Engg,core,,559,527
Guwahati,SP&ML,comm,,588,
Guwahati,SCA,core,,598,
Guwahati,Environmental,energy,,528,405
Guwahati,Data Science,ai,,806,744
Guwahati,Robotics&AI,robo,,747,718
Guwahati,Medical Devices,bio,,565,518
Guwahati,Regen Medicine,bio,,598,441
Hyderabad,PE&PS,core,799,602,578
Hyderabad,Systems&Control,core,894,608,647
Hyderabad,Micro&VLSI,elec,850,736,663
Hyderabad,AI,ai,905,772,777
Hyderabad,Semicond Mat&Dev,mat,743,538,611
Hyderabad,QSSD,mat,757,463,573
Hyderabad,Smart Mobility,ev,649,487,615
Hyderabad,MedSAS,bio,714,498,406
Hyderabad,Energy Sci,energy,629,521,323
Hyderabad,Climate Change,energy,649,470,389
Hyderabad,E-Waste,energy,525,355,367
Hyderabad,Med Device Innov,bio,771,549,431
Hyderabad,Sustainable Engg,energy,637,547,358
Hyderabad,Techno-Entrepreneurship,ind,658,600,483
Hyderabad,IC Packaging,elec,629,613,443
BHU,Power Systems,core,,539,
BHU,Machines&Drives,core,,567,
BHU,Control Systems,core,,547,
BHU,Power Electronics,core,,622,
BHU,Systems Engg,ind,,536,492
BHU,Decision Sciences,ai,,380,563
BHU,Materials,mat,,370,393
BHU,Biomedical,bio,,444,451
BHU,Medical Devices,bio,,366,311
ISM,Power System,core,572,463,486
ISM,PE&Drives,core,599,492,488
ISM,CSE,ai,762,711,701
ISM,AI&DS,ai,754,685,664
ISM,Ind Engg Mgmt,ind,651,449,439
Mandi,PE&Drives,core,545,461,433
Mandi,VLSI,elec,710,605,568
Ropar,Power Engg,core,542,442,480
Ropar,Chemical,ind,517,363,354
Ropar,Biomedical,bio,624,529,377
Ropar,E-Waste,energy,383,373,
Ropar,Drones,robo,598,526,486
Ropar,Materials,mat,523,410,469
Bhubaneswar,Power System,core,542,461,457
Bhubaneswar,PE&Drives,core,572,465,438
Bhubaneswar,SP&Comm,comm,622,455,467
Bhubaneswar,Met&Materials,mat,512,365,
Bhubaneswar,Climate Sci,energy,613,473,426
Jodhpur,PS&PE,core,,484,423
Jodhpur,CPS,ai,,588,621
Jodhpur,AI,ai,799,739,751
Jodhpur,Robotics,robo,,625,572
Jodhpur,Drones,robo,,463,373
Jodhpur,Materials,mat,639,416,355
Jodhpur,Battery Materials,mat,525,404,329
Jodhpur,Energy,energy,,355,350
Jodhpur,Quantum,mat,,613,598
Jodhpur,AR&VR,ai,,643,573
Jodhpur,Env&Sustain,energy,,386,376
Gandhinagar,M.Tech EE,core,,526,492
Gandhinagar,IC Design,elec,,598,538
Dharwad,PE&PS,core,568,426,409
Dharwad,Micro&VLSI,elec,590,534,495
Dharwad,Comm SP ML,comm,560,463,459
Goa,M.Tech EE,core,637,499,491
Goa,Marine Sci,energy,585,449,
Palakkad,PE&PS,core,,433,411
Palakkad,SoC Design,elec,,494,
Jammu,Smart Manufacturing,ind,,359,322
Jammu,Medical Devices,bio,,390,339
Bhilai,PS&PE,core,,393,
Bhilai,EV Tech,ev,,397,316
Bhilai,Control&Instr,core,,441,366
Bhilai,Micro&VLSI,elec,,444,424
Bhilai,Comm&SP,comm,,436,352
Bhilai,CSE,ai,,614,580
Bhilai,DS&AI,ai,,610,557
Bhilai,Mechatronics,robo,,406,334
Bhilai,Materials,mat,,362,337
Bhilai,Biomedical Devices,bio,,311,304
"""
cut = pd.read_csv(io.StringIO(CUT_CSV), dtype=str)
for col in ['gen_r1', 'gen_last', 'ews_last']:
    cut[col] = cut[col].map(lambda v: np.nan if pd.isna(v) else roorkee(float(v[1:])) if v.startswith('R') else float(v))
cut['tier'] = cut.iit.map(TIER)

# ---------------- placements: latest course figure + quality (c=course official, d=dept, i=institute, u=unverified) ----------------
P = """iit,course,median,placed,reg,q,series
Madras,EE2 PS&PE,22.1,,,d,22.1|35.59
Madras,EE4 ESDI,22.1,,,d,22.1|35.59
Madras,EE5 RF&Photonics,22.1,,,d,22.1|35.59
Madras,EE6 IC&S,22.1,,,d,22.1|35.59
Madras,EE7 Control&Opt,22.1,,,d,22.1|35.59
Madras,PH1 Func Materials,23.7,,,d,23.7|12.5
Madras,MA1 Ind Maths,13.1,,,d,13.1|20
Madras,ME3 Manufacturing,12.2,,,d,12.2|12.9
Madras,MM2 Semicond Mat,12.0,,,d,12|12
Madras,AM2 Biomedical,11.7,,,d,11.7|8.75
Madras,ED1 EV,15.0,,,d,
Madras,ED2 Robotics,15.0,,,d,
Hyderabad,Micro&VLSI,27.88,17,18,c,27.88|27.0
Hyderabad,AI,21.75,17,18,c,
Hyderabad,Smart Mobility,20.75,16,19,c,
Hyderabad,Energy Sci,12.0,6,7,c,
Hyderabad,Semicond Mat&Dev,9.5,11,14,d,
Hyderabad,Systems&Control,6.3,7,10,c,
Guwahati,Power Engg,15.74,9,14,c,15.74|15|15
Guwahati,SP&ML,18.72,7,14,c,18.72|22.1|21.5
Guwahati,SCA,12.0,3,5,c,12|15|15
Guwahati,Data Science,13.21,9,15,c,13.21|12|16.5
Guwahati,Robotics&AI,12.0,14,22,c,12|12|13
Guwahati,Environmental,10.0,10,20,c,10|7.48|6.5
Guwahati,Medical Devices,9.0,4,20,c,9|7.35|8
Guwahati,Regen Medicine,10.0,4,20,c,10|11
Jodhpur,AI,14.17,12,13,c,14.17|15
Jodhpur,CPS,10.0,4,9,c,10|10.7
Jodhpur,Quantum,9.6,5,6,c,13|9.6
Jodhpur,AR&VR,10.0,9,9,c,
Jodhpur,Materials,6.25,4,7,c,6.25|7.2
Jodhpur,Robotics,9.5,10,11,c,9.5|9.4
Bhubaneswar,Power System,9.0,10,11,c,9|10|7.6
Bhubaneswar,PE&Drives,7.0,8,11,c,7|12.5|9
Bhubaneswar,SP&Comm,7.3,5,9,c,7.3|19.5|11.5
Bhubaneswar,Met&Materials,7.2,4,8,c,7.2|8.7|13.11
Bhubaneswar,Climate Sci,7.0,3,3,c,7|12|16
Delhi,JOP Opto,11.0,,,c,11|20|20
Dharwad,Micro&VLSI,10.5,15,18,d,10.5|8
Dharwad,Comm SP ML,10.5,15,18,d,10.5|8
Dharwad,PE&PS,10.5,15,18,d,10.5|8
Ropar,Power Engg,9.5,19,38,i,
ISM,Power System,9.5,9,20,i,
ISM,PE&Drives,9.5,9,20,i,
Gandhinagar,M.Tech EE,10.0,7,17,u,
"""
pl = pd.read_csv(io.StringIO(P))
df = pl.merge(cut, on=['iit', 'course'], how='left')
assert df.gen_last.notna().all(), df[df.gen_last.isna()]

out = []
def H(t): out.append(f"\n=== {t} ===")
def W(*a): out.append(' '.join(str(x) for x in a))
def boot_ci(x, f=np.median, n=10000):
    x = np.asarray(x); b = [f(rng.choice(x, len(x))) for _ in range(n)]; return np.percentile(b, [2.5, 97.5])

# 1. cutoff distribution by tier and category
H("1. General last-round cutoff by tier (Kruskal-Wallis)")
g = cut.dropna(subset=['gen_last'])
for t in ['top', 'mid', 'new']:
    x = g[g.tier == t].gen_last; lo, hi = boot_ci(x)
    W(f"{t:4} n={len(x):3} median={x.median():.0f} [95% CI {lo:.0f}-{hi:.0f}] IQR={x.quantile(.25):.0f}-{x.quantile(.75):.0f} mean={x.mean():.0f} sd={x.std():.0f}")
W("KW", stats.kruskal(*[g[g.tier == t].gen_last for t in ['top', 'mid', 'new']]))
H("1b. by category")
for c_, x in g.groupby('cat').gen_last:
    W(f"{c_:6} n={len(x):3} median={x.median():.0f} IQR={x.quantile(.25):.0f}-{x.quantile(.75):.0f}")
W("KW", stats.kruskal(*[x for _, x in g.groupby('cat').gen_last]))
m1 = smf.ols('gen_last ~ C(tier, Treatment("top")) + C(cat, Treatment("core"))', g).fit()
W("OLS cutoff ~ tier + category  R2=%.2f adjR2=%.2f n=%d" % (m1.rsquared, m1.rsquared_adj, m1.nobs))
W(m1.params.round(0).to_string()); W("p:", m1.pvalues.round(3).to_dict())

# 2. R1 -> last drop
H("2. Round 1 -> last round drop (General)")
d = cut.dropna(subset=['gen_r1', 'gen_last']).copy(); d['drop'] = d.gen_r1 - d.gen_last; d['pct'] = d['drop'] / d.gen_r1 * 100
lo, hi = boot_ci(d['drop'], np.mean)
W(f"n={len(d)} mean drop={d['drop'].mean():.0f} [95% CI {lo:.0f}-{hi:.0f}] median={d['drop'].median():.0f} sd={d['drop'].std():.0f} range={d['drop'].min():.0f}-{d['drop'].max():.0f}; mean % drop={d.pct.mean():.1f}%")
r = stats.linregress(d.gen_r1, d['drop']); W(f"drop = {r.intercept:.0f} + {r.slope:.3f} x R1, r={r.rvalue:.2f}, p={r.pvalue:.4f}")
W("drop by tier:", d.groupby('tier')['drop'].agg(['count', 'median']).to_dict('index'))
W("largest drops:", d.nlargest(5, 'drop')[['iit', 'course', 'gen_r1', 'gen_last', 'drop']].to_string(index=False))

# 3. EWS vs General
H("3. EWS vs General (last round)")
e = cut.dropna(subset=['gen_last', 'ews_last']).copy(); e['gap'] = e.gen_last - e.ews_last
W(f"n={len(e)} median gap={e.gap.median():.0f} mean={e.gap.mean():.0f} IQR={e.gap.quantile(.25):.0f}-{e.gap.quantile(.75):.0f}")
W("Wilcoxon signed-rank:", stats.wilcoxon(e.gen_last, e.ews_last))
W(f"EWS >= General in {(e.gap <= 0).sum()}/{len(e)} courses ({(e.gap <= 0).mean() * 100:.0f}%)")
W("Spearman gap vs Gen cutoff:", stats.spearmanr(e.gen_last, e.gap))
W("EWS above General:", e[e.gap < 0][['iit', 'course', 'gen_last', 'ews_last']].to_string(index=False))

# 4. Year-to-year cutoff change
H("4. Year-to-year change in last-round General cutoff")
yoy = np.array([580 - 602, 572 - 608, 808 - 736, 526 - 480, 568 - 460, 465 - 425, 595 - 569, 530 - 551])
W(f"n={len(yoy)} mean={yoy.mean():.0f} sd={yoy.std(ddof=1):.0f} median abs={np.median(abs(yoy)):.0f}")
SIG = yoy.std(ddof=1)

# 5. Score -> marks uncertainty across GATE years
H("5. Marks needed for a score, across GATE 2022-2026")
for s in [450, 500, 550, 600, 650, 700, 750, 800, 850, 900]:
    mk = [marks(s, y) for y in YEARS]
    W(f"score {s}: marks {min(mk):.1f}-{max(mk):.1f} (mean {np.mean(mk):.1f}, sd {np.std(mk, ddof=1):.1f})")

# 6. Placement vs cutoff
H("6. Does a higher cutoff buy a higher median? (placement-labelled courses)")
for name, sub in [('all', df), ('course-level only', df[df.q == 'c'])]:
    rho = stats.spearmanr(sub.gen_last, sub['median']); k = stats.kendalltau(sub.gen_last, sub['median'])
    W(f"{name:18} n={len(sub)} Spearman rho={rho.statistic:.2f} p={rho.pvalue:.3f}  Kendall tau={k.statistic:.2f} p={k.pvalue:.3f}")
df['log_med'] = np.log(df['median'])
df['elec_ai'] = df.cat.isin(['elec', 'ai', 'comm']).astype(int)
m2 = smf.wls('log_med ~ I(gen_last/100) + elec_ai + C(tier, Treatment("top"))', df, weights=df.q.map({'c': 1, 'd': .5, 'i': .3, 'u': .3})).fit()
W("WLS log(median) ~ cutoff/100 + elec/AI/comm + tier  R2=%.2f n=%d" % (m2.rsquared, m2.nobs))
for k_, v in m2.params.items():
    W(f"  {k_:40} coef={v:+.3f} ({(np.exp(v) - 1) * 100:+.0f}%)  p={m2.pvalues[k_]:.3f}  95% CI {m2.conf_int().loc[k_, 0]:+.3f}..{m2.conf_int().loc[k_, 1]:+.3f}")
df['pred'] = np.exp(m2.fittedvalues); df['resid_pct'] = (df['median'] / df.pred - 1) * 100
W("Most underpriced (median above model for its cutoff):")
W(df.nlargest(6, 'resid_pct')[['iit', 'course', 'gen_last', 'median', 'pred', 'resid_pct']].round(1).to_string(index=False))
W("Most overpriced:")
W(df.nsmallest(6, 'resid_pct')[['iit', 'course', 'gen_last', 'median', 'pred', 'resid_pct']].round(1).to_string(index=False))

# 7. Category salary effect
H("7. Electronics/AI/comm vs core vs rest: median salary")
grp = df.assign(g=np.where(df.cat.isin(['elec', 'ai', 'comm']), 'elec/AI/comm', np.where(df.cat == 'core', 'core', 'other')))
for k_, x in grp.groupby('g')['median']:
    lo, hi = boot_ci(x); W(f"{k_:13} n={len(x):2} median={x.median():.1f} [95% CI {lo:.1f}-{hi:.1f}] mean={x.mean():.1f}")
W("Mann-Whitney elec/AI/comm > core:", stats.mannwhitneyu(grp[grp.g == 'elec/AI/comm']['median'], grp[grp.g == 'core']['median'], alternative='greater'))
W("Same, by tier (top vs mid vs new) KW:", stats.kruskal(*[x for _, x in df.groupby('tier')['median']]))

# 8. Placement rate: Wilson CI + empirical-Bayes beta-binomial shrinkage
H("8. Placement rate, small-batch corrected")
pr = df.dropna(subset=['placed']).copy()
p_ = pr.placed / pr.reg; mu, var = p_.mean(), p_.var()
ab = mu * (1 - mu) / var - 1; a0, b0 = mu * ab, (1 - mu) * ab
W(f"EB prior Beta({a0:.2f},{b0:.2f}) -> prior mean {mu:.2f}, worth {a0 + b0:.1f} pseudo-students")
pr['raw'] = p_; pr['shrunk'] = (pr.placed + a0) / (pr.reg + a0 + b0)
z = 1.96; n_ = pr.reg; ph = p_
pr['wilson_lo'] = (ph + z * z / (2 * n_) - z * np.sqrt(ph * (1 - ph) / n_ + z * z / (4 * n_ * n_))) / (1 + z * z / n_)
pr['wilson_hi'] = (ph + z * z / (2 * n_) + z * np.sqrt(ph * (1 - ph) / n_ + z * z / (4 * n_ * n_))) / (1 + z * z / n_)
pr['EV'] = pr.shrunk * pr['median']
W(pr.sort_values('EV', ascending=False)[['iit', 'course', 'placed', 'reg', 'raw', 'shrunk', 'wilson_lo', 'wilson_hi', 'median', 'EV', 'gen_last']].round(2).to_string(index=False))

# 9. Volatility
H("9. Year-to-year salary volatility (coefficient of variation of medians)")
v = df.dropna(subset=['series']).drop_duplicates('series').copy()
v['vals'] = v.series.map(lambda s: [float(x) for x in s.split('|')]); v = v[v.vals.map(len) >= 2]
v['cv'] = v.vals.map(lambda a: np.std(a, ddof=1) / np.mean(a) * 100)
W(v.sort_values('cv')[['iit', 'course', 'series', 'cv']].round(0).to_string(index=False))
W(f"median CV across courses = {v.cv.median():.0f}%")

# 10. Monte Carlo admission probability
H("10. Monte Carlo: P(last-round General offer) by your raw marks")
W(f"model: GATE year drawn from 2022-26 mapping, next-year cutoff = last + N(mean {yoy.mean():.0f}, sd {SIG:.0f}), 20000 sims")
N = 20000; yrs = rng.choice(list(YEARS), N); shift = rng.normal(yoy.mean(), SIG, N)
lab = {('Madras', 'EE2 PS&PE'): 'Great', ('Madras', 'EE4 ESDI'): 'Great', ('Madras', 'EE5 RF&Photonics'): 'Great', ('Madras', 'EE6 IC&S'): 'Great',
       ('Madras', 'EE7 Control&Opt'): 'Great', ('Madras', 'PH1 Func Materials'): 'Great', ('Hyderabad', 'Micro&VLSI'): 'Great', ('Hyderabad', 'AI'): 'Great',
       ('Kanpur', 'Power Engg'): 'Great*', ('Kanpur', 'Control&Automation'): 'Great*',
       ('Hyderabad', 'Smart Mobility'): 'Good', ('Guwahati', 'Power Engg'): 'Good', ('Guwahati', 'SP&ML'): 'Good', ('Jodhpur', 'AI'): 'Good',
       ('Madras', 'ED1 EV'): 'Good', ('Madras', 'ED2 Robotics'): 'Good', ('Palakkad', 'SoC Design'): 'Good', ('Delhi', 'EES Power'): 'Good*',
       ('Delhi', 'EEP PE'): 'Good*', ('Delhi', 'EEA Sys Learning Ctrl'): 'Good*'}
L = cut[[(r.iit, r.course) in lab for r in cut.itertuples()]].copy(); L['label'] = [lab[(r.iit, r.course)] for r in L.itertuples()]
cols = []
for mk in [45, 50, 55, 60, 65, 70]:
    sc_ = np.array([float(score(mk, y)) for y in yrs])
    L[f'{mk}m'] = [((sc_ >= c + shift).mean() * 100).round() for c in L.gen_last]; cols.append(f'{mk}m')
W(L.sort_values('gen_last')[['label', 'iit', 'course', 'gen_last'] + cols].to_string(index=False))
W("Expected number of Great/Good seats you'd clear (sum of probabilities):")
W({c: round(L[c].sum() / 100, 1) for c in cols})

print('\n'.join(out))
