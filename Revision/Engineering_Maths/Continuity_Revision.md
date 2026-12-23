# Continuity: full revision (Lecture 6 plus the From-Zero guide)

Sources: `Lectures/Engineering Mathematics/Lecture 6/short_notes.md`, Chapter 7 of `Strategy/Subjects/Engineering_Maths/Limits_Continuity_Differentiability_From_Zero.md`, `Strategy/Subjects/Engineering_Maths/Continuity_Questions.md`.

## 1. What continuity means
- **Pen test:** you can draw the graph through x = a without lifting the pen.
- **Definition:** f is continuous at a when **LHL = RHL = f(a)**, and all three are **finite**. In one line: lim_{x→a} f(x) = f(a).
- **Three things can go wrong:** the limit does not exist, f(a) is missing, or f(a) is different from the limit.
- **Limit exists ⇏ continuous.** Existence of the limit is necessary, not sufficient. You still have to compare it with f(a).
- **±∞ never counts.** Even if LHL = RHL = f(a) = "∞", the function is discontinuous.
- **One-sided limits (h-method):** LHL = lim_{h→0⁺} f(a−h), RHL = lim_{h→0⁺} f(a+h).
- **End points of the domain:** at the left end of [a, b] check only the RHL. At the right end check only the LHL. For √x + 1 at 0 there is no LHL to compute.
- **Direct substitution assumes continuity.** It is only allowed where f is already known to be continuous.
- **Not the Signals meaning.** In maths, continuity is about the amplitude (vertical axis). A "continuous-time signal" is about the t-axis, and it can still jump.

## 2. Types of discontinuity
| Lecture name | Guide name | Condition (l = LHL, m = RHL, n = f(a)) | Example at 0 |
|---|---|---|---|
| Type-I removable | Removable | l = m ≠ n, all finite (or n missing) | sin x/x |
| Type-I non-removable | Jump | l ≠ m, both finite | sgn x, (e^{1/x}−1)/(e^{1/x}+1) |
| Type-II | Infinite | any of l, m, n is ±∞ | 1/x² |
| Type-II | Oscillating | a limit never settles | sin(1/x) |

- **Only a removable break can be repaired.** Redefine f(a) as the limit. Example: sin x/x with f(0) = 1.
- **Jump size** = |RHL − LHL|.
- **Piecewise continuous** = a finite number of jumps. sgn x is piecewise continuous. The lecture says [x], {x} and ⌈x⌉ are not, because they have infinitely many jumps.
- **⚠ Not covered in the lecture:** the usual textbook definition asks for finitely many jumps in every *finite* interval. Under that definition [x] is piecewise continuous. In a GATE question, follow the definition the question gives.

## 3. Functions you never need to test
- **Continuous for all real x:** constants, polynomials, sin, cos, eˣ, |x|.
- **Algebra:** if f and g are continuous at a, so are kf, f ± g and fg. f/g is continuous if g(a) ≠ 0.
- **Composition** of continuous functions is continuous.
- So breaks can only come from: a zero denominator, a joint of a piecewise rule, [ ], sgn, e^{1/x}-type terms, or a limit in n.

## 4. Recognise the question, then pick the method
| The question says | Method | Section |
|---|---|---|
| "Is f continuous at a?" / "discuss continuity" | compute LHL, RHL, f(a) and compare | 1 |
| "What type of discontinuity?" | same three numbers, then the table | 2 |
| "Find k (or a, b) so that f is continuous" | unknown = LHL = RHL | 5 |
| "Where is f discontinuous?" / "how many points?" | list the candidates, test each one | 6 |
| f(g(x)) | fix the interval, find which rule of the outer function applies | 7 |
| f defined by lim_{n→∞} with x^{2n} | split into \|x\| < 1, = 1, > 1 | 6 |
| rational / irrational definition | set the two rules equal | 6 |
| "has a root in [a, b]" / "number of real roots" | IVT (signs at the ends) + sign of f′ | 8 |
| ∫ of a continuous function, bounds or a hidden square | bounds m(b−a) ≤ ∫ ≤ M(b−a); "square ≥ 0" | 9 |
| "at t = 0, f has a max / min / discontinuity" | find the limit first, then compare nearby values | 10 |
| Statement MCQ / MSQ about continuous functions | test each statement with a simple example | 12 |

## 5. Find the constant
- **Recipe:** set the unknown value = LHL = RHL. Get each side with a standard limit, L'Hospital or rationalising.
- **One joint, one unknown:**
  - CE 2011: λ cos x/(π/2 − x) with f(π/2) = 1. Put h = π/2 − x, so cos x = sin h. Limit = λ, so λ = 1.
  - Lecture Example 11: (1−cos 4x)/x² for x < 0, a at 0, √x/(√(16+√x) − 4) for x > 0. LHL = 8, RHL = 8, so a = 8.
- **Two joints, two unknowns:** x+1 (x ≤ 1), ax+b (1 < x < 3), x+5 (x ≥ 3). At 1: a+b = 2. At 3: 3a+b = 8. So a = 3, b = −1.
- **Check at the end:** both one-sided limits must really be equal. If they cannot be made equal, the answer is "no value" or "none of these".

## 6. Where is it discontinuous?
**Candidates only. Then test each one.**
1. **Denominator = 0.**
   - ME 2016: (x²−3x−4)/(x²+3x−4). The bottom is (x+4)(x−1), so the breaks are −4 and 1.
   - **Discriminant test:** D = b² − 4ac < 0 means complex roots, so no break. (x²+x−1)/(x²+x+1) is continuous everywhere.
   - **Lecture rule:** cancel common factors first. (x−1)²/((x−1)(x−2)) is reported as discontinuous only at x = 2.
   - **⚠ Not covered in the lecture:** the uncancelled expression is undefined at x = 1. That is a removable discontinuity (limit 0). Read the wording before dropping it.
2. **Joints of a piecewise rule.** Check each joint with LHL, RHL, f(a).
3. **[ ]:** where the *inside* is an integer.
   - [x²] in (0, 2): x² = 1, 2, 3, so x = 1, √2, √3. Three points.
   - x[x]: at 0 the factor x is 0 and kills the jump. Continuous at 0, breaks at the other integers.
   - [sin x] at 3π/2: sin touches −1 but the integer part is −1 on both sides. No break.
4. **sgn of something:** where the inside changes sign.
5. **Limit in n with x^{2n}:** x^{2n} → 0 for |x| < 1 and → ∞ for |x| > 1 (divide top and bottom by x^{2n}). Only x = ±1 can break, and −1 breaks the same way as +1.
   - Lecture Example 13: lim (log(3+x) − x^{2n} sin x)/(1 + x^{2n}) is log(3+x) inside and −sin x outside. Answer: continuous on R ∼ {−1, 1}.
6. **Rational / irrational rule:** f = x for rational x, 1−x for irrational x. Continuous only where the two rules agree: x = 1−x, so x = 1/2.

## 7. Composite functions f(g(x))
- **Lecture rule:** discontinuities of f∘g = {discontinuities of g} ∪ {x : g(x) = C, where C is a discontinuity of f}.
- **Lecture Example 16:** y = 1/(u²+u−2), u = 1/(x−1). u breaks at x = 1. y breaks at u = −2 and u = 1, which give x = 1/2 and x = 2. Points: 1/2, 1, 2.
- **⚠ Not covered in the lecture:** the rule gives candidates. A candidate can turn out to be continuous, so test each one (the guide's "always test each point").
- **Guide method (EE 2017):** fix the interval, find the sign or size of the inner function, then choose the rule of the outer one.
  - g = −x (x ≤ 1), x+1 (x ≥ 1). f = 1−x (x ≤ 0), x² (x > 0). On (−∞, 0): g = −x > 0, so f(g) = (−x)² = x². Continuous. Answer 0.

## 8. Intermediate value theorem and roots
- **IVT:** f continuous on the closed interval [a, b] takes every value between f(a) and f(b).
- **Root form (Bolzano):** f(a)·f(b) < 0 ⇒ at least one root in between.
- **The reverse is false.** Same signs do not mean "no root". x² − 1 on [−2, 2] has two roots.
- **EE 2015:** continuous and *no* root in [a, b] ⇒ f(a)·f(b) > 0.
- **Counting roots exactly = IVT + slope.** EE 2021: p = x⁴ − 4x³ + 2 on (0, 1).
  - p(0) = 2, p(1) = −1: at least one root.
  - p′ = 4x²(x−3) < 0 on (0, 1): always falling, so at most one.
  - Exactly one.
- **Polynomial facts (EE 2009, EE 2020):**
  - degree n has at most n real roots and at most n−1 turning points;
  - an odd degree always has at least one real root;
  - a cubic has at most 2 extrema and at most 3 zero crossings. x³ has 1 zero and no extrema, so "equal numbers" is false.
- **Same-maximum trick (Lecture Example 17):** two continuous functions on [0, 1] with the same maximum must intersect, so f(c) = g(c) for some c. Every option that holds when f(c) = g(c) is correct. There: (a) and (d).

## 9. Integrals of continuous functions
- **Bounds (EC 2025):** m ≤ f ≤ M on [2, 8] gives 6m ≤ ∫ ≤ 6M. An option (β, α) is guaranteed only if β ≤ 6m **and** α ≥ 6M. With f ≥ 0, only (5m, 7M) works.
- **Square that integrates to zero (CE 2026):** ∫₀² f(x)[x − f(x)] dx = 2/3.
  - x·f − f² = x²/4 − (f − x/2)².
  - ∫₀² x²/4 dx = 2/3 exactly, so ∫₀² (f − x/2)² dx = 0.
  - A continuous square with zero area is zero everywhere: f = x/2, f(1) = 1/2.
- **Infinite break inside the interval (CE 2023):** ∫₋₁¹ dx/x² does not converge. Plugging into −1/x gives −2, which is impossible for a positive function.
- **Rule:** ∫₀¹ dx/xᵖ is finite only when p < 1.

## 10. Standard results worth memorising
| Function at 0 | LHL | RHL | Verdict |
|---|---|---|---|
| sin x/x (also x/sin x) | 1 | 1 | removable; set f(0) = 1 |
| sgn x = \|x\|/x | −1 | 1 | jump of 2 |
| (e^{1/x}−1)/(e^{1/x}+1) | −1 | 1 | jump of 2 |
| e^{1/x} | 0 | ∞ | Type-II |
| e^{1/x}·sin(1/x) | 0 | ∞ (lecture) | Type-II |
| sin(1/x) | oscillates | oscillates | Type-II |
| x·sin(1/x) | 0 | 0 | removable; set f(0) = 0 |
| [x] at an integer I | I−1 | I | jump of 1 |

- **⚠ Not covered in the lecture:** for e^{1/x}·sin(1/x) the right side oscillates with growing size. It does not settle at +∞. The verdict (Type-II) is the same.
- e^{−∞} = 0 and e^{∞} = ∞. sin x/x → 1 needs radians.
- **EE 2010:** sin t/t at t = 0. The limit is 1 and sin t/t < 1 on both sides, so the accepted answer is "a maximum". Strictly the function is undefined at 0 (a removable hole), so "discontinuity" is the tempting option.

## 11. Rewrites that make a rule apply
- **Shift to zero:** for x → a put h = a − x or x = a + h. cos x at π/2 becomes sin h.
- **Half-angle:** 1 − cos 4x = 2 sin² 2x, so (1−cos 4x)/x² = 8(sin 2x/2x)².
- **Rationalise** a root in the denominator, or use L'Hospital once.
- **Factor the denominator** before listing its zeros.
- **Divide by x^{2n}** when |x| > 1 in a limit-in-n question.
- **Complete the square** inside an integral to expose a "never negative" term.
- **Open the modulus / choose the piece** before taking any limit: on the left of 0, |x| = −x.

## 12. Traps in the options
- **"Limit exists, so continuous."** Lecture Example 4: 2x+3 (x < 0), 0 at 0, x²+3 (x > 0). LHL = RHL = 3 but f(0) = 0. Discontinuous (removable).
- **"Continuous, so differentiable."** False (|x|). The true direction is differentiable ⇒ continuous (EC 2016).
- **ME 2014 definition option:** "the limit must exist and equal the value of the function" is the correct one.
- **Zeros of the numerator offered as breaks.** ME 2016 lists 4 and −1 (numerator roots). The breaks are −4 and 1.
- **Forgetting the inner function's own break** in a composite (x = 1 in Example 16).
- **Only +1 listed** for an x^{2n} question. −1 breaks too.
- **LHL computed at a left end point.** It does not exist there.
- **e^{1/x} treated the same on both sides.** It → 0 from the left and → ∞ from the right.
- **Same sign at the ends taken as "no root".**
- **Example 12 (lecture):** the printed denominator b^{5/2} forces b = 0, and then the x > 0 branch is undefined. The slide ticks −3. The standard version (b·x^{5/2}) gives a = −2, b = 1/2, a + b = −3/2. Trust your working.

## 13. Calculator check
- Set the calculator to **Rad**.
- **Continuity at a:** compute f(a − 0.01), f(a + 0.01) and f(a). Three matching numbers mean continuous.
- **Find-the-constant:** compute each branch at a ± 0.01. The constant must equal both.
- **Try both signs** whenever there is a modulus, [ ] or 1/x in a power.
- **Roots:** compute f at the two ends and at a few points between. A sign change marks a root.
- **Limit:** the calculator cannot detect oscillation. If two nearby inputs give very different values, suspect Type-II.

## 14. Continuity in EE subjects
- **Circuits:** capacitor voltage and inductor current cannot jump (without impulses). That is continuity. Use it to get the values just after switching: v_C(0⁺) = v_C(0⁻), i_L(0⁺) = i_L(0⁻).
- **Signals:** a continuous-time signal is not automatically a continuous function. sgn(t) is a CT signal with a jump of 2 at t = 0.
- **Piecewise continuous signals:** sgn has a finite number of jumps. Staircase signals like [t] have a jump at every integer.

## 15. Exam checklist
1. Write LHL, RHL and f(a). Never skip f(a).
2. All three must be finite. ∞ = ∞ is still a discontinuity.
3. At an end point of the domain, use only the side that exists.
4. For "where discontinuous": list candidates, then test each one.
5. For composites: include the inner function's breaks.
6. For roots: signs at the ends give "at least one"; a one-signed f′ gives "at most one".
7. For an integral: look for an infinite break inside the interval first.
8. Calculator in Rad, both sides, x = a ± 0.01.

## Self-test (answers below; cover them first)
1. f = sin x/x for x ≠ 0 and f(0) = 0. Continuous at 0? What type?
2. λ so that λ cos x/(π/2 − x), with f(π/2) = 1, is continuous at π/2.
3. Points where (x²−3x−4)/(x²+3x−4) is not continuous.
4. a and b so that x+1 (x ≤ 1), ax+b (1 < x < 3), x+5 (x ≥ 3) is continuous.
5. Number of discontinuities of [x²] in (0, 2).
6. Points of discontinuity of y = 1/(u²+u−2) with u = 1/(x−1).
7. Number of real roots of x⁴ − 4x³ + 2 in (0, 1).
8. f = x for rational x and 1−x for irrational x. Where is f continuous?
9. Type and jump size of (e^{1/x}−1)/(e^{1/x}+1) at 0.
10. ∫₋₁¹ dx/x²

**Answers:**
1. No. LHL = RHL = 1 ≠ f(0). Removable; redefine f(0) = 1
2. λ = 1
3. −4 and 1
4. a = 3, b = −1
5. 3 (at 1, √2, √3)
6. x = 1/2, 1, 2
7. Exactly one
8. Only at x = 1/2
9. Jump (Type-I non-removable): LHL = −1, RHL = 1, size 2
10. Does not converge
