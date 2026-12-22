# Continuity, differentiability and mean value theorems: GATE PYQs, all branches (2007-2026)

Every question on this topic found in the GATE papers, with options as printed. The **answer key is at the end**, so you can try each one first. Methods are in Chapter 12 of `Limits_Continuity_Differentiability_From_Zero.md` and in the two practice sets.

**Scope** (from the official GATE 2027 syllabi):
- **ME, CE, CH and CS** list "limit, continuity and differentiability" plus mean value theorems.
- **IN** lists "limits, continuity; differentiation, differentiability".
- **EE and EC** list only "mean value theorems". Continuity and differentiability are still asked in EE as their prerequisites (see below).
- **So this file covers:** continuity, types of discontinuity, differentiability, the intermediate value theorem (root existence), and Rolle's, Lagrange's and Cauchy's mean value theorems.
- **Out of scope:** maxima/minima and Taylor series (separate topics), and continuity/analyticity of complex functions (Complex Variables).

**Sources:**
- EE: `ocr_text/EE*.txt` and `../../PYQ_Analysis/PYQ_Question_Bank_by_Topic.csv`, every question checked against the PDF page.
- EC: `ocr_text/EC/`, checked against the PDF.
- IN, CE: `ocr_text/<branch>/`, checked against the PDF.
- ME, CH: PDF text where it exists; scanned papers were read page by page on their maths pages.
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
Let $g(x) = \begin{cases} -x, & x \le 1 \cr x + 1, & x \ge 1 \end{cases}$ and $f(x) = \begin{cases} 1 - x, & x \le 0 \cr x^2, & x > 0 \end{cases}$.
Consider the composition of $f$ and $g$, i.e., $(f \circ g)(x) = f(g(x))$. The number of discontinuities in $(f \circ g)(x)$ present in the interval $(-\infty, 0)$ is:
- (A) 0
- (B) 1
- (C) 2
- (D) 4

### B. Differentiability

### EE 2017 Set 1, Q.26 (2 marks)
A function $f(x)$ is defined as $f(x) = \begin{cases} e^x, & x < 1 \cr \ln x + ax^2 + bx, & x \ge 1 \end{cases}$, where $x \in \mathbb{R}$. Which one of the following statements is TRUE?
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
$$\beta \le \int_2^8 f(x)\thinspace dx \le \alpha$$
is guaranteed to hold.
- (A) $\beta = 5m,\ \alpha = 7M$
- (B) $\beta = 6m,\ \alpha = 5M$
- (C) $\beta = 7m,\ \alpha = 6M$
- (D) $\beta = 7m,\ \alpha = 5M$

---

## EE (addition: minimum at a cusp)

### EE 2014 Set 2, Q.3 (1 mark)
Minimum of the real valued function $f(x)=(x-1)^{2/3}$ occurs at $x$ equal to
- (A) $-\infty$
- (B) $0$
- (C) $1$
- (D) $\infty$

---

## IN

### IN 2007, Q.24 (2 marks)
Consider the function $f(x)=|x|^3$, where $x$ is real. Then the function $f(x)$ at $x=0$ is
- (A) continuous but not differentiable
- (B) once differentiable but not twice
- (C) twice differentiable but not thrice
- (D) thrice differentiable

### IN 2026, Q.12 (1 mark)
For the function $f(x)=x|x|$, which one of the following statements is TRUE?
- (A) $f(x)$ is discontinuous but not differentiable at $x=0$.
- (B) $f(x)$ is discontinuous and differentiable at $x=0$.
- (C) $f(x)$ is continuous but not differentiable at $x=0$.
- (D) $f(x)$ is continuous and differentiable at $x=0$.

---

## ME

### ME 2010, Q.5 (1 mark)
The function $y=|2-3x|$
- (A) is continuous $\forall x\in\mathbb{R}$ and differentiable $\forall x\in\mathbb{R}$
- (B) is continuous $\forall x\in\mathbb{R}$ and differentiable $\forall x\in\mathbb{R}$ except at $x=3/2$
- (C) is continuous $\forall x\in\mathbb{R}$ and differentiable $\forall x\in\mathbb{R}$ except at $x=2/3$
- (D) is continuous $\forall x\in\mathbb{R}$ except at $x=3$ and differentiable $\forall x\in\mathbb{R}$

### ME 2012, Q.12 (1 mark)
Consider the function $f(x)=|x|$ in the interval $-1\le x\le1$. At the point $x=0$, $f(x)$ is
- (A) continuous and differentiable
- (B) non-continuous and differentiable
- (C) continuous and non-differentiable
- (D) neither continuous nor differentiable

### ME 2014 Set 3, Q.2 (1 mark)
If a function is continuous at a point,
- (A) the limit of the function may not exist at the point
- (B) the function must be derivable at the point
- (C) the limit of the function at the point tends to infinity
- (D) the limit must exist at the point and the value of limit should be same as the value of the function at that point

### ME 2015 Set 2, Q.12 (1 mark)
At $x=0$, the function $f(x)=|x|$ has
- (A) a minimum
- (B) a maximum
- (C) a point of inflexion
- (D) neither a maximum nor minimum

### ME 2016 Set 2, Q.2 (1 mark)
The values of $x$ for which the function $f(x) = \dfrac{x^2-3x-4}{x^2+3x-4}$ is NOT continuous are
- (A) 4 and $-1$
- (B) 4 and 1
- (C) $-4$ and 1
- (D) $-4$ and $-1$

### ME 2018 Set 1, Q.3 (1 mark)
According to the Mean Value Theorem, for a continuous function $f(x)$ in the interval $[a,b]$, there exists a value $\xi$ in this interval such that $\displaystyle\int_a^bf(x)\thinspace dx=$
- (A) $f(\xi)(b-a)$
- (B) $f(b)(\xi-a)$
- (C) $f(a)(b-\xi)$
- (D) $0$

### ME 2021 Set 1, Q.34 (2 marks)
Let $f(x)=x^2-2x+2$ be a continuous function defined on $x\in[1,3]$. The point $x$ at which the tangent of $f(x)$ becomes parallel to the straight line joining $f(1)$ and $f(3)$ is
- (A) $0$
- (B) $1$
- (C) $2$
- (D) $3$

---

## CE

### CE 2011, Q.27 (2 marks)
What should be the value of $\lambda$ such that the function defined below is continuous at $x=\pi/2$? $f(x) = \begin{cases} \dfrac{\lambda\cos x}{\frac{\pi}{2}-x}, & \text{if } x \ne \pi/2 \cr 1, & \text{if } x = \pi/2 \end{cases}$
- (A) $0$
- (B) $\frac{2}{\pi}$
- (C) $1$
- (D) $\frac{\pi}{2}$

### CE 2022 Set 1, Q.45 (2 marks, MSQ)
Let $\max\lbrace a,b\rbrace$ denote the maximum of two real numbers $a$ and $b$. Which of the following statement(s) is/are TRUE about the function $f(x)=\max\lbrace 3-x,\ x-1\rbrace$?
- (A) It is continuous on its domain.
- (B) It has a local minimum at $x=2$.
- (C) It has a local maximum at $x=2$.
- (D) It is differentiable on its domain.

### CE 2023 Set 1, Q.11 (1 mark)
For the integral $I = \displaystyle\int_{-1}^{1}\frac{1}{x^2}\thinspace dx$, which of the following statements is TRUE?
- (A) $I=0$
- (B) $I=2$
- (C) $I=-2$
- (D) The integral does not converge

### CE 2023 Set 1, Q.48 (2 marks, MSQ)
For the function $f(x)=e^x|\sin x|;\ x\in\mathbb{R}$, which of the following statements is/are TRUE?
- (A) The function is continuous at all $x$
- (B) The function is differentiable at all $x$
- (C) The function is periodic
- (D) The function is bounded

### CE 2026 Set 1, Q.36 (2 marks)
Let $f(x)$ be a continuous function defined in $[0,2]\to\mathbb{R}$ and satisfying the equation $\displaystyle\int_0^2 f(x)[x-f(x)]\thinspace dx=\frac23$. The value of $f(1)$ is
- (A) $1$
- (B) $2$
- (C) $\frac{1}{2}$
- (D) $0$

---

## CH

### CH 2016, Q.29 (2 marks, numerical)
The Lagrange mean-value theorem is satisfied for $f(x)=x^3+5$, in the interval $(1,4)$ at a value (rounded off to the second decimal place) of $x$ equal to ______.

### CH 2021, Q.16 (1 mark, MSQ)
For the function $f(x) = \begin{cases} -x, & x<0 \cr x^2, & x \ge 0 \end{cases}$ the CORRECT statement(s) is/are
- (A) $f(x)$ is continuous at $x=1$
- (B) $f(x)$ is differentiable at $x=1$
- (C) $f(x)$ is continuous at $x=0$
- (D) $f(x)$ is differentiable at $x=0$

---

# Answer key

✓ = matches the **official GATE key** printed in the paper PDF. No tick = the repo has no official key for that paper; the answer was solved and checked separately.

| Question | Answer | Official |
|---|---|---|
| EE 2010, Q.26 | **(D)** a maximum |  |
| EE 2017 Set 2, Q.26 | **(A)** $0$ | ✓ (A) |
| EE 2017 Set 1, Q.26 | **(B)** $f(x)$ is differentiable at $x=1$ for the unique values of $a$ and $b$. | ✓ (B) |
| EE 2018, Q.11 | **(D)** $f(x)$ is differentiable but its first derivative is not differentiable at $x=0$. | ✓ (D) |
| EE 2024, Q.44 | **(B)** $f(t)$ is differentiable and its derivative is continuous. |  |
| EE 2015 Set 1, Q.12 | **(C)** $f(a)\cdot f(b)>0$ | ✓ (C) |
| EE 2021, Q.26 | **(B)** one real root | ✓ (B) |
| EE 2020, Q.1 | **(A)** $d$ can be chosen to ensure that $x=0$ is a root for any given set $a,b,c$. | ✓ (A or D) |
| EE 2009, Q.38 | **(C)** cannot have more than two extrema and more than three zero crossings |  |
| EE 2013, Q.46 | **(B)** $25$ |  |
| EC 2016 Set 1, Q.3 | **(B)** P is false, Q is true, R is true | ✓ (B) |
| EC 2015, Q.12 | **(B)** $-\frac{1}{3}$ | ✓ (B) |
| EC 2019, Q.26 | **(B)** $f(x)\le2\vert x+1\vert$ | ✓ (B) |
| EC 2025, Q.51 | **(A)** $\beta=5m,\ \alpha=7M$ |  |
| EE 2014 Set 2, Q.3 | **(C)** $1$ | ✓ (C) |
| IN 2007, Q.24 | **(C)** twice differentiable but not thrice |  |
| IN 2026, Q.12 | **(D)** $f(x)$ is continuous and differentiable at $x=0$. |  |
| ME 2010, Q.5 | **(C)** is continuous $\forall x\in\mathbb{R}$ and differentiable $\forall x\in\mathbb{R}$ except at $x=2/3$ |  |
| ME 2012, Q.12 | **(C)** continuous and non-differentiable | ✓ (C) |
| ME 2014 Set 3, Q.2 | **(D)** the limit must exist at the point and the value of limit should be same as the value of the function at that point | ✓ (D) |
| ME 2015 Set 2, Q.12 | **(A)** a minimum | ✓ (A) |
| ME 2016 Set 2, Q.2 | **(C)** $-4$ and 1 | ✓ (C) |
| ME 2018 Set 1, Q.3 | **(A)** $f(\xi)(b-a)$ | ✓ (A) |
| ME 2021 Set 1, Q.34 | **(C)** $2$ | ✓ (C) |
| CE 2011, Q.27 | **(C)** $1$ |  |
| CE 2022 Set 1, Q.45 | **(A, B)** |  |
| CE 2023 Set 1, Q.11 | **(D)** The integral does not converge |  |
| CE 2023 Set 1, Q.48 | **(A)** The function is continuous at all $x$ |  |
| CE 2026 Set 1, Q.36 | **(C)** $\frac{1}{2}$ |  |
| CH 2016, Q.29 | **2.65** | ✓ (2.6 to 2.7) |
| CH 2021, Q.16 | **(A, B, C)** | ✓ (ABC) |
