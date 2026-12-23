# Limits: full revision (Lectures 3 and 4 plus the complete guide)

Sources: `Lectures/Engineering Mathematics/Lecture 3/short_notes.md`, `Lecture 4/short_notes.md`, `Strategy/Subjects/Engineering_Maths/GATE_Limits_Complete_Guide.md`. For the same material taught slowly from zero, with practice and full solutions: `Limits_Full_Revision.md`.

## 1. What a limit is
- **lim_{x→a} f(x) = l** means f(x) gets close to l as x gets close to a, from both sides. f(a) does not need to exist, but f must be defined in a small interval around a.
- **When the limit exists:** LHL = RHL. That means the same finite value, or both +∞, or both −∞.
  - 1/x at 0: −∞ on one side, +∞ on the other, so the limit does not exist (DNE).
  - 1/x² at 0: the limit is ∞.
- **h-method:** LHL = lim_{h→0⁺} f(a−h), RHL = lim_{h→0⁺} f(a+h). On the left side |−h| = h, so |−h|/(−h) = −1.
- **ε–δ definition:** |f(x) − l| < ε whenever 0 < |x−a| < δ.
  - To find δ, solve for the x-interval, then take the distance from a to the nearer end.
  - Example: |√(x−1) − 2| < 1 gives 2 < x < 10. Around a = 5 that gives δ = 3.
- **f(a) and the limit are different things.** Direct substitution works only where f is continuous: polynomials, eˣ, sin, cos, ln inside its domain.
- **∞ is a symbol, not a number.** Write x→∞, never x = ∞.

## 2. Which forms are indeterminate
- **Indeterminate (7):** 0/0, ∞/∞, 0·∞, ∞−∞, 1^∞, 0⁰, ∞⁰. All of them can be turned into 0/0.
- **Not indeterminate:** 0^∞ = 0, ∞^∞ = ∞, 0/∞ = 0, ∞/0 = ∞, ∞+∞ = ∞, ∞·∞ = ∞.
- **Oscillating:** sin(1/x) and cos(1/x) at 0 → DNE. But x·sin(1/x) → 0 (zero times something bounded).

## 3. Limit laws
- Sum, constant multiple, product and quotient laws all work, but the quotient law needs M ≠ 0.
- lim fⁿ = Lⁿ. For an even root, f must be ≥ 0 near the point.
- **Sandwich:** if g ≤ f ≤ h and lim g = lim h = L, then lim f = L.

## 4. The seven methods, in the order you try them
1. Substitute
2. Factor and cancel
3. LHL/RHL (for [x], |x|, signum, e^{1/x}, tan⁻¹(1/x), piecewise functions)
4. L'Hospital
5. Series
6. Rationalise
7. Newton–Leibniz

## 5. Standard limits, and which side of 1 they approach (□ → 0)
| Limit | Value | [·] (greatest integer) |
|---|---|---|
| sin x/x | 1⁻ | 0 |
| tan x/x | 1⁺ | 1 |
| sin⁻¹x/x | 1⁺ | 1 |
| tan⁻¹x/x | 1⁻ | 0 |
| (eˣ−1)/x | 1⁺ from the right, 1⁻ from the left | x→0⁺: 1; x→0⁻: 0; two-sided: DNE |
| ln(1+x)/x | 1⁻ from the right, 1⁺ from the left | x→0⁺: 0; x→0⁻: 1; two-sided: DNE |

- **Graph rule:** a curve above y = x gives 1⁺; a curve below gives 1⁻. This is for x > 0. For x < 0 the division by a negative x reverses it, so check the left side separately. If the next series term is x², both sides agree; if it is x, they differ.
- **Taking the inverse or the reciprocal flips the side:** x/sin x → 1⁺, x/tan x → 1⁻.

**Other standard results:**
- (aˣ−1)/x → ln a
- log_a(1+x)/x → log_a e
- (xⁿ−aⁿ)/(x−a) → naⁿ⁻¹
- (1−cos mx)/x² → m²/2
- (1−cos mx)/(1−cos nx) → m²/n²
- sin x/x → 0 as x → ∞
- (1+x)^{1/x} → e as x → 0, and (1+1/x)ˣ → e as x → ∞. Don't mix up which goes with which.
- (aˣ−bˣ)/x → ln(a/b)
- ((ab)ˣ−aˣ−bˣ+1)/x² → ln a·ln b
- sin x°/x → π/180. sin x/x → 1 holds only in radians.

## 6. Series (memorise to the x³ term)
- eˣ = 1 + x + x²/2 + x³/6
- sin x = x − x³/6 + x⁵/120
- cos x = 1 − x²/2 + x⁴/24
- tan x = x + x³/3 + 2x⁵/15
- ln(1+x) = x − x²/2 + x³/3
- (1+x)ⁿ = 1 + nx + n(n−1)x²/2
- tan⁻¹x = x − x³/3
- sin⁻¹x = x + x³/6
- sinh, cosh and tanh are the same as sin, cos and tan but with every sign + (tanh: x − x³/3 + …)
- Low priority: (1+x)^{1/x} = e(1 − x/2 + 11x²/24 …)

## 7. Method for each indeterminate form
| Form | Method |
|---|---|
| 0/0, ∞/∞ | L'Hospital. Substitute again after each round. |
| 0·∞ | Rewrite as f/(1/g), then L'Hospital |
| **1^∞** | e^L with L = lim g·(f−1). Only works if the base really → 1. |
| 0⁰, ∞⁰ | ln y = lim g ln f, then y = e^L (needs f > 0) |
| ∞−∞ | LCM, rationalise, factor out x, or put t = 1/x |

**Worked examples:**
- x^x → 1
- (tan x/x)^{1/x²} → e^{1/3}
- (sin x/x)^{1/x²} → e^{−1/6}
- 1/x² − 1/sin²x → −1/3
- ((x+3)/(x−1))ˣ → e⁴
- (sin x)^{tan x} at π/2 → 1
- ((aˣ+bˣ)/2)^{1/x} as x → 0 → √(ab)
- (aˣ+bˣ)^{1/x} as x → ∞ → max(a, b)
- If the base does not → 1, just plug in: lim f^g = (lim f)^{lim g}

## 8. Rewrites that turn a problem into a standard form
- **Add and subtract 1:** (e^{x²}−cos x)/x² = 1 + 1/2 = 3/2. (3ˣ−2ˣ)/x = ln(3/2).
- **Factor out the common term:** (eˣ−e^{sin x})/(x−sin x) = 1.
- **Trig:**
  - 1 − cos x cos 2x = (1−cos x) + cos x(1−cos 2x), so the limit over x² is 5/2
  - (cos ax − cos bx)/x² → (b²−a²)/2
  - sin(π cos²x)/x² → π
  - sin x − cos x = √2 sin(x−π/4)
- **Shift to 0:** for x → a put x = a + h, and for x → ∞ put h = 1/x.
  - (1−x)tan(πx/2) → 2/π
  - (1−sin x)/(π/2−x)² → 1/2
- **Roots:** rationalise numerator and denominator (example → 3/4). For roots of different orders use (1+x)^{1/n} − 1 ~ x/n, so (∛(1+x) − ∜(1+x))/x = 1/12.
- **∞−∞:**
  - √(x²+bx+c) − x → b/2
  - ∛(x³+x²) − x → 1/3
  - x − x² ln(1+1/x) → 1/2
  - 1/ln x − 1/(x−1) → 1/2
  - x(π/2 − tan⁻¹x) → 1
- **For x → ∞ with polynomials, compare the highest powers.** Bounded terms like sin x don't matter.
- **Golden rule:** only replace a factor with its equivalent (sin x ~ x). Never do it inside + or −.
  - Wrong: (tan x − sin x)/x³ = (x−x)/x³ = 0.
  - Right: tan x − sin x = tan x(1−cos x), so the limit is 1/2.

## 9. When L'Hospital fails
- **It loops back:**
  - (eˣ+e⁻ˣ)/(eˣ−e⁻ˣ): divide by eˣ, answer 1
  - √(9x²+c)/(x+7): take |x| out of the root, answer 3 (and −3 as x → −∞)
- **It gets worse:** e^{−1/x²}/x¹⁰⁰: put t = 1/x², answer 0
- **f′/g′ oscillates:**
  - (x−sin x)/(x+cos x) (CS 2008): divide by x, answer 1
  - x² sin(1/x)/sin x → 0
- **It isn't indeterminate:** sin x/(1+cos x) at 0 is 0/2 = 0. Applying L'Hospital here gives a wrong answer.
- **Too many rounds by hand:** use series.
  - (x³−sin³x)/x⁵ → 1/2
  - (eˣ sin x − x − x²)/x³ → 1/3
  - ((1+x)^{1/x} − e)/x → −e/2
  - (sin tan x − tan sin x)/x⁷ → −1/30
- **Chain-rule slip:** d/dx cot(πx/2) brings an extra π/2 factor.

## 10. Finding parameters
- Expand with series. Make every coefficient that would blow up zero, then set the leading surviving coefficient equal to the given limit.
- (A + B cos x + C sin x)/x² = 2 gives A = 4, B = −4, C = 0.
- (x(1+a cos x) − b sin x)/x³ = 1 gives a = −5/2, b = −3/2.

## 11. Newton–Leibniz (never integrate first)
- d/dx ∫_{h(x)}^{g(x)} f(t) dt = f(g)·g′ − f(h)·h′. A constant limit contributes 0.
- (∫₀^{x²} sin√t dt)/x³ → 2/3 as x → 0⁺. From the left √(x²) = −x gives −2/3, so the two-sided limit is DNE.
- (∫₀ˣ sin t² dt)/x³ → 1/3
- (1/x)∫₀ˣ cos t² dt → 1 (it's an average of the integrand)
- **Trap:** ∫₋₁¹ dx/x² diverges. Plugging in the limits blindly gives −2, which is wrong.

## 12. Non-smooth functions
- **[x] at an integer I:** LHL = I−1, RHL = I, so DNE. At a non-integer, the limit is f(a).
- **Fractional part {x} at an integer:** RHL = 0, LHL = 1. So DNE.
- **These all give DNE at 0:**
  - |x|/x
  - sgn x
  - (e^{1/x}−1)/(e^{1/x}+1), which is −1 on the left and +1 on the right
  - tan⁻¹(1/x), which is ∓π/2
  - [sin(|x|/x)], which is −1 on the left and 0 on the right
- **[sin⁻¹x] at x = 1:** there is no RHL, so DNE (the teacher's verdict).
- **Squeeze examples:** x[1/x] → 1, and [x]/x → 1 as x → ∞.

## 13. Sequences (n → ∞)
- **Riemann sums:**
  - (1/n)Σ(k/n)² → 1/3
  - Σn/(n²+k²) → π/4
  - Σk/(n²+k²) → (ln 2)/2
  - Σ1/(n+k) → ln 2
- **Take ln and use a Riemann sum:**
  - (n!/nⁿ)^{1/n} → 1/e
  - (1/n)((n+1)…(2n))^{1/n} → 4/e
  - (nⁿ/n!)^{1/n} → e
- **Stolz–Cesàro:** H_n/ln n → 1
- **Telescoping:**
  - Σ1/(k(k+1)) → 1
  - Π(1−1/k²) → 1/2
  - Πcos(x/2ᵏ) → sin x/x
- **Recursion:** xₙ₊₁ = √(2+xₙ) → 2, using the fixed point and rejecting the negative root.
- **A function defined by a limit:** x^{2n}/(1+x^{2n}) is 0, 1/2 or 1 for |x| < 1, = 1 or > 1. (1+x/n)ⁿ → eˣ.

## 14. Two variables and double limits
- **Lecture method:** compute L₁ = lim_x lim_y f and L₂ = lim_y lim_x f. If L₁ ≠ L₂, the limit DNE.
- **⚠ Not covered in the lecture:** L₁ = L₂ does **not** prove the limit exists. xy/(x²+y²) has both iterated limits equal to 0, but along y = kx it gives k/(1+k²), so it is DNE.
- **To prove DNE:** find two paths that give different values. Straight lines aren't always enough. For x²y/(x⁴+y²), the path y = x² gives 1/2, so it is DNE.
- **To prove the limit exists:** use polar coordinates. x²y²/(x²+y²) ≤ r² → 0.

## 15. Limits in EE subjects
- **Final value theorem:** lim f(t) = lim_{s→0} sF(s), but only if every pole of sF(s) is in the open left half-plane.
  - EC 2024 trap: the poles are at ±j√2, so the answer is "oscillatory", not 0.
  - EC 2010: K = 4.
- **Initial value theorem:** f(0⁺) = lim_{s→∞} sF(s). F must be strictly proper.
- **sinc:** sin(ωT/2)/(ω/2) → T.
- **Complex arguments:** 1 − e^{−jax} ~ jax (IN 1999 → 0.5).

## 16. Exam checklist
1. Plug in first. Many GATE "limits" are not indeterminate.
2. Use equivalents only on factors.
3. Check both sides at |x|, [x], e^{1/x}, tan⁻¹(1/x) and piecewise points.
4. √(x²) = |x|, so the sign flips as x → −∞.
5. For [·] around 1, decide 1⁺ or 1⁻ first.
6. Calculator check: put x = ±0.001 in radian mode. Use x = 10⁶ for 1^∞ forms.
7. Trust your own working over the options. Lecture 4, Q15 had no correct option.

## Self-test (answers below; cover them first)
1. lim_{x→0} [sin(|x|/x)]
2. (x⁶−24x−16)/(x³+2x−12) at 2
3. (1−cos x cos 2x)/x²
4. ((x+3)/(x−1))ˣ as x → ∞
5. (eˣ−e^{sin x})/(x−sin x)
6. (x³−sin³x)/x⁵
7. Σk/(n²+k²)
8. Final value for F = 1/(s−2)
9. Does lim xy/(x²+y²) exist at (0, 0)?
10. [tan⁻¹x/x] at 0

**Answers:**
1. DNE (−1 and 0)
2. 12
3. 5/2
4. e⁴
5. 1
6. 1/2
7. (ln 2)/2
8. The theorem does not apply (the pole is in the right half-plane), so f(t) → ∞
9. No
10. 0
