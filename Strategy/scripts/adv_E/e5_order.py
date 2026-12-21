"""E5. Where each subject and question type sits in the paper, how stable that order is, and a text-load proxy.
Run: python e5_order.py   (2010+ papers: 10 GA + 25 one-mark + 30 two-mark core questions)"""
import re, sys, numpy as np, pandas as pd
from scipy.stats import spearmanr
from common import load
import importlib.util, os
_sp = importlib.util.spec_from_file_location("adv_A_common", os.path.join(os.path.dirname(__file__), "../adv_A/common.py"))
_m = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_m); clean = _m.clean   # same OCR-junk cleaner as adv_A

rng = np.random.default_rng(11)
SYL = ["Maths", "Circuits", "EMF", "S&S", "Machines", "PS", "Control", "Meas", "Analog", "Digital", "PE"]  # syllabus order
Q = load()
C = Q[(Q.section == "CORE") & (Q.year >= 2010)].sort_values(["set", "q"]).copy()
C["blk"] = C.marks.map({1: "1-mark", 2: "2-mark"})
C["u"] = C.groupby(["set", "blk"]).q.rank() .sub(.5) / C.groupby(["set", "blk"]).q.transform("size")
C["era"] = np.where(C.year >= 2020, "2020-26", "2010-19")
papers = sorted(C.set.unique())
print(f"{len(papers)} papers, {len(C)} core questions")

# ---------- 1. average position of each subject in each block ----------
pos = C.groupby(["blk", "era", "s"]).u.mean().unstack(["blk", "era"]).round(2)
pos["n"] = C.groupby("s").size()
print("\n1. mean position within block (0 = first question of block, 1 = last)\n", pos.sort_values(("1-mark", "2020-26")).to_string())

# ---------- 2. is there a fixed subject order? ----------
def order_stats(D):
    med = D.groupby(["set", "blk", "s"]).u.median().unstack("s")
    rhos = []
    for b in ["1-mark", "2-mark"]:
        M = med.xs(b, level="blk")
        for i in range(len(M)):
            for j in range(i + 1, len(M)):
                a, c = M.iloc[i], M.iloc[j]; k = a.notna() & c.notna()
                if k.sum() >= 5: rhos.append(spearmanr(a[k], c[k])[0])
    adj = (D.s.values[1:] == D.s.values[:-1]) & (D.set.values[1:] == D.set.values[:-1]) & (D.blk.values[1:] == D.blk.values[:-1])
    return np.mean(rhos), adj.sum() / (len(D) - len(papers) * 2)

def shuffle_within(D):
    D = D.copy()
    D["s"] = D.groupby(["set", "blk"]).s.transform(lambda x: rng.permutation(x.values))
    return D

for era, D in C.groupby("era"):
    r, a = order_stats(D)
    null = np.array([order_stats(shuffle_within(D)) for _ in range(300)])
    print(f"\n2. {era}: mean paper-to-paper Spearman of subject order = {r:.2f} (null {null[:,0].mean():.2f}, "
          f"p = {(1 + (null[:,0] >= r).sum()) / 301:.3f}); next question same subject = {a:.2f} "
          f"(null {null[:,1].mean():.2f}, p = {(1 + (null[:,1] >= a).sum()) / 301:.3f})")

R = C[C.year >= 2020]
cons = R.groupby("s").u.mean().sort_values()
print("\n   consensus order 2020-26 (both blocks):", " > ".join(cons.index))
print(f"   vs syllabus order: Spearman {spearmanr(cons.values, [SYL.index(s) for s in cons.index])[0]:.2f}")
per = []
for p, D in R.groupby("set"):
    m = D.groupby("s").u.median()
    per.append((p, spearmanr(m.values, cons.reindex(m.index).values)[0]))
print("   each 2020-26 paper vs consensus:", ", ".join(f"{p} {r:.2f}" for p, r in per))

# ---------- 3. where the subjects sit, 2020-26: share of marks by thirds of each block ----------
R = R.assign(third=pd.cut(R.u, [0, 1/3, 2/3, 1], labels=["early", "middle", "late"]))
thirds = R.pivot_table(index="s", columns=["blk", "third"], values="marks", aggfunc="sum", observed=False).fillna(0)
thirds = (thirds / R.set.nunique()).round(1)
print("\n3. marks per paper by block third, 2020-26\n", thirds.to_string())

# ---------- 4. NAT vs MCQ by position (2014+) ----------
F = C[C.year >= 2014].assign(nat=lambda d: ~d.mcq)
F = F.assign(third=pd.cut(F.u, [0, 1/3, 2/3, 1], labels=["early", "middle", "late"]))
print("\n4. NAT share (no options in OCR) by block and third, 2014-26\n",
      F.pivot_table(index="blk", columns="third", values="nat", aggfunc="mean", observed=False).round(2).to_string())
print("   by era:\n", F.assign(era=np.where(F.year >= 2020, "2020-26", "2014-19"))
      .pivot_table(index=["era", "blk"], columns="third", values="nat", aggfunc="mean", observed=False).round(2).to_string())
first_nat = F[F.nat].groupby(["set", "blk"]).u.min()
print("   position of the first NAT in each block (median over papers):", first_nat.groupby("blk").median().round(2).to_dict())
lr = spearmanr(F.u, F.nat)
print(f"   position vs NAT, Spearman {lr[0]:.2f} (p = {lr[1]:.3f})")

# ---------- 5. text-load proxy: words and numbers per question (2014+) ----------
F["txt"] = F.text.map(clean)
F["words"] = F.txt.str.split().str.len()
F["nums"] = F.txt.str.count(r"\b\d+(?:\.\d+)?\b")
L = F.groupby(["s", "blk"]).agg(words=("words", "median"), nums=("nums", "median"), nat=("nat", "mean"), n=("q", "size")).unstack("blk")
L["marks_per_100w_2m"] = (200 / L[("words", "2-mark")]).round(1)
print("\n5. median words / numbers per question, NAT share (2014-26)\n", L.round(2).sort_values(("words", "2-mark")).to_string())
cor = spearmanr(F.words, F.marks)
print(f"   words vs marks: Spearman {cor[0]:.2f} (p = {cor[1]:.2g}); numbers vs marks: {spearmanr(F.nums, F.marks)[0]:.2f}")
