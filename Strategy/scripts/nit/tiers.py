# Great/Good/Decent labels for every NIT programme open to T483, using the IIT criteria
# (Placement_Tiers_Core_NonCore.md section 5), plus cutoff summary by label. Data: data.py.
import statistics as st
from data import C, P, NIRF, TRICHY_PCT
BANDS = [("Great", 18, 85), ("Good", 14, 65), ("Decent", 10, 55)]
ORDER = ["Great", "Good", "Decent", "Weak"]
def label(med, pct):
    if med is None: return None
    lab = next((n for n, m, _ in BANDS if med >= m), "Weak")
    lo = dict((n, p) for n, _, p in BANDS).get(lab)
    if pct is not None and lo is not None and pct < lo:   # % below band -> drop one level
        lab = ORDER[ORDER.index(lab) + 1]
    return lab
# score -> raw marks, 5-year average (PSU_Guide_EE.md); 350 = mean Mq 2022-26
SM = [(350, 26.8), (400, 31), (450, 35.5), (500, 39.5), (550, 43), (600, 47), (650, 51), (700, 55), (750, 59), (800, 63), (850, 67), (900, 71.5)]
def mk(s):
    if s is None: return None
    for (a, x), (b, y) in zip(SM, SM[1:]):
        if a <= s <= b: return round(x + (y - x) * (s - a) / (b - a), 1)
    return SM[0][1] if s < 350 else SM[-1][1]
rows = []
for inst, prog, typ, pool, r1, r1e, lo, lor, loe, loer in C:
    rec = P.get((inst, prog)); note = []; level = "Course"
    med = pct = None; batch = ""
    if rec and rec[0]:
        yrs, lev, ver = rec
        level = {"C": "Course", "D": "Department", "I": "Institute"}[lev]
        if not ver: note.append("unverified")
        med = next((m for _, _, m, _ in yrs if m is not None), None)
        if med is not None and yrs[0][2] is None: note.append("median from older year")
        pl = sum(a for a, _, _, _ in yrs); bs = sum(b for _, b, _, _ in yrs)
        pct = 100 * pl / bs if bs else None
        batch = " + ".join(f"{a}/{b} ({y})" for a, b, _, y in yrs)
        if bs < 10: note.append("small batch")
        if inst == "Goa": note.append("average, not median")
        if inst == "MNIT" and prog.startswith("Power") or (inst, prog) == ("MNIT", "PE&D"): note.append("median = EE dept")
    elif prog in TRICHY_PCT and inst == "Trichy":
        pct = sum(TRICHY_PCT[prog]) / 2; med = NIRF["Trichy"][2]; level = "Course % + institute median"
        batch = f"{TRICHY_PCT[prog][0]}% / {TRICHY_PCT[prog][1]}%"
    else:
        a, b, m = NIRF[inst]; med = m; pct = 100 * a / b if b else None; level = "Institute"
        batch = f"NIRF all-PG {a}/{b}"
    lab = label(med, pct) or "No data"
    if level.startswith("Institute") or level.startswith("Course %"): lab_s = lab + "*"
    else: lab_s = lab
    rows.append(dict(inst=inst, prog=prog, typ=typ, med=med, pct=pct, batch=batch, level=level, lab=lab,
                     lab_s=lab_s, note=", ".join(note), r1=r1, r1e=r1e, lo=lo, loe=loe, lor=lor, loer=loer))
key = {l: i for i, l in enumerate(ORDER + ["No data"])}
rows.sort(key=lambda r: (key[r["lab"]], r["level"] != "Course", -(r["med"] or 0), -(r["lo"] or 0)))
out = []; W = out.append
f = lambda x, d=1: "–" if x is None else (f"{x:.{d}f}" if isinstance(x, float) else str(x))
W("| # | NIT · Programme | Type | Median LPA | % placed (pooled) | Placed / batch (year) | Data level | Label | Last cutoff Gen (≈ marks) | Note |")
W("|---|---|---|---|---|---|---|---|---|---|")
for i, r in enumerate(rows, 1):
    W(f"| {i} | {r['inst']} · {r['prog']} | {r['typ']} | {f(r['med'],2) if r['med'] else '–'} | {f(r['pct'],0)}% | {r['batch']} | {r['level']} | **{r['lab_s']}** | {r['lo']} ({mk(r['lo'])}) | {r['note']} |".replace("| –% |", "| – |"))
counts = {l: sum(r["lab"] == l for r in rows) for l in ORDER + ["No data"]}
cc = {l: sum(r["lab"] == l and r["level"] == "Course" for r in rows) for l in ORDER}
W("\nCounts: " + ", ".join(f"{l} {counts[l]} ({cc.get(l,0)} on course data)" for l in ORDER) + f", no data {counts['No data']}.")
# cutoffs by label
CUT = []; C2 = CUT.append
C2("| # | NIT · Programme | Label | R1 Gen | R1 ≈ marks | Last Gen | Last ≈ marks | R1 EWS | R1 EWS ≈ marks | Last EWS | Last EWS ≈ marks | Last round (Gen / EWS) |")
C2("|---|---|---|---|---|---|---|---|---|---|---|---|")
for i, r in enumerate(rows, 1):
    C2(f"| {i} | {r['inst']} · {r['prog']} | {r['lab_s']} | {r['r1']} | {mk(r['r1'])} | {r['lo']} | {mk(r['lo'])} | {f(r['r1e'])} | {f(mk(r['r1e']))} | {f(r['loe'])} | {f(mk(r['loe']))} | R{r['lor']} / {('R'+str(r['loer'])) if r['loer'] else '–'} |")
SUM = []; S = SUM.append
S("| Label | Courses | Round | General avg / median (range) | General ≈ marks avg / median (range) | EWS courses | EWS avg / median (range) | EWS ≈ marks avg / median (range) |")
S("|---|---|---|---|---|---|---|---|")
def stats(v):
    v = [x for x in v if x is not None]
    if not v: return 0, "–", "–"
    m = [mk(x) for x in v]
    return len(v), f"{st.mean(v):.0f} / {st.median(v):.0f} ({min(v)}–{max(v)})", f"{st.mean(m):.1f} / {st.median(m):.1f} ({min(m)}–{max(m)})"
for lab in ORDER:
    g = [r for r in rows if r["lab"] == lab]
    for rnd, k, ke in [("R1", "r1", "r1e"), ("Last", "lo", "loe")]:
        n, a, b = stats([r[k] for r in g]); ne, ae, be = stats([r[ke] for r in g])
        S(f"| **{lab}** | {len(g)} | {rnd} | {a} | {b} | {ne} | {ae} | {be} |")
# course-data-only summary
S("\nCourse-level data only (excluding institute-level labels):\n")
S("| Label | Courses | General last avg / median (range) | ≈ marks | EWS last avg / median (range) | ≈ marks |"); S("|---|---|---|---|---|---|")
for lab in ORDER:
    g = [r for r in rows if r["lab"] == lab and r["level"] in ("Course", "Department")]
    n, a, b = stats([r["lo"] for r in g]); ne, ae, be = stats([r["loe"] for r in g])
    S(f"| **{lab}** | {len(g)} | {a} | {b} | {ae} | {be} |")
drops = [r["r1"] - r["lo"] for r in rows]; ews = [r["lo"] - r["loe"] for r in rows if r["loe"]]
S(f"\nR1 → last-round drop: mean {st.mean(drops):.0f}, median {st.median(drops):.0f} points. General − EWS (last round): mean {st.mean(ews):.0f}, median {st.median(ews):.0f}; EWS above General in {sum(e<0 for e in ews)} programmes.")
import sys
which = sys.argv[1] if len(sys.argv) > 1 else "all"
print("\n".join({"labels": out, "cutoffs": CUT, "summary": SUM}.get(which, out + [""] + CUT + [""] + SUM)))
assert len(rows) == len(C) and mk(700) == 55 and label(20, 90) == "Great" and label(20, 70) == "Good" and label(9, 99) == "Weak"
