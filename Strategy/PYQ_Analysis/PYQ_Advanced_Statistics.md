# GATE EE PYQs: Advanced Statistics (2007–2026)

Made on 2026-12-18. The analysis runs on all 1,653 tagged questions in `ocr_text/classified.json`: 1,433 core and 220 General Aptitude, from 25 papers across 20 years.

The script is `ocr_text/scripts/pyq_stats.py`. Run it from the repo root with `py -3.13 ocr_text/scripts/pyq_stats.py`. It needs numpy, scipy, pandas and statsmodels, takes about 5 minutes, and prints every number below.

**Unit:** marks per paper out of the **85 core marks** (General Aptitude is always 15). The 2007–09 papers had no Aptitude section, so they are rescaled to the same 85-mark base. Years with more than one paper are averaged.

> ⚠️ **Circuits was overstated in the older files.** `GATE_EE_PYQ_Analysis.md` (30 Oct) was written before the 14 Nov relabelling of Circuits questions (`fix_circuits.py`). With the corrected labels, **Circuits is 9.1 marks a year in 2016–26, not 11.2**, and 2026 is 12, not 16. The marks moved mostly to PE, Analog, Machines and EMF. This file uses the corrected data.

---

## 0. Ten findings that change how you study

1. **Simple averages predict the next paper best.** I tested 10 forecasting methods on 2016–2026, each forecasting two years ahead as you will have to for 2028.
   - A weighted recent average (EWMA) won.
   - Straight-line trend extrapolation came last, with 27% more error.
   - **So don't chase "rising" or "falling" topics.** Study by long-run weight.
2. **Last year's paper tells you almost nothing about the next one.**
   - Topic marks show no year-to-year memory (slope −0.01, p = 0.82).
   - Subjects show only mild persistence (+0.17).
   - A topic that was missing or very heavy last year is not "due" either way.
3. **"Not asked for 2 years, so it's coming" is a myth.** Adding *asked 2 or 3 years ago* to a model built on the topic's long-run frequency made predictions slightly worse (Brier score 0.190 vs 0.186). **Only the long-run frequency matters.**
4. **Only three subjects have statistically real trends since 2007:**

   | Subject | Change per decade | p-value |
   |---|---|---|
   | EMF | +2.1 marks (break point around 2020) | 0.002 |
   | Digital | −1.6 marks (break around 2016) | 0.007 |
   | Maths | +1.8 marks | 0.02 |

   Everything else is flat once you correct for testing many subjects at once (FDR). Machines is down 3.3 marks per decade since 2014 (p = 0.049), but that's borderline.
5. **The paper isn't getting narrower or broader.** The number of topics asked (about 34 of 55) and how concentrated the marks are have no trend.
   - **14 topics give 50% of core marks**
   - **29 give 80%**
   - **37 give 90%**
6. **Some subjects share a "slot"; when one is big, the other is small:**

   | Pair | Correlation | p-value |
   |---|---|---|
   | Analog vs Maths | −0.66 | 0.004 |
   | EMF vs Measurements | −0.64 | 0.006 |
   | Digital vs PE | −0.53 | 0.03 |

   All three are 4–14 times stronger than chance alone would produce. A paper heavy in one gives less of the other, so preparing both evens out your score.
7. **The main long-term shift in the paper's subject mix is EMF up, Measurements and Digital down.**
   - This one pattern explains 57% of how the mix has changed (PCA).
   - The 2010–12 papers score −2 on this axis and the 2020s score +0.7 to +1.1, so the shift is real and lasting.
8. **2026 was an unusual paper.** It was the second most different from the year before (JS distance 0.20), and is closest in mix to 2016.
   - Its high Circuits (12) and Maths (16) shouldn't be extrapolated.
   - Its low S&S (6) and Analog (4) shouldn't be either.
9. **How many questions are numerical (NAT) differs by subject:**

   | Subject | NAT share |
   |---|---|
   | PE | 65% |
   | Circuits | 61% |
   | Machines | 58% |
   | S&S | 25% |
   | Control | 32% |
   | Digital | 32% |

   - **In PE, Circuits and Machines, accurate calculation is what you need.** These are mostly NATs, which have no negative marking but also nothing to guess from.
   - **In S&S, Control and Digital, eliminating options is the skill.** These are mostly MCQs.
10. **Cutting silly errors is worth as much as a whole subject.** In the simulation, cutting your silly-error rate from 7% to 3% adds **+3.9 marks**. That's more than fully learning EMF (+2.6), Digital (+2.8) or Measurements (+1.9).

---

## 1. Trends (Mann-Kendall test, Sen slope, Pettitt change-point, FDR-corrected)

### Subjects, 2007–2026
| Subject | Mean (out of 85) | Kendall τ | p | Change per decade | Change point (p) | Real after FDR? |
|---|---|---|---|---|---|---|
| EMF | 2.9 | +0.53 | 0.002 | **+2.1** | 2020 (0.018) | ✅ yes (q 0.017) |
| Digital | 4.6 | −0.46 | 0.007 | **−1.6** | 2016 (0.036) | ✅ yes (q 0.038) |
| Maths | 11.8 | +0.39 | 0.020 | **+1.8** | – | ≈ (q 0.075) |
| Control | 7.7 | −0.28 | 0.095 | −1.0 | – | no |
| Analog | 6.7 | +0.26 | 0.117 | +1.8 | – | no |
| Machines | 11.3 | −0.26 | 0.118 | −1.6 | – | no |
| Measurements | 3.6 | −0.23 | 0.170 | −1.4 | – | no |
| PS, Circuits, S&S, PE | – | \|τ\| < 0.14 | > 0.4 | ≈ 0 | – | no (flat) |

Over just **2014–2026**:
- Machines: −3.3 per decade (p = 0.049, change point 2021)
- Digital: −2.1 (p = 0.041)
- Measurements: −1.8 (p = 0.09)
- None of these survive the FDR correction. Treat them as warnings, not facts.

### Topics with a trend (p < 0.1, 2007–2026)
| Topic | Mean | Per decade | p | Note |
|---|---|---|---|---|
| EMF: Electrostatics | 2.1 | +1.4 | 0.009 | Drives the rise in EMF |
| Circuits: Network Theorems & DC | 3.8 | −1.4 | 0.012 | Change point 2014 (p = 0.023): pure DC network questions declined |
| PE: DC-DC Converters | 2.3 | +0.9 | 0.035 | Change point 2015 |
| Maths: Numerical Methods | 0.5 | ↓ | 0.039 | Nearly gone |
| Digital: Number Systems, ADC/DAC & 8085 | 1.0 | ↓ | 0.051 | Microprocessors are gone |
| Analog: BJT & MOSFET | 3.0 | +0.8 | 0.066 | |
| EMF: Magnetostatics | 0.7 | ↑ | 0.086 | |

None of the 55 topics' trends survive the FDR correction (all q > 0.28). Topic-level trends are suggestive at best.

## 2. Does a topic's weight carry over from one year to the next?

For each topic I measured how far its marks were from its own average in one year and in the next, then checked whether those two deviations move together. A slope of 0 means no memory and a negative slope means it swings back.

| Level | 1 year later | 2 years later |
|---|---|---|
| Subjects (n = 176) | **+0.17** (p = 0.017), mild persistence | −0.03 (p = 0.68), none |
| Topics (n = 736) | −0.01 (p = 0.82), none | −0.01 (p = 0.78), none |

After a subject's unusually heavy year (more than 1 standard deviation above its mean, n = 24), the next year is on average +0.8 marks above the mean, and 38% of those years fall below it.

**Meaning:** GATE 2027 will tell you little about 2028, and 2026 tells you nothing at topic level. Base your study priorities on 10-year averages.

## 3. Forecast for GATE 2028

### Which method predicts best (average error on 2016–2026, forecasting two years ahead)
| Level | Best | 2nd | Simple 10-year mean | Last year's value | Straight-line trend |
|---|---|---|---|---|---|
| Subject (marks) | **EWMA, α = 0.2: 1.73** | EWMA, α = 0.3: 1.73 | 1.77 | 1.97 | **2.21 (worst)** |
| Topic (marks) | **10-year mean: 0.997** | EWMA, α = 0.1: 0.998 | 0.997 | 1.19 | 1.16 |

### Subject forecast, 2028 (bias-corrected EWMA; 80% interval from the backtest errors)
| Subject | **2028 forecast** | 80% interval | 2016–26 avg | 2024–26 avg |
|---|---|---|---|---|
| Maths | **13.6** | 11.4–15.6 | 12.5 | 14.0 |
| Machines | **10.4** | 6.2–13.2 | 11.3 | 8.7 |
| S&S | **10.3** | 7.8–12.2 | 9.6 | 9.3 |
| PE | **9.4** | 6.9–11.6 | 8.6 | 10.0 |
| PS | **9.0** | 7.5–10.1 | 8.7 | 9.0 |
| Circuits | **8.4** | 5.7–10.9 | 9.1 | 8.7 |
| Analog | **7.0** | 4.5–11.7 | 7.6 | 6.7 |
| Control | **6.0** | 5.0–8.3 | 7.2 | 7.7 |
| EMF | **4.6** | 3.3–6.8 | 3.9 | 4.3 |
| Digital | **2.6** | 1.7–3.6 | 3.8 | 3.0 |
| Measurements | **1.9** | 0.3–3.3 | 2.9 | 3.7 |
| *General Aptitude* | *15* | *fixed* | | |

**The most predictable subjects** (narrowest interval) are PS (±1.3), Control and EMF. **The least predictable** are Analog (4.5–11.7) and Machines (6.2–13.2).

### Topic forecast, 2028 (10-year mean, bias-corrected), top 25
| # | Topic | 2028 | 80% interval | P(asked in 2028) |
|---|---|---|---|---|
| 1 | S&S: Signal Basics & LTI* | 9.0 | 4.5–12.0 | 92% |
| 2 | Maths: Calculus | 4.0 | 2.8–5.5 | 92% |
| 3 | Analog: BJT & MOSFET | 3.8 | 2.0–8.3 | 92% |
| 4 | Machines: Transformers | 3.8 | 1.5–5.8 | 92% |
| 5 | EMF: Electrostatics | 3.4 | 2.4–5.2 | 92% |
| 6 | Maths: Linear Algebra | 3.0 | 1.7–5.3 | 92% |
| 7 | Machines: Induction | 2.9 | 1.5–4.5 | 92% |
| 8 | Circuits: Transients | 2.8 | 1.4–3.9 | 83% |
| 9 | PE: DC-DC Converters | 2.8 | 1.8–4.6 | 92% |
| 10 | PS: Per-Unit, Y-bus & Load Flow | 2.5 | 0–4.7 | 73% |
| 11 | Machines: Synchronous | 2.5 | 2.0–5.2 | 92% |
| 12 | Digital: Boolean & K-map | 2.3 | 0–3.7 | 69% |
| 13 | Control: Block Diagram, SFG & TF | 2.2 | 0.5–3.5 | 92% |
| 14 | PE: Phase-Controlled Rectifiers | 2.2 | 0–3.8 | 69% |
| 15 | Maths: Complex Variables | 2.1 | 0.4–3.7 | 76% |
| 16 | Circuits: Network Theorems & DC | 2.0 | 0.1–2.5 | 92% |
| 17 | PS: Stability, Economic Dispatch | 1.9 | 0.7–3.4 | 69% |
| 18 | Maths: Probability & Statistics | 1.9 | 0–2.9 | 76% |
| 19 | PE: Inverters & AC Controllers | 1.9 | 0–4.0 | 76% |
| 20 | PS: Faults & Symmetrical Components | 1.8 | 0.6–2.6 | 83% |
| 21 | Circuits: Three-Phase | 1.6 | 0–2.4 | 58% |
| 22 | S&S: Fourier Series & Transform | 1.5 | 0–2.4 | 76% |
| 23 | PS: Transmission Lines | 1.4 | 0–3.0 | 76% |
| 24 | Machines: DC Machines | 1.4 | 0–3.0 | 73% |
| 25 | Control: Time Response | 1.2 | 0.1–2.0 | 61% |

\*"Signal Basics & LTI" is a catch-all for many Fourier, Laplace and Z-transform questions, so treat it as most of S&S.

## 4. Chance each topic is asked in 2028

I fitted a logistic regression on topic-years from 2013 to 2026, using the topic's long-run frequency plus whether it was asked 2 and 3 years earlier.

| Predictor | Coefficient | p |
|---|---|---|
| Long-run frequency (log-odds) | **+0.66** | < 0.001 |
| Asked 2 years earlier | +0.18 | 0.47 |
| Asked 3 years earlier | +0.11 | 0.65 |

**Test on 2022–26 (Brier score, lower is better):** frequency alone scores 0.186, the full model 0.190.

| P(asked in 2028) | Topics |
|---|---|
| **≥ 90% (11 topics)** | • S&S: LTI basics<br>• Maths: Calculus, Linear Algebra<br>• Machines: Transformers, Induction, Synchronous<br>• Analog: BJT/MOSFET<br>• Circuits: Network Theorems<br>• Control: Block Diagram/TF<br>• EMF: Electrostatics<br>• PE: DC-DC |
| 70–89% | • PS: Faults, Transmission Lines, Per-Unit/Y-bus<br>• Circuits: Transients, AC Steady State<br>• PE: Inverters, Power Devices<br>• S&S: Fourier<br>• Maths: Complex Variables, Probability<br>• Machines: DC |
| 50–69% | • Digital: Boolean/K-map, Sequential<br>• PE: Rectifiers<br>• PS: Stability/ED<br>• Maths: Differential Equations, Vector Calculus<br>• Analog: Diodes, Op-Amps<br>• Control: Time Response, Frequency Response, Routh/Root Locus<br>• Measurements: Instruments<br>• Circuits: Three-Phase, Two-Port<br>• EMF: Magnetostatics<br>• Measurements: Bridges |
| 30–49% | • Analog: Amplifiers/Oscillators<br>• PS: Protection<br>• Control: State Space, Compensators<br>• Measurements: Errors/CRO, Instrument Transformers, Power & Energy<br>• S&S: Laplace (as a separate topic)<br>• PE: Drives<br>• Circuits: Coupled Circuits<br>• Digital: Number Systems/ADC<br>• Machines: Special Machines<br>• Maths: Numerical Methods |
| < 30% | • EMF: Maxwell's equations and waves<br>• S&S: Sampling, Z-transform (as separate topics)<br>• Digital: Combinational |

## 5. How concentrated the paper is
| Measure (per year) | 2007–15 range | 2016–26 range | Trend |
|---|---|---|---|
| Topics asked (of 55) | 30–45 | 29–44 | none (p = 0.60) |
| Gini coefficient across topics | 0.46–0.66 | 0.48–0.64 | none (p = 0.87) |
| Entropy (bits) | 4.5–5.2 | 4.6–5.2 | none (p = 0.92) |
| Topics needed for 80% of core | 17–26 | 18–25 | none |

**How many topics you need to cover, by share of core marks (2016–26 average):**

| Share of core marks | 50% | 70% | 80% | 90% | 95% |
|---|---|---|---|---|---|
| Topics needed (of 55) | **14** | 23 | **29** | 37 | 42 |

The last 13 topics (about 24% of the syllabus) give only 5% of the marks.

## 6. How similar the papers are

**Year-to-year change in subject mix** (Jensen-Shannon distance from the previous year):

| Year | 2011 | 2012 | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Distance | .17 | **.22** | .21 | .14 | .11 | .09 | **.08** | .13 | .13 | .18 | .14 | .11 | .14 | .16 | .10 | **.20** |

- **Most typical paper:** 2017. **Most unusual:** 2012.
- **Papers closest to 2026:** 2016 (0.09), 2015 and 2017.
- **Clustering** (Ward's method, 3 clusters):
  - 2010, 2012 and 2023 form their own group.
  - 2011 and 2014–17 form another, along with 2019 and 2026.
  - 2013, 2018, 2020–22, 2024 and 2025 make up the third.
- **Main axis of change (PCA):** the first component explains 57% of the variation in subject mix.
  - It loads mainly on EMF (+0.85), against Measurements (−0.32) and Digital (−0.22).
  - Scores move from −2.0 (2010) and −2.1 (2012) to +0.9 to +1.1 (2020–22).

## 7. Subject pairs that trade off (2010–2026, Spearman correlation)

The marks always add up to 85, so some negative correlation is expected anyway. The "expected by chance" column shows that baseline, and the excess is what the papers show beyond it.

| Pair | ρ | p | Expected by chance | Excess |
|---|---|---|---|---|
| **Analog vs Maths** | −0.66 | 0.004 | −0.12 | **−0.54** |
| **EMF vs Measurements** | −0.64 | 0.006 | −0.04 | **−0.60** |
| **Digital vs PE** | −0.53 | 0.031 | −0.08 | −0.45 |
| Control with Measurements | +0.47 | 0.059 | −0.07 | +0.53 (rise and fall together) |
| Digital vs EMF | −0.44 | 0.078 | −0.05 | −0.39 |
| Analog vs Circuits | −0.42 | 0.097 | −0.11 | −0.31 |

**Meaning:** the paper setters seem to balance these pairs. EMF and Measurements are close to "one slot of about 7 marks between them", and so are Digital and PE. Preparing the core of both subjects in a pair keeps your score steady.

## 8. Question format

**By subject, 2016–2026:**

| Subject | Questions | 2-mark share | **NAT share** | What it means |
|---|---|---|---|---|
| PE | 71 | 58% | **65%** | Calculation accuracy; no options to check against |
| Circuits | 77 | 56% | **61%** | Same |
| Machines | 93 | 62% | **58%** | Same, and the most 2-markers |
| Measurements | 26 | 46% | 54% | |
| PS | 75 | 48% | 49% | Mix; many 1-mark concept questions |
| Analog | 61 | 52% | 44% | |
| EMF | 31 | 58% | 42% | |
| Maths | 107 | 52% | 41% | |
| Digital | 31 | 61% | 32% | MCQ, so elimination works |
| Control | 60 | 58% | 32% | MCQ, so elimination works |
| S&S | 83 | 48% | **25%** | Mostly MCQ/MSQ; check properties against the options |

**NAT share by year** ranges from 20% to 55% with no trend (p = 0.87); 2026 was the lowest at 20%. NAT detection is based on finding answer options in the OCR text, so it's approximate.

**Should you guess an MCQ?** Wrong answers cost a third of the marks, so the break-even chance of being right is 25%.

| Options you can't rule out | Expected marks per mark at stake |
|---|---|
| 4 | 0.00 |
| 3 | **+0.11** |
| 2 | **+0.33** |

**Rule:** guess whenever you can rule out at least one option. Always attempt NATs and MSQs, since neither has negative marking.

## 9. How much each subject varies, and the risk of skipping a topic (2016–26)

| Subject | Mean | SD | Variation (CV) | Min | 90th percentile | Max |
|---|---|---|---|---|---|---|
| Maths | 12.5 | 1.9 | **0.15** | 10 | 14 | 16 |
| Machines | 11.3 | 2.2 | 0.20 | 7 | 13 | 14 |
| S&S | 9.6 | 2.6 | 0.27 | 6 | 11 | 15 |
| Circuits | 9.1 | 2.3 | 0.26 | 6 | 12 | 12 |
| PS | 8.7 | 1.1 | **0.12** (most stable) | 7 | 10 | 10 |
| PE | 8.6 | 1.8 | 0.21 | 6 | 11 | 11 |
| Analog | 7.6 | 3.1 | **0.41** (most volatile) | 4 | 11 | 14 |
| Control | 7.2 | 1.3 | 0.18 | 5 | 9 | 9 |
| EMF | 3.9 | 1.5 | 0.39 | 1 | 6 | 6 |
| Digital | 3.8 | 1.1 | 0.28 | 2 | 5 | 6 |
| Measurements | 2.9 | 1.3 | 0.46 | 1 | 4 | 6 |

**Topics with the highest risk if skipped** (P = share of the 11 papers from 2016–26 in which the topic carried at least that many marks):

| Topic | Mean marks | P(≥ 2 marks) | P(≥ 4 marks) | Worst year |
|---|---|---|---|---|
| S&S: LTI basics | 7.0 | 100% | 91% | 11 |
| Maths: Calculus | 3.8 | 91% | **64%** | 6 |
| Analog: BJT & MOSFET | 3.6 | 91% | 27% | **10** |
| Machines: Transformers | 3.5 | 91% | 45% | 6 |
| Maths: Linear Algebra | 3.1 | 82% | 36% | 6 |
| Machines: Induction | 2.8 | 91% | 18% | 5 |
| EMF: Electrostatics | 2.7 | 82% | 27% | 5 |
| PE: DC-DC | 2.7 | **100%** | 27% | 4 |
| PS: Per-Unit/Y-bus/Load Flow | 2.6 | 82% | 18% | 5 |
| Machines: Synchronous | 2.6 | 91% | 18% | 5 |

**Safe to cut if you fall behind.** Each of these is under 0.65 marks a year, never above 2–4 marks, and reaches 2 marks in at most 27% of papers:
- Measurements: Power & Energy, Bridges, Errors/CRO
- Circuits: Coupled Circuits
- Machines: Special Machines
- S&S: Laplace (as a separate topic)
- Digital: Number Systems/ADC
- Control: Compensators

## 10. Marks per hour and how to split your study hours

⚠️ **The full-preparation hours per subject are my assumptions**, based on typical coaching lecture lengths:

| Subject | Hours assumed |
|---|---|
| Maths | 90 |
| Circuits | 90 |
| S&S | 70 |
| Control | 70 |
| Machines | 110 |
| PS | 100 |
| PE | 70 |
| Analog | 70 |
| Digital | 50 |
| EMF | 45 |
| Measurements | 40 |

Change them in the `HOURS` setting in the script to match your course.

**Marks per 100 hours**, ranked: Maths 11.6, S&S 11.3, PE 10.3, EMF 7.9, Analog 7.7, Machines 7.2, Circuits 7.1, PS 6.9, Control 6.5, **Digital 4.0, Measurements 3.7**.

**The best way to split a fixed number of hours.** Each subject has diminishing returns: 90% of the ceiling at full hours, with an 85% accuracy ceiling. Splitting greedily is optimal under that assumption.

| Total hours | Expected core marks (of 85) | Maths | Circ | S&S | Ctrl | Mach | PS | PE | Analog | Digital | EMF | Meas |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 500 | 54.5 | 70 | 55 | 55 | 40 | 65 | 60 | 55 | 45 | **15** | 30 | **10** |
| 650 | 60.2 | 90 | 70 | 70 | 50 | 90 | 75 | 65 | 60 | 25 | 35 | 20 |
| 800 | 63.9 | 105 | 90 | 80 | 65 | 110 | 95 | 80 | 70 | 35 | 45 | 25 |

**The lesson:** when time is short, Digital and Measurements are the first to shrink. EMF does not shrink, because it's small but cheap to learn and rising.

## 11. Simulated scores on real papers: what preparation gets 55, 65 or 70?

**How it works (Monte Carlo):**
- Each run picks one of the 13 real papers from 2016–2026 and goes through every question.
- You solve a question with probability *P(solve)* for its subject.
- A solved question is still lost to a silly error 7% of the time, and that costs negative marks if it's an MCQ.
- Questions you can't solve are left blank.

**Same P(solve) in every subject:**

| P(solve) | Mean score | P(≥ 55) | P(≥ 65) | P(≥ 70) |
|---|---|---|---|---|
| 0.60 | 55.0 | 51% | 7% | 1% |
| 0.65 | 59.6 | 77% | 21% | 5% |
| 0.70 | 64.2 | 93% | 47% | 18% |
| **0.75** | 68.8 | 98% | **75%** | 45% |
| **0.80** | 73.3 | 100% | **91%** | 72% |
| 0.85 | 77.9 | 100% | 99% | 92% |

**Reference plan: GA and Maths at 0.90, everything else at 0.78.** Mean score 74.5, with a 94% chance of at least 65. The table below shows how changing it moves those numbers:

| Change | Mean | Δ marks | P(≥ 65) |
|---|---|---|---|
| Skip Maths | 64.0 | **−10.5** | 44% |
| Skip Machines | 66.0 | −8.5 | 60% |
| Skip S&S | 67.7 | −6.8 | 70% |
| Skip Circuits | 67.9 | −6.6 | 71% |
| Skip PS | 68.1 | −6.4 | 72% |
| Skip PE | 68.4 | −6.1 | 73% |
| Skip Control | 69.2 | −5.3 | 76% |
| Skip Analog | 69.4 | −5.1 | 77% |
| Skip Digital | 71.7 | −2.8 | 88% |
| Skip EMF | 71.9 | −2.6 | 88% |
| Skip Measurements | 72.6 | −1.9 | 91% |
| Half-prepare Digital/Measurements/EMF | 71.2 | −3.3 | 86% |
| GA and Maths 0.90 → 0.95 | 75.8 | +1.3 | 97% |
| **Silly errors 7% → 3%** | **78.4** | **+3.9** | **99%** |

**The bottom line for the 65-mark target in [../Admissions/IIT_Admission_Strategy.md](../Admissions/IIT_Admission_Strategy.md):**
- You need to be able to solve about **75–80% of the questions in every subject**, under exam conditions.
- With 0.75 everywhere, you reach 65 three times in four. At 0.80, nine times in ten.

## 12. Limits of this analysis
- **Labels:** subject labels are about 95% accurate and topic labels 85–90%. "Signal Basics & LTI" and "Network Theorems & DC" are catch-all topics.
- **Sample size:** only 17 years since 2010 (11 since 2016), so most p-values are borderline, and the FDR correction is strict on purpose.
- **NAT detection** uses the OCR text, and 2012–13 had no NATs.
- **The hours in section 10 are assumptions**, not measurements.
- **The simulation assumes your subjects are independent** and ignores time pressure, so treat its scores as upper bounds. Mocks are the real check.
- **Re-run after GATE 2027:** add the paper with split.py → classify.py → pyq_stats.py.
