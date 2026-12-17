# Speed Math and Solving Problems in Your Head for GATE EE

---

## Part 0: Set the right goal first

**GATE facts that shape the strategy:**
- 65 questions in 180 minutes, so about **2.7 minutes per question** on average.
- You get an **on-screen virtual calculator** (clicked with the mouse, slow) and a **scribble pad**.
- About a third of the questions are **NAT** (numerical answer, no options). These need exact values.

**So the real goal is:**
1. Solve **1-mark questions mostly in your head** (under 1.5 minutes).
2. Solve **2-mark questions with a mental plan and only 2–4 numbers written down** (under 3 minutes).
3. Use the calculator **only for the final messy step** of a NAT (like 0.8 × 1.732 × 415 × 12.6).

Solving "everything mentally" isn't the aim. The aim is **never wasting time on paper for steps your brain can do faster.** Accuracy comes first, speed second.

---

## Part 1: The mental number bank (memorise these cold)

Many problems repeat the same 50–60 numbers. If you know them instantly, half the arithmetic disappears.

### 1.1 Roots and constants
| Value | Number | Value | Number |
|---|---|---|---|
| √2 | 1.414 | 1/√2 | 0.707 |
| √3 | 1.732 | 1/√3 | 0.577 |
| √3/2 | 0.866 | √5 | 2.236 |
| √6 | 2.449 | √7 | 2.646 |
| √10 | 3.162 | π | 3.1416 |
| 2π | 6.283 | 1/(2π) | 0.159 |
| π² | 9.87 | e | 2.718 |

### 1.2 Exponentials (very important for transients and control)
| e^(−x) | Value | Meaning |
|---|---|---|
| e^(−1) | 0.368 | After 1τ, 36.8% remains (63.2% charged) |
| e^(−2) | 0.135 | After 2τ, 86.5% charged |
| e^(−3) | 0.050 | After 3τ, 95% charged |
| e^(−4) | 0.018 | After 4τ, 98% (the 2% settling criterion) |
| e^(−5) | 0.0067 | After 5τ, "fully" charged (99.3%) |
| e^(−0.693) | 0.5 | Half-life = 0.693τ |

### 1.3 Logs and decibels
| | Value | | Value |
|---|---|---|---|
| log 2 | 0.301 | ln 2 | 0.693 |
| log 3 | 0.477 | ln 3 | 1.099 |
| log 5 | 0.699 | ln 10 | 2.303 |
| log 7 | 0.845 | | |

**dB shortcuts (voltage, 20 log):**
| Ratio | dB | Ratio | dB |
|---|---|---|---|
| ×2 | +6 dB | ×0.5 | −6 dB |
| ×10 | +20 dB | ×0.1 | −20 dB |
| ×√2 | +3 dB | ×0.707 | −3 dB |
| ×4 | +12 dB | ×100 | +40 dB |
| ×5 | +14 dB | ×20 | +26 dB |

**Example:** gain = 50 → 50 = 100/2 → 40 − 6 = **34 dB**. No calculator needed.

### 1.4 Fractions ↔ decimals
| Fraction | Decimal | Fraction | Decimal |
|---|---|---|---|
| 1/3 | 0.333 | 1/8 | 0.125 |
| 1/6 | 0.1667 | 1/9 | 0.111 |
| 1/7 | 0.142857 | 1/11 | 0.0909 |
| 1/12 | 0.0833 | 1/16 | 0.0625 |
| 3/8 | 0.375 | 5/8 | 0.625 |
| 2/7 | 0.2857 | 5/6 | 0.833 |

### 1.5 Squares, cubes, powers of 2
- **Squares up to 30** (e.g. 17² = 289, 23² = 529, 27² = 729)
- **Cubes up to 15** (e.g. 12³ = 1728, 15³ = 3375)
- **Powers of 2 up to 2¹⁶** (1024, 2048, 4096, 8192, 16384, 32768, 65536). Needed for digital electronics and ADC questions.

### 1.6 Trig and standard angles
| θ | sin | cos | tan |
|---|---|---|---|
| 30° | 0.5 | 0.866 | 0.577 |
| 45° | 0.707 | 0.707 | 1 |
| 60° | 0.866 | 0.5 | 1.732 |
| 36.87° | 0.6 | 0.8 | 0.75 |
| 53.13° | 0.8 | 0.6 | 1.333 |
| 26.57° | 0.447 | 0.894 | 0.5 |
| 63.43° | 0.894 | 0.447 | 2 |

**The 36.87° / 53.13° pair is gold.** pf = 0.8 is everywhere in machines and power systems: cos φ = 0.8 → sin φ = 0.6, φ = 36.87°.

### 1.7 Pythagorean triples (for impedance magnitudes)
| R | X | \|Z\| | Angle |
|---|---|---|---|
| 3 | 4 | 5 | 53.13° |
| 4 | 3 | 5 | 36.87° |
| 5 | 12 | 13 | 67.4° |
| 8 | 15 | 17 | 61.9° |
| 7 | 24 | 25 | 73.7° |
| 1 | 1 | 1.414 | 45° |
| 1 | 1.732 | 2 | 60° |

Exam setters love these. If you see 6 + j8, it's 2 × (3 + j4), so the magnitude is **10**.

---

## Part 2: Arithmetic speed tricks

### 2.1 Multiplication

**Multiply by 5, 25, 125:**
- × 5 = × 10 ÷ 2 → 68 × 5 = 680 ÷ 2 = **340**
- × 25 = × 100 ÷ 4 → 48 × 25 = 4800 ÷ 4 = **1200**
- × 125 = × 1000 ÷ 8 → 64 × 125 = 64000 ÷ 8 = **8000**

**Difference of squares:** (a + b)(a − b) = a² − b²
- 48 × 52 = 50² − 2² = 2500 − 4 = **2496**
- 97 × 103 = 10000 − 9 = **9991**

**Numbers near 100:**
- 97 × 96 → both short of 100 by 3 and 4 → (97 − 4) = 93 | (3 × 4) = 12 → **9312**
- 104 × 107 → (104 + 7) = 111 | (4 × 7) = 28 → **11128**

**Squares ending in 5:** n5² = n × (n+1) | 25
- 35² = 3×4 | 25 = **1225**
- 85² = 8×9 | 25 = **7225**

**Squares near 50:** (50 + a)² = 2500 + 100a + a²
- 53² = 2500 + 300 + 9 = **2809**
- 47² = 2500 − 300 + 9 = **2209**

**Break apart (distributive):**
- 1.732 × 400 = 1.732 × 4 × 100 = 6.928 × 100 = **692.8**
- 23 × 17 = (20 × 17) + (3 × 17) = 340 + 51 = **391**

### 2.2 Division
- **÷ 5** = × 2 ÷ 10 → 87 ÷ 5 = 17.4
- **÷ 25** = × 4 ÷ 100 → 340 ÷ 25 = 13.6
- **÷ 1.732** = × 0.577 → 400 ÷ √3 = 400 × 0.577 = **230.9 V** (phase voltage of a 400 V system)
- **÷ 0.8** = × 1.25 → 10 kW ÷ 0.8 = **12.5 kVA**
- **÷ 0.6** = × 1.667

### 2.3 Percentages
- **x% of y = y% of x** → 16% of 25 = 25% of 16 = **4**
- **Successive %:** +20% then −20% → 1.2 × 0.8 = 0.96 → **4% net loss**

### 2.4 Approximation formulas (the biggest time-savers)
| Formula | When to use | Example |
|---|---|---|
| (1 + x)ⁿ ≈ 1 + nx | x small (< 0.1) | (1.02)⁵ ≈ 1.10 (exact 1.104) |
| 1/(1 + x) ≈ 1 − x | x small | 1/1.04 ≈ 0.96 (exact 0.9615) |
| √(1 + x) ≈ 1 + x/2 | x small | √1.06 ≈ 1.03 |
| √(a² + b) ≈ a + b/(2a) | b small vs a² | √50 = √(49+1) ≈ 7 + 1/14 = **7.071** ✓ |
| sin θ ≈ θ, tan θ ≈ θ | θ small, in radians | sin 5° ≈ 0.0873 |
| cos θ ≈ 1 − θ²/2 | θ small | |
| \|a + jb\| ≈ a + b²/(2a) | b ≪ a | \|10 + j2\| ≈ 10 + 4/20 = **10.2** (exact 10.198) |

**Example (voltage regulation):** a 5% change in voltage means power changes by about 10% (P ∝ V², so 2 × 5%).

---

## Part 3: Electrical-specific mental shortcuts

### 3.1 Resistors / impedances in parallel
- **Two resistors:** product ÷ sum → 6 ∥ 3 = 18/9 = **2 Ω**
- **n equal resistors:** R/n → four 20 Ω in parallel = **5 Ω**
- **R ∥ kR = kR/(k + 1):**
  - R ∥ R = R/2
  - R ∥ 2R = 2R/3 → 6 ∥ 12 = **4 Ω**
  - R ∥ 3R = 3R/4 → 4 ∥ 12 = **3 Ω**
  - R ∥ 4R = 4R/5 → 5 ∥ 20 = **4 Ω**
- **Three or more:** add conductances → 2 ∥ 3 ∥ 6: 1/2 + 1/3 + 1/6 = 1 → **1 Ω**
- **Parallel is always smaller than the smallest resistor.** Use this to kill wrong options instantly.

### 3.2 Dividers
- **Voltage divider:** V × R_own / R_total
- **Current divider:** I × R_**other** / R_total (the opposite resistor goes on top)
- **Example:** 9 A into 3 Ω ∥ 6 Ω → the 3 Ω gets 9 × 6/9 = **6 A**, and the 6 Ω gets **3 A**. (The smaller R takes the larger current.)

### 3.3 Circuit symmetry (skips whole calculations)
- **Balanced Wheatstone bridge** (R1/R2 = R3/R4) → **no current in the middle branch**. Remove it.
- **Star ↔ delta (equal):** R_Y = R_Δ / 3, R_Δ = 3 R_Y
- **Symmetric networks:** points at equal potential can be joined or separated freely.
- **Ladder networks:** solve from the **far end** toward the source.

### 3.4 Complex numbers / phasors
- **Multiply/divide in polar form**, add/subtract in rectangular form.
- **j rotations:** j = 1∠90°, −j = 1∠−90°, 1/j = −j
- **Operator a = 1∠120° = −0.5 + j0.866**; 1 + a + a² = 0
- **Example:** Z = 3 + j4 Ω, V = 100∠0° V
  - |Z| = 5 (triple), angle 53.13°
  - I = 20∠−53.13° A
  - P = I²R = 400 × 3 = **1200 W**
  - Q = I²X = 400 × 4 = **1600 var**
  - S = 2000 VA, pf = 3/5 = **0.6 lagging**
  - **Not a single pen stroke needed.**

### 3.5 AC power
- **3-phase:** P = √3 V_L I_L cos φ
- **Example:** 400 V, 10 A, pf 0.8 → √3 × 400 = 692.8 → × 10 = 6928 → × 0.8 = **5542 W ≈ 5.54 kW**
- **S, P, Q triangle** with pf 0.8: if S = 100 kVA, then P = 80 kW and Q = 60 kvar (a 3-4-5 triangle again).

### 3.6 RMS and average values
| Waveform | RMS | Average |
|---|---|---|
| Sine (full cycle) | Vm/√2 = 0.707 Vm | 0 |
| Full-wave rectified sine | 0.707 Vm | 2Vm/π = 0.637 Vm |
| Half-wave rectified sine | Vm/2 | Vm/π = 0.318 Vm |
| Square wave (±Vm) | Vm | 0 |
| Triangle / sawtooth | Vm/√3 | 0 (symmetric) |
| DC + sine | √(Vdc² + Vm²/2) | Vdc |
| Sum of harmonics | √(V₀² + V₁rms² + V₂rms² + …) | — |

**Example:** v = 10 + 20 sin ωt → RMS = √(100 + 200) = √300 = 10√3 = **17.32 V**.

### 3.7 Machines
**Synchronous speed at 50 Hz:** Ns = 3000 ÷ (pole pairs)
| Poles | 2 | 4 | 6 | 8 | 10 | 12 |
|---|---|---|---|---|---|---|
| Ns (rpm) | 3000 | 1500 | 1000 | 750 | 600 | 500 |

**At 60 Hz:** 3600, 1800, 1200, 900, 720, 600.

**Find poles from speed:** a motor running at 960 rpm → the nearest Ns above it is 1000 → **6 poles**, s = 40/1000 = **0.04**.

**Induction motor power split (memorise the ratio):**
```
Air-gap power (Pg) : Rotor Cu loss : Mechanical power
        1          :      s        :     (1 − s)
```
**Example:** Pg = 10 kW, s = 0.04 → Cu loss = **400 W**, mechanical = **9.6 kW**.

### 3.8 Per-unit and faults
- **Change of base:** Z_pu,new = Z_pu,old × (S_new/S_old) × (V_old/V_new)²
- **3-phase fault current (pu)** = 1/X_pu → X = 0.1 pu gives **10 pu**
- **Fault MVA** = Base MVA / X_pu → 100 MVA / 0.2 = **500 MVA**
- **Example:** X = 0.1 pu on 50 MVA; new base 100 MVA, same voltage → 0.1 × 2 = **0.2 pu**

### 3.9 Control systems
**Read ωn and ζ directly:** for s² + 2ζωn s + ωn²:
- ωn = √(constant term)
- ζ = (s coefficient) / (2ωn)

**Peak overshoot table (memorise it):**
| ζ | 0.2 | 0.4 | 0.5 | 0.6 | 0.707 | 0.8 |
|---|---|---|---|---|---|---|
| Mp | 52.7% | 25.4% | 16.3% | 9.5% | 4.3% | 1.5% |

**Stability of a cubic in one line:** s³ + a s² + b s + c is stable **if and only if a, b, c > 0 and ab > c**.
- s³ + 2s² + 3s + K → stable for **0 < K < 6**

**Steady-state error table:**
| System type | Step | Ramp | Parabola |
|---|---|---|---|
| 0 | 1/(1+Kp) | ∞ | ∞ |
| 1 | 0 | 1/Kv | ∞ |
| 2 | 0 | 0 | 1/Ka |

**Final value theorem:** f(∞) = lim(s→0) sF(s). **Initial value:** f(0⁺) = lim(s→∞) sF(s).

### 3.10 Partial fractions: the cover-up method
F(s) = (s + 3) / ((s + 1)(s + 2))
- For the (s + 1) term: cover (s + 1), put s = −1 into the rest → (−1 + 3)/(−1 + 2) = **2**
- For the (s + 2) term: cover (s + 2), put s = −2 → (−2 + 3)/(−2 + 1) = **−1**
- f(t) = **2e^(−t) − e^(−2t)**. Done in 20 seconds, in your head.

### 3.11 Matrices (Engineering Maths)
- **2×2 eigenvalues:** λ² − (trace)λ + det = 0. Or just: **sum = trace, product = det**.
  - [[4, 1], [2, 3]] → trace 7, det 10 → numbers that add to 7 and multiply to 10 → **5 and 2**
- **Triangular / diagonal matrix:** eigenvalues = the diagonal entries.
- **If A has eigenvalue λ:** A^k → λ^k, A⁻¹ → 1/λ, A + kI → λ + k, kA → kλ
- **Singular matrix** (det = 0) → at least one eigenvalue is 0.
- **Rank tricks:** if one row is a multiple of another, rank drops.

### 3.12 Fourier series symmetry (skips whole integrals)
| Symmetry | What's present | What's zero |
|---|---|---|
| Even: f(−t) = f(t) | a₀, cosine terms | All sine terms |
| Odd: f(−t) = −f(t) | Sine terms | a₀ and cosines |
| Half-wave: f(t + T/2) = −f(t) | Odd harmonics only | All even harmonics, a₀ |

**Example:** a square wave that is odd with half-wave symmetry → only **odd sine harmonics**: 1, 3, 5, … Done without integrating.

### 3.13 Power electronics
| Converter | Output |
|---|---|
| 1φ full converter | (2Vm/π) cos α = 0.9 V_rms cos α |
| 3φ full converter | 1.35 V_L cos α |
| 3φ half-wave | 1.17 V_ph cos α |
| Buck | D·Vs |
| Boost | Vs/(1 − D) |
| Buck-boost | D·Vs/(1 − D) (inverted) |

**Example:** boost, Vs = 12 V, D = 0.75 → 12/0.25 = **48 V**.

### 3.14 Quadratic roots by inspection
- **Sum of roots = −b/a, product = c/a.** Guess the pair.
- s² + 7s + 12 → add to 7, multiply to 12 → **−3, −4**
- s² + 4s + 13 → complex: −2 ± j3 (since (s+2)² + 9)

---

## Part 4: Solving a whole problem in your head (the method)

### Step 1: Classify in the first 10 seconds
Read the question once, fully. Ask: **"What type is this?"** (Thevenin? Max efficiency? Second-order response? Fault?)
This is pattern recognition, and it comes from solving PYQs.

### Step 2: Choose the shortest route
Before calculating anything, ask: **"Is there a shortcut?"**
- Symmetry? Balanced bridge? A standard result?
- Can I use a ratio instead of absolute values?
- Can I skip to the answer using a known table (Mp, Ns, steady-state error)?

### Step 3: Work in symbols, plug numbers in at the end
Mental arithmetic is error-prone. Algebra in your head is easier because letters cancel.
- **Example:** "Find the ratio of copper loss at half load to full load." → Cu ∝ I² → (1/2)² = **1/4**. You never need the actual watts.

### Step 4: Keep only 3–4 numbers in your head
Working memory holds about 4 items. So:
- **Round early** when the options are far apart.
- **Chunk:** "6928" is one item, not four digits.
- **Say numbers in words:** "six-nine-two-eight" is easier to hold.
- Anything beyond 4 numbers goes on the scribble pad. That's not a failure.

### Step 5: Estimate before you calculate
Guess the rough answer first (order of magnitude, sign). Then calculate. If the two disagree, you made a mistake.

### Step 6: Check in 10 seconds
- **Units:** does V/A give Ω?
- **Limits:** set R → 0 or ∞, ω → 0 or ∞. Does the formula behave correctly?
- **Sense:** efficiency < 100%, slip between 0 and 1, parallel R < smallest R, pf ≤ 1.

### Step 7: Use the options (MCQs)
- **Kill impossible options** with sense checks.
- **Look at how the options differ:** if they differ by √3, 2 or π, the question is testing exactly that factor. Focus only on it.
- **Back-substitute:** plug an option into the equation (good for roots, eigenvalues, K for stability).

---

## Part 5: Fully worked mental examples

### Example 1: Networks (time: about 30 s)
> 10 V source in series with 2 Ω, feeding 3 Ω ∥ 6 Ω. Find the current in 6 Ω.

- 3 ∥ 6 = 18/9 = **2 Ω**
- Total = 2 + 2 = 4 Ω → I = 10/4 = **2.5 A**
- Current divider: 6 Ω gets 2.5 × 3/9 = 2.5/3 = **0.833 A**
- Check: 3 Ω gets 1.667 A, and 0.833 + 1.667 = 2.5 ✓

### Example 2: Induction motor (time: about 40 s)
> 4-pole, 50 Hz motor runs at 1440 rpm. Rotor input = 10 kW. Find slip, rotor frequency, rotor Cu loss and mechanical power.

- 4 poles at 50 Hz → Ns = **1500**
- s = 60/1500 = **0.04**
- f_r = s·f = 0.04 × 50 = **2 Hz**
- Cu loss = s·Pg = **400 W**
- P_mech = 10 − 0.4 = **9.6 kW**

### Example 3: Transformer efficiency (time: about 60 s)
> 500 kVA transformer: iron loss 2.5 kW, full-load Cu loss 10 kW. Find the load for max efficiency and the max efficiency at unity pf.

- x = √(2.5/10) = √0.25 = **0.5** → **250 kVA**
- Output at upf = 250 kW. Losses = 2.5 + 2.5 = 5 kW (equal at max η)
- η = 250/255. Mental: 5/255 ≈ 1/51 ≈ 1.96% loss → η ≈ **98.04%**

### Example 4: Control system (time: about 60 s)
> G(s) = 25/(s(s + 6)), unity feedback. Find ωn, ζ, Mp, ts, tp and the ramp error.

- Characteristic equation: s² + 6s + 25 = 0
- ωn = √25 = **5**, ζ = 6/(2×5) = **0.6**
- From the table: Mp = **9.5%**
- ts (2%) = 4/(ζωn) = 4/3 = **1.33 s**
- ωd = 5 × √(1 − 0.36) = 5 × 0.8 = **4 rad/s** (the 0.6/0.8 pair again)
- tp = π/4 = **0.785 s**
- Type 1 → Kv = lim sG = 25/6 → ramp error = 6/25 = **0.24**

### Example 5: Power system fault (time: about 30 s)
> Generator 50 MVA, X = 0.1 pu. Find the fault MVA on a 100 MVA base.

- X on 100 MVA base = 0.1 × (100/50) = **0.2 pu**
- Fault MVA = 100/0.2 = **500 MVA**
- Shortcut check: 50/0.1 = 500 MVA. Same answer, because fault MVA doesn't depend on the chosen base ✓

### Example 6: Eigenvalues (time: about 20 s)
> Find the eigenvalues of A = [[4, 1], [2, 3]], and the eigenvalues of A² + I.

- Trace 7, det 12 − 2 = 10 → **5, 2**
- A² + I → 5² + 1, 2² + 1 = **26, 5**

### Example 7: Stability (time: about 20 s)
> Find the range of K for stability: s³ + 3s² + 2s + K.

- Cubic rule: a = 3, b = 2, c = K → all > 0 and 3 × 2 > K
- **0 < K < 6**

### Example 8: Laplace transient (time: about 40 s)
> I(s) = (s + 3)/((s + 1)(s + 2)). Find i(t), i(0⁺) and i(∞).

- Cover-up: **2e^(−t) − e^(−2t)**
- i(0⁺) = 2 − 1 = **1**. Check with the initial value theorem: s(s+3)/(s²…) → 1 ✓
- i(∞) = **0**. Check with the final value theorem: s × (3/2) at s→0 = 0 ✓

### Example 9: RMS (time: about 20 s)
> v(t) = 10 + 20 sin ωt + 10 sin 3ωt. Find the RMS value.

- √(10² + 20²/2 + 10²/2) = √(100 + 200 + 50) = √350
- √350 ≈ √(361 − 11) ≈ 19 − 11/38 ≈ **18.7 V**

### Example 10: Digital / ADC (time: about 15 s)
> 10-bit ADC, 0–5 V range. Find the resolution.

- 2¹⁰ = 1024 steps → 5/1024 ≈ 5/1000 = 5 mV → slightly less → **≈ 4.88 mV**

---

## Part 6: Training plan (how to actually build this skill)

### Daily drills (20 minutes)
| Time | Drill |
|---|---|
| 5 min | **Arithmetic sprint:** random multiplication and division (an online arithmetic-drill game works well). Track your score daily. |
| 5 min | **Number bank flash:** Anki cards for √, e^(−x), log, trig, Mp table, Ns table |
| 10 min | **Mental PYQs:** read 5 one-mark PYQs, solve them in your head, write only the final answer, then check |

### The "no-pen" ladder (progress weekly)
| Level | Rule | Target |
|---|---|---|
| **Level 1** (Weeks 1–2) | Solve on paper, but **say each step out loud first** | Build the mental flow |
| **Level 2** (Weeks 3–4) | Solve 1-mark questions with **only the answer written** | 60% accuracy |
| **Level 3** (Weeks 5–8) | 2-mark questions with **max 4 numbers written** | 70% accuracy |
| **Level 4** (Week 9+) | Timed mixed sets: 1-mark under 1.5 min, 2-mark under 3 min | 80% accuracy |

### Weekly check
- Solve **20 PYQs, timed**. Record time per question and accuracy.
- Keep a **"speed log"**: which questions took over 3 minutes? Why? (Didn't recognise the type? Slow arithmetic? Wrong route?)

### Visualisation practice (for circuits)
- Look at a circuit for 15 seconds, close your eyes, and **redraw it mentally**. Simplify it in your head (combine series/parallel, remove a balanced bridge).
- Start with 3–4 element circuits, then build up to 8–10 elements.

---

## Part 7: Common traps

| Trap | Fix |
|---|---|
| Sign errors in your head | Say the sign out loud: "minus three" |
| Forgetting √3 in 3-phase | Ask every time: "line or phase?" |
| Degrees vs radians | Small-angle approximations need **radians** |
| Mixing RMS and peak | Write V_m or V_rms next to every voltage |
| Ego ("I must do it mentally") | If more than 4 numbers are involved, use the pad. Accuracy wins marks |
| Mental fatigue late in the paper | Use the pad more in the last 45 minutes |
| NAT rounding | Keep 3–4 significant figures. Use the calculator for the final step if needed |

---

## Summary

1. **Memorise the number bank:** √, e^(−x), log, trig, triples, Ns, the Mp table.
2. **Learn the arithmetic tricks:** ×5/25/125, a² − b², near-100, approximations.
3. **Learn the EE shortcuts:** parallel R, dividers, symmetry, cover-up, trace/det, Fourier symmetry.
4. **Follow the method:** classify → shortest route → symbols first → ≤ 4 numbers in your head → estimate → check.
5. **Train daily:** 20 minutes of drills plus the weekly no-pen ladder.

This gets you solving about 70% of 1-mark questions in your head, with fewer steps on paper for the rest.
