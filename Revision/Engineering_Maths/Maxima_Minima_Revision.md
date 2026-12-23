# Maxima and minima: full revision (the complete guide plus Lecture 9)

Sources: `Strategy/Subjects/Engineering_Maths/GATE_Maxima_Minima_Complete_Guide.md`, `Lectures/Engineering Mathematics/Lecture 9/short_notes.md`.

## 1. The words
- **Local maximum / minimum:** higher / lower than everything close by.
- **Global (absolute):** the highest / lowest of all allowed points. "The maximum value in [1, 6]" always means global on that interval.
- **Extremum:** a maximum or a minimum.
- **Value and place are different.** x² − 4x + 2 has its minimum **at** x = 2 and its **value** is −2. GATE puts both in the options.

## 2. Where an extremum can be (the candidates)
1. f′(x) = 0 (flat).
2. f′(x) does not exist (corner, cusp).
3. The **ends** of the interval.

- f′ = 0 makes a candidate, not a winner. x³ has f′(0) = 0 and no extremum (CE 2018).
- Extremum inside **and** differentiable there ⇒ f′ = 0. Without both conditions it can fail (|x|, or an end point).
- **Lecture 9:** if f(a) = f(b), Rolle forces a flat point in between. On a continuous curve maxima and minima alternate.

## 3. Which kind is it?
| Test | Reading | Result |
|---|---|---|
| Sign of f′ (always works) | + then − | maximum |
| | − then + | minimum |
| | same sign | neither |
| Sign of f″ (often faster) | f″ > 0, a cup | minimum |
| | f″ < 0, a cap | maximum |
| | f″ = 0 | **says nothing**; use f′ |
| Higher derivatives | first non-zero one has even order | extremum (positive min, negative max) |
| | first non-zero one has odd order | neither |

- x⁴: fourth derivative 24 > 0, minimum. x³: third derivative 6, neither.
- **Series form:** near a, f ≈ f(a) + c(x−a)ⁿ. Even n: extremum (c > 0 min, c < 0 max). Odd n: neither. cos x − 1 + x²/2 ≈ x⁴/24: minimum at 0 though f″(0) = 0.
- **Inflection:** f″ changes **sign**. f″ = 0 alone is not enough (x⁴ at 0).

## 4. Closed interval: the 4 steps
1. Solve f′ = 0.
2. Throw away the roots outside the interval.
3. Compute f at the remaining roots **and at both ends**.
4. Pick the largest or smallest. No second derivative needed.

- **EE 2012:** max of x³ − 9x² + 24x + 5 on [1, 6]. f′ = 3(x−2)(x−4). f(1) = 21, f(2) = 25, f(4) = 21, f(6) = 41. Answer 41. The option 25 is the local maximum.
- **Nesting** for fast values: ((x − 9)x + 24)x + 5.
- **Two shortcuts:**
  - one turning point inside and it is the wrong kind ⇒ compare only the ends;
  - f′ never changes sign inside ⇒ the answers are the two ends.

## 5. Recognise the question, then pick the method
| You see | Method | Section |
|---|---|---|
| a cubic and an interval [a, b] | table of values at roots and ends | 4, 7 |
| "local max, min or neither at x = a" | factor f′ and read signs, or f″, or series | 3, 8 |
| "increases then decreases", "how many extrema" | sign chart of f′ | 8 |
| "point of inflection" | sign change of f″ | 8 |
| "which statement is always true" (f″ > 0 etc.) | draw a cup; test x² − 5, eˣ, x⁴ | 9 |
| a quadratic, even hidden | turning point −b/2a | 6 |
| the same piece twice | rename it, note its range | 10 |
| ax + b/x, "sum fixed", "product fixed" | equal parts | 6, 10 |
| a sin x + b cos x | ±√(a²+b²) | 6 |
| modulus, max{ }, (  )^{2/3} | split at the corner; "never negative" | 10 |
| word problem with lengths | quantity, condition, remove a letter | 11 |
| f(x, y) | both partials 0, then rt − s² | 12 |
| f(x, y) with a condition | remove a letter, symmetry, or Lagrange | 12 |
| "minimise the error", best weight | a quadratic in the unknown | 13 |
| "how many solutions of f(x) = k" | compare the extreme value with k | 8 |
| "maximum rate of change" | length of the gradient, not a maximum of f | 12 |

## 6. Standard results worth memorising
| Shape | Answer |
|---|---|
| ax² + bx + c | at x = −b/2a, value c − b²/4a (a > 0 min, a < 0 max) |
| parabola on an interval | the other extreme is at the end farthest from the turning point |
| ax + b/x, x > 0 | min 2√(ab) at x = √(b/a) |
| x/(x² + a) | max 1/(2√a) at x = √a |
| a sin x + b cos x | between −√(a²+b²) and +√(a²+b²) |
| xⁿ e^{−ax} | max at x = n/a |
| x^{1/x} | max at x = e (so e^π > π^e) |
| xˣ | min at x = 1/e |
| xᵐyⁿ with x + y = S | share S in the ratio m : n |
| x² + y² on ax + by = c | min c²/(a²+b²) |
| ax + by on x² + y² = 1 | ±√(a²+b²) |
| \|x−a\| + \|x−b\| + \|x−c\| | least at the middle number |
| cubic, a > 0, f′ with two roots | smaller root is the max, larger is the min |
| cubic has any extremum? | only if b² > 3ac |
| normal curve | top at μ, inflection at μ ± σ |
| det of a symmetric 2×2 with trace T | max (T/2)² |
| Σ(aᵢx − bᵢ)² | x = Σaᵢbᵢ/Σaᵢ² |
| xᵀAx + bᵀx (A symmetric) | at x = −½A⁻¹b |
| xᵀAx on the unit circle | max = largest eigenvalue, min = smallest |

## 7. Largest or smallest value on an interval (the most common type)
| Question | Candidates and values | Answer |
|---|---|---|
| EE 2014: min of x³−3x²−24x+100, [−3, 3] | f′ = 3(x−4)(x+2); 4 is outside. −3: 118, −2: 128, 3: 28 | 28 (end) |
| EE 2018: max of 3x³−7x²+5x+6, [0, 2] | f′ = (9x−5)(x−1). 0: 6, 5/9: 7.1, 1: 7, 2: 12 | 12 (end) |
| EE 2020: max and min of 3x²+3x+1, [−2, 0] | bottom at −1/2. −2: 7, −1/2: 1/4, 0: 1 | 7 and 1/4 |
| EC 2014: max of 2x³−9x²+12x−3, [0, 3] | f′ = 6(x−1)(x−2). −3, 2, 1, 6 | 6 (end) |
| ME 2016: min of 2x³−3x², [−1, 2] | f′ = 6x(x−1). −5, 0, −1, 4 | −5 (end) |
| IN 2016: min of 2x³−x⁴−10, [−1, 1] | f′ = 2x²(3−2x) ≥ 0, always rising | −13 (end) |
| CH 2020: max of −(5/3)x³+10x²−15x+16, (0.5, 3.5) | f′ = −5(x−1)(x−3). f(3) = 16 | 16 (inside) |

- **EC 2017:** min of x(x²−3)/3 on [−100, 100]. Local min −2/3 at x = 1, but x = −100 is far lower. A wide interval means the ends dominate.
- **EC 2022:** min of 8 ln x − x² + 3 on [1, e]. f′ = 0 at x = 2, but f″ < 0 there: a maximum. f(1) = 2, f(e) ≈ 3.6. Answer x = 1.
- **EE 2016:** x(x−1)(x−2) on [1, 2] has signs (+)(+)(−). Never positive, 0 at the ends. Maximum 0.

## 8. Kind of point, shape, counting
- **Sign chart of f′.** Write the factors, start with the sign at the far right, flip at a root of odd power, do not flip at an even power.
  - f′ = x(x−1)²(x−2)³: signs + | 0 | − | 1 | − | 2 | +. Maximum at 0, nothing at 1, minimum at 2.
- **Cubics:** CE 2025: x³ − (15/2)x² + 18x + 20, f′ = 3(x−2)(x−3). Max at 2, min at 3. EC 2025: 2x³ − 3x² − 12x + 1: local max at −1, local min at 2, **no global ones** on R.
- **No derivative needed:**
  - sin t/t at 0 ≈ 1 − t²/6: maximum (EE 2010).
  - ln(1+x) − x ≈ −x²/2: maximum at 0 (EC 2014).
  - x³ + 1 at 0: f′ = 3x² keeps its sign, f″ = 6x changes sign: inflection (ME 2012).
- **Rising / falling:** f′ > 0 rising, f′ < 0 falling. x³ − 3x² + 1 on [−1, 3]: up, down, up (EC 2016).
- **Graph choice:** (e⁻ˣp)′ = e⁻ˣ(p′ − p). e⁻ˣ(x²+x+1) has f(0) = 1 and rises until x = 1 (EC 2015).
- **"Always rising" with an unknown:** x³ + kx² + 12x + 5 needs 4k² − 144 ≤ 0, so |k| ≤ 6.
- **Counting solutions:** eˣ = 3x. f = eˣ − 3x has one minimum at ln 3 with value 3 − 3 ln 3 ≈ −0.3 < 0. Two solutions. (Minimum below 0: two. Equal to 0: one. Above 0: none.)
- **EE 2015 (hidden in a matrix):** three real eigenvalues need 2a = u − u³ (u = λ + 2) to be cut three times. The local maximum of u − u³ is 2/(3√3), so a = 1/(3√3).
  - **⚠ Note from the guide:** exactly at this height two roots join, so strictly a must stay just below. The official answer is this value.

## 9. Theory statements
| Statement | True? | Killer example |
|---|---|---|
| f′(a) = 0 ⇒ extremum at a | no | x³ |
| extremum at a ⇒ f′(a) = 0 | no | \|x\|, or an end |
| f″(a) = 0 ⇒ inflection | no | x⁴ |
| a local max is larger than a local min | no | x + 1/x: max −2, min 2 |
| continuous on closed [a, b] ⇒ has a max and a min | **yes** | |
| the same on open (a, b) | no | x on (0, 1) |
| f″ > 0 everywhere ⇒ at most one minimum | **yes** | |
| f″ > 0 everywhere ⇒ at least one minimum | no | eᵗ |

- **EE 2021:** f′(x₀) = 0 **given** and f″ > 0 ⇒ exactly one local minimum.
- **EE 2024:** only f″ > 0 given ⇒ "cannot have two different local minima" is the true one. One extra condition changes the answer.
- **EE 2009:** a real cubic has at most 2 extrema, at most 3 zeros and at least 1 zero.
- **CE 2015:** expected answer for a minimum is f′ = 0 and f″ > 0. **⚠** x⁴ shows f″ > 0 is not strictly necessary.
- **CH 2014:** a Taylor series about a minimum has no first-derivative term.
- **Lecture 9:** y″ < 0 is concave down (maximum); y″ > 0 is concave up (minimum).

## 10. Rewrites that make the question one line
Ask before differentiating: is there a square, a repeated piece, a simpler function with its top at the same place, or one letter too many?
- **Complete the square.** 2x − x² + 3 = 4 − (x−1)²: only a maximum, at 1 (EE 2011). Two letters: 4x² + 6y² − 8x − 4y + 8 has its minimum 10/3 at (1, 1/3) (CE 2010).
- **Rename the repeated piece, and write its range.** e⁻ᵗ − 2e⁻²ᵗ with u = e⁻ᵗ ∈ (0, 1]: u − 2u² peaks at u = 1/4, so t = ln 4 (EC 2014).
  - cos²x − 4 cos x + 1: the turning point u = 2 is impossible. Take u = 1: minimum −2, not −3.
  - (x+y−1)² + (x+y)²: t = x + y = 1/2 is a whole line. Infinitely many points (EE 2025).
- **Take ln** (f > 0): products become sums. x e⁻ˣ peaks at 1 with value 1/e (EE 2014). For e^{something}, maximise the something: e^{sin x − cos x} ≤ e^{√2}. Get the *value* from f, not from ln f.
- **Use the simpler cousin.** Max of √g or min of a distance D: work with g or D². Max of 1/g (g > 0): **flips** to the min of g. 12/(x²−4x+7) ≤ 12/3 = 4.
- **Equal parts.** Product fixed ⇒ sum least when equal. Sum fixed ⇒ product greatest when equal. eˣ + e⁻ˣ ≥ 2. Split until it fits: x² + 16/x = x² + 8/x + 8/x ≥ 12 at x = 2. x²(12−x) peaks at x = 8.
- **Divide top and bottom** when the variable is above and below: x/(x²+4) = 1/(x + 4/x) ≤ 1/4.
- **Split at the corner or crossing.** max{(x−2)², 7−2x}: the curves cross at −1 and 3; the lowest point is x = 3, value 1 (IN 2023). 1 − |x| has its maximum 1 at 0 (EE 2015).
- **Never negative.** (x²−4)² has two minima, at ±2 (EE 2008). (x−1)^{2/3} ≥ 0 with a minimum at 1, where f′ does not exist (EE 2014).
- **Stretch an ellipse into a circle,** or use x = a cos θ, y = b sin θ: the largest rectangle in x²/a² + y²/b² = 1 has area 2ab (EC 2015: area 1).

## 11. Word problems
**Steps:** (1) sketch and name the lengths, (2) write the quantity, (3) write the condition, (4) remove a letter or use equal parts, (5) answer **what was asked**.

| Problem | Best shape |
|---|---|
| rectangle, fixed perimeter or fixed area | square (area 4 ⇒ perimeter 8, ME 2023) |
| any shape, fixed perimeter | circle has the largest area (ME 2018) |
| fence with a wall on one side, length L | L/2 parallel to the wall, area L²/8 |
| square sheet of side a, corners cut for a box | cut a/6 |
| closed can, fixed volume, least metal | height = diameter |
| open can | height = radius |
| rectangle in a semicircle of radius R | area R² |
| rectangle in a right triangle with legs a, b | half of each leg, area ab/4 |
| cone in a sphere of radius R | height 4R/3 |

- **Wire (EC and ME 2016):** 340 mm makes a square of side s and a rectangle x by 2x. 4s + 6x = 340, A = s² + 2x². Least area at 4x = 3s, so s = 40. The option 30 is x.
- **Triangle (EC 2014):** hypotenuse + one side = k. Maximise x²(k − 2x): x = k/3, angle 60°.
- **Distance to a curve:** from (3, 0) to y² = 4x: D² = x² − 2x + 9, D = 2√2 at x = 1. From (1, 0): the turning point x = −1 is not on the curve, so x = 0 and D = 1. **Check the range.**
- **Cost per unit (CH 2010):** 45000 + 5P + 100000/P. Equal parts: P = √20000 ≈ 141.
- **Profit (CH 2013):** write profit per day, not per unit: 500N − 0.2N^{2.3} − 20000, so N ≈ 217.
- **Least time across a boundary (CH 2018):** sin θ_L/V_L = sin θ_S/V_S (Snell's law).

## 12. Two or more variables
1. Try a square or a renaming first.
2. Solve f_x = 0 **and** f_y = 0.
3. With r = f_xx, s = f_xy, t = f_yy:

| rt − s² | r | Result |
|---|---|---|
| > 0 | > 0 | minimum |
| > 0 | < 0 | maximum |
| < 0 | any | saddle point |
| = 0 | any | no information; look along y = x and y = −x |

- **Example:** x³ + y³ − 3xy. Points (0, 0) and (1, 1). At (0, 0): −9, saddle. At (1, 1): 27 > 0 with r = 6 > 0, minimum, value −1.
- **With a condition:** first remove a letter, or use symmetry x = y. Otherwise **Lagrange:** f_x/g_x = f_y/g_y plus the condition (the two gradients are parallel).
  - x² + y² on x + y = 1: minimum 1/2 at x = y = 1/2 (IN 2020).
  - x² + y² on 3x + 4y = 10: x = 6/5, y = 8/5, value 4.
- **Letters or matrices in the options:** test with 1×1 matrices. ax² + bx + c is least at −b/2a, so only −½A⁻¹b fits (IN 2014). ½xᵀQx − rᵀx is flat at Q⁻¹r (ME 2021).
- **Symmetric 2×2 determinant:** largest with b = 0 and a = d. Trace −6 gives 9. Trace 14 gives 49.
- **2x² + 2xy + 2y² on the unit circle:** eigenvalues 3 and 1.
- **Nearest point of z² = 1 + xy to the origin:** D² = x² + xy + y² + 1 ≥ 1. Distance 1 (ME 2009).
- **"Maximum rate of change"** is |∇f|: (6, 8) gives 10 (EE 2023).

## 13. Least squares and numerical flavour
- **Best x for 2x = 3, 4x = 1:** x = (6 + 4)/(4 + 16) = 0.5 (CE 2013). Do not expand; differentiate the squares.
- **Shortest v₁ − αv₂:** α = (v₁·v₂)/(v₂·v₂) = 4/14 = 2/7 (EC 2023).
- **Minimise E[(X − αY)²]:** α = E(XY)/E(Y²) = 0.9/9 = 0.1. E(X) and E(Y) are extra data (EE 2026).
- **Two sensors, weights α and 1−α:** α = σ₂²/(σ₁²+σ₂²). Check: a very bad sensor 1 gives α → 0 (IN 2007).
- **Newton–Raphson for an extremum solves f′ = 0, not f = 0.** x³ − 6x from x₀ = 1: g = 3x² − 6, x₁ = 1.5, x₂ = 1.4167 (IN 2011). The exact 1.4142 is a wrong option.
- **e⁻ˣ sin(100x):** the sine swings far faster than e⁻ˣ falls. The minimum is at the first bottom, 100x = 3π/2, value ≈ −0.954 (ME 2014).
- **Hidden in an ODE (EC 2025):** t²y″ − 2ty′ + 2y = 0 gives y = t − t². Maximum 0.25 at t = 1/2.

## 14. Maxima and minima in EE subjects
| Subject | Quantity | Condition | Result |
|---|---|---|---|
| Networks | P = V²R/(R+r)² | divide by R, equal parts | R = r, P = V²/4r |
| Networks, AC, R and X adjustable | | cancel the reactance | Z_L = Z_th* |
| Networks, AC, only R adjustable | P = V²R/((R+r)²+X²) | equal parts | R = √(r²+X²) = \|Z_th\| |
| Transformer | efficiency at load fraction x | P_i/x = x·P_c | copper loss = iron loss, x = √(P_i/P_c) |
| Induction motor | T ∝ sR₂/(R₂²+s²X₂²) | R₂/s = sX₂²/R₂ | s = R₂/X₂, T_max ∝ 1/(2X₂), independent of R₂ |
| Power systems | P = (EV/X) sin δ | sin δ = 1 | max EV/X at δ = 90° |
| Economic dispatch | F₁(P₁) + F₂(P₂), P₁+P₂ = P_D | Lagrange | equal incremental costs dF₁/dP₁ = dF₂/dP₂ |
| Control, resonant peak | \|M\| = 1/√((1−u²)²+4ζ²u²) | minimise the inside in w = u² | ω_r = ω_n√(1−2ζ²), M_r = 1/(2ζ√(1−ζ²)), needs ζ < 1/√2 |
| Control, root locus | K on the real axis | dK/ds = 0 | breakaway point |

- **Transformer example:** P_i = 1 kW, P_c = 4 kW ⇒ half load.
- **Dispatch example:** F₁ = 0.1P₁² + 10P₁, F₂ = 0.05P₂² + 12P₂, P_D = 100 ⇒ P₁ = 40, P₂ = 60.
- **Breakaway (IN 2020):** K = −s(s+2)(s+6). 3s² + 16s + 12 = 0 gives −0.90 and −4.43. Only −0.90 is on the locus, K ≈ 5.0.
- **Breakaway (IN 2011):** s(s+3) + K(s+5) = 0 gives s² + 10s + 15 = 0, s = −5 ± √10.
- **Second-order response (IN 2013):** ÿ + y = 0, y(0) = 1, ẏ(0) = 1 is cos t + sin t. Maximum √2.

## 15. Traps in the options
1. The local maximum is offered, but an end is bigger (EE 2012, EC 2017, ME 2025).
2. The turning point is the wrong kind (EC 2022).
3. The turning point is outside the interval (EE 2014, ME 2007).
4. Value or place? (CE 2016 offers both 2 and −2.)
5. Right working, wrong letter (30 is x, 40 is the side).
6. f′ does not exist at the answer (EE 2014).
7. A global extremum of a cubic on all of R never exists (EC 2025).
8. One minimum value, many points (EE 2025).
9. A renamed variable with a limited range (cos x = 2).
10. A true-looking statement that needs an extra condition (EE 2024).
11. a sin x + b cos x needs a full turn. On a restricted range check that the peak is inside.
12. "Equal parts" must be possible: x + 4/x on [3, 5] has its minimum 13/3 at the end x = 3.

## 16. Calculator check, and what to do when stuck
- **10-second check:** compute f a little to the left and right of your answer. Is it really the highest or lowest? Did you look at both ends?
- **Options first:** for "maximum value" compute f at each candidate. For "at x =" put each option into f and compare. One of the options makes f′ = 0.
- **Scan (NAT):** compute f at 5 points across the interval, then zoom in near the best. Three rounds give 2 decimals, because a curve is flat near its top.
- **Letters in the options:** put easy numbers for them.
- **Sense checks:** an area cannot be negative. Try one letter = 0 or huge.
- **Switch when it stalls:** long quotient rule → divide top and bottom. Product of three → ln. Root → square it. f′ = 0 has no solution → corner or end. f″ = 0 → sign of f′ or series.

## 17. Exam checklist
1. Name the type before differentiating.
2. Look for a square, a sine, equal parts, "never negative".
3. Differentiate and factor f′ at once. Do not expand.
4. Interval given: roots inside **plus both ends**, compare values.
5. Check the kind of the turning point.
6. After renaming, check the range of the new letter.
7. Read whether they want the value or the place, and which letter.
8. MSQ: test each statement with x² − 5, eˣ, x⁴, x³, |x|.
9. NAT has no negative marking. Always write something.

## Self-test (answers below; cover them first)
1. Maximum of x³ − 9x² + 24x + 5 on [1, 6].
2. Minimum of x³ − 3x² − 24x + 100 on [−3, 3].
3. Where is the maximum of e⁻ᵗ − 2e⁻²ᵗ for t ≥ 0?
4. Minimum value of cos²x − 4 cos x + 1.
5. Minimum of x² + 16/x for x > 0.
6. Where is the minimum of 8 ln x − x² + 3 on [1, e]?
7. Classify the critical points of x³ + y³ − 3xy.
8. Source impedance r + jX, only the load R adjustable. R for maximum power?
9. Minimum of max{(x−2)², 7 − 2x}.
10. f′ = x(x−1)²(x−2)³. What happens at 0, 1 and 2?

**Answers:**
1. 41 (at the end x = 6; 25 is only the local maximum)
2. 28 (at the end x = 3)
3. t = ln 4
4. −2 (at cos x = 1)
5. 12 (at x = 2)
6. x = 1 (x = 2 is a maximum)
7. (0, 0) saddle; (1, 1) minimum, value −1
8. R = √(r² + X²)
9. 1 (at x = 3)
10. Maximum at 0, neither at 1, minimum at 2
