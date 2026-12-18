"""B3: hierarchical Bayesian cutoff forecast for 2028 (GEN and EWS, last round).
Change model (fitted, numpy Gibbs + Metropolis), for every course with figures in 2025 and 2026:
    d_c = y[c,26] - y[c,25] = mu + v_i + e_c
    mu   = common (year) drift              ~ N(0, 100^2)
    v_i  = institute-year effect            ~ N(0, tau^2),       tau ~ HalfNormal(50)
    e_c  = course noise, Student-t(4) with an INSTITUTE-SPECIFIC scale sig_i,  log sig_i ~ N(m, s^2)  (hierarchical)
in two currencies: raw GATE score, and x = year-normalised score (2022-26 average score at the same AIR).
Forecast for 2028:  y28 = (1-B) y_last + B * groupmean + mu + G + U_i + E_c
    B (shrinkage to the tier x category mean) is calibrated by leave-one-out cross-validation, not assumed;
    horizon factor f(h) = 1 + 0.5 (h-1) on every change variance (A: half of a change persists, half reverts).
EWS:  y_EWS = y_GEN - gap,  gap = shrunk course gap (normal-normal) + noise."""
import numpy as np, pandas as pd, json, statsmodels.formula.api as smf
from common import *

rng = np.random.default_rng(2028)
H = np.array(json.load(open(f"{OUT}/decay_fit.json"))["stage2"]["h"])
P = pairs.copy(); P["d_score"] = P.g26 - P.g25
P["x25"], P["x26"] = x_of(P.g25, 2025), x_of(P.g26, 2026); P["d_x"] = P.x26 - P.x25
INST = list(P.iit.astype("category").cat.categories); inst = P.iit.astype("category").cat.codes.values

def gibbs(d, inst, n_iter=30000, burn=5000, nu=4.0, seed=1):
    r = np.random.default_rng(seed); n, NI = len(d), inst.max() + 1
    mu, v, lam, ls, tau, m, s = 0.0, np.zeros(NI), np.ones(n), np.full(NI, np.log(50)), 20.0, np.log(50), 0.5
    keep = []
    def lp_ls(j, x, res): k = inst == j; sg = np.exp(x); return -np.sum(0.5 * lam[k] * res[k] ** 2) / sg ** 2 - k.sum() * x - 0.5 * ((x - m) / s) ** 2
    lpt = lambda t: -np.sum(0.5 * v ** 2) / t ** 2 - NI * np.log(t) - 0.5 * (t / 50) ** 2 + np.log(t)
    lps = lambda q: -np.sum(0.5 * (ls - m) ** 2) / q ** 2 - NI * np.log(q) - 0.5 * (q / 0.7) ** 2 + np.log(q)
    for it in range(n_iter):
        sig = np.exp(ls)[inst]; w = lam / sig ** 2
        prec = 1e-4 + w.sum(); mu = r.normal((w * (d - v[inst])).sum() / prec, prec ** -0.5)
        for j in range(NI):
            k = inst == j; prec = 1 / tau ** 2 + w[k].sum(); v[j] = r.normal((w[k] * (d[k] - mu)).sum() / prec, prec ** -0.5)
        res = d - mu - v[inst]
        lam = r.gamma((nu + 1) / 2, 2 / (nu + res ** 2 / sig ** 2))
        for j in range(NI):
            x_new = ls[j] + 0.4 * r.normal()
            if np.log(r.random()) < lp_ls(j, x_new, res) - lp_ls(j, ls[j], res): ls[j] = x_new
        t_new = tau * np.exp(0.5 * r.normal())
        if np.log(r.random()) < lpt(t_new) - lpt(tau): tau = t_new
        pm = 1 + NI / s ** 2; m = r.normal((np.log(50) + ls.sum() / s ** 2) / pm, pm ** -0.5)   # m ~ N(log 50, 1)
        s_new = s * np.exp(0.4 * r.normal())
        if np.log(r.random()) < lps(s_new) - lps(s): s = s_new
        if it >= burn and it % 5 == 0: keep.append((mu, tau, m, s, *v, *np.exp(ls)))
    k = np.array(keep); f = np.sqrt(nu / (nu - 2))
    sig_new = np.exp(k[:, 2] + k[:, 3] * r.normal(size=len(k)))
    return dict(mu=k[:, 0], tau=k[:, 1], m=k[:, 2], s=k[:, 3], v=k[:, 4:4 + NI], sig=k[:, 4 + NI:] * f, sig_new=sig_new * f)

def summ(a): return f"{np.median(a):.1f} [{np.percentile(a, 2.5):.1f}, {np.percentile(a, 97.5):.1f}]"
post = {c: gibbs(P[f"d_{c}"].values.astype(float), inst) for c in ("score", "x")}
post_noSE = gibbs(P[P.course != "SE"].d_x.values.astype(float), inst[P.course.values != "SE"], seed=3)
X = post["x"]

# ---------------- cross-sectional group means (x) ----------------
cs = cut.dropna(subset=["gen_last"]).copy(); cs["x"] = [float(x_of(s, y)) for s, y in zip(cs.gen_last, cs.year)]
m_iit = smf.ols("x ~ C(tier) + C(cat)", cs).fit()
nit = pd.DataFrame(NIT_C, columns="inst prog type pool r1o r1e lo lor lew ler".split()); nit["tier"] = nit.inst.map(nit_tier)
nit["x"] = x_of(nit.lo.astype(float), 2026); m_nit = smf.ols("x ~ C(tier) + C(type)", nit).fit()
NIT_TYPE = {"core": "core", "elec": "elec", "ai": "ai", "ev": "core", "comm": "elec"}
def grp_iit(t, c): return float(m_iit.predict(pd.DataFrame({"tier": [t], "cat": [c]}))[0])
P["grp"] = [grp_iit(t, c) for t, c in zip(P.tier, P.cat)]

# ---------------- back-test 2025 -> 2026 (leave one course / one institute out) ----------------
BGRID = (0.0, 0.1, 0.2, 0.3, 0.5)
def conv_sd(m, sd): return float(score_from_x(m + sd, 2026) - score_from_x(m - sd, 2026)) / 2
def backtest(loo):
    rows = []
    for j in range(len(P)):
        test = (inst == inst[j]) if loo == "inst" else (np.arange(len(P)) == j); tr = ~test
        ins_tr = pd.Series(inst[tr]).astype("category").cat.codes.values
        ps = gibbs(P.d_score.values[tr].astype(float), ins_tr, 4000, 1000, seed=j)
        px = gibbs(P.d_x.values[tr].astype(float), ins_tr, 4000, 1000, seed=j + 99)
        same = loo == "course" and (ins_tr.max() + 1 == len(INST))      # institute seen in training -> its own sigma
        def sd_of(p):
            sg = p["sig"][:, inst[j]] if same else p["sig_new"]
            vi = np.var(p["v"][:, inst[j]]) if same else np.mean(p["tau"] ** 2)
            return np.sqrt(np.mean(sg ** 2) + vi + np.var(p["mu"]))
        vi_s = ps["v"][:, inst[j]].mean() if same else 0.0; vi_x = px["v"][:, inst[j]].mean() if same else 0.0
        y25, y26, x25 = P.g25[j], P.g26[j], P.x25[j]; sdx = sd_of(px)
        preds = {"persistence (sd 50)": (y25, 50.0), "old: +27, sd 50": (y25 + 27, 50.0),
                 "hier score": (y25 + ps["mu"].mean() + vi_s, sd_of(ps))}
        for B in BGRID:
            xm = (1 - B) * x25 + B * P.grp[j] + px["mu"].mean() + vi_x
            preds[f"hier x, B={B}"] = (float(score_from_x(xm, 2026)), conv_sd(xm, sdx))
        for k, (mm, s) in preds.items(): rows.append((P.course[j], P.iit[j], k, y26, mm, s))
    b = pd.DataFrame(rows, columns="course iit method y m s".split()); b["err"] = b.y - b.m
    b["cov80"] = np.abs(b.err) <= 1.2816 * b.s; b["cov50"] = np.abs(b.err) <= 0.6745 * b.s
    b["lpd"] = -0.5 * np.log(2 * np.pi * b.s ** 2) - 0.5 * b.err ** 2 / b.s ** 2
    agg = b.groupby("method").agg(n=("err", "size"), rmse=("err", lambda e: np.sqrt(np.mean(e ** 2))), mae=("err", lambda e: np.mean(np.abs(e))),
                                   bias=("err", "mean"), cover50=("cov50", "mean"), cover80=("cov80", "mean"), logscore=("lpd", "mean"))
    nk = b[b.iit != "Kharagpur"].groupby("method").err.apply(lambda e: np.sqrt(np.mean(e ** 2))).rename("rmse_nonKGP")
    return agg.join(nk), b
(bt_course, raw_c), (bt_inst, raw_i) = backtest("course"), backtest("inst")
B_STAR = min(BGRID, key=lambda B: bt_course.loc[f"hier x, B={B}", "rmse"])          # leave-one-course-out RMSE
zc = raw_c[raw_c.method == f"hier x, B={B_STAR}"]; zc = np.abs(zc.err / zc.s)
KAPPA = float(np.mean([np.quantile(zc, 0.5) / 0.6745, np.quantile(zc, 0.8) / 1.2816]))  # scale that calibrates the 50% and 80% PIs

# ---------------- EWS gap model (x units) ----------------
g_iit = cs.dropna(subset=["ews_last"]).copy(); g_iit["gap"] = g_iit.x - [float(x_of(s, y)) for s, y in zip(g_iit.ews_last, g_iit.year)]
g_nit = nit.dropna(subset=["lew"]).copy(); g_nit["gap"] = g_nit.x - x_of(g_nit.lew.astype(float), 2026)
gp_pairs = [(x_of(602, 2025) - x_of(578, 2025), x_of(580, 2026) - x_of(518, 2026)), (x_of(608, 2025) - x_of(647, 2025), x_of(572, 2026) - x_of(568, 2026))]
s_eta2 = max(np.mean([(a - b) ** 2 for a, b in gp_pairs]) / 2, 20.0 ** 2)
GAP = {n: dict(median=float(g.gap.median()), mean=float(g.gap.mean()), sd=float(g.gap.std()), n=len(g)) for n, g in
       (("iit_top", g_iit[g_iit.tier == "top"]), ("iit_mid", g_iit[g_iit.tier == "mid"]), ("iit_new", g_iit[g_iit.tier == "new"]), ("nit", g_nit))}
s_beta2 = max(np.mean([v["sd"] ** 2 for v in GAP.values()]) - s_eta2, 15.0 ** 2)

# ---------------- 2028 predictive draws ----------------
S = 20000; J = rng.integers(0, len(X["mu"]), S)               # posterior draw index per simulation
def f(h): return 1 + 0.5 * (h - 1)
mu_c = X["mu"].mean(); s_inc2 = np.mean(X["mu"] ** 2)          # one observed common change -> yearly common-shock variance
G1 = rng.normal(0, 1, S); U1 = {i: rng.normal(0, 1, S) for i in key.inst.unique()}
def t4(n): return rng.standard_t(4, n) / np.sqrt(2)
def r10_from_r7(r7, r1): A = (r1 - r7) / H[6]; return r7 - A * (1 - H[6])
rows, DG, DE = [], {}, {}
for k in key.itertuples():
    obs = list(k.obs)
    if k.key == "IITK Power": obs = [(2025, r10_from_r7(618, 728), r10_from_r7(555, 653))]
    if k.key == "IITK C&A": obs = [(2025, r10_from_r7(682, 799), r10_from_r7(596, 752))]
    yr, gsc, esc = obs[-1]; h = 2028 - yr
    if k.system == "IIITB": mg = np.mean([float(x_of(o[1], o[0])) for o in obs])
    elif k.system == "CCMT": mg = float(m_nit.predict(pd.DataFrame({"tier": [k.tier], "type": [NIT_TYPE[k.cat]]}))[0])
    else: mg = grp_iit(k.tier, k.cat)
    xl = float(x_of(gsc, yr))
    if len(obs) == 2:   # two years: average them (2025 moved to 2026 by drift + institute effect), latest weighted 2:1
        y0, g0, _ = obs[0]; v_i = X["v"][:, INST.index(k.inst)].mean() if k.inst in INST else 0.0
        xl = (2 * xl + float(x_of(g0, y0)) + mu_c + v_i) / 3
    centre = (1 - B_STAR) * xl + B_STAR * mg + mu_c
    sig_c = X["sig"][:, INST.index(k.inst)] if k.inst in INST else X["sig_new"]
    gen = (centre + np.sqrt(f(h) * s_inc2) * G1 + KAPPA * np.sqrt(f(h)) * (X["tau"][J] * U1[k.inst] + sig_c[J] * t4(S)))
    if k.system == "IIITB": ews = np.full(S, np.inf); gap_hat = np.nan
    else:
        gp = "nit" if k.system == "CCMT" else f"iit_{k.tier}"
        gobs = [float(x_of(g_, y_) - x_of(e_, y_)) for y_, g_, e_ in obs if e_ is not None]
        pr, nu_ = 1 / s_beta2, GAP[gp]["median"] / s_beta2
        for gv in gobs: pr += 1 / s_eta2; nu_ += gv / s_eta2
        gap_hat = nu_ / pr; ews = gen - (gap_hat + rng.normal(0, np.sqrt(1 / pr + s_eta2), S))
    DG[k.key], DE[k.key] = gen, ews; eff = np.minimum(gen, ews)
    q = lambda a, p: np.percentile(a, p) if np.isfinite(a).all() else np.nan
    rows.append(dict(course=k.key, system=k.system, last=f"{gsc:.0f}/{'-' if esc is None else f'{esc:.0f}'} ({yr})" + ("*" if k.key.startswith("IITK") else ""),
                     x_last=xl, group=mg, centre=centre, sd=np.std(gen), gen_q10=q(gen, 10), gen_med=np.median(gen), gen_q90=q(gen, 90),
                     gap=gap_hat, ews_med=np.median(ews), ews_q10=q(ews, 10), ews_q90=q(ews, 90),
                     eff_q10=q(eff, 10), eff_med=np.median(eff), eff_q90=q(eff, 90)))
pred = pd.DataFrame(rows)
yrs = rng.choice(list(YEARS), S)
for M in (45, 50, 55, 60, 65, 70):
    xs = np.array([float(student_x(M, y)) for y in YEARS])[np.searchsorted(list(YEARS), yrs)]
    pred[f"P{M}"] = [np.mean(xs >= np.minimum(DG[c], DE[c])) for c in pred.course]
np.savez(f"{OUT}/b3_draws.npz", courses=np.array(pred.course), gen=np.array([DG[c] for c in pred.course]),
         ews=np.array([DE[c] for c in pred.course]), yrs=yrs)
pred.to_csv(f"{OUT}/b3_pred.csv", index=False)

# ---------------- report ----------------
o = [f"pairs n={len(P)}: {dict(P.iit.value_counts())}"]
for c in ("score", "x"):
    q = post[c]
    o.append(f"[{c}] mu {summ(q['mu'])} | tau {summ(q['tau'])} | course sd of a 1-yr change by institute (t4 sd): " +
             ", ".join(f"{n} {summ(q['sig'][:, i])}" for i, n in enumerate(INST)) + f" | new institute {summ(q['sig_new'])}")
    o.append(f"   institute effects v_i: {dict(zip(INST, np.round(q['v'].mean(0), 1)))}; raw mean {P['d_' + c].mean():.1f} median {P['d_' + c].median():.1f} sd {P['d_' + c].std():.1f}")
o.append(f"[x, SE removed] mu {summ(post_noSE['mu'])}, KGP sd {summ(post_noSE['sig'][:, INST.index('Kharagpur')])}, new {summ(post_noSE['sig_new'])}")
o.append(f"P(mu>0 | x) = {np.mean(X['mu'] > 0):.2f};  common-shock yearly sd used = {np.sqrt(s_inc2):.1f};  B* (LOCO CV) = {B_STAR};  calibration kappa = {KAPPA:.2f}")
o.append(f"calibrated 1-yr course+institute change sd (x): Hyderabad {KAPPA * np.sqrt(np.median(X['sig'][:, INST.index('Hyderabad')] ** 2 + X['tau'] ** 2)):.1f}, new institute {KAPPA * np.sqrt(np.median(X['sig_new'] ** 2 + X['tau'] ** 2)):.1f}")
o.append(f"cross-section: IIT R2 {m_iit.rsquared:.2f} resid sd {np.sqrt(m_iit.mse_resid):.1f} (n={int(m_iit.nobs)}); NIT R2 {m_nit.rsquared:.2f} resid sd {np.sqrt(m_nit.mse_resid):.1f} (n={int(m_nit.nobs)})")
o.append(f"EWS gaps (x): {json.dumps({k: {kk: round(vv, 1) for kk, vv in v.items()} for k, v in GAP.items()})}; s_eta {np.sqrt(s_eta2):.1f}, s_beta {np.sqrt(s_beta2):.1f}, gap shrink {s_eta2 / (s_eta2 + s_beta2):.2f}")
o.append("BACK-TEST leave-one-COURSE-out (predict 2026 score from 2025):\n" + bt_course.round(2).to_string())
o.append("BACK-TEST leave-one-INSTITUTE-out:\n" + bt_inst.round(2).to_string())
o.append(pred.round(1).to_string())
open(f"{OUT}/b3_out.txt", "w", encoding="utf-8").write("\n".join(o)); print("\n".join(o))
json.dump(dict(B_star=B_STAR, kappa=KAPPA, mu_x=float(mu_c), s_inc=float(np.sqrt(s_inc2)), tau_med=float(np.median(X["tau"])),
               sig_hyd=float(np.median(X["sig"][:, INST.index("Hyderabad")])), sig_new=float(np.median(X["sig_new"]))),
          open(f"{OUT}/b3_params.json", "w"), indent=1)
