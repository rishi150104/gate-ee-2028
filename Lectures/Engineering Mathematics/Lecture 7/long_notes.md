# Engineering Mathematics - Lecture 7 : Concept of Differentiability

> Source: teacher's annotated slide PDF only (59 pages, no recording). Every item is tagged with the page it comes from. Steps the slides skip are marked "(added)".

## 1. Lecture overview

**Agenda (in slide order)**
1. Title: Concept of Differentiability [slide 1]
2. Meaning of the derivative: limit definition and "rate of change" [slide 2]
3. Condition for differentiability: LHD and RHD must both be finite and equal [slide 3]
4. Algebraic meaning (slope of the secant) and geometric meaning (slope of the tangent) [slides 4–5]
5. Tangent as the limit of the secant; secant, tangent and chord of a circle [slide 6]
6. Methods to check differentiability: the conventional LHD/RHD method (labelled "Method 2 – Conventional method" on slide 7), and the "derivative known + continuity" method (slide 8, unnumbered); Venn diagram linking limit, continuity and differentiability [slides 7–8]
7. Conditions of differentiability on open and closed intervals; differentiable ⇒ continuous [slide 9]
8. Examples 1–6: $[x]$, $\{x\}$, $x\sin(1/x)$, piecewise linear functions, $|x|$ [slides 10–20]
9. Theorem: differentiability ⇒ continuity (converse false); comparison table of continuity and differentiability [slides 18, 21–22]
10. Differentiability from a graph: corner, cusp, vertical tangent, discontinuity; summary [slides 23–27]
11. Examples 7–14: $x\tan^{-1}(1/x)$, $|x-1|+|x+1|$, a limit solved with L'Hôpital's rule, $f(|x|)+|f(x)|$, $3^x$/$(4-x)$, finding constants, a multi-piece MCQ, max/min functions [slides 28–38]
12. Differentiability of a piecewise-defined function (rule) [slide 34]
13. Assignment questions 1–20 [slides 39–59]

**Prerequisites assumed:** limits (LHL, RHL), continuity at a point (LHL = RHL = $f(a)$), the greatest integer function $[x]$ and the fractional part $\{x\}$, the modulus function, standard derivatives, and L'Hôpital's rule [slides 8, 10, 12, 30].

## 2. Concepts and intuition

### 2.1 What a derivative means
- The derivative is the **instantaneous rate of change of the function with respect to the independent variable** [slide 2].
- Handwritten note: $f'(x) = \dfrac{dy}{dx}$ = "rate of change of dependent variable w.r.t. independent variable" [slide 2].
- It is defined by a limit, $f'(x)=\lim_{h\to 0}\frac{f(x+h)-f(x)}{h}$, and exists only **where this limit exists** [slide 2].

### 2.2 Algebraic meaning: slope of the secant
- Algebraically, differentiation is the change in the function value from $f(x_1)$ to $f(x_2)$ divided by the change in $x$ from $x_1$ to $x_2$: $\frac{dy}{dx}=\frac{f(x_2)-f(x_1)}{x_2-x_1}$ [slide 4].
- Handwritten: $\frac{dy}{dx}=\tan\theta$ = **slope of the line joining 2 points on the curve** (the secant). The figure marks the rise $f(x_2)-f(x_1)$, the run $x_2-x_1$, and the angle $\theta$ [slide 4].

![Slide 4: secant through (x1, f(x1)) and (x2, f(x2)); rise f(x2)-f(x1) over run x2-x1 gives tanθ](slides/p04.jpg)

### 2.3 Geometric meaning: slope of the tangent
- Geometrically, the derivative is the **slope of the graph of $y=f(x)$ at the point $x=a$** in the domain [slide 5]. The comparison table repeats this: "the differentiation of the function is the slope of the graph of the function $y=f(x)$ at the point $x=a$, in the domain of the function" [slide 21].
- "Differentiability is when the slope of the tangent line equals the limit of the derivative at a given point" [slide 5].
- Handwritten: slope of tangent $=\tan\theta$, where **$\theta$ is the angle the tangent makes with the horizontal line, measured towards the right** [slide 5].

![Slide 5: tangent at P on y=f(x); θ is measured from the horizontal towards the right, dy/dx = f'(x) = tanθ](slides/p05.jpg)

### 2.4 Tangent as the limit of the secant
- A secant is a line that cuts a curve at 2 points. As $h\to 0$ the two points merge, the secant becomes the tangent, and **the slope of the tangent is the derivative of $f(x)$ at $x=a$** [slide 6].
- The figure shows the points $a-h$, $a$, $a+h$. The slope of the secant from the left, over $(a-h, a)$, tends to the **left-hand derivative**; the slope from the right, over $(a, a+h)$, tends to the **right-hand derivative** [slide 6].
- Handwritten circle diagram: a **chord** joins two points inside the circle, a **secant** is the line extended through two points of the circle, and a **tangent** touches the circle at one point. As $h\to 0$, secant → tangent (the orange strip between secant and tangent shrinks) [slide 6].

![Slide 6: left/right secants at a−h, a, a+h tend to the LHD/RHD; circle shows chord, secant and tangent](slides/p06.jpg)

### 2.5 Why LHD = RHD is needed
- Geometrically, the slopes of the 2 secants drawn between $a-h$ & $a$ and between $a$ & $a+h$ must be the same for the function to be differentiable [slide 7].
- $h$ is a **very small positive number**, so $a-h$ is just left of $a$ and $a+h$ just right of it [slide 7].
- If the slope from the left and the slope from the right differ, there is no single tangent at that point, so the function is **not differentiable** there [slides 7, 20].

### 2.6 Limit ⊃ Continuity ⊃ Differentiability
- Venn diagram: the set of differentiable functions ($f(x)$ = diff) lies inside the set of continuous functions ($f(x)$ = cont), which lies inside the set where the **limit exists** [slide 8].
- So differentiable ⇒ continuous ⇒ limit exists. None of the reverse implications holds [slides 8, 9, 18].
- Handwritten: **continuity at a point is a necessary but not a sufficient condition for differentiability** [slide 9].
- Slide 9, Condition 3 (printed): "Every differentiable [function] is continuous, but the converse is not true." The comparison table's last row says the same: "Not all continuous functions are differentiable" | "All differentiable functions are continuous" [slides 9, 22].
- "Differentiability implies that the derivative of a function should be continuous at a point." In practice this means the slopes from both sides must match (LHD = RHD) [slide 8]. (Strictly, a function can be differentiable while $f'$ is discontinuous; see Assignment Q9.) [slide 48]

![Slide 8: nested circles: differentiable ⊂ continuous ⊂ limit exists](slides/p08.jpg)

### 2.7 Greatest integer function $[x]$
- The graph of $[x]$ is a staircase: on each interval $[n, n+1)$ it equals $n$, with a filled dot at the left end and an open circle at the right [slide 11].
- **At a non-integer point**, LHL = RHL = function value, so $[x]$ is continuous there. Each step is flat, so LHD = RHD = 0 and it is differentiable [slides 10, 11].
- **At an integer point $I$**: $\lim_{x\to I^-}[x]=I-1$ and $\lim_{x\to I^+}[x]=I$. LHL ≠ RHL, so it is not continuous and therefore **not differentiable** [slide 10].

![Slide 11: staircase graph of [x]; at a non-integer point LHL = RHL = function value, so it is continuous](slides/p11.png)

### 2.8 Fractional part $\{x\}$
- The graph of $\{x\}=x-[x]$ is a sawtooth: lines of slope $1/1 = 1$ rising from 0 towards 1 on each unit interval, with an open circle at the top [slides 12, 13].
- **At an integer point**: $\lim_{x\to I^+}\{x\}=0$ and $\lim_{x\to I^-}\{x\}=1$. LHL ≠ RHL, the limit does not exist, so it is discontinuous and **non-differentiable** [slide 12].
- **At a non-integer point**, LHL and RHL both converge to the function value, so it is continuous. A straight line has constant slope = 1, so $\frac{f(a+h)-f(a)}{h}=\frac{f(a)-f(a-h)}{h}$ and it is **continuous and differentiable for $x\notin\mathbb{Z}$** [slide 12].

![Slide 13: sawtooth graph of {x}, slope 1, jump of 1 at each integer; LHL and RHL meet the function value at a non-integer point](slides/p13.png)

### 2.9 Oscillating function $x\sin(1/x)$
- $\sin(m\pi)=0$, so $\sin(1/x)=0$ at $x=\frac{1}{m\pi}$ [slide 14].
- The graph of $x\sin(1/x)$ stays between the lines $y=x$ and $y=-x$ and oscillates faster and faster as $x\to 0$ [slide 15].
- Near 0 the curve touches tangent lines of slope $s=1$ (the line $x$) and $s=-1$ (the line $-x$). The direction of approach keeps flipping between these, so there is no unique tangent at 0 and the function is **non-differentiable** there [slide 15].
- The zeros $1/\pi, 1/2\pi, 1/3\pi, 1/4\pi,\dots$ crowd together near 0. The gaps between them are $\frac{1}{2\pi}, \frac{1}{6\pi}, \frac{1}{12\pi},\dots$ and keep shrinking [slide 15].

![Slide 15: x·sin(1/x) squeezed between y = x and y = −x; tangents of slope ±1 at 0, zeros at 1/π, 1/2π, 1/3π …](slides/p15.jpg)

### 2.10 $|x|$: the standard "sharp corner"
- $|x| = x$ for $x>0$, $-x$ for $x<0$, and $0$ at $x=0$ [slide 20].
- $f'(x)=1$ for $x>0$ (the line makes 45° with the x-axis) and $-1$ for $x<0$ (135°) [slide 20].
- At $x=0$ the slope suddenly changes, so the slope (derivative) is not continuous at $x=0$. This **sharp edge** makes $|x|$ non-differentiable at 0, although it is continuous there [slide 20].

![Slide 20: |x| has slopes +1 (45°) and −1 (135°); the sharp edge at x = 0 is where it is non-differentiable](slides/p20.jpg)

### 2.11 Reading differentiability from a graph (four cases)
1. **Corner**: two straight lines with different slopes meet at a point, so the slope changes suddenly. Example: slopes $m_1=1$ and $m_2=-1$ meeting at $x=0$; not differentiable at $x=0$ [slide 23].
2. **Cusp**: two curves with different slopes meet at a point. At the cusp both one-sided tangents become vertical, $m_1=m_2=\infty$, so it is not differentiable at $x=0$. Reminder: vertical line ⇒ slope → ∞, horizontal line ⇒ slope → 0 [slide 24].
3. **Infinite slope (vertical tangent)**: if the tangent at a point is vertical, the slope $=\tan 90°=\infty$ and the function is not differentiable. The curve may be smooth and continuous there, as in the figure [slide 25].
4. **Discontinuity (jump)**: if a function is discontinuous at a point it cannot be differentiable there. The figure shows a jump at $x=0$: "discontinuous & non-diff at $x=0$" [slide 26].

![Slide 23: corner: lines of slope m2 = −1 and m1 = 1 meet at x = 0; the slope suddenly changes, so it is not differentiable](slides/p23.jpg)

![Slide 24: cusp: two curves meet at x = 0 with vertical one-sided tangents (m1 = m2 = ∞), so it is not differentiable](slides/p24.jpg)

![Slide 25: vertical tangent at x = 0 (θ = 90°, slope = tan 90° = ∞), so it is non-differentiable](slides/p25.jpg)

![Slide 26: jump discontinuity at x = 0, so it is non-differentiable](slides/p26.jpg)

### 2.12 Summary of differentiable families
- **Polynomials, sinusoids and exponentials are always differentiable for $x\in\mathbb{R}$** [slide 27].
- Graphs with a smooth shape and no jump, cusp, corner or vertical tangent are differentiable [slide 27].

### 2.13 Piecewise-defined functions
- For $f(x)=g(x)$ on $a<x<b$ and $h(x)$ on $b<x<c$ (the teacher corrects the second range to $b\le x<c$): if $g$ is differentiable on $(a,b)$ and $h$ on $(b,c)$, only the joining point $x=b$ needs checking. The slide's printed wording: "1. $g(x)$ is diff in $a<x<b$, $h(x)$ is diff in $b<x<c$. 2. Diff at $x=b$ is under consideration." [slide 34].
- At $x=b$ two things are required: $g(b)=h(b)$ (**continuity at $x=b$**) and $g'(b)=h'(b)$, where $g'(b)$ is the **LHD** and $h'(b)$ the **RHD** [slide 34].
- This is how Examples 4, 5, 12 and 13 are solved: differentiate each piece, then compare the two side-derivatives at the joint [slides 16, 17, 35, 36].

### 2.14 Critical points of modulus functions
- In $|x-1|+|x+1|$ the points where each modulus becomes zero ($x=1$ and $x=-1$) are the **critical points** (the vertex of each "V"). Corners, and hence non-differentiability, can occur only there [slide 29].
- To remove the moduli, split them at the critical points: $|x-1| = x-1$ for $x>1$ and $1-x$ for $x<1$; $|x+1| = x+1$ for $x>-1$ and $-x-1$ for $x<-1$ [slide 29].

### 2.15 Operations on graphs: $f(|x|)$ and $|f(x)|$
- **$f(|x|)$**: keep the part of $f$ for $x\ge 0$ and mirror it onto $x<0$, so the graph is symmetric about the y-axis. If the right-hand part has non-zero slope at $x=0$, the mirror image creates a sharp point at $x=0$, which is **not differentiable** [slide 32].
- **$|f(x)|$**: flip the negative parts of $f$ above the x-axis. Where $f$ crosses zero with non-zero slope, the flip creates corners, which are **non-differentiable** [slide 32].
- **max/min of two functions**: the graph switches from one function to the other where they intersect. At each switch where the slopes differ there is a corner, so it is non-differentiable [slide 38].

## 3. Definitions

- **Derivative of $f$ at $x$**: $f'(x)=\lim_{h\to 0}\frac{f(x+h)-f(x)}{h}$, wherever the limit exists [slide 2].
- **Derivative (physical meaning)**: the instantaneous rate of change of the function (dependent variable) with respect to the independent variable [slide 2].
- **Left-hand derivative** $Lf'(c)$: $\lim_{h\to 0^-}\frac{f(c+h)-f(c)}{h}$, or equivalently, with $h>0$, $\lim_{h\to 0}\frac{f(c)-f(c-h)}{h}$ [slides 3, 7].
- **Right-hand derivative** $Rf'(c)$: $\lim_{h\to 0^+}\frac{f(c+h)-f(c)}{h}$, or with $h>0$, $\lim_{h\to0}\frac{f(c+h)-f(c)}{h}$ [slides 3, 7].
- **Differentiable at a point $c$**: $Lf'(c)$ and $Rf'(c)$ are both **finite and equal**. Handwritten: differentiable means the derivative exists [slide 3].
- **Differentiable on an open interval $(a,b)$**: differentiable at every point of $(a,b)$ [slides 9, 22].
- **Differentiable on a closed interval $[a,b]$**: $Rf'(a)$ and $Lf'(b)$ exist, and $f'(x)$ exists at every point of $(a,b)$ [slides 9, 22].
- **Continuous at $x=c$**: $\lim_{x\to c^-}f(x)=\lim_{x\to c^+}f(x)=f(c)$, with all 3 finite and equal; there is no break in the graph at $(c, f(c))$ [slide 21].
- **Continuous on an open interval $(a,b)$**: continuous at all points of the interval [slide 22].
- **Continuous on a closed interval $[a,b]$** (handwritten): continuous on $(a,b)$, plus $\lim_{x\to a^+}f(x)=f(a)$ and $\lim_{x\to b^-}f(x)=f(b)$ [slide 22].
- **Secant**: a line that cuts a curve at 2 points [slide 6].
- **Tangent**: the limiting position of the secant as $h\to 0$; it touches the curve at the point [slide 6].
- **Chord**: the segment joining two points of a curve (circle), lying inside it [slide 6].
- **Corner**: a point where 2 straight lines of different slopes meet [slide 23].
- **Cusp**: a point where 2 curves of different slopes meet; in the slide's figure both one-sided slopes are infinite [slide 24].
- **Vertical tangent**: a tangent at 90° to the x-axis, with slope → ∞ [slide 25].
- **Critical point** (of a modulus function): the point where the expression inside the modulus becomes zero, i.e. the vertex of the "V" [slide 29].
- **Greatest integer function** $[x]$: the greatest integer less than or equal to $x$ [slides 10, 58, 59].
- **Fractional part** $\{x\}=x-[x]$, which lies in $[0,1)$ [slides 12, 13, 59].

## 4. Formulas

| Formula | Meaning of symbols | Conditions / when valid | Source |
|---|---|---|---|
| $f'(x)=\lim_{h\to0}\dfrac{f(x+h)-f(x)}{h}$ | $h$ = small increment in $x$ | Wherever the limit exists | [slide 2] |
| $f'(x)=\dfrac{dy}{dx}$ | $y=f(x)$ | Rate of change of $y$ w.r.t. $x$ | [slide 2] |
| $Lf'(c)=\lim_{h\to0^-}\dfrac{f(c+h)-f(c)}{h}$ | LHD at $c$ | — | [slide 3] |
| $Rf'(c)=\lim_{h\to0^+}\dfrac{f(c+h)-f(c)}{h}$ | RHD at $c$ | — | [slide 3] |
| LHD $=\lim_{h\to0}\dfrac{f(a)-f(a-h)}{h}=\dfrac{f(a)-f(a-h)}{a-(a-h)}=\ell$ | $h>0$, very small | Conventional method | [slide 7] |
| RHD $=\lim_{h\to0}\dfrac{f(a+h)-f(a)}{h}=\dfrac{f(a+h)-f(a)}{(a+h)-a}=m$ | $h>0$, very small | Conventional method | [slide 7] |
| $\ell=m=$ finite $\Rightarrow f$ differentiable at $x=a$ | $\ell$ = LHD, $m$ = RHD | Both must be finite | [slide 7] |
| $f(a^-)=f(a^+)=f(a)$ and $f'(a^+)=f'(a^-)=$ finite $\Rightarrow$ differentiable | — | Method when $f'$ is known | [slide 8] |
| $\dfrac{dy}{dx}=\dfrac{f(x_2)-f(x_1)}{x_2-x_1}=\tan\theta$ | Slope of the secant through $x_1, x_2$ | Algebraic meaning | [slide 4] |
| Slope of tangent $=\tan\theta=f'(x)$ | $\theta$ = angle of the tangent with the horizontal, measured towards the right | Geometric meaning | [slide 5] |
| Continuity: $\lim_{x\to c^-}f=\lim_{x\to c^+}f=f(c)$ | — | All 3 finite and equal | [slide 21] |
| Differentiability: $\lim_{h\to0}\dfrac{f(c+h)-f(c)}{h}=\lim_{h\to0}\dfrac{f(c)-f(c-h)}{h}$ | — | Both finite and equal | [slide 21] |
| Piecewise rule at the joint $b$: $g(b)=h(b)$ and $g'(b)=h'(b)$ | $g'(b)$ = LHD, $h'(b)$ = RHD | $g$ differentiable left of $b$, $h$ right of $b$ | [slide 34] |
| Vertical line: slope → ∞; horizontal line: slope → 0 | — | — | [slide 24] |
| $\tan 90°=\infty$ | — | Vertical tangent ⇒ non-differentiable | [slide 25] |
| $\sin(m\pi)=0$, so $\sin(1/x)=0$ at $x=\dfrac{1}{m\pi}$ | $m$ integer | Zeros of $x\sin(1/x)$ | [slide 14] |
| $\lim_{x\to I^-}[x]=I-1,\ \lim_{x\to I^+}[x]=I$ | $I$ = integer | Jump of $[x]$ at an integer | [slide 10] |
| $\lim_{x\to I^-}\{x\}=1,\ \lim_{x\to I^+}\{x\}=0$ | $I$ = integer | Jump of $\{x\}$ at an integer | [slide 12] |
| $\dfrac{d}{dx}|x|=\begin{cases}1,&x>0\\-1,&x<0\end{cases}$; undefined at 0 | — | Corner at 0 | [slide 20] |
| $|x-1|+|x+1|=\begin{cases}-2x,&x<-1\\2,&-1<x<1\\2x,&x>1\end{cases}$ | — | — | [slide 29] |
| $\tan^{-1}(\infty)=\pi/2,\ \tan^{-1}(-\infty)=-\pi/2$ | — | Used in Example 7 | [slide 28] |
| $\dfrac{d}{dx}\sqrt{x+1}=\dfrac{1}{2\sqrt{x+1}}$ | — | Used in Example 12 | [slide 35] |
| $\dfrac{d}{dx}(-\cos x)=\sin x,\ \dfrac{d}{dx}\ln x=\dfrac1x$ | — | Used in Example 13 | [slide 36] |
| $\dfrac{d}{dx}3^x=3^x\ln 3$ (added) | — | Used in Example 11 | [slide 33] |

## 5. Derivations

### 5.1 From the secant slope to the derivative (tangent as the limit of the secant) [slides 4, 6]
1. Take two points on the curve, $(x_1, f(x_1))$ and $(x_2, f(x_2))$. The slope of the secant joining them is $\tan\theta=\frac{f(x_2)-f(x_1)}{x_2-x_1}$ [slide 4].
2. Put $x_1=a$ and $x_2=a+h$: the slope becomes $\frac{f(a+h)-f(a)}{h}$ [slide 6].
3. As $h\to 0$, the second point slides onto the first and the secant becomes the tangent at $x=a$ [slide 6].
4. So the slope of the tangent is $\lim_{h\to0}\frac{f(a+h)-f(a)}{h}=f'(a)$ [slides 2, 6].
5. Approaching from the right (using $a+h$) gives the RHD; approaching from the left (using $a-h$) gives the LHD. A unique tangent exists only if the two agree [slides 6, 7].

### 5.2 LHD and RHD written as secant slopes [slide 7]
- LHD $=\lim_{h\to0}\frac{f(a)-f(a-h)}{h}$. The denominator is $h = a-(a-h)$, the run between the points $a-h$ and $a$, so this is the slope of the left secant.
- RHD $=\lim_{h\to0}\frac{f(a+h)-f(a)}{h}$. The denominator is $h=(a+h)-a$, so this is the slope of the right secant.
- If $\ell = m$ and both are finite, $f$ is differentiable at $x=a$.

### 5.3 Differentiability ⇒ continuity (theorem; proof steps added) [slides 9, 18]
- The theorem is stated on slide 18: if a function is differentiable at a point, it is necessarily continuous there, but the converse is not necessarily true.
- Proof (added): $f(a+h)-f(a)=\frac{f(a+h)-f(a)}{h}\cdot h$. Taking $h\to 0$ gives $f'(a)\cdot 0=0$, so $\lim_{h\to0}f(a+h)=f(a)$, i.e. $f$ is continuous at $a$.
- The converse fails: $|x|$ (Example 6), $x\sin(1/x)$ (Example 3) and $x\tan^{-1}(1/x)$ (Example 7) are continuous at 0 but not differentiable there [slides 14, 19, 28].

## 6. Worked examples and solved questions

### Example 1: Differentiability of $f(x)=[x]$ [slides 10, 11]
**At an integer point $I$:**
- $\lim_{x\to I^-}[x]=I-1$ and $\lim_{x\to I^+}[x]=I$.
- LHL ≠ RHL, so the function is not continuous at an integer point and therefore **not differentiable**.

**At a non-integer point $a$:**
- $[x]$ is continuous there.
- LHD $=\lim_{h\to0}\frac{f(a)-f(a-h)}{h}=0$ and RHD $=\lim_{h\to0}\frac{f(a+h)-f(a)}{h}=0$, because $f$ is constant near $a$ so the numerators are 0.
- LHD = RHD, so the function is both continuous and differentiable at non-integer points.

**Answer:** $[x]$ is differentiable on $\mathbb{R}\setminus\mathbb{Z}$ and not differentiable at integers.
**Key idea:** discontinuity rules out differentiability immediately.

### Example 2: Differentiability of $f(x)=\{x\}$ [slides 12, 13]
**At an integer point:** $\{x\}$ is not continuous there.
- $\lim_{x\to I^+}\{x\}=0$ and $\lim_{x\to I^-}\{x\}=1$, so LHL ≠ RHL.
- The limit does not exist, so the function is discontinuous and **non-differentiable**.

**At a non-integer point:**
- Both LHL and RHL converge to the function value, so the limit exists and the function is continuous.
- Locally the graph is a straight line of constant slope 1, so $\frac{f(a+h)-f(a)}{h}=\frac{f(a)-f(a-h)}{h}=1$.

**Answer:** $\{x\}$ is continuous and differentiable for $x\notin\mathbb{Z}$, and not differentiable at integers.

### Example 3: Show $f(x)=\begin{cases}x\sin\frac1x,&x\ne0\\0,&x=0\end{cases}$ is continuous but not differentiable at $x=0$ [slides 14, 15]
**Continuity:**
- LHL: $\lim_{h\to0}(0-h)\sin\left(-\frac1h\right)=\lim_{h\to0}-h\sin\left(-\frac1h\right)=\lim_{h\to0}h\sin\left(\frac1h\right)=0$. The factor $h\to 0$, while $\sin(1/h)$ is "finite but uncertain", i.e. bounded between −1 and 1.
- RHL: $\lim_{h\to0}(0+h)\sin\frac1h=\lim_{h\to0}h\sin\frac1h=0$.
- LHL = RHL = 0 = $f(0)$, so $f$ is **continuous at $x=0$**.

**Differentiability:**
- RHD $=\lim_{h\to0}\frac{f(0+h)-f(0)}{h}=\lim_{h\to0}\frac{h\sin(1/h)-0}{h}=\lim_{h\to0}\sin(1/h)$.
- This limit is **oscillatory and uncertain**, so it does not exist and $f$ is **non-differentiable** at 0.
- Graph: the curve lies between $y=x$ and $y=-x$, and its tangent slope near 0 keeps swinging between $+1$ and $-1$.

**Key idea:** a bounded factor multiplied by something that → 0 gives a limit of 0, but after dividing by $h$ the bounded oscillating factor is all that remains.

### Example 4: $f(x)=1+x$ for $x<2$, $f(x)=5-x$ for $x\ge 2$. Is $f$ differentiable at $x=2$? [slide 16]
1. $f(2)=5-2=3$.
2. LHL $=\lim_{x\to2^-}(1+x)=3$ and RHL $=\lim_{x\to2^+}(5-x)=3$.
3. LHL = RHL = $f(2)$, so $f$ is **continuous at $x=2$**.
4. Note: the derivative should also be continuous at the joint.
5. $f'(x)=1$ for $x<2$ and $-1$ for $x\ge 2$, so RHD $=-1$ and LHD $=1$.
6. LHD ≠ RHD, so $f$ is **not differentiable at $x=2$**.

**Key idea:** continuity alone does not give differentiability. This is a corner.

### Example 5: $f(x)=x$ for $x<1$; $2-x$ for $1\le x\le 2$; $-2+3x-x^2$ for $x>2$. Differentiable at $x=1$ and $x=2$? [slide 17]
The teacher circles the "≤" signs in the middle range.

**Values:** $f(1)=2-1=1$ and $f(2)=2-2=0$.

**At $x=1$:**
- LHL $=\lim_{x\to1^-}x=1$ and RHL $=\lim_{x\to1^+}(2-x)=1$. LHL = RHL = $f(1)$, so it is continuous.
- $f'(x)=1$ for $x<1$; $-1$ for $1\le x\le 2$; $3-2x$ for $x>2$.
- At $x=1$: RHD $=-1$ and LHD $=1$, so **not differentiable**.

**At $x=2$:**
- LHL $=\lim_{x\to2^-}(2-x)=0$ and RHL $=\lim_{x\to2^+}(-2+3x-x^2)=-2+6-4=0$. LHL = RHL = $f(2)$, so it is continuous.
- LHD $=-1$ and RHD $=\lim_{x\to2}(3-2x)=-1$.
- LHD = RHD, so it is **differentiable at $x=2$**.

**Answer:** not differentiable at $x=1$; differentiable at $x=2$.

### Example 6: $f(x)=|x|$ is continuous at $x=0$ but not differentiable at $x=0$ [slides 19, 20]
**Continuity:**
- LHL: $\lim_{h\to0}|0-h|=\lim_{h\to0}h=0$; RHL: $\lim_{h\to0}|0+h|=\lim_{h\to0}h=0$.
- $f(0)=0$, so LHL = RHL = $f(0)$ and $f$ is continuous.

**Differentiability:**
- RHD $=\lim_{h\to0}\frac{f(0+h)-f(0)}{h}=\lim_{h\to0}\frac{|h|-|0|}{h}=1$.
- LHD $=\lim_{h\to0}\frac{f(0)-f(0-h)}{h}=\lim_{h\to0}\frac{|0|-|0-h|}{h}=\lim_{h\to0}\frac{0-h}{h}=-1$.
- LHD ≠ RHD, so $f$ is **non-differentiable** at 0.

**Graph:** slope $+1$ (45°) for $x>0$ and $-1$ (135°) for $x<0$. The slope changes suddenly at $x=0$, a sharp edge [slide 20].

### Example 7: $f(x)=\begin{cases}x\tan^{-1}\frac1x,&x\ne0\\0,&x=0\end{cases}$; discuss continuity and differentiability at $x=0$ [slide 28]
**Continuity:**
- LHL: $\lim_{h\to0}(0-h)\tan^{-1}\left(\frac{1}{0-h}\right)=\lim_{h\to0}-h\tan^{-1}\left(-\frac1h\right)=-0\cdot\tan^{-1}(-\infty)=-0\times\left(-\frac{\pi}{2}\right)=0$.
- RHL: $\lim_{h\to0}(0+h)\tan^{-1}\left(\frac1h\right)=0\times\tan^{-1}(\infty)=0\times\frac{\pi}{2}=0$.
- $f(0)=0$, so LHL = RHL = $f(0)$ and $f$ is **continuous at $x=0$**.

**Differentiability:**
- RHD $=\lim_{h\to0}\frac{f(0+h)-f(0)}{h}=\lim_{h\to0}\frac{h\tan^{-1}(1/h)-0}{h}=\tan^{-1}\infty=\frac{\pi}{2}$. The $h$ cancels.
- LHD $=\lim_{h\to0}\frac{f(0)-f(0-h)}{h}=\lim_{h\to0}\frac{0+h\tan^{-1}(-1/h)}{h}=\tan^{-1}(-\infty)=-\frac{\pi}{2}$.
- LHD ≠ RHD, so $f$ is **not differentiable** at 0.

**Contrast with Example 3:** here the one-sided limits exist but differ, whereas there they did not exist at all.

### Example 8: $f(x)=|x-1|+|x+1|$; discuss continuity and differentiability [slide 29]
1. Critical points (vertices) are at $x=-1$ and $x=1$.
2. Open the moduli: $|x-1|=x-1$ for $x>1$, $1-x$ for $x<1$; $|x+1|=x+1$ for $x>-1$, $-x-1$ for $x<-1$.
3. Piecewise form:
   - $x<-1$: $f=1-x-x-1=-2x$
   - $-1<x<1$: $f=1-x+1+x=2$
   - $x>1$: $f=x-1+x+1=2x$
4. Graph: slope $-2$, then a flat line at height 2, then slope $+2$. It is the sum of the two dotted V-graphs.
5. At $x=\pm1$ the values match ($f=2$), so $f$ is continuous everywhere. The slopes jump ($-2\to0$ at $x=-1$, $0\to2$ at $x=1$).

**Answer:** **continuous everywhere, but not differentiable at $x=-1$ and $x=1$.**

![Slide 29: |x−1| + |x+1| is −2x, 2, 2x; corners at the critical points x = ±1](slides/p29.jpg)

### Example 9: If $f$ is differentiable at $x=a$, find $\lim_{x\to a}\frac{x^2f(a)-a^2f(x)}{x-a}$ [slide 30]
Options: (a) $-a^2f'(a)$ (b) $a^2f'(a)$ (c) $2af(a)-a^2f'(a)$ (d) $2af(a)+a^2f'(a)$
1. Direct substitution gives $\frac{a^2f(a)-a^2f(a)}{a-a}=\frac00$, so L'Hôpital's rule applies.
2. Differentiate the numerator and denominator with respect to $x$: $\lim_{x\to a}\frac{2xf(a)-a^2f'(x)}{1}$.
3. Put $x=a$: $2af(a)-a^2f'(a)$.

**Answer: (c)** $2af(a)-a^2f'(a)$.
**Key idea:** differentiability at $a$ is what allows $f'(a)$ to appear. Keep $f(a)$ constant while differentiating with respect to $x$.

### Example 10: $f(x)=x-3$ for $x<0$, $x^2-3x+2$ for $x\ge0$; $g(x)=f(|x|)+|f(x)|$. Discuss the differentiability of $g$ [slides 31, 32]
**Graph of $f$:**
- For $x<0$, a line ending at $-3$ as $x\to 0^-$ (open end).
- For $x\ge0$, a parabola starting at $f(0)=2$, with roots $x=1, 2$.
- $f$ itself jumps at $x=0$.

![Slide 31: graph of f: line x−3 ending at −3 for x<0; parabola from 2 at x=0 with roots 1 and 2](slides/p31.jpg)

**$f(|x|)$:**
- $f(|x|)=|x|^2-3|x|+2$ is the right-hand parabola mirrored about the y-axis.
- At $x=0$ there is a peak at height 2 with slopes $-3$ (right) and $+3$ (left) (added), so it is **not differentiable at $x=0$**.

**$|f(x)|$:**
- For $x<0$, $|x-3|=3-x$, which → 3 as $x\to 0^-$, but $|f(0)|=2$. So it is **discontinuous at $x=0$ and hence non-differentiable**.
- For $x\ge0$, the dip of the parabola between 1 and 2 is flipped up, creating corners at $x=1$ and $x=2$, which are **non-differentiable**.

**Combining:** $g$ is non-differentiable at 0 (both parts fail there), and at 1 and 2 (smooth + corner = corner).

**Answer:** $g$ is **differentiable for $x\in\mathbb{R}-\{0,1,2\}$**.

![Slide 32: f(|x|) is symmetric with a peak at 0 (not differentiable); |f(x)| has a jump at 0 and corners at 1 and 2](slides/p32.jpg)

### Example 11: $f(x)=3^x$ for $-1\le x\le1$, $4-x$ for $1<x<4$. Draw the graph and discuss continuity and differentiability at $x=1$ [slide 33]
**Graph:** an exponential rising from $1/3$ at $x=-1$ to 3 at $x=1$, then a straight line falling from 3 to 0 at $x=4$.

**Steps (added):**
- $f(1)=3$, LHL $=3^1=3$, RHL $=4-1=3$, so it is continuous.
- LHD $=3^x\ln3\,|_{x=1}=3\ln3\approx3.30$, while RHD $=-1$.
- LHD ≠ RHD.

**Answer (slide):** **continuous but not differentiable** at $x=1$. The graph shows a peak.

![Slide 33: 3^x rises from 1/3 to 3, then 4−x falls to 0; the peak at x = 1 is continuous but not differentiable](slides/p33.jpg)

### Example 12: Find $k, m$ so that $f$ is differentiable at $x=3$: $f(x)=k\sqrt{x+1}$ for $0<x<3$ (the teacher edits the signs to $\le$), $mx+2$ for $3<x<5$ [slide 35]
Note on the slide: being differentiable means it is **also continuous**.

**Derivative condition:**
- $f'(x)=\frac{k}{2\sqrt{x+1}}$ for $0<x<3$ and $m$ for $3<x<5$.
- Equate them at $x=3$: $\frac{k}{2\sqrt{3+1}}=m\Rightarrow\frac{k}{4}=m\Rightarrow k=4m$.

**Continuity condition:**
- $k\sqrt{3+1}=3m+2\Rightarrow 2k=3m+2$.

**Solve:** $8m=3m+2\Rightarrow m=0.4$ and $k=1.6$.

**Answer:** $k=1.6,\ m=0.4$.
**Key idea:** "differentiable" gives two equations: continuity and LHD = RHD.

### Example 13: multi-piece MCQ [slide 36]
$f(x)=\begin{cases}-x-\frac{\pi}{2},& x\le-\frac{\pi}{2}\\ -\cos x,& -\frac{\pi}{2}<x\le0\\ x-1,& 0<x\le1\\ \ln x,& x>1\end{cases}$

Options:
- (a) $f$ is continuous at $x=-\pi/2$
- (b) $f$ is not differentiable at $x=0$
- (c) $f$ is differentiable at $x=1$
- (d) $f$ is differentiable at $x=-3/2$

**Teacher's working:**
- $f'(x)=-1$ for $x\le-\frac{\pi}{2}$; $\sin x$ for $-\frac{\pi}{2}<x\le0$; $1$ for $0<x\le1$; $\frac1x$ for $x>1$.
- At $x=0$: LHD $=\sin0=0$ and RHD $=1$, so **not differentiable**. (b) is true.
- At $x=1$: LHD $=1$ and RHD $=1/1=1$, so **differentiable**. (c) is true.
- $x=-3/2$ lies in $(-\pi/2, 0]$ because $\pi/2\approx1.571>1.5$. It is inside the smooth $-\cos x$ piece, so **differentiable**. (d) is true.
- At $x=-\pi/2$ the teacher wrote LHL $=-\frac{\pi}{2}-\frac{\pi}{2}=-\pi$, $f(\pi/2)=-\pi$, RHL $=-\cos(-\pi/2)=0$, hence LHL ≠ RHL (discontinuous) and marked (a) ✗.

**Teacher's ticks:** (b), (c), (d).

**Caution (added check):**
- At $x=-\pi/2$: $f(-\pi/2)=-(-\pi/2)-\pi/2=0$ and the RHL is $-\cos(-\pi/2)=0$. So $f$ is actually **continuous** at $-\pi/2$.
- It is even differentiable there: LHD $=-1$, RHD $=\sin(-\pi/2)=-1$.
- The slide's $-\pi$ comes from substituting $+\pi/2$ instead of $-\pi/2$. With correct arithmetic, statement (a) is also true. See sections 7 and 15.

### Example 14: number of points where $h$ is not differentiable [slides 37, 38]
$f(x)=|x|+1$ and $g(x)=x^2+1$ on $\mathbb{R}$; $h(x)=\max\{f,g\}$ for $x\le0$ and $\min\{f,g\}$ for $x>0$.

**Steps (graph on slide 38; algebra added):**
1. The curves intersect where $|x|+1=x^2+1$, i.e. $|x|=x^2$, so $x=0,\pm1$.
2. For $x\le0$ ($\max$):
   - For $x<-1$, $x^2+1$ is larger, slope $2x\to-2$ at $-1$.
   - For $-1<x\le0$, $|x|+1=1-x$ is larger, slope $-1$.
   - So there is a corner at $x=-1$: non-differentiable.
3. At $x=0$: the left side ($\max$) has slope $-1$. The right side ($\min$, $0<x<1$) is $x^2+1$ with slope → 0. They differ, so it is non-differentiable.
4. For $x>0$ ($\min$):
   - For $0<x<1$, $x^2+1$ (slope → 2 at 1).
   - For $x>1$, $x+1$ (slope 1).
   - So there is a corner at $x=1$: non-differentiable.

**Answer: 3** (at $x=-1, 0, 1$).

![Slide 38: h(x) in red: max of |x|+1 and x²+1 for x ≤ 0, min for x > 0; corners at −1, 0, 1](slides/p38.jpg)

## 7. Traps and common mistakes

- **Continuity does not imply differentiability.** Continuity at a point is necessary but not sufficient. Examples 3, 4, 6, 7, 8 and 11 are all continuous but not differentiable [slides 9, 14, 16, 19, 28, 29, 33].
- **Check continuity first.** If $f$ is discontinuous at a point, stop: it cannot be differentiable there (Examples 1, 2, 10; graph case 4) [slides 10, 12, 26, 32].
- **For a piecewise function, matching derivatives is not enough.** You must also check $g(b)=h(b)$. In Example 12 both conditions were needed to find two unknowns [slides 34, 35].
- **LHD/RHD must be finite.** If both one-sided slopes are infinite, as at a cusp or a vertical tangent, the function is still not differentiable [slides 3, 7, 24, 25].
- **$h$ is a small positive number.** In the LHD form $\frac{f(a)-f(a-h)}{h}$, write the point to the left as $a-h$; do not use a negative $h$ there as well [slide 7].
- **Oscillating limits:** $\lim h\sin(1/h)=0$ (bounded × 0), but $\lim\sin(1/h)$ does not exist. Do not cancel carelessly and then claim the limit is 0 [slide 14].
- **$\tan^{-1}$ of $\pm\infty$:** $\tan^{-1}(1/h)\to+\pi/2$ from the right but $\tan^{-1}(-1/h)\to-\pi/2$ from the left. The sign matters [slide 28].
- **Substitute the correct point with its sign.** In Example 13 the slide evaluates the first piece at $+\pi/2$ instead of $-\pi/2$, giving $-\pi$ instead of 0. Re-check the arithmetic at boundary points [slide 36].
- **Check which piece a point belongs to.** $-3/2$ is greater than $-\pi/2\approx-1.571$, so it falls in the $-\cos x$ piece [slide 36].
- **$f(|x|)$ can create a new non-differentiable point at $x=0$** even if $f$ is smooth for $x\ge0$ [slide 32].
- **$|f(x)|$ creates corners where $f$ crosses zero**, and inherits any discontinuity of $f$ [slide 32].
- **max/min functions:** check every intersection point, including $x=0$ where the definition switches from max to min [slide 38].

## 8. Shortcuts and tricks

- **Quick test (when $f'$ is known):** check $f(a^-)=f(a^+)=f(a)$, then check $f'(a^-)=f'(a^+)=$ finite. This is faster than the $h$-limit when the pieces are standard functions [slides 8, 16, 17, 36].
- **Graph-reading rule:** non-differentiable points are exactly the jumps, corners, cusps and vertical tangents [slides 23–27].
- **Always differentiable on $\mathbb{R}$:** polynomials, sinusoids, exponentials. Only check the joints or the critical points of moduli/brackets [slide 27].
- **Modulus functions:** candidates for non-differentiability are only the critical points (zeros inside the moduli). For $|x-1|+|x+1|$ these are $x=\pm1$ [slide 29].
- **$[x]$ and $\{x\}$:** non-differentiable at every integer and differentiable everywhere else [slides 10, 12].
- **$x\cdot(\text{bounded oscillating})$**, e.g. $x\sin(1/x)$ or $x\tan^{-1}(1/x)$, is continuous at 0 but not differentiable. (Added contrast: $x^2\sin(1/x)$ or $x^2\cos(1/x)$ is differentiable at 0; see Assignment Q9.) [slides 14, 28, 48]
- **Limit of the form $\frac{x^2f(a)-a^2f(x)}{x-a}$:** apply L'Hôpital's rule directly. The answer is $2af(a)-a^2f'(a)$ [slide 30].
- **"Find constants for differentiability":** write one equation from continuity and one from LHD = RHD, then solve together [slide 35].
- **Counting non-differentiable points of max/min or modulus compositions:** sketch both graphs, mark the intersections and zero-crossings, and count the corners [slides 32, 38].

## 9. Exam guidance

- The teacher marks these slides **"✱✱ SN"** (starred, high priority): Condition for differentiability [slide 3], Method to check differentiability (both methods) [slides 7, 8], Conditions of differentiability [slide 9], Differentiability via graph (corner, cusp, vertical tangent, discontinuity) [slides 23–26], Summary [slide 27], and Differentiability of a piecewise function [slide 34].
- Question types seen in the examples and assignment:
  - "Is $f$ differentiable at $x=a$?" for piecewise, modulus or bracket functions [slides 16, 17, 33].
  - "Number or set of points of non-differentiability" (MCQ/NAT) [slides 37, 46, 57, 58, 59].
  - "Find constants so $f$ is differentiable" [slide 35].
  - Statement-type MCQs on continuity/differentiability at several points [slides 36, 51].
  - "Once/twice/thrice differentiable" [slides 50, 56].
  - Limit evaluation using $f'(a)$ [slide 30].
  - Mean-value-type bounds using $|f'(x)|\le k$ [slides 52, 53].
- Example 13 [slide 36], Example 14 [slide 37] and Assignment Q11–Q15, Q20 [slides 50–54, 59] are in the style of past competitive-exam (GATE/JEE-type) MCQs and NATs. The slides do not label which are GATE PYQs.

## 10. Teacher tips and study advice

- Handwritten emphasis: the ✱✱ SN marks on the key theory slides indicate what to write in short notes and revise [slides 3, 7, 8, 9, 23–27, 34].
- Otherwise none in this lecture (no spoken advice is available for a PDF-only lecture).

## 11. Motivation

None in this lecture.

## 12. Student doubts and Q&A

None in this lecture.

## 13. Links to other topics and subjects

- **Builds on:** limits and continuity (LHL, RHL, the continuity test), the greatest integer and fractional part functions, the modulus function, and L'Hôpital's rule [slides 8, 10, 12, 21, 30].
- **Leads to (added):** mean value theorems (Rolle's, Lagrange). Assignment Q13–Q14 use the bound $|f(x)-f(a)|\le k|x-a|$ when $|f'|\le k$, which is Lagrange's MVT. Higher-order derivatives also come next (Q11, Q12, Q15, Q17) [slides 50–54, 56].
- **EE applications (added):** waveforms with corners (triangular wave, $|\sin t|$ from rectifiers) and jumps (square wave, unit step) are exactly the non-differentiable points. Their derivatives produce jumps or impulses in Signals & Systems and Network transients, so differentiating an inductor current or capacitor voltage needs this idea.

## 14. Assignments and next lecture

**Assignment Questions (slides 39–59).** Answer key (added): the slides give no answers; these are worked out for checking.

| Q | Question (from slide) | Answer / hint (added) | Source |
|---|---|---|---|
| 1 | Investigate $f(x)=|x|$ for differentiability at $x=0$ | LHD $=-1$, RHD $=1$, so not differentiable | [slide 40] |
| 2 | $y=\sqrt[3]{x}$ is defined and continuous for all $x$; does it have a derivative at $x=0$? | $\lim_{h\to0}h^{1/3}/h=h^{-2/3}\to\infty$: vertical tangent, so no finite derivative | [slide 41] |
| 3 | Prove $f(x)=[x]$, $0<x<3$ is not differentiable at $x=1$ and $x=2$ | LHL $=0$, RHL $=1$ at 1 (and $1, 2$ at 2): discontinuous, so not differentiable | [slide 42] |
| 4 | Prove $f(x)=|x-1|$, $x\in\mathbb{R}$, is not differentiable at $x=1$ | LHD $=-1$, RHD $=+1$ | [slide 43] |
| 5 | Discuss differentiability of $f(x)=x|x|$ at $x=0$ | $f=x^2$ ($x\ge0$), $-x^2$ ($x<0$); $f'(0^\pm)=0$, so differentiable, with $f'(0)=0$ | [slide 44] |
| 6 | Show $f(x)=[x^2-2x]/[x-3]$ is continuous at $x=4$ | Reading the brackets as ordinary parentheses: rational function, denominator $\ne0$ at 4, $f(4)=8$, so continuous (see §15) | [slide 45] |
| 7 | $f(x)=||x-1|-1|$: all points where $f$ is not differentiable: (a) 1 (b) 1,2 (c) ±1 (d) 0,1,2 | Corner of $|x-1|$ at 1; zeros of $|x-1|-1$ at 0, 2. **(d) 0, 1, 2** | [slide 46] |
| 8 | Set of all points where $f(x)=\frac{x}{1+|x|}$ is differentiable | $f'(0^+)=f'(0^-)=1$, so differentiable on **all of $\mathbb{R}$** | [slide 47] |
| 9 | Show $f(x)=x^2\cos(1/x)$ ($x\ne0$), $0$ ($x=0$) is differentiable at 0 but $f'$ is not continuous at 0 | $f'(0)=\lim h\cos(1/h)=0$; for $x\ne0$, $f'=2x\cos(1/x)+\sin(1/x)$, which has no limit at 0 | [slide 48] |
| 10 | Graph and discuss continuity/differentiability at $x=1$ of $3^x$ on $[-1,1]$, $4-x$ on $(1,4)$ | Same as Example 11: continuous, not differentiable | [slide 49] |
| 11 | $f(x)=|x|^3$ at $x=0$ is: (a) continuous not diff. (b) once not twice (c) twice not thrice (d) thrice | $f'=3x|x|$, $f''=6|x|$, $f'''$ does not exist at 0. **(c)** | [slide 50] |
| 12 | $f=x^2$ ($x\ge0$), $-x^2$ ($x<0$): which is true? | $f=x|x|$, $f'=2|x|$ is continuous but not differentiable at 0. **(d)** | [slide 51] |
| 13 | $f$ differentiable, $f(-1)=0$, $|f'(x)|\le2$; which inequality holds on $[-2,2]$? (a) $f\le2x+1$ (b) $f\le\frac12|x|$ (c) $f\le2|x|$ (d) $f\le\frac12|x+1|$ | MVT: $|f(x)|\le2|x+1|$. None of the printed options matches exactly; check the original question (see §15) | [slide 52] |
| 14 | $f$ continuous on $[-3,3]$, differentiable on $(-3,3)$, $f'\le2$, $f(-3)=7$; $f(3)$ is at most ___ | $f(3)\le7+2\cdot6=$ **19** | [slide 53] |
| 15 | $f'$ continuous, $f'(0)=1$, $f''(0)$ does not exist, $g=xf'(x)$: find $g'(0)$ | $g'(0)=\lim_{h\to0}\frac{hf'(h)}{h}=f'(0)=1$. **(c)** | [slide 54] |
| 16 | $f=-1$ on $[-2,0]$, $x-1$ on $(0,2]$; $g=f(|x|)+|f(x)|$; test differentiability on $(-2,2)$ | $g=-x$ on $(-2,0]$, $0$ on $(0,1)$, $2x-2$ on $[1,2)$; not differentiable at **$x=0, 1$** | [slide 55] |
| 17 | Set of points where $f=x|x|$ is twice differentiable | $f''=2\,\text{sgn}(x)$, undefined at 0, so **$\mathbb{R}-\{0\}$** | [slide 56] |
| 18 | $f(x)=|1-x|$; points where $\sin^{-1}(f(|x|))$ is non-differentiable: (a) {0,1} (b) {0,−1} (c) {0,1,−1} (d) none | Corners of $|1-|x||$ at $0,\pm1$. **(c)** | [slide 57] |
| 19 | $f=[\sin x]+[\cos x]$, $x\in[0,2\pi]$: number of non-differentiable points: (a) 2 (b) 3 (c) 5 (d) 4 | Jumps at $\pi/2, \pi, 3\pi/2$ inside, plus the endpoints $0, 2\pi$. Usual key: **(c) 5** | [slide 58] |
| 20 | $f=|2x-1|+|2x+1|$, $g=x-[x]$ on $(-1,1)$; $c$ = discontinuities of $f\circ g$, $d$ = non-differentiable points; find $c+d$ | $c=1$ (at 0), $d=3$ (at $-\tfrac12, 0, \tfrac12$). **$c+d=4$** | [slide 59] |

**Next lecture:** not stated on the slides.

## 15. Unclear or possibly mistranscribed parts

- **"✱✱ SN"** annotations [slides 3, 7, 8, 9, 23–27, 34]: the meaning of "SN" is not written. Best guess: "Short Notes", i.e. important points to copy into the revision notes.
- **Slide 10/12 symbol "I"**: written as a script $\mathcal{I}$ in $\lim_{x\to I^-}$. Read as "an integer $I$".
- **Slide 17 circled "≤"**: the teacher circles both "≤" signs in $1\le x\le2$. This is probably to emphasise that $x=1$ and $x=2$ belong to the middle piece, which is how $f(1)=1$ and $f(2)=0$ are computed.
- **Slide 34**: the "<" in "$b<x<c$" is overwritten in red. It probably changes to $b\le x<c$, so that $f(b)$ is defined and continuity can be tested.
- **Slide 35**: the "<" signs in "$0<x<3$" and "$3<x<5$" are overwritten in red, probably as "≤" at $x=3$. Without that, $f(3)$ would be undefined.
- **Slide 36 (Example 13), arithmetic error on the slide**: "LHL: $-\pi/2-\pi/2=-\pi$, $f(\pi/2)=-\pi$". The correct value is $f(-\pi/2)=-(-\pi/2)-\pi/2=0$, which equals the RHL $-\cos(-\pi/2)=0$. So $f$ **is** continuous (and differentiable) at $-\pi/2$, and option (a) is also true. If the original exam question asks for the single correct/incorrect statement, verify it with the original source.
- **Slide 36**: a "−3/2" with a double underline next to the $\sin x$ branch of $f'$. Read as: "$x=-3/2$ lies in this branch, so $f'(-3/2)=\sin(-3/2)$ exists".
- **Slide 29**: a stray "−2" below the graph near the origin. It has no clear role and is possibly a leftover mark.
- **Slide 15**: the annotations "$1/4\pi\to1/12\pi$, $1/3\pi\to1/6\pi$, $1/2\pi\to1/2\pi$, $1/\pi$". Read as the gaps between successive zeros of $x\sin(1/x)$ ($1/3\pi-1/4\pi=1/12\pi$, etc.), showing the oscillation getting faster near 0.
- **Assignment Q6 [slide 45]**: "$f(x)=[x^2-2x]/[x-3]$". If the square brackets meant the greatest integer function, $f$ would be discontinuous at $x=4$ (just left of 4, $[x^2-2x]=7$). So the brackets are most likely ordinary parentheses, giving $f(4)=8$, continuous.
- **Assignment Q13 [slide 52]**: from $f(-1)=0$ and $|f'|\le2$, the valid bound is $f(x)\le2|x+1|$. None of the four printed options follows exactly. Option (a) "$2x+1$" or (d) may be a misprint of "$2|x+1|$". Check against the original question.
- **Assignment Q18 [slide 57]**: "$\sin^{-1}(f|x|)$" is read as $\sin^{-1}(f(|x|))=\sin^{-1}|1-|x||$.
- **Assignment Q19 [slide 58]**: the count depends on whether the endpoints $0$ and $2\pi$ are included (3 interior jumps, 5 with endpoints).

## 16. Class admin and logistics

None in this lecture.

## Audit log
- Checked every formula and worked answer against the pages: Examples 1–14 [slides 10–38] and the assignment answers, including a re-derivation of Q16, Q19 and Q20 [slides 55, 58, 59]. No errors were found in the draft. The slide's own arithmetic slip in Example 13 [slide 36] was already flagged in §6, §7 and §15.
- Added to §1: slide 7 labels the LHD/RHD approach "Method 2 – Conventional method"; the method on slide 8 has no number [slides 7, 8].
- Added to §2.3: the comparison table's definition of differentiation as the slope of the graph at $x=a$ [slide 21].
- Added to §2.6: the printed Condition 3 ("Every differentiable is continuous, but the converse is not true") and the comparison table's last row (not all continuous functions are differentiable; all differentiable functions are continuous) [slides 9, 22].
- Added to §2.13: the printed wording of the two points on the piecewise-function slide [slide 34].
- Embedded 2 diagram slides that were missing: the corner graph [slide 23] in §2.11 and the graph of $f$ for Example 10 [slide 31] in §6.
- Nothing else was missing. Pages re-read in full during this audit: 2, 3, 7–10, 12, 14, 16–23, 27–38, 39, 45, 51, 52, 54, 55, 58, 59. The remaining pages are either diagram slides already embedded and described (4, 5, 6, 11, 13, 15, 24, 25, 26) or printed assignment questions already transcribed in §14 (40–44, 46–50, 53, 56, 57); these were not re-opened.
