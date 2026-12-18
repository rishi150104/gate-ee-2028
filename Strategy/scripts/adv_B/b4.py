"""B4: salary risk per course. Log-normal salary of placed students: sigma from mean/median (mean = median*exp(s^2/2)) and from
the highest as the expected maximum of n placed (Blom quantile p=(n-0.375)/(n+0.25)); sigma shrunk to the pooled value.
P(placed) = beta-binomial empirical Bayes (MLE of the prior). Unplaced -> fallback salary W0 (A).
Value = certainty-equivalent salary under CRRA (gamma 0 = expected value, 1 = log, 2)."""
import numpy as np, pandas as pd, json, io
from scipy import stats, optimize
import statsmodels.formula.api as smf
from common import *

W0 = 6.0  # A: LPA if not placed on campus (off-campus job / PSU-prep year); sensitivity 4 and 8 below
# key -> (level, [(year, placed, reg, median, avg, highest)], note).  level: c course, d dept, i institute, u unverified
# Sources: Strategy/Placements/IIT_MTech_Placements_EE.md, NIT_MTech_Placements_EE.md, IIIT_MTech_Placements_EE.md, Highest_Package.md
N = None
SAL = {
 "IITH VLSI": ("c", [(2023, 17, 18, 27.88, 33.67, N), (2022, 24, 25, 27.0, 30.75, N)]),
 "IITH AI": ("c", [(2023, 17, 18, 21.75, N, N)]),
 "IITH Smart Mobility": ("c", [(2023, 16, 19, 20.75, N, N)]),
 "IITH PE&PS": ("c", [(2022, 8, 11, 12.0, N, N), (2021, 4, 11, N, N, N)]),     # A: median unreadable; 12 = core proxy (dept 20.35 incl. VLSI)
 "IITM EE2 (TA)": ("d", [(2025, N, N, 22.1, 24.4, N), (2024, N, N, 35.59, 30.26, N)]),
 "IITM EE2 (no TA)": ("d", [(2025, N, N, 22.1, 24.4, N), (2024, N, N, 35.59, 30.26, N)]),
 "IITM EE4 ESDI": ("d", [(2025, N, N, 22.1, 24.4, N), (2024, N, N, 35.59, 30.26, N)]),
 "IITM EE5 RF&Ph": ("d", [(2025, N, N, 22.1, 24.4, N), (2024, N, N, 35.59, 30.26, N)]),
 "IITM EE6 IC&S": ("d", [(2025, N, N, 22.1, 24.4, N), (2024, N, N, 35.59, 30.26, N)]),
 "IITM EE7 Control": ("d", [(2025, N, N, 22.1, 24.4, N), (2024, N, N, 35.59, 30.26, N)]),
 "IITM ED1 EV": ("d", [(2024, N, N, 15.0, N, N)]),
 "IITK Power": ("i", [(2026, N, N, 15.7, N, N)]), "IITK C&A": ("i", [(2026, N, N, 15.7, N, N)]),
 "IITD EES": ("i", [(2026, N, N, 16.0, N, N)]), "IITD EEP": ("i", [(2026, N, N, 16.0, N, N)]), "IITD EEA": ("i", [(2026, N, N, 16.0, N, N)]),
 "IITG Power": ("c", [(2026, 9, 14, 15.74, 16.28, N), (2025, 5, 6, 15.0, 17.83, N), (2024, 10, 12, 15.0, 14.2, 15.0)]),
 "IITG SP&ML": ("c", [(2026, 7, 14, 18.72, 19.33, N), (2025, 4, 11, 22.1, 20.54, N), (2024, 13, 15, 21.5, 22.02, 51.03)]),
 "IITJ AI": ("c", [(2025, 12, 13, 14.17, 17.12, N), (2024, 8, 10, 15.0, 16.44, N)]),
 "IIT Palakkad SoC": ("c", [(2025, 9, 13, N, N, N), (2024, 11, 15, N, 14.3, N), (2023, 7, 8, N, 16.0, N)]),
 "IIT Palakkad PE&PS": ("c", [(2025, 9, 10, N, N, N), (2024, 6, 7, N, 8.86, N), (2023, 1, 3, N, N, N)]),
 "IIT Dharwad VLSI": ("d", [(2026, 15, 18, 10.5, 10.66, N), (2025, 15, 18, 8.0, 8.3, N)]),
 "IIT Dharwad PE&PS": ("d", [(2026, 15, 18, 10.5, 10.66, N), (2025, 15, 18, 8.0, 8.3, N)]),
 "IIT Mandi PE&D": ("u", [(2025, 6, 9, 13.0, N, N), (2024, 7, 7, 7.8, N, N)]),
 "IIT Goa EE": ("i", [(2026, 10, 12, 9.5, N, N)]),
 "NIT Jalandhar VLSI": ("c", [(2025, 33, 42, 20.0, 20.0, N), (2024, 19, 21, 18.0, 18.5, N), (2023, 5, 17, 25.0, 28.4, N)]),
 "NIT Jalandhar AI": ("c", [(2025, 13, 25, 8.5, N, N), (2024, 3, 6, 16.5, N, N)]),
 "NIT Goa VLSI": ("c", [(2026, 7, 8, N, 21.0, 22.0), (2025, 5, 9, N, 20.31, 22.89), (2024, 15, 15, N, 16.83, 35.0)]),
 "NIT Warangal PE&D": ("c", [(2026, 16, 27, 13.0, 14.3, N), (2025, 22, 27, 12.5, 14.39, 37.8)]),
 "NIT Warangal PS": ("c", [(2026, 24, 32, 9.3, 10.9, N), (2025, 22, 24, 8.0, 9.18, 25.0)]),
 "NIT Warangal SEG": ("c", [(2026, 18, 27, 11.0, 13.6, N), (2025, 12, 18, 9.0, N, 23.0)]),
 "MNIT PE&D": ("c", [(2025, 6, 9, 12.0, 11.38, N), (2024, 15, 20, 12.1, 10.58, N)]),   # median/avg = EE dept
 "SVNIT PE&D": ("c", [(2025, 6, 6, 10.0, N, N), (2024, 15, 16, 7.0, N, N)]),
 "NIT Kurukshetra VLSI": ("c", [(2026, 11, 46, 24.0, 23.34, N), (2025, 27, 47, 18.41, N, N)]),
 "NIT Kurukshetra ESD": ("c", [(2026, 6, 26, 24.0, N, N), (2025, 10, 23, 21.46, N, N)]),
 "NIT Rourkela VLSI": ("d", [(2025, 43, 84, 17.75, N, 44.0)]),
 "NITK Power&Energy": ("c", [(2025, 20, 28, 10.0, N, N)]),   # A: counts course-level, median = NITK NIRF PG 10.0
 "IIIT-B ECE": ("c", [(2025, 169, 180, 21.17, 25.05, N)]),
}
# Proxy rates for courses with no counts (A): institute / dept % placed, worth 10 pseudo-students
PROXY_RATE = {"Madras": 521 / 548, "Kanpur": 0.94, "Delhi": 498 / 626}
STIPEND_ADJ = {"IITM EE2 (no TA)": -0.43}   # A: Rs 2.98 L TA stipend forgone, as an annual-salary equivalent (annuity factor ~7)

def zmax(n): return stats.norm.ppf((n - 0.375) / (n + 0.25))
def sig_from_avg(m, a): return np.sqrt(2 * np.log(a / m)) if a > m else np.nan
def sig_from_high(m, h, n): return np.log(h / m) / zmax(n) if (h > m and n >= 3) else np.nan
def solve_m_sig(a, h, n):  # both median unknown: avg = m e^{s^2/2}, high = m e^{s z}
    z = zmax(n); f = lambda s: s * z - s * s / 2 - np.log(h / a); s = optimize.brentq(f, 1e-6, z - 1e-6) if f(z - 1e-6) > 0 else np.nan
    return (a / np.exp(s * s / 2), s) if np.isfinite(s) else (np.nan, np.nan)

# ---- pooled sigma from every course-year with two of (median, avg, highest) in the repo data (incl. data.py HIGH list) ----
est = []
for k, (lvl, ys) in SAL.items():
    for (yr, pl, rg, m, a, h) in ys:
        if m and a: est.append((k, yr, "avg", sig_from_avg(m, a)))
        if m and h and pl: est.append((k, yr, "high", sig_from_high(m, h, pl)))
        if (not m) and a and h and pl: est.append((k, yr, "avg+high", solve_m_sig(a, h, pl)[1]))
for name, h, m in NIT_HIGH:
    est.append((name, 0, "high(n=15 A)", sig_from_high(m, h, 15)))
E = pd.DataFrame(est, columns="course yr src sigma".split()); E = E[np.isfinite(E.sigma)]
SIG_POOL = float(E.sigma.median()); K0 = 2.0
SIG_BY_SRC = E.groupby("src").sigma.agg(["count", "median", "mean"])

# ---- empirical-Bayes beta-binomial prior for P(placed), separately IIT / NIT, from all course-level counts in the repo ----
iit_counts = [(int(p), int(r)) for p, r in zip(iit_pl.placed, iit_pl.reg) if p == p]
nit_counts = [(v[0][0][0], v[0][0][1]) for v in NIT_P.values() if v[0]]
def bb_mle(cnt):
    k, n = np.array(cnt).T
    nll = lambda p: -np.sum(stats.betabinom.logpmf(k, n, np.exp(p[0]), np.exp(p[1])))
    r = optimize.minimize(nll, [np.log(3), np.log(1.5)], method="Nelder-Mead"); return np.exp(r.x)
PRIOR = {"IIT": bb_mle(iit_counts), "NIT": bb_mle(nit_counts)}

def course_params(k, system, inst):
    lvl, ys = SAL[k]; ab = PRIOR["NIT" if system == "CCMT" else "IIT"]
    K = sum(y[1] for y in ys if y[1] is not None); Nn = sum(y[2] for y in ys if y[2] is not None)
    if Nn == 0 and inst in PROXY_RATE: K, Nn = PROXY_RATE[inst] * 10, 10
    p_raw = K / Nn if Nn else np.nan; p = (K + ab[0]) / (Nn + ab.sum())
    # sigma
    s_e = E[E.course == k].sigma.values; sig = (s_e.sum() + K0 * SIG_POOL) / (len(s_e) + K0)
    # median: recency-weighted geometric mean; avg-only years converted with sigma
    meds, w = [], []
    for j, (yr, pl, rg, m, a, h) in enumerate(ys[:1] if lvl in ('d', 'i') else ys):  # proxies: latest year only
        if m is None and a is not None and h is not None and pl: m = solve_m_sig(a, h, pl)[0]
        if (m is None or not np.isfinite(m)) and a is not None: m = a / np.exp(sig ** 2 / 2)
        if m is None or not np.isfinite(m): continue
        meds.append(np.log(m)); w.append(0.6 ** j * max(pl or 10, 1))
    mu = float(np.average(meds, weights=w)); k_last = next((y[1] for y in ys if y[1]), 10)
    s_m2 = 0.14 ** 2 + (np.pi / 2) * sig ** 2 / max(k_last, 1) + (0.25 ** 2 if lvl in ("d", "i", "u") else 0)
    return dict(course=k, level=lvl, placed=K, reg=Nn, p_raw=p_raw, p_shrunk=p, median=np.exp(mu), mu=mu, sigma=sig, n_sig_est=len(s_e),
                s_median=np.sqrt(s_m2), sigma_tot=np.sqrt(sig ** 2 + s_m2))

def ce(p, mu, st, gamma, w0=W0):
    if gamma == 0: return p * np.exp(mu + st ** 2 / 2) + (1 - p) * w0
    if gamma == 1: return np.exp(p * mu + (1 - p) * np.log(w0))
    m1g = np.exp((1 - gamma) * mu + (1 - gamma) ** 2 * st ** 2 / 2)       # E[w^(1-g)] for the log-normal
    return (p * m1g + (1 - p) * w0 ** (1 - gamma)) ** (1 / (1 - gamma))
def p_at_least(x, p, mu, st, w0=W0): return p * stats.norm.sf((np.log(x) - mu) / st) + (1 - p) * (w0 >= x)

rows = []
for k in key.itertuples():
    d = course_params(k.key, k.system, k.inst); adj = STIPEND_ADJ.get(k.key, 0.0)
    for g in (0, 1, 2): d[f"CE{g}"] = ce(d["p_shrunk"], d["mu"], d["sigma_tot"], g) + adj
    d["repo_EV"] = d["p_shrunk"] * d["median"]
    for x in (10, 15, 20, 25): d[f"P>={x}"] = p_at_least(x, d["p_shrunk"], d["mu"], d["sigma_tot"])
    for w0 in (4.0, 8.0): d[f"CE2_w0={w0:.0f}"] = ce(d["p_shrunk"], d["mu"], d["sigma_tot"], 2, w0) + adj
    d["system"] = k.system; rows.append(d)
R = pd.DataFrame(rows)
for g in (0, 1, 2): R[f"rank{g}"] = R[f"CE{g}"].rank(ascending=False).astype(int)
R.to_csv(f"{OUT}/b4_salary.csv", index=False)

# ---- quantile regression: log median salary on year-normalised cutoff (cross-section of all courses with both) ----
pl = iit_df.copy(); pl["year"] = pl.iit.map(FIG_YEAR)
pl["x"] = [float(x_of(s, y)) for s, y in zip(pl.gen_last, pl.year)]; pl["sys"] = "IIT"
nitp = [(i, p, v[0][0][2]) for (i, p), v in NIT_P.items() if v[0] and v[0][0][2]]
nn = pd.DataFrame(nitp, columns="inst prog median".split())
nit = pd.DataFrame(NIT_C, columns="inst prog type pool r1o r1e lo lor lew ler".split()).merge(nn, on=["inst", "prog"])
nit["x"] = x_of(nit.lo.astype(float), 2026); nit["sys"] = "NIT"
Q = pd.concat([pl[["median", "x", "sys"]], nit[["median", "x", "sys"]]]); Q["lm"] = np.log(Q["median"]); Q["x100"] = Q.x / 100
qr = {t: smf.quantreg("lm ~ x100 + C(sys)", Q).fit(q=t) for t in (0.25, 0.5, 0.75)}
ols = smf.ols("lm ~ x100 + C(sys)", Q).fit()

o = [f"pooled sigma (median of {len(E)} course-year estimates) = {SIG_POOL:.3f}", SIG_BY_SRC.round(3).to_string(),
     f"beta-binomial EB priors: IIT a,b = {PRIOR['IIT'].round(2)} (mean {PRIOR['IIT'][0] / PRIOR['IIT'].sum():.2f}, n={len(iit_counts)}); "
     f"NIT a,b = {PRIOR['NIT'].round(2)} (mean {PRIOR['NIT'][0] / PRIOR['NIT'].sum():.2f}, n={len(nit_counts)})",
     R.sort_values("CE2", ascending=False)[["course", "level", "placed", "reg", "p_raw", "p_shrunk", "median", "sigma", "n_sig_est", "sigma_tot",
                                            "P>=10", "P>=15", "P>=20", "P>=25", "repo_EV", "CE0", "CE1", "CE2", "rank0", "rank1", "rank2",
                                            "CE2_w0=4", "CE2_w0=8"]].round(2).to_string(index=False),
     f"Spearman rank(EV) vs rank(CE2): {stats.spearmanr(R.CE0, R.CE2).statistic:.3f}",
     f"Quantile regression log(median) ~ cutoff_x/100 + system, n={len(Q)} ({(Q.sys == 'IIT').sum()} IIT, {(Q.sys == 'NIT').sum()} NIT):"]
for t, m in qr.items():
    o.append(f"  tau={t}: slope {m.params['x100']:+.3f} (x{np.exp(m.params['x100']):.2f} per 100 pts) 95% CI {m.conf_int().loc['x100', 0]:+.3f}..{m.conf_int().loc['x100', 1]:+.3f}; NIT shift {m.params['C(sys)[T.NIT]']:+.3f}")
o.append(f"  OLS: slope {ols.params['x100']:+.3f} p={ols.pvalues['x100']:.4f} R2={ols.rsquared:.2f}")
open(f"{OUT}/b4_out.txt", "w", encoding="utf-8").write("\n".join(o)); print("\n".join(o))
