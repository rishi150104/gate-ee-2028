"""A4: latent concept clusters (NMF on word TF-IDF of EE + EC + IN core questions)."""
import numpy as np, pandas as pd, re
from sklearn.feature_extraction.text import TfidfVectorizer, CountVectorizer, ENGLISH_STOP_WORDS
from sklearn.decomposition import NMF
from common import load_x, clean, SUBJ

X = load_x(); X = X[X.paper.isin(["EE", "EC", "IN"]) & X.cat.isin(["CORE", "MATH"])].reset_index(drop=True)
X["s"] = X.eesub.map(SUBJ)
STOP = set(ENGLISH_STOP_WORDS) | set("""shown figure given value following true statement statements correct answer consider respectively round
decimal places place nearest integer find obtained question options option marks mark carry wrong type nat mcq msq select choice
units unit assume assuming approximately close equal equals let denotes denoted defined case number used using having shown
paper page organizing institute gate engineering electrical electronics communication instrumentation note real positive negative
values magnitude total required expressed rounded figures correctly closest best represents represented describes ratio""".split())
txt = [re.sub(r"[^a-z ]", " ", re.sub(r"organi[sz]ing ?institute ?:? ?(iit|iisc) ?[a-z]+|gate ?20\d\d|page ?\d+ ?of ?\d+", " ", clean(t))) for t in X.text]
vec = TfidfVectorizer(stop_words=list(STOP), token_pattern=r"\b[a-z]{3,}\b", ngram_range=(1, 2), min_df=5, max_df=0.25, sublinear_tf=True)
V = vec.fit_transform(txt); terms = np.array(vec.get_feature_names_out())
Bin = (CountVectorizer(vocabulary=vec.vocabulary_, token_pattern=r"\b[a-z]{3,}\b", ngram_range=(1, 2)).fit_transform(txt) > 0).astype(float).tocsc()
ndoc = Bin.shape[0]; df = np.asarray(Bin.sum(0)).ravel()
print("docs", V.shape, "EE/EC/IN", X.paper.value_counts().to_dict())

def npmi(top):
    sc = []
    for i in range(len(top)):
        for j in range(i + 1, len(top)):
            a, b = top[i], top[j]; co = Bin[:, a].multiply(Bin[:, b]).sum()
            if co == 0: sc.append(-1); continue
            pij = co / ndoc; pi, pj = df[a] / ndoc, df[b] / ndoc
            sc.append(np.log(pij / (pi * pj)) / -np.log(pij))
    return np.mean(sc)

res = {}
for k in (15, 20, 25, 30, 35, 40):
    m = NMF(k, init="nndsvda", random_state=0, max_iter=600, alpha_W=0.0, l1_ratio=0.0); W = m.fit_transform(V); Hm = m.components_
    coh = [npmi(np.argsort(-h)[:10]) for h in Hm]
    # stability: same k, different seed, mean best-match cosine of topic-term vectors
    H2 = NMF(k, init="random", random_state=1, max_iter=600).fit(V).components_
    nrm = lambda A: A / np.linalg.norm(A, axis=1, keepdims=True)
    stab = (nrm(Hm) @ nrm(H2).T).max(1).mean()
    res[k] = (m, W, Hm); print(f"k={k}: recon err {m.reconstruction_err_:.2f}, mean NPMI {np.mean(coh):.3f}, median {np.median(coh):.3f}, seed-stability {stab:.3f}")

K = 20; m, W, Hm = res[K]
Wn = W / np.maximum(W.sum(1, keepdims=True), 1e-12)          # fractional membership per question
X["f"] = W.argmax(1); X["fmax"] = Wn.max(1)
nset = X[X.paper == "EE"].groupby("year").set.nunique()
ee = (X.paper == "EE").values; rec = ee & (X.year >= 2016).values
w_marks = (X.marks / X.year.map(nset)).fillna(0).values
print("\nmean max membership %.2f; questions with zero loading %d" % (X.fmax.mean(), (W.sum(1) == 0).sum()))
rows = []
for f in range(K):
    top = ", ".join(terms[np.argsort(-Hm[f])[:9]])
    by_s = pd.Series(Wn[:, f]).groupby(X.s.values).sum(); by_s = by_s / by_s.sum()
    by_p = pd.Series(Wn[:, f]).groupby(X.paper.values).sum(); by_p = by_p / by_p.sum()
    ent = -(by_s[by_s > 0] * np.log2(by_s[by_s > 0])).sum()
    span = by_s[by_s >= 0.10].sort_values(ascending=False)
    mk = (Wn[rec, f] * w_marks[rec]).sum() / 11
    rows.append((f, mk, 2 ** ent, " / ".join(f"{s} {v:.0%}" for s, v in span.items()), f"EE {by_p.get('EE',0):.0%} EC {by_p.get('EC',0):.0%} IN {by_p.get('IN',0):.0%}",
                 npmi(np.argsort(-Hm[f])[:10]), top))
F = pd.DataFrame(rows, columns=["f", "EE_marks_per_paper_16_26", "eff_subjects", "subjects>=10%", "papers", "npmi", "top_terms"]).sort_values("EE_marks_per_paper_16_26", ascending=False)
pd.set_option("display.width", 300); pd.set_option("display.max_colwidth", 120)
print(F.round(2).to_string(index=False)); F.to_csv("a4_factors.csv", index=False)
print("total fractional EE marks/paper 16-26: %.1f" % F.EE_marks_per_paper_16_26.sum())
# EE topic x factor cross-tab (hard argmax), for naming blocks
E = X[ee].copy(); E["t"] = E.s + ": " + E.eetop
ct = pd.crosstab(E.t, E.f); top_t = {f: ", ".join(f"{t.split(': ',1)[1][:28]} ({t.split(':')[0]}) {n}" for t, n in ct[f].sort_values(ascending=False).head(4).items() if n >= 3) for f in ct}
for f in F.f: print(f, "|", top_t.get(f, ""))
# per-year marks per factor (EE) and volatility
Y = pd.DataFrame(Wn[ee] * w_marks[ee][:, None]).groupby(X.year[ee].values).sum()
print("\nyear-to-year sd of factor marks (2016-26):", Y.loc[2016:].std().round(2).to_dict())
