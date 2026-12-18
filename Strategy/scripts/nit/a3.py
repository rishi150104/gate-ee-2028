import numpy as np, pandas as pd
rng = np.random.default_rng(3)
YRS = np.array([(30.7, 81.6), (25.0, 57.2), (25.7, 67.48), (25.0, 71.55), (27.7, 75.45)])
def score(M, y):
    mq, mt = YRS[y, 0], YRS[y, 1]; return np.minimum(1000, 350 + 550 * (M - mq) / (mt - mq))
pl = pd.read_pickle("pl.pkl").set_index(["inst", "prog"])
def nit(i, p): r = pl.loc[(i, p)]; return (f"NIT {i} {p}", r.lo, r["le"], round(r.exp_sal, 1), "NIT")
O = [  # name, gen cutoff (last regular), ews cutoff, expected LPA, group
 ("IIT Hyd VLSI", 808, 663, 25.1, "IIT"), ("IIT Hyd AI", 772, 777, 19.6, "IIT"),
 ("IIT Madras EE2 (TA)", 730, 622, 21.0, "IIT"), ("IIT Madras EE2 (no TA)", 672, 549, 21.0, "IIT"),
 ("IIT Madras EE7", 718, 614, 21.0, "IIT"), ("IIT Kanpur C&A", 682, 596, 14.8, "IIT"), ("IIT Kanpur Power", 618, 555, 14.8, "IIT"),
 ("IIT Jodhpur AI", 739, 751, 12.4, "IIT"), ("IIT Delhi EES", 582, 504, 12.8, "IIT"), ("IIT Guw SP&ML", 588, 588, 10.0, "IIT"),
 ("IIT Guw Power", 559, 527, 10.2, "IIT"), ("IIT Hyd Smart Mobility", 487, 615, 17.0, "IIT"), ("IIT Palakkad SoC", 494, 494, 10.8, "IIT"),
 ("IIIT-B ECE", 560, 560, 19.6, "IIIT"),
 nit("Jalandhar", "VLSI Design"), nit("Jalandhar", "SP & ML"), nit("Goa", "VLSI"), nit("Warangal", "PE&D"),
 nit("Kurukshetra", "VLSI & Embedded"), nit("Kurukshetra", "Embedded System Design"), nit("Rourkela", "VLSI & Embedded"),
 nit("Rourkela", "ML & Signal Processing"), nit("Rourkela", "Communication & Networks"), nit("Rourkela", "RF & Microwave"),
 nit("MNIT", "PE&D"), nit("SVNIT", "PE & Drives"), nit("Warangal", "Power Systems"), nit("Warangal", "Smart Electric Grid"),
 nit("Kurukshetra", "Control System"), nit("Jalandhar", "Artificial Intelligence"), nit("Jalandhar", "EV Design"),
]
O = pd.DataFrame(O, columns=["name", "gen", "ews", "ev", "grp"])
S = 20000
yr = rng.integers(0, 5, S); common = rng.normal(27, 35, S); idio = rng.normal(0, 35, (S, len(O)))
MARKS = [40, 43, 45, 48, 50, 55, 60, 65, 70]
out = {}
for cat in ["gen", "ews"]:
    cut = O[cat].values[None, :] + common[:, None] + idio
    P = {}; best = {}
    for M in MARKS:
        sc = score(M, yr)[:, None]; ok = sc >= cut
        P[M] = ok.mean(0)
        for nm, mask in [("IIT", O.grp == "IIT"), ("NIT", O.grp == "NIT"), ("IIT+NIT", O.grp != "IIIT"), ("all", O.grp.notna())]:
            ev = np.where(ok[:, mask.values], O.ev.values[mask.values], 0).max(1)
            best[(M, nm)] = (ev.mean(), (ev > 0).mean())
    T = pd.DataFrame(P, index=O.name).round(2)
    print(f"\n=== P(offer), {cat.upper()} (last regular-round cutoff + drift N(27,50)) ===")
    print(T.to_string())
    print(f"\nE[best expected LPA] / P(any offer in set), {cat.upper()}")
    for M in MARKS:
        print(M, {k: (round(best[(M, k)][0], 1), round(best[(M, k)][1], 2)) for k in ["IIT", "NIT", "IIT+NIT", "all"]})
    # best option with P>=0.8 per marks, by group
    print(f"\nBest option with P>=0.80, {cat.upper()}:")
    for M in MARKS:
        row = {}
        for g in ["IIT", "NIT", "IIIT"]:
            c = O[(O.grp == g) & (T[M].values >= .8)]
            row[g] = (c.sort_values("ev").iloc[-1]["name"], c.ev.max()) if len(c) else None
        print(M, row)
# same NIT list using R1 cutoffs (if one wants a seat in round 1 itself)
pr = pd.read_pickle("pl.pkl")
print("\nmarks->score avg over 5 yrs:", {M: round(float(np.mean([score(M, y) for y in range(5)])), 0) for M in MARKS})
