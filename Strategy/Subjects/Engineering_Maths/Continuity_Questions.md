# Continuity, differentiability and mean value theorems: GATE PYQs, all branches (2007-2026)

Every question on this topic found in the GATE papers, with options as printed. **Answers are NOT included**; they're in `GATE_Continuity_Complete_Guide.md`.

**Scope** (from the official GATE 2027 syllabi):
- **ME, CE, CH and CS** list "limit, continuity and differentiability" plus mean value theorems.
- **IN** lists "limits, continuity; differentiation, differentiability".
- **EE and EC** list only "mean value theorems". Continuity and differentiability are still asked in EE as their prerequisites (see below).
- **So this file covers:** continuity, types of discontinuity, differentiability, the intermediate value theorem (root existence), and Rolle's, Lagrange's and Cauchy's mean value theorems.
- **Out of scope:** maxima/minima and Taylor series (separate topics), and continuity/analyticity of complex functions (Complex Variables).

**Sources:**
- EE: `ocr_text/EE*.txt` and `../../PYQ_Analysis/PYQ_Question_Bank_by_Topic.csv`, every question checked against the PDF page.
- EC: `ocr_text/EC/`, checked against the PDF.
- IN, ME, CE, CH: `ocr_text/<branch>/` (OCR'd on 2026-12-10), checked against the PDF.
- CS: Examside, marked "(partial)" where the site strips formulas.

**Keywords searched:** continu, discontinu, differentiab, removable, Rolle, mean value, Lagrange, Cauchy's mean, greatest integer, [x], floor, intermediate value, there exists, at least one point, root in, zero crossing, |x|, mod x, not differentiable, left/right hand limit, kink, smooth, f(b) − f(a), f′(c).

**Excluded (Complex Variables, not this topic):** EE 2015 Set 2 Q.11, EE 2016 Q.6 (f(z) = z + z*), EC 2015 Q.14 option D.

---

## EE

### A. Continuity and types of discontinuity

### EE 2010, Q.26 (2 marks)
At $t = 0$, the function $f(t) = \dfrac{\sin t}{t}$ has
- (A) a minimum
- (B) a discontinuity
- (C) a point of inflection
- (D) a maximum

### EE 2017 Set 2, Q.26 (2 marks)
Let $g(x) = \begin{cases} -x, & x \le 1 \\ x + 1, & x \ge 1 \end{cases}$ and $f(x) = \begin{cases} 1 - x, & x \le 0 \\ x^2, & x > 0 \end{cases}$.
Consider the composition of $f$ and $g$, i.e., $(f \circ g)(x) = f(g(x))$. The number of discontinuities in $(f \circ g)(x)$ present in the interval $(-\infty, 0)$ is:
- (A) 0
- (B) 1
- (C) 2
- (D) 4

### B. Differentiability

### EE 2017 Set 1, Q.26 (2 marks)
A function $f(x)$ is defined as $f(x) = \begin{cases} e^x, & x < 1 \\ \ln x + ax^2 + bx, & x \ge 1 \end{cases}$, where $x \in \mathbb{R}$. Which one of the following statements is TRUE?
- (A) $f(x)$ is NOT differentiable at $x = 1$ for any values of $a$ and $b$.
- (B) $f(x)$ is differentiable at $x = 1$ for the unique values of $a$ and $b$.
- (C) $f(x)$ is differentiable at $x = 1$ for all values of $a$ and $b$ such that $a + b = e$.
- (D) $f(x)$ is differentiable at $x = 1$ for all values of $a$ and $b$.

### EE 2018, Q.11 (1 mark)
Let $f$ be a real-valued function of a real variable defined as $f(x) = x^2$ for $x \ge 0$, and $f(x) = -x^2$ for $x < 0$. Which one of the following statements is true?
- (A) $f(x)$ is discontinuous at $x = 0$.
- (B) $f(x)$ is continuous but not differentiable at $x = 0$.
- (C) $f(x)$ is differentiable but its first derivative is not continuous at $x = 0$.
- (D) $f(x)$ is differentiable but its first derivative is not differentiable at $x = 0$.

### EE 2024, Q.44 (2 marks, MSQ)
Consider the function $f(t) = (\max(0, t))^2$ for $-\infty < t < \infty$, where $\max(a, b)$ denotes the maximum of $a$ and $b$. Which of the following statements is/are true?
- (A) $f(t)$ is not differentiable.
- (B) $f(t)$ is differentiable and its derivative is continuous.
- (C) $f(t)$ is differentiable but its derivative is not continuous.
- (D) $f(t)$ and its derivative are differentiable.

### C. Intermediate value theorem and roots in an interval

### EE 2015 Set 1, Q.12 (1 mark)
If a continuous function $f(x)$ does not have a root in the interval $[a, b]$, then which one of the following statements is TRUE?
- (A) $f(a) \cdot f(b) = 0$
- (B) $f(a) \cdot f(b) < 0$
- (C) $f(a) \cdot f(b) > 0$
- (D) $f(a)/f(b) \le 0$

### EE 2021, Q.26 (2 marks)
In the open interval $(0, 1)$, the polynomial $p(x) = x^4 - 4x^3 + 2$ has
- (A) two real roots
- (B) one real root
- (C) three real roots
- (D) no real roots

### EE 2020, Q.1 (1 mark)
$ax^3 + bx^2 + cx + d$ is a polynomial on real $x$ over real coefficients $a, b, c, d$ wherein $a \ne 0$. Which of the following statements is true?
- (A) $d$ can be chosen to ensure that $x = 0$ is a root for any given set $a, b, c$.
- (B) No choice of coefficients can make all roots identical.
- (C) $a, b, c, d$ can be chosen to ensure that all roots are complex.
- (D) $c$ alone cannot ensure that all roots are real.

### EE 2009, Q.38 (2 marks)
A cubic polynomial with real coefficients
- (A) can possibly have no extrema and no zero crossings
- (B) may have up to three extrema and upto 2 zero crossings
- (C) cannot have more than two extrema and more than three zero crossings
- (D) will always have an equal number of extrema and zero crossings

### D. Mean value theorems

### EE 2013, Q.46 (2 marks)
A function $y = 5x^2 + 10x$ is defined over an open interval $x = (1, 2)$. At least at one point in this interval, $\dfrac{dy}{dx}$ is exactly
- (A) 20
- (B) 25
- (C) 30
- (D) 35

---

## EC

### EC 2016 Set 1, Q.3 (1 mark)
Given the following statements about a function $f: \mathbb{R} \to \mathbb{R}$, select the right option:
- P: If $f(x)$ is continuous at $x = x_0$, then it is also differentiable at $x = x_0$.
- Q: If $f(x)$ is continuous at $x = x_0$, then it may not be differentiable at $x = x_0$.
- R: If $f(x)$ is differentiable at $x = x_0$, then it is also continuous at $x = x_0$.

Options:
- (A) P is true, Q is false, R is false
- (B) P is false, Q is true, R is true
- (C) P is false, Q is true, R is false
- (D) P is true, Q is false, R is true

### EC 2015, Q.12 (1 mark)
A function $f(x) = 1 - x^2 + x^3$ is defined in the closed interval $[-1, 1]$. The value of $x$, in the open interval $(-1, 1)$, for which the mean value theorem is satisfied, is
- (A) −1/2
- (B) −1/3
- (C) 1/3
- (D) 1/2

### EC 2019, Q.26 (2 marks)
Consider a differentiable function $f(x)$ on the set of real numbers such that $f(-1) = 0$ and $|f'(x)| \le 2$. Given these conditions, which one of the following inequalities is necessarily true for all $x \in [-2, 2]$?
- (A) $f(x) \le \frac{1}{2}|x + 1|$
- (B) $f(x) \le 2|x + 1|$
- (C) $f(x) \le \frac{1}{2}|x|$
- (D) $f(x) \le 2|x|$

### EC 2025, Q.51 (2 marks, MSQ)
Consider a non-negative function $f(x)$ which is continuous and bounded over the interval $[2, 8]$. Let $M$ and $m$ denote, respectively, the maximum and the minimum values of $f(x)$ over the interval.
Among the combinations of $\alpha$ and $\beta$ given below, choose the one(s) for which the inequality
$$\beta \le \int_2^8 f(x)\,dx \le \alpha$$
is guaranteed to hold.
- (A) $\beta = 5m,\ \alpha = 7M$
- (B) $\beta = 6m,\ \alpha = 5M$
- (C) $\beta = 7m,\ \alpha = 6M$
- (D) $\beta = 7m,\ \alpha = 5M$

---
