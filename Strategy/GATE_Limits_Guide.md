# GATE Limits: how to solve every question type

Built 2026-12-09 from the question lists of past GATE papers (EE, ECE, IN, ME, CE, CS) on Examside.
Every answer below was checked with sympy (46/46 pass).
Some past-paper questions were only partly shown on the source page. Where I rebuilt them, they are marked "(reconstructed)".

Where limits sit in the syllabus: Engineering Mathematics → Calculus → "Functions of a single variable: limit, indeterminate forms and L'Hospital's rule, continuity and differentiability". This part of Engineering Mathematics is about 13 of the 100 marks in EE. Limit questions are almost always 1-mark, and often NAT (numerical answer type).

---

## 0. The 10-second decision flow

```
1. Plug the value in directly.  Finite and defined → that is the answer. (Many GATE "traps" are just this.)
2. Got a form? Identify it:
   0/0 or ∞/∞      → standard limits (§2)  → series (§4)  → L'Hospital (§3)
   0·∞             → rewrite as 0/(1/∞) or ∞/(1/0), then as above
   ∞ − ∞           → combine fractions or rationalize (§5)
   1^∞             → e^{lim g·(f−1)}  (§6)   ← fastest trick in the topic
   0^0, ∞^0        → take ln, i.e. e^{lim g·ln f} (§6)
3. x → ∞ with a polynomial or root → divide by the highest power (§7)
4. n → ∞ with a sum               → Riemann sum or squeeze (§8)
5. Two variables                  → try y = kx, y = kx²; if the result depends on k, the limit DNE (§9)
6. Stuck or short on time → put x = 0.001 (or 1000) in the virtual calculator and pick the nearest option (§10)
```

---

## 1. Must-memorize standard limits (x → 0)

| Limit | Value | Comes from |
|---|---|---|
| sin x / x, tan x / x, sin⁻¹x / x, tan⁻¹x / x | 1 | |
| (1 − cos x) / x² | 1/2 | cos x ≈ 1 − x²/2 |
| (eˣ − 1) / x | 1 | |
| (aˣ − 1) / x | ln a | |
| ln(1 + x) / x | 1 | |
| ((1 + x)ⁿ − 1) / x | n | |
| (1 + x)^{1/x} | e | |
| (1 + kx)^{1/x} | eᵏ | |
| (x − sin x) / x³ | 1/6 | |
| (tan x − x) / x³ | 1/3 | |
| (xⁿ − aⁿ)/(x − a), x → a | n·aⁿ⁻¹ | |

At infinity: (1 + k/x)ˣ → eᵏ, (ln x)/x → 0, xⁿ e⁻ˣ → 0, x^{1/x} → 1, n^{1/n} → 1.
Growth order (slow → fast): ln x ≪ xᵖ ≪ aˣ ≪ x! ≪ xˣ.

**Equivalents (replace a factor by its first term when it is multiplied or divided, never inside + or −):**
sin(□) ~ □, tan(□) ~ □, e^□ − 1 ~ □, ln(1 + □) ~ □, 1 − cos □ ~ □²/2, where □ → 0.

### PYQs solved with this alone
| Paper | Question | Work | Answer |
|---|---|---|---|
| EE 1997 | lim_{θ→0} sin(mθ)/θ, m integer | mθ/θ | **m** |
| ECE 2007 | lim_{θ→0} sin(θ/2)/θ | (θ/2)/θ | **1/2** |
| IN 2008, ME 2011 | lim sin x / x | standard | **1** |
| CS 2016 | lim_{x→4} sin(x−4)/(x−4) | □ = x−4 | **1** |
| CE 2010 | lim_{x→0} sin(2x/3)/x (reconstructed) | (2x/3)/x | **2/3** |
| ME 2016 | lim_{x→0} ln(1+4x)/(e^{3x}−1) | 4x / 3x | **4/3** |
| ME 2014 | lim_{x→0} (e^{2x}−1)/sin 4x | 2x / 4x | **1/2** |
| ME 2012 | lim_{x→0} (1−cos x)/x² | standard | **1/2** |
| ME 2015 | lim_{x→0} (1−cos x²)/(2x⁴) | (x⁴/2)/(2x⁴) | **1/4** |
| ME 2014 | lim_{x→0} x sin x/(1−cos x) | x·x/(x²/2) | **2** |
| CE 2017 | lim_{x→0} tan x/(x² − x) | x/(x(x−1)) → 1/(−1) | **−1** |
| ME 2008 | lim_{x→8} (x^{1/3}−2)/(x−8) | (xⁿ−aⁿ)/(x−a), n=1/3, a=8: (1/3)·8^{−2/3} | **1/12** |
| CE 1999 | lim_{x→a} (aˣ − aᵃ)/(x − a) | = d/dx(aˣ) at x=a | **aᵃ ln a** |
| CE 2014 | lim_{a→0} (xᵃ − 1)/a | standard (aˣ−1)/x form | **ln x** |
| EE 2010 | f(t) = sin t / t at t = 0 | limit is 1 but f(0) undefined | **removable discontinuity** |

---

## 2. Polynomial and rational 0/0: factor or L'Hospital

Factor out (x − a), or differentiate the top and bottom once.

| Paper | Question | Work | Answer |
|---|---|---|---|
| CS 2019 | lim_{x→3} (x⁴−81)/(2x²−5x−3) | L'H: 4x³/(4x−5) at 3 = 108/7 | **108/7 ≈ 15.43** |
| CS 2017 | lim_{x→1} (x⁷−2x⁵+1)/(x³−3x²+2) | L'H: (7−10)/(3−6) | **1** |

---

## 3. L'Hospital's rule: when and how

- Valid only for **0/0 or ∞/∞**. Check the form again before each new differentiation.
- Differentiate the numerator and the denominator **separately**. Do not use the quotient rule.
- It also works for x → ∞.
- After one round of L'Hospital, **simplify with the standard limits** instead of differentiating 3 times.
- Trap: if the limit of f′/g′ does not exist, that does not mean the original limit fails to exist. Example: (x + sin x)/x as x → ∞ (§7).

---

## 4. Taylor series: the fastest method for "difference" numerators

Expansions to memorize (x → 0):
```
eˣ     = 1 + x + x²/2 + x³/6 + …
sin x  = x − x³/6 + x⁵/120 − …
cos x  = 1 − x²/2 + x⁴/24 − …
tan x  = x + x³/3 + …
ln(1+x)= x − x²/2 + x³/3 − …
(1+x)ⁿ = 1 + nx + n(n−1)x²/2 + …
```
Rule: expand until the numerator's first **non-cancelling** term appears, then match powers with the denominator.

| Paper | Question | Work | Answer |
|---|---|---|---|
| ME 2007 (2 marks) | lim (eˣ − (1 + x + x²/2))/x³ | numerator = x³/6 + … | **1/6** |
| ME 2017 (reconstructed) | lim (x³ − sin³x)/x⁵ | sin³x = x³(1 − x²/6)³ ≈ x³ − x⁵/2 | **1/2** |
| ME 2015 (reconstructed) | lim sin x/(2 sin x + x cos x) | ~ x/(2x + x) | **1/3** |

**"Find a so the limit is finite" type** (ME 2022 style): expand, set the coefficients of every power below the denominator's power to zero, then read off the limit from the next term.

---

## 5. ∞ − ∞: rationalize or combine

**Root minus root, or root minus x → multiply by the conjugate.**
Shortcut: √(x² + bx + c) − x → **b/2** as x → +∞.

| Paper | Question | Work | Answer |
|---|---|---|---|
| IN 2016 | lim_{n→∞} √(n²+n) − √(n²+1) | (n − 1)/(√…+√…) → n/2n | **1/2** |
| ME 2016 (2 marks, reconstructed) | lim_{x→∞} √(x²+x−1) − x | b/2 shortcut | **1/2** |

**Fraction minus fraction → put them over a common denominator, then use §1/§4.**
| CE 2021 | p = lim_{x→1} (1/ln x − 1/(x−1)) | put t = x−1: (t − ln(1+t))/(t ln(1+t)) ~ (t²/2)/t² | **0.5** |
| Practice | lim_{x→0} (1/x − 1/sin x) | (sin x − x)/(x sin x) ~ (−x³/6)/x² | **0** |

---

## 6. Exponential forms: 1^∞, 0^0, ∞^0

**1^∞ (most common):** if f → 1 and g → ∞, then
```
lim f^g = e^{ lim g·(f − 1) }
```
| Paper | Question | Work | Answer |
|---|---|---|---|
| ECE 2014 (reconstructed) | lim_{x→∞} (1 + 1/x)ˣ | e^{x·(1/x)} | **e** |
| CE 2015 | lim_{x→∞} (1 + 1/x)^{2x} | e^{2x·(1/x)} | **e² ≈ 7.39** |
| CS 2010 (reconstructed) | lim_{n→∞} (1 − 1/n)^{2n} | e^{2n·(−1/n)} | **e⁻² ≈ 0.135** |
| Practice | lim_{x→0} (cos x)^{1/x²} | e^{(1/x²)(−x²/2)} | **e^{−1/2}** |
| Practice | lim_{x→∞} (1 + 3/x)^{x/2} | e^{3/2} | **e^{3/2}** |
| Practice | lim_{x→0} (1 + 2x)^{1/x} | e² | **e²** |

**0^0 and ∞^0:** write f^g = e^{g ln f}, then solve the exponent as 0·∞.
| CS 2015 | lim_{x→∞} x^{1/x} | e^{(ln x)/x} = e⁰ | **1** |
| Practice | lim_{x→0⁺} xˣ | e^{x ln x} = e⁰ | **1** |

---

## 7. Limits at infinity: rational functions, roots, bounded terms

- **Rational function:** divide by the highest power. Same degree → ratio of the leading coefficients. Top degree smaller → 0. Top degree larger → ±∞.
- **√(ax² + …) behaves like √a·|x|.**
- **Bounded over unbounded → 0:** sin x / x → 0, so (x ± sin x)/x → 1.
- **Exponential beats polynomial, polynomial beats log.**

| Paper | Question | Work | Answer |
|---|---|---|---|
| CE 2020 (reconstructed) | lim_{x→∞} (x²−5x+4)/(4x²+2x) | leading coefficients 1/4 | **1/4 = 0.25** |
| CE 2020 (reconstructed) | lim_{x→∞} √(9x²+2020)/(x+7) | 3x/x | **3** |
| CE 2014 | lim_{x→∞} (x + sin x)/x | 1 + (bounded)/x | **1** |
| CS 2008 | lim_{x→∞} (x − sin x)/(x + cos x) | divide by x | **1** |
| CE 2021 | lim_{x→∞} x ln x/(1 + x²) | ~ (ln x)/x | **0** |
| CS 2015 | lim_{x→∞} (1 + x²)e⁻ˣ | exp beats poly | **0** |
| EE 1995 (reconstructed) | lim_{x→∞} x sin(1/x) | put t = 1/x: (sin t)/t | **1** |

**Trap pair:** x sin(1/x) → 1 as x → ∞, but → **0** as x → 0 (bounded × 0).

---

## 8. Sequences and limits of sums (n → ∞)

- n^{1/n} → 1, (n!)^{1/n}/n → 1/e, aⁿ/n! → 0.
- **Riemann sum:** (1/n)·Σ f(k/n) → ∫₀¹ f(x)dx.
  Example: Σ_{k=1}^{n} 1/(n+k) = (1/n)Σ 1/(1 + k/n) → ∫₀¹ dx/(1+x) = **ln 2**.
- **Squeeze theorem** for sums whose terms lie between two simple bounds.
- Series questions (ECE 2014–2026) often hide a limit inside the ratio test or root test: lim |a_{n+1}/a_n| < 1 means the series converges.

---

## 9. Limits involving continuity and two variables

**Continuity at x = a** ⇔ left limit = right limit = f(a). For "find λ so that f is continuous" (CE 2011, CS 2026): find the limit, then set it equal to the given value.
**Differentiable ⇒ continuous, but not the other way round** (ECE 2016). Example: |x| at 0.
**Left and right limits differ** for |x|/x, e^{1/x}, [x] (greatest integer) at the breakpoints, so always check both sides there.

**Two-variable limits (CE 2016 type):**
1. Try the paths y = kx and y = kx². If the answer depends on k → **limit does not exist**.
   Example: xy/(x² + y²) along y = kx gives k/(1 + k²), which depends on k, so the limit DNE.
2. To show that the limit **exists**: use polar coordinates x = r cos θ, y = r sin θ. If the expression → 0 as r → 0 for every θ, the limit is 0.

**Improper integral trap (IN 2005):** ∫_{−1}^{1} dx/x² is **divergent**, because 1/x² blows up at x = 0. Blindly plugging in the limits gives −2, which is wrong.

---

## 10. Exam-speed tactics

1. **The calculator check is legal and fast.** Put x = 0.001 (and −0.001), or x = 10⁴, into the GATE virtual calculator. Use **radian** mode for trig.
   Good for confirming an answer. Weak when the answer is ∞ or for 1^∞ forms; use x = 10⁶ for those.
2. **For NAT answers, round as asked:** e² = 7.39, e⁻² = 0.135, 108/7 = 15.43, ln 2 = 0.693, 1/e = 0.368.
3. **Never use equivalents inside + or −.** (x − sin x)/x³ is not (x − x)/x³ = 0. You need series.
4. **Before using L'Hospital, check that the form really is 0/0 or ∞/∞.** Many GATE questions plug straight in to a finite value.
5. **x → a⁻ vs x → a⁺:** check both sides at points where the function is defined piecewise or involves |·| or [·].

---

## 11. Practice set (answers at the end; all checked with sympy)

1. lim_{x→0} (x − sin x)/x³
2. lim_{x→0} (tan x − x)/x³
3. lim_{x→0} (cos x)^{1/x²}
4. lim_{x→0} (1/x − 1/sin x)
5. lim_{x→0⁺} x ln x
6. lim_{x→∞} (ln x)/x
7. lim_{n→∞} Σ_{k=1}^{n} 1/(n+k)
8. lim_{x→∞} (1 + 3/x)^{x/2}
9. lim_{x→0} x sin(1/x)
10. lim_{x→2} (2ˣ − 4)/(x − 2)
11. lim_{(x,y)→(0,0)} xy/(x² + y²)
12. IN 1999: lim_{x→0} (1/10)·(1 − e^{−j5x})/(1 − e^{−jx})

Answers: 1) 1/6 2) 1/3 3) e^{−1/2} 4) 0 5) 0 6) 0 7) ln 2 8) e^{3/2} 9) 0 10) 4 ln 2 11) DNE 12) 0.5 (equivalents: j5x / (10·jx))

---

## Sources
- Past-paper calculus question lists for each branch: https://questions.examside.com/past-years/gate/gate-ee/engineering-mathematics/calculus (the same path with gate-ece, gate-in, gate-me, gate-ce; for CS use gate-cse/discrete-mathematics/calculus)
- GATE 2026 XE combined syllabus (IIT Guwahati): https://gate2026.iitg.ac.in/doc/GATE2026_Syllabus/XE-2026_Combined_Syllabus.pdf
- GATE 2027 EE syllabus (IIT Madras): https://gate2027.iitm.ac.in/static/doc/GATE2027_Syllabus/EE_GATE2027_Syllabus.pdf
- GATE Overflow limits tag: https://gateoverflow.in/tag/limits
- Testbook solved GATE calculus set: https://testbook.com/questions/gate-calculus-questions--63a3fc4f62544a6a7ad5b0bb
- Verification script: sympy, 46 cases, all pass.
