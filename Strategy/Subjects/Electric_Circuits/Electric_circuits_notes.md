# Electric Circuits Notes

## 1. What is electric potential energy?

**Electric potential energy** is the energy a charge has because of its position in an electric field. It equals the work done to bring it there from infinity, without acceleration.

- Two point charges: U = k·q₁q₂ / r, where k = 9×10⁹ N·m²/C²
- Charge q at potential V: U = qV
- Unit: joule (J)
- U > 0: like charges (they repel)
- U < 0: unlike charges (they attract)

## 2. For an electron between +ve and −ve plates, where is potential energy more and less?

- **More:** near the −ve plate
- **Less:** near the +ve plate

**Why:** U = qV = −eV. The charge is negative, so U is highest where V is lowest.

An electron released near the −ve plate speeds up toward the +ve plate, turning potential energy into kinetic energy.

## 3. What is electric potential?

**Electric potential (V)** at a point is the work done per unit positive charge to bring it from infinity to that point, without acceleration.

- V = W / q
- Due to a point charge Q: V = kQ / r
- Unit: volt (V) = J/C
- Scalar quantity
- Positive near +ve charge, negative near −ve charge

Potential is energy **per unit charge** (U = qV).

## 4. Difference between electric potential energy and work done

| | Potential energy (U) | Work done (W) |
|---|---|---|
| **Meaning** | Energy stored due to position | Energy transferred while moving a charge |
| **Depends on** | One position or configuration | Change between two positions |
| **Nature** | State quantity | Process of transfer |

Relation (without acceleration):

- W(external) = ΔU = U_final − U_initial
- W(by electric field) = −ΔU

Both are scalars, measured in joules. W = U only when the charge is brought from infinity, where U = 0.

## 5. My understanding check

> "Electric potential energy is the energy a charge has due to its position in an electric field, and work done is energy given to that charge to move it from one point to another."

**Mostly correct.** Work done isn't always energy *given* to the charge.

- External agent moves it against the field: energy is given, U increases.
- Field moves it naturally: U decreases and converts to kinetic energy.

So work done is the **energy transferred** in moving a charge between two points. If there's no acceleration, W(external) = ΔU = qΔV.

## 6. What is electrical energy? Is it different from electric potential energy?

Yes, they differ in usage. **Electrical energy** is the energy supplied or used by electric charges, usually in a circuit.

- E = qV = VIt = I²Rt = (V²/R)t
- Units: joule, or kWh (1 kWh = 3.6×10⁶ J)

| | Electrical energy | Electric potential energy |
|---|---|---|
| **Meaning** | Broad term, energy delivered by current | Energy due to a charge's position in a field |
| **Context** | Circuits, power consumption | Electrostatics |

**Link:** in a circuit, charges lose potential energy through a resistor, and that appears as heat or light. This is the electrical energy consumed.

## 7. Summary (topics 1–6)

- **Electric potential energy (U):** energy of a charge due to its position in an electric field. U = kq₁q₂/r = qV
- **Electron between plates:** more U near the −ve plate, less near the +ve plate
- **Electric potential (V):** potential energy per unit charge. V = W/q = kQ/r, unit volt
- **Work done (W):** energy transferred in moving a charge. Without acceleration, W(external) = ΔU = qΔV, and W(field) = −ΔU
- **Electrical energy:** energy delivered or used by charges in circuits. E = VIt = I²Rt, unit J or kWh

## 8. What is electric power? Are power and work done the same?

**Electric power (P)** is the rate at which electrical work is done, or energy is used.

- P = W / t = VI = I²R = V²/R
- Unit: watt (W) = J/s

No, power and work are not the same.

| | Work (W) | Power (P) |
|---|---|---|
| **Meaning** | Total energy transferred | How fast it is transferred |
| **Unit** | joule (J) | watt (J/s) |
| **Depends on time** | Not by itself | Yes |

**Example:** a 100 W and a 50 W bulb can both use 1000 J, but the 100 W bulb takes 10 s and the 50 W bulb takes 20 s.

## 9. What are linear and non-linear elements?

**Linear element:** its V–I relation is a straight line through the origin. It obeys superposition and homogeneity (double V gives double I).

- Examples: resistor, inductor, capacitor (ideal, constant value; L and C are linear in φ–i and q–v)

**Non-linear element:** its characteristic is not a straight line through the origin, so it doesn't obey superposition.

- Examples: diode, transistor, filament bulb, iron-core inductor (saturation)

**GATE tip:** a straight line **not** passing through the origin (e.g. V = 2I + 3) is **non-linear**.

## 10. What does linearity mean physically?

It asks: **does the element's nature stay the same however hard you push it?**

- **Linear:** its property (R, L, C) is constant. Double the voltage and you get double the current. In a resistor, electrons face the same opposition per unit current at any level.
- **Non-linear:** the property changes with the voltage or current applied.
  - Diode: barely conducts until about 0.7 V (Si), then current shoots up. Reversing it blocks current.
  - Filament bulb: more current heats the filament, so resistance rises.
  - Iron-core inductor: the core saturates, so L drops.

**Analogy:** a spring that stretches in proportion to force is linear. A rubber band that stiffens as you pull is non-linear.

Real resistors are linear only within limits, as long as heating is small.

## 11. Why must the line pass through the origin?

Linearity needs **double input → double output**, and zero input → zero output.

Check V = 2I + 3:

- I = 1 A → V = 5 V
- I = 2 A → V = 7 V, not 10 V ✗

Superposition fails too: V(1) + V(1) = 10, but V(2) = 7.

**Physically:** at I = 0 there's still 3 V, so something is producing voltage on its own. There's a **hidden source** inside. It behaves like a 2 Ω resistor (linear) in series with a 3 V source, such as a real battery.

So the element as a whole is **non-linear**. A circuit containing it can still be solved with linear methods, by treating the 3 V as a separate independent source.

## 12. What are active and passive elements?

**Active element:** can **supply** net energy to the circuit (or amplify power).

- Examples: voltage source, current source, battery, generator, transistor and op-amp (with biasing)

**Passive element:** **cannot** supply net energy. It only dissipates it, or stores it and returns it.

- Examples: resistor (dissipates), inductor and capacitor (store), diode, transformer

**Condition for passive** (current entering the +ve terminal):

w(t) = ∫₋∞ᵗ v·i dt ≥ 0 for all t

**GATE tip:** if the V–I curve lies only in the 1st and 3rd quadrants, the element is passive. If any part is in the 2nd or 4th, it's active.

## 13. More on the quadrant rule

With current entering the +ve terminal, **P = V·I** is the power **absorbed**.

V on the y-axis, I on the x-axis:

| Quadrant | V | I | P | Meaning |
|---|---|---|---|---|
| 1st | + | + | + | absorbs |
| 2nd | + | − | − | **delivers** |
| 3rd | − | − | + | absorbs |
| 4th | − | + | − | **delivers** |

With swapped axes, the 2nd and 4th are still the delivering ones.

**Rule:** if even one point of the curve lies in the 2nd or 4th quadrant, the element is **active**.

**Examples:**

- V = 2I: only 1st and 3rd → passive, linear
- V = 2I + 3: at I = −1, V = 1, so P = −1 W (2nd quadrant) → **active**, non-linear
- V = −2I: only 2nd and 4th → active (negative resistance)
- Diode: 1st quadrant and 3rd (reverse leakage) → passive, non-linear
- Tunnel diode: has a negative **slope** region but stays in the 1st quadrant → still **passive**

**Traps:**

- Check the **quadrant**, not the slope.
- If current is shown **leaving** the +ve terminal, the rule reverses.
- Use it for V–I characteristics of resistive-type elements. **L and C** can have v–i points in all quadrants because they return stored energy, yet they are passive.

## 14. KCL and nodal analysis: solve any circuit

**KCL:** at any node, current in = current out. Equivalently, the sum of all currents leaving a node = 0.

**Current through a resistor:** (V_this side − V_other side) / R. Current flows from high voltage to low voltage.

### When to use KCL (nodal) vs KVL (mesh)

Count the equations each method needs and pick the smaller (if tied, pick KCL):

```
KCL equations = (nodes − 1) − (voltage sources)
KVL equations = (meshes)    − (current sources)
```

Choose KCL when:

- the question asks for a **voltage**
- there are many **parallel** branches
- there are **current sources**
- it's an **op-amp** circuit (KCL at the input pins)
- the circuit **can't be drawn flat** without crossing wires (mesh doesn't work there)

### The 6-step framework

1. **Mark nodes.** One node = one whole connected wire piece.
2. **Pick ground.** Choose the node with the most connections and set it to 0 V.
3. **Label unknowns** A, B, C, … A voltage source from a node to ground means that node's voltage is already known.
4. **KCL at each unknown node:** add up all the currents going OUT and set the total to 0.

   | Element touching the node | Write |
   |---|---|
   | Resistor R to node X | (Node − X) / R |
   | Resistor R to ground | Node / R |
   | Current source, arrow **into** the node | −I |
   | Current source, arrow **out of** the node | +I |
   | R in series with a current source | Ignore R and write only I |
   | L / C (AC) | Like a resistor, with Z = jωL or 1/(jωC) |

5. **Special cases**
   - **Voltage source between two unknown nodes (supernode):** draw a bubble around both nodes and the source. Write one KCL equation for the bubble, then add the source equation V₊ − V₋ = V.
   - **Dependent source:** treat it like a normal source, then add one equation that writes its control variable (e.g. Iₓ = (A − B)/R) in node voltages.
6. **Solve and check.** Current in = current out at one node.

### Example 1: one unknown node

12V → 2Ω → node V. From V, a 4Ω and another 4Ω each go to ground.

```
(V − 12)/2 + V/4 + V/4 = 0   →  ×4: 2V − 24 + 2V = 0  →  V = 6 V
```

Check: 3 A comes in from the source, and 1.5 + 1.5 = 3 A goes out to ground ✅

### Example 2: two nodes plus a current source

20V → 4Ω → A. A → 4Ω → ground. A → 2Ω → B. B → 2Ω → ground. A 2 A source pushes current into B.

```
Node A: (A − 20)/4 + A/4 + (A − B)/2 = 0  →  2A − B = 10
Node B: (B − A)/2 + B/2 − 2 = 0           →  −A + 2B = 4
→ A = 8 V, B = 6 V
```

Practice: change the source to 5 A. Answer: A = B = 10 V.

### Example 3: supernode

A 6V source sits between A (+) and B (−). A → 2Ω → ground. B → 4Ω → ground. A 6 A source pushes current into A.

```
Bubble:  A/2 + B/4 − 6 = 0  →  2A + B = 24
Source:  A − B = 6
→ B = 4 V, A = 10 V
```

### Shortcut: writing the matrix by inspection

This works only when there are no dependent sources and only current sources. Write [G][V] = [I], where:

- Gᵢᵢ = sum of the conductances at node i
- Gᵢⱼ = −(conductance between nodes i and j)
- Iᵢ = total source current flowing into node i

## 15. KVL and mesh analysis: solve any circuit

**KVL:** around any closed loop, the voltage pushed up by sources = the voltage dropped across resistors. A resistor drops I × R.

**Mesh** = a "window" in the circuit drawing (a loop with nothing inside it). Mesh analysis works only for circuits that can be drawn flat.

### When to use KVL (mesh)

- The question asks for a **current**.
- The circuit is mostly **series** elements.
- There are several **voltage sources**.
- The circuit has few windows but many nodes.

### The 5-step framework

1. **Find the windows.** Each window is one unknown current.
2. **Make every mesh current clockwise:** I₁, I₂, … A negative answer means the current actually flows counter-clockwise.
3. **KVL per window:** Σ resistor drops = Σ source pushes.

   | Element in your window | Write |
   |---|---|
   | Resistor only in your window | R·I_this (left side) |
   | Resistor shared with another window | R·(I_this − I_other) (left side) |
   | Voltage source, you walk − to + | +V (right side) |
   | Voltage source, you walk + to − | −V (right side) |
   | Current source on an outer edge | I_this = ±I (already known) |
   | L / C (AC) | Like a resistor, with Z = jωL or 1/(jωC) |

4. **Special cases**
   - **Current source shared between two windows (supermesh):** write one KVL equation for the outer loop that goes around the source, then add I_a − I_b = I_source.
   - **Dependent source:** add one equation that writes its control variable (e.g. Iₓ = I₁ − I₂) in mesh currents.
5. **Solve and check.** Drops = pushes in one loop. The current in a shared branch = the difference of the two mesh currents.

### Example 1: one loop

A 12V source with 2Ω and 4Ω in series: 2I + 4I = 12, so I = 2 A.

### Example 2: two windows

Left window: a 10V source (+ on top) and a 2Ω on top. A shared 4Ω sits in the middle. Right window: a 2Ω on top and a 5V source (+ on top) on the right.

```
Mesh 1: 2I₁ + 4(I₁ − I₂) = 10   →  6I₁ − 4I₂ = 10
Mesh 2: 4(I₂ − I₁) + 2I₂ = −5   →  −4I₁ + 6I₂ = −5
→ I₁ = 2 A, I₂ = 0.5 A; current in the 4Ω = 1.5 A (downward)
```

Practice: change the 5V to 15V. Answer: I₁ = −1 A, I₂ = −3.5 A.

### Example 3: supermesh

Left window: a 10V source and a 2Ω. The middle branch is a 1 A current source pointing up. Right window: a 4Ω.

```
Outer loop:  2I₁ + 4I₂ = 10
Source:      I₂ − I₁ = 1
→ I₁ = 1 A, I₂ = 2 A
```

### KCL vs KVL

| | KCL (nodal) | KVL (mesh) |
|---|---|---|
| Unknowns | Node voltages | Loop currents |
| Rule | Currents out = 0 | Drops = pushes |
| Shared element | (V_this − V_other)/R | R(I_this − I_other) |
| Easy sources | Current sources | Voltage sources |
| Awkward source → fix | Voltage source between nodes → supernode | Current source between windows → supermesh |
| Doesn't work for | Nothing; it always works | Circuits that can't be drawn flat |

## 16. Linear vs non-linear: the GATE test

### The 2-part test (an element must pass both to be linear)

| Check | Question | Fails for |
|---|---|---|
| **1. Scaling (homogeneity)** | Does k×input give k×output, for any k (including negative)? | V = I²: double I gives 4× V |
| **2. Adding (additivity)** | Does f(I₁ + I₂) = f(I₁) + f(I₂)? | V = 2I + 3: f(1) + f(1) = 10, but f(2) = 7 |

Quick filter: if zero input doesn't give zero output, the element is non-linear.

### Classify each

| Relation | Linear? | Why |
|---|---|---|
| V = 5I | ✅ | Straight line through the origin |
| V = I² | ❌ | Double I gives 4× V |
| V = 2I + 3 | ❌ | 3 V at I = 0 |
| V = \|I\| | ❌ | Fails for k = −1 |
| V = L·dI/dt (constant L) | ✅ | The derivative of a sum is the sum of the derivatives |
| I = C·dV/dt (constant C) | ✅ | Same reason |
| V = I·dI/dt | ❌ | Double I gives 4× V |
| q = C·V² | ❌ | Non-linear capacitor |
| **V = R(t)·I** | ✅ | Linear but time-varying |
| Diode, transistor, filament bulb, saturated iron-core inductor | ❌ | The curve bends |

### GATE traps

1. **Time-varying does not mean non-linear.** For V = R(t)·I, R depends on time, not on I, so the element is linear. Ask: does the property depend on V or I? If yes, it's non-linear.
2. **A straight line not through the origin is non-linear.** V = 2I + 3 is a linear resistor plus a hidden 3 V source (see section 11).
3. **Superposition doesn't apply to power.** With 2 A + 3 A through 1Ω:
   - Adding the separate powers: 4 + 9 = 13 W ✗
   - Real power: (2 + 3)² × 1 = 25 W ✓

   Add the currents or voltages first, then compute the power.
4. **Linear and active/passive are separate questions.** A negative resistance is linear and active; a diode is non-linear and passive. Check the shape for linearity and the quadrant for active/passive.

### Why it matters

These theorems work **only** for linear circuits: superposition, Thevenin/Norton, reciprocity, and maximum power transfer (as derived with Thevenin). For non-linear circuits, use KCL/KVL plus the device equation, or a graphical load line.

**One-line rule:** if the property (R, L, C) depends on V or I, the element is non-linear. If it is constant or depends only on time, it is linear.

## 17. Strategy for 100% in Electric Circuits (GATE EE 2028)

Based on the 161 Circuits PYQs (2007–2026) in `Electric_Circuits.md`, the analyses in `../../PYQ_Analysis/GATE_EE_PYQ_Analysis.md`, `../../PYQ_Analysis/GATE_EE_Microtopic_Analysis.md` and `../../PYQ_Analysis/GATE_EE_Topic_by_Year.md`, and the official GATE 2027 EE syllabus (IIT Madras). PYQ answers quoted below are my own working, so check each against the official keys in `EE/`.

### 17.1 What "100%" means

| Fact | Value |
|---|---|
| Average Circuits marks, 2016–26 | **11.2 out of 100** |
| Range | 6 (2024) to **16 (2026)** |
| Questions per paper | 4–8 |
| 1-mark vs 2-mark (2016–26) | 34 vs 43 questions, so 2-mark questions dominate |
| Numerical-answer (NAT) share | About **56%**. No negative marking, but no options to check against either. |
| Circuits-type questions inside other subjects | **222 since 2016** (Maths 58, Machines 50, Analog 35, Power Systems 28, Power Electronics 21…) |

Circuits is about 11 marks directly, plus a share of roughly 30–40 more marks in Machines, Power Electronics, Analog and Power Systems. Master it first and properly.

**100% in practice means:**
1. Every Circuits PYQ from 2007–2026 solved correctly on the second attempt.
2. At least 95% accuracy on Circuits in full mocks.
3. Zero silly mistakes, guarded by the checklist in 17.7.

### 17.2 Official syllabus (GATE 2027 EE, Section 2, verbatim)

> **Network Elements:** Ideal voltage and current sources, dependent sources, R, L, C, M elements; **Network solution methods:** KCL, KVL, Node and Mesh analysis; **Network Theorems:** Thevenin's, Norton's, Superposition and Maximum Power Transfer theorem; Transient response of DC and AC networks, sinusoidal steady-state analysis, resonance, two port networks, balanced three phase circuits, star-delta transformation, complex power and power factor in AC circuits.

**Asked anyway, even though the syllabus doesn't list them:**
- **Graph theory:** 2016, 2018 and 2024. A 30-minute topic, so learn it.
- **Unbalanced 3-phase / zero neutral current:** 2007, 2018 and 2022.
- **Conceptual element questions:** nullator (2025), linear-element identification (2026), realizability (2026).

### 17.3 Where the marks come from (2016–26)

| Topic | Avg marks | Years asked (of 11) | Priority |
|---|---:|---:|---|
| General circuit solving (figure-based: KCL/KVL/nodal) | 1.91 | 9 | 🔴 Must |
| Switching transients at t = 0 (RL/RC/RLC) | 1.82 + 0.91 tagged elsewhere | 9 | 🔴 Must |
| AC phasor circuits & power | 1.68 + 0.54 | 7 | 🔴 Must |
| Thevenin / Norton | 0.73 | 5 | 🔴 Must |
| Two-port networks | 1.1 | 6 | 🟠 High |
| Three-phase (incl. unbalanced) | 1.2 | 6 | 🟠 High |
| Maximum power transfer | 0.36 | 2 | 🟡 Medium |
| Resonance, Q, bandwidth | 0.09 + loci | 1 | 🟡 Medium (cheap marks) |
| Coupled circuits | 0.2 | 1 (2025) | 🟡 Medium (cheap marks) |
| Graph theory | 0.14 | 2 | 🟢 30-minute topic |

**Trends:**
- **2023 and 2026 were heavy on transients** (6 and 4 marks).
- **Two-port is back:** 2023, 2024 and 2026.
- **2025–26 added conceptual 1-markers** (nullator, linearity, realizability). Sections 9–16 of these notes cover exactly these.

### 17.4 The 4-week Circuits block (7 Dec 2026 – 3 Jan 2027, about 31 hrs/week)

- **Weekdays:** 1.5 h for the lecture, 0.5 h of commute recall, 1 h of questions.
- **Weekends:** 8 h each.

#### Week 1 (7–13 Dec): basics and solving any DC circuit
- **Topics:**
  - Sources (ideal, practical, dependent) and source transformation
  - Linearity, passivity and the quadrant rule (sections 9–13, 16 ✅)
  - Nodal and mesh analysis, supernode and supermesh (sections 14–15 ✅)
  - Dependent sources inside nodal and mesh analysis
  - Series/parallel, star-delta, symmetry and balanced bridges, infinite ladders
  - Graph theory
- **PYQs:** "Network Theorems & DC" in `Electric_Circuits.md`, 2007–2014 (about 30 questions).
- **Sunday:** a 20-question mixed test on this week.

#### Week 2 (14–20 Dec): theorems
- **Topics:**
  - Superposition, including why it fails for power
  - Thevenin and Norton: independent only, mixed, dependent-only
  - Maximum power transfer: DC, AC conjugate, resistive-only, variable source resistance
  - Reciprocity, Millman, Tellegen and substitution (light coverage)
  - Thevenin from measured data (2026 Q44)
- **PYQs:** "Network Theorems & DC" 2015–2026 (about 35 questions).

#### Week 3 (21–27 Dec): AC
- **Topics:**
  - Phasors and sin↔cos conversion
  - Impedance and admittance, phasor diagrams and loci
  - Complex power, PF, PF correction (including worst-case ranges), power with harmonics
  - Resonance, Q and bandwidth
  - Coupled circuits and ideal transformers
  - 3-phase, balanced and unbalanced
- **PYQs:** "AC Steady State" (38), "Three-Phase" (13) and "Coupled" (7).

#### Week 4 (28 Dec – 3 Jan): transients, two-port, full test
- **Topics:**
  - Initial conditions, first-order switching, sequential switching
  - Second-order RLC (Laplace / s-domain)
  - Charge redistribution and impulse currents
  - Switching angle and DC offset
  - Z, Y, h and ABCD parameters, interconnections, port measurements using linearity
- **PYQs:** "Transients" (27) and "Two-Port" (11).
- **Sunday 3 Jan:** a 2-hour Circuits subject test. **Target 85% or more.** Below that, spend the next weekend on the weak topic before moving to Signals.

#### After the block
Circuits is the first subject, so by Feb 2028 it will be **14 months old**.

| When | What |
|---|---|
| 5 Jan, 12 Jan, 2 Feb, 3 Mar 2027 | Spaced revision (Day 3/7/21/60) from short notes |
| Every Sunday, all year | **5 mixed Circuits questions** (20 min) |
| Aug 2027 | Re-solve all 161 PYQs and log every miss |
| Oct 2027 | Third pass: only the PYQs missed, plus GATE EC/IN Networks PYQs |
| Nov 2027 – exam | Circuits sectional test every 2 weeks, aiming for 95%+ |

### 17.5 Topic by topic: what to master, PYQ patterns, traps

#### 17.5.1 Circuit solving and elements (Week 1)

**Must master:**
- KCL/KVL, nodal and mesh analysis (sections 14–15). Get fast at the nodal matrix by inspection.
- **Dependent sources:** never "kill" them during Thevenin, and always write the control-variable equation.
- **Realizability rules (2026 Q25):** no ideal voltage sources of different values in parallel, no ideal current sources of different values in series, no KCL violation at a node of current sources only. With dependent sources, find the *k* that makes the equations consistent.
- **Star↔delta:** R_Y = product of adjacent Δ resistors / sum of all three. Scaling every element by *k* scales the other form by *k* too (2013 Q19 → **k**).
- **Symmetry and balanced bridges:** equipotential nodes can be shorted or opened. Infinite ladders: set Z = Z₁ + (Z₂‖Z) and solve the quadratic (2018 Q32).
- **Graph theory:**
  - b = n − 1 + l
  - Independent KCL equations = n − 1
  - Independent KVL equations = b − n + 1 (also the number of chords)
  - Twigs = n − 1
  - PYQs: 2018 Q7 (8 nodes, 5 loops → **12** branches); 2016-S2 Q24 (7 branches, 5 nodes → **4 and 3**)
- **Element concepts:**
  - Nullator: V = 0 and I = 0. A nullator in series with R is still a **nullator** (2025 Q19).
  - The linear elements are R, L, C (2026 Q23 → **B**). Diodes are non-linear.
  - A current source in series with a resistor shows the terminals the same I–V as the source alone (2025 Q18).
- **Physical-data questions:**
  - Lamps in series: R = V²/P. Two 200 W lamps in series = one 100 W lamp (2009 Q10 → **2**).
  - Temperature coefficient: R_T = R₀(1 + αΔT) (2014-S1 Q29).
  - Capacitor networks with breakdown voltages: find the safe voltage on the **weakest** element first (2013 Q30).
  - Non-ideal source as a load line: v + i = 100 with a 1 Ω load gives **50 A** (2010 Q7).
  - Bench supply that switches from a 4 A current source to a 10 V voltage source: maximum power at the corner, 2.5 Ω / 4 A / 10 V (2020 Q32 → **C**).

**Traps:**
- The polarity of the controlling voltage Vₓ in a dependent source.
- A resistor in series with a current source doesn't affect node equations, but it **does** affect that source's power.
- A resistor in parallel with an ideal voltage source does nothing to the rest of the circuit.

#### 17.5.2 Theorems (Week 2)

**Thevenin, 3 cases. Know which one you have before you start:**

| Circuit contains | V_th | R_th |
|---|---|---|
| Only independent sources | Open-circuit voltage | Kill sources (V → short, I → open), then combine |
| Independent + dependent | Open-circuit voltage | **V_oc / I_sc**, or a test source with dependents kept |
| **Only** dependent sources | **0** | 1 V or 1 A test source, then V_test/I_test (can be **negative**) |

**PYQs to drill:** 2009 Q59/60, 2015-S1 Q29 (3.33 V), 2017-2 Q41, 2020 Q19, 2021 Q4, 2026 Q24, 2012 Q5 (dependent source, impedance looking in).

**Thevenin from measured data (2026 Q44).** Fit the line v = V_th + R_th·i.
- (−0.5, 18) and (0.5, 30) give a slope of 12 Ω and an intercept of 24 V. (1, 36) checks.
- I_N = 24/12 = 2 A and R_N = 12 Ω → **C**.
- **Check the current direction in the figure before fixing the signs.**

The same "linear network, two measurements, find the third" idea drives 2012 Q50/51 and 2015-S1 Q56.

**Maximum power transfer, 4 versions:**

| Load | Condition | P_max |
|---|---|---|
| Variable R, DC | R_L = R_th | V_th² / 4R_th |
| Complex Z_L, any value | Z_L = Z_th* (conjugate) | \|V_th\|² / 4R_th (rms) |
| **Purely resistive** load, complex source | **R_L = \|Z_th\|** | Compute it, no shortcut (2014-S3 Q24 → **C**) |
| Only X_L variable | X_L = −X_th | — |
| **Source-side R variable** (load fixed) | **Not** matching. Make the source R as small as possible (often 0). | Trap in 2011 Q16 and 2012 Q40 |

- 2017-2 Q30 is the conjugate version: cancel the reactance.
- 2026 Q60 is maximum power through a two-port, so find Z_th at port 2 first (17.5.6).

**Superposition traps:**
- It doesn't apply to power. Add currents first, then square.
- Keep dependent sources on in every sub-circuit.
- With sources of **different frequencies** (AC + DC), you **must** use superposition and add **time-domain** results, never phasors (2015-S1 Q55, 2014-S2 Q30).

#### 17.5.3 AC steady state and power (Week 3)

**Phasor discipline:**
- Convert everything to **cos** first: sin(x) = cos(x − 90°) and −cos(x) = cos(x ± 180°).
  - 2011 Q15: 10√2 sin(100πt + π/4) → **10∠−π/4** (rms) → **B**.
  - 2019 Q43 has a negative sine. Same procedure.
- Decide **rms or peak** at the start and write it down.
  - Average power with peak phasors: P = ½VₘIₘcos θ.
  - 2012 Q16: 5 A peak into 4 + j3 → ½·25·4 = **50 W**.

**Complex power:**
- S = V·I* = P + jQ.
- Q > 0 means inductive (absorbs VAR).
- **Watch the current direction.** In 2013 Q8 the current flows *from the load to the source*, so flip it first: I_load = 10∠30°, S = 1000∠30°. The load **absorbs both P and Q** → **B**.

**Power with harmonics (asked 2016, 2018, 2026):**
- Only **same-frequency** V and I pairs make average power: P = V₀I₀ + Σ ½VₙIₙcos φₙ.
- I_rms = √(I₀² + ΣIₙ²/2).
- PF = P / (V_rms·I_rms).

| PYQ | Working | Answer |
|---|---|---|
| 2016-S2 Q12 | Only the fundamental contributes: ½·100·10·cos 60° | **250 W** |
| 2018 Q48 | 25 − ½·10·X·cos 60° = 0 | **X = 10** |
| 2026 Q26 | Sinusoidal voltage, fundamental in phase: PF = I₁/I_total = 12/√(12² + 9²) | **0.80** |

**PF correction:**
- Q_C = P(tan φ₁ − tan φ₂).
- C = Q_C / (ωV²) per phase, with the correct voltage for star (phase) or delta (line).
- **Range versions:** pick the worst case, then check the other end.
  - 2017-1 Q39: P = 1, Q = 2, minus 1 kVAR → 1/√2 = **0.707 lag**.
  - 2014-S3 Q42: Q_C = **0.75 kVAR** keeps |Q| ≤ 0.25 across the 0.5–1 range.
- **3-phase capacitor bank line current (2025 Q63):** Q_C = S·sin φ₁ − P·tan φ₂, then I_line = Q_C / (√3·V_L).
- **"Same cable losses" version (2016-S1 Q40):** keep |S| constant; the capacitor absorbs the added P through reduced Q.

**Resonance:**

| | Series RLC | Parallel RLC |
|---|---|---|
| ω₀ | 1/√(LC) | 1/√(LC) (ideal) |
| At resonance | Z minimum = R, current max | Z maximum = R, current min |
| Q | ω₀L/R = 1/(ω₀CR) | R/(ω₀L) = ω₀CR |
| Bandwidth | BW = ω₀/Q = R/L | 1/(RC) |

- **Real parallel tank** (coil r in parallel with C): ω₀ = √(1/LC − r²/L²) and Z_dynamic = L/(Cr) (2008 Q22).
- **Q of a combination:**
  - Series coil and capacitor: 1/Q = 1/Q_L + 1/Q_C. 2022 Q27: 1/(1/60 + 1/240) = **48**.
  - Two coils in series: Q = (q₁R₁ + q₂R₂)/(R₁ + R₂) (2013 Q42 → **C**).
- Q = f₀/BW. 2022 Q28: 150 kHz / 600 Hz = **250**.
- **Constant-resistance network** (RL ‖ RC branches, resistive at all frequencies): R = √(L/C) (2016-S1 Q54).
- **"Current in phase with voltage"** → find the frequency or element that makes Im(Z) = 0 (2018 Q55, 2021 Q14).
- **Loci:**
  - Series RLC admittance as ω varies is a **circle** through the origin.
  - In an RC bridge where R varies, the output voltage traces a semicircle of constant magnitude (2007 Q63).
  - L ‖ C impedance is inductive below ω₀ and capacitive above it (2015-S1 Q30).

**Two-phase systems:**
- Balanced means 90° apart (2012 Q11).
- Instantaneous power is **constant**: 2017-1 Q9 = 2200 sin² + 2200 cos² = **2200 W**.

#### 17.5.4 Coupled circuits (Week 3, about 3 hours total)

| Situation | Result | PYQ |
|---|---|---|
| Series aiding / opposing | L = L₁ + L₂ ± 2M, so M = (L_aid − L_opp)/4 | 2014-S2 Q6: (380 − 240)/4 = **35 µH** |
| Secondary shorted | L_eq = L₁ − M²/L₂ | 2015-S1 Q32: 800 − 480²/600 = **416 mH** |
| Ideal transformer n:1, load Z | Z_in = n²Z | 2016-S1 Q25: **n²L** |
| Stored energy | W = ½L₁I₁² + MI₁I₂ + ½L₂I₂². Minimum where I₁/I₂ = −M/L₁ (= −L₂/M when k = 1) | 2025 Q52: **A and D** |
| Coupling coefficient | k = M/√(L₁L₂) ≤ 1 | — |

- **Dot rule:** current entering a dot induces + at the other dot.
- **In mesh analysis:** add the jωM·I_other term with a sign from the dots. 2024 Q49 combines this with Thevenin.

#### 17.5.5 Three-phase (Week 3)

**Balanced:**
- Star: V_L = √3·V_ph, with V_L leading V_ph by 30° for ABC sequence.
- Delta: I_L = √3·I_ph, with I_L lagging I_ph by 30°.
- P = √3·V_L·I_L·cos φ.
- **Get the angles right.** 2014-S3 Q6: given V_AN, find V_BC = √3·V_AN∠(−90°).
- Z per phase from P and PF (2017-2 Q29): I = P/(√3·V_L·pf), |Z| = V_ph/I, angle sign from leading or lagging.
- **Line inductance with a delta load (2023 Q64):** convert Δ → Y first, then solve per phase.

**Unbalanced, zero neutral current (2007 Q49, 2018 Q47, 2022 Q21):**
- Write I_A + I_B + I_C = 0 with V_AN, V_BN, V_CN 120° apart, then solve.
- A neutral shift of zero means I_N = 0 even with an open neutral.
- **Zero line currents with an L-C combination (2016-S2 Q36):** the per-phase LC is resonant at 50 Hz.

**Two-wattmeter method:**
- P = W₁ + W₂.
- tan φ = √3(W₁ − W₂)/(W₁ + W₂).
- At pf < 0.5 one reading goes negative.

**Triplen harmonics:** they add in the neutral. 2019 Q38: three 120°-shifted square waves sum to a 3f waveform in the neutral. Work it out by drawing the waveforms over one period.

#### 17.5.6 Two-port networks (Week 4)

**All four parameter sets, and converting between them on paper:**
- Z (open-circuit), Y (short-circuit), h (hybrid), ABCD (transmission)
- Reciprocal: Z₁₂ = Z₂₁, Y₁₂ = Y₂₁, AD − BC = 1, h₁₂ = −h₂₁
- Symmetric: Z₁₁ = Z₂₂, A = D

**Interconnections:**

| Connection | Parameters that add |
|---|---|
| Series-series | Z adds |
| Parallel-parallel | Y adds |
| Series-parallel | h adds |
| Cascade | ABCD **multiplies** |

**Port Thevenin (2026 Q60, 2016-S2 Q35, 2017-1 Q29):**
- With source impedance Z_s at port 1:
  - Z_th = Z₂₂ − Z₁₂Z₂₁/(Z₁₁ + Z_s)
  - V_th = Z₂₁·V_s/(Z₁₁ + Z_s)
- In ABCD form: V_th = V₁/A and Z_th = B/A (ideal source).
- Cascade: V_th = V₁/(A₁A₂ + B₁C₂) and Z_th = (A₁B₂ + B₁D₂)/(A₁A₂ + B₁C₂).

**Mixed Z + Y network (2024 Q48):** convert both to ABCD, then multiply.

**A series element added at a port:** Z₁₁ goes up by the added Z, the rest stay the same (2010 Q34).

**Measurement questions:** the network is linear, so outputs scale with inputs, and two measurements pin down Thevenin at the port (2012 Q50/51, 2015-S1 Q56).

#### 17.5.7 Transients (Week 4). Second-biggest topic, highest error rate

**The 3-step method for any first-order circuit:**

> x(t) = x(∞) + [x(0⁺) − x(∞)]·e^(−t/τ), with τ = R_th·C or L/R_th

1. **Before the switch (t = 0⁻, DC steady state):** C is an open circuit, L is a short. Find v_C(0⁻) and i_L(0⁻).
2. **Continuity:** v_C(0⁺) = v_C(0⁻) and i_L(0⁺) = i_L(0⁻). **Nothing else is continuous.** Resistor currents, i_C and v_L can all jump.
3. **At t = 0⁺:** replace C with a voltage source v_C(0) and L with a current source i_L(0), then solve the resistive circuit for anything (2007 Q61, 2010 Q5, 2023 Q29).
4. **Final value:** C open, L short again. τ uses R_th seen by the C or L with **sources killed**.

**Derivatives at 0⁺ (2016-S1 Q39, 2015-S2 Q28):**
- di_L/dt(0⁺) = v_L(0⁺)/L and dv_C/dt(0⁺) = i_C(0⁺)/C.
- For d²i/dt², differentiate the KVL once.

**Special patterns from PYQs:**

| Pattern | Key idea | PYQs |
|---|---|---|
| Capacitors switched in parallel | Charge is conserved: V = ΣCV / ΣC. Energy is lost, and the current is an **impulse** with no R | 2009 Q22, 2012 Q17 (**impulse**) |
| Energy from a DC source while charging C through R | Source gives CV², C stores ½CV², R burns ½CV² **regardless of R** | 2017-2 Q22 |
| Time to reach a value | t = τ·ln[(x₀ − x∞)/(x − x∞)] | 2019 Q41: 0.1 ms × ln 100 = **0.46 ms**; 2025 Q57 |
| Capacitor with a negative initial voltage crossing zero | Solve 0 = V(1 − e^(−t/τ)) + V₀e^(−t/τ) for V₀ | 2020 Q45 |
| Circuits with only L's (or only C's) and switches | Series/parallel combinations can make τ undefined or 0. Check whether energy has a resistive path | 2024 Q14, 2008 Q21 |
| Lossless LC driven by a DC step | i and v trace a **circle** in the i–v plane, centred at (V_dc, 0) | 2018 Q31 |
| AC switching, DC offset | i = steady-state sinusoid + decaying term. Maximum offset when θ − φ = ±90°, none when θ = φ | 2019 Q12: φ = 45° → θ = **−45°** |
| No transient on switching | Switch at the instant the steady-state value equals the initial value | 2023 Q54 |
| Square wave (amplitude V, period T) into a CR high-pass | Steady-state output: V_pp = 2V / (1 + e^(−T/2RC)) | 2021 Q51 |
| Several sources with u(t) | Superpose the 0⁺, intermediate t and ∞ values | 2026 Q43 |

**Second order (RLC):**
- Series: α = R/2L. Parallel: α = 1/(2RC).
- ω₀ = 1/√(LC) and ζ = α/ω₀.
- ζ > 1 overdamped, = 1 critical, < 1 underdamped. Series RLC critical damping: R = 2√(L/C).
- LC with an initial voltage: i = (V₀/√(L/C))·sin(ω₀t) (2010 Q54).
- **Use Laplace** when it isn't first order: L → sL with an initial-condition source L·i(0), and C → 1/(sC) with a source v(0)/s.

**State equations (2007 Q50):** choose i_L and v_C as states, then write KVL across each L and KCL at each C.

### 17.6 Practice sources, in order

1. **The 161 PYQs**, solved twice. The OCR text in `Electric_Circuits.md` often loses the figures, so open the original paper in `EE/EE<year>.pdf` for every question.
2. **GATE EC and IN Networks PYQs.** Almost the same syllabus, about 250 extra genuine-standard questions. Use them in Oct 2027.
3. **Books (pick one for theory):**
   - Alexander & Sadiku, *Fundamentals of Electric Circuits*: best for practice volume and transients.
   - Hayt & Kemmerly, *Engineering Circuit Analysis*.
   - Van Valkenburg, *Network Analysis*: two-port and graph theory.
4. **Test series** from September 2027: Circuits sectionals plus full mocks.

### 17.7 Accuracy system

Circuits marks are lost through method slips, not missing concepts. **10-second check before submitting every Circuits question:**

1. ☐ **rms or peak?** (Power, phasor magnitude, PF correction)
2. ☐ **sin or cos?** Everything converted to the same reference?
3. ☐ **Current direction and sign convention.** Absorbed or delivered? Arrow into the + terminal?
4. ☐ **Dependent sources kept** in R_th and superposition?
5. ☐ **Star or delta / line or phase** voltage used in C = Q/(ωV²)?
6. ☐ **0⁻ vs 0⁺.** Only v_C and i_L are continuous.
7. ☐ **Units:** µF, mH, kΩ, kVAR. Also the **rounding** the question asks for (NAT).
8. ☐ **Sanity check:** KCL at one node, and power balanced?

**Circuits mistake log.** Tag each miss: `sign`, `rms/peak`, `0+`, `dependent`, `star-delta`, `units`, `concept`. After 4 weeks the two most common tags are the personal weak spots to drill.

**Calculator:** do all complex arithmetic on the **GATE virtual calculator** from the start. It has no complex-number mode, so get fast by hand:
- Parallel: Z₁Z₂/(Z₁ + Z₂) in polar form.
- Rectangular → polar: |Z| = √(a² + b²) and θ = tan⁻¹(b/a). Check the quadrant.

### 17.8 Exam-day approach for Circuits questions

1. **Spend 1 minute redrawing the figure.** Label nodes, ground and polarities before writing any equation.
2. **Choose the method by counting** (section 14): nodal equations = (nodes − 1) − voltage sources, mesh equations = meshes − current sources. Use the smaller.
3. **For MCQs, eliminate first:**
   - Limiting cases (ω → 0 or ∞, R → 0 or ∞).
   - Units and dimensions of each option.
   - Initial and final values in transient options.
4. **For NAT questions:** solve, then a second quick method if time allows. No negative marking, so never leave one blank.
5. **Time budget:** about 2 min for a 1-mark and 4 min for a 2-mark question. Stuck at 2× the budget → mark for review and move on.

### 17.9 Milestones

| Date | Checkpoint | Pass mark |
|---|---|---|
| 3 Jan 2027 | Circuits subject test | ≥ 85% |
| 2 Feb 2027 | Day-21 revision: 20 random PYQs, closed notes | ≥ 90% |
| 31 Aug 2027 | All 161 PYQs re-solved | ≥ 95% first time, 100% after review |
| Oct 2027 | EC/IN Networks PYQs, a 50-question sample | ≥ 90% |
| Dec 2027 – exam | Circuits section of each full mock | Full marks in most mocks, never below 90% |

**Sources:** this repo's PYQ files and analyses; [GATE 2027 EE Syllabus (IIT Madras)](https://gate2027.iitm.ac.in/static/doc/GATE2027_Syllabus/EE_GATE2027_Syllabus.pdf).
