"""Shared GATE EE tables (copied from the repo, read-only source):
Strategy/Careers/PSU_Guide_EE.md (Mq/Mt, score per AIR), Strategy/scripts/career/model.py (avg-year marks<->score),
Strategy/Placements/Placement_Tiers_Core_NonCore.md §7 (last-round cutoffs), guide §0b (cutoff drift N(+27, 50))."""
import datetime as dt
import numpy as np

EXAM_DATE = dt.date(2028, 2, 6)          # A: GATE 2028 EE paper, guide says 'about 5-13 Feb 2028'

# Score = 350 + 550 (M - Mq)/(Mt - Mq), capped at 1000. 2022 Mt estimated, 2023 derived (PSU guide).
MQMT = {2022: (30.7, 81.6), 2023: (25.0, 57.2), 2024: (25.7, 67.48), 2025: (25.0, 71.55), 2026: (27.7, 75.45)}

AIRS = np.array([10, 50, 100, 200, 300, 500, 1000, 2000, 5000])
SCORE_AT_AIR = {2022: [970, 872, 855, 819, 784, 755, 689, 611, 467], 2023: [959, 839, 782, 720, 690, 629, 549, 450, 342],
                2024: [962, 863, 800, 755, 709, 662, 591, 507, 400], 2025: [958, 871, 820, 767, 736, 688, 616, 535, 419],
                2026: [975, 853, 793, 735, 697, 666, 593, 528, 438]}
YEAR_W = {2022: .5, 2023: 1, 2024: 1, 2025: 1, 2026: 1}   # 2022 scores are estimates -> half weight (as model.py)

# Average-year marks <-> score (model.py, 5-year average); linear extension outside 500-900
_MK = np.array([39.5, 43, 47, 51, 55, 59, 63, 67, 71.5]); _SC = np.array([500, 550, 600, 650, 700, 750, 800, 850, 900])


def m2s(m):
    m = np.asarray(m, float); s = np.interp(m, _MK, _SC)
    s = np.where(m > 71.5, 900 + (m - 71.5) * 50 / 4.5, s); s = np.where(m < 39.5, 500 - (39.5 - m) * 50 / 3.5, s)
    return np.clip(s, 0, 1000)


def s2m(s):
    s = np.asarray(s, float); m = np.interp(s, _SC, _MK)
    m = np.where(s > 900, 71.5 + (s - 900) * 4.5 / 50, m); m = np.where(s < 500, 39.5 - (500 - s) * 3.5 / 50, m)
    return m


def raw_to_score(raw, year, mqmt=None):
    mq, mt = (mqmt or MQMT)[year]
    return float(np.clip(350 + 550 * (raw - mq) / (mt - mq), 0, 1000))


def score_to_air(score, year):
    """log-linear interpolation of AIR in the year's score table (extrapolated at both ends)."""
    s = np.asarray(SCORE_AT_AIR[year], float); la = np.log(AIRS)
    x = np.asarray(score, float)
    hi = la[0] + (x - s[0]) * (la[1] - la[0]) / (s[1] - s[0])        # above AIR-10 score
    lo = la[-1] + (x - s[-1]) * (la[-1] - la[-2]) / (s[-1] - s[-2])  # below AIR-5000 score
    mid = np.interp(-x, -s, la)
    out = np.where(x > s[0], hi, np.where(x < s[-1], lo, mid))
    return np.maximum(np.exp(out), 1)


def score_to_air_random_year(score, rng):
    yrs = np.array(list(YEAR_W)); p = np.array([YEAR_W[y] for y in yrs]); p = p / p.sum()
    y = rng.choice(yrs, np.size(score), p=p); score = np.broadcast_to(score, y.shape)
    out = np.empty(y.shape)
    for yy in yrs:
        k = y == yy; out[k] = score_to_air(score[k], yy)
    return out


# Last-round COAP cutoffs (score). (course, label, General, EWS or None). EWS candidate's effective cutoff = min(Gen, EWS).
COURSES = [("Madras EE4 Electronic Systems", "Great", 851, 742), ("Hyderabad VLSI", "Great", 808, 663),
           ("Hyderabad AI", "Great", 772, 777), ("Madras EE2 PS&PE (TA)", "Great", 730, 622),
           ("Madras EE7 Control & Opt", "Great", 718, 614), ("Kanpur Control & Automation", "Great", 682, 596),
           ("Kanpur Power Engg", "Great", 618, 555), ("Jodhpur AI", "Good", 739, 751), ("Delhi EEA", "Good", 635, 543),
           ("Delhi EES Power Systems", "Good", 582, 504), ("Guwahati Power Engg", "Good", 559, 527),
           ("Hyderabad Smart Mobility", "Good", 487, 615)]
DRIFT_MEAN, DRIFT_SD = 27, 50   # next year's cutoff shift, points (guide §0b)
# Label medians of last-round cutoffs (Placement_Tiers §7c): used by career_options.py as 'any seat of that label'
LABEL_CUT = {"Great": (727, 663), "Good": (601, 543)}
NIT_CUT = (500, 461)            # A: NIT core/VLSI mid-tier, General ~500, EWS ~39 points lower (guide §0b)


def seat_probs(score_draws, rng, ews=True):
    """P(score >= next-year cutoff) for each course; one common drift per draw (years move together)."""
    drift = rng.normal(DRIFT_MEAN, DRIFT_SD, np.size(score_draws))
    out = {}
    for name, _, g, e in COURSES:
        cut = min(g, e) if (ews and e is not None) else g
        out[name] = float(np.mean(score_draws >= cut + drift))
    return out


if __name__ == "__main__":
    assert abs(raw_to_score(67.48, 2024) - 900) < 1e-6 and abs(raw_to_score(25.7, 2024) - 350) < 1e-6
    assert abs(float(m2s(55)) - 700) < 1e-9 and abs(float(s2m(800)) - 63) < 1e-9
    assert abs(float(score_to_air(800, 2024)) - 100) < 1e-6 and float(score_to_air(990, 2024)) < 10
    assert abs(float(s2m(m2s(80))) - 80) < 1e-9 and abs(float(s2m(m2s(30))) - 30) < 1e-9
    print("gate_tables self-check OK")
