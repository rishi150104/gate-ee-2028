"""B2a: cutoff-decay curve over COAP rounds 1-10, pooled with course random effects (two-stage empirical Bayes).
c[c,r] = R1_c - A_c * h(r),  h(1)=0, h(10)=1  (A_c = total R1->R10 drop of course c)
Stage 1: shape theta by profile least squares (A_c free per course, closed form) -- only courses with >=2 post-R1 points inform it.
Stage 2: log A_c ~ N(a + b*(R1-600)/100 + e*EWS, s^2) fitted to the stage-1 A_c (method of moments for s after removing
         the sampling noise of each A_c).  Shapes: exponential saturation vs logistic, compared by leave-one-course-out CV."""
import numpy as np, json
from scipy.optimize import minimize
import statsmodels.api as sm
from common import ROUNDS, ROUNDS_EWS, OUT

def h_exp(r, th): k = np.exp(th[0]); return (1 - np.exp(-k * (np.asarray(r, float) - 1))) / (1 - np.exp(-9 * k))
def h_log(r, th):
    r0, w = th[0], np.exp(th[1]); L = lambda x: 1 / (1 + np.exp(-(np.asarray(x, float) - r0) / w))
    return (L(r) - L(1)) / (L(10) - L(1))
SHAPES = {"exponential": (h_exp, [np.log(0.3)]), "logistic": (h_log, [3.0, np.log(1.5)])}
data = [(k, 0, v) for k, v in ROUNDS.items() if 1 in v] + [(k + " [EWS]", 1, v) for k, v in ROUNDS_EWS.items() if 1 in v and len(v) > 1]

def A_hat(v, hf, th):
    rs = np.array([r for r in v if r > 1], float); d = np.array([v[1] - v[r] for r in v if r > 1], float); hh = hf(rs, th)
    return float(hh @ d / (hh @ hh)), d - (hh @ d / (hh @ hh)) * hh
def sse(th, hf, rows): return sum(np.sum(A_hat(v, hf, th)[1] ** 2) for _, _, v in rows)
def fit_shape(shape, rows):
    hf, th0 = SHAPES[shape]; multi = [x for x in rows if len(x[2]) >= 3]
    r = minimize(sse, th0, args=(hf, multi), method="Nelder-Mead"); return r.x, hf, multi, r.fun
def cv(shape):  # leave one multi-point course out: fit shape on the rest, predict its interior points from R1 + last point
    hf, _ = SHAPES[shape]; multi = [x for x in data if len(x[2]) >= 3]; err = []
    for i, (n, e, v) in enumerate(multi):
        th, *_ = fit_shape(shape, multi[:i] + multi[i + 1:]); rs = sorted(r for r in v if r > 1)
        A = (v[1] - v[rs[-1]]) / hf(rs[-1], th); err += [v[q] - (v[1] - A * hf(q, th)) for q in rs[:-1]]
    return np.array(err)

def stage2(th, hf):
    rows = []
    for n, e, v in data:
        A, _ = A_hat(v, hf, th); rl = max(r for r in v if r > 1)
        if A > 0: rows.append((n, e, v[1], A, rl))
    y = np.log([r[3] for r in rows]); X = sm.add_constant(np.c_[[(r[2] - 600) / 100 for r in rows], [r[1] for r in rows]])
    w = np.array([hf(r[4], th) for r in rows]) ** 2       # A from a late last-round is better determined
    m = sm.WLS(y, X, weights=w).fit()
    return m, rows

def drop_quantiles(R1, ews, fit, r):  # predictive distribution of R1 - cutoff at round r
    a, b, e = fit["coef"]; s = fit["s"]; mu = a + b * (R1 - 600) / 100 + e * ews
    return {q: float(np.exp(mu + s * z) * fit["h"][r - 1]) for q, z in ((10, -1.2816), (50, 0), (90, 1.2816))}

if __name__ == "__main__":
    res = {}
    for shape in SHAPES:
        th, hf, multi, f = fit_shape(shape, data); e_cv = cv(shape)
        n_pts = sum(len(v) - 1 for _, _, v in multi); k_free = len(multi) + len(th)
        sigma = np.sqrt(f / max(n_pts - k_free, 1))
        res[shape] = dict(theta=list(map(float, th)), sse=float(f), n_multi_courses=len(multi), n_points=n_pts, sigma_obs=float(sigma),
                          rmse_cv=float(np.sqrt(np.mean(e_cv ** 2))), mae_cv=float(np.mean(np.abs(e_cv))), n_cv=len(e_cv),
                          h=[float(hf(q, th)) for q in range(1, 11)])
        print(shape, {k: (np.round(v, 3) if isinstance(v, float) else v) for k, v in res[shape].items()})
    # linear (straight-line) benchmark: h(r) = (r-1)/9
    lin = lambda r, th: (np.asarray(r, float) - 1) / 9
    multi = [x for x in data if len(x[2]) >= 3]; err = []
    for n, e, v in multi:
        rs = sorted(r for r in v if r > 1); A = (v[1] - v[rs[-1]]) / lin(rs[-1], 0); err += [v[q] - (v[1] - A * lin(q, 0)) for q in rs[:-1]]
    res["linear_benchmark_rmse_cv"] = float(np.sqrt(np.mean(np.square(err)))); print("linear CV rmse", res["linear_benchmark_rmse_cv"])
    best = min(SHAPES, key=lambda s: res[s]["rmse_cv"]); res["best"] = best
    th = np.array(res[best]["theta"]); hf = SHAPES[best][0]
    m, rows = stage2(th, hf)
    resid_var = np.average(m.resid ** 2, weights=m.model.weights)
    s = float(np.sqrt(max(resid_var - (res[best]["sigma_obs"] / 150) ** 2, 0.01)))   # remove ~sampling noise of log A
    res["stage2"] = dict(coef=list(map(float, m.params)), se=list(map(float, m.bse)), p=list(map(float, m.pvalues)), s=s, n=len(rows),
                         h=res[best]["h"], courses={r[0]: dict(R1=r[2], A=round(r[3], 1), last_round=r[4]) for r in rows})
    print(m.summary().tables[1]); print("random-effect sd of log A:", round(s, 3))
    for R1 in (500, 600, 700, 800, 900):
        print(R1, "R1->R10 drop q10/50/90:", {q: round(v) for q, v in drop_quantiles(R1, 0, res["stage2"], 10).items()},
              " EWS:", {q: round(v) for q, v in drop_quantiles(R1, 1, res["stage2"], 10).items()})
    json.dump(res, open(f"{OUT}/decay_fit.json", "w"), indent=1)
