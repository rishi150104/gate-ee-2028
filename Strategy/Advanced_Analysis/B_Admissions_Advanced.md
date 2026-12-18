# Part B: Advanced M.Tech admission analysis (GATE EE 2028, General-EWS, CCMT T483)

All numbers come from the scripts in this folder (`common.py`, `decay.py`, `b3.py`, `b4.py`, `b1.py`, `b2_dp.py`). They read the repo's cutoff and placement data and change nothing in it. No web data was used. Assumptions are marked **A:**.

**Units.** Every cutoff is in **x**, the *year-normalised GATE score*: the 2022–26 average score at the same AIR (built from the repo's score-at-AIR tables). This removes paper-difficulty swings. A student's own x is uncertain because the 2028 paper difficulty is unknown, so it is drawn by treating 2028 as one of 2022–26 at random (**A:** equally likely). That draw is the *common shock*: it moves all offers together, which is what makes offers correlated in B1. The effective cutoff is min(GEN, EWS).

Rough conversion for an average year:

| GATE marks | 40 | 45 | 50 | 55 | 60 | 65 | 70 | 75 |
|---|---|---|---|---|---|---|---|---|
| x | ~490 | ~545 | ~600 | ~655 | ~705 | ~750 | ~795 | ~840 |

---

## B3. Hierarchical Bayesian cutoff forecast for 2028

### Data
- **23 multi-year course pairs**, 2025→2026: 19 from IIT Kharagpur, 3 from IIT Hyderabad and 1 from IIT Jammu.
  - Kharagpur's 2026 values are **third-party** figures. Its 2025 values are official.
- There are **no multi-year NIT pairs**: the repo has 2026 NIT cutoffs only.
- Cross-sections: 147 IIT courses and 106 NIT programmes.

### Model
1. **One-year change:** d = μ + v_inst + e_course.
   - e follows a Student-t(4) distribution, with an institute-specific scale log σ_i ~ N(m, s²).
   - v_inst ~ N(0, τ²).
   - Fitted by Gibbs sampling with Metropolis steps (numpy).
2. **Shrinkage target:** an OLS fit of x on tier and category.
   - IIT: R² 0.55, residual sd 101.
   - NIT: R² 0.76, residual sd 57.
   - The forecast centre is (1−B)·(last x + 2μ) + B·(group fit). B is chosen by leave-one-course-out (LOCO) cross-validation.
3. **Predictive spread:**
   - The common yearly shock has sd 35.4.
   - Course and institute noise is scaled by κ, which is calibrated on the back-test.
   - The horizon factor is f(h) = 1 + 0.5(h−1). **A:** a two-year horizon gives 1.5× the variance, not 2×, because cutoffs mean-revert.
4. **EWS gap:** a normal–normal shrinkage of each course's GEN−EWS gap toward its group median.

### Estimates

**Drift μ (x units):** +17.8, 95% interval [−51, +76], P(μ>0) = 0.73.
- In raw score units: +10.3 [−49, +66].
- The earlier prior of **N(+27, 50)** is consistent with this, but the drift is not well determined. A rising trend is likely rather than certain.

**Institute sd τ:** 27.7 [1.5, 93].

**Course sd of a one-year change (t4):**

| Institute | sd | 95% interval |
|---|---|---|
| Hyderabad | 91 | [40, 183] |
| Kharagpur | 101 | [70, 154] |
| A new institute | 95 | — |

- After calibration (κ = 0.73), this is about **73–76 x per year**.
- Raw sd of the changes is 99, with median change +28.

**EWS gap medians:**

| Group | Median gap (x) |
|---|---|
| IIT top | 48 |
| IIT mid | 24 |
| IIT new | 40 |
| NIT | 42 |

- Between-course sd is 35 and the shrinkage factor is 0.43.

**Selected settings:** B* = 0.2 (light shrinkage) and κ = 0.73.

### Back-test: LOCO over the 23 pairs, predicting 2026 from 2025

| Method | RMSE | 80% interval coverage | Log score |
|---|---|---|---|
| **Hierarchical (x units, B = 0.2)** | **87.6** | **0.87** | **−6.08** |
| Old rule (+27, sd 50) | 91.8 | 0.70 | −6.52 |
| Persistence (2026 = 2025) | 96.1 | 0.61 | −6.68 |
| Hierarchical (score units) | 95.9 | — | — |

- Leave-one-institute-out (LOIO): B = 0.3 gives RMSE 85.1, against 91.8 for the old rule.
- The old rule's sd of 50 was **too narrow**: it covered only 70% of outcomes in its 80% band. The real one-year uncertainty is about 75 x for a course plus 35 x of common shock.
- Without Kharagpur (n = 4), persistence does best (RMSE 45), so these errors are dominated by Kharagpur.

### 2028 predictive distributions

The table gives the median, with the 10th–90th percentile range in brackets. "Marks" is the GATE mark needed to reach the effective median in an average year. The P(…) columns give P(effective cutoff ≤ the student's x) at 45–70 marks, as EWS, averaged over paper difficulty.

| Course | Last GEN/EWS (yr) | GEN 2028 | EWS 2028 | Effective | Marks | P45 | P50 | P55 | P60 | P65 | P70 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| IITH VLSI | 808/– (26) | 771 (651–890) | 722 (587–852) | 720 (586–846) | 57 | 17% | 32% | 47% | 63% | 75% | 85% |
| IITH AI | 772/777 (25) | 754 (614–889) | 746 (594–894) | 733 (586–872) | 58 | 16% | 29% | 44% | 60% | 72% | 82% |
| IITH Smart Mobility | 487/615 (25) | 493 (355–637) | 556 (407–708) | 492 (354–635) | 39 | 74% | 84% | 91% | 95% | 98% | 99% |
| IITH PE&PS | 580/518 (26) | 592 (473–712) | 549 (416–680) | 547 (415–674) | 43 | 61% | 76% | 84% | 92% | 96% | 98% |
| IITM EE2 (TA) | 730/622 (26) | 743 (614–873) | 656 (513–799) | 656 (512–798) | 52 | 31% | 48% | 63% | 76% | 84% | 92% |
| IITM EE2 (no TA) | 672/549 (26) | 690 (560–818) | 591 (449–733) | 591 (448–732) | 46 | 49% | 65% | 76% | 85% | 92% | 96% |
| IITM EE4 ESDI | 851/742 (26) | 846 (718–976) | 772 (631–916) | 771 (631–913) | 61 | 10% | 21% | 34% | 50% | 63% | 75% |
| IITM EE5 RF&Ph | 723/686 (26) | 757 (628–887) | 713 (571–856) | 711 (570–848) | 56 | 19% | 34% | 49% | 65% | 76% | 86% |
| IITM EE6 IC&S | 901/844 (26) | 880 (754–1011) | 832 (692–975) | 830 (692–969) | 65 | 5% | 12% | 22% | 36% | 49% | 63% |
| IITM EE7 Control | 718/614 (26) | 734 (605–864) | 647 (506–790) | 647 (506–789) | 51 | 33% | 51% | 64% | 77% | 86% | 92% |
| IITM ED1 EV | 751/588 (26) | 755 (628–883) | 636 (497–778) | 636 (497–778) | 50 | 36% | 53% | 67% | 79% | 87% | 93% |
| IITK Power | 597/537 (25)* | 611 (463–758) | 556 (396–714) | 554 (395–709) | 44 | 58% | 72% | 81% | 89% | 94% | 97% |
| IITK C&A | 660/567 (25)* | 661 (514–812) | 586 (427–748) | 585 (426–747) | 46 | 50% | 65% | 76% | 85% | 91% | 95% |
| IITD EES | 582/504 (25) | 598 (448–745) | 532 (372–691) | 531 (372–687) | 42 | 64% | 77% | 85% | 91% | 95% | 97% |
| IITD EEP | 614/519 (25) | 624 (476–771) | 549 (389–708) | 548 (389–706) | 43 | 59% | 73% | 82% | 89% | 94% | 97% |
| IITD EEA | 635/543 (25) | 641 (491–787) | 568 (406–726) | 567 (406–724) | 45 | 55% | 70% | 79% | 87% | 93% | 96% |
| IITG Power | 559/527 (25) | 579 (430–728) | 540 (379–704) | 536 (377–695) | 42 | 62% | 75% | 84% | 91% | 95% | 97% |
| IITG SP&ML | 588/– (25) | 604 (459–753) | 556 (392–721) | 551 (391–710) | 43 | 58% | 73% | 82% | 89% | 94% | 97% |
| IITJ AI | 739/751 (26) | 753 (626–884) | 749 (609–893) | 735 (601–870) | 58 | 14% | 28% | 43% | 60% | 72% | 82% |
| IIT Palakkad SoC | 494/– (26) | 504 (374–632) | 464 (315–612) | 458 (313–598) | 36 | 81% | 89% | 93% | 97% | 98% | 99% |
| IIT Palakkad PE&PS | 433/411 (26) | 423 (294–551) | 391 (246–530) | 385 (245–519) | 30 | 91% | 95% | 97% | 99% | 99% | 99% |
| IIT Dharwad VLSI | 534/495 (26) | 544 (416–674) | 498 (357–641) | 495 (355–633) | 39 | 73% | 84% | 90% | 95% | 97% | 99% |
| IIT Dharwad PE&PS | 426/409 (26) | 415 (288–543) | 386 (246–528) | 380 (243–515) | 30 | 92% | 95% | 97% | 99% | 99% | 99% |
| IIT Mandi PE&D | 461/433 (26) | 467 (340–595) | 437 (295–578) | 432 (292–568) | 34 | 85% | 92% | 96% | 98% | 99% | 99% |
| IIT Goa EE | 499/491 (26) | 488 (363–615) | 465 (325–606) | 458 (321–591) | 36 | 82% | 89% | 94% | 97% | 98% | 99% |
| NIT Jalandhar VLSI | 540/515 (26) | 547 (420–677) | 511 (368–655) | 507 (366–645) | 40 | 71% | 82% | 89% | 94% | 97% | 98% |
| NIT Jalandhar AI | 552/544 (26) | 565 (437–693) | 540 (399–683) | 533 (397–668) | 42 | 64% | 78% | 86% | 92% | 96% | 98% |
| NIT Goa VLSI | 483/451 (26) | 481 (355–608) | 440 (300–580) | 436 (299–572) | 34 | 85% | 92% | 95% | 97% | 99% | 99% |
| NIT Warangal PE&D | 518/484 (26) | 515 (387–643) | 474 (332–614) | 471 (330–606) | 37 | 79% | 87% | 93% | 96% | 98% | 99% |
| NIT Warangal PS | 449/423 (26) | 444 (317–574) | 408 (265–550) | 403 (263–541) | 32 | 89% | 94% | 97% | 98% | 99% | 99% |
| NIT Warangal SEG | 400/376 (26) | 396 (268–527) | 360 (217–505) | 356 (216–495) | 28 | 94% | 97% | 98% | 99% | 99% | 99% |
| MNIT PE&D | 419/374 (26) | 394 (268–523) | 344 (204–487) | 343 (204–481) | 27 | 95% | 97% | 98% | 99% | 99% | 99% |
| SVNIT PE&D | 406/357 (26) | 381 (251–511) | 328 (186–471) | 326 (185–465) | 25 | 96% | 97% | 98% | 99% | 99% | 99% |
| NIT Kurukshetra VLSI | 623/580 (26) | 625 (497–753) | 582 (437–723) | 579 (436–714) | 46 | 52% | 68% | 79% | 87% | 93% | 97% |
| NIT Kurukshetra ESD | 534/520 (26) | 541 (414–670) | 514 (374–655) | 507 (371–643) | 40 | 71% | 82% | 89% | 94% | 97% | 98% |
| NIT Rourkela VLSI | 682/645 (26) | 698 (573–824) | 656 (515–796) | 653 (514–788) | 51 | 32% | 49% | 64% | 77% | 85% | 92% |
| NITK Power & Energy | 472/449 (26) | 468 (340–597) | 434 (293–576) | 429 (290–566) | 34 | 86% | 92% | 95% | 98% | 99% | 99% |
| IIIT-B ECE | 560/– (26) | 568 (440–697) | – | 568 (440–697) | 45 | 55% | 71% | 81% | 89% | 94% | 97% |

\* Kanpur's last observed round is R7. It was extended to R10 with the decay curve from B2.

- Courses with two years of data (Hyderabad VLSI, PE&PS and IIIT-B) use a 2:1 weighted average.
- Full draws are in `b3_draws.npz` (20,000 per course) and the table in `b3_pred.csv`.

**What this means in practice.** The 80% band on any single course is about **±130 x, roughly ±12 marks**. At **60 marks as EWS**:
- Hyderabad VLSI is about a 63% chance.
- Madras EE2 (no TA) is about 85%.
- Every NIT in the list except Rourkela VLSI is at least 94%.

---

## B4. Salary risk: log-normal model, P(placed) and certainty equivalents

### Methods
**σ from mean and median:** σ = √(2 ln(avg/median)).

**σ from the highest package**, treated as the maximum of n placed students: σ = ln(high/median)/z_n, with z_n = Φ⁻¹((n−0.375)/(n+0.25)) (the Blom formula).
- If the median is missing, both equations are solved together.
- The resulting σ is pooled toward the global median with k0 = 2 pseudo-estimates.

**Pooled σ = 0.445** (median of 50 course-year estimates):

| Source | Median σ |
|---|---|
| Average-based | 0.445 |
| Highest-based | 0.574 (heavier upper tail) |
| HIGH-list proxy | 0.30 |

**Median uncertainty:** s_m² = 0.14² + (π/2)σ²/k, plus 0.25² for department-, institute- or unverified-level proxies.
- This is added to the total: σ_tot² = σ² + s_m².

**P(placed):** a beta-binomial empirical-Bayes prior, fitted by MLE.
- IIT: Beta(3.66, 1.84), mean 0.67, from 32 courses.
- NIT: Beta(3.50, 3.48), mean 0.50, from 48 courses.
- **A:** Madras, Kanpur and Delhi use department or institute placement rates as 10 pseudo-students.

**Certainty equivalent (CE), CRRA utility:**
- Placed: salary ~ LN(μ, σ_tot).
- Not placed: **A: W0 = 6 LPA** (fallback job or PSU or a later attempt).
- CE_γ = u⁻¹(E u). With γ = 1 this is the geometric mean; with γ = 2 it is the harmonic mean.

### Results (LPA), ranked by CE at γ = 1

Level codes: c = course, d = department proxy, i = institute proxy, u = unverified. Ranks are listed as EV/CE1/CE2.

| Course | Level | Placed/registered | P(placed) shrunk | Median | σ | σ_tot | P≥10 | P≥15 | P≥20 | P≥25 | EV | CE γ=1 | CE γ=2 | Ranks EV/CE1/CE2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IITH VLSI | c | 41/43 | 0.92 | 27.5 | 0.50 | 0.54 | 89% | 80% | 66% | 52% | 29.8 | **24.4** | **19.2** | 1/1/1 |
| IIIT-B ECE | c | 169/180 | 0.93 | 21.2 | 0.49 | 0.51 | 86% | 70% | 51% | 35% | 22.9 | 19.4 | 16.2 | 2/2/2 |
| IITH AI | c | 17/18 | 0.88 | 21.8 | 0.44 | 0.49 | 83% | 68% | 50% | 34% | 22.2 | 18.6 | 15.2 | 9/3/3 |
| IITM EE (TA streams) | d | dept | 0.85 | 22.1 | 0.44 | 0.56 | 78% | 64% | 48% | 35% | 22.8 | 18.2 | 14.3 | 5/6/6 |
| IITM EE2 (no TA) | d | dept | 0.85 | 22.1 | 0.44 | 0.56 | 78% | 64% | 48% | 35% | 22.4 | 17.7 | 13.9 | 8/9/9 |
| IITH Smart Mobility | c | 16/19 | 0.80 | 20.8 | 0.44 | 0.49 | 75% | 60% | 43% | 28% | 19.9 | 16.2 | 13.1 | 10/10/10 |
| NIT Goa VLSI | c | 27/32 | 0.78 | 18.5 | 0.30 | 0.36 | 75% | 56% | 32% | 16% | 16.8 | 14.5 | 12.3 | 12/11/11 |
| NIT Jalandhar VLSI | c | 57/80 | 0.70 | 19.7 | 0.41 | 0.44 | 65% | 51% | 34% | 20% | 16.9 | 13.7 | 11.1 | 11/12/14 |
| IITK Power / C&A | i | inst | 0.84 | 15.7 | 0.44 | 0.56 | 67% | 45% | 28% | 17% | 16.4 | 13.5 | 11.2 | 13/13/12 |
| IITM ED1 EV | d | dept | 0.85 | 15.0 | 0.44 | 0.56 | 65% | 42% | 26% | 15% | 15.8 | 13.1 | 11.0 | 16/15/15 |
| IITG SP&ML | c | 24/40 | 0.61 | 20.2 | 0.38 | 0.44 | 57% | 46% | 31% | 19% | 15.8 | 12.5 | 10.1 | 15/16/21 |
| IITD EEA/EES/EEP | i | inst | 0.75 | 16.0 | 0.44 | 0.56 | 60% | 41% | 26% | 16% | 15.5 | 12.5 | 10.4 | 18/18/18 |
| IITJ AI | c | 20/23 | 0.83 | 14.4 | 0.48 | 0.53 | 63% | 39% | 22% | 12% | 14.8 | 12.4 | 10.6 | 20/20/16 |
| IITG Power | c | 24/32 | 0.74 | 15.4 | 0.43 | 0.49 | 60% | 39% | 22% | 12% | 14.4 | 12.0 | 10.2 | 21/21/20 |
| IIT Palakkad SoC | c | 27/36 | 0.74 | 13.4 | 0.44 | 0.50 | 53% | 30% | 16% | 8% | 12.8 | 10.8 | 9.4 | 25/22/22 |
| NIT Rourkela VLSI | d | 43/84 | 0.51 | 17.7 | 0.44 | 0.53 | 44% | 32% | 21% | 13% | 13.4 | 10.4 | 8.7 | 22/23/24 |
| NIT Warangal PE&D | c | 38/54 | 0.68 | 12.8 | 0.49 | 0.53 | 46% | 26% | 14% | 7% | 11.9 | 10.0 | 8.7 | 26/24/23 |
| NIT Kurukshetra VLSI | c | 38/93 | 0.42 | 20.5 | 0.44 | 0.50 | 38% | 31% | 22% | 14% | 13.1 | 10.0 | 8.3 | 23/25/28 |
| MNIT PE&D | c | 21/29 | 0.68 | 12.1 | 0.44 | 0.52 | 44% | 23% | 11% | 5% | 11.3 | 9.7 | 8.5 | 27/26/27 |
| NIT Kurukshetra ESD | c | 16/49 | 0.35 | 22.7 | 0.44 | 0.52 | 33% | 27% | 21% | 15% | 13.0 | 9.5 | 7.9 | 24/27/31 |
| IIT Dharwad (both) | d | 30/36 | 0.81 | 10.5 | 0.33 | 0.45 | 44% | 17% | 6% | 2% | 10.6 | 9.4 | 8.5 | 29/28/25 |
| IIT Mandi PE&D | u | 13/16 | 0.77 | 10.5 | 0.44 | 0.58 | 42% | 21% | 10% | 5% | 11.0 | 9.3 | 8.0 | 28/30/29 |
| IITH PE&PS | c | 12/22 | 0.57 | 12.0 | 0.44 | 0.51 | 36% | 19% | 9% | 4% | 10.4 | 8.9 | 8.0 | 31/31/30 |
| IIT Goa EE | i | 10/12 | 0.78 | 9.5 | 0.44 | 0.56 | 36% | 16% | 7% | 3% | 10.0 | 8.6 | 7.5 | 33/32/34 |
| NIT Warangal SEG | c | 30/45 | 0.64 | 10.4 | 0.53 | 0.57 | 34% | 17% | 8% | 4% | 10.0 | 8.5 | 7.6 | 32/33/33 |
| NITK Power & Energy | c | 20/28 | 0.67 | 10.0 | 0.44 | 0.48 | 34% | 13% | 5% | 2% | 9.5 | 8.5 | 7.7 | 34/34/32 |
| NIT Warangal PS | c | 46/56 | 0.79 | 8.8 | 0.51 | 0.55 | 32% | 13% | 5% | 2% | 9.3 | 8.1 | 7.2 | 35/35/35 |
| SVNIT PE&D | c | 21/22 | 0.85 | 8.1 | 0.44 | 0.52 | 29% | 10% | 3% | 1% | 8.7 | 7.7 | 6.9 | 36/36/37 |
| IIT Palakkad PE&PS | c | 16/20 | 0.77 | 8.0 | 0.44 | 0.50 | 25% | 8% | 3% | 1% | 8.4 | 7.5 | 6.8 | 37/37/38 |
| NIT Jalandhar AI | c | 16/31 | 0.51 | 9.2 | 0.44 | 0.49 | 22% | 8% | 3% | 1% | 8.3 | 7.5 | 6.9 | 38/38/36 |

The P≥ columns are unconditional: they already include P(not placed).

**What changes under risk aversion.**
- Rank correlation between EV and CE2 is 0.97, so the top of the list is stable.
- Risk aversion moves IITH AI from 9th to 3rd: it has a high placement rate and a tight distribution.
- It also moves IIT Dharwad up.
- It drops **IITG SP&ML (15→21)**, **NIT Kurukshetra ESD (24→31)** and Kurukshetra VLSI (23→28), because their P(placed) is only 0.35–0.61.

**Quantile regression:** log(median salary) on cutoff_x/100 plus system, n = 83 (45 IIT, 38 NIT).

| Quantile | Slope (95% CI) | Per 100 x | NIT shift |
|---|---|---|---|
| τ = 0.25 | +0.164 (0.095–0.233) | ×1.18 | +0.25 |
| τ = 0.50 | +0.170 (0.101–0.240) | ×1.19 | +0.29 |
| τ = 0.75 | +0.240 (0.170–0.309) | ×1.27 | +0.32 |

- OLS gives +0.193 with R² 0.40.
- The upper quantile is steeper: **a higher cutoff buys more upside than floor**.
- At an equal cutoff, NITs pay a median about 30–37% higher. This is a selection effect (VLSI- and CSE-adjacent NIT programmes), not a causal effect.

---

## B1. Optimal application portfolio (COAP, CCMT and IIIT-B together)

### Model
- **Offers:** the student's x comes from the common-shock draw; each course's effective cutoff comes from the B3 draws. The 20,000 joint draws keep the correlation between offers.
- **Final seat:** the best-CE offer among the courses applied to. The CCMT NIT list is always included.
- **Selection:** greedy forward selection on the portfolio CE, followed by a 1-swap improvement check, which never improved the result.
- **Stopping rule:** stop adding when gain × PV < cost.
  - **A:** 1 LPA of CE is worth ₹4 L of present value.
  - **A:** each application costs ₹2,000 (₹1,000 fee plus effort).

### Summary (EWS, γ = 1)

| Marks | Number of apps | Portfolio CE | CE with CCMT only | P(no seat) | Most likely final seats |
|---|---|---|---|---|---|
| 40 | 19 | 16.9 | 13.3 | 0.2% | IIIT-B 30%, Smart Mobility 16%, NIT Goa VLSI 13%, Hyd VLSI 8% |
| 45 | 19 | 18.5 | 13.9 | 0% | IIIT-B 40%, Hyd VLSI 17%, Smart Mobility 11% |
| 50 | 14 | 19.9 | 14.2 | 0% | IIIT-B 42%, Hyd VLSI 32%, Smart Mobility 6% |
| 55 | 10 | 21.0 | 14.3 | 0% | Hyd VLSI 47%, IIIT-B 37% |
| 60 | 8 | 22.2 | 14.4 | 0% | Hyd VLSI 63%, IIIT-B 28% |
| 65 | 7 | 22.9 | 14.4 | 0% | Hyd VLSI 75%, IIIT-B 21% |
| 70 | 5 | 23.5 | 14.5 | 0% | Hyd VLSI 85%, IIIT-B 14% |
| 75 | 3 | 23.9 | 14.5 | 0% | Hyd VLSI 93%, IIIT-B 7% |

**With γ = 2**, the portfolio CE is 13.6, 16.0, 17.7 and 18.6 at 40, 50, 60 and 70 marks. The application lists are almost the same.

**If the EWS claim is lost (General), γ = 1:**

| Marks | 40 | 50 | 60 | 70 |
|---|---|---|---|---|
| Portfolio CE | 15.8 | 19.0 | 21.4 | 23.1 |

- **The EWS certificate is worth about +0.8 to +1.1 LPA of CE, roughly ₹3–4 L of present value.** Keep it valid.
- **The value of COAP and IIIT-B over CCMT alone** is +3.6 LPA of CE at 40 marks and +9.5 at 75 marks.

### Ordered application lists (EWS, γ = 1)

Marginal gain is in LPA of CE. "Stop" is the last application worth more than its ₹2,000 cost.

| Marks | List in greedy order, with marginal gain |
|---|---|
| **40** | IIIT-B (+1.60), Smart Mobility (+0.78), Hyd VLSI (+0.37), Madras EE2 no-TA (+0.27), EE7 (+0.10), EE2 TA (+0.08), Palakkad SoC (+0.07), Kanpur Power, Delhi EES, Hyd AI, Madras EE5, Guwahati SP&ML, Dharwad PE&PS, Delhi EEP, Kanpur C&A, Guwahati Power, Delhi EEA, Madras EE4, Madras EE6 (+0.007, stop) |
| **45** | IIIT-B (+2.53), Hyd VLSI (+0.80), Smart Mobility (+0.63), EE2 no-TA (+0.26), EE7, EE2 TA, Palakkad SoC, Hyd AI, Delhi EES, Madras EE5, Kanpur Power, Guwahati SP&ML, Delhi EEP, Kanpur C&A, Guwahati Power, Madras EE4, Delhi EEA, Dharwad PE&PS, Madras EE6 |
| **50** | IIIT-B (+3.37), Hyd VLSI (+1.46), Smart Mobility (+0.45), EE2 no-TA (+0.20), EE7, EE2 TA, Hyd AI, Palakkad SoC, Madras EE5, Delhi EES, Guwahati SP&ML, Guwahati Power, Kanpur C&A, Madras EE4 |
| **55** | Hyd VLSI (+3.97), IIIT-B (+2.13), Smart Mobility (+0.32), EE2 no-TA (+0.14), EE7, EE2 TA, Hyd AI, Madras EE5, Palakkad SoC, Guwahati SP&ML |
| **60** | Hyd VLSI (+5.66), IIIT-B (+1.73), Smart Mobility (+0.19), EE2 no-TA (+0.09), EE7, EE2 TA, Hyd AI, Madras EE5 |
| **65** | Hyd VLSI (+6.94), IIIT-B (+1.36), EE2 no-TA (+0.11), Smart Mobility, EE2 TA, EE7, Hyd AI |
| **70** | Hyd VLSI (+8.07), IIIT-B (+0.92), EE2 no-TA, EE2 TA, EE7 |
| **75** | Hyd VLSI (+8.96), IIIT-B (+0.49), EE7 |

**Marginal value falls steeply.**
- The first two applications deliver 85–95% of the total gain.
- From about the 8th application onward, each adds less than 0.05 LPA (under ₹20 k of present value).
- Even so, every listed application is worth more than ₹2,000.
- In practice, **apply to all of them**. Effort matters more than the fees, so the rows below "Smart Mobility" are safe to drop only if effort is truly scarce.

**After the result, when the AIR is known**, re-optimise with a fixed x (the KNOWN SCORE table in `b1_out.txt`):

| x | AIR | Number of apps | CE |
|---|---|---|---|
| 600 | ~1,070 | 9 | 19.2 |
| 700 | ~395 | 7 | 21.2 |

---

## B2. Optimal stopping in COAP: Accept & Freeze, Retain & Wait, or Reject & Wait

### Decay curve
The closing cutoff in round r is c_r = R1 − A_course · h(r).
- **Shape:** exponential saturation, h(r) = (1−e^{−k(r−1)})/(1−e^{−9k}), with **k = 0.207 per round**.
  - The shape was fitted by profile least squares over 50 round-level series (Goa, Kanpur, ISM, Dharwad, Mandi, Ropar, Jodhpur and 15 Hyderabad 2025 courses).

| Round | R2 | R3 | R4 | R5 | R6 | R7 | R8 | R9 | R10 |
|---|---|---|---|---|---|---|---|---|---|
| h(r) | 0.22 | 0.40 | 0.55 | 0.67 | 0.76 | 0.84 | 0.91 | 0.96 | 1 |

- **Fit:** cross-validated RMSE 20.95, against 21.69 for a linear curve. The logistic curve collapsed to the exponential.
- **Second stage:** log A_course = 4.886 (median R1→R10 drop of **132 x**), plus 0.0004 × R1 (p = 0.995) and −0.074 for EWS (p = 0.69).
  - Random-effect sd is 0.545.
  - **The size of the drop does not depend on how high R1 is, and EWS lists drop by about the same amount.**
- **Drop quantiles R1→R10 (10th/50th/90th percentile):** GEN 66/132/266, EWS 61/123/247.
- **Per course:** the observed drop × e^{0.3z}, or the pooled drop if none was observed.
  - Median drops at R10 include Hyd VLSI 116, Madras EE2 about 124, Kanpur C&A 167, Goa EE 154 and Mandi 80 (`b2_out.txt`).

### Dynamic programme
- **State:** (round, best COAP offer held). Monte Carlo over the 20,000 joint draws.
- **Parallel systems:** CCMT and IIIT-B run separately and can be taken whatever is frozen in COAP.
  - **A:** CCMT R1 is known by COAP R6, R2 by R8 and R3 by R9.
- **Costs:**
  - Retain & Wait costs **₹10,000 (A)**: effort and the risk of a fee deposit.
  - Rejecting loses the held offer; it can come back only if the cutoff stays below the student's x.
- **Option value (OV):** OV = CE(Retain & Wait, best final) − CE(Freeze now).

### Decision table (EWS, γ = 1; OV in LPA of CE at R1 → R5 → R9)

| Marks | Held offer | Action | OV R1 / R5 / R9 | P(upgrade by R10) | Cost of Reject at R1 |
|---|---|---|---|---|---|
| any (40–75) | **IITH VLSI** | **Accept & Freeze at R1** | 0 | 0 | 5.0–6.0 LPA (loses the seat) |
| 40 | Smart Mobility | Retain & Wait | 0.91 / 0.34 / 0.06 | 0.28 | 0.63 |
| 40 | Madras EE2/EE7 | Retain & Wait | 0.82–0.86 / 0.25–0.38 / 0.04–0.06 | 0.19–0.31 | 0.66–0.76 |
| 40–50 | Delhi, Kanpur, Guwahati, Palakkad, Dharwad | Retain & Wait | 1.4–1.7 / 0.7–0.9 / 0.1–0.2 | 0.33–0.50 | 0.02–0.14 |
| 50 | Hyd AI | Retain & Wait | 2.92 / 1.18 / 0.21 | 0.61 | 0.14 |
| 55–60 | Madras EE7 | Retain & Wait | 2.3–2.8 / 0.9–1.1 / 0.15 | 0.50–0.60 | 0.08–0.14 |
| 60 | Hyd AI | Retain & Wait | 3.48 / 1.65 / 0.30 | 0.72 | 0.06 |
| 65–70 | Madras EE2 TA | Retain & Wait | 3.1–3.7 / 1.1–1.5 / 0.15–0.28 | 0.66–0.76 | 0.06–0.08 |

The full table is in `b2_dp.csv` and `b2_out.txt`.

**Rules that come out of the DP:**
1. **Freeze only on the top choice (Hyderabad VLSI).** For every other held COAP offer, Retain & Wait beats Freeze in every round from R1 to R9, at every mark level. The OV at R9 is still 0.03–0.3 LPA, worth ₹12 k–1.2 L of present value against a ₹10 k cost of waiting.
2. **Never Reject & Wait** while holding anything. Rejecting a Madras or Smart Mobility offer at R1 costs 0.6–0.9 LPA of CE at 40–45 marks, because there is a 18–28% chance the course never comes back. Rejecting a low-value offer such as Dharwad or Palakkad costs little (0.02–0.1 LPA), but it never gains anything.
3. **The option value of waiting is front-loaded.** About 60% of it is gone by R5, in line with h(5) = 0.67. The main upgrades come in R2–R4.
4. **CCMT and IIIT-B as a parallel lane:**
   - The probability that the CCMT or IIIT-B seat beats the best COAP seat falls with marks: 51% at 40–45, 48% at 50, 29% at 60, 14% at 70 and 7% at 75.
   - **CCMT float value:** P(an NIT upgrade between R1 and R3) is 20% at 40 marks, 8% at 50, 2% at 60 and under 1% at 65 and above. The gain when it happens is about +2–3 LPA. The median R1→R3 drop is about 39 x.
   - **Recommendation:** **Float in CCMT through R3 at 40–50 marks.** At 60 marks and above, Freeze or Lock at R1, since upgrades there are rare.
   - The CCMT seat-acceptance fee is a sunk insurance cost. It is worth paying at every mark level, because P(no COAP offer) is 0.4–4%.

---

## Assumptions (A:) and caveats
- **A:** 2028 paper difficulty is one of 2022–26, each equally likely. Below AIR 5000, x is extrapolated log-linearly.
- **A:** horizon factor f(2) = 1.5. A random-walk model would give 2.0; under it, the bands widen by about 15%.
- **Weak multi-year data:**
  - Only 23 pairs from 3 institutes, and 19 of them come from Kharagpur, whose 2026 values are third-party.
  - There are no NIT pairs, so NIT change variance is borrowed from the IITs.
  - The drift μ is uncertain (95% interval −51 to +76).
- **IIIT-B:** the 560 cutoff may not be its last round. Its lists are not COAP and are modelled as a parallel offer.
- **Salary proxies:**
  - Madras rows use a department median of 22.1 LPA (all streams the same except the EV and no-TA adjustments). Kanpur and Delhi use institute figures.
  - These carry an extra 0.25 log-sd, but Madras remains the **most fragile** link in the B1 rankings.
- **A:** W0 = 6 LPA if not placed, and PV factor 4. Using W0 = 4 or 8 changes CE2 by about ±0.5–1 LPA but not the order (`CE2_w0=4/8` columns in `b4_salary.csv`).
- **Not modelled:** fees and stipend beyond the Madras no-TA adjustment; location or branch preference; PhD or PSU routes.
- **COAP timing:** the CCMT-to-COAP round mapping (**A:**) is approximate.
- **A:** the wait cost is ₹10 k. Raising it changes the decisions as follows:
  - **₹50 k:** 39 of 562 (round, offer) states switch to Freeze, all in R6–R9.
  - **₹1 L:** 106 states switch, from R4 onward.
  - **₹2 L:** 214 states switch, from R2 onward.
  - Waiting through R1–R3 holds up to a wait cost of about ₹1 L.

## Files (all in this folder)
- **Shared data and transforms:** `common.py`
- **Round-decay fit:** `decay.py`, writing `decay_fit.json`
- **B3:** `b3.py`, writing `b3_out.txt`, `b3_pred.csv`, `b3_draws.npz` and `b3_params.json`
- **B4:** `b4.py`, writing `b4_out.txt` and `b4_salary.csv`
- **B1:** `b1.py`, writing `b1_out.txt`
- **B2:** `b2_dp.py`, writing `b2_out.txt` and `b2_dp.csv`
