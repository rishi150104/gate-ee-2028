# GATE EE PYQ Analysis (2007–2026)

> ⚠️ **Some numbers here are out of date (noted 2026-12-18).** This file was written on 30 Oct, before the Circuits labels were corrected on 14 Nov. The corrected data gives **Circuits 9.1 a year in 2016–26, not 11.2** (2026: 12, not 16), with the difference moving to PE, Analog, Machines and EMF. For the corrected figures, forecasts and tests, see [PYQ_Advanced_Statistics.md](PYQ_Advanced_Statistics.md).

Based on **all 21 papers in `EE/`**: 28 question sets and **1,624 questions**. In 2013 only one of the four booklet codes was counted; 2014 has 3 sessions, 2015 and 2016 have 2, and 2017 has 2 files. Every question was tagged with a subject and topic, and the marks were added up.

**How to read the numbers**
- All figures are **marks out of 100 per paper**. When a year had several sessions, they are averaged, so each year counts once. 2007–2009 had no General Aptitude and 2007–08 had 150 marks, so those years are scaled to 100.
- The **"Recent" column is 2016–2026** (11 years). This matches the current exam pattern, so weight it far more than the all-time average.
- **Accuracy:** subject labels are about 95% correct. A random spot check found about 43 of 45 right, and every low-confidence label was checked by hand (259 corrections). Topic labels are about 85–90% correct.
- **Catch-all topics:** "Network Theorems & DC" and "Signal Basics & LTI" pick up some questions from neighbouring topics, so they are slightly inflated.
- **Missing questions:** about 8 questions from the old scanned 2007–2010 papers could not be extracted.

---

## 1. Key findings

1. **Five areas give about 66 of the 100 marks:** Aptitude (15), Maths (12.5), Circuits (11.2), Machines (11.0) and Signals & Systems + Control together (16.7). Get these to exam level first.
2. **Maths is rising:** an average of **14 marks in 2024–26**, with 16 in 2026. Its share has grown steadily since 2007. It is also the subject where marks are easiest to guarantee.
3. **Circuits is falling but still large:** 14.8 on average in 2007–15, 11.2 in 2016–26. It swings a lot (6 in 2024, 16 in 2026), so don't drop it.
4. **Machines fell slightly in 2024–26 (8.7)** compared with its 11-mark average. Transformers and induction machines appear every year.
5. **Power Systems is the most predictable subject:** 8.5 on average, with a standard deviation of only 1.1 and a range of 6.5–10. It reliably gives about 8 marks every year.
6. **Analog (4–13) and Power Electronics (3–11) swing the most.** Prepare them fully, because a single paper can hit hard.
7. **EMF is growing:** 1.7 (2007–15), then 3.9 (2016–26), then 4.3 (2024–26). It is almost entirely electrostatics.
8. **Digital (3.8) and Measurements (2.9) are shrinking.** Cover their core topics only; they are not worth deep study.
9. **Question types are changing:** MSQs (multiple correct options) appear from 2024. NAT is about 20–35 questions a year. NAT has no negative marking, so always attempt it.

---

## 2. Subject weightage

| Rank | Subject | All years | 2007–15 | **2016–26** | **2024–26** | Min–Max (2016–26) | Std dev | Trend |
|---|---|---:|---:|---:|---:|---|---:|---|
| 1 | General Aptitude | 12.8 | 10.1 | **15.0** | **15.0** | 15–15 | 0.0 | Fixed |
| 2 | Engineering Mathematics | 12.0 | 11.3 | **12.5** | **14.0** | 10–16 | 1.8 | ⬆ Rising |
| 3 | Electric Circuits | 12.8 | 14.8 | **11.2** | **10.7** | 6–16 | 3.2 | ⬇ Falling, volatile |
| 4 | Electrical Machines | 11.4 | 11.8 | **11.0** | **8.7** | 7–14 | 2.0 | ↘ Slightly down |
| 5 | Signals & Systems | 9.6 | 9.6 | **9.5** | **9.3** | 6–15 | 2.5 | ➡ Stable |
| 6 | Power Systems | 9.1 | 9.9 | **8.5** | **9.0** | 6.5–10 | 1.1 | ➡ Very stable |
| 7 | Analog Electronics | 6.6 | 5.5 | **7.4** | **6.7** | 4–13 | 2.7 | ↗ Up, volatile |
| 8 | Control Systems | 8.0 | 8.9 | **7.2** | **7.7** | 5–9 | 1.3 | ↘ Slightly down |
| 9 | Power Electronics | 6.9 | 6.6 | **7.1** | **8.0** | 3–11 | 2.4 | ➡ Volatile |
| 10 | Electromagnetic Fields | 2.9 | 1.7 | **3.9** | **4.3** | 1–6 | 1.5 | ⬆ Rising |
| 11 | Digital Electronics | 4.5 | 5.4 | **3.8** | **3.0** | 2–6 | 1.0 | ⬇ Falling |
| 12 | Measurements | 3.5 | 4.3 | **2.9** | **3.7** | 1–6 | 1.2 | ⬇ Falling |

> Signals & Systems and Control overlap (transfer functions, poles and zeros, Laplace), so count them as **one block of about 16–17 marks**. Measurements is probably undercounted by about 1 mark, because some wattmeter and 3-phase measurement questions were tagged as Circuits.

### Marks by year

| Subject | '07 | '08 | '09 | '10 | '11 | '12 | '13 | '14 | '15 | '16 | '17 | '18 | '19 | '20 | '21 | '22 | '23 | '24 | '25 | '26 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Electric Circuits | 18 | 12 | 23 | 15 | 10 | 21 | 13 | 9 | 12 | 16 | 13 | 13 | 11 | 8 | 10 | 7 | 13 | 6 | 10 | 16 |
| General Aptitude | 0 | 0 | 0 | 16 | 15 | 15 | 15 | 15 | 15 | 15 | 15 | 15 | 15 | 15 | 15 | 15 | 15 | 15 | 15 | 15 |
| Engineering Mathematics | 10 | 11 | 11 | 12 | 12 | 13 | 11 | 10 | 12 | 14 | 12 | 10 | 14 | 10 | 11 | 11 | 13 | 12 | 14 | 16 |
| Electrical Machines | 18 | 15 | 13 | 12 | 12 | 7 | 7 | 11 | 12 | 10 | 14 | 13 | 12 | 13 | 11 | 12 | 10 | 8 | 7 | 11 |
| Signals & Systems | 10 | 13 | 9 | 12 | 7 | 11 | 8 | 9 | 8 | 8 | 10 | 7 | 7 | 11 | 8 | 11 | 15 | 11 | 11 | 6 |
| Power Systems | 10 | 13 | 12 | 12 | 13 | 7 | 4 | 10 | 8 | 8 | 6 | 8 | 10 | 9 | 9 | 8 | 8 | 10 | 7 | 10 |
| Control Systems | 9 | 11 | 9 | 8 | 7 | 10 | 9 | 7 | 10 | 7 | 9 | 6 | 7 | 8 | 8 | 6 | 5 | 9 | 8 | 6 |
| Power Electronics | 9 | 12 | 7 | 2 | 7 | 2 | 8 | 6 | 6 | 8 | 6 | 7 | 10 | 6 | 6 | 9 | 3 | 11 | 9 | 4 |
| Analog Electronics | 5 | 5 | 4 | 4 | 5 | 3 | 11 | 8 | 4 | 4 | 4 | 10 | 6 | 8 | 13 | 10 | 6 | 8 | 8 | 4 |
| Digital Electronics | 8 | 5 | 4 | 2 | 5 | 6 | 7 | 6 | 6 | 4 | 4 | 5 | 4 | 3 | 3 | 4 | 6 | 3 | 2 | 4 |
| Measurements | 1 | 2 | 7 | 4 | 5 | 5 | 4 | 6 | 4 | 2 | 4 | 3 | 3 | 3 | 1 | 2 | 2 | 3 | 6 | 2 |
| Electromagnetic Fields | 1 | 1 | 0 | 0 | 2 | 0 | 3 | 3 | 4 | 4 | 2 | 3 | 1 | 6 | 5 | 5 | 4 | 4 | 3 | 6 |

### 1-mark vs 2-mark questions per paper (2016–26 average)

| Subject | 1-mark Qs | 2-mark Qs | What this means |
|---|---:|---:|---|
| Engineering Mathematics | 3.9 | 4.3 | Balanced. Formula-level speed matters. |
| Electrical Machines | 2.7 | **4.2** | Mostly 2-mark numericals. Practise long calculations. |
| Electric Circuits | 3.2 | **4.0** | Long multi-step circuits. |
| Signals & Systems | 3.1 | 3.2 | Balanced. |
| Power Systems | 3.0 | 2.8 | Many 1-mark conceptual questions. Read theory carefully. |
| Control Systems | 2.0 | 2.6 | |
| Analog Electronics | 2.1 | 2.6 | |
| Power Electronics | 2.1 | 2.5 | Waveform-based numericals. |
| Electromagnetic Fields | 0.9 | 1.5 | |
| Digital Electronics | 0.9 | 1.5 | |
| Measurements | 1.0 | 0.9 | Short conceptual questions. |

---

## 3. Topic weightage within each subject

The "Years asked" column shows how many of the last 11 papers had at least one question on that topic. 11/11 means it is effectively guaranteed.

#### Engineering Mathematics (≈12.5, rising)
| Topic | Avg marks (2016–26) | Avg marks (2007–26) | Years asked (of 11) | Total Qs (20 yrs) |
|---|---:|---:|---:|---:|
| Calculus (limits, maxima/minima, integrals, mean value theorem) | 3.8 | 3.5 | 11/11 | 58 |
| Linear Algebra (eigenvalues, rank, systems of equations) | 3.0 | 3.0 | 11/11 | 48 |
| Probability & Statistics | 1.9 | 1.9 | 9/11 | 31 |
| Complex Variables (contour integrals, residues) | 1.4 | 1.0 | 9/11 | 18 |
| Differential Equations | 1.2 | 1.2 | 8/11 | 21 |
| Vector Calculus | 0.9 | 0.9 | 6/11 | 13 |
| Numerical Methods | 0.2 | 0.6 | 2/11 | 8 |

#### Electric Circuits (≈11.2)
| Topic | Avg marks (2016–26) | Avg marks (2007–26) | Years asked (of 11) | Total Qs (20 yrs) |
|---|---:|---:|---:|---:|
| Network Theorems, DC & general circuit solving* | 6.0 | 7.7 | 11/11 | 122 |
| Transients (RL/RC/RLC, switching) | 2.1 | 1.9 | 10/11 | 29 |
| Three-Phase Circuits | 1.2 | 0.8 | 6/11 | 15 |
| Two-Port Networks | 1.1 | 1.1 | 6/11 | 14 |
| AC Steady State & Resonance | 0.7 | 1.1 | 5/11 | 20 |
| Magnetically Coupled Circuits | 0.2 | 0.2 | 1/11 | 4 |

\*Catch-all topic; it includes many AC phasor problems.

#### Electrical Machines (≈11.0)
| Topic | Avg marks (2016–26) | Avg marks (2007–26) | Years asked (of 11) | Total Qs (20 yrs) |
|---|---:|---:|---:|---:|
| Transformers | 3.3 | 3.4 | 11/11 | 55 |
| Induction Machines | 2.8 | 3.3 | 11/11 | 55 |
| Synchronous Machines | 2.5 | 2.0 | 11/11 | 33 |
| DC Machines | 1.9 | 2.3 | 9/11 | 36 |
| Electromechanical Energy Conversion & Special Machines | 0.5 | 0.3 | 3/11 | 5 |

#### Signals & Systems (≈9.5)
| Topic | Avg marks (2016–26) | Avg marks (2007–26) | Years asked (of 11) | Total Qs (20 yrs) |
|---|---:|---:|---:|---:|
| Signal Basics & LTI Systems (properties, convolution, impulse response)* | 7.0 | 6.8 | 11/11 | 108 |
| Fourier Series & Transform | 1.8 | 1.9 | 9/11 | 35 |
| Laplace Transform | 0.6 | 0.7 | 4/11 | 12 |
| Sampling | 0.1 | 0.1 | 1/11 | 3 |
| Z-Transform | 0.1 | 0.1 | 1/11 | 2 |

\*Catch-all topic. Many Fourier, Laplace and Z questions land here. The concept counts in section 4 are more reliable: Z-transform appeared in 8/11 years and Fourier in 10/11.

#### Power Systems (≈8.5, most stable)
| Topic | Avg marks (2016–26) | Avg marks (2007–26) | Years asked (of 11) | Total Qs (20 yrs) |
|---|---:|---:|---:|---:|
| Per-Unit, Y-bus & Load Flow | 2.6 | 2.6 | 9/11 | 43 |
| Faults & Symmetrical Components | 2.0 | 2.2 | 10/11 | 36 |
| Transmission Lines & Parameters (ABCD, GMR/GMD, compensation, HVDC) | 1.6 | 2.1 | 9/11 | 37 |
| Stability, Economic Dispatch & Frequency Control | 1.4 | 1.6 | 7/11 | 26 |
| Protection & Switchgear | 0.8 | 0.6 | 5/11 | 10 |

#### Control Systems (≈7.2)
| Topic | Avg marks (2016–26) | Avg marks (2007–26) | Years asked (of 11) | Total Qs (20 yrs) |
|---|---:|---:|---:|---:|
| Block Diagram, Signal Flow Graph & Transfer Function | 2.6 | 3.2 | 11/11 | 49 |
| Stability: Routh & Root Locus | 1.1 | 1.1 | 5/11 | 18 |
| Frequency Response (Bode/Nyquist/Polar) | 1.0 | 1.1 | 6/11 | 19 |
| State Space | 0.9 | 1.1 | 5/11 | 17 |
| Time Response & Steady-State Error | 0.9 | 0.8 | 7/11 | 13 |
| Compensators & Controllers | 0.6 | 0.8 | 5/11 | 10 |

#### Analog Electronics (≈7.4, volatile)
| Topic | Avg marks (2016–26) | Avg marks (2007–26) | Years asked (of 11) | Total Qs (20 yrs) |
|---|---:|---:|---:|---:|
| BJT & MOSFET (biasing, small-signal) | 3.6 | 3.0 | 11/11 | 52 |
| Diode Circuits | 1.6 | 1.5 | 7/11 | 22 |
| Op-Amp Circuits | 1.4 | 1.5 | 6/11 | 25 |
| Amplifiers, Feedback & Oscillators | 0.8 | 0.6 | 4/11 | 8 |

#### Power Electronics (≈7.1, volatile)
| Topic | Avg marks (2016–26) | Avg marks (2007–26) | Years asked (of 11) | Total Qs (20 yrs) |
|---|---:|---:|---:|---:|
| DC-DC Converters (buck/boost/buck-boost) | 2.1 | 1.8 | 9/11 | 25 |
| Phase-Controlled Rectifiers | 1.7 | 1.9 | 8/11 | 34 |
| Inverters & AC Voltage Controllers (incl. PWM) | 1.6 | 1.4 | 8/11 | 23 |
| Power Devices (SCR, IGBT, MOSFET switching) | 1.6 | 1.5 | 9/11 | 24 |
| Electric Drives | 0.3 | 0.3 | 2/11 | 6 |

#### Electromagnetic Fields (≈3.9, rising)
| Topic | Avg marks (2016–26) | Avg marks (2007–26) | Years asked (of 11) | Total Qs (20 yrs) |
|---|---:|---:|---:|---:|
| Electrostatics (charges, fields, potential, capacitance) | 2.7 | 2.1 | 11/11 | 33 |
| Magnetostatics & Inductance | 0.9 | 0.7 | 6/11 | 14 |
| Maxwell's Equations & Waves | 0.3 | 0.1 | 2/11 | 2 |

#### Digital Electronics (≈3.8, falling)
| Topic | Avg marks (2016–26) | Avg marks (2007–26) | Years asked (of 11) | Total Qs (20 yrs) |
|---|---:|---:|---:|---:|
| Boolean Algebra, K-map & Logic Gates | 2.0 | 1.9 | 8/11 | 31 |
| Sequential Circuits (flip-flops, counters) | 1.2 | 1.5 | 7/11 | 25 |
| Number Systems, ADC/DAC (& old 8085 microprocessor) | 0.6 | 1.1 | 3/11 | 17 |
| Combinational (MUX/decoder) | 0.0 | 0.1 | 0/11 | 2 |

#### Measurements (≈2.9, falling)
| Topic | Avg marks (2016–26) | Avg marks (2007–26) | Years asked (of 11) | Total Qs (20 yrs) |
|---|---:|---:|---:|---:|
| Instruments (PMMC / moving iron / dynamometer) | 1.1 | 1.5 | 7/11 | 31 |
| Errors, CRO & Digital Instruments | 0.6 | 0.7 | 4/11 | 15 |
| Bridges | 0.6 | 0.7 | 4/11 | 11 |
| Power & Energy Measurement (wattmeters) | 0.5 | 0.5 | 3/11 | 7 |
| Instrument Transformers (CT/PT) | 0.2 | 0.1 | 2/11 | 3 |

---

## 4. Most repeated concepts (last 11 papers, 2016–26)

These are counted by keyword, so they are minimum counts. If anything, the real numbers are higher.

**Appeared in 10 or 11 of the last 11 years. Treat these as guaranteed:**
- Transformers: equivalent circuit, OC/SC tests, efficiency, regulation, connections and vector groups. **11/11**
- Synchronous machines: excitation, power angle, infinite bus, V-curves. **11/11**
- Induction motors: slip, torque-slip curve, equivalent circuit, starting. **11/11**
- Magnetic field and flux density problems (EMF). **10/11**
- Transmission lines: ABCD parameters, surge impedance loading (SIL), Ferranti effect, GMR. **10/11**
- LTI system properties: causality, BIBO stability, time-invariance. **10/11**
- DC machines: back EMF, speed, torque, speed control. **10/11**
- Differential equations: solving and initial-value problems. **10/11**
- Y-bus and load flow. **10/11**
- Fourier series and transform. **10/11**
- Two-port parameters. **10/11**
- Complex contour integrals and residues. **10/11**
- BJT biasing and small-signal analysis. **10/11**

**Appeared in 8 or 9 years. Very likely:**
- Diode circuits
- SCR and thyristor basics
- Boolean algebra and K-maps
- Inverters and PWM
- Electrostatics (charges, potential)
- Op-amps
- Buck and boost converters
- Eigenvalues
- Bode plots, gain margin and phase margin
- Per-unit system
- Symmetrical faults
- Sequence components
- Thevenin and Norton equivalents
- Flip-flops and counters
- State space
- Z-transform
- Vector calculus

**Appeared in 6 or 7 years. Likely:**
- Probability
- Switching transients
- Relays and circuit breakers
- Drives and four-quadrant operation
- MOSFET circuits
- Economic dispatch
- Controlled rectifiers (firing angle)
- Maxima and minima
- Measuring instruments
- Compensators and PID controllers
- Measurement errors
- Random variables
- Nyquist plots
- Second-order system response

**Rare in recent papers (1 of 11 years). Low priority:**
- 8085 microprocessor (likely dropped from the current syllabus; check the official GATE 2028 syllabus)
- CRO and Lissajous figures
- CT and PT
- Pure resonance questions

---

## 5. Question format trends

| Year | MCQ | NAT | MSQ |
|---|---:|---:|---:|
| 2016–2023 (avg) | ~39 | ~26 | — |
| 2024 | ~35 | ~23 | ~7 |
| 2025 | ~45 | ~18 | ~2 |
| 2026 | ~47 | ~13 | ~5 |

These counts come from detecting answer options in the OCR text, so treat them as rough.

- **NAT has no negative marking.** Always attempt it, even with a reasoned estimate.
- **MSQs started in 2024** and also have no negative marking, but you need *all* the correct options to score. They are mostly conceptual statement-checking in Maths, Machines and Power Systems.
- Wrong MCQ answers cost 1/3 of the marks: −0.33 for a 1-mark question and −0.66 for a 2-mark question.

---

## 6. What this means for your preparation

### Priority tiers (marks you can expect per hour of study)
| Tier | Subjects | Expected marks | Strategy |
|---|---|---:|---|
| **S: must master** | General Aptitude, Engineering Maths | 15 + 12–14 | Easiest marks to secure. Target 24 or more out of about 28. Practise steadily all through the year. |
| **A: core** | Circuits, Machines, Signals & Systems + Control | 11 + 11 + 16.7 | Most of the paper. Solve every PYQ from 2007 onward. |
| **B: reliable** | Power Systems | 8.5 | Stable from year to year. Cover per-unit, Y-bus, faults, transmission lines and economic dispatch. |
| **B: high-swing** | Analog, Power Electronics | 7.4 + 7.1 | Can reach 10–13 in a bad year. Focus on BJT/MOSFET and DC-DC converters. |
| **C: selective** | EMF, Digital, Measurements | 3.9 + 3.8 + 2.9 | Prepare only the topics asked 7 or more times in 11 years (electrostatics, K-maps, flip-flops, instruments). Skip deep theory. |

### Changes to the study plan
1. **Maths:** spend more time here, about 4–5 hours a week instead of 3–4. Concentrate on calculus, linear algebra, probability and complex variables.
2. **EMF:** allow about 1.5 weeks, mostly electrostatics and vector calculus. Its weight has roughly doubled since 2015.
3. **Digital and Measurements:** cut these to about 1.5 weeks each. Skip 8085 unless the GATE 2028 syllabus lists it.
4. **Machines:** keep all 6 weeks. Transformers and induction machines alone are worth about 6 marks a year.
5. **Signals & Systems and Control:** study them back to back, as already planned. Treat Laplace and transfer functions as one unit.

### How to use the PYQ question bank
`PYQ_Question_Bank_by_Topic.csv` (open it in Excel) lists every question with its year, Q.No, marks, subject and topic. After finishing a topic, filter to it and solve all of its questions in date order, newest first.

---

## Data files
- `ocr_text/EE20xx.txt`: extracted text of each paper, so OCR never needs to be redone.
- `ocr_text/classified.json`: every question with its subject, topic and marks.
- `ocr_text/overrides.json`: the 259 manual corrections.
- `ocr_text/scripts/`: the pipeline. Run `split.py` → `classify.py` → `stats.py` to regenerate the numbers, for example after adding the 2027 paper.
- `PYQ_Question_Bank_by_Topic.csv`: the topic-wise practice list.
- `GATE_EE_Topic_by_Year.md`: marks for every topic in every paper, 2007–2026 (regenerate with `scripts/topic_years.py`).
- `GATE_EE_Microtopic_Analysis.md`: every topic split into microtopics (regenerate with `scripts/microtopics.py`).
