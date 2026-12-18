"""B2b: optimal stopping in COAP (with CCMT running alongside).
Round-r cutoff of course k in 2028:  c[k,r] = L_k + A_k (1 - h(r))   (x units; L from the B3 draws, h from decay.py)
A_k = R1-to-last drop: the course's own observed drop x exp(N(0, 0.3^2)) (A), else the pooled log-normal from decay.py.
Each round: Accept&Freeze (value = held seat), Retain&Wait (keep seat, can upgrade), Reject&Wait (seat gone).
Retain weakly dominates the others under COAP rules, so the question is whether the option value of waiting beats the cost
of waiting (A: Rs 10,000 = fee-forfeit risk + effort).  Option values are computed by simulating whole seasons and
conditioning on (round, best offer held) -- a Monte-Carlo DP over the realised information."""
import numpy as np, pandas as pd, json
from common import *
import b1

rng = np.random.default_rng(11)
dec = json.load(open(f"{OUT}/decay_fit.json")); H = np.array(dec["stage2"]["h"]); a0, b0, e0 = dec["stage2"]["coef"]; sA = dec["stage2"]["s"]
G, E, YRS, C = b1.GEN, b1.EWS, b1.YRS, b1.C; S = G.shape[1]
WAIT_COST = 0.1 / b1.PV          # A: Rs 10,000 -> LPA of CE
CCMT_AT = {1: 6, 2: 8, 3: 9}     # A: CCMT round -> COAP round by which its result is known (R1 ~12 Jun ~ COAP R6)
# observed R1 / last (score, base year) for the drop; None -> pooled
OBS = {"IITH VLSI": ((850, 736), None, 2025), "IITH AI": ((905, 772), (880, 777), 2025), "IITH Smart Mobility": ((649, 487), (704, 615), 2025),
       "IITH PE&PS": ((799, 602), (712, 578), 2025), "IITK Power": ((728, 596), (653, 537), 2025), "IITK C&A": ((799, 660), (752, 567), 2025),
       "IITJ AI": ((799, 739), (804, 751), 2026), "IIT Dharwad VLSI": ((590, 534), (576, 495), 2026), "IIT Dharwad PE&PS": ((568, 426), (499, 409), 2026),
       "IIT Mandi PE&D": ((545, 461), (495, 433), 2026), "IIT Goa EE": ((637, 499), (633, 491), 2026)}
def drop_x(k, ews, Lx):
    o = OBS.get(k); pair = (o[1] if ews else o[0]) if o else None
    if pair:
        (r1, last), yr = pair, o[2]; A = float(x_of(r1, yr) - x_of(last, yr)); return max(A, 1.0) * np.exp(0.3 * rng.normal(size=S))
    A = np.exp(a0 + e0 * ews + sA * rng.normal(size=S)); return A * 1.05   # A: score->x slope ~1.05 near 500-700
def paths(k, i):
    """effective (EWS candidate) cutoff for rounds 1..10, shape (10, S)."""
    if b1.SYS[k] == "CCMT":
        r1g, r1e = NIT_R1[k]; last = [x for x in key[key.key == k].obs.iloc[0]][-1]
        out = []
        for L, r1s, ls in ((G[i], r1g, last[1]), (E[i], r1e, last[2])):
            D = (float(x_of(r1s, 2026) - x_of(ls, 2026)) if ls else 30.0) * np.exp(0.3 * rng.normal(size=S))
            out.append(np.array([L + D * (1 - hh) for hh in (0.0, 0.5, 1.0)]))     # A: linear over CCMT R1-R3
        return np.minimum(*out)
    g = np.array([G[i] + drop_x(k, 0, G[i]) * (1 - hh) for hh in H])
    if not np.isfinite(E[i]).all(): return g
    e = np.array([E[i] + drop_x(k, 1, E[i]) * (1 - hh) for hh in H]); return np.minimum(g, e)
PATH = {k: paths(k, i) for i, k in enumerate(C)}

def season(M, g=1):
    xs = b1.student(M); sel = [C[i] for i in b1.optimise(M, g)["sel"]]
    CE = b1.SAL[f"CE{g}"]; coap = [k for k in sel if b1.SYS[k] == "COAP"]; nits = [k for k in sel if b1.SYS[k] != "COAP"]  # CCMT + IIIT-B run in parallel
    first = {k: np.where((xs[None, :] >= PATH[k]).any(0), (xs[None, :] >= PATH[k]).argmax(0) + 1, 99) for k in coap}
    Vc = np.array([CE[k] for k in coap]); FR = np.array([first[k] for k in coap])          # (K, S)
    ccmt = np.full(S, b1.W0)
    for k in nits: ccmt = np.maximum(ccmt, np.where((xs[None, :] >= PATH[k]).any(0), CE[k], b1.W0))
    final_wait = np.maximum(np.max(np.where(FR <= 10, Vc[:, None], 0), 0), ccmt)
    rows = []
    for r in range(1, 10):                       # R10 is terminal: Retain at R10 = accept
        held = np.where(FR <= r, Vc[:, None], -np.inf); has = np.isfinite(held.max(0)); bi = held.argmax(0)
        for j, k in enumerate(coap):
            m = has & (bi == j)
            if m.sum() < 200: continue
            vk = Vc[j]; frz = np.maximum(vk, ccmt[m])        # A: freezing COAP does not block a better CCMT / IIIT-B seat (fee forfeited)
            ce_wait = b1.uinv(np.mean(b1.u(final_wait[m], g)), g); ce_frz = b1.uinv(np.mean(b1.u(frz, g)), g)
            fut = np.where((FR > r) & (FR <= 10), Vc[:, None], 0).max(0); rej = np.maximum(fut, ccmt)   # reject: only later first-offers + CCMT
            ce_rej = b1.uinv(np.mean(b1.u(rej[m], g)), g)
            rows.append(dict(marks=M, round=r, held=k, n=int(m.sum()), V=vk, OV=ce_wait - ce_frz, p_upgrade=np.mean(final_wait[m] > frz + 1e-9),
                             p_lose_if_reject=np.mean(rej[m] < frz - 1e-9), reject_cost=ce_wait - ce_rej,
                             action="Retain & Wait" if ce_wait - ce_frz > WAIT_COST else "Accept & Freeze"))
    return pd.DataFrame(rows), dict(p_parallel_beats_coap=np.mean(ccmt > np.max(np.where(FR <= 10, Vc[:, None], 0), 0)), parallel_CE_mean=ccmt.mean(), p_no_coap_offer=np.mean((FR > 10).all(0)))

if __name__ == "__main__":
    all_rows, ccmt_rows = [], []
    for M in range(40, 80, 5):
        d, c = season(M); all_rows.append(d); ccmt_rows.append(dict(marks=M, **c))
    D = pd.concat(all_rows); D.to_csv(f"{OUT}/b2_dp.csv", index=False)
    # compact decision table: first round at which freezing is optimal, per (marks, held course)
    T = (D[D.action == "Accept & Freeze"].groupby(["marks", "held"])["round"].min().rename("freeze_from_round"))
    piv = D.pivot_table(index=["marks", "held"], columns="round", values="OV")
    T = D.groupby(["marks", "held"]).agg(n=("n", "max"), V=("V", "first"), p_up_first=("p_upgrade", "first"),
                                         p_lose_reject_first=("p_lose_if_reject", "first"), reject_cost_first=("reject_cost", "first")).join(T)
    for r in (1, 3, 5, 7, 9): T[f"OV_R{r}"] = piv.get(r)
    T["freeze_from_round"] = T.freeze_from_round.fillna(99).astype(int).map(lambda r: "Retain & Wait to R10" if r == 99 else f"Freeze from R{r}")
    # round-by-round drop table for key COAP courses (median x drop from R1)
    DROP = pd.DataFrame({k: [np.median(PATH[k][0] - PATH[k][r]) for r in range(10)] for k in C if b1.SYS[k] == "COAP"}, index=[f"R{r}" for r in range(1, 11)]).T
    cc = []
    for M in range(40, 80, 5):
        xs = b1.student(M); nits = [k for k in C if b1.SYS[k] == "CCMT"]; CE = b1.SAL["CE1"]
        best = lambda r: np.max([np.where(xs >= PATH[k][r], CE[k], b1.W0) for k in nits], 0)
        b_1, b_3 = best(0), best(2); mid = np.array([np.median(PATH[k][0] - PATH[k][2]) for k in nits])
        cc.append(dict(marks=M, P_CCMT_R1_seat=np.mean(b_1 > b1.W0), P_upgrade_R1_to_R3=np.mean(b_3 > b_1 + 1e-9),
                       mean_gain_if_upgrade=np.mean((b_3 - b_1)[b_3 > b_1 + 1e-9]) if (b_3 > b_1 + 1e-9).any() else 0.0,
                       median_R1_to_R3_drop_x=np.median(mid)))
    txt = ("Median drop of the effective EWS cutoff below R1 (x units):\n" + DROP.round(0).to_string() +
           "\n\nDecision table (gamma=1; wait cost Rs 10,000):\n" + T.round(3).to_string() +
           "\n\nCCMT vs COAP:\n" + pd.DataFrame(ccmt_rows).round(3).to_string(index=False) +
           "\n\nCCMT float value (EWS, NIT list only):\n" + pd.DataFrame(cc).round(3).to_string(index=False))
    open(f"{OUT}/b2_out.txt", "w", encoding="utf-8").write(txt); print(txt)
