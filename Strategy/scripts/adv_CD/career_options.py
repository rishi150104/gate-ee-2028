"""PART D. Real-options value of GATE (D1) and tornado + Sobol sensitivity (D2).

Extends Strategy/scripts/career/model.py (read-only): its code up to the NPV table is exec'd for the PSU
cutoff draws (psu_cut_marks) and its NPV paths are used to validate the parametric streams below, which
are model.py's formulas with every input made an explicit argument (so each can be swept).

Usage: py -3.13 career_options.py [--model <repo>/Strategy/scripts/career/model.py] [--part d1|d2|all] [--family 0]
"""
import argparse, contextlib, io, os, sys
import numpy as np
from scipy import stats
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "tools"))
import gate_tables as gt

MODEL = r"C:\Users\Prince MSI1\Desktop\New folder\GATE EE\Strategy\scripts\career\model.py"
EWS_LIMIT = 8.0            # Rs L family income incl. own salary (guide §0b)
P_OFFER_GIVEN_CALL = 0.65  # A: interview/GD/medical conversion for best call (NTPC/DVC have no interview)
EWS_PSU_EASIER = 4.0       # guide: PSU EWS cutoffs 3-5 marks easier
PREP = {"full": (74, 1000), "medium": (62, 600), "light": (50, 300)}   # (mean avg-year marks, hours); A: medium/light
EXAM_SD = 6.0
RATE = 400                 # A: Rs per prep hour (leisure / side income); sensitivity at 200 and 600
COST_FWD = 1.08            # prep happens in 2027; carried forward to the Jul-2028 NPV date

# ---------- inputs: name -> (sampler on uniform u, description). Median of each = base case ----------
def U(a, b): return lambda u: a + (b - a) * u
def TRI(a, c, b): return lambda u: stats.triang.ppf(u, (c - a) / (b - a), loc=a, scale=b - a)
INPUTS = {
    "discount r": U(.07, .10),                 # model.py
    "AI growth (normal)": U(.10, .18),         # model.py
    "AI squeeze prob": U(.05, .40),            # A: model.py fixes 0.20
    "X (AI salary)": U(9, 15),                 # A: band around the X = 12 decision point
    "PSU first-yr CTC": U(11, 14), "PSU later CTC": U(16, 22.5), "PSU growth": U(.07, .09),
    "M.Tech salary growth": U(.10, .14),
    "Great start salary": TRI(18, 24, 30), "Great placement %": U(.85, .95),
    "Good start salary": TRI(10, 13, 16), "Good placement %": U(.65, .85),
    "Stipend (Rs/month)": U(6200, 18600),      # A: half to 1.5x the 12,400 TA stipend
    "Unplaced pay fraction": U(.4, .8),        # A: model.py fixes 0.6
    "Horizon (years)": lambda u: np.floor(8 + 13 * np.asarray(u)),   # A: 8-20 years, model.py uses 10
}
KEYS = list(INPUTS)


def sample(n, rng, fixed=None):
    P = {k: INPUTS[k](rng.random(n)) for k in KEYS}
    for k, v in (fixed or {}).items(): P[k] = np.full(n, float(v))
    return P


def npv(stream, r, H):
    t = np.arange(stream.shape[1]); return (stream / (1 + r[:, None]) ** (t + .5) * (t < H[:, None])).sum(1)


def streams(P, rng=None, Hmax=20, pre=None):
    """Per-sample salary streams (Rs L/yr, t0 = Jul 2028). rng=None -> expectation over placement/squeeze events."""
    n = len(P["discount r"]); t = np.arange(Hmax)[None, :]
    X = P["X (AI salary)"][:, None]
    q = P["AI squeeze prob"][:, None]; g = P["AI growth (normal)"][:, None]
    if rng is None: ai = X * 1.08 * (q * 1.045 ** t + (1 - q) * (1 + g) ** t)
    else: ai = X * 1.08 * np.where(rng.random((n, 1)) < q, 1.045, 1 + g) ** t
    pre = X * 1.08 if pre is None else pre[:, None]                       # salary kept until PSU joining (~Jan 2029)
    psu = P["PSU later CTC"][:, None] * (1 + P["PSU growth"][:, None]) ** np.maximum(t - 1, 0)
    psu = np.where(t == 0, .5 * pre + .5 * P["PSU first-yr CTC"][:, None], psu)

    def mtech(S, p, f):
        S, p, f = S[:, None], p[:, None], f[:, None]; gm = P["M.Tech salary growth"][:, None]
        base = (1 + gm) ** np.maximum(t - 2, 0)
        placed = S * base
        unpl = np.where(t == 2, .5 * f * S + .5 * 3.72, f * S * base)
        stip = P["Stipend (Rs/month)"][:, None] * 12 / 1e5
        val = p * placed + (1 - p) * unpl if rng is None else np.where(rng.random((n, 1)) < p, placed, unpl)
        return np.where(t < 2, stip, val)
    f = P["Unplaced pay fraction"]
    out = {"AI": ai, "PSU": psu, "Great": mtech(P["Great start salary"], P["Great placement %"], f),
           "Good": mtech(P["Good start salary"], P["Good placement %"], f)}
    if "NIT start salary" in P: out["NIT"] = mtech(P["NIT start salary"], P["NIT placement %"], f)
    return {k: npv(v, P["discount r"], P["Horizon (years)"]) for k, v in out.items()}


def load_model(path):
    src = open(path, encoding="utf-8").read(); ns = {}
    with contextlib.redirect_stdout(io.StringIO()): exec(src[:src.index("res = []")], ns)
    return ns


def validate(ns):
    """Parametric streams with model.py's own distributions must reproduce model.py's NPV means."""
    rng = np.random.default_rng(1); n = 40000
    P = sample(n, rng, {"AI squeeze prob": .2, "Horizon (years)": 10, "Unplaced pay fraction": .6, "Stipend (Rs/month)": 12400})
    out = {}
    for X in (8, 12, 18):
        P["X (AI salary)"] = np.full(n, X); out[f"AI {X}"] = (streams(P, rng)["AI"].mean(), ns["npv"](ns["ai_path"](X)).mean())
    v = streams(P, rng, pre=ns["U"](4, 7, n))
    out["PSU"] = (v["PSU"].mean(), ns["npv"](ns["psu"]()).mean())
    out["Great"] = (v["Great"].mean(), ns["npv"](ns["mtech"](ns["tri"](18, 24, 30), ns["U"](.85, .95))).mean())
    out["Good"] = (v["Good"].mean(), ns["npv"](ns["mtech"](ns["tri"](10, 13, 16), ns["U"](.65, .85))).mean())
    print("Validation vs model.py (10-yr NPV mean, Rs L): " + ", ".join(f"{k} {a:.0f} vs {b:.0f}" for k, (a, b) in out.items()))
    for k, (a, b) in out.items(): assert abs(a / b - 1) < 0.03, (k, a, b)


# ------------------------------------------------ D1 ------------------------------------------------
def u_fn(w, g):
    w = np.maximum(w, 1.0)
    return w if g == 0 else (np.log(w) if g == 1 else w ** (1 - g) / (1 - g))


def u_inv(v, g):
    return v if g == 0 else (np.exp(v) if g == 1 else (v * (1 - g)) ** (1 / (1 - g)))


def d1(ns, family=0.0, n=40000, seed=2):
    rng = np.random.default_rng(seed)
    P = sample(n, rng, {"AI squeeze prob": .2, "Horizon (years)": 10, "Unplaced pay fraction": .6, "Stipend (Rs/month)": 12400})
    P["NIT start salary"] = INPUTS_NIT[0](rng.random(n)); P["NIT placement %"] = INPUTS_NIT[1](rng.random(n))
    base = streams(P, rng)                                  # realised (not expected) outcomes -> risk matters
    ai_unit = base["AI"] / P["X (AI salary)"]               # AI NPV is linear in X: reuse the same draws
    ai_sq = streams(dict(P, **{"AI squeeze prob": np.ones(n)}))["AI"] / P["X (AI salary)"]    # squeeze regime
    ai_nm = streams(dict(P, **{"AI squeeze prob": np.zeros(n)}))["AI"] / P["X (AI salary)"]   # normal regime
    psu_adj = .54 / (1 + P["discount r"]) ** .5                # PSU year 0 keeps the AI salary for half a year
    cuts = {k: ns["psu_cut_marks"](k, n) for k in ("NTPC", "POWERGRID", "Grid-India", "NPCIL")}
    ne = 20000; z = rng.standard_normal(ne); drift = rng.normal(gt.DRIFT_MEAN, gt.DRIFT_SD, ne)
    idx = {k: rng.integers(0, n, ne) for k in cuts}; offer = rng.random(ne) < P_OFFER_GIVEN_CALL
    sq = rng.random(ne) < .2     # A: by Jul 2028 (15 months in) you know whether your AI track is squeezed

    def avail(prep, ews):
        m = PREP[prep][0] + EXAM_SD * z; s = gt.m2s(m); c = 1 if ews else 0
        call = np.zeros(ne, bool)
        for k in cuts: call |= m >= cuts[k][idx[k]] - (EWS_PSU_EASIER if ews else 0)
        return {"Great": s >= gt.LABEL_CUT["Great"][c] + drift, "Good": s >= gt.LABEL_CUT["Good"][c] + drift,
                "NIT": s >= gt.NIT_CUT[c] + drift, "PSU": call & offer}

    def value(X, prep, g, cost, ews=None, learn=True):
        ews = (X + family < EWS_LIMIT) if ews is None else ews
        av = avail(prep, ews)
        eu_ai = (np.where(sq, u_fn(X * ai_sq - cost, g).mean(), u_fn(X * ai_nm - cost, g).mean()) if learn
                 else np.full(ne, u_fn(X * ai_unit - cost, g).mean()))
        best = eu_ai.copy(); choice = np.full(ne, "AI", dtype=object)
        for o in ("Great", "Good", "NIT", "PSU"):
            w = base[o] + ((X - P["X (AI salary)"]) * psu_adj if o == "PSU" else 0)
            eu = u_fn(w - cost, g).mean(); better = av[o] & (eu > best)
            best = np.where(better, eu, best); choice = np.where(better, o, choice)
        ce_with = u_inv(best.mean(), g); ce_ai = u_inv(u_fn(X * ai_unit, g).mean(), g)
        return ce_with - ce_ai, {o: float(np.mean(choice == o)) for o in ("AI", "Great", "Good", "NIT", "PSU")}

    print("\n=== D1 option value of GATE (Rs L, 10-yr NPV certainty-equivalent at Jul 2028) ===")
    print(f"A: family income other than yours = {family} L; EWS lost when X + family >= {EWS_LIMIT} L")
    print("CE of each path alone (gamma 0/1/2):", {o: tuple(round(float(u_inv(u_fn(base[o], g).mean(), g))) for g in (0, 1, 2))
                                                  for o in ("PSU", "Great", "Good", "NIT")},
          "| AI per 1 L of X:", tuple(round(float(u_inv(u_fn(ai_unit, g).mean(), g)), 2) for g in (0, 1, 2)))
    Xs = [4, 6, 7, 7.9, 8, 10, 12, 14, 16, 18, 20, 25]; res = {}
    for prep in PREP:
        hrs = PREP[prep][1]; cost = hrs * RATE / 1e5 * COST_FWD
        print(f"\n-- prep {prep}: exam mean {PREP[prep][0]} sd {EXAM_SD}, {hrs} h, cost {cost:.1f} L at Rs {RATE}/h --")
        print(f"{'X':>5s} | {'gross OV g0':>11s} {'g1':>6s} {'g2':>6s} | {'net OV g0':>9s} {'g1':>6s} {'g2':>6s} | P(choose) AI/Great/Good/NIT/PSU (g0)")
        for X in Xs:
            gross = [value(X, prep, g, 0)[0] for g in (0, 1, 2)]; net = [value(X, prep, g, cost)[0] for g in (0, 1, 2)]
            ch = value(X, prep, 0, 0)[1]; res[(prep, X)] = (gross, net)
            print(f"{X:5.1f} | {gross[0]:11.1f} {gross[1]:6.1f} {gross[2]:6.1f} | {net[0]:9.1f} {net[1]:6.1f} {net[2]:6.1f} | "
                  + "/".join(f"{ch[o]:.2f}" for o in ch))
        for g in (0, 1, 2):
            for rate in (200, 400, 600):
                c = hrs * rate / 1e5 * COST_FWD; lo, hi = 4.0, 40.0
                if value(lo, prep, g, c)[0] <= 0: print(f"   gamma {g}, Rs {rate}/h: prep not worth it even at X = 4"); continue
                for _ in range(30):
                    mid = (lo + hi) / 2; lo, hi = (mid, hi) if value(mid, prep, g, c)[0] > 0 else (lo, mid)
                print(f"   gamma {g}, Rs {rate}/h (cost {c:.1f} L): prep stops paying at X = {mid:.1f} L")
    print("\nEWS interaction (full prep, gamma 0): gross OV if EWS were kept vs actual")
    for X in (8, 10, 12, 14):
        print(f"   X {X}: keep-EWS {value(X, 'full', 0, 0, True)[0]:.1f} vs lose-EWS {value(X, 'full', 0, 0, False)[0]:.1f}")
    for prep in PREP:
        tot = [value(X, prep, 0, 0)[0] + X * ai_unit.mean() for X in (7.9, 8.0)]
        print(f"   EWS cliff, {prep} prep: total value at X = 7.9 L {tot[0]:.1f} vs X = 8.0 L {tot[1]:.1f} (diff {tot[0] - tot[1]:+.1f})")
    print("Learning the AI regime before deciding (full prep, gamma 0 / 2): gross OV learn vs no-learn")
    for X in (10, 12, 14, 16, 18, 22):
        print(f"   X {X}: " + " | ".join(f"g{g}: {value(X, 'full', g, 0)[0]:.1f} vs {value(X, 'full', g, 0, learn=False)[0]:.1f}" for g in (0, 2)))
    Xd = np.exp(rng.normal(np.log(9), .35, 400))
    print(f"X unknown (A: lognormal median 9 L, sd 35%): E[gross OV] full prep gamma 0 = "
          f"{np.mean([value(x, 'full', 0, 0)[0] for x in Xd[:150]]):.1f} L")
    return res


INPUTS_NIT = (TRI(8, 10.5, 13), U(.35, .80))   # model.py NIT core


# ------------------------------------------------ D2 ------------------------------------------------
DECISIONS = {"Great M.Tech - AI (X=12)": ("Great", "AI"), "PSU - AI (X=12)": ("PSU", "AI"), "Good M.Tech - PSU": ("Good", "PSU")}


def delta(P, dec):
    v = streams(P); a, b = DECISIONS[dec]; return v[a] - v[b]


def d2(n=8192, seed=3):
    rng = np.random.default_rng(seed)
    med = {k: float(INPUTS[k](np.array([.5]))[0]) for k in KEYS}; med["X (AI salary)"] = 12.0
    print("\n=== D2 one-way tornado: Delta 10-yr NPV mean (Rs L) with each input at P10 / P90, others at median ===")
    total = {k: 0.0 for k in KEYS}
    for dec in DECISIONS:
        b0 = float(delta({k: np.array([v]) for k, v in med.items()}, dec)[0]); rows = []
        for k in KEYS:
            lo, hi = [float(delta({kk: np.array([float(INPUTS[k](np.array([p]))[0]) if kk == k else med[kk]]) for kk in KEYS}, dec)[0])
                      for p in (.1, .9)]
            rows.append((abs(hi - lo), k, lo, hi))
        rows.sort(reverse=True)
        print(f"\n{dec}: base {b0:+.1f}")
        for sw, k, lo, hi in rows:
            if sw < 0.5: continue
            flip = " FLIPS" if (lo > 0) != (hi > 0) or (lo > 0) != (b0 > 0) else ""
            print(f"   {k:24s} P10 {lo:+7.1f}  P90 {hi:+7.1f}  swing {sw:6.1f}{flip}")
        # Sobol (Saltelli 2010 first order, Jansen total), all inputs jointly uncertain
        UA, UB = rng.random((n, len(KEYS))), rng.random((n, len(KEYS)))
        f = lambda Um: delta({k: INPUTS[k](Um[:, j]) for j, k in enumerate(KEYS)}, dec)
        fA, fB = f(UA), f(UB); V = np.var(np.r_[fA, fB])
        S1, ST = {}, {}
        for j, k in enumerate(KEYS):
            ABj = UA.copy(); ABj[:, j] = UB[:, j]; fAB = f(ABj)
            S1[k] = np.mean(fB * (fAB - fA)) / V; ST[k] = np.mean((fA - fAB) ** 2) / (2 * V)
        print(f"   joint: mean {np.mean(fA):+.1f}, P(Delta > 0) = {np.mean(fA > 0):.2f}; Sobol S1 / ST (top 6):")
        for k in sorted(KEYS, key=lambda k: -ST[k])[:6]: print(f"      {k:24s} {S1[k]:5.2f} / {ST[k]:5.2f}")
        for k in KEYS: total[k] += ST[k]
    learnable = [k for k in sorted(total, key=lambda k: -total[k]) if k not in ("discount r", "Horizon (years)")]
    print("\nSum of total Sobol indices over the 3 decisions:", {k: round(total[k], 2) for k in sorted(total, key=lambda k: -total[k])[:8]})
    print("Pin down first (learnable, highest total index):", learnable[:3])
    return total


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--model", default=MODEL); ap.add_argument("--part", default="all")
    ap.add_argument("--family", type=float, default=0.0); a = ap.parse_args()
    ns = load_model(a.model); validate(ns)
    if a.part in ("d1", "all"): d1(ns, a.family)
    if a.part in ("d2", "all"): d2()
