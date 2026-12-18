"""A3: choose study hours per topic to maximise P(total >= 65) (and >= 60) using the joint A2 predictive draws."""
import numpy as np, pandas as pd
from scipy.optimize import minimize
from scipy.stats import norm
from common import load_ee, year_matrix, HOURS

rng = np.random.default_rng(65)
D = np.load("a2_draws.npz"); TOP = list(D["topics"]); SUB = list(D["subs"]); sub_of = D["sub_of"]
n1, n2 = D["n1"].astype(float), D["n2"].astype(float)
Q = load_ee(); core = Q[Q.section == "CORE"]
T = year_matrix(core, "t").loc[2016:].mean().reindex(TOP).fillna(0)
mcq = core[core.year >= 2016].groupby("t").mcq.mean().reindex(TOP).fillna(core[core.year >= 2016].mcq.mean()).values
ga_mcq = Q[(Q.section == "GA") & (Q.year >= 2016)].mcq.mean()
SILLY, CEIL, MIN_H = 0.07, 0.9, 3.0

# full-preparation hours per topic: subject hours split by the topic's share of its subject's 2016-26 marks, min 3 h
H = np.zeros(len(TOP))
for j, s in enumerate(SUB):
    c = np.where(sub_of == j)[0]; sh = T.values[c] / T.values[c].sum(); h = sh * HOURS[s]
    lo = np.zeros(len(c), bool)
    for _ in range(10):  # floor at 3 h, rescale the rest so the subject total is unchanged
        lo |= h < MIN_H - 1e-9; h[lo] = MIN_H; free = ~lo
        h[free] = sh[free] / sh[free].sum() * (HOURS[s] - MIN_H * lo.sum())
    H[c] = h
assert np.isclose(H.sum(), sum(HOURS.values())) and H.min() >= MIN_H - 1e-9
# append GA as item 55: 15 marks (5x1 + 5x2), ceiling 1.0 so that p(50 h) = 0.9
H = np.r_[H, 50.0]; CE = np.r_[np.full(len(TOP), CEIL), 1.0]; TAU = H / 2.3; MC = np.r_[mcq, ga_mcq]
N1 = np.c_[n1, np.full(len(n1), 5.0)]; N2 = np.c_[n2, np.full(len(n2), 5.0)]
M1, M2 = N1 + 2 * N2, N1 + 4 * N2                  # sum of marks, sum of squared marks per item
NAMES = TOP + ["GA"]
a_ = (1 - SILLY) + SILLY * MC / 9; b_ = (1 - SILLY) - SILLY * MC / 3   # per unit-mark question: E[X^2]/p and E[X]/p

def ps(h): return CE * (1 - np.exp(-h / TAU))
def dps(h): return CE * np.exp(-h / TAU) / TAU
OPT, EVAL = slice(0, 6000), slice(6000, None)

def p_target(h, thr, sl=OPT, grad=False):
    p = ps(h); e = p * b_; v = p * a_ - (p * b_) ** 2
    mu = M1[sl] @ e; s2 = M2[sl] @ v; sg = np.sqrt(s2); z = (mu - thr + 1 / 6) / sg
    P = norm.cdf(z).mean()
    if not grad: return P
    de = dps(h) * b_; dv = dps(h) * (a_ - 2 * p * b_ ** 2)
    dz = (M1[sl] * de) / sg[:, None] - ((mu - thr + 1 / 6) / (2 * sg ** 3))[:, None] * (M2[sl] * dv)
    return P, (norm.pdf(z)[:, None] * dz).mean(0)

def simulate(h, sl=EVAL):
    """Exact Monte Carlo: every question solved w.p. p, silly error 7% (MCQ silly error costs 1/3 of marks)."""
    p = ps(h); pc = p * (1 - SILLY); pw = p * SILLY * MC
    sc = 0
    for N, m in ((N1[sl], 1), (N2[sl], 2)):
        c = rng.binomial(N.astype(int), pc); w = rng.binomial((N - c).astype(int), np.minimum(pw / np.maximum(1 - pc, 1e-9), 1))
        sc = sc + m * (c - w / 3).sum(1)
    return sc

def max_expected(B):
    wb = M1.mean(0) * b_ * CE / TAU
    lo, hi = 1e-8, wb.max()
    for _ in range(200):
        lam = np.sqrt(lo * hi); h = np.maximum(TAU * np.log(np.maximum(wb / lam, 1e-300)), 0)
        lo, hi = (lam, hi) if h.sum() > B else (lo, lam)
    return h * B / h.sum()

def max_prob(B, thr, starts):
    best = None
    for h0 in starts:
        r = minimize(lambda h: tuple(-x for x in p_target(h, thr, grad=True)), h0, jac=True, method="SLSQP",
                     bounds=[(0, 4 * x) for x in H], constraints=[{"type": "eq", "fun": lambda h: h.sum() - B, "jac": lambda h: np.ones_like(h)}],
                     options={"maxiter": 500, "ftol": 1e-10})
        if best is None or r.fun < best.fun: best = r
    return best.x

if __name__ == "__main__":
    print("full-prep hours total %.0f (core %.0f + GA 50)" % (H.sum(), H[:-1].sum()))
    rows, POL = [], {}
    for B in (500, 650, 800, 1000):
        pa = H * B / H.sum(); pb = max_expected(B)
        pc = max_prob(B, 65, [pb, pa]); pd60 = max_prob(B, 60, [pb, pa])
        for name, h in (("a proportional", pa), ("b max E[marks]", pb), ("c max P(>=65)", pc), ("c' max P(>=60)", pd60)):
            s = simulate(h); POL[(B, name)] = h
            rows.append((B, name, s.mean(), s.std(), np.quantile(s, 0.1), (s >= 65).mean(), (s >= 60).mean(), p_target(h, 65, EVAL)))
    R = pd.DataFrame(rows, columns=["hours", "policy", "mean", "sd", "p10", "P>=65", "P>=60", "P65_normal_approx"])
    print(R.round(3).to_string(index=False))
    # bootstrap SE of P(>=65) at 800h (Monte Carlo + draw uncertainty)
    s = simulate(POL[(800, "c max P(>=65)")]); print("MC s.e. of P(>=65) at 800 h: %.4f" % np.sqrt((s >= 65).mean() * (1 - (s >= 65).mean()) / len(s)))

    A = pd.DataFrame({"topic": NAMES, "full_h": H, "prop_800": POL[(800, "a proportional")], "Emax_800": POL[(800, "b max E[marks]")],
                      "P65_800": POL[(800, "c max P(>=65)")], "P60_800": POL[(800, "c' max P(>=60)")], "P65_650": POL[(650, "c max P(>=65)")],
                      "P65_500": POL[(500, "c max P(>=65)")], "E_marks": M1.mean(0), "mcq": MC})
    A["ratio"] = A.P65_800 / A.prop_800
    A["mph_full"] = A.E_marks * ps(A.full_h.values) * b_ / A.full_h * 100   # marks per 100 h at full prep
    pd.set_option("display.width", 250)
    print(A.sort_values("ratio").round(2).to_string(index=False)); A.to_csv("a3_alloc.csv", index=False)
    sub = A.assign(s=[SUB[i] for i in sub_of] + ["GA"]).groupby("s")[["full_h", "prop_800", "Emax_800", "P65_800", "P60_800", "P65_650", "P65_500"]].sum()
    print(sub.round(0).to_string())

    # hedging: covariance contribution of subject pairs to score variance under the P65 policy
    h = POL[(800, "c max P(>=65)")]; e = ps(h) * b_
    contrib = M1 * e; Ssub = np.stack([contrib[:, :-1][:, sub_of == j].sum(1) for j in range(len(SUB))], 1)
    Cv = np.cov(Ssub.T); tot = contrib.sum(1).var()
    pairs = sorted(((2 * Cv[i, j], SUB[i], SUB[j], np.corrcoef(Ssub[:, i], Ssub[:, j])[0, 1]) for i in range(len(SUB)) for j in range(i + 1, len(SUB))))
    print("score variance from composition %.2f (sum of subject variances %.2f)" % (tot, np.trace(Cv)))
    for c, a, b, r in pairs[:6]: print(f"hedge {a}-{b}: 2cov {c:+.2f} marks^2, corr {r:+.2f}")
    # value of hedging: same hours, but composition draws with subject shares shuffled independently
    perm = np.stack([rng.permutation(len(Ssub)) for _ in SUB], 1)
    ind = np.take_along_axis(Ssub, perm, 0).sum(1)
    print("composition sd joint %.2f vs independent-subjects %.2f" % (Ssub.sum(1).std(), ind.std()))
