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
