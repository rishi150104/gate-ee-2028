# GATE EE 2028: Master Guide and Strategy

Built on 2026-12-18 from **everything in this repo**, combined in one place:
- **The exam:** 1,653 EE PYQs (2007–2026), about 7,300 questions from the EC, IN, CE, ME and CH papers, and the marks → score → rank tables for 2022–2026.
- **IITs:** cutoffs for 147 courses, placement data for 45 IIT courses.
- **NITs and IIITs:** cutoffs for 106 NIT programmes, placements for 48 NIT programmes, 30 IIIT programmes.
- **Careers:** the PSU, government-exam, career and PhD files.
- **Your study system:** both study plans, the 5 study-method files, the subject files, the lecture folders and the git history.

**Statistical methods used** (all non-parametric or robust, because the samples are small):
- Tests for group differences and trends (Kruskal-Wallis, Mann-Whitney, Wilcoxon, Mann-Kendall with Sen slope, Pettitt change points), corrected for running many tests at once (Benjamini-Hochberg FDR).
- Bootstrap confidence intervals.
- Regressions: weighted least squares, OLS and logistic.
- Empirical-Bayes shrinkage of small placement batches.
- Back-tested forecasting: 10 methods compared on rolling 2-year-ahead forecasts.
- Measures of how similar papers are (Jensen-Shannon distance, PCA on log-ratios, Ward clustering) and how concentrated the marks are (Gini, entropy).
- Monte Carlo simulations of exam scores, admissions and 10-year earnings.

**Detailed files** (this guide summarises them and links each part to its evidence):
| Area | File |
|---|---|
| IIT admissions, study targets, combined insights | [Admissions/IIT_Admission_Strategy.md](Admissions/IIT_Admission_Strategy.md) |
| PYQ statistics | [PYQ_Analysis/PYQ_Advanced_Statistics.md](PYQ_Analysis/PYQ_Advanced_Statistics.md) |
| IIT data | [Placements/Placement_Tiers_Core_NonCore.md](Placements/Placement_Tiers_Core_NonCore.md) §5–7, [Admissions/Last_Round_Cutoffs_EE.md](Admissions/Last_Round_Cutoffs_EE.md) |
| NIT, IIIT, PSU and career data | `Admissions/NIT_*`, `Placements/NIT_*`, `Careers/PSU_Guide_EE.md`, `Careers/*` |
| Scripts | `ocr_text/scripts/pyq_stats.py`, `Strategy/scripts/iit_stats.py`, `Strategy/scripts/insights.py` |

> **"A:"** marks an assumption I had to make because the repo doesn't have the number. Every other figure comes from a file in the repo.

---

## Contents
- [0. The 15 decisions this guide makes for you](#0)
- [0b. Your profile applied: age 22, CGPA 8.05, General-EWS](#0b)
- [1. Where you stand today](#1)
- [2. The target: what score, rank and marks you need](#2)
- [3. The paper: what GATE EE asks, statistically](#3)
- [4. Subject and topic strategy](#4)
- [5. The study system: methods, logs, spacing, practice banks](#5)
- [6. The master schedule, Dec 2026 to Feb 2028](#6)
- [7. Exam-day strategy](#7)
- [8. Admissions: IITs (COAP)](#8)
- [9. Admissions: NITs, IIITs and GFTIs (CCMT)](#9)
- [10. One combined preference ladder](#10)
- [11. Careers: PSU, M.Tech, AI job, PhD, government exams](#11)
- [12. The decision tree after the result](#12)
- [13. Risks and contingency plans](#13)
- [14. Checkpoints and what to track](#14)
- [14b. Advanced analyses: official reports, A–D](#14b)
- [15. Corrections to older repo files](#15)
- [16. Data gaps and what to tell me](#16)

---

<a id="0"></a>
## 0. The 15 decisions this guide makes for you

| # | Decision | Why (short) | Section |
|---|---|---|---|
| 1 | **Target a GATE score of about 810–830 (AIR about 80–100), which is about 65 raw marks in an average year.** Prepare for an expected 73–75 | 65 opens 143 of 147 IIT courses and makes almost every PSU call likely. Planning for 74 makes 65 happen in about 94% of papers | 2 |
| 2 | **Measure yourself by solve rate**: the share of held-back PYQs you solve unaided and on time. Target ≥ 80% in practice | 0.75 on exam day means about AIR 36 and a 90% chance at Madras EE2 | 2.4 |
| 3 | **Don't trust raw marks across years; trust score, rank and percentile** | For the same AIR, raw marks vary 3.2× more across years than scores do | 2.1 |
| 4 | **Prioritise topics by their 10-year average weight, never by last year's paper** | Simple averages beat trend lines by 27% in back-tests, and topics show no year-to-year memory | 3 |
| 5 | **Master 14 topics first (52% of core marks); cover 29 topics to 80%** | Marks are concentrated, and that hasn't changed in 20 years | 4 |
| 6 | **Cut silly errors from about 7% to 3% of questions.** This is the cheapest way to gain marks | +3.9 marks, more than all of EMF or Digital | 5.4 |
| 7 | **Triage about 100 of the 634 videos** (Measurements, Digital, basics you already know, repeated examples) | At the real pace the course finishes in Dec 2027 to Feb 2028, against a Sep 2027 target | 1.2, 6 |
| 8 | **One mistake log, one spacing system, Anki for facts** | 5 logs and 6 spacing schedules exist; unified, they'll actually get done | 5 |
| 9 | **Hold back the GATE 2025, 2026 and 2027 EE papers** as full mocks for Dec 2027 – Jan 2028 | They're the only mocks that tell you your real standing | 5.6 |
| 10 | **Use the EC, IN and CE papers as an extra practice bank**: about 725 maths questions, about 1,350 S&S/Analog/Digital/Control/Circuits/Measurements questions, and about 800 unique GA questions | That's 3.7× EE's own maths bank | 5.5 |
| 11 | **In COAP, Retain & Wait; in CCMT, treat round 1 as nearly final** | COAP cutoffs fall about 129 points by the last round; CCMT only about 30 | 8, 9 |
| 12 | **Rank courses by expected salary, not by brand.** IIIT Bangalore ECE and NIT Jalandhar/Goa VLSI are above many IIT seats | Ranking by expected salary (section 10) | 10 |
| 13 | **Below about 44 marks, put NITs first; above 55, IITs decide everything** | IIT vs NIT head-to-head on expected salary | 9.4 |
| 14 | **Decide M.Tech vs job using your AI salary X.** Leave a job paying X ≥ about 14 LPA only for a Great IIT seat | Breakeven X, from 10-year earnings: PSU ~13 L, Great IIT ~14 L, Good ~7 L, NIT ~5.5 L | 11, 12 |
| 15 | **Check eligibility traps now**: degree name, 65% aggregate, age caps, CGPA ≥ 8 for PMRF | These can rule you out regardless of marks | 11.2 |

---

<a id="0b"></a>
## 0b. Your profile applied: age 22, CGPA 8.05, General-EWS (added 2026-12-18)

### What each fact changes
| Fact | Effect |
|---|---|
| **Age 22** | **Every PSU age cap is cleared**: GAIL and NPCIL 26, NTPC 27, POWERGRID 28, NHPC/NLC/ESE 30. They stay cleared for GATE 2028, 2029 and 2030 (the age is checked on each notice's cut-off date). EWS gets **no age relaxation** in central jobs, but you don't need any |
| **CGPA 8.05** | **PMRF: you meet ≥ 8.0 by a thin margin.** Check the current PMRF guideline, because one 2026 version may say 8.5, which you would miss.<br>**65% aggregate** (NTPC, GAIL, IOCL, Grid-India, DVC, IIIT-B): common conversions of 8.05 give about 68–80%, so you very likely clear it. **Get your university's official CGPA→% certificate now**, because IOCL doesn't round 64.99 up |
| **EWS** | You compete for **open seats first, then EWS seats**. So for every course your effective cutoff is **min(General, EWS)**. Courses where EWS closed *above* General (Smart Mobility 615 vs 487, Hyderabad AI 777 vs 772, Jodhpur AI 751 vs 739) cost you nothing: use the General figure |

### ⚠️ The EWS income limit and your AI job
- **The EWS limit is gross family income under ₹8 lakh a year, and "family" includes you.** Your own salary counts, plus your parents', siblings under 18, and any spouse or children.
- **The certificate used for 2028 admissions and PSU jobs is based on the previous financial year's income.** For example, a certificate issued after 1 Apr 2028 uses Apr 2027 – Mar 2028 income.
- **So an AI job paying about ₹8 L or more from Apr 2027 would very likely end your EWS eligibility for 2028.** That's the same year you'd use it, and the job alone would cross the line.
- **What EWS is worth:**

  | Where | EWS advantage |
  |---|---|
  | Top IITs | median 48 points below General, about 3–4 marks |
  | NITs | about 39 points |
  | PSUs | about 3–5 marks easier |

  In the band from 55 to 65 marks, that is about the difference between Kanpur and Madras.
- **Decision rule:** add the value of EWS to the decision tree (section 12) when you compare AI job offers. A job at X ≥ 8 L means planning with **General** cutoffs for 2028.
- **Verify the details with your tehsil or issuing authority before you rely on them:** which year's income counts, whether a certificate issued in 2027 is accepted, and how salary is counted. Each COAP, CCMT and PSU notice states which certificate it accepts. Usually it must be issued on or after 1 April of the admission year, or be valid on the application's closing date.

### Your EWS chances of a COAP offer (last round; random 2022–26 year, cutoff drift N(+27, 50); 40,000 runs)
| Course (EWS last cutoff) | 45 | 50 | 55 | **60** | **65** | 70 |
|---|---|---|---|---|---|---|
| Delhi EES (504) | 75% | 93% | 99% | 100% | 100% | 100% |
| Guwahati Power (527) | 64% | 87% | 97% | 100% | 100% | 100% |
| Delhi EEA (543) | 56% | 82% | 95% | 99% | 100% | 100% |
| Madras EE2 without TA (549) | 53% | 80% | 94% | 99% | 100% | 100% |
| Kanpur Power (555) | 50% | 77% | 93% | 99% | 100% | 100% |
| Kanpur C&A (596) | 32% | 60% | 83% | 96% | 99% | 100% |
| **Madras EE7 (614)** | 25% | 51% | 77% | **93%** | 99% | 100% |
| **Madras EE2 with TA (622)** | 22% | 47% | 74% | **91%** | 98% | 100% |
| **Hyderabad VLSI (663, 2025 figure)** | 12% | 31% | 56% | **79%** | **94%** | 99% |
| Madras EE5 RF & Photonics (686) | 7% | 24% | 46% | 71% | 89% | 98% |
| Madras EE4 (742) | 1% | 12% | 27% | 48% | 72% | 89% |
| Jodhpur AI (General figure 739 is lower) | – | – | – | about 50% | about 73% | about 90% |
| Hyderabad AI (General figure 772 is lower) | – | – | – | about 37% | about 60% | about 81% |
| Smart Mobility (General figure 487 is lower) | about 82% (45) | 96% | 100% | 100% | 100% | 100% |

**Caveat:** EWS lines are 1–3 seats, so EWS cutoffs are noisy. Hyderabad VLSI's 2026 EWS figure isn't in the repo; General jumped 736 → 808, so EWS may have risen too.

### Your targets as EWS
| Band | Raw marks | What it buys (EWS) |
|---|---|---|
| Floor | **50** | Delhi EES 93%, Guwahati Power 87%, Madras EE2 without TA 80%, Kanpur Power 77%, Smart Mobility 96% |
| **Target** | **60** | **Madras EE2/EE7 91–93%, Kanpur C&A 96%, Hyderabad VLSI about 79% (2025)** |
| Stretch | 65–70 | Hyderabad VLSI 94%, Madras EE5 89%, Madras EE4 72–89%, Hyderabad AI 60–81% |

- **Keep preparing for an expected 73–75** (section 2.5). The EWS advantage lowers the marks you need for each seat by about 5. If you lose EWS (see the income note above), you fall back on the General table (target 65).
- **NITs:** EWS round-1 gap is about 39 points. Goa VLSI .92/.99 and Jalandhar VLSI .70/.90 at 45/50 marks (section 9.4). **IIIT-B ECE gives no EWS advantage** (no category lists).
- **PSUs:** EWS cutoffs are about 3–5 marks easier. For example, POWERGRID 2023 was 44 marks for EWS against 48.33 for UR. At 60 marks, P(POWERGRID call) moves from about .4 (General) to about .7–.8 (EWS, rough).

---

<a id="1"></a>
## 1. Where you stand today (18 Dec 2026)

### 1.1 Profile
| Item | Value | Effect |
|---|---|---|
| Degree | B.E. Electrical Engineering (Electronics and Power), CCMT code **T483** | Opens EE + electronics + AI courses. **37 NIT programmes list T129/T131 but not T483**: write to them for equivalence (section 9.6) |
| Job | 9:00–6:30 | Realistic study ceiling ≈ 30 h/week |
| Career plan | AI-engineer job by **1 Apr 2027** | Shapes the whole Jan–May 2027 window and the M.Tech decision |
| Exam | GATE EE, early Feb 2028 | About 59 weeks left |
| Age / CGPA / category | **22 / 8.05 / General-EWS** | All PSU age caps cleared; PMRF ≥ 8.0 met narrowly; EWS lowers the marks needed for each seat by about 5. **The EWS income limit counts your own salary** (section 0b) |
| Current salary | Not in the repo | Needed for the decision tree (section 12) |

### 1.2 Progress (from git and `Lectures/`)
**Done:**
- **9 lecture folders, all complete:**
  - Circuits L12 (the only one with a transcript)
  - Engineering Maths L1–4 and L6–9, which are PDF-only and were all committed on 16 Dec
- **Topic guides:** Limits is done (9 Dec). Continuity is in progress: its PYQ file exists, the guide doesn't.

**Missing:**
- Engineering Maths L5 and Circuits L1–11 aren't in the repo.
- No `Mistake_Log.md` exists yet.

**Pace:**
- **Done so far:** about 9–21 videos of 634, so **613–625 remain**.
- **Plan target:** 16 videos a week (30 h, video course plan).
- **Observed since 10 Dec:** about 7 a week. Git records note processing, not viewing, so this is a weak signal.
- **Needed to finish by 15 Sep 2027:** 16.0–16.3 every single week, with zero slack.

**When the course finishes** (simulated with week-to-week variation and 6% lost weeks):

| Scenario | Finish date |
|---|---|
| Plan at 100% execution, no AI-switch dip | 20–27 Sep 2027 |
| 90% / 80% execution | 18–25 Oct / about 1 Dec 2027 |
| With the AI-switch dip (Jan–Mar 20 h, Apr–mid-May 24 h) | about 25 Oct 2027 to early Jan 2028 |
| Monte Carlo at 1.5 h per video: P10 / P50 / P90 | 29 Nov / mid-Dec / about 1 Jan 2028 |
| At 1.75 h per video ("each video at least 1.5 h") | median about 1 Feb 2028, so **never before the exam** |

**Conclusion:** missing the Sep 2027 finish is close to certain at the current setup. **The fix is triage (section 6.3), not more hours.** A 9:00–6:30 job doesn't leave room for a 35 h week.

### 1.3 The strategic tension to resolve now
You plan to **join an AI job in April 2027** and **possibly leave it for an M.Tech in July 2028**, after about 15 months.

The 10-year earnings comparison (section 11.3) says a 2-year M.Tech beats staying in an AI job paying X only when:

| Course you'd join | Worth leaving only if X is below |
|---|---|
| Great IIT course | about 14 LPA |
| Good IIT course | about 7 LPA |
| NIT | about 5.5 LPA |

**So GATE is a high-value option, but whether you take it depends on X.** Keep preparing (a PSU at about 159 L of 10-year earnings is also strong), and make the final call with the decision tree in section 12.

---

<a id="2"></a>
## 2. The target: what score, rank and marks you need

### 2.1 Score is the stable unit; raw marks aren't
| AIR | Raw marks: mean (sd) over 2022–26 | Score: mean (sd) |
|---|---|---|
| 10 | 75.9 (10.4) | 965 (7) |
| 50 | 67.7 (9.5) | 860 (14) |
| **100** | **63.9 (10.1)** | **810 (29)** |
| 200 | 59.9 (10.1) | 759 (38) |
| 300 | 57.0 (9.7) | 723 (38) |
| 500 | 53.5 (9.8) | 680 (47) |
| 1,000 | 47.8 (9.2) | 608 (52) |
| 2,000 | 41.5 (8.7) | 526 (58) |

- **Raw marks for a given AIR vary 3.2× more across years than scores do** (median spread 17% vs 5%). AIR 100 needed 50.3 marks in 2023 (a hard paper, topper 66) and 78.1 in 2022 (topper 92.67).
- **A hard paper isn't a risk to you if you're well prepared.** Everyone scores less, and the score formula rescales by the top 0.1%. Only your **rank** matters.

### 2.2 What a mark is worth
| Measure | Value |
|---|---|
| Score points per raw mark | about 13 on average (10.8 in easy 2022, 17.1 in hard 2023) |
| Ranks gained per mark | about 14–18% fewer people ahead. Per mark: AIR 100–200 ≈ 25 ranks, AIR 300–500 ≈ 57, AIR 1,000–2,000 ≈ 159 |
| IIT courses opened per mark | 3–4 per mark up to 60; about 0–1 above 65 (of 147) |
| Salary per mark (via better course choice) | about +2.2% median (~₹32k a year at 15 LPA); 10 marks ≈ +24% |
| PSU calls | 55 → 65 marks raises P(POWERGRID call) from about 0.12 to 0.79 |
| General Aptitude | 15 marks ≈ 193 score points. Going from 11/15 to 14/15 moves a 700 score from AIR about 395 to about 252 |

### 2.3 Target bands
| Band | Raw (average year) | Score | AIR | What it opens |
|---|---|---|---|---|
| Floor | 55 | ~700 | ~395 | Smart Mobility, Guwahati Power, Delhi EES, IIIT-B ECE (92%), any PSU call (85%) |
| **Target** | **65** | **~825** | **~80–100** | Madras EE2/EE7 (about 76–80%), Kanpur, all PSU calls, 143 of 147 IIT courses |
| Stretch | 70–72 | ~880 | ~35 | Hyderabad VLSI/AI, Madras EE4, round-1 Great seats (about 72 marks per PSU guide) |

> **Why "Great needs 72" and "Great at 57–65" are both true.** Round-1 cutoffs for top-IIT VLSI/AI are about 850 (about 72 marks). The **last-round** median for Great courses is about 727 (about 57 marks). With 65 you'll usually get a Great seat by waiting; with 72 you get it in round 1.

### 2.4 From solve rate to seat (end-to-end simulation)

Each run simulates one exam on a randomly chosen real paper, with paper difficulty taken from a random year and next year's cutoffs shifted by a random N(+27, 50) points.

| Solve rate | Mean score | AIR, median (p10–p90) | Smart Mob. 487 | Kanpur Power 618 | Kanpur C&A 682 | **Madras EE2 730** | **Hyd AI 772** | **Hyd VLSI 808** | Madras EE4 851 |
|---|---|---|---|---|---|---|---|---|---|
| 0.60 | 701 | 380 (108–1,132) | 97% | 72% | 48% | 29% | 15% | 8% | 3% |
| 0.65 | 761 | 193 (45–630) | 99% | 88% | 72% | 53% | 36% | 22% | 11% |
| 0.70 | 819 | 85 (19–340) | 100% | 96% | 88% | 75% | 60% | 44% | 28% |
| **0.75** | 876 | 36 (10–167) | 100% | 99% | 96% | **90%** | **80%** | 69% | 50% |
| 0.80 | 927 | 15 (10–71) | 100% | 100% | 99% | 97% | 93% | 87% | 74% |

**Rule:** exam-day solve rate is usually 5–10 points below practice. **Practise at 0.80 or above to land at 0.75.** The model also ignores time pressure, so treat these chances as upper bounds.

### 2.5 The marks budget (expected about 80, about 74 after silly errors)
| Subject | 2028 forecast | Solve target | Expected marks |
|---|---|---|---|
| General Aptitude | 15 | 90% | 13.5 |
| Maths | 13.6 | 90% | 12.2 |
| Machines | 10.4 | 80% | 8.3 |
| S&S | 10.3 | 80% | 8.2 |
| Power Systems | 9.0 | 85% | 7.6 |
| Power Electronics | 9.4 | 80% | 7.5 |
| Circuits | 8.4 | 80% | 6.7 |
| Analog | 7.0 | 75% | 5.3 |
| Control | 6.0 | 80% | 4.8 |
| EMF | 4.6 | 75% | 3.5 |
| Digital | 2.6 | 60% | 1.6 |
| Measurements | 1.9 | 60% | 1.1 |
| **Total** | **100** | | **≈ 80.3 → ≈ 74 after about 7% silly errors** |

---

<a id="3"></a>
## 3. The paper: what GATE EE asks, statistically

### 3.1 Nine facts about the paper
1. **Simple long-run averages predict best.**
   - Two-year-ahead back-test over 2016–26: a weighted recent average (EWMA, α = 0.2) has an average error of 1.73 marks per subject; the 10-year mean 1.77; last year's value 1.97; a straight-line trend **2.21 (worst)**.
   - At topic level, the 10-year mean wins (0.997).
2. **Topic weight has no year-to-year memory.**
   - Next-year deviation regressed on this year's: slope −0.01 (p = 0.82). Subjects show mild persistence, +0.17.
   - **What GATE 2027 asks tells you almost nothing about 2028.**
3. **"Not asked for 2 years, so it's due" is false.** Adding *asked 2 or 3 years ago* to a long-run-frequency model made predictions slightly worse (Brier score 0.190 vs 0.186).
4. **Only three subject trends hold up after FDR correction:**
   - EMF up: +2.1 marks per decade, change point about 2020.
   - Digital down: −1.6, change point about 2016.
   - Maths up: +1.8 (borderline, q = 0.075).

   No topic-level trend survives FDR.
5. **Concentration is stable:**
   - About 34 of 55 topics are asked each year.
   - **14 topics give 50% of core marks; 29 give 80%; 37 give 90%.**
   - No trend in the Gini coefficient or entropy (p > 0.6).
6. **Trade-off pairs** (correlation beyond what the fixed 85-mark total explains):
   - Analog vs Maths: −0.66 (p = 0.004)
   - EMF vs Measurements: −0.64 (p = 0.006)
   - Digital vs Power Electronics: −0.53 (p = 0.03)
7. **The paper's main long-term shift is EMF up and Measurements/Digital down.** This one pattern explains 57% of the change in subject mix.
8. **2026 was unusual.** It had the second-largest change from the previous year in 16 years, and is closest to 2016. Don't extrapolate its Circuits 12, Maths 16, S&S 6 or Analog 4.
9. **Hard years** (low toppers' average) **had more numerical-answer questions (ρ = −0.70) and more S&S (−0.67)**, and fewer Machines marks (+0.60 with easiness). That's from 5 years only, so it's a hint, not a fact.

### 3.2 Forecast for 2028 (bias-corrected EWMA, 80% interval)

| Subject | Forecast | 80% interval |
|---|---|---|
| Maths | 13.6 | 11.4–15.6 |
| Machines | 10.4 | 6.2–13.2 |
| S&S | 10.3 | 7.8–12.2 |
| Power Electronics | 9.4 | 6.9–11.6 |
| Power Systems | 9.0 | 7.5–10.1 |
| Circuits | 8.4 | 5.7–10.9 |
| Analog | 7.0 | 4.5–11.7 |
| Control | 6.0 | 5.0–8.3 |
| EMF | 4.6 | 3.3–6.8 |
| Digital | 2.6 | 1.7–3.6 |
| Measurements | 1.9 | 0.3–3.3 |
| General Aptitude | 15 (fixed) | — |

**How much each subject swings** (coefficient of variation, 2016–26):
- Most stable: Power Systems 0.12, Maths 0.15.
- Most volatile: Analog 0.41 (range 4–14) and Measurements 0.46.

### 3.3 Question format
| Subject | NAT share (2016–26) | What it means |
|---|---|---|
| Power Electronics 65%, Circuits 61%, Machines 58% | Mostly numerical | Calculation accuracy matters; no options to check against |
| S&S 25%, Control 32%, Digital 32% | Mostly MCQ/MSQ | Elimination, property checks and limiting cases |

**By topic:**
- **Mostly 2-mark questions** (1.73–1.88 marks each): three-phase, DC machines, DC-DC converters, transformers, transients, op-amps. Learning one method here pays 2 marks.
- **Almost all multiple-choice** (11–25% NAT): Routh/root locus, time response, op-amps, K-map, LTI basics.
- **Almost all numerical**: DC-DC converters 79%, AC steady state 72%, inverters 71%.

---

<a id="4"></a>
## 4. Subject and topic strategy

### 4.1 Topic tiers (55 topics, ranked by 2016–26 average)
| Tier | Share of core | Topics | Depth |
|---|---|---|---|
| **T1** | 52% (about 44 marks) | S&S LTI basics (includes most Fourier/Laplace/Z questions) · Calculus · Linear Algebra · BJT/MOSFET · Transformers · Induction · Synchronous · DC-DC · Electrostatics · Network Theorems · Transients · Per-unit/Y-bus/Load flow · Faults · Block diagram/SFG/TF | **90% solve.** All EE PYQs, then EC/IN from 2014 onward |
| **T2** | next 29% | Boolean/K-map · Sequential · Inverters · Rectifiers · Power Devices · DC machines · AC steady state · Probability · Complex Variables · Differential Equations · Transmission Lines · Stability/Economic Dispatch · Fourier · Diodes · Op-Amps | **75–80% solve.** All EE PYQs since 2010 |
| **T3** | next 13% | Routh/Root locus · Frequency response · State space · Time response · Three-phase · Two-port · Instruments · Vector calculus · Magnetostatics · Amplifiers/Oscillators · Protection | **About 65% solve.** EE PYQs since 2014 |
| **T4** | last 6% | Number systems/ADC · Compensators · Errors/CRO · Bridges · Power & energy measurement · CT/PT · Special machines · Coupled circuits · Maxwell's equations · Drives · Numerical methods · Sampling · Combinational | **One formula page each + 5 years of PYQs.** Cut first |

> Don't drop Laplace or Z-transform: most of their questions sit inside "LTI basics" (T1) and Control.

### 4.2 Top 40 microtopics (about 40 expected marks; with GA, about 55 of 100 marks come from this list)
| # | Microtopic | Expected marks | | # | Microtopic | Expected marks |
|---|---|---|---|---|---|---|
| 1 | LTI properties (S&S) | 2.92 | | 21 | Op-amp inverting/non-inverting/summing | 0.88 |
| 2 | Switching at t = 0 (RL/RC) | 1.51 | | 22 | Contour integrals & residues | 0.88 |
| 3 | Induction motor starting/speed/braking | 1.48 | | 23 | Buck converter / chopper | 0.87 |
| 4 | Transfer function, poles & zeros | 1.46 | | 24 | Random variables: mean, variance | 0.86 |
| 5 | Determinant, inverse, special matrices | 1.28 | | 25 | ODE initial-value problems | 0.85 |
| 6 | Definite integrals, area & volume | 1.25 | | 26 | Thevenin / Norton | 0.84 |
| 7 | Figure-based circuit solving | 1.23 | | 27 | Fourier / frequency response | 0.81 |
| 8 | Capacitance, dielectrics, boundary conditions | 1.22 | | 28 | Y-bus / Z-bus formation | 0.79 |
| 9 | DC machine speed & torque | 1.21 | | 29 | PWM & modulation index | 0.77 |
| 10 | Eigenvalues, Cayley-Hamilton | 1.20 | | 30 | Second-order specs | 0.75 |
| 11 | CCM/DCM boundary & ripple | 1.18 | | 31 | Maxima & minima | 0.74 |
| 12 | K-map minimisation | 1.09 | | 32 | Autotransformer, parallel operation | 0.72 |
| 13 | Excitation, V-curves, power factor | 1.07 | | 33 | Transformer construction & windings | 0.72 |
| 14 | Transformer equivalent circuit, OC/SC tests | 1.06 | | 34 | Routh-Hurwitz, range of K | 0.71 |
| 15 | Economic dispatch | 1.04 | | 35 | Distributions | 0.71 |
| 16 | AC power & power factor | 1.02 | | 36 | Boolean expressions | 0.69 |
| 17 | Diode models | 0.94 | | 37 | Meter readings for non-sinusoidal waves | 0.66 |
| 18 | Gauss's law, E-field | 0.91 | | 38 | SCR triggering, ratings, snubbers | 0.66 |
| 19 | Small-signal (gm, hybrid-π) | 0.90 | | 39 | Filters | 0.66 |
| 20 | Load flow (GS/NR) | 0.90 | | 40 | Line performance | 0.65 |

**Asked in every one of 2024, 2025 and 2026:** LTI properties, induction starting/speed, figure-based circuits, eigenvalues, CCM/DCM, K-map, economic dispatch.

**Not asked since 2015** (deprioritise unless the 2028 syllabus says otherwise): controllability/observability, PMMC/MI torque theory, general bridges, HVDC, multiplexers, clippers/clampers, 3-phase controlled rectifiers, number systems, non-ideal op-amps, inverse Z with ROC, oscillators, exact ODEs, cycloconverters, special machines.

**Microtopics declining significantly** (Poisson regression on yearly counts): 8085 (p = 0.007), CRO/Lissajous (p = 0.035), SIL/Ferranti/travelling waves (p = 0.04), reactive compensation (p = 0.036), single-phase rectifiers (p = 0.049).

### 4.3 What each subject plays to win
| Subject | Role | Strategy |
|---|---|---|
| **General Aptitude** | Fixed 15; best rank per hour | Work through the 526 unique GA PYQs from 2016 onward (all papers), about 35 a week. Practise verbal on 1-mark slots (36% of 1-mark GA is verbal) |
| **Maths** | 13.6 and rising; most stable; skipping costs −10.5 | **Next topic guides by marks:** Linear Algebra (3.0) → definite integrals + maxima/minima → Probability (1.9) → Complex/residues → ODE initial-value problems → Vector calculus. Limits + continuity + differentiability are only about 0.4 marks a paper, so finish continuity lightly |
| **Machines** | 10.4; skipping costs −8.5; mostly 2-mark NATs | Transformers, induction and synchronous are T1 (asked 11/11 years). Full numerical practice on the calculator |
| **S&S** | 10.3; second-best marks per hour; mostly MCQ | LTI properties is the #1 microtopic. Use the EC/IN banks (339 extra questions) |
| **Power Systems** | Most stable (7–10 every year) | Bank it early: per-unit, Y-bus, load flow, faults, economic dispatch |
| **Power Electronics** | 9.4; 65% NAT | DC-DC (asked every year), then rectifiers and inverters |
| **Circuits** | 8.4; feeds Machines, PS and Control | Your Circuits file is high quality. **The 85–95% targets there exceed the 78% need**, so don't over-invest |
| **Analog** | The swing subject (4–14) | Bring BJT/MOSFET to T1 depth (one year had 10 marks) |
| **Control** | 6.0; overlaps S&S | Transfer function / block diagram, second-order specs, Routh |
| **EMF** | Rising; cheap to learn | Electrostatics and capacitance; pair with vector calculus |
| **Digital, Measurements** | Lowest marks per hour (4.0 and 3.7 per 100 h) | T1/T2 topics only (K-map, flip-flops, meter readings); 2x video speed |

---

<a id="5"></a>
## 5. The study system

### 5.1 What works (learning research vs your files)
| Method in your files | Evidence | Verdict |
|---|---|---|
| ✗ redo with the book closed; blank-page recall; PYQs as tests | Retrieval practice, high utility (Dunlosky 2013) | **Keep: this is the engine** |
| Solve before the tutor does | Pretesting | Keep, with a 2/4-minute limit |
| Monthly mixed test; contrast pairs | Interleaving; strong for telling methods apart | **Raise the dose** (weekly 10-question set) |
| Revisit subjects at 1/3/6 months | Optimal gap is about 10–20% of the time to the exam | Keep: the best-founded schedule in the repo |
| Anki for formulas and transform pairs | Spaced retrieval | Keep, 15 min a day |
| Faded worked examples; self-explanation | Moderate | Keep for new patterns |
| Error-type classification | Strong when acted on | Keep, unified (5.2) |
| Sleep | Strong | Keep (no new material in the last 3 days) |
| Memory palace, keyword mnemonics, imagery | Low utility for problem-solving | Limit to 3–4 dry lists |
| Re-reading the AI-generated long or short notes | Gives a false sense of knowing | **Use short notes only as the answer key for blank-page recall** |
| Day-level 1/3/7/21/60-day reviews for every topic | Sound in principle, but costs 3–5 h a week the plan doesn't have | Replace with 5.3 |
| ✗ item retires after 2 correct answers | Below the ~3 spaced recalls that research supports | **Retire after 3 timed, spaced correct recalls** |
| 5-minute limit on in-video questions | Longer than the exam's 1.5–3 min; adds 30–40 min per video | **2 min (1-mark) / 4 min (2-mark); cap pauses at 25 min per video** |

### 5.2 One mistake log
Create `Strategy/Study_Methods/Mistake_Log.md` with the columns:

`date | subject | topic | source (video/PYQ/paper) | cause | fix | due | recalls ✓✓✓`

**Causes:** Concept · Formula · **Silly-calc** · Misread · Slow · Bad-guess. These six cover all five logs currently in the repo.

### 5.3 One spacing system
| Material | Schedule |
|---|---|
| Facts (formulas, transform pairs, number bank) | **Anki, 15 min a day** (commute or 06:45) |
| Problems | In-video attempt → **Sunday redo** (2–8 days later) → **weekly 10-question mixed set** → **monthly 60-min mixed test** → subject revision at **1/3/6 months** → final rounds |

Delete the other 5 schedules in the repo.

### 5.4 The silly-error programme (+3.9 marks)
1. On every numerical question, run the 8-point Circuits check (`Electric_circuits_notes.md` §17.7): signs, rms vs peak, 0⁺ vs 0⁻, units, and so on.
2. **Estimate, then calculate, then do a 10-second sense check.**
3. Anything with more than 2 operations goes on paper or the calculator. Use mental maths only for recall (eˣ values, Ns, dB) and for estimates. This overrides the speed-maths file's "70% in your head" goal.
4. Log every slip as *Silly-calc*. **Targets:** under 7% of attempted marks by Aug 2027, under 5% by Oct, under 4% by Dec, **under 3% by Jan 2028**.

### 5.5 Extra practice bank from the other GATE papers
**Maths** (estimated real counts):

| Topic | EE's own | Extra (EC + IN + CE + ME + CH) | Order to use | Target total |
|---|---|---|---|---|
| Calculus | 58 | 129 | EE → IN → EC → CE 2016+ | ~150 |
| Linear Algebra | 49 | 130 | EE → IN → EC | ~120 |
| Probability & Stats | 31 | 187 | EE → IN → CE → EC (skip channel questions) | ~150 |
| Differential Equations | 21 | 113 | EE → EC → CE (largest bank) | ~90 |
| Complex Variables | 18 | 53 | EE → IN (highest share) → EC | ~55 |
| Vector Calculus | 13 | 58 | EE → EC → CE; pair with EMF | ~50 |
| Numerical Methods | 8 | 42 | EE + ~15 from CE, then stop | ~25 |

- IN's maths mix is the closest to EE's (cosine 0.956). EC, IN and CE are statistically interchangeable as maths sources.
- **EE leans more on Linear Algebra (26%) than any other paper.**

**Core subjects** (extra EC + IN questions):

| Subject | Extra questions | From 2016 on | Notes |
|---|---|---|---|
| Signals | 339 | 166 | |
| Analog | 302 | 156 | Skip EC device physics |
| Digital | 212 | 107 | Drop 8085 |
| Control | 194 | 92 | |
| Circuits | 145+ | 73 | Many more hidden in figures; use the PDFs |
| Measurements | 107 | 62 | Almost all from IN |
| EMF | 46 | 25 | |
| Machines, PS, PE | almost none | — | Use EE PYQs only |

**General Aptitude:** 797 unique questions (1,200 marks), 526 of them from 2016 on.

**Order for every topic:** EE PYQs (all years) → EC/IN from 2014 (same NAT/MSQ format) → EC/IN 2007–13 → CE.

### 5.6 Hold-back rule
**Never use the GATE EE 2025, 2026 or 2027 papers topic by topic.** The 2027 paper and answer key come out around Feb–Mar 2027. Keep them as calibrated full mocks for Dec 2027 – Jan 2028. Use the 2022–24 questions for monthly tests.

**Calibrating mocks:** take each held-back paper in exam conditions, then convert your marks to AIR with that year's table (`Careers/PSU_Guide_EE.md`). Commercial test series usually score lower, because their takers are stronger.

---

<a id="6"></a>
## 6. The master schedule (21 Dec 2026 → exam, about 5–13 Feb 2028)

> **Pace in hours (955 h course):** [Plans/Video_Course_Plan.md](Plans/Video_Course_Plan.md), sections 1, 2 and 7: the course ends 26 Sep 2027, with dated revisions for every subject. Where dates or video counts differ from this guide, follow that file.

### 6.1 Phases (90% execution assumed)
| Phase | Dates | GATE h/week | Videos/week | Content | Practice | Mocks |
|---|---|---|---|---|---|---|
| **P1 Foundation sprint** | 21 Dec–10 Jan | 26–28 | 13–15 | Finish the Circuits videos + Maths calculus. All 161 Circuits PYQs. Start Anki + the one log | Circuits test 10 Jan ≥ 78% | – |
| **P2 AI-switch window** | 11 Jan–28 Mar | 15–18 (12–15 during a 6-week AI-prep sprint, 11 Jan–21 Feb) | 7–9 | **Linear Algebra + Probability/Statistics** (they double as ML interview prep), GA via PYQs, then start S&S | Circuits revision 1 (Feb); monthly tests continue | – |
| Buffer 1 | about 22–28 Mar (Holi) | – | – | Catch-up | – | – |
| **P3 Onboarding** | 29 Mar–9 May | 20–22 | 10–11 | S&S, complex variables + ODEs | Circuits revision 2, Maths revision 1 | – |
| **P4 Core build** | 10 May–26 Sep | 28–30 | 14–15 | Control → Machines → Power Systems → Analog → Power Electronics | Revisions 1/2/3 in the Sunday slot. **Register for GATE (and ESE if chosen) the first week the window opens (about late Aug)** | 1 sectional a month |
| Buffer 2 | mid-Aug, 1 week | – | – | Catch-up | – | – |
| **P5 Finish + round 1** | 27 Sep–31 Oct | 30 | 9 | EMF, then Digital + Measurements at 2x; remaining maths | Round 1 starts with high-weight subjects | 1 full mock |
| **P6 Revision round 1** | 1 Nov–5 Dec | 30 | 0 | Sheets, ✗ log, remaining PYQs, EC/IN overflow | Silly-error drill | 1 a week |
| **P7 Revision round 2** | 6 Dec–2 Jan | 30 | 0 | Sheets + ✗ log | – | 2 a week (incl. GATE 2025) |
| **P8 Sprint** | 3 Jan–exam (leave from about 17 Jan) | 30 → 50 | 0 | Fix what each mock shows; nothing new after 15 Jan | Last 3 days: formula sheet, log, sleep | Every 2 days (incl. GATE 2026, 2027) |

Totals: about 1,040 GATE hours to 31 Oct, about 420 from Nov to the exam, and about 26–30 full mocks.

**AI switch:**
- With a 60-day notice period (A:), joining on 1 Apr means resigning by about 30 Jan, so interviews fall in Dec–Jan.
- **A 6-week AI-prep sprint with GATE at maintenance level** beats 12 weeks of half-and-half.

### 6.2 Weekly template (P4, about 30 h, 15 videos)
| Day | Slot | Work |
|---|---|---|
| Mon, Tue, Thu | 20:00–23:00 | 2 videos (2/4-min attempts, ✗ into the log) |
| Wed | 20:00–23:00 | 1 video + topic PYQs (45–60 min; held-back years excluded) |
| Fri | 20:00–22:30 | 1–2 lighter videos (2x on known parts) |
| Mon–Fri | 06:45–07:15 or commute | Anki 15 min + one-page sheet. GA 10 questions on Mon/Wed/Fri |
| Sat | 7.5 h | 4 hard videos + 1.5 h PYQs on finished topics |
| Sun | 7 h | • 2 videos<br>• ✗ redo 1.5 h<br>• Old-subject revision 1 h (rotating 1/3/6-month subject)<br>• 10-question mixed set 30 min<br>• Weekly review of pace and silly-error count 15 min<br>• Buffer 30 min |

On the last Sunday of each month, the 60-min mixed test (plus 30 min of review) replaces the 2 Sunday videos.

### 6.3 Triage: about 100 videos to skim or skip (about 16%)
| Cut first | Never cut |
|---|---|
| • Measurements (1.9 marks), Digital (2.6)<br>• Low-yield EMF<br>• Course basics you already know (sets, function graphs)<br>• Repeated worked examples<br>• GA videos (learn GA from PYQs instead) | Maths (13.6), Machines, S&S, Power Electronics, Power Systems |

**When to triage:** if you're under target for 3 weeks in a row, cut from this list. Never take the time from revision or mocks.

### 6.4 Conflicts in the existing plans: resolved
| Conflict | Resolution |
|---|---|
| 35 h (study plan) vs 30 h (video plan) vs "40–50 h" (score-boosters file) | **30 h is the ceiling**; 15–22 h in the AI-switch months |
| Syllabus done 14 Aug vs mid-Sep | **31 Oct, with triage** |
| Phase 0 (NCERT, Nov) | Already passed; the course covers it |
| Six spacing schedules, five logs, five "done" rules | 5.2–5.3; "done" = held-back solve rate at the tier target |
| No GA slot in the video plan | GA 10 questions × 3 days + Sunday |
| 5-min / 3-min / 2-min / 1.5-min question limits | **2 min (1-mark) / 4 min (2-mark)** in practice; exam passes in section 7 |
| "Eliminate 2 before guessing" (score boosters) | **Eliminate at least 1** (+0.11 per mark) |
| Leave in Jan 2028 | A new employer may refuse leave 9 months in. Plan B is in section 13 |

---

<a id="7"></a>
## 7. Exam-day strategy

1. **Three passes: 90 / 60 / 30 minutes.** GA first (about 20 min for 15 marks).
   - Pass 1: everything solvable in ≤ 2 min (1-mark) or ≤ 4 min (2-mark).
   - Pass 2: the longer 2-markers.
   - Pass 3: elimination guesses and checking NATs.
2. **Guessing:**

   | Question type | Rule |
   |---|---|
   | NAT, MSQ | **Always answer** (no negative marking) |
   | MCQ, 1 option ruled out | Guess: +0.11 per mark at stake |
   | MCQ, 2 options ruled out | Guess: +0.33 per mark |
   | MCQ, nothing ruled out | Skip: exactly 0 expected |

3. **NAT-heavy topics** (DC-DC, AC steady state, inverters, Machines): do one sense check before submitting. A slip there costs the full mark.
4. **MCQ-heavy topics** (LTI, Routh, time response, K-map): try limiting cases and plug-in values before working the full solution.
5. Use only the **virtual calculator**, in every timed practice set from now on.
6. **That night:** score yourself against the answer key and estimate your score with the formula and last year's toppers' average. Then choose your band (section 12).

---

<a id="8"></a>
## 8. Admissions: IITs (COAP)

Full detail is in [Admissions/IIT_Admission_Strategy.md](Admissions/IIT_Admission_Strategy.md). Key points:

1. **What drives cutoffs:**
   - Tier and subject explain 54% of cutoff variation. Mid-tier IITs need 115 points less than top-tier, new IITs 196 less; AI courses need 138 more than core EE, electronics 94 more.
   - **The cutoff predicts salary (+18% per 100 points); once it's known, tier and subject add nothing.**
2. **Expected salary**:
   - Top: Hyderabad VLSI 25.1, Hyderabad AI 19.6, Smart Mobility 17.0, Jodhpur AI 12.4, Guwahati Power 10.2, Guwahati SP&ML 10.0.
   - **Avoid:** Madras MA1/AM2/MM2, Guwahati Data Science and Hyderabad S&C (pay 25–42% less than their cutoff suggests), and the volatile Madras PH1 and Delhi JOP.
3. **Round 1 → last round:** a mean drop of 129 points (about 10 marks).

   | Course group | Mean drop |
   |---|---|
   | Hyderabad (biggest of any IIT) | 163 |
   | AI and electronics courses | 73–78 (about 6 marks) |
   | Materials, biomedical, EV courses | 160–184 |

4. **EWS:** a median of 37 points below General overall (48 at top IITs, 24 at mid-tier). But 18% of courses closed with EWS at or above General: one- or two-seat lines that fill early, so **accept those offers immediately**.
5. **Madras without TA** costs 4.6–13 marks less than with TA, and about ₹3 L of stipend. Worth it if the alternative is a Decent course.
6. **Rank needed:**

   | Course | AIR needed |
   |---|---|
   | Madras EE6 | ~27 |
   | Madras EE4 | ~56 |
   | Hyderabad VLSI (2026) | ~110 |
   | Hyderabad AI | ~168 |
   | Madras EE2 | ~278 |
   | Kanpur Control & Automation | ~488 |
   | Kanpur Power | ~905 |
   | Guwahati Power | ~1,500 |
   | Smart Mobility | ~2,750 |

---

<a id="9"></a>
## 9. Admissions: NITs, IIITs and GFTIs (CCMT)

Data: 106 NIT programmes from 26 NITs open to T483 (CCMT 2026), placements for 48 programmes, 30 IIIT programmes.

### 9.1 How CCMT differs from COAP
| Measure | CCMT (NITs) | COAP (IITs) |
|---|---|---|
| Round 1 → last regular round drop | **mean 30 points (95% CI 27–34), about 2.5 marks** | 129 |
| Which courses fall most | AI 43, electronics 37, core 23; the drop grows with the round-1 cutoff (ρ = 0.45) | High-demand courses fall least |
| Programmes that didn't fall at all | 16 of 106, all with round-1 ≤ 388 (they have vacancies; special and spot rounds) | – |
| EWS gap | median 39 (round 1), very reliable (p ≈ 10⁻¹⁵); 20% of programmes offer no EWS seat | 37 overall |

### 9.2 What sets NIT cutoffs and salaries
- **Tier and type explain 78% of round-1 cutoffs.** Top-5 NITs median 549; older NITs 422 (−92); new NITs 413 (−134). AI +172 and electronics +147 vs core.
- **EE-only seats don't lower NIT core cutoffs** (404 vs 398, p = 0.34).
- **Cutoff → salary is steeper at NITs:** +40% per 100 points (95% CI 25–58%), vs +18% at IITs.
- **Electronics/AI pay about double core at NITs:** median 17.8 vs 9.0 LPA (p = 0.0007).
- **A top-5 NIT buys placement probability, not pay:** 87% placed vs 62% at older NITs, with no significant salary difference.
- **NITs place about 14 points fewer than IITs** (corrected rate mean 0.54 vs 0.68).
- **Placement rates fell last year:** 13 of 18 course series, 69% → 53% (p = 0.05). Rourkela EE fell 50/68 → 29/76; Calicut PS 17/20 → 3/8.
- **Highest packages are a median 1.69× the median**, up to 3.2× (Warangal PS 25 vs 8). Averages run about 7% above medians.

### 9.3 Value picks and the avoid list
| Value pick | Last cutoff (Gen) | Expected LPA | Why |
|---|---|---|---|
| **IIIT Bangalore ECE** | 560 (522 lowest in 2025) | **19.6** | 169/180 placed, ECE median 21.2. No category lists, so EWS gives no advantage. Needs 65% in the degree |
| **NIT Jalandhar VLSI** | 540 | 15.3 | 52/63 placed, median 18–20, stable |
| **NIT Goa VLSI** | 483 | 13.8 | 12/17 placed; average about 20, so median about 19 |
| **NIT Warangal PE&D** | 518 | 8.8 | Best-documented core: 38/54 placed, median 12.5–13 |
| MNIT PE&D / SVNIT PE&D | 419 / 406 | 8.4 / 7.45 | Core safeties |
| Warangal Smart Grid | 400 | 6.5 | Core floor |

**Avoid:**
- NIT Rourkela VLSI and other electronics (682, falling placements)
- Rourkela EE core (43% placed)
- Calicut PS and HV
- Kurukshetra PE&D (1/9 placed)
- Jalandhar MIA and RE
- Raipur
- Puducherry, Uttarakhand, Sikkim and the North-East NITs
- Trichy and NITK VLSI at about 57 marks (no salary data; IITs beat them at those marks)
- Most CCMT IIITs (46% placed institute-wide). The exception is IIITDM Jabalpur as a safety.

### 9.4 Chance of a CCMT offer, and the IIT vs NIT head-to-head
| Programme | Gen 45 | 50 | 55 | 60 | EWS 45 | EWS 50 |
|---|---|---|---|---|---|---|
| Goa VLSI | .83 | .96 | 1 | 1 | .92 | .99 |
| Warangal PE&D | .68 | .89 | .98 | 1 | .83 | .96 |
| Jalandhar VLSI | .57 | .83 | .96 | 1 | .70 | .90 |
| IIIT-B ECE | .47 | .75 | .92 | .99 | same as Gen | |
| Jalandhar AI | .51 | .78 | .94 | .99 | .55 | .81 |
| Kurukshetra VLSI | .22 | .47 | .73 | .91 | .38 | .66 |
| Rourkela VLSI | .08 | .25 | .47 | .72 | .16 | .37 |

**Expected salary of the best seat you'd hold**, General, LPA (robust re-run):

| Marks | IIT only | IIT + NIT + IIIT-B |
|---|---|---|
| 40 | 10.1 | 14.0 |
| 45 | 14.9 | 17.3 |
| 50 | 17.8 | 19.3 |
| 55 | 19.7 | 20.8 |
| 60+ | 21.2+ | about the same |

**NITs beat IITs only below about 44 marks** (about 45 for EWS). Adding CCMT is worth +4–5 LPA at 40 marks, +1.5 at 50, about +1 at 55 (mostly IIIT-B), and nothing at 60+.

### 9.5 CCMT rules
1. **Plan with "round-1 − 30"** (core −25, VLSI/AI −40). If you're more than 55 below a programme's round-1 cutoff, it won't come to you; don't wait for it.
2. **Rank the CCMT list by expected salary, not by NIT brand** (Jalandhar or Goa VLSI above Rourkela, NITK or Trichy electronics).
3. **Fill the list deep;** the bottom entries are a free safety net.
4. **Register for both special rounds and the National Spot Round.** They need a new registration and fee.
5. **EWS:** take an offer for a target programme with only 2–3 EWS seats when it comes.
6. **Apply to IIIT Bangalore separately.** It has its own GATE-only lists from May.

### 9.6 Eligibility to-do
- **Ask Trichy, NITK and Calicut (PE/PS) and CCMT about equivalence for T483 by April 2028.** Calicut PE (14/18 placed, median 12.5) beats the Calicut PS programme that T483 can currently apply to.
- **GFTIs:** no data in the repo; collect it before choice-filling.

---

<a id="10"></a>
## 10. One combined preference ladder (IIT + NIT + IIIT, by expected LPA)

| Rank | Seat | Expected LPA | Last cutoff (Gen) |
|---|---|---|---|
| 1 | IIT Hyderabad VLSI | 25.1 | 808 |
| 2 | IIT Madras EE2 / EE7 | about 21 | 672 (no TA) – 730 |
| 3 | IIT Hyderabad AI | 19.6 | 772 |
| 3 | **IIIT Bangalore ECE** | 19.6 | 560 |
| 5 | IIT Hyderabad Smart Mobility | 17.0 | 487 |
| 6 | **NIT Jalandhar VLSI** | 15.3 | 540 |
| 7 | IIT Kanpur Power / C&A | 14.8 | 618 / 682 |
| 8 | **NIT Goa VLSI** | 13.8 | 483 |
| 9 | IIT Delhi EES | 12.8 | 582 |
| 10 | IIT Jodhpur AI | 12.4 | 739 |
| 11 | IIT Palakkad SoC | 10.8 | 494 |
| 12 | IIT Guwahati Power / SP&ML | 10.2 / 10.0 | 559 / 588 |
| 13 | **NIT Warangal PE&D** | 8.8 | 518 |
| 14 | MNIT PE&D / SVNIT PE&D | 8.4 / 7.45 | 419 / 406 |
| 15 | NIT Warangal PS / Smart Grid | 6.9 / 6.5 | 449 / 400 |

**Preferring core power?** Then: Madras > Kanpur > Delhi EES > Guwahati Power > Warangal PE&D > MNIT/SVNIT > Warangal PS/Smart Grid.

**Choosing a specialisation, risk-adjusted for AI** (junior roles' exposure, on a 1–10 scale):

| Specialisation | Exposure to AI | Risk-adjusted mid-career pay (LPA) |
|---|---|---|
| VLSI | 6 | 22.8 (cyclical: design-centre hiring fell 22% in FY26) |
| Power Electronics | 3 | **17.8, the best risk/pay balance** |
| Signal Processing | 7 | 16.2 |
| Control | 4 | 13.6 |
| Power Systems | 3 | 12.8 |

- **If you have an AI job:** Control/Robotics or SP/ML bridge your skills. Power Electronics with an AI-for-battery-management angle also works.
- **In VLSI:** choose analog or post-silicon. Avoid verification and DFT roles (exposure 70/100).

---

<a id="11"></a>
## 11. Careers: PSU, M.Tech, AI job, PhD, government exams

### 11.1 PSU calls by marks (average-year marks; second figure includes exam-day noise)
| PSU (median cutoff) | 50 | 55 | 60 | 65 | 70 |
|---|---|---|---|---|---|
| NTPC (48, some lean years) | .65/.54 | .73/.70 | .75/.76 | .81/.84 | .99/.94 |
| NPCIL (54.6) | .16/.22 | .53/.53 | .90/.82 | 1/.97 | 1 |
| GAIL/DVC/EIL/ONGC (2022) (54) | .11/.22 | .62/.56 | .92/.86 | 1/.97 | 1 |
| Grid-India (59) | 0/.04 | .10/.21 | .63/.57 | .95/.88 | 1/.98 |
| POWERGRID (60.8) | 0/.01 | .02/.12 | .38/.43 | .89/.79 | 1/.97 |
| MRPL (63.4) | 0 | 0/.04 | .11/.24 | .70/.63 | 1/.91 |
| **At least one of NTPC/PGCIL/Grid-India/NPCIL** | **.60** | **.85** | **.96** | **1.00** | 1.00 |

- A call isn't an offer. GATE is 75–85% of final merit, and POWERGRID has a separate 40% interview cutoff. **NTPC and DVC have no interview, so a call there is close to an offer.**
- **IOCL, Coal India, BHEL, SAIL, ONGC and SJVN now hold their own CBTs.** These overlap GATE EE almost 100%. IOCL's list names your exact degree (CTC about ₹18 L).
- For EWS, the tables are about 3–5 marks easier. That comes from only 2 official data points.

### 11.2 Eligibility traps: check these in Dec 2026
| Trap | Who it affects |
|---|---|
| Exact degree name | NHPC, NLC and BARC reject names not on their list; IOCL and GAIL list "Electrical Engineering (Electronics and Power)" |
| **65% aggregate** | NTPC, GAIL, IOCL, Grid-India, DVC, NEEPCO, IIIT-B (IOCL doesn't round 64.99 up) |
| **Age caps** | GAIL 26, NPCIL 26, NTPC 27, POWERGRID 28, NHPC/NLC 30, ESE 30 |
| Same-year GATE score | Most PSUs. NHPC accepts 2 years; NPCIL and BARC accept 3 |
| **CGPA ≥ 8.0** (possibly 8.5) | PMRF (PhD fellowship): **binding, not GATE** |

### 11.3 10-year earnings (NPV) by path (₹ lakh, pre-tax; 7–10% discount rate, A:)
| Path | Mean | P10–P90 | Breakeven AI salary X (10-yr) |
|---|---|---|---|
| Stay in current job (A: 4–7 L) | 52 | 40–64 | – |
| AI job, X = 8 / 12 / 18 L | 98 / 147 / 221 | – | – |
| **PSU (given an offer)** | **159** | 137–182 | **12.9 L** |
| **IIT M.Tech, Great** | **171** | 130–206 | **13.9 L** |
| IIT M.Tech, Good | 88 | 56–110 | 7.1 L |
| IIT M.Tech, Decent | 57 | 38–76 | 4.6 L |
| NIT M.Tech (core) | 66 | 44–88 | 5.4 L |
| PhD (fellowship / PMRF) | 73 / 91 | – | 6.0 L |
| ESE (if selected) | 111 | 102–120 | – |
| Bank PO / SSC, if selected / one attempt at P = 0.1 | 85 / 55 | – | – |

**Head-to-head:**
- P(Great beats PSU) = 0.70
- P(Great beats an AI job at 12 L) = 0.76
- P(PSU beats an AI job at 12 L) = 0.62
- P(Good beats an AI job at 8 L) = 0.34

**What this means:**
- **A 2-year M.Tech pays off in money only for a Great course, or if X is low.**
- **A PhD is only for an academic or scientist goal, not money:** 185–202 over 20 years, against 320 for a PSU.

### 11.4 Government exams (about 200 central and Maharashtra exam lines)
| Rank | Exam | Overlap with GATE | Verdict |
|---|---|---|---|
| 1 | IOCL / Coal India / BHEL / SAIL CBTs | ~100% core EE | **Apply**; pattern practice only |
| 2 | BARC OCES/DGFS | Core | Apply if your degree name is accepted (OCES-2027 notice out 7 Dec 2026; exam about Mar) |
| 3 | ESE Electrical | ~70% (plus general studies and a written mains) | Decide by 1 Sep 2027; the prelims may clash with GATE week |
| 4 | DRDO / BIS / ISRO scientist posts | GATE score or own test | Apply |
| 5 | MPSC engineering, MSEDCL / MAHATRANSCO / MAHAGENCO AE | Core + state GK | Apply when notified |
| 6 | Patent Examiner, SEBI Gr A (Electrical), RBI JE, LIC AAO (Engineer) | Partial | Opportunistic |
| Last | Bank PO / SSC CGL | 25–35% of topics, low on speed | **Zero prep before Feb 2028**; only if GATE < 45 and no AI job |

GATE's GA and Maths cover only part of bank and SSC exams. Their general/banking awareness and speed sections are entirely extra work.

### 11.5 Off-campus job search (if your M.Tech is at a mid-tier institute)
- **Referrals:** about 133 messages per offer (rough estimate). At 10 a week, P(an offer within 26 weeks) ≈ 0.86.
- **Practical rules:**
  - Apply within 72 hours of a posting.
  - Fresher base pay is negotiable by only 5–10%.
  - Treat variable pay as 70% likely to be paid.
  - A lateral move brings a 30–50% hike after 12–24 months.
  - The first job's title matters more than its CTC.
- **Fallback:** a Project Associate post (₹31k + HRA with GATE). Write GATE again in semester 4 to keep PSUs open.

---

<a id="12"></a>
## 12. The decision tree after the result

Marks are average-year equivalent (use your score or AIR). X = your AI salary in April 2027.

| GATE band | Doors open | X ≥ ~14 L | X ≈ 7–14 L | X < 7 L or no AI job |
|---|---|---|---|---|
| **< 45** (AIR > 1,300) | NTPC call ~20–27%; NIT core; Goa VLSI (Gen .83 at 45) | Keep the AI job | Keep the AI job | **NIT first** (Goa/Jalandhar VLSI, Warangal PE&D); IOCL/Coal India CBTs; state AE jobs |
| **45–55** (AIR 400–1,300) | NTPC .3–.7; Smart Mobility, Guwahati Power, Jalandhar VLSI, IIIT-B (≥ 50) | Keep the AI job | Keep the AI job; take an NTPC offer only if X < 12 | PSU offer if one comes; else **IIIT-B / Smart Mobility / Jalandhar VLSI** |
| **55–65** (AIR 80–400) | ≥ 1 PSU call .85–1.0; Kanpur, Delhi, IIIT-B .92+, Madras EE2/EE7 as long shots | Keep the AI job | **PSU (159) beats a Good M.Tech (88)**; compare X with 13 L | PSU, or Madras without TA / Kanpur if you prefer study |
| **65–75** (AIR 14–80) | All PSUs; Madras EE2/EE7, Hyderabad AI/VLSI (≥ 70) | Only a Great seat (Hyderabad VLSI/AI, Madras) is worth it; above 18 L stay in AI | **Great M.Tech if you get one (P > PSU 0.70)**; else PSU | Great M.Tech; else POWERGRID or Grid-India |
| **75+** (AIR < 15) | Everything; PMRF if CGPA ≥ 8 | Great seat vs AI is roughly even at ~14 L; choose by interest | Great M.Tech | Great M.Tech; PhD only for academia |

**Timing:**
- PSU joining is around Jan 2029, so **don't quit your job early**. Keep it through documents and medicals.
- **Hold your COAP seat while PSU interviews run** (Jun–Dec 2028).

---

<a id="13"></a>
## 13. Risks and contingency plans

| Risk | Likelihood (evidence) | Plan |
|---|---|---|
| Course not finished by Oct 2027 | High (section 1.2) | Triage now (6.3); weekly pace check |
| AI-switch months take more than planned | Medium–high | 6-week AI sprint with GATE at maintenance (12–15 h); Linear Algebra + Probability count for both |
| No leave in Jan 2028 (new employer) | Medium | 1 week of leave + 3 mocks a week on weekends and evenings; move the sprint to Dec weekends |
| New job runs past 9:00–6:30 | Medium | Drop P4 to 24 h; cut Digital and Measurements to T1 topics; keep revision |
| Hard paper in 2028 | 1 in 5 (2023-type) | Not a risk to your rank if you're well prepared (2.1). Practise S&S and NATs under time pressure |
| A topic you skipped comes heavily | Low for T4 (at most 2–4 marks, ≥ 2 marks in at most 27% of papers) | Accept the risk; cover trade-off pairs at T2 |
| Silly errors stay at 7% | Medium | Silly-error programme (5.4); track it weekly |
| Ineligible for a PSU or course (age, 65%, degree name) | Unknown | **Check in Dec 2026** (11.2, 16) |
| NIT placements keep falling | Measured: 69% → 53% | Rank NITs by course-level data only; prefer IIIT-B, Jalandhar and Goa |
| Cutoffs rise (+27 points a year on average, ±50) | Built into every chance in this guide | Practise at 0.80 or above |

---

<a id="14"></a>
## 14. Checkpoints and what to track

**Track weekly:** videos done (16 a week target, triaged), hours, silly-error % of attempted marks, ✗ items open and retired, and GA questions done.

**Track monthly:** mixed-test score, solve rate by tier on held-back PYQs, and Anki retention.

| Date | Videos (cumulative) | Gate to pass |
|---|---|---|
| 10 Jan 2027 | 55–65 | Circuits test ≥ 78% |
| 28 Mar 2027 | 130–140 | Linear Algebra + Probability tests ≥ 90%; AI job decided; **write down X** |
| 9 May 2027 | 190–205 | S&S done; T1 topics so far ≥ 80% |
| 31 Jul 2027 | ≥ 355 | Monthly-test trend flat or rising; silly errors < 7% |
| 26 Sep 2027 | ≥ 470 | GATE registration done; ESE decision made |
| 31 Oct 2027 | 634 incl. triage | T1 90%, T2 80%, T3 65%; silly errors < 5% |
| 31 Dec 2027 | – | 4-mock rolling average ≥ 68 (on PYQ-paper mocks); silly errors ≤ 4% |
| 25 Jan 2028 | – | Rolling average ≥ 72; silly ≤ 3%; GA/Maths ≥ 90%, core ≥ 78% |

---

<a id="14b"></a>
## 14b. Advanced analyses (added 2026-12-18)

The full write-ups are in [Advanced_Analysis/](Advanced_Analysis/). The analysis scripts are in `Strategy/scripts/adv_A`, `adv_B`, `adv_CD` and `gate_reports`; the personal tools are in `Strategy/Tools/`.

### O. Official GATE EE reports 2023–2026 ([Official_GATE_Reports_EE.md](Advanced_Analysis/Official_GATE_Reports_EE.md))
| Score | AIR 2023 | 2024 | 2025 | 2026 | Marks needed 2023 / 24 / 25 / 26 |
|---|---|---|---|---|---|
| 900 | 19 | 22 | 23 | 23 | 57 / 68 / 72 / 76 |
| 800 | 78 | 92 | 116 | 88 | 51 / 60 / 63 / 67 |
| 700 | 239 | 316 | 415 | 278 | 46 / 52 / 55 / 58 |
| 600 | 622 | 885 | 1,096 | 871 | 40 / 45 / 46 / 49 |

- **The top of the field is very stable.** A score of 800 is about AIR 90 on average. Across 2023–26, AIR at a fixed score rises about 6–8% a year, so in 2028 a score of 800 ≈ AIR ~115.
- **The paper is drifting easier:** the top 0.1% averaged 57 → 67 → 72 → 75 marks. **Plan for a score of 800 to need about 67–70 marks in 2028**, a little above the 5-year mean of 63 in section 2.
- **Your EWS category rank** (EWS candidates nationally above a score in EE, 2023–26):

  | Score | EWS candidates above it |
  |---|---|
  | 800 | 7–12 |
  | 700 | 25–41 |
  | 600 | 78–100 |

  - EWS candidates are 8–9% of both the people who appear and the top scorers, so they're as strong as the field.
  - EWS appearance grew +34% from 2023 to 2026 (General +8%).
  - General candidates make up about 50% of those scoring 700+ (2026).
- **The field and its tail:** the average is only 14–17 marks; 0.18% scored 65+ in 2026; about 20% of registrants don't turn up. 141,799 appeared for EE in 2014; about 66,000 do now.

### A. The paper ([A_PYQ_Advanced.md](Advanced_Analysis/A_PYQ_Advanced.md))
1. **Near-repeats are worth about 21 marks a paper** (95% interval 15–31), and about 8 of those are strong repeats.
   - Questions repeated with the same numbers essentially never happen. The repeats are *the same problem with new numbers*.
   - Control, S&S and Maths recycle most (29–34%); Analog, EMF and Measurements least (about 17%).
   - Block diagram/TF recycles 43% of the time.
   - The EC, IN and CE papers raise strong repeats from 5.6% to 8.8%, mostly in Maths, S&S, Control and Digital.
   - **Rule:** solve every PYQ family to the method level, then do the same problem with changed numbers.
2. **Bayesian forecast for 2028** (better calibrated than EWMA: CRPS −7% to −8%):

   | Subject | Forecast | 80% interval |
   |---|---|---|
   | Maths | 12.1 | 9–14 |
   | Machines | 10.9 | |
   | S&S | 9.4 | |
   | Circuits | 9.3 | |
   | PS | 8.9 | |
   | PE | 8.4 | |
   | Control | 7.5 | |
   | Analog | 7.1 | 3–11 |
   | Digital | 4.3 | |
   | EMF | 3.7 | |
   | Measurements | 3.5 | |

   These pull section 3.2's figures toward long-run means, and all differences are within the back-test error of about 1.7 marks. **Use the range of the two tables, not one figure.**
3. **Study hours, 800 h optimised:** mean 74.8, P(≥ 65) = 95%, P(≥ 60) = 99%.

   | Total hours | P(≥ 65) |
   |---|---|
   | 500 | 42% |
   | 650 | 81% |
   | ~700 | ~90% |
   | 800 | 95% |
   | 1,000 | 99% |

   - **GA deserves about 72 h, not 47.**
   - **Never skip a whole subject.** Skipping Analog cuts P(≥ 65) to 85%; skipping Maths to 70%. Underweight small, volatile subjects instead.
   - Your risk is your own hit-or-miss on each question (SD about 6 marks), not the paper's mix (about 0.3).
4. **Study blocks across subjects:** complex-frequency toolkit (about 14 marks), AC power + three-phase (13), circuit-element analysis (17), time-domain signals + state (11), matrices everywhere (6).
5. **Microtopics have no memory either.** "Not asked for 3 years, so it's due" makes predictions worse (Brier 0.178 vs 0.165). Expect about 26 of the top 60 microtopics in 2028.

### B. Admissions ([B_Admissions_Advanced.md](Advanced_Analysis/B_Admissions_Advanced.md))
1. **Cutoff drift:** +18 points a year (95% interval −51 to +76). **One course swings about ±75 points in a year**, so its 2028 80% band is about ±12 marks.
2. **Expected 2028 cutoffs as EWS** (average-year marks; P(seat) at 60):

   | Course | Marks | P(seat) at 60 |
   |---|---|---|
   | Hyd VLSI | 57 | 63% |
   | Hyd AI | 58 | 60% |
   | Madras EE2 TA | 52 | 76% |
   | Madras EE2 no-TA | 46 | 85% |
   | Madras EE7 | 51 | 77% |
   | Madras EE6 | 65 | 36% |
   | Kanpur Power | 44 | 89% |
   | Delhi EES | 42 | 91% |
   | IIIT-B | 45 | 89% |
   | Smart Mobility | 39 | 95% |

3. **Salary with risk taken into account** (certainty-equivalent, γ = 1): Hyd VLSI 24.4 > IIIT-B 19.4 > Hyd AI 18.6 > Madras EE 18.2 > Smart Mobility 16.2 > Goa VLSI 14.5 > Jalandhar VLSI 13.7 > Kanpur 13.5. Risk drops Guwahati SP&ML and the Kurukshetra courses.
4. **Application list:** the first two applications give 85–95% of the value.
   - **Below 55 marks:** IIIT-B → Hyd VLSI → Smart Mobility.
   - **55 marks and above:** Hyd VLSI → IIIT-B.
   - **Then:** Madras EE2 no-TA → EE7 → EE2 TA → Hyd AI.
   - The EWS certificate is worth about ₹3–4 L.
5. **COAP rounds** (decay curve: 40% of the drop is done by round 3, 67% by round 5):
   - **Freeze in round 1 only for Hyd VLSI.**
   - Otherwise Retain & Wait; most upgrades come in rounds 2–4.
   - **Never Reject & Wait**: an 18–28% chance the course never returns.
   - **CCMT:** float through round 3 at 40–50 marks; freeze at 60+; always pay the CCMT fee.

### C. Your tools ([CD_Performance_and_Career.md](Advanced_Analysis/CD_Performance_and_Career.md); files in `Strategy/Tools/`)
| Tool | Log in | Gives |
|---|---|---|
| `mock_tracker.py` | `mock_template.csv`: each mock | True level ± band, exam-day forecast, P(≥ 60/65/70), AIR, P(seat) as EWS and General |
| `topic_ability.py` | `attempts_template.csv`: each attempt | Ability per topic, next topic by marks per hour (put your real hours in `topic_weights.csv`) |
| `forgetting.py` | `recall_template.csv`: each ✗ re-attempt | Your own revision due dates |
| `pace.py` | `pace_template.csv`: weekly hours + videos | P(finish by 31 Oct 2027), videos to skip |

**Pace with the plan prior:** P(finish by 31 Oct) = 0.36, and about **110 videos** must be cut for 0.8. At about 7 a week it's 0.03 and about 180. **Section 6.3's ~100 is the minimum.**

### D. Career decision
| X (₹ L) | 8 | 10 | 12 | 14 | 16 | 18 |
|---|---|---|---|---|---|---|
| Value of full GATE prep, net of cost (₹ L) | 67 | 43 | 19 | 5 | 2 | −2 |

- **Prepare fully unless X ≥ about 17 L.** The cut-off stays between 15.7 and 18.4 L under every assumption tested.
- **After the result**, choose by X:

  | Option | Beats the AI job if X is below |
  |---|---|
  | Great IIT | 13.9 L |
  | PSU | 13.3 L |
  | Good IIT | 7.1 L |
  | NIT | 5.4 L |

  A PSU offer always beats a Good M.Tech.
- **The EWS ₹8 L cliff barely matters with full prep** (−0.6 L). With light prep it costs 8–13 L.
- **PSU vs AI at 12 L is a coin flip.** Pin down these first:
  1. AI salary growth (hike histories at target employers)
  2. Real PSU post-probation CTC
  3. X itself

  Placement % and stipend barely matter.

---

<a id="15"></a>
## 15. Corrections to older repo files

| File | Problem | Correct value |
|---|---|---|
| `PYQ_Analysis/GATE_EE_PYQ_Analysis.md` | Written before the 14 Nov Circuits relabelling | Circuits is **9.1 a year in 2016–26, not 11.2** (warning added) |
| `PYQ_Analysis/GATE_EE_Microtopic_Analysis.md` | Stale vs the current classified.json | Figure-based circuits 1.05 (not 1.91); switching at t = 0 1.64 (not 1.82). Regenerate with `microtopics.py` |
| `IIT_Admission_Strategy.md` Part 1 (old text) | "Top 1–2% ≈ score 750–800" | Top 1–2% = AIR 640–1,270 ≈ score 600–690; 750–800 is the top 0.2–0.35% (fixed) |
| `ocr_text/scripts/split.py` | Breaks EC2008, EC2010 and IN2007 into 10-question fragments ("Q.11" read as "Q.1") | Fix with a lookahead (done in the agent's copy) |
| Topic log (`Topic_Guide_Workflow.md`) | Says limits §14 has no answers (it does); EE 2010 Q.26 fix not applied; `Continuity_Questions.md` points to a missing guide | Update the log |
| `Exam_Reminders.ics` | Missing: GATE 2028 dates, admit card (~early Jan 2028), correction window, leave application (~Oct 2027), test-series purchase (~Aug 2027), GATE 2027 key release, monthly-test Sundays, revision reminders. Defence/SSC/RRB reminders are noise | Update it |
| `Score_Boosters_Beyond_Study.md` | "Eliminate 2 before guessing" | Eliminating 1 is already positive (+0.11 per mark) |

---

<a id="16"></a>
## 16. Data gaps and what to tell me

| Gap | Why it matters | How to fill it |
|---|---|---|
| ~~Your age, CGPA, category~~ | Received: 22, 8.05, General-EWS (section 0b) | Still needed: the official CGPA→% figure and your family income for the EWS certificate |
| **Videos actually watched; real minutes per video** | The finish-date projection swings about 2 months | Tell me, or keep a weekly log |
| **Videos per subject in the course index** | Triage and hour split per subject | Share the course index |
| **Current salary; AI-job offer X (by Mar 2027)** | The decision tree (section 12) | Tell me when known |
| ME and CH papers 2009–26 not OCR'd | About 400 more maths and 400 more GA questions | Run `ocr.py` on ME/CH |
| GFTI cutoffs and placements | Missing from the CCMT ladder | Research before May 2028 |
| NIT cutoff drift between years (only 2026 in the repo) | NIT chances borrow the IIT drift | Add CCMT 2027 data in Jul 2027 |
| ESE, bank and SSC dates and pay | Government-exam calendar | Research when needed |
| Special and spot round cutoffs (CCMT) | Late-round strategy | Add from CCMT 2027 |

**After GATE 2027 (Feb–Jul 2027):**
- Add the paper to `ocr_text`, then run split → classify → `pyq_stats.py`.
- Add COAP and CCMT 2027 cutoffs and the 2027 placements, then re-run `iit_stats.py` and `insights.py`.
- Update this guide.

---
*Saved 2026-12-18 from a Claude Code session. It combines 4 parallel analyses (NIT/IIIT admissions, careers, study system, cross-paper PYQs) with the IIT and PYQ analyses earlier in this session. The agents' scripts are copied to `Strategy/scripts/{nit,career,study,xpaper}/`. Some contain paths to the session's temporary folder; edit those paths before re-running.*
