"""A1 step 1: TF-IDF similarity of each EE core question to earlier EE and earlier EC/IN/CE questions.
Writes a1_sim.pkl (per-question max sims + argmax ids) and a1_pairs.txt (stratified pairs to hand-label)."""
import numpy as np, pandas as pd, scipy.sparse as sp, pickle
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import normalize
from common import load_ee, load_x, clean

Q = load_ee(); ee = Q[Q.section == "CORE"].reset_index(drop=True)
X = load_x(); ot = X[X.paper.isin(["EC", "IN", "CE"]) & X.cat.isin(["CORE", "MATH"])].reset_index(drop=True)
txt = [clean(t) for t in list(ee.text) + list(ot.text)]
ch = TfidfVectorizer(analyzer="char", ngram_range=(3, 5), min_df=2, max_df=0.4, sublinear_tf=True,
                     preprocessor=lambda s: s.replace(" ", "")).fit_transform(txt)
wd = TfidfVectorizer(analyzer="word", ngram_range=(1, 2), min_df=2, max_df=0.4, sublinear_tf=True,
                     token_pattern=r"[a-z][a-z]+").fit_transform(txt)
V = normalize(sp.hstack([np.sqrt(0.6) * ch, np.sqrt(0.4) * wd]).tocsr())  # cos = 0.6 char + 0.4 word
n = len(ee); A, B = V[:n], V[n:]
SA = (A @ A.T).toarray(); SB = (A @ B.T).toarray()
ye, yo = ee.year.values, ot.year.values
SA[ye[None, :] >= ye[:, None]] = -1          # only strictly earlier years
SB[yo[None, :] >= ye[:, None]] = -1
ee["simE"], ee["argE"] = SA.max(1), SA.argmax(1)
ee["simO"], ee["argO"] = SB.max(1), SB.argmax(1)
ee.loc[ee.simE < 0, "simE"] = np.nan; ee.loc[ee.simO < 0, "simO"] = np.nan
pickle.dump((ee, ot), open("a1_sim.pkl", "wb")); sp.save_npz("a1_V.npz", V)

# stratified sample for hand calibration (EE->EE and EE->other), fixed seed
rng = np.random.default_rng(7); out = []
bands = [(0.22, 0.28), (0.28, 0.34), (0.34, 0.40), (0.40, 0.48), (0.48, 0.58), (0.58, 1.01)]
k = 0
for src, col, arg, pool in (("EE", "simE", "argE", ee), ("OT", "simO", "argO", ot)):
    for lo, hi in bands:
        idx = ee.index[(ee[col] >= lo) & (ee[col] < hi) & (ee.year >= 2012)]
        for i in rng.choice(idx, min(5 if src == "EE" else 3, len(idx)), replace=False):
            j = ee.loc[i, arg]; r = pool.loc[j]
            out.append(f"#{k} {src} sim={ee.loc[i, col]:.3f} band={lo}\n  Q: {ee.loc[i,'year']} {ee.loc[i,'s']} | {ee.loc[i,'text'][:260]}\n"
                       f"  P: {r['year']} {r.get('paper','EE')} | {r['text'][:260]}\n"); k += 1
open("a1_pairs.txt", "w", encoding="utf-8").write("\n".join(out))
print(k, "pairs;", ee[["simE", "simO"]].describe().round(3))
