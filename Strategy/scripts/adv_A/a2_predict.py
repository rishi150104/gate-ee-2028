"""A2 step 2: posterior predictive for the 2028 paper from the chosen model (M2, lambda=0.93). Writes a2_draws.npz."""
import numpy as np, pandas as pd
import a2_forecast as F

LAM, ND = 0.93, 20000
n1, n2 = F.draws_M2(F.PY <= 2026, 2026, LAM, ND)
M = F.marks(n1, n2).astype(float); Ms = F.to_sub(M)
np.savez_compressed("a2_draws.npz", n1=n1, n2=n2, topics=np.array(F.TOP), subs=np.array(F.SUB), sub_of=F.sub_of)

q = lambda X: np.quantile(X, [0.1, 0.5, 0.9], axis=0)
lo, md, hi = q(Ms)
hist = F.S.loc[2016:].mean()
print("== Subjects 2028 (marks of 85 core) ==")
th = {"Maths": 14, "Machines": 12, "S&S": 10, "PE": 10, "PS": 10, "Circuits": 10, "Analog": 10, "Control": 8, "EMF": 6, "Digital": 4, "Meas": 4}
rows = [(s, Ms[:, j].mean(), lo[j], hi[j], hist[s], th[s], (Ms[:, j] >= th[s]).mean(), (Ms[:, j] <= 2).mean())
        for j, s in enumerate(F.SUB)]
print(pd.DataFrame(rows, columns=["subject", "mean", "p10", "p90", "avg16_26", "x", "P(>=x)", "P(<=2)"]).sort_values("mean", ascending=False).round(2).to_string(index=False))

print("\n== Topics 2028 (top 35 by mean) ==")
lo, md, hi = q(M)
T = pd.DataFrame({"topic": F.TOP, "mean": M.mean(0), "p10": lo, "p90": hi, "P>=1": (M >= 1).mean(0), "P>=2": (M >= 2).mean(0),
                  "P>=4": (M >= 4).mean(0), "avg16_26": F.T.loc[2016:].mean().values}).sort_values("mean", ascending=False)
print(T.head(35).round(2).to_string(index=False)); T.to_csv("a2_topics_2028.csv", index=False)
print("topics with mean < 0.6:", ", ".join(T[T["mean"] < 0.6].topic))

j = {s: i for i, s in enumerate(F.SUB)}; X = lambda s: Ms[:, j[s]]
print("\n== Joint scenarios ==")
sc = {"Analog>=10 & Maths<=11": (X("Analog") >= 10) & (X("Maths") <= 11),
      "Analog>=10 | Maths>=10 (union)": (X("Analog") >= 10) | (X("Maths") >= 10),
      "Maths+Analog >= 22": X("Maths") + X("Analog") >= 22,
      "EMF>=6 & Meas<=2": (X("EMF") >= 6) & (X("Meas") <= 2),
      "Digital+Meas <= 5": X("Digital") + X("Meas") <= 5,
      "Machines<=8 & PE>=10": (X("Machines") <= 8) & (X("PE") >= 10),
      "Big-5 (Maths,Mach,S&S,PE,PS) >= 50": X("Maths") + X("Machines") + X("S&S") + X("PE") + X("PS") >= 50,
      "Control+S&S >= 18": X("Control") + X("S&S") >= 18,
      "Any subject >= 16": (Ms >= 16).any(1)}
for k, v in sc.items(): print(f"{k}: {v.mean():.3f}")
print("independence check P(Analog>=10)*P(Maths<=11) = %.3f" % ((X("Analog") >= 10).mean() * (X("Maths") <= 11).mean()))
print("\n== Predictive correlations vs historical (2010-26 year means, Spearman) ==")
H = F.S.loc[2010:]
for a, b in (("Analog", "Maths"), ("EMF", "Meas"), ("Digital", "PE"), ("Machines", "PS"), ("Control", "S&S")):
    print(f"{a}-{b}: predictive {np.corrcoef(X(a), X(b))[0, 1]:+.2f}, historical {H[a].corr(H[b], method='spearman'):+.2f}")
