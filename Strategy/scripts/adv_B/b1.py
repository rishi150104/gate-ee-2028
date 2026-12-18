"""B1: application portfolio. Joint offers from the B3 predictive draws (common global shock + institute shocks + the
year-difficulty draw that sets the candidate's AIR), seat values = CRRA certainty equivalents from B4.
Objective: portfolio CE = u^-1( E[ max(u(CE_k) over offered k, u(W0)) ] ) - application costs; greedy forward selection
(the expected max is monotone submodular in the set, so greedy is within (1-1/e) of optimal; checked with a 1-swap pass)."""
import numpy as np, pandas as pd, json, sys
from common import *

D = np.load(f"{OUT}/b3_draws.npz", allow_pickle=True); C = list(D["courses"]); GEN, EWS, YRS = D["gen"], D["ews"], D["yrs"]
SAL = pd.read_csv(f"{OUT}/b4_salary.csv").set_index("course")
SYS = dict(zip(key.key, key.system)); W0 = 6.0
PV = 4.0          # A: LPA of certainty-equivalent salary -> Rs lakh of present value (premium lasts ~5 yrs at 8%)
COST = 0.02       # A: Rs lakh per application = Rs 1,000 fee + Rs 1,000 of effort  (IIIT-B treated the same)
def u(c, g): return np.log(c) if g == 1 else c ** (1 - g) / (1 - g)
def uinv(v, g): return np.exp(v) if g == 1 else ((1 - g) * v) ** (1 / (1 - g))
def student(M, yrs=YRS): xs = {y: float(student_x(M, y)) for y in YEARS}; return np.array([xs[y] for y in yrs])

def offers(M, ews=True, x_fixed=None):
    xs = (student(M) if x_fixed is None else np.full(GEN.shape[1], float(x_fixed)))[None, :]; cut_ = np.minimum(GEN, EWS) if ews else GEN
    return xs >= cut_                                    # courses x sims, last-round offer
def portfolio_ce(OF, U, sel, g):
    base = np.full(OF.shape[1], u(W0, g))
    if sel: base = np.maximum(base, np.max(np.where(OF[sel], U[sel, None], -np.inf), axis=0))
    return uinv(base.mean(), g)
def optimise(M, g=1, ews=True, x_fixed=None):
    OF = offers(M, ews, x_fixed); CE = SAL.loc[C, f"CE{g}"].values; U = u(CE, g)
    ccmt = [i for i, c in enumerate(C) if SYS[c] == "CCMT"]; cand = [i for i, c in enumerate(C) if SYS[c] != "CCMT"]
    sel = list(ccmt); v0 = portfolio_ce(OF, U, sel, g); steps = [("CCMT list (all NITs, free)", v0 - W0, v0)]
    cur = v0
    while cand:
        gains = [(portfolio_ce(OF, U, sel + [i], g) - cur, i) for i in cand]; gmax, i = max(gains)
        if gmax * PV < COST: break
        sel.append(i); cand.remove(i); cur += gmax; steps.append((C[i], gmax, cur))
    # 1-swap improvement check
    improved = False
    for i in [s for s in sel if s not in ccmt]:
        for j in cand:
            t = [s for s in sel if s != i] + [j]
            if portfolio_ce(OF, U, t, g) > cur + 1e-9: improved = True
    best = np.where(OF[sel], U[sel, None], -np.inf).argmax(0); has = OF[sel].any(0)
    seat = pd.Series(np.array(C)[np.array(sel)][best][has]).value_counts() / OF.shape[1]
    return dict(M=M, g=g, steps=steps, sel=sel, ce=cur, p_none=1 - has.mean(), seat=seat, swap_improves=improved,
                p_offer={C[i]: OF[i].mean() for i in range(len(C))}, ev=np.mean(np.where(has, np.max(np.where(OF[sel], CE[sel, None], 0), 0), W0)))

if __name__ == "__main__":
    o = []; summary = []
    for g in (1, 2):
        for M in range(40, 80, 5):
            r = optimise(M, g); apps = [s for s in r["steps"][1:]]
            ordered = sorted([(SAL.loc[c, f"CE{g}"], c) for c, *_ in apps], reverse=True)
            summary.append(dict(gamma=g, marks=M, n_apps=len(apps), portfolio_CE=r["ce"], E_best_CE=r["ev"], p_no_seat=r["p_none"],
                                ccmt_only_CE=r["steps"][0][2], top_seats="; ".join(f"{k} {v:.0%}" for k, v in r["seat"].head(4).items()),
                                swap_improves=r["swap_improves"]))
            if g == 1 or M in (50, 60, 70):
                o.append(f"\n### gamma={g}, marks {M} (EWS): portfolio CE {r['ce']:.2f} LPA, P(no seat) {r['p_none']:.1%}, CCMT alone {r['steps'][0][2]:.2f}")
                o.append("  greedy order (marginal CE gain LPA, Rs PV of the gain):")
                for c, gmx, cur in apps: o.append(f"    + {c:22s} +{gmx:.3f} LPA (Rs {gmx * PV * 1e5:,.0f})  P(offer) {r['p_offer'][c]:.0%}  -> {cur:.2f}")
                o.append("  COAP preference (by CE): " + " > ".join(c for _, c in ordered))
                o.append("  where you end up: " + ", ".join(f"{k} {v:.0%}" for k, v in r["seat"].head(6).items()))
    S = pd.DataFrame(summary)
    # sensitivity: General (EWS lost), gamma=1
    gen_rows = []
    for M in range(40, 80, 5):
        r = optimise(M, 1, ews=False); gen_rows.append(dict(marks=M, n_apps=len(r["steps"]) - 1, portfolio_CE=r["ce"], p_no_seat=r["p_none"],
                                                             top="; ".join(f"{k} {v:.0%}" for k, v in r["seat"].head(3).items())))
    G = pd.DataFrame(gen_rows)
    # after the result you know your AIR: optimise for a known year-normalised score x (= average-year score)
    xb = []
    for xv in range(450, 900, 50):
        r = optimise(0, 1, x_fixed=xv); od = sorted([(SAL.loc[c, "CE1"], c, r["p_offer"][c]) for c, *_ in r["steps"][1:]], reverse=True)
        air = float(np.exp(np.interp(xv, SBAR[::-1], LA[::-1])))
        xb.append(dict(x=xv, AIR=round(air), n_apps=len(od), CE=r["ce"], list=" > ".join(f"{c} ({p:.0%})" for _, c, p in od)))
    XB = pd.DataFrame(xb)
    txt = (S.round(3).to_string(index=False) + "\n\nGENERAL (EWS lost), gamma=1\n" + G.round(3).to_string(index=False) +
           "\n\nKNOWN SCORE (x = average-year score), EWS, gamma=1\n" + XB.round(2).to_string(index=False) + "\n" + "\n".join(o))
    open(f"{OUT}/b1_out.txt", "w", encoding="utf-8").write(txt); print(txt)
