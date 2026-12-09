# Limits where L'Hospital fails, and the manipulation that cracks them

Companion to `GATE_Limits_Guide.md`. That guide covered routine methods. This one is only about questions where
repeated L'Hospital **loops, gets worse, gives no limit, gives a wrong answer, or can't be applied**, and the
specific rewrite that solves each one.
Every answer below was checked with sympy or numerically (37 worked cases, 10 practice answers, plus numeric checks, all pass).
One sympy result was itself wrong: (n!/nⁿ)^{1/n}. A numeric check confirmed 1/e.

---

## Spot it in 10 seconds: when to stop differentiating

| What you see after one round of L'Hospital | Failure type | Go to |
|---|---|---|
| Same expression comes back, or its reciprocal | **Loop** | §1 |
| Exponentials like e^{−1/x} gain more 1/x factors each round | **Gets worse** | §2 |
| sin, cos of x or of 1/x left over, oscillating | **f′/g′ has no limit** (the limit can still exist) | §3 |
| You didn't check the form first | **Not indeterminate** (L'H gives a wrong answer) | §4 |
| Needs 3 or more rounds with product or chain rule | **Hopeless by hand** → series or factoring | §5 |
| An integral you can't evaluate | **Use FTC (Leibniz rule)** | §6 |
| [x], \|x\|, or anything not differentiable | **L'H not allowed** → squeeze | §7 |
| n → ∞ with Σ, n! or a product | **L'H can't differentiate in n** → Riemann sum / Stolz | §8 |
| ∞ − ∞ with cube roots, logs, or inverse trig | **Factor out x, or substitute t = 1/x** | §9 |
| Two variables | **L'H doesn't exist here** → paths / polar | §10 |

**Rule:** if one round of L'Hospital doesn't make the expression simpler, stop and rewrite.

---

## §1. Loop: L'Hospital gives back the original (or its reciprocal)

Cause: exponentials, roots and sec/tan reproduce themselves when differentiated.
**Fix: divide by the dominant term, or convert to sin/cos.**

**1a.** lim_{x→∞} (eˣ + e⁻ˣ)/(eˣ − e⁻ˣ)
- L'H: → (eˣ − e⁻ˣ)/(eˣ + e⁻ˣ) → original again. Loops forever.
- Fix: divide by eˣ: (1 + e^{−2x})/(1 − e^{−2x}) → **1**

**1b. GATE CE 2020 style:** lim_{x→∞} √(x² + 1)/x (and √(9x²+2020)/(x+7))
- L'H: → x/√(x²+1) → L'H → √(x²+1)/x. Loop.
- Fix: √(x²+1) = |x|·√(1 + 1/x²). As x → +∞ the answer is **1**, so √(9x²+2020)/(x+7) → **3**.
- **Trap:** as x → −∞, |x| = −x, so √(x²+1)/x → **−1**.

**1c.** lim_{x→π/2⁻} tan x / sec x
- L'H: → sec²x/(sec x tan x) = sec x/tan x → L'H → tan x/sec x. Loop.
- Fix: tan x/sec x = sin x → **1**

**1d.** lim_{x→∞} (2ˣ + 3ˣ)/(3ˣ − 2ˣ)
- L'H only multiplies each term by ln 2 or ln 3, so the form never changes.
- Fix: divide by 3ˣ: (1 + (2/3)ˣ)/(1 − (2/3)ˣ) → **1**

**1e.** lim_{x→∞} (3ˣ + 2ˣ)^{1/x}
- Taking ln gives ln(3ˣ + 2ˣ)/x → L'H → (3ˣ ln 3 + 2ˣ ln 2)/(3ˣ + 2ˣ), still ∞/∞, so L'H stalls.
- Fix: factor out 3ˣ: 3·(1 + (2/3)ˣ)^{1/x} → 3·1 = **3**
- General result: (aˣ + bˣ)^{1/x} → **max(a, b)** as x → ∞.

---

## §2. Gets worse: each derivative makes it more complex

Cause: e^{−1/x²} and e^{−1/x} produce more and more 1/x factors when differentiated.
**Fix: substitute t = 1/x or t = 1/x², or move the exponential into the denominator with a positive exponent.**

**2a.** lim_{x→0} e^{−1/x²}/x¹⁰⁰
- L'H: numerator becomes (2/x³)e^{−1/x²}, so the ratio is e^{−1/x²}/(50x¹⁰²), which is worse.
- Fix: t = 1/x², so x¹⁰⁰ = t^{−50}, and the limit becomes t⁵⁰/eᵗ as t → ∞ → **0** (exponential beats any power).

**2b.** lim_{x→0⁺} e^{−1/x}/x
- L'H: → (1/x²)e^{−1/x}, which is worse.
- Fix: flip it to (1/x)/e^{1/x}, put t = 1/x: t/eᵗ → **0**

**2c.** lim_{x→∞} (ln x)¹⁰/x. L'H works here but takes 10 rounds.
- Fix: t = ln x: t¹⁰/eᵗ → **0** in one line.

---

## §3. f′/g′ has no limit, but f/g does

Cause: a bounded oscillating part (sin, cos) survives differentiation. L'Hospital then **gives no answer**. That does not mean the limit doesn't exist.
**Fix: divide by the dominant term, split into a product of known limits, or squeeze.**

**3a. GATE CS 2008:** lim_{x→∞} (x − sin x)/(x + cos x)
- L'H: → (1 − cos x)/(1 − sin x). This oscillates and has no limit, so L'Hospital tells you nothing.
- Fix: divide by x: (1 − (sin x)/x)/(1 + (cos x)/x) → **1**
- Same idea in **GATE CE 2014**: (x + sin x)/x → **1**, and (x + cos x)/(x − sin x) → **1**.

**3b. Classic:** lim_{x→0} x² sin(1/x) / sin x
- L'H: → (2x sin(1/x) − cos(1/x))/cos x. The cos(1/x) term oscillates, so this has no limit.
- Fix: split into a product: (x/sin x)·(x sin(1/x)) → 1·0 = **0** (x sin(1/x) is bounded × 0).

**3c.** lim_{x→∞} x sin x/(x² + 1)
- L'H: → (sin x + x cos x)/(2x), which has no limit.
- Fix, squeeze: |x sin x/(x²+1)| ≤ x/(x²+1) → 0, so the limit is **0**.

---

## §4. Not indeterminate: L'Hospital gives a wrong answer

Cause: L'H was applied (or applied again) when the form was not 0/0 or ∞/∞.
**Fix: plug in before every round.**

**4a.** lim_{x→0} sin x/(1 + cos x). Plugging in gives 0/2 = **0**.
Wrongly applying L'H gives cos x/(−sin x) → ∞. **Wrong.**

**4b.** lim_{x→0} x²/(x² + sin x). This is 0/0, so one round is valid: 2x/(2x + cos x) = 0/1 = **0**.
A second round would give 2/(2 − sin x) = 1. **Wrong**, because 0/1 is not indeterminate.

---

## §5. "Hopeless by hand": series or factoring beats 3–7 rounds of L'Hospital

Cause: nested functions (sin(sin x), tan(tan x)), products like eˣ sin x, or high powers (x⁵) in the denominator.
**Fix A: Taylor series. Expand until the first term that doesn't cancel.**
**Fix B: factor so that the + or − becomes a product. Equivalents (sin x ~ x, etc.) are then allowed.**

**5a. Factoring trick:** lim_{x→0} (tan x − sin x)/x³
- Equivalents applied to the difference give (x − x)/x³ = 0. **Wrong.** L'H takes 3 rounds of messy sec³ terms.
- Fix: tan x − sin x = tan x(1 − cos x), so the limit is x·(x²/2)/x³ = **1/2**.

**5b. GATE ME 2017:** lim_{x→0} (x³ − sin³x)/x⁵. L'H would need 5 rounds.
- Series: sin³x = x³(1 − x²/6 + …)³ = x³ − x⁵/2 + …, so the numerator is x⁵/2 and the limit is **1/2**.

**5c. Nested functions:** lim_{x→0} (tan(tan x) − sin(sin x))/(tan x − sin x)
- Using tan u = u + u³/3 with u = tan x: tan(tan x) = x + 2x³/3 + …
- sin(sin x) = x − x³/3 + …
- Numerator: x³. Denominator: x³/2. The limit is **2**.
- Also: (sin(sin x) − x)/x³ → **−1/3**.

**5d. Products:** lim_{x→0} (eˣ sin x − x − x²)/x³
- eˣ sin x = (1 + x + x²/2)(x − x³/6) = x + x² + x³/3 + …, so the limit is **1/3**.

**5e. Exponential tower:** lim_{x→0} ((1 + x)^{1/x} − e)/x
- L'H needs the derivative of (1 + x)^{1/x}, which produces another 0/0.
- Fix: (1 + x)^{1/x} = e^{ln(1+x)/x} = e^{1 − x/2 + …} = e·(1 − x/2 + …). The limit is **−e/2**.
- Same with t = 1/x: lim_{x→∞} x[(1 + 1/x)ˣ − e] = **−e/2**.

**5f. 1^∞ needing a series inside:** lim_{x→0} (sin x / x)^{1/x²}
- e^{lim (sin x/x − 1)/x²} = e^{lim (−x²/6)/x²} = **e^{−1/6}**.
- Also: lim_{x→0} ((2ˣ + 3ˣ)/2)^{1/x} = e^{(ln 2 + ln 3)/2} = **√6** (the geometric mean).

**5g. Find the constants (ME 2022 type):** find a and b with lim_{x→0} (x(1 + a cos x) − b sin x)/x³ = 1.
- Expand: (1 + a − b)x + (−a/2 + b/6)x³ + …
- The x coefficient must be 0: 1 + a − b = 0.
- The x³ coefficient must be 1: −a/2 + b/6 = 1.
- Solution: **a = −5/2, b = −3/2**. L'H can't do this cleanly.

---

## §6. Integral inside the limit: use the fundamental theorem of calculus

Cause: the integrand has no elementary antiderivative, such as e^{t²}, cos t² or sin√t.
**Fix: L'Hospital combined with the Leibniz rule, d/dx ∫_{a}^{u(x)} f(t)dt = f(u(x))·u′(x). Never integrate.**

**6a.** lim_{x→0} (∫₀^{x²} sin√t dt)/x³
- L'H: numerator derivative = sin(√(x²))·2x = 2x sin x; denominator derivative = 3x².
- So the limit is 2x sin x/(3x²) → **2/3**.

**6b.** lim_{x→∞} (∫₀ˣ e^{t²}dt)² / ∫₀ˣ e^{2t²}dt
- L'H: 2(∫₀ˣ e^{t²})e^{x²}/e^{2x²} = 2∫₀ˣ e^{t²}dt / e^{x²}. This is still ∞/∞.
- L'H again: 2e^{x²}/(2x e^{x²}) = 1/x → **0**.

**6c.** lim_{x→0} (1/x)∫₀ˣ cos t² dt = cos 0 = **1**. This is the average of the integrand, so no work is needed.

---

## §7. Not differentiable: [x], |x|. L'Hospital is not allowed, so squeeze

**7a.** lim_{x→0} x·[1/x], where [·] is the greatest-integer function.
- Use 1/x − 1 < [1/x] ≤ 1/x. Multiply by x > 0: 1 − x < x[1/x] ≤ 1, so the limit is **1**.
- For x < 0 the inequalities flip, but the result is the same.

**7b.** lim_{x→∞} [x]/x = **1**, by the same squeeze.

---

## §8. n → ∞ with sums, products or n!: L'Hospital can't differentiate in n

**Fix A, Riemann sum:** (1/n)Σ_{k=1}^{n} f(k/n) → ∫₀¹ f(x)dx. First pull out 1/n so that k/n appears.
**Fix B, take ln** of a product or n-th root, which turns it into a sum, then use a Riemann sum.
**Fix C, Stolz–Cesàro (the discrete L'Hospital):** lim aₙ/bₙ = lim (aₙ₊₁ − aₙ)/(bₙ₊₁ − bₙ), when bₙ increases to ∞.

| Limit | Rewrite | Answer |
|---|---|---|
| (1² + 2² + … + n²)/n³ | (1/n)Σ(k/n)² → ∫₀¹x² | **1/3** |
| Σ_{k=1}^{n} n/(n² + k²) | (1/n)Σ 1/(1 + (k/n)²) → ∫₀¹ dx/(1+x²) | **π/4** |
| Σ_{k=1}^{n} 1/(n + k) | (1/n)Σ 1/(1 + k/n) → ∫₀¹ dx/(1+x) | **ln 2** |
| (n!/nⁿ)^{1/n} | ln: (1/n)Σ ln(k/n) → ∫₀¹ ln x = −1 | **1/e** |
| (1/n)·((n+1)(n+2)…(2n))^{1/n} | ln: (1/n)Σ ln(1 + k/n) → 2ln2 − 1 | **4/e** |
| (1 + 1/2 + … + 1/n)/ln n | Stolz: (1/(n+1))/ln(1 + 1/n) | **1** |

---

## §9. ∞ − ∞ where the conjugate trick doesn't work

**Fix: factor out the dominant x, then use (1 + u)ⁿ − 1 ~ nu, or substitute t = 1/x to get a t → 0 problem.**

**9a.** lim_{x→∞} (x³ + x²)^{1/3} − x (the cube-root conjugate is ugly)
- = x[(1 + 1/x)^{1/3} − 1] ~ x·(1/(3x)) = **1/3**.

**9b.** lim_{x→∞} x − x² ln(1 + 1/x)
- With t = 1/x this becomes (t − ln(1 + t))/t² = (t²/2)/t² = **1/2**.

**9c. GATE CE 2021:** lim_{x→1} (1/ln x − 1/(x − 1))
- After combining fractions, L'H needs two messy rounds.
- Fix: t = x − 1 gives (t − ln(1 + t))/(t ln(1 + t)) ~ (t²/2)/t² = **0.5**.

**9d. Substitutions that turn x → ∞ (or x → a) into t → 0:**
- x²(1 − cos(1/x)): t = 1/x gives (1 − cos t)/t² = **1/2**.
- x(π/2 − arctan x): use the identity π/2 − arctan x = arctan(1/x), so this is x·arctan(1/x) → **1**.
- lim_{x→1} (1 − x)tan(πx/2): t = 1 − x gives t·cot(πt/2) = t/tan(πt/2) → **2/π**.

---

## §10. Two variables: L'Hospital doesn't exist here

**Fix 1, show the limit does not exist:** find two paths that give different values.
Straight lines are often **not enough**. Pick a path that makes every term the same degree.

- x²y/(x⁴ + y²): along y = mx the value is mx/(x² + m²) → 0 for every m, which looks like the limit is 0.
- But along y = x² (chosen so x⁴ and y² have equal degree) the value is x⁴/(2x⁴) = 1/2.
- So the limit **does not exist**.

**Fix 2, show the limit does exist:** use polar coordinates, x = r cos θ, y = r sin θ.
- x²y²/(x² + y²) = r²cos²θ sin²θ ≤ r² → **0**, whatever θ is.

---

## §11. Derivative definition in disguise (instead of differentiating something messy)

lim_{x→a} (f(x) − f(a))/(x − a) = f′(a). For a ratio of two such differences, divide the top and bottom by (x − a).

- lim_{x→a} (xᵃ − aˣ)/(xˣ − aᵃ) = (a·a^{a−1} − aᵃ ln a)/(aᵃ(1 + ln a)) = **(1 − ln a)/(1 + ln a)**
- Other derivatives you're expected to recognise: (aˣ − aᵃ)/(x − a) → aᵃ ln a (GATE CE 1999), and (xᵃ − 1)/a → ln x as a → 0 (CE 2014).

---

## §12. Product-equivalent shortcut (allowed only inside products)

- lim_{x→0⁺} x^{sin x} = e^{sin x · ln x}. Here sin x ~ x is allowed because it multiplies, so this is e^{x ln x} → e⁰ = **1**.
- Not allowed: replacing sin x by x **inside a sum or difference**. See §5a for how to fix that by factoring.

---

## Practice (one from each failure type; answers below)

1. lim_{x→∞} (5ˣ + 4ˣ)/(5ˣ − 4ˣ)
2. lim_{x→0⁺} e^{−1/x}/x³
3. lim_{x→∞} (2x + sin 3x)/(x − cos x)
4. lim_{x→0} (tan x − sin x)/sin³x
5. lim_{x→0} (∫₀^{x} sin t² dt)/x³
6. lim_{n→∞} Σ_{k=1}^{n} k/(n² + k²)
7. lim_{x→∞} √(x² + 4x) − x
8. lim_{x→0} x³y/(x⁶ + y²) along y = x³ vs y = 0, does the limit exist?
9. lim_{x→∞} (4ˣ + 9ˣ)^{1/x}
10. lim_{x→0} (sin(tan x) − tan(sin x))/x⁷ (hard: needs series to x⁷)

Answers: 1) 1 2) 0 (t = 1/x: t³/eᵗ) 3) 2 4) 1/2 5) 1/3 6) (1/2)ln 2 7) 2 8) along y = x³ the value is 1/2, along y = 0 it is 0, so the limit DNE 9) 9 10) −1/30

---

## Sources
- Where L'Hospital fails (oscillating f′/g′, g′ = 0 near the point, applying it when the form isn't indeterminate): [Lehman example 1](https://www.lehman.cuny.edu/faculty/rbettiol/lehman_teaching/2020mat320/lhospital-example1.pdf), [Lehman example 2](https://www.lehman.cuny.edu/faculty/rbettiol/lehman_teaching/2020mat320/lhospital-example2.pdf), [Wisconsin note](https://people.math.wisc.edu/~jwrobbin/angelic/lHopital.pdf), [TCD note](https://www.maths.tcd.ie/~plutar/LHopital.pdf), [UBC CLP 3.7](https://personal.math.ubc.ca/~CLP/CLP1/clp_1_dc/ssec_3_7_1.html), [GraphicMaths](https://graphicmaths.substack.com/p/limits-that-fail-lhopitals-rule)
- GATE past-paper lists: [Examside](https://questions.examside.com/past-years/gate/gate-ee/engineering-mathematics/calculus) (same path for the other branches)
