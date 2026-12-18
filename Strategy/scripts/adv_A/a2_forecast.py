"""A2: compositional forecast of the 2028 core paper.
M1 = time-discounted Dirichlet-multinomial on topic question counts (one DM over 55 topics).
M2 = logistic-normal subject shares (full covariance, Ledoit-Wolf) + DM topics within subject.
Rolling-origin 2-year-ahead backtest 2016-26 vs 10-year mean / EWMA(0.2) climatology ensembles. Writes a2_draws.npz."""
import numpy as np, pandas as pd
from scipy.special import digamma, gammaln
from sklearn.covariance import ledoit_wolf_shrinkage
from common import load_ee, year_matrix

rng = np.random.default_rng(2028)
Q = load_ee(); core = Q[Q.section == "CORE"].copy()
T = year_matrix(core, "t"); S = year_matrix(core, "s")
TOP = list(T.columns); SUB = list(S.columns); K = len(TOP)
sub_of = np.array([SUB.index(t.split(": ")[0]) for t in TOP])
C = core.groupby(["year", "set", "t"]).size().unstack(fill_value=0).reindex(columns=TOP, fill_value=0)
PY = C.index.get_level_values(0).values; N = C.values.astype(float)            # papers x topics (question counts)
NS = pd.Series(PY).value_counts()
PM = core.groupby(["year", "set", "s"]).marks.sum().unstack(fill_value=0)[SUB]
PM = (PM.div(PM.sum(axis=1), axis=0) * 85).values                                     # papers x subjects (marks/85)

def fit_dm(n, w, iters=300):
    """Weighted ML Dirichlet-multinomial (Minka fixed point). n: papers x K counts, w: weights."""
    m = (w @ n) / w.sum() + 1e-3; a = m / m.sum() * 20
    Np = n.sum(1)
    for _ in range(iters):
        A = a.sum()
        num = (w[:, None] * (digamma(n + a) - digamma(a))).sum(0)
        den = (w * (digamma(Np + A) - digamma(A))).sum()
        a_new = np.maximum(a * num / den, 1e-4)
        if np.abs(a_new - a).max() < 1e-7: a = a_new; break
        a = a_new
    return a

def dm_loglik(n, a):
    Np, A = n.sum(1), a.sum()
    return (gammaln(A) - gammaln(Np + A) + (gammaln(n + a) - gammaln(a)).sum(1) + gammaln(Np + 1) - gammaln(n + 1).sum(1))

def weights(py, end, lam):
    return lam ** (end - py) / pd.Series(py).map(NS).values.astype(float)

def sample_topics(p, ndraw):
    """p: ndraw x K topic probabilities -> 1-mark and 2-mark question counts (25 + 30 per paper)."""
    n1 = np.array([rng.multinomial(25, x) for x in p]); n2 = np.array([rng.multinomial(30, x) for x in p])
    return n1, n2

def draws_M1(mask, end, lam, B=40, per=50):
    n, w0 = N[mask], weights(PY[mask], end, lam)
    out = []
    for b in range(B):
        w = w0 * rng.exponential(1, len(w0))                     # Bayesian bootstrap over papers
        a = fit_dm(n, w); out.append(rng.dirichlet(a, per))
    return np.vstack(out)

def fit_M2(mask, end, lam):
    py = PY[mask]; w = weights(py, end, lam)
    z = np.log(np.maximum(PM[mask], 0.5)); z -= z.mean(1, keepdims=True)              # clr, zero-replaced
    mu = (w @ z) / w.sum(); r = z - mu
    rs = r * np.sqrt(w / w.mean())[:, None]
    Sg = rs.T @ rs / (len(r) - 1); d = ledoit_wolf_shrinkage(rs)
    Sg = (1 - d) * Sg + d * np.diag(np.diag(Sg))
    neff = w.sum() ** 2 / (w ** 2).sum()
    within = []
    for j in range(len(SUB)):
        cols = np.where(sub_of == j)[0]
        within.append((cols, fit_dm(N[mask][:, cols], w)))
    return mu, Sg, neff, within

def largest_remainder(x, tot):
    f = np.floor(x).astype(int); r = tot - f.sum(1)
    order = np.argsort(-(x - f), axis=1)
    for i in range(len(x)): f[i, order[i, :r[i]]] += 1
    return f

def draws_M2(mask, end, lam, nd=2000):
    mu, Sg, neff, within = fit_M2(mask, end, lam)
    m = rng.multivariate_normal(mu, Sg / neff, nd)                                  # parameter uncertainty
    z = m + rng.multivariate_normal(np.zeros(len(SUB)), Sg, nd)
    sh = np.exp(z); sh /= sh.sum(1, keepdims=True)
    q1, q2 = largest_remainder(25 * sh, 25), largest_remainder(30 * sh, 30)
    n1 = np.zeros((nd, K), int); n2 = np.zeros((nd, K), int)
    for j, (cols, a) in enumerate(within):
        p = rng.dirichlet(a, nd)
        for i in range(nd):
            n1[i, cols] = rng.multinomial(q1[i, j], p[i]); n2[i, cols] = rng.multinomial(q2[i, j], p[i])
    return n1, n2

def crps(ens, y, w=None):
    ens = np.asarray(ens, float); w = np.full(len(ens), 1 / len(ens)) if w is None else w / w.sum()
    if len(ens) > 400:   # sort-based formula for big samples
        o = np.argsort(ens); x, ww = ens[o], w[o]; F = np.cumsum(ww) - ww / 2
        return (ww * np.abs(x - y)).sum() - (ww * x * (2 * F - 1)).sum()
    return (w * np.abs(ens - y)).sum() - 0.5 * (w[:, None] * w[None, :] * np.abs(ens[:, None] - ens[None, :])).sum()

def marks(n1, n2): return n1 + 2 * n2
def to_sub(Mt): return np.stack([Mt[:, sub_of == j].sum(1) for j in range(len(SUB))], 1)

def evaluate(name, sample_fn, test=range(2016, 2027)):
    rows = []
    for t in test:
        mask = PY <= t - 2
        n1, n2 = sample_fn(mask, t - 2)
        Mt = marks(n1, n2).astype(float)
        k = NS[t]
        if k > 1:  # target is an average of k papers: average k independent draws
            Mt = Mt[: len(Mt) // k * k].reshape(-1, k, K).mean(1)
        Ms = to_sub(Mt)
        for lvl, M, y in (("topic", Mt, T.loc[t].values), ("subject", Ms, S.loc[t].values)):
            mu = M.mean(0); lo, hi = np.quantile(M, [0.1, 0.9], axis=0)
            for c in range(M.shape[1]):
                rows.append((name, lvl, t, c, abs(mu[c] - y[c]), crps(M[:, c], y[c]), lo[c] <= y[c] <= hi[c]))
    return pd.DataFrame(rows, columns=["model", "lvl", "t", "c", "ae", "crps", "cov80"])

def baselines(test=range(2016, 2027)):
    rows = []
    for t in test:
        for lvl, M in (("topic", T), ("subject", S)):
            H = M.loc[2010:t - 2]; y = M.loc[t].values
            for name, w in (("mean10", np.r_[np.zeros(max(len(H) - 10, 0)), np.ones(min(len(H), 10))]),
                            ("ewma0.2", 0.8 ** np.arange(len(H))[::-1])):
                for c in range(M.shape[1]):
                    x = H.iloc[:, c].values; mu = (w * x).sum() / w.sum()
                    sel = w > 0; xs, ws = x[sel], w[sel] / w[sel].sum()
                    o = np.argsort(xs); cw = np.cumsum(ws[o])
                    lo, hi = xs[o][np.searchsorted(cw, 0.1)], xs[o][min(np.searchsorted(cw, 0.9), len(xs) - 1)]
                    rows.append((name, lvl, t, c, abs(mu - y[c]), crps(xs, y[c], ws), lo <= y[c] <= hi))
    return pd.DataFrame(rows, columns=["model", "lvl", "t", "c", "ae", "crps", "cov80"])

if __name__ == "__main__":
    # self-check: DM fit recovers known parameters on simulated data
    a_true = np.array([5., 2., 1., 0.5]); p = rng.dirichlet(a_true, 400)
    sim = np.array([rng.multinomial(55, x) for x in p]).astype(float)
    a_hat = fit_dm(sim, np.ones(400)); assert np.allclose(a_hat / a_hat.sum(), a_true / a_true.sum(), atol=0.03), a_hat
    print("DM self-check ok:", a_hat.round(2))

    res = [baselines()]
    for lam in (1.0, 0.93, 0.85, 0.75):
        res.append(evaluate(f"M1 DM lam={lam}", lambda m, e, lam=lam: sample_topics(draws_M1(m, e, lam), 2000)))
        res.append(evaluate(f"M2 LN+DM lam={lam}", lambda m, e, lam=lam: draws_M2(m, e, lam)))
    R = pd.concat(res)
    summ = R.groupby(["lvl", "model"]).agg(MAE=("ae", "mean"), CRPS=("crps", "mean"), cover80=("cov80", "mean")).round(3)
    print(summ.sort_values(["lvl", "CRPS"]).to_string())
    R.to_pickle("a2_backtest.pkl")
    # paired test: best model vs mean10 on CRPS, by year (blocks), topic level
    from scipy import stats
    for lvl in ("topic", "subject"):
        sm = summ.loc[lvl]; best = sm.CRPS.idxmin()
        a = R[(R.lvl == lvl) & (R.model == best)].groupby("t").crps.mean(); b = R[(R.lvl == lvl) & (R.model == "mean10")].groupby("t").crps.mean()
        print(lvl, "best", best, "CRPS diff vs mean10 per year:", (a - b).round(3).tolist(), "Wilcoxon p=%.3f" % stats.wilcoxon(a - b).pvalue,
              "| DM-test-ish mean diff %.3f se %.3f" % ((a - b).mean(), (a - b).std(ddof=1) / np.sqrt(len(a))))
