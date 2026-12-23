# Differentiability and mean value theorems: full revision (Lectures 7, 8, 9 plus the From-Zero guide)

Sources: `Lectures/Engineering Mathematics/Lecture 7/short_notes.md`, `Lecture 8/short_notes.md`, `Lecture 9/short_notes.md`, Chapters 8, 9 and 13 of `Strategy/Subjects/Engineering_Maths/Limits_Continuity_Differentiability_From_Zero.md`.

## 1. What differentiable means
- **Derivative:** f′(a) = lim_{h→0} (f(a+h) − f(a))/h. It is the slope of the tangent, the limit of the secant slope.
- **LHD** = lim_{h→0⁺} (f(a) − f(a−h))/h. **RHD** = lim_{h→0⁺} (f(a+h) − f(a))/h.
- **Differentiable at a:** LHD = RHD, and both are **finite**. One clear tangent, no sharp point.
- **Chain:** differentiable ⊂ continuous ⊂ limit exists. Continuity is necessary, not sufficient (EC 2016).
- **Not continuous ⇒ stop.** It cannot be differentiable.
- **Open interval (a, b):** differentiable at every point inside. **Closed [a, b]:** also needs Rf′(a) and Lf′(b).
- **Always differentiable on R:** polynomials, sin, cos, eˣ.

## 2. The four ways to fail
| Reason | Example | What you see |
|---|---|---|
| a break (jump) | \|x\|/x, [x], {x} at integers | not even continuous |
| a corner | \|x\| at 0 | slopes −1 and +1 |
| a vertical tangent | x^{1/3} at 0 | slope infinite (tan 90° = ∞) |
| a cusp | x^{2/3} at 0 | vertical on both sides, sharp point |

- A cusp or vertical tangent has "∞ = ∞" slopes. It is still not differentiable.
- [x] and {x}: non-differentiable at every integer. Elsewhere the slopes are 0 and 1.

## 3. Recognise the question, then pick the method
| The question says | Method | Section |
|---|---|---|
| "Is f differentiable at a?" (piecewise) | step 1 values equal, step 2 slopes equal | 5 |
| "Find a, b so that f is differentiable" | two equations: continuity, then LHD = RHD | 5 |
| modulus, max{ }, min{ } | corners only where the inside is 0 or the curves cross | 4 |
| "number of points where f is not differentiable" | sketch; count jumps, corners, crossings | 4 |
| f(0) given separately, sin(1/x) inside | use the definition f(h)/h | 6 |
| "once / twice / thrice differentiable" | differentiate until a corner appears | 6 |
| lim with f(a+h), f(a−h) | secret f′ or f″ | 7 |
| f(x+y) = f(x)f(y) and similar | definition + the rule, or guess the function | 7 |
| dy/dx of something ugly | simplify or substitute first | 8 |
| "nth derivative at 0", "coefficient of (x−a)ⁿ" | read it from the series | 9 |
| ∂f/∂x at a point, rate in a direction | put the frozen numbers in first; gradient | 10 |
| "f(x, y) continuous / differentiable at (0, 0)?" | polar form, count the power of r | 10 |
| "value of c", "tangent parallel to the chord" | Rolle / LMVT / CMVT | 11 |
| \|f′\| ≤ M given, an inequality asked | \|f(b) − f(a)\| ≤ M\|b − a\| | 11 |
| approximate √101, rate of rise, tangent / normal | differentials, dV/dt ÷ dV/dh, slope-point form | 12 |

## 4. Modulus, max and min
- **Rule 1:** |g(x)| has a corner where g = 0, if g′ ≠ 0 there.
  - |2 − 3x|: corner at 2/3 (ME 2010). |x² − 4|: corners at ±2.
  - |(x−1)²|: double root, no corner.
- **Rule 2:** |x − a|·k(x), with k continuous, is differentiable at a **exactly when k(a) = 0**.
  - x|x|: k(0) = 0, differentiable (IN 2026).
  - eˣ|sin x|: eˣ is never 0, every corner stays (CE 2023: only "continuous" is true).
  - (x²−1)|x²−3x+2| + cos|x|: corners possible at 1 and 2. x²−1 = 0 at 1, so only x = 2 fails. There LHD = −3 − sin 2, RHD = 3 − sin 2. At 1 both are −sin 1.
- **cos|x| = cos x.** The modulus does nothing. No corner.
- **|x−1| + |x+1|** = −2x, 2, 2x on the three pieces. Corners at ±1.
- **f(|x|)** mirrors the x ≥ 0 part and can make a new corner at 0. **|f(x)|** flips the negative parts, makes corners at zero-crossings and keeps every jump of f.
- **max / min of two curves:** corners where they cross with different slopes. Also check where the definition switches.
  - CE 2022: max{3−x, x−1} = 1 + |x−2|. Continuous, local minimum at 2, not differentiable there.
  - Lecture 7: h = max{|x|+1, x²+1} for x ≤ 0 and min for x > 0. Non-differentiable at −1, 0, 1.
- **sin|g|/g** near a sign-changing root of g → ±1. It jumps, so it is not differentiable there (x²−5x+6: fails at 2 and 3).
- **Method for any modulus question:** factor the inside, draw its sign graph, write f piecewise (|g| = −g where g < 0), then test only the roots.

## 5. Piecewise functions and unknown constants
- **Step 1: values equal** (continuity). **Step 2: slopes equal.** Two equations, two unknowns. Check only the joint.
- **EE 2017:** eˣ (x < 1), ln x + ax² + bx (x ≥ 1). Values: e = a + b. Slopes: e = 1 + 2a + b. So a = −1, b = e + 1. Unique values.
- **Lecture 7:** k√(x+1) on (0, 3], mx + 2 on (3, 5). Slopes: k/4 = m. Values: 2k = 3m + 2. So k = 1.6, m = 0.4.
- **Never skip step 1.** x² (x ≤ 1), 2x+1 (x > 1): slopes 2 and 2, but values 1 and 3. Not continuous, so not differentiable.
- **CH 2021:** −x (x < 0), x² (x ≥ 0). At 0: values match, slopes −1 and 0. Continuous only. At 1 it is just x²: both.
- **Exponential decay beats algebraic growth:** e^{−2/x}/x → 0 as x → 0⁺ (Lecture 8).

## 6. The definition at a strange point, and "how many times"
- When f(0) is given separately: f′(0) = lim f(h)/h (with f(0) = 0).

| f (with f(0) = 0) | f(h)/h | Result at 0 |
|---|---|---|
| x sin(1/x) | sin(1/h): no limit | continuous only |
| x² sin(1/x) | h sin(1/h) → 0 | differentiable, f′ not continuous |
| x³ sin(1/x) | h² sin(1/h) → 0 | differentiable, f′ continuous |
| x tan⁻¹(1/x) | ±π/2 | continuous only (LHD −π/2, RHD π/2) |

- **xᵖ sin(1/x):** p > 0 continuous, p > 1 differentiable, p > 2 derivative continuous.
- h·sin(1/h) → 0 (zero times bounded). sin(1/h) alone has no limit.
- **How many times differentiable:**
  - |x|³: f′ = 3x|x|, f″ = 6|x|, which has a corner. Twice, not thrice (IN 2007).
  - |x|ⁿ with n odd: n−1 times.
  - x² (x ≥ 0), −x² (x < 0) is x|x|. f′ = 2|x|. Differentiable, but f′ is not differentiable (EE 2018).
  - (max(0, t))²: f′ = 2 max(0, t). Differentiable, f′ continuous, f′ not differentiable (EE 2024: only B).

## 7. Limits that are secretly derivatives; functional equations
- lim (f(a+mh) − f(a+nh))/h = **(m − n) f′(a)**.
  - (f(3+h) − f(3−h))/h = 2f′(3). (f(a+3h) − f(a−2h))/h = 5f′(a).
- lim (f(a+h) − 2f(a) + f(a−h))/h² = **f″(a)**. With step mh the answer is m²·f″(a).
  - (ln(3+2h) − 2 ln 3 + ln(3−2h))/h² = 4·(−1/9) = −4/9.
  - (eˣ + e⁻ˣ − 2)/x² = 1.
- An ordinary limit can be a derivative: (x^{1/3} − 2)/(x − 8) → 1/12.
- lim_{x→a} (x²f(a) − a²f(x))/(x − a) = 2a·f(a) − a²·f′(a).
- **Functional equations:**
  - f(x+y) = f(x)f(y) ⇒ f′(x) = f(x)·f′(0). Guess f = e^{cx}.
  - f(x+y) = f(x) + f(y) ⇒ f = cx.
  - f((x+y)/2) = (f(x)+f(y))/2 with f(0) = 1, f′(0) = −1: put y = 0, differentiate, get f′(x/2) = f′(x). f′ is constant, so f′(2) = −1.
- **Inverse function:** g = f⁻¹ gives g′(b) = 1/f′(a) with f(a) = b. For f = x³ + x: g′(2) = 1/4 (a = 1).

## 8. Techniques of differentiation
**Table to know cold:**
- (xⁿ)′ = nxⁿ⁻¹, (aˣ)′ = aˣ ln a, (eˣ)′ = eˣ, (ln x)′ = 1/x, (log_a x)′ = 1/(x ln a)
- (sin)′ = cos, (cos)′ = −sin, (tan)′ = sec², (cot)′ = −csc², (sec)′ = sec·tan, (csc)′ = −csc·cot
- (sin⁻¹x)′ = 1/√(1−x²), (tan⁻¹x)′ = 1/(1+x²), (sec⁻¹x)′ = 1/(|x|√(x²−1)). The "co" inverses are the negatives.
- (sinh)′ = cosh, (cosh)′ = sinh (no minus signs).
- Product: (uv)′ = u′v + uv′. Quotient: (u/v)′ = (u′v − uv′)/v². Chain: outside first, then multiply by the inside's derivative.

**Which technique:**
| You see | Do | Example |
|---|---|---|
| x in base and power | take ln: y′/y = (g ln f)′ | xˣ → xˣ(1 + ln x); (sin x)^{tan x} → y(sec²x·ln sin x + 1) |
| long product / quotient | take ln | (x+1)³√(x+4)/(x+2)² at 0 → 17/16 |
| x(t), y(t) | dy/dx = (dy/dt)/(dx/dt) | x = a(cos t + t sin t), y = a(sin t − t cos t) → tan t |
| second derivative with t | d/dt(dy/dx), then divide by dx/dt **again** | cycloid at t = π → −1/4 |
| x and y mixed | differentiate as it stands, y′ after every y; or y′ = −F_x/F_y | x³ + y³ = 6xy at (3, 3) → −1 |
| y with respect to z | (dy/dx)/(dz/dx) | |
| inverse trig of something ugly | substitute, then differentiate | sin⁻¹(2x/(1+x²)) = 2 tan⁻¹x, so 1.6 at x = 1/2 |
| modulus | open it first | e^{−\|x\|} at −1 is eˣ → 1/e (CH 2022) |

- **Substitutions:** 1 + x² → x = tan θ. √(1−x²) → x = sin θ. √(x²−1) → x = sec θ. √((a−x)/(a+x)) → x = a cos t.
- **Simplify first:** e^{2 log x} = x². sin⁻¹u + cos⁻¹u = π/2, so its derivative is 0. ln√((1+x)/(1−x)) = ½[ln(1+x) − ln(1−x)].
- **⚠ Not covered in the lecture:** after a substitution check the principal range. Lecture 8 Example 9 gives −2/(1+x²) only for x > 0; the sign flips for x < 0. The guide's table rows carry the same kind of range (|x| < 1, x > 0).

## 9. Taylor series and high derivatives
- f(x) = f(a) + f′(a)(x−a) + f″(a)(x−a)²/2! + … The coefficient of (x−a)ⁿ is f⁽ⁿ⁾(a)/n!.
- **About x = a: put x = a + h**, then use a series you already know.
  - eˣ about 2: e²·eʰ. Coefficient of (x−2)⁴ = e²/4! (ME 2008).
  - eˣ + sin x about π: e^π·eʰ − sin h. Coefficient of (x−π)² = e^π/2 (EC 2008).
  - 1/x about 2: ½ − h/4 + h²/8 − …
- **At 0: f⁽ⁿ⁾(0) = n! × (coefficient of xⁿ).**
  - tan⁻¹x: f⁽⁵⁾(0) = 5!/5 = 24.
  - x²eˣ: f⁽¹⁰⁾(0) = 10!/8! = 90.
  - sin(x³): f⁽⁹⁾(0) = −9!/6 = −60480, and f⁽⁸⁾(0) = 0.
- **nth derivative patterns:** e^{ax} → aⁿe^{ax}. sin ax → aⁿ sin(ax + nπ/2). 1/(x+a) → (−1)ⁿ n!/(x+a)ⁿ⁺¹. Split 1/(x²−1) into partial fractions first.
- **Odd / even:** an even function has only even powers; an odd one only odd powers. The derivative of an even bell curve is odd. ∫₀ˣ of an even function is odd, so its x² coefficient is 0 (EC 2018).
- **Build series** by replacing x, multiplying, integrating or differentiating: 3 sin x + 2 cos x = 2 + 3x − x² − x³/2. (1−x) − e⁻ˣ = −x²/2 + …

## 10. Partial derivatives and two variables
- **f_x:** freeze the other letters. **Put their numbers in first.**
  - EE 2017: (x²+y²−2z²)(y²+z²) at (2, 1, 3) becomes 10(x² − 17). f_x = 20x = 40.
  - EC 2020: e^{1−x cos y} + xz·e^{−1/(1+y²)} at (1, 0, e) becomes e^{1−x} + x. f_x = 0.
- **Mixed partials:** f_xy = f_yx for normal functions. Choose the easier order.
- **Euler:** f homogeneous of degree n ⇒ x·f_x + y·f_y = n·f. u = (x³+y³)/(x−y) has degree 2: answer 2u (18 at (2, 1)).
- **Chain along a path:** df/dt = f_x·dx/dt + f_y·dy/dt.
- **Gradient ∇f = (f_x, f_y).** Rate in a direction = ∇f · (unit vector). Largest rate = |∇f|.
  - EE 2023: ∇f = (6, 8) at (1, 1), largest rate 10.
  - EE 2025: V = x² + x + y² + 1 at the origin towards (1, 2): ∇V = (1, 0), rate 1/√5 ≈ 0.447. Forgetting the unit vector gives 1.
- **Chain of truth:** partials exist and are continuous ⇒ differentiable ⇒ continuous and partials exist. No arrow reverses. "Both partials exist, so f is continuous" is false.
- **At (0, 0): use x = r cos θ, y = r sin θ and count the power of r** (top of one degree, bottom a power of x²+y²).

| f | Polar form | Continuous? | Differentiable? |
|---|---|---|---|
| xy/(x²+y²) | cos θ sin θ (power 0) | no | no |
| xy/√(x²+y²) | r cos θ sin θ (power 1) | yes | no |
| x²y/(x²+y²) | r cos²θ sin θ (power 1) | yes | no |
| x²y²/(x²+y²) | r² cos²θ sin²θ (power 2) | yes | yes |

- Power 1 is differentiable only if f is simply ax + by. If the bottom is not a power of x²+y² (like x⁴+y²), test along curves instead.

## 11. Mean value theorems
| Theorem | Conditions | Conclusion |
|---|---|---|
| Rolle | continuous on [a, b], differentiable on (a, b), f(a) = f(b) | f′(c) = 0 for some c in (a, b) |
| Lagrange (LMVT) | continuous on [a, b], differentiable on (a, b) | f′(c) = (f(b) − f(a))/(b − a) |
| Cauchy (CMVT) | f, g as above and g′ ≠ 0 | f′(c)/g′(c) = (f(b) − f(a))/(g(b) − g(a)) |
| Bolzano | continuous on [a, b], f(a)·f(b) < 0 | a root in (a, b) |
| Darboux | differentiable on [a, b], f′(a)·f′(b) < 0 | f′(c) = 0 for some c in (a, b) |
| Integral MVT | continuous on [a, b] | ∫ₐᵇ f dx = f(ξ)(b − a) (ME 2018) |

- **Hierarchy:** Rolle ⊂ LMVT ⊂ CMVT. Rolle is LMVT with f(a) = f(b). LMVT is CMVT with g = x.
- **Pictures:** Rolle: equal end heights force a horizontal tangent. LMVT: some tangent is parallel to the chord.
- **Find c:** (1) check the conditions, (2) compute the secant slope, (3) solve f′(c) = slope, (4) **keep only c strictly inside (a, b)**.

**Results to check your method against:**
- Rolle, (x−1)²(x−2)³ on [1, 2]: f′ = (x−1)(x−2)²(5x−7). Reject 1 and 2. c = 1.4.
- Rolle, x³ − 4x on [−2, 2]: c = ±2/√3. Both valid.
- LMVT, x³ + 5 on (1, 4): slope 21, c = √7 ≈ 2.65 (CH 2016).
- LMVT, 1 − x² + x³ on [−1, 1]: slope 1, c = 1 or −1/3. 1 is an end point, so c = −1/3 (EC 2015).
- LMVT, x³ − 6x² + 11x − 6 on [0, 4]: slope 3, c = 3.1547 and 0.8453. Both valid.
- LMVT, ln x on [1, e]: c = e − 1 ≈ 1.718.
- **Any quadratic: c is the midpoint.** x² − 2x + 2 on [1, 3]: c = 2 (ME 2021).
- EE 2013: y = 5x² + 10x on (1, 2). Secant slope 40 − 15 = 25. y′ runs over (20, 30); the ends 20 and 30 are not reached in an open interval.
- CMVT, eˣ and e⁻ˣ on [a, b]: c = (a+b)/2. CMVT, x² and x³ on [1, 2]: c = 14/9.
- **Rolle for counting:** between two roots of f there is a root of f′. (x−1)(x−2)(x−3)(x−4) has 3 gaps, so f′ has 3 real roots.
- **Slope bound:** |f′| ≤ M ⇒ |f(b) − f(a)| ≤ M|b − a|. EC 2019: f(−1) = 0, |f′| ≤ 2 ⇒ f(x) ≤ 2|x+1|. Fast way: test the extreme f = 2(x+1) in each option.
- **⚠ Not covered in the lecture:** dividing the LMVT for f by the LMVT for g is only a memory aid for CMVT. The two c's could be different.
- **⚠ Slide slip:** Lecture 9 slide 25 writes "f′(c) = 0" for the ln x example. LMVT needs f′(c) = secant slope, 1/(e−1).

## 12. Approximation, tangent, normal, rates
- **Differentials:** f(x₀ + Δx) ≈ f(x₀) + f′(x₀)·Δx, for small Δx only. √101 ≈ 10 + 1/20 = 10.05. Circle: ΔA ≈ 2πr·Δr.
- **t ≪ τ:** keep the first term, e^{−t/τ} ≈ 1 − t/τ (CH 2012).
- **Tangent** at (x₁, y₁): y − y₁ = m(x − x₁) with m = dy/dx there. **Normal:** slope −1/m (the *negative* reciprocal).
- Tangent parallel to the x-axis: dy/dx = 0. Parallel to y = mx + c: dy/dx = m.
- x³ + 3xy + y³ = 2 at (1, 1): dy/dx = −(x²+y)/(x+y²) = −1. Tangent y = 2 − x, normal y = x.
- **Rates:** dh/dt = (dV/dt)/(dV/dh). For a cylinder dV/dh = πr². Extra shapes in the story are distractors.
- **Asymptotes:** vertical where the bottom is 0 and the top is not. Horizontal: y = lim_{x→±∞} f. Slant: divide. (2x²+3x+1)/(x−1) = 2x + 5 + 6/(x−1), so y = 2x + 5.

## 13. Traps in the options
- **Slopes compared before values.** EE 2017 option C uses only continuity (a + b = e). The answer needs both equations.
- **Every root of the modulus counted as a corner.** Check k(a) = 0 first (x = 1 in the Lecture 8 example).
- **"Continuous, so differentiable"** and **"f′ exists, so f′ is continuous"** (x² sin(1/x)).
- **An end point kept as c.** c must be in the open interval. Also reject roots outside it (1.763 ∉ (0, ½)).
- **Stopping at one c.** Rolle and LMVT can give two.
- **(sec x)′ sign, (sec⁻¹x)′ without |x|, quotient rule order, missing inner factor a in f(ax+b).**
- **cos⁻¹(−x) = π − cos⁻¹x**, not −cos⁻¹x. sin⁻¹x is not 1/sin x.
- **Power rule on xˣ.** Take ln.
- **Second derivative with t:** forgetting to divide by dx/dt the second time.
- **Taylor coefficient without 1/n!**, or f⁽ⁿ⁾(0) without n!. Expanding about 0 when the question says "about x = a".
- **Directional rate without the unit vector.**
- **Wrong piece or wrong sign at a boundary.** Lecture 7 Example 13's slide substitutes +π/2 where the point is −π/2. Check which piece a point is in (−3/2 > −π/2).

## 14. Calculator check
- Set **Rad**.
- **Differentiable at a?** Compute (f(a+h) − f(a))/h for h = +0.001 and h = −0.001. Two equal finite numbers mean yes. Check f(a ± 0.001) ≈ f(a) first.
- **A derivative value:** (f(a+h) − f(a))/h with h = 0.001 against the options.
- **MVT c:** put each option into f′ and compare with the secant slope. Reject options outside the interval before computing.
- **Secret-derivative limits:** use h = 0.01. With a third or fourth power in the bottom use 0.1, or the calculator loses digits.
- The calculator cannot see oscillation (sin(1/h)). Very different values for nearby h mean "no derivative".

## 15. The topic inside EE subjects
The sources give only these links, so the list is short.
- **Circuits:** capacitor voltage and inductor current cannot jump (without impulses). Step 1 of every piecewise check, "values equal", is the same idea.
- **Time constants:** for t ≪ τ keep the first Taylor term, e^{−t/τ} ≈ 1 − t/τ.
- **EE papers ask the multivariable form:** a partial derivative at a point (EE 2017), the largest rate of change |∇f| (EE 2023), and the rate in a given direction (EE 2025).
- **Numerical methods:** (f(a+h) − 2f(a) + f(a−h))/h² is how a second derivative is computed.
- **Mean value theorems** are the part named in the official EE syllabus. Continuity and differentiability are asked as their prerequisites.

## 16. Exam checklist
1. Continuity first. If it fails, stop.
2. Then LHD and RHD. Both finite, both equal.
3. Modulus: is the multiplying factor zero at the root?
4. Unknown constants: two equations, values then slopes.
5. Simplify or substitute before differentiating.
6. MVT: check the conditions, then keep only c inside the open interval.
7. Quadratic and LMVT: write the midpoint.
8. Partial derivative at a point: numbers in first.
9. Direction: divide by the length of the direction vector.
10. Calculator in Rad, h = ±0.001.

## Self-test (answers below; cover them first)
1. a and b so that eˣ (x < 1), ln x + ax² + bx (x ≥ 1) is differentiable at 1.
2. How many times is |x|³ differentiable at 0?
3. Where is (x²−1)|x²−3x+2| + cos|x| not differentiable?
4. lim_{h→0} (f(a+3h) − f(a−2h))/h
5. LMVT point for 1 − x² + x³ on [−1, 1].
6. Rolle's c for (x−1)²(x−2)³ on [1, 2].
7. Cauchy's c for x² and x³ on [1, 2].
8. f⁽¹⁰⁾(0) for f = x²eˣ.
9. ∂f/∂x at (2, 1, 3) for f = (x²+y²−2z²)(y²+z²).
10. Is xy/√(x²+y²), with f(0, 0) = 0, differentiable at the origin?

**Answers:**
1. a = −1, b = e + 1
2. Twice (f″ = 6|x| has a corner)
3. Only at x = 2
4. 5f′(a)
5. −1/3 (the root 1 is an end point)
6. 1.4
7. 14/9
8. 90
9. 40
10. No. It is continuous and both partials are 0, but f/r = cos θ sin θ does not → 0
