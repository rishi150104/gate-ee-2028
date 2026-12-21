# Part E: topic co-occurrence (E4) and question order (E5)

Made on 2026-12-21 from `ocr_text/classified.json` (core EE questions, 25 papers, 2007–2026). Microtopic labels are the same keyword table as `xpaper/micro.py`. Scripts are in `Strategy/scripts/adv_E/`. Every number below is printed by `e4_cooccur.py` or `e5_order.py`.

This adds to `PYQ_Advanced_Statistics.md` §7 (subject pairs) and §8 (format), and to `A_PYQ_Advanced.md` A.5 (reappearance). It does not repeat them.

## E.0 Five findings

1. **Inside one paper, topics don't come in pairs.** Of 946 topic pairs, 9 pass p < 0.01, against 9.5 expected by chance, and none survives the false-discovery correction. Microtopics show the same: 20 of 4,753 pairs pass, against 47.5 by chance, and none survives.
   - The setters fill each subject's quota without linking topics across subjects.
   - **What to do:** a skipped topic costs only its own marks. You can't hedge it by studying a "partner" topic, and leaving two topics doesn't hurt more than their two marks added together.
2. **A 1-mark question this year does not lead to a 2-mark one next year.** Once each microtopic's own base rate is accounted for, the effect is +0.5 percentage points (p = 0.80). Within two years it is −1.0 pp (p = 0.70).
   - The raw rates look like a pattern: a microtopic asked last year gets a 2-mark question 19–30% of the time, against 13% for one not asked. That gap comes entirely from popular microtopics being popular every year.
   - This agrees with A.5: microtopics have no memory. **Rank topics by their long-run rate, not by what came last year.**
3. **Since 2020, every block lists MCQs (and MSQs) first and NATs last.** In 2020–26 the last third of the 2-mark block is 97% NAT and the first third is 1% NAT. For the 1-mark block the figures are 82% and 0%.
   - In 2014–19 the split was looser (73% against 33%).
   - Where the switch happens varies a lot. Of the 30 two-mark questions, 2023 had 21 NATs and 2026 had 9.
4. **Since 2020, subjects have no fixed order, but they do come in runs.** Subject order agreed between papers in 2010–19 (mean Spearman 0.25, p = 0.003), but not in 2020–26 (0.03, p = 0.24).
   - Questions still come in short runs of the same subject: the next question is the same subject 32% of the time, against 9% by chance (p = 0.003).
   - Two things stay roughly stable: **S&S and Maths lean early in a block, and PE leans late.** PE leans late because it is mostly NAT, and NATs come last.
5. **Questions in PS, EMF and Machines are about twice as long to read as Maths.** The median 2-mark question has 78 words in PS, 69 in EMF and 67 in Machines, against 40 in Maths and 43 in Analog.
   - Question length and marks are only weakly linked (Spearman 0.20), so reading length is only a rough guide to working time.
   - **What to do:** budget extra reading time for PS, EMF and Machines 2-markers, and take Maths and Analog 2-markers first when you're picking quick marks.

## E.1 Co-occurrence inside a paper (E4 parts A and B)

**Method:**
- Each paper's core marks are scaled to 85.
- For topics, the statistic is the Spearman correlation of marks per paper. For microtopics, it is the number of papers both appear in.
- The null hypothesis comes from shuffling labels within (subject × marks × era) strata, 2,000 times. This keeps each paper's subject marks, each label's overall frequency, and the era fixed.
- p-values are two-sided, with Benjamini–Hochberg q-values.

**Why era is in the strata:** without it, 311 microtopic pairs pass p < 0.01, against 47.5 expected. Microtopics asked in the same era look linked only because syllabus wording drifts over time. Once era is held fixed, the excess disappears.

| Level | Pairs | p < 0.01 | Expected by chance | q < 0.10 |
|---|---|---|---|---|
| Topics (≥ 10 questions) | 946 | 9 | 9.5 | 0 |
| Microtopics (in 5–20 papers) | 4,753 | 20 | 47.5 | 0 |

The strongest raw topic pairs are listed below only so you don't chase them; none is significant (q ≥ 0.3):

| Pair | ρ |
|---|---|
| Circuits: Two-port vs Digital: Boolean | +0.69 |
| Digital: Boolean vs Maths: Differential equations | +0.66 |
| Circuits: Transients vs Digital: Sequential | −0.65 |
| Machines: Transformers vs PS: Per-unit / Ybus / load flow | −0.58 |

Subject-level trade-offs, such as EMF against Measurements in §7 of the statistics file, are a different question, and this result doesn't contradict them. The topic-level null keeps the subject totals fixed, so it tests only what those totals don't already explain.

## E.2 Escalation from 1-mark to 2-mark (E4 part C)

**Method:**
- A microtopic × year panel: 183 microtopics × 20 years.
- The outcome is whether a 2-mark question appears next year (or within two years).
- The predictors are "asked only as 1-mark in year t" and "asked as 2-mark in year t", with log(number of papers that year) as a control.
- It is a fixed-effects linear probability model, so each microtopic is compared only with itself.
- p-values come from 500 random circular shifts of each microtopic's outcome series. The shift null has the same short-panel bias as the fixed-effects model, so the effects are reported net of that bias.

| Microtopic state in year t | Raw P(2-mark next year), 2014–25 | Net effect (fixed effects) | p |
|---|---|---|---|
| Not asked (n = 1,566) | 12.8% | baseline | |
| 1-mark only (n = 238) | 18.5% | +0.5 pp | 0.80 |
| 2-mark (n = 392) | 30.1% | +0.8 pp | 0.78 |
| Within 2 years: 1-mark only | | −1.0 pp | 0.70 |
| Within 2 years: 2-mark | | −4.4 pp | 0.11 |

**Meaning:** the gaps in the raw column come only from popular microtopics being popular every year. Last year's paper tells you nothing about this year's paper beyond each microtopic's long-run rate.

## E.3 Question order and type (E5)

**Format:** 2010+ papers (22 papers, 1,207 core questions). Position u runs from 0 (the first question of a block) to 1 (the last).

**Mean position of each subject (2020–26):**

| Block | Earliest | Middle | Latest |
|---|---|---|---|
| 1-mark | S&S 0.33, Control 0.43, EMF 0.43, Maths 0.45 | PS, Circuits, Machines, Analog 0.51–0.53 | Meas 0.63, Digital 0.65, PE 0.69 |
| 2-mark | S&S 0.36, Maths 0.43, Analog 0.44 | PS, Digital, Control, Machines, Circuits 0.46–0.54 | EMF 0.55, Meas 0.63, PE 0.73 |

The 2020–26 consensus order is S&S, Maths, Control, Analog, PS, EMF, Circuits, Machines, Digital, Meas, PE. But single papers follow it loosely: Spearman with the consensus was 0.87 in 2020 and 0.79 in 2022, but only 0.11–0.41 in 2023–26. **Don't count on finding a subject at a fixed question number.**

**NAT share by position:**

| Era | Block | Early third | Middle third | Last third |
|---|---|---|---|---|
| 2014–19 | 1-mark | 25% | 31% | 61% |
| 2014–19 | 2-mark | 33% | 59% | 73% |
| 2020–26 | 1-mark | **0%** | 14% | **82%** |
| 2020–26 | 2-mark | **1%** | 47% | **97%** |

2-mark block by type (m = MCQ/MSQ, N = NAT):
- 2022: 18 m + 12 N
- 2023: 9 m + 21 N
- 2024: 12 m + 18 N
- 2025: 17 m + 12 N + 1 m
- 2026: 21 m + 9 N

**Text load (2014–26, median per question):**

| Subject | Words, 1-mark | Words, 2-mark | Numbers, 2-mark | NAT share, 2-mark |
|---|---|---|---|---|
| Maths | 35 | **40** | 7 | 47% |
| Analog | 44 | 43 | 5 | 43% |
| Digital | 34 | 51 | 4 | 26% |
| S&S | 41 | 53 | 7 | 26% |
| Control | 44 | 57 | 8 | 31% |
| Circuits | 40 | 57 | 7 | 73% |
| Meas | 43 | 59 | 6 | 71% |
| PE | 55 | 62 | 6 | 76% |
| Machines | 54 | 67 | 7 | 70% |
| EMF | 56 | 69 | 5 | 48% |
| PS | 54 | **78** | 7 | 53% |

## E.4 What this changes in the exam-day plan

1. **Pass 1, first ~60 min:** GA (Q1–10), then the MCQ part of the 1-mark block.
   - These are fast, and you can use elimination.
   - Guess only when you can rule out at least one option (see §8 of the statistics file).
2. **Pass 2:** the MCQ part of the 2-mark block. Take Maths, Analog and S&S first, because they are the quickest to read, then PS, EMF and Machines.
3. **Pass 3:** the NAT run at the end of each block. NATs have no negative marking, but you need the exact number, so give them unhurried time.
   - Its size varies from about 9 to 21 two-mark questions, so check the question-type count on the screen before planning your time.
4. **Ignore "what was asked last year".** Topic selection stays the same (E.0 #1–2). Use the long-run probabilities in §4 of the statistics file.

Mock practice: rehearse this three-pass order in every full mock, and log the minutes each pass takes in the mock tracker (C1).

## E.5 Caveats

- NAT is detected as "no (A)/(B) options in the OCR text". MSQs have options, so they count as MCQ here. MSQs can't be separated from MCQs without answer keys.
- About 12% of questions have no microtopic match in every era. Those are left out of E.1(B) and E.2.
- With 25 papers, the co-occurrence tests can only detect strong links (|ρ| ≳ 0.6 after the multiple-testing correction). "No structure" means there are no large links, not that every link is exactly zero.
- Word counts are a proxy for reading load, not working time. There's no per-question timing or difficulty data.

## Files

`Strategy/scripts/adv_E/`:
- `common.py`: loader and microtopic labels
- `e4_cooccur.py`: E.1 and E.2, about 5 min
- `e5_order.py`: E.3, about 4 min
