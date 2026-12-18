"""A3 add-on: composition risk appears only when mastery is uneven (skip one subject, keep 800 h)."""
import numpy as np, pandas as pd
import a3_portfolio as P
A = pd.read_csv("a3_alloc.csv"); h0 = A.P65_800.values
sub = np.r_[[P.SUB[i] for i in P.sub_of], ["GA"]]
for s in [None, "Analog", "Maths", "EMF", "Meas", "Digital"]:
    h = h0.copy()
    if s: freed = h[sub == s].sum(); h[sub == s] = 0; h[sub != s] *= 1 + freed / h[sub != s].sum()
    e = P.ps(h) * P.b_; comp = P.M1[P.EVAL] @ e; sc = P.simulate(h)
    print(f"skip {s}: mean {sc.mean():.1f} sd {sc.std():.2f} composition-sd {comp.std():.2f} P>=65 {(sc>=65).mean():.3f} P>=60 {(sc>=60).mean():.3f}")
