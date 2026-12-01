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
