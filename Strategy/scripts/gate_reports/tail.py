"""Section I of Official_GATE_Reports_EE.md: generalized Pareto (GPD) tail model, marks -> AIR.
Run from this folder: py -3.13 tail.py   (needs numpy, scipy). Prints the markdown section.

Data per year = cumulative counts N(x) 'candidates at or above x marks' at
  - the marks-histogram edges u, u+10, ..., 90, and
  - the official rank at each 100-point score edge, converted to marks with that year's Mq/Mt.
Model above the threshold u (default 50 marks; `py -3.13 tail.py 40` for the sensitivity run): N(x) = N(u) * (1 + xi (x-u)/sigma)^(-1/xi); xi < 0 means a finite top mark u - sigma/xi.
Fit = interval-censored multinomial likelihood. Uncertainty = parametric bootstrap + binomial noise in the rank + the year's own misfit (the two official
sources disagree by up to ~20% at some points), added as log-normal noise with the RMS log residual.
"""
import contextlib, io, sys
import numpy as np
from scipy.optimize import minimize

with contextlib.redirect_stdout(io.StringIO()):      # official.py prints its report on import
    from official import INFO, MK, RK, Y, marks

sys.stdout.reconfigure(encoding="utf-8")
U, B = (float(sys.argv[1]) if len(sys.argv) > 1 else 50.0), 400   # threshold in marks: must be a histogram edge (40 or 50)
assert U in (40.0, 50.0)
rng = np.random.default_rng(0)


def points(y):
    """Sorted (marks, count at or above) with marks >= U; made non-increasing."""
    c = np.array(MK[y][1:], float)
    pts = {float(e): c[i:].sum() for i, e in enumerate(range(0, 100, 10)) if e >= U}
    for k, (_, end) in enumerate(RK[y]):             # band [200+100k, 300+100k) ends at rank `end`
        m = float(marks(200 + 100 * k, y))
        if m > U: pts[round(m, 2)] = float(end)
    x = np.array(sorted(pts)); n = np.array([pts[v] for v in x])
    return x, np.minimum.accumulate(n)               # the two sources disagree by a few candidates


def surv(x, sig, xi):
    z = np.maximum(1 + xi * (np.asarray(x, float) - U) / sig, 1e-12)
    return np.exp(-(np.asarray(x, float) - U) / sig) if abs(xi) < 1e-8 else z ** (-1 / xi)


def cells(x, n):
    return np.append(n[:-1] - n[1:], n[-1])          # counts in [x_i, x_i+1), last cell = [x_k, inf)


def fit(x, k, starts=None):
    xtop = x[np.nonzero(k)[0][-1]]
    def nll(p):
        sig, xi = np.exp(p[0]), p[1]
        if xi < 0 and U - sig / xi <= xtop: return 1e12   # top mark must lie above the last occupied cell
        s = surv(x, sig, xi); pr = np.maximum(np.append(s[:-1] - s[1:], s[-1]), 1e-300)
        return -(k * np.log(pr)).sum()
    best = min((minimize(nll, [np.log(s0), x0], method="Nelder-Mead", options=dict(xatol=1e-7, fatol=1e-9, maxiter=4000))
                for s0, x0 in (starts or [(a, b) for a in (6, 10, 15) for b in (-0.2, -0.05, 0.05)])), key=lambda r: r.fun)
    return np.exp(best.x[0]), best.x[1]


def boot(x, k, sig, xi):
    s = surv(x, sig, xi); pr = np.append(s[:-1] - s[1:], s[-1]); pr = pr / pr.sum()
    return np.array([fit(x, rng.multinomial(int(k.sum()), pr).astype(float), [(sig, xi)]) for _ in range(B)])


def loglin(xq, x, n):
    return float(np.exp(np.interp(xq, x, np.log(np.maximum(n, 0.5)))))


FIT = {}
for y in Y:
    x, n = points(y); k = cells(x, n); sig, xi = fit(x, k)
    ok = n >= 20; rs = float(np.sqrt(np.mean(np.log(n[0] * surv(x[ok], sig, xi) / n[ok]) ** 2)))
    FIT[y] = dict(x=x, n=n, k=k, sig=sig, xi=xi, bs=boot(x, k, sig, xi), rs=rs)

out = []; P = out.append
P(f"## I. Tail model: marks → AIR with intervals (generalized Pareto above {U:.0f} marks)")
P("Script: `Strategy/scripts/gate_reports/tail.py`. Sections B and C join the official points with straight lines on a log scale and give no error band. "
  "This section fits one smooth curve per year to all the points above the threshold (histogram edges plus the official rank at each score edge) and attaches a 90% interval.")

P("\n### I.1 Fit per year")
P("| Year | At or above threshold | Points used | Scale σ (marks) | Shape ξ (90% interval) | Implied top mark (90% interval) | Actual topper | Typical / worst error at a data point |")
P("|---|---|---|---|---|---|---|---|")
for y in Y:
    f = FIT[y]; bs = f["bs"]; top = np.where(bs[:, 1] < 0, U - bs[:, 0] / bs[:, 1], 1e9)
    e = f["n"][0] * surv(f["x"], f["sig"], f["xi"]); ok = f["n"] >= 20
    werr = np.max(np.abs(e[ok] / f["n"][ok] - 1))
    lo, hi = np.percentile(top, [5, 95]); pt = U - f["sig"] / f["xi"] if f["xi"] < 0 else np.inf
    fm = lambda v: "none" if not np.isfinite(v) or v > 200 else f"{v:.0f}"
    P(f"| {y} | {f['n'][0]:,.0f} | {len(f['x'])} | {f['sig']:.1f} | {f['xi']:+.3f} ({np.percentile(bs[:,1],5):+.3f} to {np.percentile(bs[:,1],95):+.3f}) | "
      f"{fm(pt)} ({fm(lo)} to {fm(hi)}) | {INFO[y]['top']} | {np.expm1(f["rs"]):.0%} / {werr:.0%} |")
P("\n- ξ < 0 means the tail is thinner than an exponential and ends at a finite top mark. ξ = 0 is the straight line on a log scale that sections C and G assume.")
P("- The last column compares the fitted curve with the official counts at points holding 20 or more candidates.")

P("\n### I.2 Checks against numbers the fit did not use")
P("**(a) Topper and Mt.** Expected number of candidates at or above the actual topper's marks (ideal: about 1), and the model's mean marks of the top 0.1% against the official Mt.")
P("\n| Year | Topper marks | Model count at or above topper | Top 0.1% size | Model mean of the top 0.1% | Official Mt |")
P("|---|---|---|---|---|---|")
for y in Y:
    f = FIT[y]; N0 = f["n"][0]; m = max(10, round(INFO[y]["app"] * 0.001))
    q = (np.arange(1, m + 1) - 0.5) / N0                       # survival level of the j-th best candidate
    xq = U + f["sig"] * (q ** (-f["xi"]) - 1) / f["xi"]
    P(f"| {y} | {INFO[y]['top']} | {N0 * float(surv(INFO[y]['top'], f['sig'], f['xi'])):.1f} | {m} | {xq.mean():.1f} | {INFO[y]['Mt']} |")
P("\n**(b) Leave one point out.** Each interior point is hidden in turn and predicted from the rest, by this model and by the log-linear interpolation of sections B and C.")
P("\n| Year | Points tested | Median error, GPD | Median error, log-linear | Worst error, GPD | Worst error, log-linear |")
P("|---|---|---|---|---|---|")
allg, alll = [], []
for y in Y:
    f = FIT[y]; x, n = f["x"], f["n"]; g, l = [], []
    for i in range(1, len(x) - 1):
        if n[i] < 20: continue
        xx, nn = np.delete(x, i), np.delete(n, i); s, v = fit(xx, cells(xx, nn))
        g.append(abs(np.log(nn[0] * float(surv(x[i], s, v)) / n[i]))); l.append(abs(np.log(loglin(x[i], xx, nn) / n[i])))
    allg += g; alll += l
    P(f"| {y} | {len(g)} | {np.expm1(np.median(g)):.0%} | {np.expm1(np.median(l)):.0%} | {np.expm1(max(g)):.0%} | {np.expm1(max(l)):.0%} |")
P(f"| All | {len(allg)} | {np.expm1(np.median(allg)):.0%} | {np.expm1(np.median(alll)):.0%} | {np.expm1(max(allg)):.0%} | {np.expm1(max(alll)):.0%} |")

P("\n### I.3 AIR at a given raw mark (median, 90% interval)")
P("The interval covers the fit uncertainty, the year's own misfit (I.1, last column) and the chance spread of how many candidates land above you. It does not cover a change in paper difficulty; the last column does that by mixing 2024–26 with equal weight.")
MARKS = [m for m in (45, 50, 55, 60, 65, 70, 75, 80) if m > U]
def draws(y, m):
    f = FIT[y]; s = np.clip([float(surv(m, a, b)) for a, b in f["bs"]], 0, 1)
    s = np.clip(np.repeat(s, 20) * np.exp(rng.normal(0, f["rs"], len(s) * 20)), 0, 1)
    return 1 + rng.binomial(int(f["n"][0]), s)
def band(d):
    a, b, c = np.percentile(d, [5, 50, 95]); return f"{b:,.0f} ({a:,.0f}–{c:,.0f})"
P("\n| Marks | " + " | ".join(str(y) for y in Y) + " | 2024–26 mixed (a 2028-like year) | Section C, 2026 |"); P("|---|" + "---|" * (len(Y) + 2))
for m in MARKS:
    d = {y: draws(y, m) for y in Y}
    c26 = loglin(m, np.arange(0, 101, 10.), np.array([sum(MK[2026][1 + i:]) for i in range(10)] + [0.0]))
    P(f"| {m} | " + " | ".join(band(d[y]) for y in Y) + f" | {band(np.concatenate([d[y] for y in Y[1:]]))} | {c26:,.0f} |")

P("\n### I.4 Marks needed for a target AIR (point estimate)")
P("\n| AIR | " + " | ".join(str(y) for y in Y) + " | 2024–26 range |"); P("|---|" + "---|" * (len(Y) + 1))
for r in [10, 25, 50, 100, 200, 300, 500, 1000]:
    v = {}
    for y in Y:
        f = FIT[y]; q = (r - 1 + 0.5) / f["n"][0]; v[y] = U + f["sig"] * (q ** (-f["xi"]) - 1) / f["xi"] if q < 1 else np.nan
    fm = lambda t: f"below {U:.0f}" if np.isnan(t) else f"{t:.1f}"
    w = [v[y] for y in Y[1:]]
    P(f"| {r} | " + " | ".join(fm(v[y]) for y in Y) + " | " + ("n/a" if np.isnan(w).any() else f"{min(w):.1f}–{max(w):.1f}") + " |")

print("\n".join(out))

# self-checks
for y in Y:
    f = FIT[y]
    assert abs(float(surv(U, f["sig"], f["xi"])) - 1) < 1e-12 and np.all(np.diff(f["n"]) <= 0) and f["k"].sum() == f["n"][0]
xs = U + np.array([0., 10, 20, 30]); s0, x0 = 9.0, -0.12            # recover known parameters from exact expected counts
kk = cells(xs, 1e5 * surv(xs, s0, x0)); a, b = fit(xs, kk); assert abs(a - s0) < 0.05 and abs(b - x0) < 0.01, (a, b)
