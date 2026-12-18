# Parts C and D: personal-performance tools and career decision analysis

*Built 18 Dec 2026 for GATE EE 2028 (B.E. EE (Electronics and Power), age 22, CGPA 8.05, General-EWS, working 9:00–6:30).*
*Each assumption is marked **A:**. All money is in ₹ lakh, pre-tax CTC, as a 10-year NPV dated Jul 2028, the same basis as `Strategy/scripts/career/model.py`.*

Files (all in `adv_CD/`):

| File | What it is |
|---|---|
| `tools/gate_tables.py` | Shared tables from the repo: Mq/Mt, score at each AIR for 2022–26, average-year marks↔score, last-round cutoffs (Placement_Tiers §7), cutoff drift N(+27, 50) |
| `tools/mock_tracker.py` + `mock_template.csv` | C1 Kalman tracker of ability from mocks |
| `tools/topic_ability.py` + `attempts_template.csv` + `topic_weights.csv` | C2 hierarchical Rasch model per topic, and the "next topic" ranking |
| `tools/forgetting.py` + `recall_template.csv` | C3 half-life regression on the ✗ log |
| `tools/pace.py` + `pace_template.csv` | C4 Bayesian video pace, finish date and triage size |
| `career_options.py` | D1 real-options value of GATE and D2 tornado/Sobol analysis. It extends `model.py` (exec'd read-only) |
| `d1_out.txt`, `d2_out.txt`, `demo_runs/` | Full outputs behind the tables below |

Python: `py -3.13`, using only numpy, scipy and pandas. **Run any tool with no arguments to get its synthetic demo and self-check.** Every self-check passes as of 18 Dec 2026.

---

## PART C: personal-performance tools

### C1 `mock_tracker.py`: true ability from mock scores (Kalman filter)

**Method**
- **Unit: average-year marks**, meaning marks that would earn the same GATE score in an average 2022–26 paper.
  - When the mock is an official paper (`paper` = year), raw marks become that year's score through `350 + 550(M−Mq)/(Mt−Mq)`. The score is then mapped to average-year marks.
  - A commercial mock adds a per-source offset: `y = ability − offset_source + ε`. The filter estimates the offset whenever official-paper mocks are also logged. **A:** prior offset N(+5, 3²), because commercial series usually score lower.
- **State:** [ability L, learning rate T (marks/week), one offset per commercial source]. The model is a local linear trend with a damped trend, which allows the learning rate to drift. **A:** damping φ = 0.98/week, so the trend's half-life is about 34 weeks. A steep early slope is therefore not extrapolated for a whole year.
- **Noise.** **A:** the sd of mock-to-mock differences is 4.5 marks, so each mock's own noise sd is 4.5/√2 = 3.2. Override with `--diff_sd`.
- **Process noise (A:):** level 0.6 marks/√week and trend 0.03.
- **Priors (A:):** starting ability N(45, 15²), starting learning rate N(0.3, 0.3²) marks/week.
- **Exam-day forecast** (exam assumed 6 Feb 2028, **A:**):
  - Propagate the state to exam day, add one mock's worth of noise, and apply an exam-pressure shift of −1 mark (**A:**).
  - Score → AIR uses a randomly drawn 2022–26 table, with 2022 at half weight.
  - P(seat) compares the score with each course's last-round cutoff plus drift N(+27, 50), using one drift per draw. An EWS candidate's cutoff is min(General, EWS).

**CSV:** `date,source,raw_marks,paper`. Raw marks are after negative marking. Leave `paper` blank for a commercial mock.

**Commands**

```
py -3.13 tools/mock_tracker.py mocks.csv                 # EWS and GEN columns both shown
py -3.13 tools/mock_tracker.py mocks.csv --mqmt 2027=26.0,70.0   # add GATE 2027 once its report is out
```

**Demo** (26 synthetic mocks, Jun 2027 – Jan 2028; true ability rises from 40 to about 72; MadeEasy offset 6):
- **Ability now:** 66.3, 90% band 63.0–69.6, learning rate +0.45/week. MadeEasy offset estimated at +8.3 (sd 1.3).
- **Exam day:** mean 67.6, sd 4.2.
  - P(≥60) = 0.97, P(≥65) = 0.73, P(≥70) = 0.27.
  - AIR median 52 (P10–P90: 21–134).
- **Seats, EWS vs General:**

  | Course | EWS | General |
  |---|---|---|
  | Hyderabad VLSI | 0.99 | 0.61 |
  | Madras EE4 | 0.89 | 0.37 |
  | Madras EE2 | 1.00 | 0.92 |

- **Calibration:** the 90% band covered the truth in 98% of 60 synthetic runs. The band is slightly conservative.

**With only the 3-row template** (one GATE 2023 paper at 44.33 plus 2 commercial mocks): ability 54.5 (50.7–58.4), exam mean 58.0, sd 6.6, P(≥65) = 0.14. Hyderabad VLSI is 0.69 for EWS vs 0.15 for General. **That gap is the EWS effect in seats.**

### C2 `topic_ability.py`: per-topic ability (hierarchical Rasch) and the next topic to study

**Method**
- **Model:** P(correct) = σ(θ_topic − b_item − e_source).
- **Priors:**
  - θ_topic ~ N(θ_global, 1²) and θ_global ~ N(0, 1.5²). Topics with few attempts borrow strength from the others.
  - **There is no public PYQ difficulty data**, so each item's difficulty b_item ~ N(μ_class, 1²) starts at a prior set by class (marks × MCQ/MSQ/NAT) and updates with every attempt. **A:** class means 1-mark MCQ −0.5, 1-mark NAT/MSQ 0, 2-mark MCQ +0.3, 2-mark MSQ +0.7, 2-mark NAT +0.8 logits, each with sd 0.5.
  - The source effect e_source ~ N(0, 0.5²), with PYQ as the reference. This lets EC/IN questions and AI-written twists run harder or easier.
- **Fit:** MAP by L-BFGS, then a Laplace posterior from the analytic sparse Hessian.
- **"Current solve" per topic:** the posterior-predictive chance of solving a *new* item of that topic, weighted to the GATE marks mix. **A:** 30% 1-mark / 70% 2-mark; 45% MCQ, 10% MSQ, 45% NAT. `--timed` counts a correct answer slower than 3 min (1-mark) or 5 min (2-mark) as wrong.
- **Ranking:** gain per hour = forecast topic marks × max(0, target − current solve) / hours.
  - Forecast topic marks = the topic's 2016–26 share within its subject × the guide's §3.2 subject forecast for 2028. These are built from the repo PYQ bank into `topic_weights.csv` (55 topics, 98.2 marks).
  - **A:** target 0.80. **A:** hours = 3 + 2 × marks as a placeholder; **overwrite it with the remaining video + PYQ hours for each topic.**
  - **A:** an untested topic has solve 0.30.

**CSVs**
- Attempt log: `date,topic,qid,correct,time_min,marks,qtype,source`.
- Weights: `topic,subject,forecast_marks,hours,target`.

**Commands**

```
py -3.13 tools/topic_ability.py attempts.csv [--timed]
py -3.13 tools/topic_ability.py --build-weights "<repo>/Strategy/PYQ_Analysis/PYQ_Question_Bank_by_Topic.csv"
```

**Demo** (25 real topics, 500 items, 1,500 synthetic attempts):
- Recovered vs true topic ability: correlation 0.90.
- The class ordering was recovered: 2-mark NAT is harder than 1-mark MCQ.
- **Top of the ranking:** DC-DC (solve 0.23, 2.75 marks → 0.18 marks/h), then Calculus (0.45, 4.17 → 0.13/h).

**Weights from the PYQ bank (top 6):**

| Topic | Forecast 2028 marks |
|---|---|
| GA | 15.0 |
| LTI basics | 7.5 |
| Network theorems | 4.5 |
| Calculus | 4.2 |
| BJT/MOSFET | 3.4 |
| Linear Algebra | 3.3 |

### C3 `forgetting.py`: half-life regression on the ✗ log (Settles & Meeder 2016)

**Method**
- **Model:** p(recall after Δ days) = 2^(−Δ/h), where h = 2^(θ·x).
- **Features x:** 1, √(1 + correct recalls so far), √(1 + failed recalls so far), subject one-hot, cause one-hot (Concept / Formula / Silly-calc / Misread / Slow / Bad-guess).
- **Fit:** Bernoulli log-likelihood (the log-loss form of HLR, which suits 0/1 outcomes) with L2 penalty λ = 0.1, by L-BFGS. Each item's first row is the original ✗; it starts the clock and is not predicted.
- **Output for each item:**
  - its personal half-life;
  - the next due date for target recall 0.85, which is Δ* = 0.234·h;
  - predicted recall at the fixed 1-, 3- and 6-month gaps, for comparison;
  - a "retired" flag at ≥ 3 correct recalls (guide §5.1).

**CSV:** `item,date,correct,subject,cause`.

**Command:** `py -3.13 tools/forgetting.py recalls.csv --target 0.85 --today 2027-05-01`

**Demo** (400 items, about 1,800 recalls):
- The fitted θ recovers the truth: √(1+ok) 2.18 (true 2.2), √(1+fail) −0.49 (−0.6), Silly-calc +0.56 vs Concept −0.47.
- Calibration error is at most 0.05 in every bin.
- **Example (Circuits/Formula): half-life of 4.5, 8.4, 13.7, 20.5 and 29.3 days after 0–4 correct recalls.**
  - At the 0.85 target, the next gaps are 1, 2, 3, 5 and 7 days.
  - At a fixed 30-day gap, recall would be only 0.01–0.49.
  - So **fixed 1/3/6-month gaps suit subject revision, not ✗ items** until the item's half-life passes about 130 days (0.85 recall at 30 days).
- These numbers come from synthetic data. Your own half-lives will replace them after about 30–50 logged recalls; with fewer, the tool warns that the prior dominates.

### C4 `pace.py`: Bayesian video pace, finish date and triage

**Method**
- **Model:** gamma-Poisson with GATE hours as the exposure. Videos in week w ~ Poisson(λ·hours_w).
- **Prior:** λ ~ Gamma with mean 16 videos per 30 h (the plan), weighted as 3 planned weeks (90 h) (**A:**). The posterior is conjugate.
- **Future hours** follow the `proj.py` schedule: 26 h to 3 Jan, 20 h to 31 Mar, 24 h to 9 May 2027, then 30 h.
- **Noise (A:, from proj.py):** utilisation sd 0.15 and 6% lost weeks at 30%. Set `--lost 0` once your history contains real lost weeks.
- **Output:** finish-date P10/P50/P90, P(finish by 31 Oct 2027), and the smallest triage (in steps of 5 videos) that gives P ≥ 0.8. Skimming at 2x costs about half a video, so skimming twice as many videos has the same effect.

**CSV:** `week_start,videos,hours`. `hours` may be blank, in which case the schedule is used.

**Command:** `py -3.13 tools/pace.py pace.csv --done 15 --deadline 2027-10-31 --p 0.8`. Here `--done` counts videos finished before the first logged week.

**Results** (15 videos done before 21 Dec 2026):

| History | Pace (per 30 h) | P50 finish | P(by 31 Oct 2027) | Skip for P ≥ 0.8 |
|---|---|---|---|---|
| None (plan prior only) | 16.0 | 15 Nov 2027 | 0.36 | **110** |
| 3 weeks on plan (14/15/13 at 26–28 h) | 15.7 | 15 Nov 2027 | 0.29 | **90** |
| 3 weeks at the observed ~7/week (20 h) | 13.8 | 3 Jan 2028 | 0.03 | **180** |

**Even exactly on plan, the AI-switch hours dip makes the 31 Oct finish a minority outcome.** The guide's "about 100 videos to triage" (§6.3) is the right size and is the *minimum*. At the observed pace it would be about 180.

---

## PART D: career decision analysis

### How it extends `model.py`
- `career_options.py` exec's `model.py` up to its NPV table, with output silenced, to reuse `psu_cut_marks` (PSU cutoff draws in average-year marks).
- It then rewrites the NPV paths with every input exposed as an argument, using the same formulas: AI X·1.08·(1+g)^t with a 20% squeeze; PSU; M.Tech with stipend, placement and the unplaced fallback.
- **Validation:** with `model.py`'s own distributions, the rewritten paths reproduce its means within 3% (checked by assert):

  | Path | Rewritten | `model.py` |
  |---|---|---|
  | AI, X = 8 / 12 / 18 | 98 / 148 / 222 | 98 / 148 / 221 |
  | PSU | 159 | 159 |
  | Great | 171 | 171 |
  | Good | 88 | 88 |

- **Change for your case:** the PSU's first half-year keeps the *AI* salary X·1.08, not `model.py`'s 4–7 L current job.

### D1 Real-options value of GATE

**Timeline**
1. **Apr 2027:** AI job at X.
2. **Feb 2028:** GATE marks S ~ N(μ_prep, 6), in average-year marks. The category is EWS if X + family income < 8 L, else General.
3. **Jul 2028:** choose the best *available* option by certainty-equivalent (CE) among:
   - stay in AI;
   - IIT Great, if S's score ≥ the Great last-round median (727 General / 663 EWS) + drift;
   - IIT Good (601 / 543) + drift;
   - NIT (**A:** 500 / 461) + drift;
   - PSU, if there is ≥ 1 call (NTPC/POWERGRID/Grid-India/NPCIL cutoffs from `model.py`; EWS 4 marks easier) **and** the call converts to an offer (**A:** 0.65).

**Inputs**
- **A:** by Jul 2028 you know whether your AI track is in the 20% "squeeze" regime. This learning is the true option element.
- Value = CE( E[max over available options] ), and the option value of GATE = that value − CE(AI only).
- **Risk aversion:** CRRA with γ = 0, 1, 2 on the 10-year NPV. CRRA is scale-invariant, so applying it to the annualised equivalent gives the same decisions; the CE simply rescales by the annuity factor.
- **Preparation levels and cost:**

  | Level | Hours | Expected marks |
  |---|---|---|
  | Full | 1,000 | 74 |
  | Medium (**A:**) | 600 | 62 |
  | Light (**A:**) | 300 | 50 |

  Hours are valued at **₹400/h** (**A:**: leisure or side income; roughly the after-tax hourly pay of a 10–12 L job over about 2,400 working hours), with ₹200 and ₹600 as sensitivities. The cost is carried forward ×1.08 to Jul 2028, so full prep costs 4.3 L.
- **A:** family income other than yours = 0. Use `--family F` otherwise. For example, F = 3 means EWS is lost at X ≥ 5.

**Option value vs X: full preparation** (gross = before prep cost, net = after the 4.3 L cost)

| X (L) | Gross γ0 | γ1 | γ2 | **Net γ0** | Net γ2 | Choice: AI / Great / PSU |
|---|---|---|---|---|---|---|
| 4 | 122 | 119 | 116 | **117** | 112 | 0 / 1.00 / 0 |
| 7.9 | 74 | 72 | 70 | **69** | 66 | 0 / 1.00 / 0 |
| 8 (EWS lost) | 72 | 70 | 68 | **67** | 64 | .01 / .98 / .01 |
| 10 | 47 | 46 | 45 | **43** | 40 | .01 / .98 / .01 |
| 12 | 23 | 22 | 21 | **19** | 17 | .01 / .98 / .01 |
| 14 | 9.5 | 10.7 | 12.0 | **5.2** | 7.5 | .80 / .20 / 0 |
| 16 | 6.0 | 6.9 | 7.6 | **1.7** | 3.1 | .80 / .20 / 0 |
| 18 | 2.5 | 2.5 | 2.2 | **−1.8** | −2.3 | .80 / .20 / 0 |
| 20–25 | 0.1 | 0.1 | 0.1 | **−4.2** | −4.4 | 1.00 / 0 / 0 |

**Medium preparation (62 marks), net γ0:** 113 at X = 4 · 67 at 7.9 · **57 at 8.0** · 36 at 10 · 16 at 12 · 5 at 14 · −0.6 at 18.

**Light preparation (50 marks), net γ0:** 79 at 4 · 41 at 7.9 · **26 at 8.0** · 16 at 10 · 6 at 12 · 2 at 14 · −0.5 at 18.

**X at which GATE preparation stops paying (net option value = 0)**

| Prep | ₹200/h | ₹400/h | ₹600/h |
|---|---|---|---|
| Full (1,000 h) | 18.2 L | **17.0 L** (γ1/γ2: 17.2) | 15.7 L |
| Medium (600 h) | 18.4 L | 17.6 L | 16.7 L |
| Light (300 h) | 18.2 L | 17.3 L | 16.3 L |

**What D1 shows**
1. **Below about 13.5–14 L, GATE is worth about 12.3 L of 10-year NPV for every 1 L that X is lower.** The full-prep option is worth 23 L at X = 12 and 47 L at X = 10, against a prep cost of about 4 L. **Prepare fully unless X ≥ about 17 L.**
2. **Between 14 and 18 L the value is pure insurance.** You switch to a Great seat only if your AI track turns out squeezed: P(switch) = 0.20, option value 2.5–9.5 L. Without that learning the value would be 0.
   - Risk aversion **raises** the value in this band: at X = 14 it is 9.5 L at γ0 and 12.0 L at γ2.
   - Elsewhere risk aversion barely matters, because Great and PSU NPVs are less risky than an AI path with a squeeze tail.
3. **The cost of preparation hardly moves the threshold** (15.7–18.2 L across ₹200–600/h). The option value falls steeply in X, so the stakes, not the hours, decide.
4. **The EWS cliff at 8 L:**
   - It costs only **0.6 L** with full prep: at 74 marks you clear Great cutoffs in either category.
   - It costs **8 L** with medium prep and **13 L** with light prep: total value at X = 7.9 vs 8.0 L, so a 7.9 L offer is worth more than an 8.0 L offer.
   - **The less you prepare, the more EWS is worth.** With full prep, don't let EWS drive the salary negotiation. With weaker prep, an offer just under the line (or a joining date that moves FY 2027-28 income below 8 L) is worth up to about 13 L of NPV. Verify how the certificate year is counted (guide §0b).
5. **If X is still unknown** (**A:** lognormal, median 9 L, sd 35%), the expected gross option value of full prep is **57 L**.

**Decision rule**
1. **Prepare fully if X < 17 L.**
2. In Jul 2028, take the best available option whose CE beats AI(X). The single-path CEs (γ0/γ1/γ2) are:

   | Path | CE |
   |---|---|
   | Great | 171 / 168 / 164 |
   | PSU | 163 / 162 / 161 |
   | Good | 88 / 86 / 83 |
   | NIT | 66 / 64 / 61 |
   | AI | 12.3 × X on average (squeezed track 8.8 × X; normal track 13.2 × X) |

3. That gives these switch points:
   - **Great** beats AI if X < 13.9 L before you know your track (13.0 L on a normal track, 19.4 L on a squeezed one).
   - **PSU** beats AI if X < 13.3 L (12.4 L on a normal track, 18.5 L on a squeezed one).
   - **Good** beats AI if X < 7.1 L.
   - **NIT** beats AI if X < 5.4 L.
4. **Good vs PSU: always take the PSU** (see D2).

### D2 Sensitivity: tornado and Sobol

**Setup**
- Each input moves from its P10 to its P90 while the others stay at their medians.
- **Sobol indices:** Saltelli first-order and Jansen total, 8,192 × 17 evaluations, all inputs jointly uncertain.
- **Ranges:** `model.py`'s own ranges, plus these **A:** ranges:

  | Input | Range |
  |---|---|
  | AI squeeze probability | U(.05, .40) |
  | X (comparisons at 12) | U(9, 15) |
  | Stipend | ₹6.2k–18.6k a month |
  | Unplaced pay fraction | 0.4–0.8 |
  | Horizon | 8–20 years (median 14; `model.py` uses 10) |

**Great M.Tech − AI at X = 12** (base +51.5 L; jointly P(Great better) = 0.78)

| Input | P10 → P90 | Swing |
|---|---|---|
| X | +95.7 → +7.3 | 88 |
| AI growth (normal regime) | +86.1 → +7.6 | 79 |
| Great starting salary | +14.2 → +88.7 | 75 |
| Horizon | +18.9 → +83.8 | 65 |
| M.Tech salary growth | +29.9 → +75.3 | 45 |
| AI squeeze probability | +36.5 → +66.4 | 30 |
| Discount rate | +58.4 → +45.4 | 13 |

- **No single input flips this decision.**
- Sobol total indices: AI growth .33, horizon .28, X .26, Great salary .18.

**PSU − AI at X = 12** (base +6.7 L; jointly P(PSU better) = 0.57, a coin flip)

| Input | P10 → P90 | Swing |
|---|---|---|
| X | +49.6 → −36.3 | 86, **flips** |
| AI growth | +41.3 → −37.2 | 79, **flips** |
| PSU later CTC (16–22.5 L) | −22.4 → +35.8 | 58, **flips** |
| Horizon | +17.9 → −28.2 | 46, **flips** |
| AI squeeze probability | −8.3 → +21.7 | 30, **flips** |
| PSU growth | −2.5 → +16.4 | 19, **flips** |

- Sobol total indices: AI growth .42, X .30, horizon .27, PSU CTC .12.

**Good M.Tech − PSU** (base −88 L; P(Good better) = 0.00)
- Largest swings: PSU later CTC 58, Good starting salary 35.
- **Nothing flips it: a PSU offer beats a Good M.Tech in every scenario.**

**Pin these down first.** These are learnable inputs, ranked by total Sobol index summed over the three decisions; the horizon (0.76) and discount rate are preferences, not facts.
1. **Your AI salary-growth track (0.74).** Get the actual hike history of people 2–4 years ahead of you at your target AI employers. Is it 10% or 18% a year, and are entry roles being squeezed?
2. **The PSU's post-probation CTC (0.58).** Get the real CTC of POWERGRID, NTPC and Grid-India E2/E3 hires, from 2024–26 offer letters, not news reports.
3. **X itself (0.56).** Your actual offer, which also settles EWS.

Placement % and stipend hardly matter (swings ≤ 10 L). Don't spend effort refining them.

---

## Caveats
- **The career numbers inherit every `model.py` assumption.** Pre-tax CTC, no tax, no taxable stipend, no M.Tech fees, no AI job after an M.Tech in the AI/VLSI field, and no correlation between an AI squeeze and AI M.Tech placements, which would lower Great's value in exactly the scenario where the option pays.
- **"Great seat" means beating the Great label's median last-round cutoff** (727 General / 663 EWS), not a specific course. Use C1's per-course table for Madras or Hyderabad specifically. P(Great | 74 marks) = 0.98 is therefore optimistic for the top VLSI/AI courses.
- **The 0.65 PSU call-to-offer rate and the NIT cutoffs (500/461) are placeholders (A:).** PSU is rarely chosen in D1 because a Great seat almost always comes with it.
- **The C-tool priors (A:) dominate until data arrives:** about 6 mocks (C1), 20+ attempts per topic (C2), 30–50 recalls (C3), 4–6 weeks of logs (C4). All demo numbers come from synthetic data; none of them describe you yet.
- **Dates:** the exam date is assumed to be 6 Feb 2028. GATE 2027's Mq/Mt are unknown until its report, so pass `--mqmt 2027=Mq,Mt` once it is published.
- **EWS rules** (which financial year counts, and how a salary is counted) must be checked with the issuing authority, as the guide §0b warns.
