"""E4. Topic co-occurrence / substitution inside one paper, and 1-mark -> 2-mark escalation across years.
Run: python e4_cooccur.py   (prints every number used in E_Cooccurrence_and_Order.md)"""
import numpy as np, pandas as pd
from scipy.stats import rankdata
from common import load, bh, OTHER

rng = np.random.default_rng(7)
B = 2000
Q = load()
C = Q[Q.section == "CORE"].reset_index(drop=True)
papers = sorted(C.set.unique()); P = {p: i for i, p in enumerate(papers)}
pi = C.set.map(P).values
tot = np.bincount(pi, weights=C.marks.values)

def shuffled(col, strata):
    """Shuffle labels within strata: keeps each paper's subject marks and each label's total, breaks co-occurrence."""
    lab = C[col].values.copy()
    for idx in strata:
        lab[idx] = lab[rng.permutation(idx)]
    return lab

C["era"] = pd.cut(C.year, [2006, 2013, 2019, 2026], labels=["07-13", "14-19", "20-26"])
# era in the strata: OCR quality and wording differ by era, which otherwise makes same-era labels look linked
strata = [g.index.values for _, g in C.groupby(["s", "marks", "era"], observed=True)]
print("share of core questions with no microtopic match, by era:",
      C.assign(o=C.micro == OTHER).groupby("era", observed=True).o.mean().round(2).to_dict())

# ---------- A. topic pairs: Spearman of marks per paper ----------
def codes(lab, cats):
    ix = {c: i for i, c in enumerate(cats)}
    return np.array([ix.get(x, -1) for x in lab])

def topic_matrix(lab, cats):
    k = codes(lab, cats)
    X = np.zeros((len(papers), len(cats)))
    ok = k >= 0
    np.add.at(X, (pi[ok], k[ok]), C.marks.values[ok])
    return X / tot[:, None] * 85

cnt = C.t.value_counts(); T = sorted(cnt[cnt >= 10].index)
def spear(lab):
    X = topic_matrix(lab, T)
    return np.corrcoef(np.apply_along_axis(rankdata, 0, X), rowvar=False)

obs = spear(C.t.values)
null = np.array([spear(shuffled("t", strata)) for _ in range(B)])
iu = np.triu_indices(len(T), 1)
o, nm = obs[iu], null[:, iu[0], iu[1]]
p = (1 + (np.abs(nm - nm.mean(0)) >= np.abs(o - nm.mean(0))).sum(0)) / (B + 1)
A = pd.DataFrame({"a": np.array(T)[iu[0]], "b": np.array(T)[iu[1]], "rho": o, "null": nm.mean(0),
                  "excess": o - nm.mean(0), "p": p})
A["q"] = bh(A.p); A["same"] = A.a.str.split(":").str[0] == A.b.str.split(":").str[0]
print(f"A. {len(papers)} papers, {len(T)} topics (>=10 questions), {len(A)} pairs")
print("pairs p<0.01:", (A.p < .01).sum(), " expected by chance:", round(len(A) * .01, 1), " q<0.10:", (A.q < .1).sum())
print(A.sort_values("p").head(15).round(3).to_string(index=False))

# ---------- B. microtopic pairs: same-paper co-occurrence lift ----------
Cm = C[C.micro != OTHER]
pres = Cm.groupby(["set", "m"]).size().unstack(fill_value=0).reindex(papers, fill_value=0) > 0
keep = pres.columns[(pres.sum() >= 5) & (pres.sum() <= len(papers) - 5)]
Mc = list(keep)
def cooc(lab):
    k = codes(lab, Mc)
    X = np.zeros((len(papers), len(Mc)))
    np.add.at(X, (pi[k >= 0], k[k >= 0]), 1)
    X = (X > 0).astype(float)
    return X.T @ X
obsM = cooc(C.m.values)
nullM = np.array([cooc(shuffled("m", strata)) for _ in range(B)])
iu2 = np.triu_indices(len(Mc), 1)
o2, n2 = obsM[iu2], nullM[:, iu2[0], iu2[1]]
hi = (1 + (n2 >= o2).sum(0)) / (B + 1); lo = (1 + (n2 <= o2).sum(0)) / (B + 1)
Bm = pd.DataFrame({"a": np.array(Mc)[iu2[0]], "b": np.array(Mc)[iu2[1]], "together": o2,
                   "null": n2.mean(0), "lift": o2 / np.maximum(n2.mean(0), 1e-9), "p": np.minimum(1, 2 * np.minimum(hi, lo))})
Bm["q"] = bh(Bm.p)
print(f"\nB. {len(Mc)} microtopics (in 5..{len(papers)-5} papers), {len(Bm)} pairs; p<0.01: {(Bm.p<.01).sum()} "
      f"(chance {len(Bm)*.01:.1f}); q<0.10: {(Bm.q<.1).sum()}")
print(Bm.sort_values("p").head(15).round(3).to_string(index=False))

# ---------- C. escalation: does a 1-mark question in year t lead to a 2-mark one next year? ----------
yrs = sorted(C.year.unique()); ns = C.groupby("year").set.nunique()
g = Cm.groupby(["m", "year"]).marks
one = g.apply(lambda s: (s == 1).any()).unstack(fill_value=False).reindex(columns=yrs, fill_value=False)
two = g.apply(lambda s: (s == 2).any()).unstack(fill_value=False).reindex(columns=yrs, fill_value=False)
mt = one.index.intersection(two.index)
one, two = one.loc[mt].values, two.loc[mt].values
any_ = one | two
s1 = one & ~two                                    # asked only as 1-mark in year t
lns = np.log(ns.reindex(yrs).values)

def fe_coef(Y, Xs, h=1):
    """Within-microtopic (fixed-effects) linear probability model: Y[t+h] ~ s1[t] + two[t] + log(#sets[t+h])."""
    rows = []
    for j in range(Y.shape[0]):
        for t in range(len(yrs) - h):
            yv = Y[j, t + 1:t + 1 + h].any()
            rows.append((j, yv, Xs[0][j, t], Xs[1][j, t], lns[t + 1:t + 1 + h].mean()))
    D = pd.DataFrame(rows, columns=["j", "y", "s1", "s2", "ln"]).astype(float)
    D = D - D.groupby("j").transform("mean"); D = D.drop(columns="j")
    X = D[["s1", "s2", "ln"]].values
    return np.linalg.lstsq(X, D.y.values, rcond=None)[0][:2]

for h, name in [(1, "next year"), (2, "within 2 years")]:
    b = fe_coef(two, (s1, two), h)
    nb = []
    for _ in range(500):                            # circular shift of each microtopic's outcome series
        sh = np.array([np.roll(r, rng.integers(1, len(yrs))) for r in two])
        nb.append(fe_coef(sh, (s1, two), h))
    nb = np.array(nb)
    pv = (1 + (np.abs(nb - nb.mean(0)) >= np.abs(b - nb.mean(0))).sum(0)) / (len(nb) + 1)
    print(f"\nC. 2-mark question {name}: effect vs 'not asked' (pp, shift-null corrected)")
    print(f"   1-mark only in t: {100*(b[0]-nb[:,0].mean()):+.1f} pp  p={pv[0]:.3f}")
    print(f"   2-mark in t     : {100*(b[1]-nb[:,1].mean()):+.1f} pp  p={pv[1]:.3f}")

# raw rates (2014+ format), for the table
T1 = []
for t in range(len(yrs) - 1):
    if yrs[t] < 2014: continue
    for j in range(len(mt)):
        st = "2-mark" if two[j, t] else ("1-mark only" if one[j, t] else "not asked")
        T1.append((st, two[j, t + 1], any_[j, t + 1]))
T1 = pd.DataFrame(T1, columns=["state", "two_next", "any_next"])
print("\nRaw rates, t = 2014..2025:\n", T1.groupby("state").agg(n=("two_next", "size"), p2=("two_next", "mean"),
      pany=("any_next", "mean")).round(3).to_string())
print(f"\nmicrotopics in panel: {len(mt)}")
