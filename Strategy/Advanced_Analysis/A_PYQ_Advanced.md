## A. Advanced PYQ statistics, part A: repeats, a Bayesian 2028 forecast, hour allocation, concept clusters, reappearance

Made on 2026-12-18 from `ocr_text/classified.json` (1,653 EE questions, 2007–2026). The cross-paper parts also use 4,200 EC / IN / CE questions from the same 20 years. **Unit, as in `pyq_stats.py`:** marks per paper out of the 85 core marks; years with several sessions are averaged. GA is a fixed 15. Scripts are in `adv_A/` (listed at the end). Every number below is printed by them.

### A.0 Seven findings

1. **About a quarter of each paper is a close relative of an older PYQ.** After calibrating the matches by hand, the expected value is **≈ 21 marks per paper** (95% interval 15–31, 2016–26). Only **≈ 8 marks per paper** are *strong* near-repeats: the same problem with new numbers, similarity ≥ 0.40, 79% precision.
   - The share is **not rising over time once the archive's growth is allowed for**.
   - Control, S&S, Maths and Digital recycle most; Analog, EMF, Measurements, PE and Circuits least.
2. **The Bayesian compositional model forecasts as well as the 10-year mean and gives honest intervals.**
   - The model has a logistic-normal subject layer and Dirichlet-multinomial topics within each subject.
   - Its point error ties with the 10-year mean (topic MAE 0.996 vs 0.997).
   - Its probabilistic error (CRPS) is **7% lower at topic level and 8% lower at subject level** (Wilcoxon p = 0.001 and 0.007 over the 11 back-test years).
   - Its 80% intervals cover 85% at subject level, against 76% for the 10-year spread and 66% for EWMA.
3. **The 2028 subject forecast agrees with the long-run averages:** Maths 12.1, Machines 10.9, S&S 9.4, Circuits 9.3, PS 8.9, PE 8.4, Control 7.5, Analog 7.1, Digital 4.3, EMF 3.7 and Measurements 3.5 marks. Every 80% interval is about ±3–4 marks.
4. **At 800 h the plan gives a mean of 74.8 and P(≥ 65) = 95% (P(≥ 60) = 99%).** These figures hold under the assumed learning curves. Maximising P(≥ 65) directly changes nothing measurable over simply maximising expected marks: the two differ by < 1 h per topic, and P(≥ 65) is 0.948 vs 0.950 (MC s.e. 0.002).
   - **About 700 h is enough for P(≥ 65) ≈ 90%.**
   - At 650 h it is 81%, and at 500 h only 42%.
   - The optimiser's one big change is **GA: 72 h instead of 47**. It also trims the near-empty topics: Z-transform, Sampling, Combinational circuits, Special machines, Power and energy measurement, Maxwell's equations, Three-phase circuits.
5. **Composition risk only appears when you leave a hole.**
   - With even preparation, the paper's mix changes your score by only ±0.3 marks. Your own hit-or-miss on each question (±5.9) dominates.
   - Skip Analog and that mix risk rises to ±2.4 marks, and P(≥ 65) falls from 95% to 85%. Skipping Maths drops it to 70%.
   - The natural hedges, pairs that trade marks between them, are Analog–Circuits, Circuits–EMF and Analog–Maths.
6. **There are 20 latent concept clusters across EE/EC/IN text, and about 9 of them cut across the labelled subjects.**
   - The strongest are "AC power, power factor and 3-phase" (Circuits, Machines, PS and Measurements, 8.0 marks per paper) and "complex-plane and contour integrals" (Maths, Control and S&S).
   - "Transfer function / Bode" spans Control, S&S and Digital, and "matrices / eigenvalues" spans Maths, S&S, PS and Control.
   - Studying these blocks once covers 4–5 subject labels each.
7. **Microtopics have no memory.**
   - The chance a microtopic returns does not depend on how long since it was last asked (cluster-robust Wald p = 0.45; the years-since slope is −0.09, p = 0.24).
   - The plain long-run rate predicts 2028 as well as or better than any model with memory (Brier 0.165 vs 0.168 logistic and 0.178 with memory, 2018–26).
   - **"Not asked for 3 years, so it's due" is false at microtopic level too**, confirming finding 3 of the main report at a finer grain.

---

### A.1 Near-repeat questions (TF-IDF similarity, hand-calibrated)

**Method.**
- **Text cleaning.** Each core question's OCR text is cleaned of boilerplate: page footers, "round off to 2 decimal places", "Organizing Institute", option letters, years and similar.
- **Vectors.** Each question becomes two TF-IDF vectors:
  - character 3–5-grams on the text with spaces removed, which copes with OCR-merged words like "Thetransistorisoperatingin";
  - word 1–2-grams.
  - Both use sublinear tf, min_df 2 and max_df 0.4. They are concatenated with weights 0.6/0.4, so the cosine is 0.6·char + 0.4·word.
- **Matching.** For each EE question from year *t*, the script takes its maximum cosine to (i) any EE question from a **strictly earlier** year and (ii) any EC / IN / CE question (core or maths) from a strictly earlier year. There are 1,349 EE questions from 2008 on, and the pool is 4,012 questions from the other papers.
- **No embedding model was used.** Installing one was not worth it for OCR-noisy formula text, so the result is TF-IDF only.

**Calibration.**
- I hand-labelled 48 pairs drawn at random within similarity bands: 30 pairs with an earlier EE question and 18 with an earlier other-paper question, years ≥ 2012.
- The labels were *R* (same problem with new numbers, or near-identical), *C* (same concept, different problem) and *U* (unrelated).
- Truly identical questions with the same numbers essentially never occur. A "repeat" in GATE means the same problem structure with new numbers.

| Max similarity | Pairs | R: true near-repeat | 95% CI (Wilson) | R or C (same concept at least) | Unrelated |
|---|---|---|---|---|---|
| 0.22–0.28 | 8 | **12%** | 2–47% | 75% | 25% |
| 0.28–0.40 | 16 | **50%** | 28–72% | 94% | 6% |
| ≥ 0.40 | 24 | **79%** | 60–91% | 96% | 4% |

- Similarity and the R label are correlated: Spearman 0.45, p = 0.001.
- The few misses at ≥ 0.40 share a *format*, not a problem. Two examples:
  - assertion–reason questions;
  - "which filter is this" asked once from H(s) and once from a circuit.
- Below 0.22 (35% of questions), the precision is taken as 0. This is conservative.
- **Two ways to count repeats:**
  - **"Strong hit"** = similarity ≥ 0.40. This is high precision but misses many.
  - **"Expected near-repeat"** = each question weighted by its band's precision. This is unbiased if the calibration holds.

**Per year, 2016–26.** "Hit" means similarity ≥ 0.40. Each mark is a per-paper value.

| Year | Hit vs earlier EE | Hit vs EC/IN/CE | Hit vs any | Expected near-repeat share | **Expected repeat marks** | Strong-hit marks |
|---|---|---|---|---|---|---|
| 2016 | 5.5% | 3.6% | 7.3% | 21% | 17.8 | 6.0 |
| 2017 | 2.7% | 2.7% | 5.5% | 23% | 19.5 | 4.5 |
| 2018 | 7.3% | 7.3% | 12.7% | 26% | 19.9 | 10.0 |
| 2019 | 10.9% | 5.5% | 14.5% | 30% | 25.7 | 13.0 |
| 2020 | 5.5% | 0% | 5.5% | 15% | 13.5 | 5.0 |
| 2021 | 3.6% | 9.1% | 10.9% | 24% | 19.5 | 9.0 |
| 2022 | 10.9% | 5.5% | 12.7% | 29% | 24.8 | 11.0 |
| 2023 | 0% | 3.6% | 3.6% | 22% | 19.8 | 3.0 |
| 2024 | 10.9% | 10.9% | **18.2%** | **38%** | **33.0** | **16.0** |
| 2025 | 3.6% | 3.6% | 5.5% | 27% | 22.8 | 4.0 |
| 2026 | 3.6% | 1.8% | 5.5% | 22% | 18.5 | 4.0 |
| **Mean** | 5.6% | | **8.8%** | **25%** | **21.3** | **7.8** |

- **PYQ coverage value: ≈ 21 marks per paper** (85-mark core) come from questions that are near-repeats of an earlier PYQ.
  - The year-to-year bootstrap 95% CI is 18.6–24.4.
  - Allowing for the calibration uncertainty as well (Beta posterior per band), it is **15–31**.
  - The 2022–26 mean is 23.8.
  - About **8 marks** per paper are strong, unmistakable re-runs.
- **Other papers add real coverage.** EC/IN/CE PYQs raise the strong-hit share from 5.6% (EE only) to 8.8%, which is +3.2 points, about 57% more.
  - The extra hits are almost all in Maths, S&S, Control and Digital. These share a syllabus with EC/IN.
  - There are none in PS, Machines, PE or EMF.
- **Trend:**
  - 2016–26 shows no trend: Kendall τ = −0.08 (p = 0.75) for the strong-hit share, and τ = +0.22 (p = 0.35) for expected marks.
  - Over 2010–26 a logit of hit on year *is* positive (+0.094 per year, p = 0.005). Adding log(size of the earlier-PYQ archive) absorbs it completely: archive b = +2.6 (p = 0.004), year b = −0.15 (p = 0.09).
  - **So repeats rise only because there are more old questions to resemble, not because the setters copy more.** 2024 was an outlier year for recycling.

**By subject, 2016–26.** Subjects differ: χ² = 28.4, df 10, p = 0.002.

| Subject | Questions | Strong hit (any) | Expected near-repeat share | Expected repeat marks per paper | Share of subject's marks |
|---|---|---|---|---|---|
| Control | 60 | 15.0% | **34%** | 2.4 | 34% |
| S&S | 83 | 14.5% | **33%** | 3.1 | 32% |
| Maths | 107 | 16.8% | **29%** | **3.8** | 31% |
| Digital | 31 | 16.1% | 26% | 0.9 | 23% |
| PS | 75 | 6.7% | 25% | 2.1 | 25% |
| Machines | 93 | 5.4% | 22% | 2.7 | 24% |
| Circuits | 77 | 3.9% | 21% | 1.9 | 21% |
| PE | 71 | 2.8% | 20% | 1.9 | 22% |
| Analog | 61 | 3.3% | 17% | 1.2 | 16% |
| EMF | 31 | 3.2% | 17% | 0.8 | 20% |
| Measurements | 26 | 3.8% | 17% | 0.5 | 19% |

**Topics that recycle most** (≥ 8 questions, 2016–26; expected near-repeat share): **Control: Block diagram / SFG / TF 43%** (1.0 mark per paper) · Control: Frequency response 41% · S&S: Fourier 40% · Maths: Linear algebra 37% (1.2 marks per paper) · Digital: Boolean / logic 35% · Circuits: Network theorems 33% · PS: Faults 33% · Maths: Probability 33% · Machines: DC machines 33% · S&S: LTI basics 31% (**2.2 marks per paper, the largest single source**).

**Topics that recycle least:** Circuits: AC steady state (7%) · Digital: Sequential (6%) · Measurements: Errors / CRO (6%) · Circuits: Three-phase (9%) · Analog: Diodes (12%) · PE: Power devices (14%) · EMF: Electrostatics (15%). For these, PYQs teach the method but don't give the question.

**Top recycled question families.** Connected components of the similarity graph over EE + EC/IN/CE with an edge at ≥ 0.40, keeping only families with EE questions in ≥ 2 distinct years. There are 38 families, 11 of them in ≥ 3 years.

| # | Family (my name) | EE years | Other-paper twins |
|---|---|---|---|
| 1 | Identify the filter type (LP/HP/BP/notch) from H(s) or a circuit | 2008, 2011, 2016, 2019, 2022 | 9 |
| 2 | Range of K for closed-loop stability (Routh) | 2009, 2014, 2016, 2022 | 6 |
| 3 | Max/min of a polynomial on an interval | 2012, 2014, 2016, 2018 | 6 |
| 4 | Classify a system (linear / time-invariant / causal / stable) | 2012, 2016, 2021, 2024 | 7 |
| 5 | Generator sequence reactances → LG fault current / neutral reactance | 2014, 2017, 2018, 2019 | 0 |
| 6 | 1-φ converter with ripple-free current: input PF, harmonic ratio | 2008, 2014, 2024 | 0 |
| 7 | Steady-state error of a unity-feedback system | 2011, 2014, 2018 | 2 |
| 8 | Laplace transform of e^{at}·sin ωt | 2014, 2015, 2016 | 2 |
| 9 | Normalising constant of a pdf | 2014, 2016, 2022 | 3 |
| 10 | Read a K-map | 2016, 2017, 2019 | 0 |
| — | Two-year pairs, each repeated with new numbers | | |
| | Autotransformer kVA rating | 2014, 2026 | |
| | DC shunt motor no-load speed | 2017, 2019 | |
| | Induction-motor starting current from equivalent circuit | 2017, 2019 | |
| | Separately excited DC motor torque / speed | 2014, 2018 | |
| | Governor load sharing between two units | 2017, 2022 | |
| | Asymptotic Bode plot → transfer function | 2016, 2026 | |
| | Size of the NR load-flow Jacobian | 2016, 2017 | |
| | Cascade of discrete-time LTI systems | 2013, 2021 | |
| | Controllability / observability | 2013, 2014 | |
| | 8085 program trace | 2014, 2020 | |
| | Coin tossed until the first head | 2012, 2021 | |

*How to use it:* all PYQs in Control, S&S, Maths and Digital, **plus the EC/IN PYQs for those four**, are the highest-yield practice set. Their near-repeat share (29–34%) is about twice that of Analog, EMF or Measurements (≈ 17%).

---

### A.2 Compositional Bayesian forecast of the 2028 paper

**Data.** There are 28 papers (sessions), 2007–26. Each gives the count of core questions in each of 55 topics, and for each subject its share of the 85 marks.

**Models.**
- **M1, Dirichlet-multinomial (DM) over the 55 topics.** Question counts **n**ₚ ~ DM(Nₚ, α).
  - α is fitted by weighted maximum likelihood using Minka's fixed point.
  - Paper weights are λ^(age) / (sessions that year), so each year counts once and older years are discounted.
  - Parameter uncertainty comes from a Bayesian bootstrap over papers: Exp(1) weights, 40 refits.
  - The predictive is p ~ Dir(α), then 25 one-mark and 30 two-mark questions ~ Multinomial(p).
- **M2, hierarchical.**
  - **Subject layer:** the centred log-ratio of the 11 subject shares ~ N(μ, Σ). μ is the discounted mean. Σ is the weighted covariance with Ledoit-Wolf shrinkage to its diagonal, so the trade-offs between subjects (Analog–Maths, EMF–Measurements, …) are kept. Parameter uncertainty is μ ~ N(μ̂, Σ/n_eff).
  - **Topic layer:** within each subject, a DM over its topics, fitted the same way.
  - The draws are converted to whole 1- and 2-mark questions per topic.
- **Self-check.** The DM fit recovers simulated proportions (4 categories, 400 papers) to within 0.03.

**Back-test.** Rolling origin: forecast each year 2016–26 from data up to *t*−2, the same horizon as 2027 → 2028. A target year with *k* sessions is compared with the mean of *k* simulated papers. The baselines are the 10-year mean and EWMA(α = 0.2), each using its historical values as an ensemble for the CRPS.

| Level | Model | MAE (marks) | **CRPS** | 80% interval coverage |
|---|---|---|---|---|
| Subject | **M2, λ = 0.85** | 1.71 | **1.21** | 84% |
| Subject | M2, λ = 0.93 | 1.72 | 1.22 | 85% |
| Subject | M1, λ = 0.85 | 1.71 | 1.26 | 98% (too wide) |
| Subject | EWMA 0.2 | 1.73 | 1.29 | 66% (too narrow) |
| Subject | 10-year mean | 1.77 | 1.32 | 76% |
| Topic | **M2, λ = 0.93** | 1.00 | **0.661** | 94% |
| Topic | M1, λ = 0.93 | 0.99 | 0.665 | 94% |
| Topic | 10-year mean | 1.00 | 0.713 | 88% |
| Topic | EWMA 0.2 | 1.01 | 0.726 | 82% |

- **The mean forecast cannot beat a simple average**, consistent with §3 of the main report (topic MAE 0.997 there).
- **The distribution is much better.** M2 vs the 10-year mean has lower CRPS in **11 of 11 years** at topic level (mean −0.052, s.e. 0.008; Wilcoxon p = 0.001) and in 10 of 11 at subject level (−0.104, s.e. 0.028; p = 0.007).
- The discount barely matters between λ = 0.85 and 1.0. **λ = 0.93 (half-life ≈ 10 years)** was chosen because it is best at topic level and within 0.5% of best at subject level.
- Topic intervals over-cover a little because many topics have 0 marks and the interval then includes 0.

**2028 posterior predictive by subject.** M2, λ = 0.93, 20,000 simulated papers.

| Subject | Mean | 80% interval | 2016–26 avg | P(≥ x) | P(≤ 2) |
|---|---|---|---|---|---|
| Maths | **12.1** | 9–14 | 12.5 | P(≥ 14) = 37% | 0% |
| Machines | **10.9** | 8–14 | 11.3 | P(≥ 12) = 33% | 0% |
| S&S | **9.4** | 6–14 | 9.5 | P(≥ 10) = 38% | 0% |
| Circuits | **9.3** | 6–14 | 9.1 | P(≥ 10) = 37% | 0% |
| PS | **8.9** | 6–11 | 8.7 | P(≥ 10) = 27% | 0% |
| PE | **8.4** | 6–11 | 8.5 | P(≥ 10) = 20% | 0% |
| Control | **7.5** | 6–9 | 7.2 | P(≥ 8) = 55% | 0% |
| Analog | **7.1** | 3–11 | 7.6 | P(≥ 10) = 17% | 0% |
| Digital | **4.3** | 3–6 | 3.8 | P(≥ 4) = 45% | 2% |
| EMF | **3.7** | 0–8 | 3.9 | P(≥ 6) = 22% | **25%** |
| Measurements | **3.5** | 0–6 | 2.9 | P(≥ 4) = 26% | **20%** |

**Against the EWMA forecast in §3 of the main report:**
- The EWMA had Maths 13.6, Control 6.0, Digital 2.6 and Measurements 1.9. M2 pulls these back towards their long-run means.
- All the differences are within one back-test MAE (≈ 1.7 marks), so neither forecast should be read to better than ±2 marks.
- EMF and Measurements are the only subjects with a real chance (20–25%) of being nearly absent.

**2028 posterior predictive, top topics** (mean marks; 80% interval; P(≥ 2 marks); P(≥ 4)):

| Topic | Mean | 80% | P(≥ 2) | P(≥ 4) |
|---|---|---|---|---|
| S&S: Signal basics & LTI | 6.7 | 3–10 | 98% | 89% |
| Circuits: Network theorems & DC | 3.7 | 1–7 | 83% | 48% |
| Maths: Calculus | 3.4 | 1–6 | 81% | 45% |
| Machines: Induction | 3.3 | 1–6 | 79% | 42% |
| Machines: Transformers | 3.3 | 1–6 | 79% | 42% |
| Analog: BJT & MOSFET | 3.3 | 0–6 | 77% | 39% |
| Maths: Linear algebra | 3.2 | 0–6 | 78% | 40% |
| Control: Block diagram / SFG / TF | 3.0 | 0–6 | 77% | 37% |
| EMF: Electrostatics | 2.6 | 0–6 | 65% | 22% |
| PS: Per-unit, Ybus, load flow | 2.6 | 0–5 | 69% | 29% |
| Machines: Synchronous | 2.2 | 0–5 | 61% | 23% |
| PE: DC-DC converters | 2.2 | 0–5 | 62% | 21% |
| PE: Phase-controlled rectifiers | 2.1 | 0–5 | 61% | 21% |
| Circuits: AC steady state | 2.1 | 0–5 | 59% | 21% |
| Digital: Boolean & logic | 2.1 | 0–5 | 59% | 16% |
| PS: Transmission lines | 2.0 | 0–4 | 59% | 19% |
| PE: Power devices | 1.9 | 0–4 | 57% | 18% |
| PS: Faults | 1.9 | 0–4 | 56% | 17% |
| Machines: DC | 1.9 | 0–4 | 55% | 17% |
| Maths: Probability | 1.9 | 0–4 | 55% | 17% |
| S&S: Fourier | 1.9 | 0–4 | 54% | 17% |

The full 55-topic table is in `adv_A/a2_topics_2028.csv`. Eleven topics have a mean below 0.6 marks:
- Control compensators;
- Measurements: power & energy, and instrument transformers;
- Circuits: coupled circuits;
- PE: drives;
- Maths: numerical methods;
- Machines: special;
- EMF: Maxwell's equations;
- Digital: combinational;
- S&S: sampling, and Z-transform (as separate tags).

**Joint scenarios** (from the same 20,000 joint draws):

| Scenario | P |
|---|---|
| Analog ≥ 10 **and** Maths ≤ 11 | **11.9%** (8.1% if the two were independent, so the trade-off is real) |
| Analog ≥ 10 **or** Maths ≥ 10 | 89.5% |
| Maths + Analog ≥ 22 | 24.6% |
| EMF ≥ 6 and Measurements ≤ 2 | 7.3% |
| Digital + Measurements ≤ 5 | 13.6% |
| Machines ≤ 8 and PE ≥ 10 | 4.9% |
| Maths + Machines + S&S + PE + PS ≥ 50 | 52.5% |
| Control + S&S ≥ 18 | 35.2% |
| Any single subject ≥ 16 | 21.4% |

**How well the model keeps the trade-offs between subjects.** Predictive correlation of single-paper subject marks vs the historical correlation of year means:

| Pair | Predictive | Historical |
|---|---|---|
| Analog–Maths | −0.33 | −0.66 |
| EMF–Measurements | −0.24 | −0.64 |
| Digital–PE | −0.30 | −0.52 |

The signs match. The predictive values are weaker because a single paper adds counting noise and Ledoit-Wolf shrinks the covariance.

---

### A.3 Topic portfolio: hours that maximise P(total ≥ 65)

**Assumptions** (all stated by the brief; change them in `a3_portfolio.py`):
- **Full-preparation hours per topic.**
  - Subject hours are Maths 90, Circuits 90, S&S 70, Control 70, Machines 110, PS 100, PE 70, Analog 70, Digital 50, EMF 45, Measurements 40, GA 50. The total is 855 h.
  - Each subject's hours are split across its topics in proportion to the topic's share of the subject's 2016–26 marks.
  - Each topic gets **at least 3 h**, and the subject total is kept fixed.
- **Solve rate.**
  - The learning curve is p(h) = 0.9·(1 − e^(−h/τ)) with τ = full hours / 2.3, so p = 0.81 at full hours.
  - GA uses p(h) = 1 − e^(−2.3h/50), so p = 0.9 at 50 h. GA is always 15 marks (5 × 1 + 5 × 2).
- **Silly errors** are 7% of solved questions.
  - On an MCQ a silly error costs ⅓ of the marks. The MCQ share is taken from each topic's 2016–26 history.
  - Unsolved questions are left blank, so nothing is lost on them.
- **Paper.** The 2028 paper is drawn from the A.2 joint predictive (question counts per topic, so the covariances between subjects are respected).
  - 6,000 draws are used to optimise and 14,000 fresh draws to evaluate by exact Monte Carlo, simulating every question.
  - The optimiser maximises a normal approximation of P(≥ 65) with analytic gradients (SLSQP). The approximation is within 0.01 of the exact Monte Carlo value.

**Efficient frontier.** Exact Monte Carlo on held-out draws.

| Hours | Policy | Mean | SD | 10th percentile | **P(≥ 65)** | **P(≥ 60) (EWS)** |
|---|---|---|---|---|---|---|
| 500 | (a) proportional | 62.0 | 6.5 | 53.3 | 34% | 64% |
| 500 | (b) max E[marks] | 63.6 | 6.3 | 55.7 | 43% | 72% |
| 500 | (c) max P(≥ 65) | 63.5 | 6.4 | 55.3 | 42% | 72% |
| 650 | (a) | 69.2 | 6.2 | 61.3 | 77% | 93% |
| 650 | (b) | 70.3 | 6.1 | 62.3 | 82% | 95% |
| 650 | (c) | 70.2 | 6.1 | 62.3 | 81% | 95% |
| **800** | (a) | 74.0 | 5.9 | 66.3 | 93.8% | 98.9% |
| **800** | (b) | 74.7 | 5.9 | 67.0 | 95.0% | 99.2% |
| **800** | **(c)** | **74.8** | 5.9 | 67.0 | **94.8%** | 99.1% |
| 800 | (c′) max P(≥ 60) | 74.9 | 5.9 | 67.3 | 95.2% | 99.3% |
| 1000 | (a) | 78.1 | 5.6 | 70.7 | 98.7% | 99.9% |
| 1000 | (b) / (c) | 78.6 | 5.5 | 71.3 | 99.1% | 99.9% |

- **The target is met.** About 74 raw with ≥ 65 in most papers needs **≈ 700 h of effective study** (interpolating between 81% at 650 h and 95% at 800 h). That is under the curve assumptions, and with hours counted as effective, as the curves assume.
- 800 h gives a margin of about one silly-error-rate's worth. The 10th-percentile paper still scores 67.
- **(c) ≈ (b).**
  - When the expected score (≈ 75) is well above the target, P(≥ 65) is maximised by maximising the mean.
  - Variance is dominated by your own question-level luck (SD ≈ 5.9), which hour shifts can't reduce.
  - The P-optimal and E-optimal plans differ by < 1 h per topic. The Monte Carlo s.e. of P is 0.002.
- **Re-allocating beats working harder at the margin.** Going from (a) to (b) at 650 h is worth +1.1 marks and +5 points of P(≥ 65), for free.

**Hours per subject at 800 h.** (c) is the P(≥ 65) optimum.

| Subject | Full | (a) proportional | (c) P(≥ 65), 800 h | (c) at 650 h | (c) at 500 h |
|---|---|---|---|---|---|
| GA | 50 | 47 | **72** | 63 | 53 |
| Maths | 90 | 84 | **92** | 76 | 60 |
| S&S | 70 | 65 | **69** | 57 | 45 |
| PE | 70 | 65 | **68** | 56 | 43 |
| Machines | 110 | 103 | 97 | 78 | 59 |
| Circuits | 90 | 84 | 81 | 65 | 49 |
| PS | 100 | 94 | 84 | 66 | 49 |
| Control | 70 | 65 | 64 | 52 | 40 |
| Analog | 70 | 65 | 63 | 50 | 38 |
| Digital | 50 | 47 | 41 | 32 | 24 |
| EMF | 45 | 42 | 37 | 29 | 21 |
| Measurements | 40 | 37 | 33 | 26 | 19 |

**Topics the optimum underweights.** Hours under (c) at 800 h, against (a):

| Topic | (c) | (a) | (c)/(a) |
|---|---|---|---|
| S&S: Z-transform | 0.6 h | 2.8 h | **0.22** |
| S&S: Sampling | 1.4 | 2.8 | 0.50 |
| Digital: Combinational | 1.6 | 2.8 | 0.58 |
| Machines: Special / energy conversion | 3.0 | 4.1 | 0.72 |
| Measurements: Power & energy | 4.4 | 5.9 | 0.75 |
| EMF: Maxwell's equations / waves | 2.3 | 2.9 | 0.78 |
| Circuits: Three-phase | 8.0 | 10.2 | 0.79 |
| Measurements: Instrument transformers | 2.2 | 2.8 | 0.80 |

- At 500 h it **drops** Z-transform (0 h) and almost drops Sampling (0.3 h) and Combinational (0.6 h).
- **Nothing large is ever dropped.** Every topic worth ≥ 1 mark keeps ≥ 85% of its proportional hours at 800 h.

**Topics the optimum overweights** (ratio > 1.1):
- **GA ×1.54.** GA is 15 sure marks, and at 24.5 marks per 100 h at full preparation it is by far the best rate.
- S&S Laplace ×1.22, Differential equations ×1.16, Fourier ×1.15, Linear algebra ×1.13, PE Power devices ×1.13, Probability ×1.12, S&S LTI ×1.11.
- All of these score more than 10 marks per 100 h. Digital Boolean, EMF Electrostatics and PS load-flow score about 6.

**Hedging pairs.** These are the most negative covariance contributions to score variance under (c), in marks²:

| Pair | 2·cov | Correlation |
|---|---|---|
| Analog–Circuits | −3.6 | −0.34 |
| Circuits–EMF | −2.8 | −0.29 |
| Analog–Maths | −2.7 | −0.33 |
| Circuits–S&S | −2.1 | −0.24 |
| Machines–S&S | −1.9 | −0.23 |
| Control–EMF | −1.7 | −0.29 |

- The hedges cancel almost all of the composition risk. The mix-driven score SD is **0.27** marks with joint draws.
- **Leave a hole and the hedge breaks.** Results at 800 h, with the skipped subject's hours spread over the rest:

| Skip | Mean | Composition SD | P(≥ 65) | P(≥ 60) |
|---|---|---|---|---|
| none | 74.7 | 0.27 | 94.8% | 99.2% |
| EMF | 73.0 | 2.29 | 90.7% | 98.1% |
| Measurements | 73.2 | 1.57 | 91.6% | 98.4% |
| Digital | 72.7 | 1.27 | 90.8% | 98.3% |
| Analog | 71.0 | **2.38** | 84.6% | 96.4% |
| Maths | 67.7 | 1.76 | **70.4%** | 91.3% |

  EMF costs only 1.7 marks on average but adds ±2.3 marks of paper risk, because a 25% chance of a near-empty EMF paper is offset by a 22% chance of ≥ 6 marks. **Don't skip the small volatile subjects (EMF, Measurements). Underweight them modestly.**

---

### A.4 Latent concept clusters across subjects (NMF)

**Method.**
- **Corpus.** All core and maths questions from EE (1,433), EC (1,588) and IN (1,156), 4,177 in all.
- **Cleaning.** OCR boilerplate is removed and only letters are kept. TF-IDF uses word 1–2-grams, English plus exam stop-words, min_df 5, max_df 0.25, and sublinear tf. This gives 2,698 terms.
- **NMF** (nndsvda, Frobenius) for k = 15–40, scored three ways:

| k | Reconstruction error | Mean NPMI (top 10 terms) | Seed stability (best-match cosine) |
|---|---|---|---|
| 15 | 60.9 | 0.228 | 0.86 |
| **20** | 60.2 | **0.224** (median **0.230**) | 0.90 |
| 25 | 59.6 | 0.175 | 0.92 |
| 30 | 59.1 | 0.150 | 0.91 |
| 35 | 58.6 | 0.163 | 0.93 |
| 40 | 58.1 | 0.135 | 0.90 |

- **k = 20 was chosen.** Reconstruction error has no elbow. Coherence is flat from 15 to 20 and falls steadily after. k = 20 has the best median coherence and more granular clusters than 15.
- Subjects are the EE-classifier labels (`eesub`), which were also applied to EC and IN questions.
- Marks are fractional: each EE question's marks are split by its normalised NMF loadings. The total is 84.9 of 85 per paper.

| # | Cluster (my name ← top terms) | EE marks per paper, 2016–26 | Labelled subjects (≥ 10% of weight) | Effective subjects (2^entropy) |
|---|---|---|---|---|
| 16 | **Motors: speed / torque / armature** ← motor, speed, rpm, armature, torque, induction | 8.1 | Machines 52%, Circuits 15% | 5.2 |
| 4 | **AC power, power factor, 1-φ/3-φ loads, transformers** ← power, load, phase, power factor, transformer | **8.0** | **Circuits 20%, Machines 17%, PS 16%, Measurements 16%** | **7.9** |
| 14 | **Ideal-element circuits: op-amp / diode / switch / logic** ← circuit ideal, opamp, switch, diodes, logic | 7.0 | Circuits 38%, Analog 31%, Digital 17% | 4.8 |
| 17 | **Current in networks: sources, inductors** ← current, amperes, source, inductor | 6.2 | Circuits 36%, Analog 24%, Measurements 10% | 6.3 |
| 10 | **Fields and charges** ← electric field, charge, plane, vector, wave, magnetic | 5.6 | EMF 33%, Analog 21% (EC device physics), S&S 10% | 7.3 |
| 12 | **Lines, impedance, buses, faults** ← transmission line, impedance, bus, sequence, fault | 4.9 | PS 42%, Circuits 15%, Digital 13% | 6.4 |
| 11 | **LTI systems and impulse response** ← time invariant, linear, impulse response, discrete time | 4.4 | S&S 67% | 3.6 |
| 19 | **Complex plane and contour integrals** ← integral, complex plane, contour, circle, clockwise, line integral | 4.3 | **Maths 29%, Control 23%, Digital 13%, S&S 12%** | 7.1 |
| 13 | **Steady state and state space** ← steady state, state space, state error, step | 4.2 | **Circuits 22%, S&S 20%, Control 19%, Digital 16%** | 7.6 |
| 5 | **Input/output and logic** ← output, input, logic, bit, output voltage | 4.1 | Digital 32%, Analog 21%, S&S 21% | 6.2 |
| 9 | **Matrices: eigenvalues, rank, determinant** ← matrix, eigenvalues, identity, determinant, rank | 3.9 | **Maths 24%, S&S 16%, PS 12%, Control 11%** | **8.3** |
| 1 | **Feedback loops** ← loop, feedback, closed loop, unity, open-loop gain | 3.4 | Control 59%, Analog 11% | 4.3 |
| 0 | **Voltage sources, transistors, amplifiers** ← voltage, source, transistor, diode, gain, amplifier | 3.4 | Analog 48%, Circuits 24% | 4.9 |
| 8 | **Transfer function and Bode** ← transfer function, plot, bode, step function, minimum | 3.2 | **Control 40%, S&S 25%, Digital 17%** | 5.1 |
| 15 | **Probability and random variables** ← random variable, probability, density, independent | 2.9 | Digital 22%, Maths 20%, S&S 15%, Measurements 11% | 8.2 |
| 6 | **Fourier / Laplace transforms** ← fourier transform, laplace transform, discrete, sequence | 2.8 | S&S 81% | 2.4 |
| 18 | **Two-port networks and parameters** ← port network, parameter, impedance, ohms | 2.5 | Circuits 55%, Analog 11% | 4.9 |
| 2 | **Sinusoids** ← sin, cos, signal cos | 2.4 | S&S 46%, Circuits 18% | 5.7 |
| 3 | **Differential equations with initial conditions** ← differential equation, solution, initial conditions | 2.0 | **S&S 29%, Maths 24%, Analog 13%, Control 11%** | 7.1 |
| 7 | **Filters** ← filter, low pass, high pass, band, frequency, kHz | 1.7 | S&S 53%, Analog 12% | 5.2 |

- The clusters are stable: the 20 topic-term vectors from a different random start match these with a mean best cosine of 0.90.
- The year-to-year SD of cluster marks is 0.7–1.7.
- Some clusters show up in odd subjects (Probability in "Digital", Fields in "Analog"). That is the EE classifier labelling EC/IN questions, such as random processes and semiconductor fields. The *spanning* is still real.

**Study blocks.** Each block covers several labels at once. The marks are EE marks per paper, 2016–26, from the clusters.

| Block | Clusters | Labels it covers | ≈ Marks per paper |
|---|---|---|---|
| **B1. Complex-frequency toolkit**: s-plane, Laplace / Fourier, TF and Bode, filters, ODEs with ICs | 8, 6, 19, 7, 3 | Control, S&S, Maths (complex, ODE), Circuits transients | **≈ 14** |
| **B2. AC power and three-phase systems**: phasors, PF, 3-φ loads, wattmeters, transformers, lines and faults | 4, 12 | Circuits, Machines, PS, Measurements | **≈ 13** |
| **B3. Circuit-element analysis**: KCL/KVL with ideal diodes, op-amps, switches, transistors | 14, 17, 0 | Circuits, Analog, Digital | ≈ 17 (mostly already one block in coaching) |
| **B4. Time-domain signals and state**: LTI properties, impulse / step response, steady state, state space | 11, 13, 2 | S&S, Control, Circuits | ≈ 11 |
| **B5. Matrices everywhere**: eigenvalues, rank, two-port matrices, Ybus, state matrices | 9, 18 | Maths, Circuits, PS, Control | ≈ 6 |
| B6. Probability | 15 | Maths (EC/IN add S&S-style random processes) | ≈ 3 |

The practical gains:
- **B1 and B5 are taught in 3–4 separate courses but are one skill.**
- Doing linear algebra together with two-ports, Ybus and state space, and complex variables together with Nyquist and Laplace, avoids re-learning each later.
- Doing B2 as one block covers most of Measurements' power and meter questions on the way.

---

### A.5 Survival analysis of microtopic reappearance

**Data.**
- `microtopics.py` rules give 183 microtopics. They match 1,263 of 1,436 core questions; the 12% left over are figure-only "Other" questions and are excluded.
- A microtopic "appears" in a year if it is in any session that year. Rates are counted in **single-paper units**: the share of the year's sessions that asked it. This way multi-session years (2014–17) don't inflate them.

**Kaplan–Meier.** Gaps to the next appearance, by frequency class (share of years asked, 2007–26). The open gap at 2026 is censored.

| Class | Gaps (events) | S(1) | S(2) | S(3) | S(5) | Median gap |
|---|---|---|---|---|---|---|
| Rare (< 30% of years) | 329 (227) | 0.80 | 0.69 | 0.59 | 0.46 | 5 years |
| Mid (30–60%) | 520 (484) | 0.53 | 0.31 | 0.18 | 0.05 | 2 years |
| Frequent (> 60%) | 99 (97) | 0.28 | 0.07 | 0.02 | 0.00 | 1 year |

**Empirical discrete hazard** h(k) = P(re-asked exactly *k* years after the last time | not before):

| Class | k = 1 | 2 | 3 | 4 | 5+ |
|---|---|---|---|---|---|
| Rare | 0.20 | 0.13 | 0.15 | 0.10 | 0.13 |
| Mid | 0.47 | 0.43 | 0.40 | 0.46 | 0.53 |
| Frequent | 0.72 | 0.77 | 0.67 | (1.00, n tiny) | — |

Within each class the hazard is **flat**, which is the signature of a memoryless (geometric) process. Frequency class explains almost everything.

**Discrete-time logistic hazard.** Data: 2015–26 microtopic-years (n = 2,012), using only years with ≥ 8 years of history so the long-run rate isn't noise. Covariates: logit(long-run rate before *t*), log(exposure = core questions that year / 55), and years since last appearance. SEs are cluster-robust by microtopic.

| Model | AIC | Memory term |
|---|---|---|
| Rate + exposure | **2118.6** | — |
| + log(years since last) | 2119.4 | −0.09 (p = 0.24) |
| + years-since dummies (2, 3, 4+) | 2121.4 | −0.26, −0.19, −0.16 (all p > 0.13); joint Wald χ² = 2.6, **p = 0.45** |

- **Memory is not detectable.** The point estimates are slightly negative: if anything, a microtopic just asked is a bit *more* likely, not less, to come again.
- The rate coefficient is 0.82 (p < 10⁻³⁰) and exposure is 1.08 (p < 10⁻¹⁰).

**Back-test.** Forecast 2018–26 two years ahead from data up to *t*−2, 1,537 microtopic-years.
- For the memory model, the unknown year *t*−1 is integrated out.

| Forecaster | Brier |
|---|---|
| **Long-run rate (2007 → t−2, Jeffreys-smoothed, single-paper units)** | **0.1646** |
| Last-10-year rate | 0.1651 |
| Logistic rate + exposure | 0.1681 |
| Logistic + 10-year rate | 0.1681 |
| Logistic + years-since dummies (memory) | 0.1776 (worse than the base logistic by +0.010, s.e. 0.006) |
| Same-year overall rate (oracle, no microtopic information) | 0.1789 |

The **best model is the plain long-run rate**. Its 2-year-ahead forecast doesn't depend on 2027, because the process is memoryless. The logistic adds nothing (Δ = 0.0037 worse, s.e. 0.0047). The memory model is the worst of the four.

**P(appears in 2028), top 60 microtopics by 2016–26 marks** (long-run rate, single-paper units; the 10-year rate is shown for comparison):

| # | Subject | Microtopic | Marks per paper, 2016–26 | Years asked of 11 | Last asked | **P(2028)** | 10-year rate |
|---|---|---|---|---|---|---|---|
| 1 | S&S | LTI system properties (causal, BIBO, TI, linear) | 2.86 | 10 | 2026 | **0.80** | 0.82 |
| 2 | Control | Transfer function, poles & zeros | 1.41 | 8 | 2026 | **0.75** | 0.64 |
| 3 | Circuits | General circuit solving (figure-based) | 1.05 | 7 | 2026 | **0.71** | 0.59 |
| 4 | Maths | Eigenvalues & eigenvectors, Cayley-Hamilton | 1.14 | 8 | 2026 | **0.67** | 0.68 |
| 5 | Circuits | Switching at t = 0 (RL/RC) | 1.64 | 9 | 2025 | 0.63 | 0.73 |
| 6 | Machines | Speed control & torque | 1.27 | 6 | 2025 | 0.63 | 0.59 |
| 7 | EMF | Capacitance & dielectrics, boundary conditions | 1.14 | 7 | 2026 | 0.57 | 0.59 |
| 8 | Machines | Starting, speed control & braking | 1.36 | 8 | 2026 | 0.56 | 0.64 |
| 9 | Machines | Excitation, V-curves & power factor | 1.18 | 7 | 2024 | 0.54 | 0.55 |
| 10 | Maths | Determinant, inverse & special matrices | 1.36 | 8 | 2026 | 0.52 | 0.77 |
| 11 | Maths | Distributions (binomial, Poisson, normal, …) | 0.64 | 5 | 2025 | 0.52 | 0.41 |
| 12 | PS | Ybus / Zbus formation | 0.86 | 7 | 2025 | 0.52 | 0.68 |
| 13 | Machines | Equivalent circuit & OC/SC tests | 1.09 | 7 | 2026 | 0.51 | 0.59 |
| 14 | Maths | Contour integrals & residues | 0.95 | 7 | 2026 | 0.51 | 0.59 |
| 15 | Maths | ODE: general / initial-value problems | 0.82 | 6 | 2025 | 0.51 | 0.45 |
| 16 | Measurements | Meter readings for non-sinusoidal waveforms | 0.64 | 6 | 2025 | 0.51 | 0.45 |
| 17 | PS | Per-unit system | 0.59 | 5 | 2024 | 0.51 | 0.45 |
| 18 | Analog | Inverting / non-inverting / summing amplifiers | 0.91 | 6 | 2025 | 0.50 | 0.50 |
| 19 | PE | CCM / DCM boundary & ripple | 1.14 | 7 | 2026 | 0.49 | 0.59 |
| 20 | PS | Economic dispatch & incremental cost | 0.91 | 7 | 2026 | 0.49 | 0.68 |
| 21 | PS | Load flow (GS, NR, bus types) | 0.91 | 7 | 2025 | 0.49 | 0.59 |
| 22 | Analog | Small-signal model & gain | 0.86 | 6 | 2025 | 0.49 | 0.50 |
| 23 | Digital | K-map & minimisation | 1.09 | 7 | 2026 | 0.48 | 0.55 |
| 24 | Analog | Diode characteristics & models | 0.95 | 5 | 2026 | 0.48 | 0.45 |
| 25 | S&S | Filters & frequency selectivity | 0.59 | 5 | 2025 | 0.48 | 0.41 |
| 26 | PS | Sequence components & networks | 0.55 | 4 | 2026 | 0.48 | 0.41 |
| 27 | Maths | Definite integrals, area & volume | 1.23 | 6 | 2026 | 0.46 | 0.45 |
| 28 | Machines | Construction, windings & general | 0.77 | 5 | 2025 | 0.45 | 0.41 |
| 29 | Circuits | Thevenin / Norton equivalents | 0.73 | 5 | 2026 | 0.44 | 0.45 |
| 30 | Maths | Maxima & minima | 0.68 | 4 | 2024 | 0.44 | 0.32 |
| 31 | Control | Routh-Hurwitz & range of K | 0.68 | 4 | 2025 | 0.44 | 0.41 |
| 32 | EMF | Charge distributions, E-field & Gauss's law | 0.91 | 6 | 2025 | 0.43 | 0.59 |
| 33 | PE | SCR triggering, ratings & snubbers | 0.55 | 3 | 2025 | 0.42 | 0.32 |
| 34 | S&S | Fourier / frequency response (tagged here) | 0.91 | 5 | 2023 | 0.41 | 0.45 |
| 35 | PE | Buck converter / chopper | 0.91 | 5 | 2025 | 0.40 | 0.50 |
| 36 | Control | Second-order specs | 0.82 | 7 | 2026 | 0.40 | 0.55 |
| 37 | PE | Square-wave inverters & harmonics | 0.64 | 4 | 2024 | 0.40 | 0.32 |
| 38 | S&S | Z-transform (tagged here) | 0.55 | 4 | 2026 | 0.40 | 0.41 |
| 39 | Circuits | AC power & power factor | 0.95 | 6 | 2026 | 0.37 | 0.45 |
| 40 | PE | Switching & conduction losses | 0.64 | 6 | 2026 | 0.36 | 0.45 |
| 41 | Digital | Boolean expressions & truth tables | 0.59 | 5 | 2026 | 0.36 | 0.45 |
| 42 | Circuits | Phasor analysis & impedance | 0.50 | 3 | 2020 | 0.36 | 0.23 |
| 43 | Machines | Single-phase induction motors | 0.50 | 5 | 2023 | 0.34 | 0.36 |
| 44 | Machines | Autotransformer & parallel operation | 0.73 | 4 | 2026 | 0.33 | 0.27 |
| 45 | Control | State model & TF, eigenvalues | 0.64 | 4 | 2026 | 0.33 | 0.32 |
| 46 | PS | Unsymmetrical faults (LG, LL, LLG) | 0.64 | 4 | 2023 | 0.33 | 0.27 |
| 47 | PE | Input power factor & harmonics | 0.55 | 4 | 2025 | 0.33 | 0.27 |
| 48 | S&S | Impulse & step response, difference equations | 0.55 | 4 | 2025 | 0.33 | 0.41 |
| 49 | Maths | Random variables: mean, variance, correlation | 0.82 | 6 | 2026 | 0.30 | 0.55 |
| 50 | PE | PWM & modulation index | 0.82 | 6 | 2025 | 0.29 | 0.45 |
| 51 | Circuits | Unbalanced loads, neutral & phase sequence | 0.64 | 4 | 2022 | 0.28 | 0.41 |
| 52 | PS | Line performance (general) | 0.64 | 4 | 2026 | 0.28 | 0.41 |
| 53 | PE | Inverter topologies | 0.50 | 4 | 2026 | 0.28 | 0.27 |
| 54 | Digital | Counters | 0.64 | 2 | 2022 | 0.26 | 0.23 |
| 55 | EMF | Biot-Savart, Ampere & H/B fields | 0.59 | 3 | 2023 | 0.25 | 0.27 |
| 56 | Analog | Rectifiers & filters | 0.68 | 4 | 2023 | 0.24 | 0.32 |
| 57 | S&S | Signal energy, power, periodicity & operations | 0.50 | 4 | 2025 | 0.24 | 0.36 |
| 58 | Machines | Salient pole / two-reaction theory | 0.45 | 3 | 2021 | 0.21 | 0.23 |
| 59 | PE | Uncontrolled (diode) rectifiers | 0.45 | 2 | 2026 | 0.20 | 0.23 |
| 60 | Measurements | DC bridges (Wheatstone, Kelvin) | 0.45 | 3 | 2026 | 0.19 | 0.32 |

- **Sense check.** The expected number of distinct matched microtopics in one 2028 paper is 45.6; the 2018–26 papers averaged 42.0. The rates are slightly high because the 84-question 2007–08 papers inflate them a little.
- For the top 60, the mean P(2028) is 0.43, against an observed 0.46 in 2018–26. The observed figure is biased up because the 60 were picked by recent marks.
- **Reading it:**
  - Only 4 microtopics are better than 2-to-1 to appear.
  - About 26 of these 60 will appear, and which 26 is close to a coin toss for most of them.
  - **So prepare the whole list rather than "predicted" items.** P(2028) is a priority order for revision, not a cut list.

---

### A.6 Caveats

- **OCR text.**
  - Formula-heavy and figure-only questions have little usable text, so A1 *under-counts* repeats in Circuits, Analog and EMF (circuit diagrams) and in A5's "Other".
  - A1 recall is unknown: only precision was calibrated.
  - Below a similarity of 0.22, precision is taken as 0, which is conservative.
  - The 48-pair calibration gives wide band intervals (e.g. 60–91% for ≥ 0.40). The "15–31 marks" range carries this through.
- **Labels.** Subject labels are ≈ 95% right and topic labels 85–90%. EC/IN questions carry the *EE* classifier's labels, so subject spans in A4 are approximate.
- **One labeller.** I labelled the A1 pairs and named the A4 clusters myself. A second labeller would tighten both.
- **A2 composition.**
  - 28 papers is a small sample for an 11-dimensional covariance. Ledoit-Wolf shrinkage makes the predictive trade-offs weaker than the historical ones (−0.33 vs −0.66 for Analog–Maths).
  - The model assumes 2028 keeps the 2010–26 format: 65 questions, 55 core, 25 one-mark and 30 two-mark.
  - A syllabus change breaks it.
- **A3 is only as good as its curves.**
  - Hours, τ and the 0.9 ceiling are assumptions, not measurements. Real solve rates differ by subject and by person.
  - Time pressure, partial knowledge and guessing are ignored.
  - The ≈ 700 h for 90% and the 74.8 mean at 800 h are *upper bounds* under these assumptions. Mocks are the real check.
  - The A3 numbers agree with the reference-plan simulation in §11 of the main report (mean 74.5, P(≥ 65) 94%).
- **A5.**
  - The microtopic keywords are heuristic.
  - The rate model treats microtopics as independent. A paper can't hold all of them, so the joint count is tighter than independent Bernoullis suggest.
  - Memorylessness is tested on 2015–26 data. The power to detect a small effect (a change of ±0.05 in h) is limited.
- **Multiple testing.** A1 subject differences and A2 model comparisons are each a single pre-planned test. The A1 topic ranking is descriptive, so don't over-read differences of a few points.

**Re-run after GATE 2027.** Classify the new paper, then run from `adv_A/` in this order:

```
py -3.13 a1_sim.py
py -3.13 a1_analyze.py
py -3.13 a2_forecast.py
py -3.13 a2_predict.py
py -3.13 a3_portfolio.py
py -3.13 a3_skip.py
py -3.13 a4_nmf.py
py -3.13 a5_survival.py
```

Re-label the A1 pairs if the similarity bands shift. Needs numpy, scipy, pandas, statsmodels and scikit-learn. Run time is about 10 minutes.

**Scripts** (`adv_A/`):

| Script | What it does |
|---|---|
| `common.py` | Loaders and text cleaning |
| `a1_sim.py` | TF-IDF similarity and the calibration sample |
| `a1_analyze.py` | Rates, coverage, trend, families |
| `a2_forecast.py` | DM / logistic-normal models, back-test |
| `a2_predict.py` | 2028 predictive and scenarios |
| `a3_portfolio.py` | Hour optimisation and frontier |
| `a3_skip.py` | Skip-a-subject risk |
| `a4_nmf.py` | NMF clusters |
| `a5_survival.py` | KM, hazard models, P(2028) |
