"""Shared data + currency conversions for the B1-B4 analyses (repo is read-only; data loaded / transcribed from it)."""
import numpy as np, pandas as pd
REPO = r"C:/Users/Prince MSI1/Desktop/New folder/GATE EE"
OUT = r"C:/Users/Prince MSI1/AppData/Local/Temp/claude/s/400485186743/scratchpad/adv_B"

# --- IIT cutoff table (147 courses) from Strategy/scripts/iit_stats.py ---
_src = open(f"{REPO}/Strategy/scripts/iit_stats.py", encoding="utf-8").read()
_ns = {}; exec(_src[:_src.index("out = []")], _ns)
cut, YEARS, score_of = _ns["cut"], _ns["YEARS"], _ns["score"]
# --- NIT table (106 programmes) from Strategy/scripts/nit/data.py ---
_nns = {}; exec(open(f"{REPO}/Strategy/scripts/nit/data.py", encoding="utf-8").read(), _nns)
NIT_C, nit_tier, NIT_P, NIT_HIGH = _nns["C"], _nns["tier"], _nns["P"], _nns["HIGH"]
iit_pl, iit_df = _ns["pl"], _ns["df"]  # IIT placements (45 courses) merged with cutoffs

# year of the figure in iit_stats' CSV, by IIT (Last_Round_Cutoffs_EE.md)
FIG_YEAR = {"Madras": 2026, "Delhi": 2025, "Kanpur": 2025, "Kharagpur": 2025, "Roorkee": 2026, "Guwahati": 2025, "Hyderabad": 2025,
            "BHU": 2025, "ISM": 2025, "Mandi": 2026, "Ropar": 2026, "Bhubaneswar": 2026, "Jodhpur": 2026, "Gandhinagar": 2025,
            "Dharwad": 2026, "Goa": 2026, "Palakkad": 2026, "Jammu": 2026, "Bhilai": 2025}
cut["year"] = cut.iit.map(FIG_YEAR)

# --- score <-> AIR tables, insights.py (PSU_Guide_EE.md) ---
AIR = np.array([10, 50, 100, 200, 300, 500, 1000, 2000, 5000], float)
SC = {2022: [970, 872, 855, 819, 784, 755, 689, 611, 467], 2023: [959, 839, 782, 720, 690, 629, 549, 450, 342],
      2024: [962, 863, 800, 755, 709, 662, 591, 507, 400], 2025: [958, 871, 820, 767, 736, 688, 616, 535, 419],
      2026: [975, 853, 793, 735, 697, 666, 593, 528, 438]}
LA = np.log(AIR)
def _lin(x, xs, ys):  # piecewise-linear with linear extrapolation at both ends (xs increasing)
    x = np.asarray(x, float); y = np.interp(x, xs, ys)
    lo, hi = x < xs[0], x > xs[-1]
    y = np.where(lo, ys[0] + (x - xs[0]) * (ys[1] - ys[0]) / (xs[1] - xs[0]), y)
    return np.where(hi, ys[-1] + (x - xs[-1]) * (ys[-1] - ys[-2]) / (xs[-1] - xs[-2]), y)
# ponytail: log-linear extrapolation below AIR 5000 (score < ~420); upgrade with real qualified-count/AIR data
def score_at_air(air, yr): return _lin(np.log(air), LA, np.array(SC[yr], float))
def air_at_score(s, yr): ys = np.array(SC[yr], float)[::-1]; return np.exp(_lin(s, ys, LA[::-1]))
SBAR = np.mean([SC[y] for y in SC], axis=0)
def x_of(s, yr):
    """Year-normalised score: the 2022-26 average score at the AIR that score s had in year yr."""
    return _lin(np.log(air_at_score(s, yr)), LA, SBAR)
def score_from_x(x, yr): return score_at_air(np.exp(_lin(x, SBAR[::-1], LA[::-1])), yr)
def student_x(marks, yr): return x_of(score_of(marks, yr), yr)

# --- year-to-year pairs: same course, last/one-figure cutoff in 2025 and 2026 (IIT_MTech_Cutoffs_EE.md, Last_Round_Cutoffs_EE.md) ---
# (iit, course, cat, tier, gen25, gen26, ews25, ews26, note)
PAIRS = [("Hyderabad", "PE&PS", "core", "mid", 602, 580, 578, 518, "R10 both years"),
         ("Hyderabad", "Systems&Control", "core", "mid", 608, 572, 647, 568, "R10 both years"),
         ("Hyderabad", "Micro&VLSI", "elec", "mid", 736, 808, None, None, "R10 both years"),
         ("Jammu", "Medical Devices", "bio", "new", 422, 390, None, None, "last offered after COAP"),
] + [("Kharagpur", c, k, "top", a, b, None, None, "one figure; 2026 = 3rd-party copy") for c, k, a, b in [
    ("EE1", "core", 480, 526), ("EE2", "core", 460, 568), ("EE3", "core", 425, 465), ("EE4", "elec", 569, 595), ("EE5", "comm", 551, 530),
    ("AT2", "ev", 452, 534), ("AT3", "ai", 617, 580), ("AE", "ind", 544, 444), ("CR", "ind", 371, 396), ("AI", "ai", 649, 609),
    ("MM1", "bio", 519, 522), ("MM2", "bio", 405, 565), ("RE1", "ind", 596, 533), ("ES", "energy", 687, 576), ("IM", "ind", 618, 679),
    ("IM1", "ai", 668, 750), ("MA", "ai", 553, 567), ("PH3", "mat", 448, 514), ("SE", "ind", 486, 819)]]
pairs = pd.DataFrame(PAIRS, columns="iit course cat tier g25 g26 e25 e26 note".split())

# --- round-level data (R1..R10 COAP), General unless noted (IIT_MTech_Cutoffs_EE.md, Last_Round_Cutoffs_EE.md) ---
# course -> {round: cutoff}; year noted in key
ROUNDS = {
    "Goa EE 2026": {1: 637, 2: 585, 3: 576, 6: 527, 10: 499}, "Goa Marine 2026": {1: 585, 2: 573, 3: 564, 6: 485, 10: 449},
    "Kanpur Power 2025": {1: 728, 2: 677, 7: 618}, "Kanpur C&A 2025": {1: 799, 2: 765, 7: 682},
    "Kanpur VLSI 2025": {1: 967, 2: 960, 7: 960}, "Kanpur Opto 2025": {1: 749, 2: 713, 7: 616},
    "ISM PS 2026": {1: 572, 2: 534, 3: 531}, "ISM PE&D 2026": {1: 599, 2: 560, 3: 549}, "ISM ICI 2026": {1: 601, 2: 572, 3: 556},
    "Dharwad VLSI 2026": {2: 593, 10: 534}, "Dharwad PE&PS 2026": {1: 568, 10: 426}, "Dharwad CSPML 2026": {1: 560, 10: 463},
    "Mandi PE&D 2026": {1: 545, 10: 461}, "Mandi VLSI 2026": {1: 710, 10: 605}, "Goa? none": {},
    "Ropar Power 2026": {1: 542, 9: 442}, "Ropar Chem 2026": {1: 517, 6: 363}, "Ropar Bio 2026": {1: 624, 6: 529},
    "Ropar EWaste 2026": {1: 383, 4: 373}, "Ropar Drones 2026": {1: 598, 6: 526}, "Ropar Mat 2026": {1: 523, 7: 410},
    "Jodhpur PS&PE 2026": {3: 576, 10: 484}, "Jodhpur CPS 2026": {3: 718, 9: 588}, "Jodhpur AI 2026": {1: 799, 10: 739},
    "Jodhpur Robotics 2026": {4: 779, 10: 625}, "Jodhpur Drones 2026": {2: 658, 10: 463}, "Jodhpur Mat 2026": {1: 639, 10: 416},
    "Jodhpur Battery 2026": {1: 525, 4: 404}, "Jodhpur Energy 2026": {2: 522, 9: 355}, "Jodhpur Quantum 2026": {5: 651, 10: 613},
    "Jodhpur AR&VR 2026": {3: 787, 10: 643}, "Jodhpur Env 2026": {2: 643, 9: 386}, "Jodhpur VLSI 2025": {4: 764, 10: 534},
    "Hyd PE&PS 2025": {1: 799, 10: 602}, "Hyd S&C 2025": {1: 894, 10: 608}, "Hyd VLSI 2025": {1: 850, 10: 736}, "Hyd AI 2025": {1: 905, 10: 772},
    "Hyd SMD 2025": {1: 743, 10: 538}, "Hyd QSSD 2025": {1: 757, 10: 463}, "Hyd SmartMob 2025": {1: 649, 9: 487}, "Hyd MedSAS 2025": {1: 714, 9: 498},
    "Hyd Energy 2025": {1: 629, 8: 521}, "Hyd Climate 2025": {1: 649, 8: 470}, "Hyd EWaste 2025": {1: 525, 8: 355},
    "Hyd MDI 2025": {1: 771, 6: 549}, "Hyd SustEng 2025": {1: 637, 6: 547}, "Hyd TechEnt 2025": {1: 658, 5: 600}, "Hyd ICPack 2025": {1: 629, 3: 613},
}
ROUNDS = {k: v for k, v in ROUNDS.items() if v}
# EWS round data (Hyderabad 2025 R1 and last EWS round; Jodhpur 2026)
ROUNDS_EWS = {"Hyd PE&PS 2025": {1: 712, 10: 578}, "Hyd S&C 2025": {1: 749, 6: 647}, "Hyd AI 2025": {1: 880, 6: 777},
              "Hyd SMD 2025": {1: 611, 1.0001: 611}, "Hyd QSSD 2025": {1: 603, 3: 573}, "Hyd MedSAS 2025": {1: 406, 4: 406},
              "Hyd SmartMob 2025": {1: 704, 7: 615}, "Hyd MDI 2025": {1: 575, 7: 431}, "Hyd SustEng 2025": {1: 578, 7: 358},
              "Hyd TechEnt 2025": {1: 596, 9: 483}, "Mandi PE&D 2026": {1: 495, 10: 433}, "Mandi VLSI 2026": {1: 684, 10: 568},
              "Dharwad PE&PS 2026": {1: 499, 10: 409}, "Goa EE 2026": {1: 633, 10: 491}, "Jodhpur Mat 2026": {1: 502, 10: 355}}
ROUNDS_EWS = {k: {r: c for r, c in v.items() if r == int(r)} for k, v in ROUNDS_EWS.items()}

# --- the ~40 key courses for the forecasts and portfolio ---
# key, system, inst, tier, cat, observations [(year, gen, ews)], note
KEY = [
 ("IITH VLSI", "COAP", "Hyderabad", "mid", "elec", [(2025, 736, 663), (2026, 808, None)]),
 ("IITH AI", "COAP", "Hyderabad", "mid", "ai", [(2025, 772, 777)]),
 ("IITH Smart Mobility", "COAP", "Hyderabad", "mid", "ev", [(2025, 487, 615)]),
 ("IITH PE&PS", "COAP", "Hyderabad", "mid", "core", [(2025, 602, 578), (2026, 580, 518)]),
 ("IITM EE2 (TA)", "COAP", "Madras", "top", "core", [(2026, 730, 622)]),
 ("IITM EE2 (no TA)", "COAP", "Madras", "top", "core", [(2026, 672, 549)]),
 ("IITM EE4 ESDI", "COAP", "Madras", "top", "elec", [(2026, 851, 742)]),
 ("IITM EE5 RF&Ph", "COAP", "Madras", "top", "elec", [(2026, 723, 686)]),
 ("IITM EE6 IC&S", "COAP", "Madras", "top", "elec", [(2026, 901, 844)]),
 ("IITM EE7 Control", "COAP", "Madras", "top", "core", [(2026, 718, 614)]),
 ("IITM ED1 EV", "COAP", "Madras", "top", "ev", [(2026, 751, 588)]),
 ("IITK Power", "COAP", "Kanpur", "top", "core", [(2025, 618, 555)]),          # R7, extended to R10 in b3 via decay curve
 ("IITK C&A", "COAP", "Kanpur", "top", "core", [(2025, 682, 596)]),
 ("IITD EES", "COAP", "Delhi", "top", "core", [(2025, 582, 504)]),
 ("IITD EEP", "COAP", "Delhi", "top", "core", [(2025, 614, 519)]),
 ("IITD EEA", "COAP", "Delhi", "top", "core", [(2025, 635, 543)]),
 ("IITG Power", "COAP", "Guwahati", "top", "core", [(2025, 559, 527)]),
 ("IITG SP&ML", "COAP", "Guwahati", "top", "comm", [(2025, 588, None)]),
 ("IITJ AI", "COAP", "Jodhpur", "mid", "ai", [(2026, 739, 751)]),
 ("IIT Palakkad SoC", "COAP", "Palakkad", "new", "elec", [(2026, 494, None)]),
 ("IIT Palakkad PE&PS", "COAP", "Palakkad", "new", "core", [(2026, 433, 411)]),
 ("IIT Dharwad VLSI", "COAP", "Dharwad", "new", "elec", [(2026, 534, 495)]),
 ("IIT Dharwad PE&PS", "COAP", "Dharwad", "new", "core", [(2026, 426, 409)]),
 ("IIT Mandi PE&D", "COAP", "Mandi", "mid", "core", [(2026, 461, 433)]),
 ("IIT Goa EE", "COAP", "Goa", "new", "core", [(2026, 499, 491)]),
 ("NIT Jalandhar VLSI", "CCMT", "Jalandhar", "old", "elec", [(2026, 540, 515)]),
 ("NIT Jalandhar AI", "CCMT", "Jalandhar", "old", "ai", [(2026, 552, 544)]),
 ("NIT Goa VLSI", "CCMT", "Goa", "new", "elec", [(2026, 483, 451)]),
 ("NIT Warangal PE&D", "CCMT", "Warangal", "top", "core", [(2026, 518, 484)]),
 ("NIT Warangal PS", "CCMT", "Warangal", "top", "core", [(2026, 449, 423)]),
 ("NIT Warangal SEG", "CCMT", "Warangal", "top", "core", [(2026, 400, 376)]),
 ("MNIT PE&D", "CCMT", "MNIT", "old", "core", [(2026, 419, 374)]),
 ("SVNIT PE&D", "CCMT", "SVNIT", "old", "core", [(2026, 406, 357)]),
 ("NIT Kurukshetra VLSI", "CCMT", "Kurukshetra", "old", "elec", [(2026, 623, 580)]),
 ("NIT Kurukshetra ESD", "CCMT", "Kurukshetra", "old", "elec", [(2026, 534, 520)]),
 ("NIT Rourkela VLSI", "CCMT", "Rourkela", "top", "elec", [(2026, 682, 645)]),
 ("NITK Power&Energy", "CCMT", "NITK", "top", "core", [(2026, 472, 449)]),
 ("IIIT-B ECE", "IIITB", "IIIT-B", "iiitb", "elec", [(2025, 522, None), (2026, 560, None)]),  # no category lists
]
key = pd.DataFrame(KEY, columns="key system inst tier cat obs".split())
NIT_R1 = {"NIT Jalandhar VLSI": (572, 552), "NIT Jalandhar AI": (586, 556), "NIT Goa VLSI": (516, 487), "NIT Warangal PE&D": (549, 503),
          "NIT Warangal PS": (469, 423), "NIT Warangal SEG": (434, 409), "MNIT PE&D": (445, 423), "SVNIT PE&D": (438, 390),
          "NIT Kurukshetra VLSI": (649, 613), "NIT Kurukshetra ESD": (556, 556), "NIT Rourkela VLSI": (702, 687), "NITK Power&Energy": (488, 449)}

def ews_marks_grid(): return list(range(40, 80, 5))
