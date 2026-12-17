# The Complete Guide to Remembering What You Study for GATE EE

---

## Part 0: How memory works

Your brain does three things with information:

1. **Encode**: take it in while studying.
2. **Store**: keep it, which happens mostly during sleep.
3. **Retrieve**: pull it out in the exam hall.

Most students only practise step 1 (reading and watching lectures). But the exam tests step 3. **Every time you pull a memory back out, it gets stronger.** That's the whole idea behind this guide.

**The forgetting curve:** without review, you lose most of a new topic within a few days. With each well-timed review, the curve flattens. After 4 or 5 reviews spread over 2 months, the topic stays with you for years.

```
Memory
100% |*
     | *    review     review          review
     |  *   /\*        /\  *          /\     *
     |   * /   *      /      *       /          *  *  *
     |    *      *  /           * /
     |             *
     +-------------------------------------------------> Time
       Day1  Day2  Day4    Day8        Day21
```

---

## Part 1: Active recall (the most important technique)

**Rule:** after learning anything, close the book and try to produce it from memory before you look again.

### Example 1: Blank-page recall
You just studied **DC machines**. Close everything, take a blank page and write all you remember:

```
DC Machines – from memory
- EMF: E = PΦNZ / 60A
- Lap winding: A = P   |   Wave winding: A = 2
- Motor: V = Eb + IaRa   |   Generator: E = V + IaRa
- Torque: T ∝ ΦIa
- Series motor: never start at no-load. Speed → dangerous
- Speed control: armature voltage (below base), field flux (above base)
- ??? forgot: losses breakdown, condition for max efficiency
```

The lines marked `???` are your **real gaps**. Re-study only those. 10 minutes of this beats 1 hour of re-reading.

### Example 2: Turn your notes into questions
Don't write notes as statements. Write them as questions.

| ❌ Passive note | ✅ Recall note |
|---|---|
| "Synchronous speed Ns = 120f/P" | "Formula for synchronous speed? What happens to Ns if poles double?" |
| "Routh array: sign changes = RHP poles" | "What do sign changes in the first column of the Routh array tell you?" |
| "Laplace of e^(-at) = 1/(s+a)" | "L{e^(-at)} = ? Where is the pole?" |

Cover the right half of the page and quiz yourself.

### Example 3: Recall during lectures
Watching a 1-hour lecture on **Power Factor Correction**:
- Pause every 10 to 12 minutes.
- Say out loud or write: "What did they just teach? Why does a capacitor improve pf?"
- Only then continue.

---

## Part 2: Spaced repetition (when to review)

**Rule:** review each topic just before you would forget it, at growing gaps.

### Standard schedule

| Review | Gap after learning | Time needed |
|---|---|---|
| R1 | 1 day | 15 min |
| R2 | 3 days | 10 min |
| R3 | 7 days | 10 min |
| R4 | 21 days | 10 min |
| R5 | 60 days | 5–10 min |

### Example with real dates
You learn **Transformer equivalent circuit and tests (OC/SC)** on **17 Dec 2026**:

| Review | Date | What you do |
|---|---|---|
| R1 | 18 Dec | Blank-page recall + 5 easy problems |
| R2 | 20 Dec | Redraw the equivalent circuit from memory, 5 PYQs |
| R3 | 24 Dec | Anki cards + 5 mixed problems |
| R4 | 7 Jan 2027 | Timed 10-question mini test |
| R5 | 15 Feb 2027 | Quick formula check only |

**How to track it:** keep a simple table in a notebook or spreadsheet:

```
Topic                  | Learned | R1    | R2    | R3    | R4    | R5
Transformer – Eq. ckt  | 17 Dec  | 18 ✓  | 20 ✓  | 24    | 7 Jan | 15 Feb
Network – Thevenin     | 18 Dec  | 19    | 21    | 25    | 8 Jan | 16 Feb
```

### Anki: spaced repetition done for you
Anki (free app) schedules the reviews automatically.

**Good vs bad Anki cards:**

| ❌ Bad card (too big) | ✅ Good cards (one fact each) |
|---|---|
| Front: "Explain induction motor" | Front: "Slip formula?" → Back: s = (Ns − N)/Ns |
| | Front: "Slip at maximum torque?" → Back: s_m = R₂/X₂ |
| | Front: "Does max torque depend on rotor resistance?" → Back: **No.** Only the slip at which it occurs changes |
| | Front: "Rotor frequency in terms of slip?" → Back: f_r = s·f |

**Rule:** one card, one fact, answerable in under 10 seconds. Do 15 to 20 minutes daily, without missing a day.

---

## Part 3: Interleaving (mix your topics)

**Rule:** don't practise one type of problem 30 times in a row. Mix subjects and types.

### Example: blocked vs interleaved session

**❌ Blocked (feels easy, poor retention):**
```
Q1–Q20: all Thevenin's theorem problems
```
By Q5 you're on autopilot, copying the same steps without recognising anything.

**✅ Interleaved (feels harder, much better retention):**
```
Q1: Thevenin equivalent (Networks)
Q2: Find slip from speed (Machines)
Q3: Routh stability (Control)
Q4: Fourier series coefficient (Signals)
Q5: Max efficiency of transformer (Machines)
Q6: Superposition (Networks)
Q7: Steady-state error, type-1 system (Control)
...
```

**Why it works:** in GATE, no one tells you "this is a Thevenin question." You have to **recognise** the type. Interleaving trains exactly that skill.

---

## Part 4: Elaboration (keep asking "why?")

**Rule:** connect every fact to a reason. Facts with reasons attached are much harder to forget.

### Example 1: Why does an induction motor never run at synchronous speed?
- **Bare fact:** "Induction motor speed < Ns." (easy to forget)
- **Elaborated chain:**
  - If rotor speed = Ns, then the rotor moves *with* the rotating field.
  - So there's no relative motion, and the rotor conductors cut no flux.
  - No flux cutting means no induced EMF, so no rotor current.
  - No rotor current means **no torque**, so the rotor slows down.
  - So it must always run below Ns. **That gap is the slip.**

Now you don't need to memorise "s ≠ 0". You **understand** it.

### Example 2: Why is the transformer core laminated?
- Alternating flux induces circulating currents in the core (**eddy currents**).
- Eddy current loss ∝ t² (thickness squared).
- Thin insulated laminations cut the current path, so the loss drops sharply.
- **Bonus link:** silicon steel is used to reduce **hysteresis** loss (a different loss, which lamination doesn't fix).

### Example 3: Why does the maximum torque of an induction motor not depend on R₂?
- T_max ∝ 1/(2X₂), with no R₂ in it.
- Changing R₂ only shifts **where** (at what slip) T_max happens.
- **Application:** slip-ring motors add external resistance at start to get maximum torque **at starting** (s = 1, so R₂ = X₂).

Ask "why?" 3 times on every key fact.

---

## Part 5: Derive instead of memorising

**Rule:** if you can rebuild a formula in 60 seconds, you never have to fear forgetting it.

### Example 1: Condition for maximum efficiency of a transformer
Let x = fraction of full load, S = rating, Pᵢ = iron loss, P_cu = full-load copper loss.

```
η = xS·cosφ / (xS·cosφ + Pᵢ + x²·P_cu)

Maximise η → minimise losses per unit output:
d/dx [ (Pᵢ + x²P_cu) / x ] = 0
→ −Pᵢ/x² + P_cu = 0
→ Pᵢ = x²·P_cu

Result: Max efficiency when COPPER LOSS = IRON LOSS
        Load at max efficiency: x = √(Pᵢ / P_cu)
```

**GATE-style example:** a 100 kVA transformer has Pᵢ = 1 kW, P_cu(FL) = 4 kW.
x = √(1/4) = 0.5, so maximum efficiency occurs at **50 kVA**.

### Example 2: Second-order system time response (Control)
Once you know the poles are at s = −ζωₙ ± jω_d, where ω_d = ωₙ√(1−ζ²):

| Quantity | Formula | How to rebuild it |
|---|---|---|
| Peak time | t_p = π / ω_d | First peak = half a cycle of the damped oscillation |
| Peak overshoot | Mp = e^(−ζπ/√(1−ζ²)) | Put t_p into the envelope e^(−ζωₙt) |
| Settling time (2%) | t_s = 4 / (ζωₙ) | Envelope e^(−ζωₙt) = 0.02 → ζωₙt ≈ 4 |
| Rise time | t_r = (π − θ)/ω_d, θ = cos⁻¹ζ | From the angle of the pole |

You learn the **2 core ideas** (pole location + envelope), not 4 separate formulas.

### Example 3: Synchronous speed
Don't memorise Ns = 120f/P blindly:
- The field makes f revolutions per second per **pair** of poles.
- Number of pole pairs = P/2, so rev/sec = f/(P/2) = 2f/P.
- Rev/min = 60 × 2f/P = **120f/P** ✓

---

## Part 6: Dual coding (words + pictures)

**Rule:** for every concept, keep a diagram next to the words. The brain stores images and words in separate systems, so you get two routes back to the memory.

### Examples for GATE EE
| Topic | The picture to draw from memory |
|---|---|
| Transformer on load | Phasor diagram: V₁, E₁, I₀ (Iμ + Iw), I₂', drops |
| Induction motor | Torque-slip curve with the stable/unstable region and s_m marked |
| Synchronous machine | V-curves and inverted-V curves (pf vs field current) |
| Control | Bode plot asymptotes: −20 dB/dec per pole, +20 per zero |
| Power systems | Power-angle curve P = (EV/X)·sinδ, with the equal-area criterion |
| Power electronics | Output waveforms of a full converter at α = 30°, 60°, 90° |

**Practice:** once a week, take a blank A4 sheet and draw **all the major diagrams of one subject** from memory.

---

## Part 7: Mnemonics (for dry facts and lists)

**Use only for facts that have no logic behind them.** For everything else, use elaboration.

### Example 1: Fleming's rules
- **Left hand = Motor** ("**L**eft = **M**otor": think "**LM**", like an LM317 regulator)
- **Right hand = Generator**
- Fingers: **F-B-I** → Thumb = **F**orce/motion, Index = **B** field, Middle = **I** current

### Example 2: Types of buses in load flow
| Bus | Known | Unknown |
|---|---|---|
| Slack | V, δ | P, Q |
| PV (generator) | P, V | Q, δ |
| PQ (load) | P, Q | V, δ |

**Memory trick:** "**The slack bus is the reference**, so it fixes the angle (δ = 0) and voltage. A **load** can't control voltage, so it knows only how much power it draws (P, Q). A **generator** controls P and V."

### Example 3: Frequency vs severity of faults
- **Frequency (most → least common):** LG > LL > LLG > LLL
- **Severity:** exactly the **reverse** (LLL most severe, but rarest)
- Trick: "**The rarest is the worst.**"

### Example 4: Measuring instruments
- **PMMC** = **P**ermanent magnet, so it needs a fixed direction: **DC only**
- **MI** (Moving Iron) = deflection ∝ I², so the sign doesn't matter: **AC and DC**
- Trick: "Squared means the sign doesn't matter."

### Example 5: Memory palace (for longer lists)
List: **losses in a DC machine**. Walk through your house:
1. **Main door:** copper wire wrapped around the handle → **copper losses** (armature, field)
2. **Living room:** a fan spinning, hot and humming → **mechanical losses** (friction, windage)
3. **Kitchen:** a hot iron pan → **iron losses** (hysteresis + eddy current)
4. **Bedroom:** a small leftover crumb → **stray load losses**

In the exam, mentally "walk" the house and each loss appears.

---

## Part 8: The Feynman technique (find hidden gaps)

**Steps:**
1. Pick a concept.
2. Explain it out loud in simple words, as if to a Class 8 student.
3. Wherever you stumble or reach for jargon, that's your gap.
4. Go back, fix it, and explain again.

### Example: armature reaction
> "When a generator gives current, the armature current makes its own magnetic field. This field pushes against and twists the main field from the poles. So the main field gets **distorted** (bent) and slightly **weakened**. Because it's bent, the neutral point where brushes should sit **shifts**. That causes sparking at the brushes. We fix it using **interpoles** and **compensating windings**..."

If you couldn't explain *why* the neutral plane shifts, or *what* compensating windings do, you've found exactly what to re-study.

---

## Part 9: Error log (the fastest way to gain marks)

**Rule:** every wrong or guessed question goes into a log. Then you re-solve it later.

### Example error log
| # | Date | Subject | Question summary | My mistake | Correct idea | Re-solve 1 (+3d) | Re-solve 2 (+14d) |
|---|---|---|---|---|---|---|---|
| 1 | 17 Dec | Machines | Max-efficiency load of a 100 kVA transformer | Used Pᵢ = P_cu at full load | x = √(Pᵢ/P_cu) | 20 Dec | 31 Dec |
| 2 | 17 Dec | Control | Steady-state error, type-1 system, step input | Wrote 1/(1+Kp) | Type-1 + step means **e_ss = 0** | 20 Dec | 31 Dec |
| 3 | 18 Dec | Networks | Power across a dependent source | Sign convention error | Passive sign convention: current enters + terminal | 21 Dec | 1 Jan |

**Label each mistake type:**
- 🔴 **Concept gap:** didn't know it (re-study)
- 🟡 **Silly mistake:** calculation or sign (slow down, double-check units)
- 🔵 **Misread question:** underline key words while reading

After a month you'll see a pattern, like "60% of my mistakes are sign errors." Then you know exactly what to fix.

---

## Part 10: PYQs as recall tests

Previous Year Questions are the best recall test there is, because they show **what GATE actually asks**.

**How to use them:**
1. **Round 1 (while learning a topic):** solve that topic's PYQs right after studying it.
2. **Round 2 (2–3 months later):** solve them again without looking at your old solutions.
3. **Round 3 (final months):** full mixed papers, timed.

**Example:** after finishing *Transformers*, solve all transformer PYQs from about 2000 to 2026. You'll notice repeats like:
- Max efficiency condition
- All-day efficiency
- OC/SC test parameter calculation
- Parallel operation and load sharing

These repeating patterns are what you should remember best.

---

## Part 11: How to handle each GATE EE subject

| Subject | Main memory challenge | Best technique |
|---|---|---|
| **Engineering Maths** | Formulas + methods | Anki for formulas, daily 5 mixed problems |
| **Electric Circuits** | Methods, sign conventions | Interleaved practice, error log |
| **Electromagnetic Fields** | Concepts, vector formulas | Derivations, Feynman technique |
| **Signals & Systems** | Transform pairs, properties | Anki (Laplace/Fourier/Z pairs), derive properties |
| **Electrical Machines** | Many formulas + phasor diagrams | Derive + draw diagrams + Anki |
| **Power Systems** | Formulas, per-unit, fault types | Mnemonics + PYQs + Anki |
| **Control Systems** | Time/frequency response formulas | Derive from pole location, draw Bode/root locus |
| **Measurements** | Instrument facts, bridges | Mnemonics + comparison tables |
| **Analog Electronics** | Circuit behaviour | Draw + explain, solve many problems |
| **Digital Electronics** | K-maps, logic | Practice, very little memorising |
| **Power Electronics** | Waveforms, output formulas | Draw waveforms from memory, derive Vavg |
| **General Aptitude** | Vocab, reasoning | Daily 10 questions, Anki for vocab |

---

## Part 12: Sleep, exercise and the physical side

- **Sleep 7–8 hours.** Memories from the day get fixed in place during deep sleep. All-nighters erase much of what you learned that day.
- **Study your hardest topic in the morning**, when your mind is fresh.
- **Review lightly before bed** (10 minutes). That material gets processed overnight.
- **Exercise:** even a 20-minute walk improves memory.
- **Phone in another room** while studying. Each switch between tasks breaks encoding.
- **Pomodoro:** 50 minutes of study, 10 minutes of break (walk, water, no phone).

---

## Part 13: A complete daily routine

```
06:30 – 07:00   Anki reviews (formulas, all subjects)
07:00 – 09:30   NEW topic (hardest subject). Learn → close book → blank-page recall
09:30 – 10:00   Break + breakfast
10:00 – 12:00   PYQs of the topic you just learned
12:00 – 13:30   Lunch + rest
13:30 – 15:30   Spaced reviews due today (from your revision tracker)
15:30 – 16:00   Break / walk
16:00 – 18:00   Interleaved practice: 15–20 mixed questions across 4+ subjects
18:00 – 19:00   Exercise / free
19:00 – 20:30   Second subject (lighter: Maths or GA)
20:30 – 21:00   Error log: add today's mistakes, re-solve the due ones
22:00 – 22:10   Bedtime recall: write today's key points from memory
22:30           Sleep
```

### Weekly routine
| Day | Special task |
|---|---|
| Mon–Sat | Daily routine above |
| **Sunday morning** | Full mixed test (3 hours, GATE pattern) |
| **Sunday afternoon** | Analyse the test, update the error log |
| **Sunday evening** | Redraw one subject's diagrams + update formula sheets |

---

## Part 14: A 30-day starter plan

| Week | Focus | Goal |
|---|---|---|
| **Week 1** | Install Anki. Start an error log and revision tracker. Use active recall on whatever you're studying now | Build the habits |
| **Week 2** | Add interleaved practice sessions. Make 10–15 Anki cards daily | 100+ cards in the deck |
| **Week 3** | Feynman technique on 1 concept daily. Start drawing diagrams from memory | Find hidden gaps |
| **Week 4** | First Sunday mock test. Review the error log patterns | Measure progress, adjust |

**Measuring progress:** each month, solve 20 random PYQs from topics studied 4+ weeks ago. If you score above 70%, your memory system is working. Below that, increase your reviews and recall practice.

---

## The 10 rules in short

1. **Test yourself, don't re-read.**
2. **Review at 1, 3, 7, 21 and 60 days.**
3. **Mix subjects in practice.**
4. **Ask "why?" 3 times.**
5. **Derive formulas, don't cram them.**
6. **Draw every concept.**
7. **Use mnemonics only for dry facts.**
8. **Explain it simply (Feynman).**
9. **Log every mistake and re-solve it.**
10. **Sleep 7–8 hours.**
