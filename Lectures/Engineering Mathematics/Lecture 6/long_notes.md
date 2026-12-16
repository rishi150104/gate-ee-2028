# Engineering Mathematics - Lecture 6 : Continuity of a Function (definition, types of discontinuity, properties, IVT)

> Source: this lecture is the teacher's PDF only (57 pages: printed slides with handwritten working). No recording/transcript exists, so every item below is from the pages. Steps marked **(added)** are not on the slides; they were filled in so you can follow the working.

## 1. Lecture overview

**Agenda (in page order)**
1. Title: *Continuity of a Function* [slide 1]
2. Two meanings of continuity: along the horizontal axis (Signals & Systems) vs. in amplitude/vertical axis (Maths) [slide 2]
3. Intuitive "pen-lifting" definition with four graphs [slide 3]
4. Formal definition: LHL = RHL = f(a), all finite [slide 4]
5. Special cases 1–5 relating "limit exists" and "continuous" [slides 5–6]
6. Examples 1–5: direct substitution, end-point domain, sgn(x), piecewise function, finding k via L'Hôpital [slides 7–12]
7. Continuity at an end point of the domain [slide 13]
8. Types of discontinuity: Type-I (removable / non-removable) and Type-II [slides 14–19]
9. Examples 6–13: jump discontinuity, constant function, sin(1/x), $e^{1/x}\sin(1/x)$, finding unknown constants, limit-defined function [slides 18, 20–27]
10. Important points: polynomials/sinusoids/exponentials, rational functions and roots of the denominator, GIF/fractional part [slides 28–30]
11. Example 15: piecewise function with several discontinuities, with graph [slides 31–32]
12. Algebra of continuous functions [slide 33]
13. Composite functions and their points of discontinuity, Example 16 [slides 34–35]
14. Intermediate Value Theorem (IVT) and Example 17 [slides 36–37]
15. Assignment: Questions 1–20 [slides 38–57]

**Prerequisites assumed:** limits (LHL/RHL with $x=a\pm h$, $h\to0$), standard limits such as $\lim_{x\to0}\frac{\sin x}{x}=1$, L'Hôpital's rule, rationalisation, behaviour of $e^{\pm\infty}$, $x^{n}$ as $n\to\infty$, greatest integer / fractional part functions, sgn(x) [slides 8, 9, 11, 12, 18, 26].

## 2. Concepts and intuition

### 2.1 Two different meanings of "continuity"
- Continuity can be discussed along the **horizontal axis** or along the **vertical axis** [slide 2].
- *Continuity in the horizontal axis* = about **functions of time**; this is the Signals & Systems meaning: a **CT (continuous-time) signal** is one whose x-axis / t-axis is continuous ("should be continuous") [slide 2].
- *Continuity in the vertical axis* = **continuity in amplitude**; this is the meaning used in **Maths**, and the one this lecture is about [slide 2].
- So the definition on slide 4 says "continuous (amplitude continuous)" [slide 4].

![Slide 2: the two kinds of continuity: horizontal axis (CT signals, Signals & Systems) vs. vertical axis / amplitude (Maths)](slides/p02.jpg)

### 2.2 Intuitive picture: drawing without lifting the pen
- "A real function is continuous at a fixed point if we can draw the graph of the function at that point without lifting the pen from the plane of paper." [slide 3]
- Four graphs on slide 3 [slide 3]:
  1. Smooth curve through x = a → **continuous at x = a**.
  2. The curve jumps at x = a (left piece ends at a lower dot, right piece starts at a higher dot) → **discontinuous** (jump: LHL ≠ RHL).
  3. Both sides rise to the same peak height (hollow circle), but the function's value at a is a dot lower down → **discontinuous** (LHL = RHL ≠ f(a), i.e. a removable type).
  4. Both branches shoot to infinity around the vertical line x = a → **discontinuous** (infinite, Type-II).

![Slide 3: four graphs: continuous at a; jump; hole with misplaced point; vertical asymptote](slides/p03.jpg)

### 2.3 Formal condition for continuity at a point
- f(x) is continuous at x = a when the left-hand limit, the right-hand limit and the function value are all equal and finite: $\lim_{x\to a^-}f(x)=\lim_{x\to a^+}f(x)=f(a)$, which is the same as $\lim_{x\to a}f(x)=f(a)$ (finite) [slide 4].
- LHL, RHL and f(a) **cannot be $+\infty$, $-\infty$ or oscillatory** [slide 4].
- Notation used throughout: $l$ = LHL, $m$ = RHL, $n$ = f(a) [slide 4].

### 2.4 Limit existing vs. function being continuous (Special cases)
- **Case 1:** $l=m=n=\infty$ → the slide says "Lt exist at x = a", but f(x) is **discontinuous** at x = a (an infinite value is not allowed) [slide 5].
- **Case 2:** $l=m=7$, $n=3$ → limit exists, but f(x) is **discontinuous** (value does not match the limit) [slide 5].
- **Case 3:** $l=m=n=7$ → limit exists and f(x) is **continuous** [slide 5].
- **Case 4:** $l$ oscillatory, $m$ oscillatory, $n=5$ → limit does **not** exist, f(x) discontinuous [slide 5].
- **Case 5:** $l=5$, $m=3$ → limit does not exist, f(x) discontinuous [slide 6].
- Key note (starred **SN**) [slide 6]:
  - If the limit of a function does not exist, the function **cannot be continuous**; but even if the limit exists, the function **may or may not** be continuous.
  - **Existence of the limit is a necessary but not sufficient condition for continuity.**

### 2.5 Direct substitution and the continuity assumption
- When we find a limit by just putting x = a, "we have actually computed function value to find limit on the assumption of continuity" [slide 7]. Direct substitution is valid only because the function is continuous there.

### 2.6 Continuity at an end point of the domain (starred SN)
- If f is defined on $[a,b]$, at the **left end** x = a only the RHL can be checked: f is continuous at x = a if $f(a)=\lim_{x\to a^+}f(x)=m$. LHL cannot be checked because x < a is not in the domain [slide 13].
- If f is defined on $[b,a]$, at the **right end** x = a only the LHL can be checked: continuous if $f(a)=\lim_{x\to a^-}f(x)=l$. RHL cannot be checked because x > a is not in the domain [slide 13].
- The teacher has drawn over the brackets in blue to stress that the end point must be **included** (closed bracket "[a" in the first case and "a]" in the second). The function must be defined *at* x = a for this test to make sense [slide 13].
- Example 2 ($\sqrt{x}+1$ at x = 0) shows such an end point: x = 0 is the end point of the domain $[0,\infty)$, $x=0^-$ is outside the domain, "hence LHL cannot be computed" [slide 8].

### 2.7 Types of discontinuity
- Tree: Discontinuity → **Type-I** (split into **Removable type** and **Non-removable type**) and **Type-II** [slide 14].

![Slide 14: classification tree of discontinuities (Type-I removable / non-removable, Type-II)](slides/p14.jpg)

- **Type-I removable:** LHL = RHL ≠ f(a), with LHL, RHL, f(a) all finite. The limit exists but the value is "wrong" (or missing). It can be removed by **redefining** f(a) to equal the limit [slides 15, 16].
- **Type-I non-removable (jump):** LHL ≠ RHL, both finite. Example: sgn(x) at x = 0, where $\lim_{x\to0^-}\operatorname{sgn}(x)=-1$ and $\lim_{x\to0^+}\operatorname{sgn}(x)=1$. The slide concludes: (1) f(x) is discontinuous at x = 0; (2) it is of Type-I non-removable type [slide 17].
- **Jump of discontinuity** (starred SN): the non-negative difference between the two limits [slide 17].
- **Piecewise continuous function:** a function with a **finite** number of jumps. sgn(x) is piecewise continuous (only one jump, at x = 0). But $[x]$, $\{x\}$, $\lceil x\rceil$ are **not** piecewise continuous, since they have an infinite number of jumps [slide 17].
- **Type-II** (starred SN): LHL, or RHL, or the function value, or any two of them, or all of them **tend to $+\infty$, tend to $-\infty$, or are oscillatory** [slide 19].
- Constant functions are always continuous [slide 20].

### 2.8 Which standard functions are continuous
- Polynomials, sinusoids and exponentials are always continuous for all $x\in\mathbb{R}$ [slide 28].
- **Rational function** $h(x)=\dfrac{f(x)}{g(x)}$ with f, g polynomial / sinusoidal / exponential [slides 28, 29]:
  - First do **common factor cancellation**.
  - Then find the **roots of g(x) = 0**.
  - Roots **complex/imaginary** (no real roots) → rational function is **always continuous**.
  - Roots **real** → the function is **discontinuous at those roots** (function → ∞ there).
- Functions involving $[f(x)]$ (GIF, greatest integer function) or $\{f(x)\}$ (fractional part) are listed as a separate case to check [slide 28]. **(added)** These are usually discontinuous where f(x) takes integer values.

![Slide 29: roots of the denominator g(x): complex → continuous everywhere; real → discontinuous at the roots](slides/p29.jpg)

### 2.9 Algebra of continuous functions (starred SN)
- If f and g are continuous at x = a, then $kf$, $kg$, $f\pm g$ and $f\cdot g$ are continuous at x = a, and $f/g$ is continuous at x = a provided $g(x)\neq0$ [slide 33].
- Under the $f/g$ line the slide also prints "∀ x ∈ R": if f and g are continuous at every real x, then so are these combinations (and $f/g$ wherever $g\neq0$) [slide 33].

### 2.10 Composite functions (starred SN)
- $f(g(x))=f\circ g$. Its points of discontinuity are [slide 34]:
  - the points where the inner function g(x) is discontinuous, and
  - the points where $g(x)=C$, where C is a point of discontinuity of the outer function f(x).
- Example 16 applies this rule [slide 35].

### 2.11 Intermediate Value Theorem (starred SN)
- If f is continuous on a closed interval $[a,b]$ and $y_0$ is any value between f(a) and f(b), then $y_0=f(c)$ for some c in $[a,b]$ [slide 36].
- Graph: a continuous curve from (a, f(a)) to (b, f(b)); the horizontal line at height $y_0$ must cut the curve at some x = c [slide 36].
- Consequence used in Example 17: if two continuous functions on [0,1] have the same maximum height, their graphs must intersect at one or more points [slide 37].

![Slide 36: IVT: continuous curve between f(a) and f(b) takes the value y0 at some c](slides/p36.jpg)

## 3. Definitions

- **Continuity (intuitive):** a real function is continuous at a fixed point if its graph can be drawn through that point without lifting the pen [slide 3].
- **Continuity at x = a (formal):** $\lim_{x\to a^-}f(x)=\lim_{x\to a^+}f(x)=f(a)$, all finite (not $\pm\infty$, not oscillatory) [slide 4].
- **Left-hand limit (LHL), $l$:** $\lim_{x\to a^-}f(x)$ [slide 4].
- **Right-hand limit (RHL), $m$:** $\lim_{x\to a^+}f(x)$ [slide 4].
- **Function value, $n$:** $f(a)$ [slide 4].
- **CT signal (Signals & Systems sense):** a signal whose x-axis / t-axis is continuous (continuity along the horizontal axis) [slide 2].
- **Amplitude continuity:** continuity along the vertical axis, i.e. the maths sense [slides 2, 4].
- **Continuity at left end point** (domain $[a,b]$): $f(a)=\lim_{x\to a^+}f(x)$ [slide 13].
- **Continuity at right end point** (domain $[b,a]$): $f(a)=\lim_{x\to a^-}f(x)$ [slide 13].
- **Removable (Type-I) discontinuity:** LHL = RHL ≠ f(a), all finite [slide 15].
- **Non-removable Type-I discontinuity:** LHL ≠ RHL, both finite [slide 17].
- **Jump of discontinuity:** the non-negative difference between the two one-sided limits, $|{\rm RHL}-{\rm LHL}|$ [slide 17].
- **Piecewise continuous function:** a function with a finite number of jumps [slide 17].
- **Type-II discontinuity:** LHL, RHL or f(a) (one, two or all three) tends to $+\infty$ or $-\infty$, or is oscillatory [slide 19].
- **Rational function:** $f(x)/g(x)$ [slides 28, 29].
- **GIF $[\cdot]$:** greatest integer function, i.e. the greatest integer ≤ x; **$\{\cdot\}$:** fractional part; **$\lceil\cdot\rceil$:** ceiling [slides 17, 28, 57].
- **sgn(x) (signum):** $\operatorname{sgn}(x)=\frac{|x|}{x}=\begin{cases}1,&x>0\\-1,&x<0\\0,&x=0\end{cases}$ [slide 9].
- **Composite function:** $f(g(x))=f\circ g$ [slide 34].
- **Intermediate Value Theorem:** see 2.11 [slide 36].

## 4. Formulas

| Formula | Meaning of symbols | Conditions / when valid | Source |
|---|---|---|---|
| $\lim_{x\to a^-}f(x)=\lim_{x\to a^+}f(x)=f(a)$ | LHL = RHL = value | Condition for continuity at x = a; all must be finite | [slide 4] |
| $\lim_{x\to a}f(x)=f(a)$ (finite) | Compact form of the above | Same | [slide 4] |
| $l=\lim_{x\to a^-}f(x)$, $m=\lim_{x\to a^+}f(x)$, $n=f(a)$ | Notation for the special cases | – | [slide 4] |
| LHL: $\lim_{h\to0}f(a-h)$; RHL: $\lim_{h\to0}f(a+h)$ | h → 0 small positive | Way to compute one-sided limits used in examples | [slides 8, 18, 21, 22] |
| $f(a)=\lim_{x\to a^+}f(x)$ | Left-end continuity | f defined on $[a,b]$ | [slide 13] |
| $f(a)=\lim_{x\to a^-}f(x)$ | Right-end continuity | f defined on $[b,a]$ | [slide 13] |
| LHL = RHL ≠ f(a) | Removable discontinuity | All finite | [slide 15] |
| LHL ≠ RHL | Non-removable Type-I (jump) | Both finite | [slide 17] |
| Jump $=\lvert{\rm RHL}-{\rm LHL}\rvert$ (non-negative difference) | Size of the jump | Type-I non-removable | [slide 17] |
| $\operatorname{sgn}(x)=\lvert x\rvert/x$ (with sgn 0 = 0) | Signum | $\lim_{0^-}=-1$, $\lim_{0^+}=1$ | [slides 9, 17] |
| $\lim_{x\to0}\dfrac{\sin x}{x}=1$, $\lim_{x\to0}\dfrac{x}{\sin x}=1$ | Standard limit | x in radians | [slides 12, 15] |
| $1-\cos 4x=2\sin^2 2x$ | Half-angle identity | Always | [slide 23] |
| $e^{-\infty}=0$, $e^{\infty}=\infty$ | Exponential at ±∞ | Used for $e^{\pm1/h}$ | [slides 18, 22] |
| For $\lvert x\rvert<1$: $x^{\infty}\to0$; for $\lvert x\rvert>1$: $x^{\infty}\to\infty$ | Powers as n → ∞ | Used for $x^{2n}$ | [slide 26] |
| $\sec x\tan x+\sin x=\sin x(\sec^2x+1)$ | Factorisation | Example 5 | [slides 11, 12] |
| $(x^2+1)^2-x^2=x^4+x^2+1=(1-x+x^2)(1+x+x^2)$ | Product of the two log arguments | Example 5 | [slide 12] |
| $(kf)$, $f\pm g$, $f\cdot g$ continuous; $f/g$ continuous if $g\neq0$ | Algebra of continuity | f, g continuous at a | [slide 33] |
| Discontinuities of $f(g(x))$ = {discontinuities of g} ∪ {x : g(x) = C, C a discontinuity of f} | Composite rule | – | [slide 34] |
| IVT: $y_0$ between f(a), f(b) ⇒ ∃ c ∈ [a,b]: $f(c)=y_0$ | Intermediate value | f continuous on closed [a,b] | [slide 36] |
| Discriminant $D=b^2-4ac<0$ ⇒ complex roots | Test for real roots of the denominator | Quadratic denominators | [slide 30] |

## 5. Derivations

None in this lecture. (No theorem is proved; the IVT is stated with a figure only [slide 36]. The long algebra in Example 5 is in Section 6.)

## 6. Worked examples and solved questions

### Example 1: limit by direct substitution [slide 7]
**Question:** $f(x)=\dfrac{2x+1}{x-2}$. Evaluate $\lim_{x\to3}f(x)$.
**Solution:** Direct substitution: put x = 3: $\dfrac{2\times3+1}{3-2}=7$.
**Answer:** 7.
**Key idea:** "We have actually computed function value to find limit on the assumption of continuity." The function is continuous at x = 3 (the denominator is non-zero there).

### Example 2: limit at the end point of the domain [slide 8]
**Question:** $f(x)=\sqrt{x}+1$. Evaluate $\lim_{x\to0^+}f(x)$, $\lim_{x\to0^-}f(x)$ and $\lim_{x\to0}f(x)$.
**Solution:**
- Domain is $[0,\infty)$; x = 0 is an end point of the domain.
- RHL: $\lim_{h\to0}\sqrt{0+h}+1=\lim_{h\to0}\sqrt h+1=1$.
- LHL: $\lim_{h\to0}\sqrt{0-h}+1$: **DNE**, because $x=0^-$ lies outside the domain, so the LHL cannot be computed.
- Slide writes: "limit DNE ∵ LHL ≠ RHL", so $\lim_{x\to0}f(x)$: DNE.

**Answer:** RHL = 1, LHL DNE, two-sided limit DNE.
**Key idea:** At an end point only one side exists. **(added)** By the end-point rule of slide 13, f is still continuous at x = 0 as a left end point, since $f(0)=1=$ RHL.

### Example 3: sgn(x) at x = 0 [slide 9]
**Question:** Discuss the continuity of $f(x)=\dfrac{|x|}{x}$ at x = 0.
**Solution:** $f(x)=\operatorname{sgn}(x)=\begin{cases}1,&x>0\\-1,&x<0\\0,&x=0\end{cases}$.
- LHL: $\lim_{x\to0^-}f(x)=-1$. RHL: $\lim_{x\to0^+}f(x)=1$. $f(0)=0$.
- LHL ≠ RHL → limit DNE → f(x) is discontinuous at x = 0.

**Key idea:** A jump discontinuity (Type-I non-removable). Slide 17 refers back to this ("already discussed"); jump = 2 **(added)**.

![Slide 9: graph of sgn(x): open circles at ±1 on the y-axis, filled dot at origin](slides/p09.jpg)

### Example 4: piecewise function with the wrong value at 0 [slide 10]
**Question:** Discuss the continuity at x = 0 of $f(x)=\begin{cases}2x+3,&x<0\\0,&x=0\\x^2+3,&x>0\end{cases}$.
**Solution:**
- LHL: $\lim_{x\to0^-}f(x)=\lim_{x\to0}(2x+3)=3$.
- RHL: $\lim_{x\to0^+}f(x)=\lim_{x\to0}(x^2+3)=3$.
- LHL = RHL → the limit exists (= 3).
- But $f(0)=0\neq$ LHL or RHL → **discontinuous**.

**Key idea:** A limit existing is not enough; this is the removable type (Case 2 pattern). The graph shows the line and parabola meeting at the open circle (0, 3) while the actual point is at the origin.

![Slide 10: line 2x+3 and parabola x²+3 meeting at hollow point (0,3); actual value f(0)=0 dot on the axis](slides/p10.jpg)

### Example 5: find k for continuity (L'Hôpital) [slides 11–12]
**Question:** $f(x)=\begin{cases}\dfrac{\log_e(1-x+x^2)+\log_e(1+x+x^2)}{\sec x-\cos x},&x\in\left(-\frac{\pi}{2},\frac{\pi}{2}\right)-\{0\}\\ k,&x=0\end{cases}$ is continuous at x = 0; find k.
**Solution:**
1. Continuous ⇒ LHL = RHL = f(0), so k = LHL = RHL.
2. Direct substitution gives $\dfrac{\log1+\log1}{1-1}=\dfrac00$ (slide writes "log 1 − log 1"; both terms are 0 anyway).
3. L'Hôpital: $\lim_{x\to0}\dfrac{\frac{2x-1}{1-x+x^2}+\frac{2x+1}{x^2+x+1}}{\sec x\tan x+\sin x}$.
4. Combine the numerator over the common denominator $(1-x+x^2)(1+x+x^2)=(x^2+1)^2-x^2$:
   - $(2x-1)(x^2+x+1)=2x^3+2x^2+2x-x^2-x-1$
   - $(2x+1)(x^2-x+1)=2x^3-2x^2+2x+x^2-x+1$
   - The $x^2$ and constant terms cancel; sum $=4x^3+2x=2x(2x^2+1)$.
5. Denominator: $\sec x\tan x+\sin x=\frac{1}{\cos^2x}\sin x+\sin x=\sin x(\sec^2x+1)$.
6. So the limit is $\lim_{x\to0}\dfrac{2x(2x^2+1)}{(x^4+x^2+1)\sin x(\sec^2x+1)}$. Using $\lim_{x\to0}\frac{x}{\sin x}=1$: $\lim\dfrac{2(2x^2+1)}{(x^4+x^2+1)(\sec^2x+1)}=\dfrac{2(0+1)}{1(1+1)}=1$.

**Answer:** $k=1$.
**Key idea:** For continuity, set the unknown value equal to the limit; use L'Hôpital for 0/0, then simplify with $x/\sin x\to1$.

### Example on the removable type: $\sin x/x$ [slides 15–16]
**Question:** $f(x)=\begin{cases}\frac{\sin x}{x},&x\neq0\\0,&x=0\end{cases}$. Discuss continuity at x = 0.
**Solution:** $\lim_{x\to0}\frac{\sin x}{x}=1$; the limit exists and LHL = RHL = 1. But f(0) = 0, so LHL = RHL ≠ f(0) → discontinuous (removable). The discontinuity is removed if f(0) is taken as 1:
$g(x)=\begin{cases}\frac{\sin x}{x},&x\neq0\\1,&x=0\end{cases}$ (redefined function).
**Key idea:** Removable discontinuity: redefine the point value to equal the limit.

### Example 6: non-removable discontinuity of $\frac{e^{1/x}-1}{e^{1/x}+1}$ [slide 18]
**Question:** Show that $f(x)=\begin{cases}\dfrac{e^{1/x}-1}{e^{1/x}+1},&x\neq0\\0,&x=0\end{cases}$ has a non-removable discontinuity at x = 0.
**Solution:**
- LHL: $\lim_{h\to0}\dfrac{e^{1/(0-h)}-1}{e^{1/(0-h)}+1}=\lim_{h\to0}\dfrac{e^{-1/h}-1}{e^{-1/h}+1}=\dfrac{e^{-\infty}-1}{e^{-\infty}+1}=\dfrac{0-1}{0+1}=-1$.
- RHL: $\lim_{h\to0}\dfrac{e^{1/h}-1}{e^{1/h}+1}=\dfrac{\infty}{\infty}$; keep only the dominant terms: $\lim\dfrac{e^{1/h}}{e^{1/h}}=1$. **(added)** Rigorously, divide top and bottom by $e^{1/h}$: $\dfrac{1-e^{-1/h}}{1+e^{-1/h}}\to\dfrac{1-0}{1+0}=1$.
- LHL ≠ RHL (both finite) → non-removable Type-I discontinuity (jump = 2, **added**).

### Example 7: constant function [slide 20]
**Question:** Discuss the continuity of $f(x)=\frac12$ at x = 0.
**Answer:** Constant functions are always continuous (horizontal line at height 1/2).

### Example 9: $\sin(1/x)$ [slide 21]
**Question:** $f(x)=\begin{cases}\sin\left(\frac1x\right),&x\neq0\\0,&x=0\end{cases}$. Discuss continuity at x = 0.
**Solution:**
- LHL: $\lim_{h\to0}\sin\left(\frac{1}{0-h}\right)=\lim\sin(-\infty)$ → oscillatory.
- RHL: $\lim_{h\to0}\sin\left(\frac{1}{0+h}\right)=\lim\sin(\infty)$ → oscillatory.
- Slide: "LHL ≠ RHL", discontinuous, **Type-2 discontinuity**.

**Key idea:** An oscillatory one-sided limit means a Type-II discontinuity. (Example-08 is not in the PDF; the numbering jumps from 07 to 09.)

### Example 10: $e^{1/x}\sin(1/x)$ [slide 22]
**Question:** $f(x)=\begin{cases}e^{1/x}\sin\left(\frac1x\right),&x\neq0\\0,&x=0\end{cases}$. Discuss continuity at x = 0.
**Solution:**
- LHL: $\lim_{h\to0}e^{1/(0-h)}\sin\left(\frac1{0-h}\right)=\lim e^{-1/h}\sin(-1/h)=0$, since $e^{-\infty}=0$ and sin stays finite (bounded).
- RHL: $\lim_{h\to0}e^{1/h}\sin(1/h)=\infty$, since $e^{\infty}=\infty$ and sin is finite.
- Discontinuous, **Type-2**.

**Key idea:** One side is finite (0), the other blows up / oscillates with unbounded amplitude, so Type-II.

![Slide 22: Example 10 working: LHL → 0 since e^(−∞)=0; RHL → ∞ since e^(∞)=∞; Type-2](slides/p22.jpg)

### Example 11: find a [slide 23]
**Question:** $f(x)=\begin{cases}\dfrac{1-\cos4x}{x^2},&x<0\\ a,&x=0\\ \dfrac{\sqrt x}{\sqrt{16+\sqrt x}-4},&x>0\end{cases}$. Find a if f is continuous at x = 0.
**Solution:** Continuous ⇒ LHL = RHL = f(0). (The teacher circles the condition "x < 0" on the first branch: that branch gives the LHL, and the x > 0 branch gives the RHL.)
- LHL: $\lim_{x\to0}\dfrac{1-\cos4x}{x^2}=\lim\dfrac{2\sin^22x}{x^2}=\lim 8\left(\dfrac{\sin2x}{2x}\right)^2=8$.
- RHL: $\lim_{x\to0}\dfrac{\sqrt x}{\sqrt{16+\sqrt x}-4}$ (0/0). L'Hôpital: $\lim\dfrac{\frac{1}{2\sqrt x}}{\frac{1}{2\sqrt{16+\sqrt x}}\cdot\frac{1}{2\sqrt x}}$; the $\frac{1}{2\sqrt x}$ factors cancel, leaving $2\sqrt{16+\sqrt x}\to2\times4=8$.
- $f(0)=a=8$.

**Answer:** $a=8$.

### Example 12: a + b (MCQ) [slides 24–25]
**Question:** $f:\mathbb R\to\mathbb R$, $f(x)=\begin{cases}\dfrac{\sin(a+1)x+\sin2x}{2x},&x<0\\ b,&x=0\\ \dfrac{\sqrt{x+bx^3}-\sqrt x}{b^{5/2}},&x>0\end{cases}$. f is continuous at x = 0; then a + b = ? (a) −5/2 (b) −2 (c) −3 (d) −3/2.
**Solution as on the slides:**
- Domain: real numbers; range: real numbers. Continuity ⇒ b = f(0) = RHL.
- RHL: rationalise: $\dfrac{(\sqrt{x+bx^3}-\sqrt x)(\sqrt{x+bx^3}+\sqrt x)}{b^{5/2}(\sqrt{x+bx^3}+\sqrt x)}=\dfrac{bx^3}{b^{5/2}(\sqrt{x+bx^3}+\sqrt x)}=\dfrac{bx^{5/2}}{b^{5/2}(\sqrt{1+bx^2}+1)}$, so $\lim_{x\to0}\dfrac{x^{5/2}}{b^{3/2}(\sqrt{1+bx^2}+1)}=0$.
- LHL: L'Hôpital: $\lim_{x\to0}\dfrac{(a+1)\cos(a+1)x+2\cos2x}{2}=\dfrac{a+3}{2}$.
- So $\frac{a+3}{2}=0$ ⇒ $a=-3$, and $b=0$ ⇒ $a+b=-3$; option **(c)** is ticked.

**Caution (see Sections 7 and 15):** with b = 0 the x > 0 branch becomes 0/0 and is undefined, so this answer is shaky. In the well-known version of this question the denominator is $b\,x^{5/2}$, not $b^{5/2}$. **(added)** Then RHL $=\dfrac{bx^3}{bx^{5/2}\cdot\sqrt x(\sqrt{1+bx^2}+1)}\to\dfrac12$, so $b=\frac12$, $\frac{a+3}{2}=\frac12$ ⇒ $a=-2$, and $a+b=-\frac32$, option **(d)**. Check which version your source has.

### Example 13: function defined by a limit in n (MCQ) [slides 26–27]
**Question:** $f(x)=\lim_{n\to\infty}\dfrac{\log(3+x)-x^{2n}\sin x}{1+x^{2n}}$. Then (a) f continuous on R (b) f continuous on R ∼ {−1, 1} (c) f continuous on R ∼ {0} (d) none.
**Solution:**
- The teacher writes each one-sided limit as an iterated limit: $\lim_{x\to1^-}f(x)=\lim_{n\to\infty}\lim_{x\to1^-}\dfrac{\log(3+x)-x^{2n}\sin x}{1+x^{2n}}$, and the same with $x\to1^+$ [slide 26].
- For x just below 1 ($|x|<1$): $x^{\infty}=0$, so LHL at x = 1 $=\log(3+1)=\log4$.
- For x just above 1 ($|x|>1$): $x^{\infty}=\infty$. Divide by $x^{2n}$: $\lim\dfrac{\frac{\log(3+x)}{x^{2n}}-\sin x}{\frac1{x^{2n}}+1}=-\sin1$.
- LHL ≠ RHL → discontinuous at x = 1.
- $x^{2n}$ is an even power of x, so it has the same value at x = 1 and x = −1; the same break happens at x = −1.
- **Answer: (b)** f is continuous on R ∼ {−1, 1}.

**(added)** In full: $f(x)=\log(3+x)$ for $|x|<1$, $f(x)=-\sin x$ for $|x|>1$. At x = −1: one side gives $\log 2$, the other $-\sin(-1)=\sin1$, which are unequal.

![Slide 26: Example 13: splitting into |x|<1 (x^∞→0) and |x|>1 (x^∞→∞); answer (b)](slides/p26.jpg)

### Example 14: points of discontinuity of rational functions [slide 30]
**(i)** $f(x)=\dfrac{x^2-2x+1}{x^2-3x+2}=\dfrac{(x-1)^2}{(x-1)(x-2)}=\dfrac{x-1}{x-2}$. It is a rational function, so check the roots of the denominator: $x^2-3x+2=0$ ⇒ x = 1, 2. x = 1 gets cancelled, so it is **discontinuous at x = 2**.
**(ii)** $f(x)=\dfrac{x^2+x-1}{x^2+x+1}$: the roots of $x^2+x+1=0$ have $D=1^2-4<0$, so they are complex and f is **continuous ∀ x**.
**Key idea:** Cancel common factors first, then look for real roots of the denominator. (See the trap in Section 7 about x = 1.)

![Slide 30: Example 14: factor-cancel then check denominator roots; discriminant test for complex roots](slides/p30.jpg)

### Example 15: piecewise function with three discontinuities [slides 31–32]
**Question:** Discuss the discontinuity of
$f(x)=\begin{cases}0,&x=0\\ \frac12-x,&0<x<\frac12\\ \frac12,&x=\frac12\\ \frac32-x,&\frac12<x<1\\ 1,&x=1\end{cases}$
**Solution:**
- At $x=0^+$: $\frac12-0=\frac12\neq f(0)=0$ → discontinuous at x = 0.
- At $x=\frac12^-$: $\frac12-\frac12=0\neq f(\frac12)=\frac12$ → discontinuous at x = 1/2. **(added)** RHL at 1/2 is $\frac32-\frac12=1$, so all three values (0, 1/2, 1) differ.
- At $x=1^-$: $\frac32-x=\frac12\neq f(1)=1$ → discontinuous at x = 1.

**Answer:** discontinuous at x = 0, 1/2, 1.

![Slide 32: graph of Example 15: two falling line segments with hollow ends and isolated dots at x=0, 1/2, 1](slides/p32.jpg)

### Example 16: composite function [slide 35]
**Question:** $y=\dfrac{1}{u^2+u-2}$, $u=\dfrac{1}{x-1}$. Find the points of discontinuity in y.
**Solution:**
- $y=f(u)$, $u=g(x)$, so $y=f\circ g(x)$.
- g(x), i.e. u, is discontinuous at x = 1.
- f(u) is discontinuous when the denominator is 0: $u^2+u-2=0$ ⇒ $u^2+2u-u-2=0$ ⇒ $(u+2)(u-1)=0$ ⇒ u = −2 or u = 1.
- $u=-2=\frac1{x-1}$ ⇒ $x-1=-\frac12$ ⇒ $x=\frac12$.
- $u=1=\frac1{x-1}$ ⇒ $x=2$.

**Answer:** points of discontinuity $x=\frac12,\ 1,\ 2$.

![Slide 35: Example 16: composite-function rule applied: inner discontinuity x=1 plus u=−2, 1 mapped back to x=1/2, 2](slides/p35.jpg)

### Example 17: IVT application (multiple correct) [slide 37]
**Question:** For every pair of continuous functions $f,g:[0,1]\to\mathbb R$ such that $\max\{f(x):x\in[0,1]\}=\max\{g(x):x\in[0,1]\}$, the correct statement(s) is (are):
(a) $[f(c)]^2+3f(c)=[g(c)]^2+3g(c)$ for some $c\in[0,1]$
(b) $[f(c)]^2+f(c)=[g(c)]^2+3g(c)$ for some c
(c) $[f(c)]^2+3f(c)=[g(c)]^2+g(c)$ for some c
(d) $[f(c)]^2=[g(c)]^2$ for some c
**Solution:** "If height of both funcⁿ is equal then both must intersect at one or more point". The sketch shows one curve (green) starting at the origin, rising to a peak and falling, and a straight line (blue) from the origin rising to the same maximum height at the right end (x = 1). An orange dashed horizontal line marks the common maximum height, and an arrow labels the crossing point "intersection". Options (a) and (d) are ticked. So $f(c)=g(c)$ for some c, which makes both (a) and (d) true.
**Answer:** **(a) and (d)**.
**(added) Why they must intersect:** let $h=f-g$ (continuous). If f attains its max at $x_1$ and g at $x_2$, then $h(x_1)=M-g(x_1)\ge0$ and $h(x_2)=f(x_2)-M\le0$. By the IVT, $h(c)=0$ for some c between them. (b) and (c) need extra relations, not just $f(c)=g(c)$.

![Slide 37: Example 17 sketch: two continuous curves with equal maximum height must intersect](slides/p37.jpg)

## 7. Traps and common mistakes

- **Limit existing ≠ continuity.** Existence of the limit is necessary but not sufficient; also check that f(a) equals it (Example 4, the sin x/x example) [slides 6, 10, 15].
- **Infinite values do not count as continuous.** LHL, RHL, f(a) must be finite; ±∞ or oscillatory means discontinuous [slides 4, 5].
- **Direct substitution assumes continuity.** Only plug in x = a when the function is continuous there; otherwise compute LHL and RHL separately [slide 7].
- **End points of the domain:** do not try to compute the LHL at a left end point or the RHL at a right end point; that side is outside the domain [slides 8, 13].
- **Rational functions: cancel common factors first.** For $\frac{(x-1)^2}{(x-1)(x-2)}$ only x = 2 is reported after cancelling [slide 30]. **(added)** Strictly, the original expression is undefined at x = 1 (0/0), so it has a *removable* discontinuity there. If an exam asks for "points of discontinuity" of the given (uncancelled) expression, think about whether x = 1 should be included.
- **Complex roots of the denominator → no discontinuity.** Check the discriminant before declaring points of discontinuity [slides 29, 30].
- **Composite functions:** do not forget the points where the inner function itself is discontinuous (x = 1 in Example 16), as well as points where the inner function hits a discontinuity of the outer one [slides 34, 35].
- **$x^{2n}$ as n → ∞ depends on |x|:** 0 for |x| < 1, ∞ for |x| > 1. And because the power is even, x = −1 behaves like x = 1 [slides 26, 27].
- **$e^{1/x}$ near 0 behaves differently on each side:** $e^{-1/h}\to0$ (left), $e^{1/h}\to\infty$ (right) [slides 18, 22].
- **GIF / fractional part / ceiling functions are not piecewise continuous** on R (infinitely many jumps), unlike sgn(x) [slide 17].
- **Example 12 slide answer is doubtful:** the printed denominator $b^{5/2}$ forces b = 0, which makes the x > 0 branch undefined; the standard version ($b\,x^{5/2}$) gives $a+b=-3/2$ [slides 24, 25].
- **Example 2 wording:** the slide says the limit DNE "∵ LHL ≠ RHL", but really the LHL does not exist at all (outside the domain) [slide 8].

## 8. Shortcuts and tricks

- **Continuity check in one line:** compute $l$ (LHL), $m$ (RHL), $n$ (f(a)); continuous iff $l=m=n$ and finite [slides 4–6].
- **Classify quickly** [slides 15, 17, 19]:
  - $l=m\neq n$ (finite) → removable;
  - $l\neq m$ (finite) → jump / Type-I non-removable;
  - any of them ±∞ or oscillatory → Type-II.
- **"Find k / a / b for continuity" questions:** set the unknown value = LHL = RHL; get each one-sided limit using L'Hôpital, standard limits or rationalisation [slides 11, 23, 24].
- **Standard results to memorise** [slides 18, 20, 21, 22, 28]:
  - Polynomials, sinusoids, exponentials and constants are continuous everywhere.
  - sin(1/x) at 0 is oscillatory (Type-II).
  - $\frac{e^{1/x}-1}{e^{1/x}+1}$ at 0 gives −1 / +1 (jump).
  - $e^{1/x}\sin(1/x)$ at 0 gives 0 / ∞ (Type-II).
- **Rational functions:** cancel common factors, then find the real roots of the denominator; a negative discriminant means no discontinuity [slides 28–30].
- **Limit-defined functions with $x^{2n}$:** split into |x| < 1 and |x| > 1 (divide by $x^{2n}$ in the second case); the only suspects are x = ±1 [slides 26, 27].
- **Composite functions:** discontinuities of the inner function, plus solving g(x) = (each discontinuity of the outer function) [slides 34, 35].
- **IVT for "two continuous functions with equal maximum":** they must intersect, so f(c) = g(c) for some c. Any option that becomes an identity when f(c) = g(c) (such as $F(f(c))=F(g(c))$) is correct [slide 37].
- **Dominant-term trick for ∞/∞:** in $\frac{e^{1/h}-1}{e^{1/h}+1}$ keep only $e^{1/h}$ terms → 1 [slide 18].

## 9. Exam guidance

- Nothing about weightage or PYQ years is written on the pages.
- The worked questions on the slides are objective-type: MCQs with options (Examples 12, 13) and a multiple-correct "correct statement(s) is (are)" type (Example 17; **(added)** this matches the GATE MSQ format) [slides 24, 26, 37].
- Typical question types seen [slides 8–37]:
  - discuss continuity at a point;
  - find a constant for continuity;
  - find all points of discontinuity (rational / piecewise / composite);
  - classify the discontinuity;
  - IVT-based reasoning.
- Pages marked "**SN**" (slides 6, 13, 17, 19, 29, 33, 34, 36) are the teacher's flags for important points (see Section 15 for the abbreviation).

## 10. Teacher tips and study advice

- The "** SN" marks on slides 6, 13, 17, 19, 29, 33, 34 and 36 flag points to copy into your notes (probably "short notes") [slides 6, 13, 17, 19, 29, 33, 34, 36].
- In Example 11 the teacher circles the condition "x < 0" on the first branch. This is a visual reminder to match each branch to the correct side (that branch gives the LHL) before taking limits [slide 23].
- Ticks on the options mark the chosen answers in the MCQs: (c) in Example 12, (b) in Example 13, (a) and (d) in Example 17 [slides 24, 26, 37].
- Otherwise none in this lecture.

## 11. Motivation

None in this lecture.

## 12. Student doubts and Q&A

None in this lecture.

## 13. Links to other topics and subjects

- **Signals & Systems:** "continuity in the horizontal axis" is the CT-signal idea (continuous t-axis). It is different from the amplitude continuity studied here [slide 2].
- **Limits (earlier lectures):** every continuity check uses LHL/RHL, $x=a\pm h$, L'Hôpital's rule, standard limits ($\sin x/x$), rationalisation and $\infty/\infty$ handling [slides 8, 11, 12, 18, 23, 25].
- **Algebra:** factorisation, discriminant test for complex roots [slides 30, 35].
- **Functions:** domain/range, sgn, GIF, fractional part, ceiling, composite functions [slides 8, 9, 17, 24, 28, 34].
- **Forward link (added):** the IVT and continuity on closed intervals are the base for the mean value theorems and maxima/minima in calculus. The assignment questions also revise the limit techniques ($\infty-\infty$, $1^\infty$, series expansion) [slides 38–57].

## 14. Assignments and next lecture

**Assignment** [slides 38–57]:
1. $f(x)=\sin\left(\frac1x\right)$. Evaluate $\lim_{x\to0^+}f(x)$, $\lim_{x\to0^-}f(x)$ and $\lim_{x\to0}f(x)$. [slide 38]
2. $\lim_{x\to\infty}\left((x+a)(x+b)(x+c)\right)^{1/3}-x$ [slide 39]
3. $\lim_{x\to-2}\left(\dfrac{1}{x+2}-\dfrac{12}{x^3+8}\right)$, an $(\infty-\infty)$ form [slide 40]
4. $\lim_{x\to0}\dfrac{x\tan2x-2x\tan x}{(1-\cos2x)^2}$ [slide 41]
5. $\lim_{x\to\pi/2}\dfrac{1+\cos2x}{(\pi-2x)^2}$ [slide 42]
6. Evaluate $\lim_{x\to\infty}x\left(\tan^{-1}\dfrac{x+1}{x+4}-\dfrac{\pi}{4}\right)$ [slide 43]
7. $f(x)=\dfrac1{x-6}$, $g(x)=x^2+5$: points of discontinuity in $f(g(x))$ [slide 44]
8. Same f, g: points of discontinuity in $g(f(x))$ [slide 45]
9. $f(x)=\begin{cases}1+x^3,&x<0\\x^2-1,&x\ge0\end{cases}$, $g(x)=\begin{cases}(x-1)^{1/3},&x<0\\(x+1)^{1/2},&x\ge0\end{cases}$: points of discontinuity in $g(f(x))$ and in $f(g(x))$ [slide 46]
10. $f(x)=\begin{cases}(1+3x)^{1/x},&x\neq0\\e^3,&x=0\end{cases}$: discuss continuity at x = 0 [slide 47]
11. $f(x)=\begin{cases}\dfrac{x^2}{(1-\cos2x)^2}\log_e\left(\dfrac{1+2xe^{-2x}}{(1-xe^{-x})^2}\right),&x\neq0\\ \alpha,&x=0\end{cases}$ is continuous at x = 0; find α [slide 48]
12. $f(x)=\begin{cases}2\sin\left(\frac{-\pi x}{2}\right),&x<-1\\ |ax^2+x+b|,&-1\le x\le1\\ \sin(\pi x),&x>1\end{cases}$ is continuous on R; a + b = ? (a) 3 (b) −1 (c) −3 (d) 1 [slide 49]
13. $f(x)=\dfrac{\cos(\sin x)-\cos x}{x^4}$ is continuous at each point of its domain and $f(0)=1/k$; find k [slide 50]
14. Evaluate $\lim_{x\to\infty}x-x^2\ln\left(1+\frac1x\right)$ [slide 51]
15. If $\lim_{x\to0}\dfrac{A\cos x+Bx\sin x-5}{x^4}$ exists and is finite, find A, B and the limit (slide wording: "exists & finite. Find A & B and absolute limit") [slide 52]
16. If $\lim_{x\to0}\dfrac{\log(3+x)-\log(3-x)}{x}=k$, find k [slide 53]
17. $\lim_{x\to0}\dfrac{x\tan2x-2x\tan x}{(1-\cos2x)^2}$ (same as Q4) [slide 54]
18. $\lim_{x\to-\infty}\left[\dfrac{x^4\sin\left(\frac1x\right)+x^2}{1+|x|^3}\right]=\ ?$ [slide 55]
19. $f(x)=[x]-[x/4]$, $x\in\mathbb R$, [x] = GIF. Then: (a) f continuous at x = 4 (b) $\lim_{x\to4^+}$ exists but $\lim_{x\to4^-}$ does not (c) both exist but unequal (d) $\lim_{x\to4^-}$ exists but $\lim_{x\to4^+}$ does not [slide 56]
20. [x] = greatest integer ≤ x. At which point(s) is $f(x)=x\cos(\pi(x+[x]))$ discontinuous? (a) x = 2 (b) x = 0 (c) x = 1 (d) x = −1 [slide 57]

**Next lecture:** not stated on the pages.

## 15. Unclear or possibly mistranscribed parts

- **"** SN" marks** (slides 6, 13, 17, 19, 29, 33, 34, 36): the abbreviation is not explained; best guess is "Short Notes" (i.e. important, copy into short notes).
- **Slide 5, Case 1:** "$l=m=n=\infty$ → Lt exist at x = a". In the strict sense an infinite limit does not exist. The slide's point is that the function is discontinuous either way.
- **Slide 8:** "limit DNE ∵ LHL ≠ RHL". The LHL does not exist (outside the domain), rather than being unequal to the RHL.
- **Slide 11:** the substitution is written "log 1 − log 1" although the numerator has "+"; it makes no difference (0 either way).
- **Slide 12:** the first line's handwritten crossings are dense. Reading: $(2x^3+2x^2+2x-x^2-x-1)+(2x^3-2x^2+2x+x^2-x+1)$ over $((x^2+1)^2-x^2)\left[\frac{1}{\cos^2x}\sin x+\sin x\right]$, which is consistent with the final result $2x(2x^2+1)$.
- **Slide 23:** in the RHL step the cancelled factor is read as $\frac{1}{2\sqrt x}$ (struck out in green); the result 8 is clear.
- **Slides 24–25 (Example 12):**
  - the denominator is printed $b^{5/2}$ (probably a typo for $b\,x^{5/2}$);
  - the handwritten last line reads "$x^{5/2}/b^{3/2}(\sqrt{1+bx^2}+1)$"; the exponent "3/2" is a best reading;
  - with the printed version the teacher gets $a=-3,\ b=0,\ a+b=-3$ (option c), while the standard version gives −3/2 (option d).
- **Slide 26:** the "x" in "sin x" is overwritten in blue (it was apparently written as something else first); read as sin x.
- **Slide 28:** "f(x) and g(x) polynomial/sinusoidal exponential" is read as "polynomial / sinusoidal / exponential". "funcⁿ → ∞" means the function tends to infinity at the real roots.
- **Slide 34:** "G(x) = C" is probably g(x) = C (the inner function).
- **Slide 36:** "if $y_0$ is any we between" is a typo for "any value between".
- **Example numbering:** Example-08 is missing (slides jump from Example-07 on slide 20 to Example-09 on slide 21). Example 16 is titled "Examples-16".
- **Slide 55 (Q18):** the right-hand side shows a missing-glyph box ("= ▯"); read as "= ?". The whole fraction is inside large square brackets $[\;\cdot\;]$. They could mean the greatest integer function or just grouping; the slide does not say which.
- **Slide 13:** the printed intervals were hand-corrected in blue. The opening bracket at "a" in "[a, b]" and the closing bracket at "a" in "[b, a]" are overwritten (best reading: the printed text originally had an open bracket there, and the teacher made the end point included).
- **Slide 14:** the printed boxes say "Removal Type" and "Non-Removal Type"; this is a typo for "Removable" / "Non-Removable" (slides 15 and 17 use "removal type" and "Non Removable").
- **Slide 33:** the $f/g$ property is numbered "(1)" again, although it is the fourth property. The line "∀ x ∈ R" printed under it has no explanation.
- **Slide 37:** the right end of the x-axis in the sketch is labelled with a symbol that looks like "L"; read as 1 (the interval is [0, 1]).

## 16. Class admin and logistics

None in this lecture.

## Audit log
- I checked all 57 pages against the draft. The formulas and worked answers (Examples 1–17) match the slides, and I re-did the algebra for Examples 5, 6, 11, 12, 13, 15, 16 and 17. No numerical errors were found. The draft's existing caution on Example 12 (printed $b^{5/2}$) still stands.
- Added: the teacher's blue bracket corrections showing that the end point is included in the end-point continuity rule [slide 13] (Section 2.6, Section 15).
- Added: the one-sided limits of sgn(x) written on the slide, and the slide's two-step conclusion (discontinuous; Type-I non-removable) [slide 17] (Section 2.7).
- Added: the "∀ x ∈ R" line under the $f/g$ property and the duplicate "(1)" numbering [slide 33] (Section 2.9, Section 15).
- Added: the teacher circling "x < 0" in Example 11 [slide 23] (Section 6, Section 10).
- Added: the iterated-limit form $\lim_{n\to\infty}\lim_{x\to1^\pm}$ used in Example 13 [slide 26] (Section 6).
- Added: fuller description of the Example 17 sketch (orange dashed max line, "intersection" label, ticks on (a) and (d)) [slide 37] (Section 6); axis label "L" read as 1 (Section 15).
- Added: a list of the ticked MCQ answers [slides 24, 26, 37] (Section 10).
- Added to Section 15: the "Removal Type" typo [slide 14]; the meaning of the square brackets in Q18 is unclear [slide 55]; the Example 17 axis label [slide 37].
- Fixed: Q15 now gives the slide's exact wording ("absolute limit") [slide 52].
- Fixed: two items that are not on the slides are now marked **(added)**: the GATE MSQ remark (Section 9) and the forward link to the mean value theorems (Section 13).
- Slide images: kept every existing embed. No new embed was needed; every diagram slide (2, 3, 9, 10, 14, 22, 26, 29, 30, 32, 35, 36, 37) is already embedded.
