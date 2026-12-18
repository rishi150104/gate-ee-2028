"""Career models for GATE EE 2028 student. Inputs from Strategy/Careers/*.md; assumptions flagged A:."""
import numpy as np
rng = np.random.default_rng(7)
N = 40000

# ---- GATE maps (PSU_Guide_EE.md + user-given 5-yr avg) ----
mk = np.array([39.5, 43, 47, 51, 55, 59, 63, 67, 71.5]); sc = np.array([500, 550, 600, 650, 700, 750, 800, 850, 900])
def score2marks(s): return np.interp(s, sc, mk, left=None, right=None) if np.ndim(s) else float(np.interp(s, sc, mk))
def s2m(s):
    s = np.asarray(s, float); m = np.interp(s, sc, mk)
    m = np.where(s > 900, 71.5 + (s - 900) * 4.5 / 50, m); m = np.where(s < 500, 39.5 - (500 - s) * 3.5 / 50, m); return m
def m2s(m):
    m = np.asarray(m, float); s = np.interp(m, mk, sc)
    s = np.where(m > 71.5, 900 + (m - 71.5) * 50 / 4.5, s); return s
AIRS = np.array([10, 50, 100, 200, 300, 500, 1000, 2000, 5000])
YEAR = {2022: [970, 872, 855, 819, 784, 755, 689, 611, 467], 2023: [959, 839, 782, 720, 690, 629, 549, 450, 342],
        2024: [962, 863, 800, 755, 709, 662, 591, 507, 400], 2025: [958, 871, 820, 767, 736, 688, 616, 535, 419],
        2026: [975, 853, 793, 735, 697, 666, 593, 528, 438]}
YW = {2022: .5, 2023: 1, 2024: 1, 2025: 1, 2026: 1}  # 2022 scores estimated -> half weight
yrs = np.array(list(YEAR)); yw = np.array([YW[y] for y in yrs]); yw /= yw.sum()
def air2score(air, y): return np.interp(np.log(air), np.log(AIRS), YEAR[y])
AVG = np.mean([YEAR[y] for y in YEAR if y != 2022] + [YEAR[2022]], axis=0)
def score2air_avg(s): return np.exp(np.interp(-s, -AVG, np.log(AIRS)))

# ---- 1. PSU call probability ----
def lognorm(med, sig, n): return np.exp(np.log(med) + sig * rng.standard_normal(n))
def psu_cut_marks(kind, n=N):
    y = rng.choice(yrs, n, p=yw)
    if kind == 'NTPC':   # 3 normal yrs AIR 855/994/1027 + 1 lean yr AIR 45-76 (2025, conflicting)
        lean = rng.random(n) < .25; air = np.where(lean, lognorm(60, .3, n), lognorm(950, .15, n))
    elif kind == 'NPCIL':  # score 610-780
        return s2m(rng.uniform(610, 780, n))
    else:
        med, sig = {'POWERGRID': (150, .35), 'Grid-India': (200, .35), 'MRPL': (100, .35),
                    'GAIL/DVC/EIL/ONGC(2022 AIR~400)': (400, .35), 'GAIL(16 posts, A: AIR~150)': (150, .45),
                    'NHPC (A: implied AIR 100-350)': (190, .45), 'NLC (A: implied AIR 80-300)': (160, .45)}[kind]
        air = lognorm(med, sig, n)
    sc_ = np.array([air2score(a, yy) for a, yy in zip(air, y)]) if n < 5000 else np.vectorize(air2score)(air, y)
    return s2m(sc_)
PSUS = ['NTPC', 'NPCIL', 'POWERGRID', 'Grid-India', 'MRPL', 'GAIL/DVC/EIL/ONGC(2022 AIR~400)', 'GAIL(16 posts, A: AIR~150)',
        'NHPC (A: implied AIR 100-350)', 'NLC (A: implied AIR 80-300)']
print('=== PSU: cutoff in avg-year marks (median, 10-90%) and P(call) at marks; second number = with exam-day noise sd 4')
cuts = {p: psu_cut_marks(p, 20000) for p in PSUS}
M = [45, 50, 55, 60, 65, 70]
noise = rng.normal(0, 4, 20000)
for p in PSUS:
    c = cuts[p]; q = np.percentile(c, [10, 50, 90])
    row = ' '.join(f'{(c <= m).mean():.2f}/{(c <= m + noise).mean():.2f}' for m in M)
    print(f'{p:34s} med {q[1]:5.1f} [{q[0]:4.1f}-{q[2]:4.1f}] | ' + row)
# P(at least one call among GATE PSUs, approx independence across PSUs given same year noise) and safe marks (90%)
for p in PSUS: print(f'  90%-safe marks {p}: {np.percentile(cuts[p], 90):.1f}')
# Year-correlated "any call" (NTPC|POWERGRID|GridIndia|NPCIL)
anyc = np.zeros((len(M),))
for i, m in enumerate(M):
    perf = m + noise
    anyc[i] = np.mean((cuts['NTPC'] <= perf) | (cuts['POWERGRID'] <= perf) | (cuts['Grid-India'] <= perf) | (cuts['NPCIL'] <= perf))
print('P(any of NTPC/PGCIL/GridIndia/NPCIL call) w/ noise:', dict(zip(M, anyc.round(2))))
print('marks->score->AIR(avg):', {m: (int(m2s(m)), int(score2air_avg(m2s(m)))) for m in [45, 50, 55, 60, 65, 70, 75]})

# ---- 2. NPV Monte Carlo (Rs lakh, t0 = Jul 2028, annual steps, mid-year discounting) ----
def tri(a, b, c, n=N): return rng.triangular(a, b, c, n)
def U(a, b, n=N): return rng.uniform(a, b, n)
r = U(.07, .10)   # A: nominal discount rate
H = 10
def npv(stream, H=H):  # stream: (N, H)
    t = np.arange(H) + .5; return (stream[:, :H] / (1 + r[:, None]) ** t).sum(1)
def grow(start, g, H, t_start=0):
    out = np.zeros((N, H))
    for t in range(H):
        out[:, t] = np.where(t >= t_start, start * (1 + g) ** np.maximum(t - t_start, 0), 0)
    return out
def path_job(start, g, H=H): return grow(start, g, H)
C = U(4, 7)  # A: current job CTC (not in repo)
def ai_path(X, H=H):
    g = np.where(rng.random(N) < .2, U(.03, .06), U(.10, .18))  # A: 20% chance AI-entry squeeze (Stanford canaries)
    return path_job(X * 1.08, g, H)  # by Jul 2028 ~15 months in, one hike
def psu(H=H):
    s = np.zeros((N, H)); first = U(11, 14); later = U(16, 22.5); g = U(.07, .09)
    s[:, 0] = .5 * C + .5 * first        # join ~Jan 2029; keep current job till then
    for t in range(1, H): s[:, t] = later * (1 + g) ** (t - 1)
    return s
def mtech(S, p, g=None, H=H):
    g = U(.10, .14) if g is None else g
    s = np.zeros((N, H)); s[:, 0:2] = 12400 * 12 / 1e5
    placed = rng.random(N) < p
    start = np.where(placed, S, 0.6 * S)          # A: unplaced -> lab/off-campus job at 60% after ~0.5 yr
    for t in range(2, H):
        base = start * (1 + g) ** (t - 2); s[:, t] = np.where(~placed & (t == 2), base * .5 + 31000 * 12 / 1e5 * .5, base)
    return s
def phd(pmrf=False, H=H):
    s = np.zeros((N, H)); sti = np.array([4.44, 4.44, 5.04, 5.04, 5.04]) if not pmrf else np.full(5, 9.0)
    s[:, :5] = sti
    u = rng.random(N); fac = u < .35; ind = (u >= .35) & (u < .85); pdoc = u >= .85
    for t in range(5, H):
        k = t - 5
        s[:, t] = np.where(fac, 17.5 * 1.07 ** k, np.where(ind, U(15, 20) * 1.10 ** k, np.where(k < 2, 9.6, 17.5 * 1.07 ** (k - 2))))
    return s
def govt(p_sel, pay=(9, 12)):
    sel = rng.random(N) < p_sel; s = path_job(C, U(.06, .10)); pp = grow(U(*pay), U(.06, .08), H)
    s2 = s.copy(); s2[:, 1:] = np.where(sel[:, None], pp[:, :-1], s[:, 1:]); return s2

def summarize(name, st, Hh=H):
    v = npv(st, Hh); q = np.percentile(v, [10, 50, 90]); return name, v.mean(), q
res = []
P = {
 'Stay current job (C 4-7 L)': path_job(C, U(.06, .10)),
 'AI job X=8 L': ai_path(8), 'AI job X=12 L': ai_path(12), 'AI job X=18 L': ai_path(18),
 'PSU via GATE (given offer)': psu(),
 'IIT MTech GREAT (S 18-30, p.85-.95)': mtech(tri(18, 24, 30), U(.85, .95)),
 'IIT MTech GOOD (S 10-16, p.65-.85)': mtech(tri(10, 13, 16), U(.65, .85)),
 'IIT MTech DECENT (S 7-11, p.4-.75)': mtech(tri(7, 9, 11), U(.40, .75)),
 'NIT MTech core (S 8-13, p.35-.8)': mtech(tri(8, 10.5, 13), U(.35, .80)),
 'PhD direct (institute fellowship)': phd(False), 'PhD direct (PMRF)': phd(True),
 'Bank PO/SSC CGL attempt (p=.10, pay 9-12 A)': govt(.10), 'Bank PO/SSC CGL if selected (p=1)': govt(1.0),
 'ESE if selected (L10 ~14.2 L gross)': govt(1.0, (13, 15)),
}
print('\n=== 10-yr NPV (Rs lakh, pre-tax CTC, t0=Jul 2028)  mean | P10 P50 P90 | 20-yr mean')
P20 = {}
for k, st in P.items():
    n, m, q = summarize(k, st)
    print(f'{k:46s} {m:6.0f} | {q[0]:5.0f} {q[1]:5.0f} {q[2]:5.0f}')
# 20-yr: recompute with H=20
H20 = 20
def ext(fn, *a): return fn(*a, H=H20)
P20 = {'AI X=8': ai_path(8, H20), 'AI X=12': ai_path(12, H20), 'AI X=18': ai_path(18, H20), 'PSU': psu(H20),
       'IIT GREAT': mtech(tri(18, 24, 30), U(.85, .95), H=H20), 'IIT GOOD': mtech(tri(10, 13, 16), U(.65, .85), H=H20),
       'IIT DECENT': mtech(tri(7, 9, 11), U(.40, .75), H=H20), 'NIT': mtech(tri(8, 10.5, 13), U(.35, .8), H=H20),
       'PhD': phd(False, H20), 'PhD PMRF': phd(True, H20)}
print('20-yr NPV means:', {k: int(npv(v, H20).mean()) for k, v in P20.items()})

# breakeven AI salary X where NPV(AI) = NPV(path)
def breakeven(target, Hh=H):
    tv = npv(target, Hh).mean(); lo, hi = 2, 60
    for _ in range(40):
        mid = (lo + hi) / 2; v = npv(ai_path(mid, Hh), Hh).mean(); lo, hi = (mid, hi) if v < tv else (lo, mid)
    return mid
print('\n=== Breakeven AI salary X (Rs L/yr at Apr 2027) at which AI job (no MTech) = path, 10y / 20y')
for k, f in [('PSU', lambda h: psu(h)), ('IIT GREAT', lambda h: mtech(tri(18, 24, 30), U(.85, .95), H=h)),
             ('IIT GOOD', lambda h: mtech(tri(10, 13, 16), U(.65, .85), H=h)), ('IIT DECENT', lambda h: mtech(tri(7, 9, 11), U(.4, .75), H=h)),
             ('NIT', lambda h: mtech(tri(8, 10.5, 13), U(.35, .8), H=h)), ('PhD', lambda h: phd(False, h))]:
    print(f'{k:10s} {breakeven(f(H), H):5.1f} / {breakeven(f(H20), H20):5.1f}')

# ---- 5. Off-campus referral funnel (rates: file + A) ----
reply, ref, iv, off = .25, .5, .3, .2   # reply 20-30% (file, UNVERIFIED); rest A
pm = reply * ref * iv * off
print(f'\nReferral funnel: P(offer/msg)={pm:.4f} -> {1/pm:.0f} msgs per offer; at 10/wk ~{1/pm/10:.0f} wks; P(>=1 offer in 26 wks)={1-(1-pm)**260:.2f}')

# ---- tier stats from NIRF table (Off_Campus 0.1) ----
top = [(663, 957, 20.4), (498, 626, 16), (521, 548, 15), (552, 896, 15.7), (527, 950, 13.5), (224, 681, 12), (415, 574, 12)]
mid = [(302, 396, 13), (210, 282, 9.2), (234, 366, 9.5), (125, 257, 12), (46, 204, 13.84), (69, 252, 9), (72, 118, 10), (125, 170, 10),
       (120, 228, 10), (425, 456, 11), (555, 641, 10), (356, 539, 10), (384, 430, 11.28), (329, 416, 13.5), (216, 267, 8.8), (170, 239, 7.5)]
bot = [(70, 105, 9), (47, 71, 10.8), (34, 57, 9), (10, 12, 9.5), (91, 117, 10), (25, 30, 8), (157, 210, 10.5)]
for n, T in [('Top', top), ('Mid', mid), ('Bottom', bot)]:
    a = np.array(T); print(f'{n}: pooled placed {a[:,0].sum()/a[:,1].sum():.0%}, median of medians {np.median(a[:,2]):.1f}, range {a[:,2].min()}-{a[:,2].max()}')

# ---- 4. risk-adjusted pay by specialisation ----
spec = {'Power Systems': (10, 20, 3, 25), 'Power Electronics': (14, 28, 3, 30), 'Control': (12, 22, 4, 45), 'VLSI': (20, 45, 6, 50), 'Signal Proc': (15, 35, 7, 55)}
print('\nSpec: mid pay, risk-adj (x(1-0.5*repl/10)), index-adj (x(1-idx/200))')
for k, (lo, hi, rep, idx) in spec.items():
    mp = (lo + hi) / 2; print(f'{k:18s} {mp:5.1f} {mp*(1-.05*rep):5.1f} {mp*(1-idx/200):5.1f}')

# PhD selection ratios
print('\nIITH EE PhD 10/234 =', round(10/234, 3), ' IITB PhD placed via cell 28/150 =', round(28/150, 3))
assert abs(m2s(55) - 700) < 1 and abs(s2m(800) - 63) < .1
