# GATE Limits: complete solving guide

One guide for solving every type of limit question, from reading it to checking the answer. It trains five skills:

| Skill | Ask yourself | Where |
|---|---|---|
| 1. Concept | What does this limit mean, and is this rule allowed here? | 1.1, 1.2 |
| 2. Recognise | Which type is it? | 0 |
| 3. Choose | Which method is shortest for this one? | 0, 12.2 |
| 4. Rewrite | Does it need changing first? (Often it doesn't.) | 2 to 8 |
| 5. Finish and check | Any slip? Does the answer make sense? | 1.3, 12 |

New to limits? Start with `Limits_Continuity_Differentiability_From_Zero.md`; this guide is faster and assumes the basics.
This replaces `GATE_Limits_Guide.md` and `GATE_Limits_When_LHospital_Fails.md`.
Every answer was checked with sympy or numerically: about 100 cases, all pass. One sympy result was itself wrong: (n!/nⁿ)^{1/n}. A numeric check confirmed 1/e.
Question sources: GATE past-paper lists for EE, ECE, IN, ME, CE and CS (Examside). "(reconstructed)" means the question was only partly visible on the source page.

---

## 0. Diagnose first: what you see → what to do

**Plug in first.** If you get a number, that is the answer and you don't need this table.

| You see | The obvious method fails because | What to do | § |
|---|---|---|---|
| Difference of two "standard" pieces: e^{x²} − cos x, eˣ − e^{sin x}, aˣ − bˣ | Doesn't match any single standard form | **Add and subtract 1**, or **factor out the common exponential** | 2.1 |
| Product or difference of trig terms: 1 − cos x cos 2x, cos ax − cos bx, sin(π cos²x) | Standard form is hidden | **Trig identity**, or the **add-subtract cos x** trick | 2.2 |
| x → a ≠ 0 with trig | Standard limits are written for → 0 | **Shift: x = a + h** | 2.3 |
| Roots in both numerator and denominator | One conjugate isn't enough | **Double rationalization** or the **binomial equivalent** | 2.4 |
| Two roots of different orders | Conjugate is impossible | (1 + x)^{1/n} − 1 ~ x/n | 2.4 |
| f^g where f → 1 is hidden, e.g. ((x+3)/(x−1))ˣ, (sin x)^{tan x} | Looks like "something^∞" | Rewrite as e^{g(f−1)} | 3 |
| (aˣ + bˣ)^{1/x} | Taking ln and applying L'Hospital stalls | **Factor out the dominant term** | 3 |
| ∞ − ∞ with logs, cube roots, inverse trig, 1/x² − 1/sin²x | No conjugate exists | **Factor out x / t = 1/x / series** | 4 |
| L'Hospital loops, gets worse, or oscillates | — | Divide by the dominant term / substitute / squeeze | 5 |
| ∫ you can't evaluate | — | **Leibniz rule (FTC)** | 6 |
| [x], {x}, \|x\|, e^{1/x}, tan⁻¹(1/x) | Left and right limits differ, or it isn't differentiable | **One-sided limits + squeeze** | 7 |
| Σ, Π, n!, recurrence as n → ∞ | Can't differentiate in n | **Riemann sum / ln / Stolz / telescoping / fixed point** | 8 |
| f(x) = lim_{n→∞} (…) | A different function in each region | **Case-split on \|x\| < 1, = 1, > 1** | 8.6 |
| Continuity or differentiability at a point | — | Check left limit = right limit = f(a); for the derivative, use the definition | 9 |
| f(x, y) | No L'Hospital in two variables | **Matched-degree path / polar** | 10 |
| sF(s), sinc, e^{jωx} (EE core subjects) | The theorems have conditions | **Check the conditions first** | 11 |

**Universal rule:** if a step doesn't make the expression simpler, stop and rewrite. Never use an equivalent (sin x ~ x) **inside + or −**. Only use them on factors.

---

## 1. Concept and core toolkit

### 1.1 What a limit is
- lim_{x→a} f(x) = L means f(x) gets as close to L as you like when x is close enough to a. **The value at a itself doesn't matter.**
- It exists only if the left and right limits are equal and finite. At x → ∞ there is only one side.
- 0/0, ∞/∞, 0·∞, ∞ − ∞, 1^∞, 0⁰ and ∞⁰ are unclear because the answer depends on **which part wins**. Everything else can be read off: 5/∞ = 0; 5/0 is ±∞ or doesn't exist (check the sign on each side); bounded × 0 = 0.

### 1.2 When each rule is allowed

| Rule | Allowed only if | If you ignore it |
|---|---|---|
| lim(f + g), lim(f·g) = separate limits | both separate limits exist and are finite | ∞ − ∞ or 0·∞ by accident |
| L'Hospital | the form is 0/0 or ∞/∞, **and** the new limit exists | sin x/(1 + cos x) at 0: you get ∞, but the answer is 0 |
| Replace sin x by x, and so on | the part is multiplied or divided, and it goes to 0 | (tan x − sin x)/x³: you get 0, but the answer is 1/2 |
| e^{lim g(f − 1)} | f → 1 and g → ∞ | wrong for (3ˣ + 2ˣ)^{1/x} |
| Squeeze | both outer limits are equal | you know only a range |
| Solving L = g(L) for a sequence | the sequence really settles | xₙ₊₁ = 2xₙ + 1 from x₀ = 0 gives L = −1, but it goes to ∞ |
| Final value theorem | all poles of sF(s) are in the open left half-plane | EC 2024, the option (A) trap |
| Two paths agree, so the limit exists | **never** enough; you need every path | x²y/(x⁴ + y²) |

### 1.3 One solution with all five steps
lim_{x→0} (1 − cos 2x)/(x ln(1 + 3x))
1. **Understand:** a value, x → 0. No |x| or [x], so one calculation covers both sides.
2. **Type:** 0/0 with cos and ln.
3. **Choose:** L'Hospital is allowed, but the bottom is a product and grows. Every part is multiplied or divided, so equivalents are allowed too, and shorter.
4. **Carry through:** (2x)²/2 = 2x² on top, x·3x = 3x² below: **2/3**. *Usual slip:* (2x)² written as 2x².
5. **Check:** x = 0.01 gives 0.677 and x = 0.001 gives 0.668. Heading to 0.667 ✓

### 1.4 Standard results

**Standard limits (□ → 0):** sin □/□, tan □/□, (e^□ − 1)/□, ln(1 + □)/□ all → 1. (1 − cos □)/□² → 1/2. (a^□ − 1)/□ → ln a.
((1 + □)ⁿ − 1)/□ → n. (1 + □)^{1/□} → e. (xⁿ − aⁿ)/(x − a) → naⁿ⁻¹.

**Series (x → 0):**
- eˣ = 1 + x + x²/2 + x³/6
- sin x = x − x³/6 + x⁵/120
- cos x = 1 − x²/2 + x⁴/24
- tan x = x + x³/3 + 2x⁵/15
- ln(1 + x) = x − x²/2 + x³/3
- (1 + x)ⁿ = 1 + nx + n(n−1)x²/2
- tan⁻¹x = x − x³/3
- sin⁻¹x = x + x³/6

**Growth order (slow → fast):** ln x ≪ xᵖ ≪ aˣ ≪ x! ≪ xˣ.  **1^∞:** lim f^g = e^{lim g(f − 1)}.  **0^0 and ∞^0:** e^{lim g ln f}.

---

## 2. Forcing a standard form

### 2.1 Add and subtract, or factor out the common piece
**(a) Add and subtract 1 to split into two standard limits.**
- lim_{x→0} (e^{x²} − cos x)/x² = (e^{x²} − 1)/x² + (1 − cos x)/x² = 1 + 1/2 = **3/2**
- lim_{x→0} (3ˣ − 2ˣ)/x = (3ˣ − 1)/x − (2ˣ − 1)/x = ln 3 − ln 2 = **ln(3/2)**

**(b) Factor out the common exponential.**
- lim_{x→0} (eˣ − e^{sin x})/(x − sin x) = e^{sin x}·(e^{x − sin x} − 1)/(x − sin x)
- With □ = x − sin x → 0, this is 1·1 = **1**. No series needed.

### 2.2 Trig manipulations
**(a) Add and subtract inside a product.**
- 1 − cos x cos 2x = (1 − cos x) + cos x(1 − cos 2x)
- So lim_{x→0} (1 − cos x cos 2x)/x² = 1/2 + 1·(4/2) = **5/2**

**(b) Product-to-sum formula.**
- cos ax − cos bx = 2 sin((a+b)x/2) sin((b−a)x/2), so lim_{x→0} (cos ax − cos bx)/x² = **(b² − a²)/2**
- Example: (cos x − cos 3x)/x² = **4**

**(c) Use periodicity to move the argument to 0.**
- lim_{x→0} sin(π cos²x)/x²: here π cos²x → π, not 0, so sin u/u doesn't apply directly.
- sin(π cos²x) = sin(π − π sin²x) = sin(π sin²x) ~ π sin²x ~ πx², so the limit is **π**.

**(d) Combine into a single sine.**
- sin x − cos x = √2 sin(x − π/4), so lim_{x→π/4} (sin x − cos x)/(x − π/4) = **√2**

### 2.3 Shift x → a to h → 0
- lim_{x→π/2} (1 − sin x)/(π/2 − x)²: put x = π/2 − h. Then (1 − cos h)/h² = **1/2**
- lim_{x→1} (1 − x)tan(πx/2): put x = 1 − t. Then t·cot(πt/2) = t/tan(πt/2) → **2/π**
- lim_{x→π} sin x/(π − x) = sin(π − x)/(π − x) = **1**

### 2.4 Roots
**(a) Double rationalization** (when both the numerator and the denominator have roots):
- lim_{x→4} (2 − √x)/(3 − √(2x+1)) = [(4 − x)(3 + √(2x+1))]/[(2 + √x)(8 − 2x)]
- = [(4 − x)·6]/[4·2(4 − x)] = **3/4**

**(b) Binomial equivalent** (roots of different orders, where no conjugate exists):
- lim_{x→0} (∛(1+x) − ∜(1+x))/x = 1/3 − 1/4 = **1/12**

### 2.5 Factoring turns a difference into a product, so equivalents become legal
- lim_{x→0} (tan x − sin x)/x³. Applying equivalents directly gives (x − x)/x³ = 0. **Wrong.**
- tan x − sin x = tan x(1 − cos x), so the limit is x·(x²/2)/x³ = **1/2**
- Same idea: (tan x − sin x)/sin³x = **1/2**

---

## 3. Exponential forms

**Hidden 1^∞: check whether the base → 1.**
- lim_{x→∞} ((x+3)/(x−1))ˣ: the base → 1, so it's e^{x·(4/(x−1))} = **e⁴**
- lim_{x→0} (1 + sin x)^{cot x} = e^{sin x·cot x} = e^{cos x} → **e**
- lim_{x→π/2} (sin x)^{tan x} = e^{tan x(sin x − 1)}. Put x = π/2 − h: (cos h − 1)/tan h → 0, so the answer is **1**
- lim_{x→0} (sin x/x)^{1/x²} = e^{(−x²/6)/x²} = **e^{−1/6}** (series inside the exponent)
- lim_{x→0} ((2ˣ + 3ˣ)/2)^{1/x} = e^{(ln 2 + ln 3)/2} = **√6**, the geometric mean. In general ((aˣ + bˣ)/2)^{1/x} → √(ab).

**Base doesn't → 1: just plug in.** lim f^g = (lim f)^{lim g} when lim f > 0 and both limits are finite. Don't waste time taking ln.

**Dominant term inside a power:**
- lim_{x→∞} (3ˣ + 2ˣ)^{1/x} = 3(1 + (2/3)ˣ)^{1/x} → **3**
- In general (aˣ + bˣ)^{1/x} → **max(a, b)**. With ln and L'Hospital you'd get (3ˣ ln 3 + 2ˣ ln 2)/(3ˣ + 2ˣ), which is still ∞/∞.

---

## 4. ∞ − ∞ beyond the conjugate

- **Square root, a quick result:** √(x² + bx + c) − x → **b/2**. This is IN 2016 (√(n²+n) − √(n²+1) → **1/2**) and ME 2016 (**1/2**).
- **Cube root:** (x³ + x²)^{1/3} − x = x[(1 + 1/x)^{1/3} − 1] ~ x·1/(3x) = **1/3**
- **Log:** x − x² ln(1 + 1/x). With t = 1/x this is (t − ln(1 + t))/t² = **1/2**
- **Reciprocals (GATE CE 2021):** lim_{x→1} (1/ln x − 1/(x − 1)). With t = x − 1: (t − ln(1+t))/(t ln(1+t)) ~ (t²/2)/t² = **0.5**
- **Reciprocals of squares:** lim_{x→0} (1/x² − 1/sin²x) = (sin²x − x²)/(x² sin²x).
  sin²x = x² − x⁴/3 + …, so the limit is (−x⁴/3)/x⁴ = **−1/3**.
- **Inverse trig identity:** π/2 − tan⁻¹x = tan⁻¹(1/x), so x(π/2 − tan⁻¹x) = x·tan⁻¹(1/x) → **1**
- **t = 1/x:** x²(1 − cos(1/x)) = (1 − cos t)/t² = **1/2**. Also EE 1995 (reconstructed): x sin(1/x) → **1** as x → ∞, but → **0** as x → 0.

---

## 5. When L'Hospital fails

| Failure | Example | What L'Hospital does | Fix | Answer |
|---|---|---|---|---|
| **Loops** | (eˣ + e⁻ˣ)/(eˣ − e⁻ˣ), x → ∞ | Flips between the expression and its reciprocal | Divide by eˣ | **1** |
| Loops (GATE CE 2020 type) | √(x²+1)/x, √(9x²+2020)/(x+7) | x/√(x²+1) ↔ √(x²+1)/x | Take \|x\| out of the root | **1**, **3** (x → −∞ gives **−1**) |
| Loops | tan x/sec x, x → π/2⁻ | sec x/tan x ↔ tan x/sec x | It equals sin x | **1** |
| Loops | (2ˣ + 3ˣ)/(3ˣ − 2ˣ) | Only adds ln factors | Divide by 3ˣ | **1** |
| **Gets worse** | e^{−1/x²}/x¹⁰⁰, x → 0 | Each round adds more 1/x powers | t = 1/x²: t⁵⁰/eᵗ | **0** |
| Gets worse | e^{−1/x}/x, x → 0⁺ | (1/x²)e^{−1/x} | Rewrite as (1/x)/e^{1/x}, then t = 1/x | **0** |
| **f′/g′ has no limit** (GATE CS 2008) | (x − sin x)/(x + cos x), x → ∞ | (1 − cos x)/(1 − sin x) oscillates | Divide by x | **1** |
| f′/g′ has no limit | x² sin(1/x)/sin x, x → 0 | cos(1/x) term oscillates | (x/sin x)·(x sin(1/x)) | **0** |
| f′/g′ has no limit | x sin x/(x² + 1), x → ∞ | (sin x + x cos x)/2x | Squeeze: ≤ x/(x²+1) | **0** |
| **Not indeterminate** | sin x/(1 + cos x), x → 0 | Gives ∞ (**wrong**) | Plug in: 0/2 | **0** |
| Applied once too often | x²/(x² + sin x), x → 0 | Second round gives 1 (**wrong**) | After the first round it is 0/1 | **0** |
| **Hopeless by hand** | (x³ − sin³x)/x⁵ | Needs 5 rounds | sin³x = x³ − x⁵/2 | **1/2** |
| Hopeless | (tan(tan x) − sin(sin x))/(tan x − sin x) | Needs 7 rounds | Series: x³ over x³/2 | **2** |
| Hopeless | (eˣ sin x − x − x²)/x³ | Product rule 3 times | eˣ sin x = x + x² + x³/3 | **1/3** |
| Hopeless | ((1+x)^{1/x} − e)/x | Derivative of a variable power, then another 0/0 | e^{ln(1+x)/x} = e(1 − x/2 + …) | **−e/2** |
| Hopeless | (sin(tan x) − tan(sin x))/x⁷ | 7 rounds | Series to x⁷ | **−1/30** |

**Find the constants** (ME 2022 type): choose a and b so that lim_{x→0} (x(1 + a cos x) − b sin x)/x³ = 1.
- Expand: (1 + a − b)x + (−a/2 + b/6)x³ + …
- The x coefficient must be 0 and the x³ coefficient must be 1.
- This gives **a = −5/2, b = −3/2**.

---

## 6. Integral inside the limit: Leibniz rule (never integrate)

The Leibniz rule: d/dx ∫_{a}^{u(x)} f(t) dt = f(u)·u′.
- lim_{x→0} (∫₀^{x²} sin√t dt)/x³: by L'Hospital this is 2x sin x/(3x²) = **2/3**
- lim_{x→0} (∫₀ˣ sin t² dt)/x³ = sin x²/(3x²) = **1/3**
- lim_{x→∞} (∫₀ˣ e^{t²}dt)²/∫₀ˣ e^{2t²}dt: first round gives 2∫₀ˣ e^{t²}dt/e^{x²}, then 1/x, so the limit is **0**
- (1/x)∫₀ˣ cos t² dt → the integrand at 0 = **1** (it's an average)
- **Improper integral trap (IN 2005):** ∫_{−1}^{1} dx/x² **diverges** because of the singularity at 0. Blindly plugging in the limits gives −2, which is wrong.

---

## 7. Non-smooth functions and one-sided traps

| Limit | Left (x → 0⁻) | Right (x → 0⁺) | Result |
|---|---|---|---|
| (e^{1/x} − 1)/(e^{1/x} + 1) | −1 (e^{1/x} → 0) | 1 (divide by e^{1/x}) | **DNE** |
| tan⁻¹(1/x) | −π/2 | π/2 | **DNE** |
| \|x\|/x | −1 | 1 | **DNE** |
| **[sin x / x]** | 0 | 0 | **0**, not 1, because sin x/x is just below 1 |
| **[tan x / x]** | 1 | 1 | **1**, because tan x/x is just above 1 |
| x·[1/x] | 1 | 1 | **1** (squeeze: 1/x − 1 < [1/x] ≤ 1/x) |
| [x]/x as x → ∞ | — | — | **1** (squeeze) |

Rules:
- For the greatest-integer function [f(x)], first decide whether f approaches its limit **from above or below**.
- e^{1/x}, tan⁻¹(1/x), |x|/x and [x] at integers are the usual "DNE" answers, so always check both sides at those points.

---

## 8. Sequences, sums and products (n → ∞)

### 8.1 Riemann sums: pull out 1/n so that k/n appears
| Limit | Rewrite | Answer |
|---|---|---|
| (1² + … + n²)/n³ | (1/n)Σ(k/n)² → ∫₀¹x² | **1/3** |
| Σ n/(n² + k²) | (1/n)Σ 1/(1 + (k/n)²) | **π/4** |
| Σ k/(n² + k²) | (1/n)Σ (k/n)/(1 + (k/n)²) → ∫₀¹ x/(1+x²) | **(ln 2)/2** |
| Σ 1/(n + k) | ∫₀¹ dx/(1+x) | **ln 2** |

### 8.2 Products or n-th roots: take ln, then use a Riemann sum
- (n!/nⁿ)^{1/n}: ln = (1/n)Σ ln(k/n) → ∫₀¹ ln x = −1, so the limit is **1/e**
- (1/n)((n+1)(n+2)…(2n))^{1/n}: ln → ∫₀¹ ln(1+x) = 2 ln 2 − 1, so the limit is **4/e**
- (nⁿ/n!)^{1/n} → **e**. Cauchy's ratio–root rule gives this fast: lim aₙ^{1/n} = lim aₙ₊₁/aₙ when the latter exists.

### 8.3 Stolz–Cesàro (the discrete version of L'Hospital)
- lim aₙ/bₙ = lim (aₙ₊₁ − aₙ)/(bₙ₊₁ − bₙ), when bₙ increases to ∞
- Example: (1 + 1/2 + … + 1/n)/ln n → (1/(n+1))/ln(1 + 1/n) → **1**

### 8.4 Telescoping
- Σ_{k=1}^{n} 1/(k(k+1)) = Σ(1/k − 1/(k+1)) = 1 − 1/(n+1), which → **1**
- Π_{k=2}^{n} (1 − 1/k²) = Π (k−1)(k+1)/k² = (n+1)/(2n), which → **1/2**
- Π_{k=1}^{n} cos(x/2ᵏ) = sin x/(2ⁿ sin(x/2ⁿ)), which → **sin x / x**. This uses sin 2θ = 2 sin θ cos θ repeatedly.

### 8.5 Recursive sequences: solve for the fixed point (check monotone and bounded first)
- x₁ = 0, xₙ₊₁ = √(2 + xₙ). The limit L satisfies L = √(2 + L), so L² − L − 2 = 0 and **L = 2**. Reject −1 because every term is ≥ 0.
- xₙ₊₁ = (xₙ + 2/xₙ)/2 (Newton's method) → **√2**

### 8.6 Functions defined by a limit (CE 2004 type)
- f(x) = lim_{n→∞} x^{2n}/(1 + x^{2n}) is **0 for |x| < 1, 1/2 at |x| = 1, and 1 for |x| > 1**. So f is discontinuous at x = ±1.
- lim_{n→∞} (1 + x/n)ⁿ = **eˣ**
- lim_{n→∞} xⁿ is **0 for |x| < 1, 1 at x = 1, and DNE at x = −1 and for |x| > 1**

---

## 9. Continuity and differentiability traps

- **Continuous at a** ⇔ lim_{x→a⁻} f = lim_{x→a⁺} f = f(a).
  - Removable discontinuity: the limit exists but ≠ f(a), or f(a) is undefined. Example: EE 2010, sin t/t at t = 0.
  - Jump discontinuity: the left and right limits differ.
- **Differentiable ⇒ continuous, but not the other way round** (ECE 2016). |x| is continuous but not differentiable at 0. x|x| **is** differentiable at 0, with derivative 0.
- **The xⁿ sin(1/x) ladder** (with f(0) = 0): **continuous if n > 0, differentiable if n > 1, f′ continuous if n > 2.**
  Proof of the middle step: f′(0) = lim_{h→0} hⁿ⁻¹ sin(1/h), which is 0 when n > 1.
- **At a breakpoint, find the derivative from the definition**, not by differentiating each piece and comparing, unless the function is continuous there.
- **"Find λ so that f is continuous"** (CE 2011, CS 2026): find the limit with any of the methods above and set it equal to f(a).
- **Composite functions g(h(x))** (EE 2017): find where h(x) lands on a breakpoint of g, and check those x values.

**Which method, full solutions and checks** for these topics are in `Limits_Continuity_Differentiability_From_Zero.md`: 7.10 and 7.11 (continuity), 8.8 and 8.9 (differentiability), 9.6 to 9.8 (mean value theorems).

---

## 10. Two variables

- **To show the limit does not exist:** find two paths that give different values. **Straight lines are not enough.**
  - x²y/(x⁴ + y²): along every line y = mx the value → 0.
  - Along y = x² (chosen so x⁴ and y² have **equal degree**) the value is **1/2**. So the limit **does not exist**.
  - Same idea: x³y/(x⁶ + y²) along y = x³ gives 1/2, but along y = 0 gives 0, so it is **DNE**.
- **To show the limit exists:** use polar coordinates, x = r cos θ, y = r sin θ.
  - x²y²/(x² + y²) = r²cos²θ sin²θ ≤ r² → **0**.
  - For xy/(x² + y²) the value along y = kx is k/(1 + k²), which depends on k, so it is **DNE**.

---

## 11. Limits inside EE core subjects

- **Final value theorem:** lim_{t→∞} f(t) = lim_{s→0} sF(s), but **only if every pole of sF(s) is in the open left half-plane.**
  - F = 1/(s(s+2)) gives **1/2**, which is correct: f = (1 − e^{−2t})/2.
  - F = 1/(s − 2) gives 0, but f = e^{2t} → ∞. The theorem is **invalid** here.
  - F = 1/(s² + 1) gives 0, but f = sin t oscillates. **Invalid** again.
- **Initial value theorem:** f(0⁺) = lim_{s→∞} sF(s). It needs F to be strictly proper.

**Real GATE EC questions** (from `EC_Limits_Questions.md`, every answer checked with sympy):

| Paper | Question | Manipulation | Answer |
|---|---|---|---|
| EC 2024 (1 mark) | Unity feedback, G = 6/(s(s+1)(s+2)), unit step input: find lim e(t) | **Trap.** The naive final value theorem gives 0, which is option A. But the characteristic polynomial s³ + 3s² + 2s + 6 = (s² + 2)(s + 3) has poles at ±j√2, so the theorem doesn't apply | **(D) e(t) is oscillatory, so the limit does not exist** |
| EC 2010 (2 marks) | f = L⁻¹[(3s+1)/(s³ + 4s² + (K−3)s)], lim f = 1; find K | sF(s) at s = 0 is 1/(K−3) = 1. Check: the poles of s² + 4s + 1 are −2 ± √3, both in the left half-plane, so the theorem is valid | **K = 4** |
| EC 2017 (1 mark) | ẋ₁ = 0, ẋ₂ = −9x₂ + 45u, zero initial state: find lim √(x₁² + x₂²) | x₁ stays at 0, and x₂ → 45/9 | **5** |
| EC 2017 (2 marks) | H = 1/s, input sin t/(πt)·u(t): find y(∞) | 1/s is an integrator, so y(∞) = ∫₀^∞ sin t/(πt) dt = (1/π)(π/2) (the Dirichlet integral) | **0.5** |
| EC 2022 (2 marks) | y = e⁻ᵗu(t) convolved with (u(t) − u(t−2)): find lim y | For t > 2, y = ∫_{t−2}^{t} e^{−τ}dτ = (e² − 1)e⁻ᵗ → 0. Or by the final value theorem: sY(s) → 0 | **0.0** |
- **sinc:** lim_{ω→0} sin(ωT/2)/(ω/2) = **T**. This is the DC value of a rectangular pulse's spectrum.
- **Complex exponentials (IN 1999):** 1 − e^{−jax} ~ jax.
  So lim_{x→0} (1/10)(1 − e^{−j5x})/(1 − e^{−jx}) = (1/10)·5 = **0.5**.
  The equivalents work for complex arguments too.

---

## 12. Stuck, exam tactics and trap checklist

### 12.1 The ladder: what to do when you aren't getting the answer
1. **Read again.** Which letter moves? To 0, to a, or to ∞? One-sided? Is [ ] a bracket or the greatest integer?
2. **Plug in.** Is it really indeterminate?
3. **Name the type** with the table in §0.
4. **Switch method** (12.2) if two lines haven't made it shorter.
5. **Use the options:** sign, size, easy numbers for letters.
6. **Calculator** (12.3, item 1). Then choose, mark for review and move on.

### 12.2 This stalls → switch to

| This stalls | Try next | Then |
|---|---|---|
| Factoring | L'Hospital | (xⁿ − aⁿ)/(x − a) formula |
| Conjugate | take x out and use (1 + u)ⁿ − 1 ~ nu | t = 1/x and series |
| Equivalents give 0 from a cancellation | series, with more terms | factor first (§2.5) |
| L'Hospital loops | divide by the biggest term | t = 1/x |
| L'Hospital grows every round | series | take out factors with a normal limit |
| L'Hospital's result oscillates | divide by x, squeeze | — |
| ln of a power stalls | take the dominant term out | power × (base − 1) |
| Left and right disagree | nothing to fix: the limit does not exist | — |
| Lines y = mx all agree | a curve that matches the degrees | polar form |

### 12.3 Tactics and traps

1. **Calculator check:** put x = 0.001 and x = −0.001 (or 10⁴) into the GATE virtual calculator, in **radian** mode.
   It's unreliable for 1^∞ forms and slowly converging limits. Use 10⁶ for those.
2. **Plug in first.** Many GATE "limits" aren't indeterminate at all.
3. **Equivalents only on factors.** Inside a sum or difference, use a series or factor first (§2.5).
4. **Check both sides** at points involving |x|, [x], e^{1/x}, tan⁻¹(1/x), or a piecewise definition.
5. **√(x²) = |x|.** The sign flips as x → −∞.
6. **NAT values:** e² = 7.389, e⁻² = 0.135, e^{−1/2} = 0.607, 1/e = 0.368, 4/e = 1.472, ln 2 = 0.693, 108/7 = 15.43, π/4 = 0.785, 2/π = 0.637.

---

## 13. GATE past-paper index (question → trick → answer)

| Paper | Limit | Trick | Answer |
|---|---|---|---|
| EE 1997 | sin(mθ)/θ | standard | m |
| EE 2010 | sin t/t at 0 | removable | limit 1 |
| EE 1995 (reconstructed) | x sin(1/x), x → ∞ | t = 1/x | 1 |
| ECE 2007 | sin(θ/2)/θ | standard | 1/2 |
| ECE 2014 (reconstructed) | (1 + 1/x)ˣ | 1^∞ | e |
| IN 2016 | √(n²+n) − √(n²+1) | b/2 result | 1/2 |
| IN 1999 | (1/10)(1 − e^{−j5x})/(1 − e^{−jx}) | complex equivalents | 0.5 |
| ME 2016 | ln(1+4x)/(e^{3x} − 1) | equivalents | 4/3 |
| ME 2016 (reconstructed) | √(x²+x−1) − x | b/2 result | 1/2 |
| ME 2015 Set 3, Q.26 | −sin x/(2 sin x + x cos x) | equivalents | −1/3 |
| ME 2015 | (1 − cos x²)/(2x⁴) | standard | 1/4 |
| ME 2014 | (e^{2x} − 1)/sin 4x | equivalents | 1/2 |
| ME 2014 Set 1, Q.2 | (x − sin x)/(1 − cos x) | series | 0 |
| ME 2012 | (1 − cos x)/x² | standard | 1/2 |
| ME 2008 | (x^{1/3} − 2)/(x − 8) | (xⁿ − aⁿ)/(x − a) | 1/12 |
| ME 2007 | (eˣ − 1 − x − x²/2)/x³ | series | 1/6 |
| ME 2017 Set 1, Q.2 | (x³ − sin x)/x | split | −1 |
| CE 2021 | x ln x/(1 + x²), x → ∞ | growth order | 0 |
| CE 2021 | 1/ln x − 1/(x − 1), x → 1 | t = x − 1, series | 0.5 |
| CE 2020 (reconstructed) | (x² − 5x + 4)/(4x² + 2x) | leading coefficients | 0.25 |
| CE 2020 (reconstructed) | √(9x² + 2020)/(x + 7) | take \|x\| out (L'Hospital loops) | 3 |
| CE 2017 | tan x/(x² − x) | equivalents | −1 |
| CE 2015 | (1 + 1/x)^{2x} | 1^∞ | e² |
| CE 2014 | (x + sin x)/x | divide by x (L'Hospital oscillates) | 1 |
| CE 2014 | (xᵃ − 1)/a, a → 0 | standard | ln x |
| CE 2010 (reconstructed) | sin(2x/3)/x | standard | 2/3 |
| CE 1999 | (aˣ − aᵃ)/(x − a) | derivative definition | aᵃ ln a |
| CS 2019 | (x⁴ − 81)/(2x² − 5x − 3), x → 3 | factor or L'Hospital | 108/7 |
| CS 2017 | (x⁷ − 2x⁵ + 1)/(x³ − 3x² + 2), x → 1 | L'Hospital | 1 |
| CS 2016 | sin(x − 4)/(x − 4) | shift | 1 |
| CS 2015 | x^{1/x}, x → ∞ | e^{ln x/x} | 1 |
| CS 2015 | (1 + x²)e⁻ˣ | growth order | 0 |
| CS 2010 (reconstructed) | (1 − 1/n)^{2n} | 1^∞ | e⁻² |
| CS 2008 | (x − sin x)/(x + cos x) | divide by x (L'Hospital oscillates) | 1 |
| EC 2024 | lim e(t), G = 6/(s(s+1)(s+2)) | final value theorem invalid (poles ±j√2) | oscillatory, DNE |
| EC 2010 | final value of (3s+1)/(s³+4s²+(K−3)s) = 1 | final value theorem + stability check | K = 4 |
| EC 2017 | state-space lim of the norm | steady state 45/9 | 5 |
| EC 2017 | integrator, input sin t/(πt) | Dirichlet integral | 0.5 |
| EC 2022 | lim of e⁻ᵗu(t) convolved with a 2-second pulse | decays | 0 |

---

## 14. Mixed practice (answers below)

1. lim_{x→0} (e^{x²} − cos x)/x²
2. lim_{x→0} (1 − cos x cos 2x)/x²
3. lim_{x→0} sin(π cos²x)/x²
4. lim_{x→4} (2 − √x)/(3 − √(2x+1))
5. lim_{x→∞} ((x+3)/(x−1))ˣ
6. lim_{x→π/2} (sin x)^{tan x}
7. lim_{x→0} (1/x² − 1/sin²x)
8. lim_{x→∞} (5ˣ + 4ˣ)/(5ˣ − 4ˣ)
9. lim_{x→0⁺} e^{−1/x}/x³
10. lim_{x→∞} (2x + sin 3x)/(x − cos x)
11. lim_{x→0} (∫₀ˣ sin t² dt)/x³
12. lim_{x→0} [sin x/x], and lim_{x→0} [tan x/x]
13. lim_{n→∞} Σ_{k=1}^{n} k/(n² + k²)
14. lim_{n→∞} Π_{k=2}^{n} (1 − 1/k²)
15. Is lim_{x→0} (e^{1/x} − 1)/(e^{1/x} + 1) defined?
16. Does lim_{(x,y)→(0,0)} x³y/(x⁶ + y²) exist?
17. lim_{x→∞} (4ˣ + 9ˣ)^{1/x}
18. lim_{x→0} (sin(tan x) − tan(sin x))/x⁷
19. Final value of f(t) for F(s) = 1/(s(s+2)), and for F(s) = 1/(s − 2)
20. lim_{x→0} (eˣ − e^{sin x})/(x − sin x)

**Answers and methods** (say the type and the method before you look):

| Q | Answer | § | Type and method |
|---|---|---|---|
| 1 | **3/2** | 2.1 | 0/0, two different functions: add and subtract 1. (e^{x²} − 1)/x² + (1 − cos x)/x² = 1 + 1/2 |
| 2 | **5/2** | 2.2 | 0/0, a product of cosines: 1 − cos x cos 2x = (1 − cos x) + cos x(1 − cos 2x), so 1/2 + 4/2 |
| 3 | **π** | 2.2 | The inside goes to π, not 0: sin(π cos²x) = sin(π sin²x) ~ πx². **Trap:** writing sin u ~ u with u → π |
| 4 | **3/4** | 2.4 | 0/0, roots above and below: conjugate of both. 6/(4·2). L'Hospital also takes one round: (−1/4)/(−1/3) |
| 5 | **e⁴** | 3 | Base → 1, power → ∞: x·((x+3)/(x−1) − 1) = 4x/(x−1) → 4. **Trap:** answering 1 |
| 6 | **1** | 3 | 1^∞: tan x(sin x − 1), with x = π/2 − h, is (cos h − 1)/tan h → 0, so e⁰ |
| 7 | **−1/3** | 4 | ∞ − ∞: one fraction, then sin²x = x² − x⁴/3. **Trap:** sin x ~ x gives 0 |
| 8 | **1** | 5 | ∞/∞, L'Hospital loops: divide by 5ˣ. (4/5)ˣ → 0 |
| 9 | **0** | 5 | t = 1/x gives t³/eᵗ, and eᵗ wins |
| 10 | **2** | 5 | sin 3x and cos x are bounded: divide by x, (2 + 0)/(1 − 0). L'Hospital oscillates |
| 11 | **1/3** | 6 | 0/0 with an integral: Leibniz, sin x²/(3x²) |
| 12 | **0 and 1** | 7 | sin x/x is just below 1, tan x/x just above 1. No calculation, only the direction |
| 13 | **(ln 2)/2** | 8.1 | Pull out 1/n: ∫₀¹ x/(1+x²) dx |
| 14 | **1/2** | 8.4 | Telescoping: the product is (n+1)/(2n) |
| 15 | **No: the right limit is 1 and the left is −1** | 7 | e^{1/x} → ∞ on the right and → 0 on the left, so do both sides |
| 16 | **No: along y = x³ it's 1/2, along y = 0 it's 0** | 10 | Match the degrees: y = x³ makes both bottom terms x⁶ |
| 17 | **9** | 3 | Take 9ˣ out: 9(1 + (4/9)ˣ)^{1/x}. **Trap:** this is ∞⁰, not 1^∞ |
| 18 | **−1/30** | 5 | 0/0 with x⁷ below: series to x⁷. In the exam, use the options or leave it for last |
| 19 | **1/2; for 1/(s − 2) the theorem is invalid because the pole is in the RHP** | 11 | Check the poles **before** using sF(s): −2 is fine, +2 isn't |
| 20 | **1** | 2.1 | Take e^{sin x} out: (e^u − 1)/u with u = x − sin x → 0 |

---

## Sources
- GATE past-paper lists: [Examside EE calculus](https://questions.examside.com/past-years/gate/gate-ee/engineering-mathematics/calculus) (same path for gate-ece, gate-in, gate-me, gate-ce; for CS use gate-cse/discrete-mathematics/calculus)
- Syllabus: [GATE 2026 XE](https://gate2026.iitg.ac.in/doc/GATE2026_Syllabus/XE-2026_Combined_Syllabus.pdf), [GATE 2027 EE](https://gate2027.iitm.ac.in/static/doc/GATE2027_Syllabus/EE_GATE2027_Syllabus.pdf)
- Where L'Hospital fails: [Lehman 1](https://www.lehman.cuny.edu/faculty/rbettiol/lehman_teaching/2020mat320/lhospital-example1.pdf), [Lehman 2](https://www.lehman.cuny.edu/faculty/rbettiol/lehman_teaching/2020mat320/lhospital-example2.pdf), [Wisconsin](https://people.math.wisc.edu/~jwrobbin/angelic/lHopital.pdf), [TCD](https://www.maths.tcd.ie/~plutar/LHopital.pdf), [UBC CLP 3.7](https://personal.math.ubc.ca/~CLP/CLP1/clp_1_dc/ssec_3_7_1.html), [GraphicMaths](https://graphicmaths.substack.com/p/limits-that-fail-lhopitals-rule)
- Practice sets: [GATE Overflow limits](https://gateoverflow.in/tag/limits), [Testbook GATE calculus](https://testbook.com/questions/gate-calculus-questions--63a3fc4f62544a6a7ad5b0bb)
