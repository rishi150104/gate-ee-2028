# Engineering Mathematics - Lecture 9 : Application of Derivatives (Part 1) - Approximation, Tangent & Normal, Mean Value Theorems

## 1. Lecture overview

This is a PDF-only lecture: the teacher's annotated slides are the only source. The topics come in this order:

1. Title: "Application of Derivative Part-01" [slide 1]
2. Approximation using differentials, $\Delta y \approx \frac{dy}{dx}\Delta x$. Examples: $\sqrt{101}$, the change in a circle's area, and a coffee-filter rate problem [slides 2-6]
3. Tangent and normal at a point: slopes, equations, worked examples (implicit curve, tangent parallel to the x-axis, tangent parallel to a given line) [slides 7-13]
4. Rolle's theorem: statement, geometric meaning, maxima/minima alternate, concavity from $y''$, examples [slides 14-20]
5. Lagrange's Mean Value Theorem (LMVT): statement, geometric meaning (slope of chord = slope of tangent), examples [slides 21-25]
6. Cauchy's Mean Value Theorem (CMVT): statement, link to LMVT, example [slides 26-27]
7. Bolzano theorem (root location), "Intermediate Value Theorem" for derivatives, Darboux theorem [slides 28-30]
8. Practice questions on limits: degree-mode $\sin$, $0\cdot\infty$, $\infty-\infty$, $0^\infty$ and $\infty^0$ forms [slides 31-37]
9. Assignment: 20 questions (numbered 01-21, no Q7) on MVTs, tangents/normals, and roots [slides 38-58]

**Prerequisites assumed:** differentiation rules (product, chain, implicit differentiation), the slope-point form of a line, continuity and differentiability, limits and L'Hospital's rule (from earlier lectures), and the linear (first-order) Taylor approximation [slides 2, 9, 32-37].

## 2. Concepts and intuition

### 2.1 Approximation using differentials
- For $y=f(x)$, the "differential of $y$" is linked to the differential coefficient of $y$ with respect to $x$. A small change $\Delta x$ in $x$ gives a change in $y$ of approximately $\Delta y = \frac{dy}{dx}\cdot\Delta x$ [slide 2].
- The idea comes from $\frac{dy}{dx}\approx \frac{f(x+\Delta x)-f(x)}{\Delta x}$. The numerator $f(x+\Delta x)-f(x)$ is $\Delta y$ (the teacher braces it as $\Delta y$) [slide 2].
- Rearranged: $f(x+\Delta x) \approx f(x)+\frac{dy}{dx}\Delta x$. This is also the **linear approximation of the Taylor series** (keep only the first-derivative term) [slide 2].
- Handwritten: **"valid for small value of $\Delta x$"**. The approximation only works when the step is small compared with $x$ [slide 2].
- Method used in every example: pick a convenient nearby point $x_0$ where $f(x_0)$ is easy to compute. Find $\Delta x = x - x_0$, compute $\Delta y = f'(x_0)\Delta x$, then $y \approx y_0 + \Delta y$ [slides 3, 4].
- Rates: the same relation works with rates. In the coffee problem, the volume rate ($100\ \text{cm}^3/\text{min}$) divided by $dV/dh$ gives the rate at which the level rises [slides 5, 6].

### 2.2 Tangent and normal at a point
- For a continuous curve $y=f(x)$ and a point $P(x_1,y_1)$ on it, $\left(\frac{dy}{dx}\right)_{(x_1,y_1)}$ is the slope of the tangent to the curve at $P$ [slide 7].
- Geometrically, $\left(\frac{dy}{dx}\right)_P=\tan\theta$, where $\theta$ is the angle the tangent makes with the positive x-axis [slide 7].
- The **normal** at $P$ is the line through $P$ perpendicular to the tangent [slide 8].
- When two lines are perpendicular (they cut each other at $90^\circ$), the product of their slopes is $-1$: $m_1m_2=-1$, so $m_2=-\frac{1}{m_1}$ [slide 8].
- So slope of normal $= -\frac{1}{(dy/dx)_P} = -\left(\frac{dx}{dy}\right)_P$ [slide 8].
- Once you have the slope, "write the equation using **slope-point form**": $y-y_1=m(x-x_1)$ [slides 8, 12].
- A tangent **parallel to the x-axis** has slope $0$, so set $\frac{dy}{dx}=0$ [slide 10].
- A tangent **parallel to a given line** $y=mx+c$ has the same slope $m$, so set $\frac{dy}{dx}=m$ and solve for the points [slide 11].
- For an **implicit function** (e.g. $x^3+3xy+y^3=2$), differentiate both sides with respect to $x$, treating $y$ as a function of $x$, and solve for $dy/dx$ [slide 9].

![Slide 7: tangent and normal at P(x1, y1); theta is the tangent's angle with the x-axis, so dy/dx = tan(theta)](slides/p07.jpg)

### 2.3 Rolle's theorem: meaning
- If $f$ is continuous on $[a,b]$, differentiable on $(a,b)$, and $f(a)=f(b)$, then some $c\in(a,b)$ has $f'(c)=0$ [slide 14].
- Teacher's note: when these conditions hold, **$c$ is a point of maxima or minima** [slide 14].
- Geometrically, Rolle's theorem says that at some point the **tangent is parallel to the x-axis** [slide 15].
- Intuition (handwritten): "If the function value at both end points is equal, the graph must take a turn at some point in between, and at that point $f'(x)=0$" [slide 15].
- In the figure, P is a maximum (top of a hump, $y''<0$) and P' is a minimum (bottom of a dip, $y''>0$). Both have horizontal tangents between points at equal height (A, B and A', B') [slide 15].
- **Maxima and minima alternate** on a continuous curve: "between every 2 maxima there must be a minima." At a maximum the values on either side are less than the maximum; at a minimum they are more [slide 16].
- **Concavity from $y''$**: $y''<0$ means concave downwards (a maximum when $dy/dx=0$); $y''>0$ means concave upwards (a minimum when $dy/dx=0$) [slide 17].
- Rolle's theorem is useful for finding the maxima and minima of a function of a single variable [slide 17].
- **Rolle's theorem is the fundamental theorem behind all the different Mean Value Theorems** [slide 17].

![Slide 15: Rolle's theorem geometrically: equal end heights f(a) = f(b) force a horizontal tangent at c (maximum P with y''<0, minimum P' with y''>0)](slides/p15.jpg)

![Slide 16: on a continuous curve maxima and minima alternate; neighbours are lower than a maximum and higher than a minimum](slides/p16.jpg)

![Slide 17: concavity: y''<0 gives a cap shape (maximum), y''>0 gives a cup shape (minimum), both with dy/dx = 0 at the turning point](slides/p17.jpg)

### 2.4 Lagrange's Mean Value Theorem (LMVT): meaning
- LMVT drops the condition $f(a)=f(b)$. If $f$ is continuous on $[a,b]$ and differentiable on $(a,b)$, some $c\in(a,b)$ has $f'(c)=\frac{f(b)-f(a)}{b-a}$ [slide 21].
- When $f(b)=f(a)$, this gives $f'(c)=0$, which is Rolle's theorem. So **Rolle's theorem follows from LMVT** as a special case [slide 21].
- Geometrically: **slope of chord AB = slope of tangent** at some point $c$ [slide 22].
- Handwritten: "LMVT states that the slope of the tangent at some point must equal the slope of the secant between the end points." Slope of secant (chord) $=\frac{f(b)-f(a)}{b-a}$ [slide 22].
- Method: (1) compute $f(a)$ and $f(b)$; (2) compute the secant slope; (3) set $f'(c)$ equal to it and solve; (4) **keep only the roots that lie in $(a,b)$** [slides 23-25].

![Slide 22: LMVT geometry: the tangent at x = c is parallel to the chord joining A(a, f(a)) and B(b, f(b))](slides/p22.jpg)

### 2.5 Cauchy's Mean Value Theorem (CMVT): meaning
- CMVT deals with two functions $f$ and $g$, both continuous on $[a,b]$ and differentiable on $(a,b)$, with $g'(x)\ne0$. Then some $c\in(a,b)$ has $\frac{f'(c)}{g'(c)}=\frac{f(b)-f(a)}{g(b)-g(a)}$ [slide 26].
- The teacher shows this as LMVT for $f$ divided by LMVT for $g$: $f'(c)=\frac{f(b)-f(a)}{b-a}$ and $g'(c)=\frac{g(b)-g(a)}{b-a}$. Dividing cancels $(b-a)$ [slide 26].
- **LMVT is a particular case of CMVT** (take $g(x)=x$) [slide 26].

### 2.6 Bolzano theorem, intermediate value theorem (for $f'$), Darboux theorem
- **Bolzano:** if $f$ is continuous on $[a,b]$ and $f(a)\cdot f(b)<0$ (opposite signs at the two ends), at least one root of $f(x)$ lies between $a$ and $b$ [slide 28].
- The teacher adds that only continuity on $[a,b]$ is needed. **Differentiability on $(a,b)$ is "not necessary"**, even though the printed slide says "C and D" [slide 28].
- Intuition (handwritten): "if the function value changes sign at the 2 end points, it must become 0 at some point in between." The figure shows $f(a)>0$, $f(b)<0$, and the curve crossing the x-axis at the root [slide 28].
- **Intermediate Value Theorem (as stated on the slide, for the derivative):** if $f$ is continuous and differentiable on $[a,b]$ and $f'(a)\ne f'(b)$, there is a $c$ with $f'(c)$ between $f'(a)$ and $f'(b)$. The slide writes $f'(a)<f'(c)<f'(b)$ [slide 29].
- The teacher's reasoning: "the derivative of the function is continuous", so $f'$ equals $f'(a)$ at $a$ and $f'(b)$ at $b$, and at some point $c\in(a,b)$ it takes an in-between value. In the figure $f'(a)$ is +ve, $f'(b)$ is −ve, and $f'(c)=0$ at the peak [slide 29].
- **Darboux:** if $f$ is continuous and differentiable on $[a,b]$ and $f'(a)\,f'(b)<0$, there is at least one $c$ with $a<c<b$ and $f'(c)=0$ [slide 30].
- The teacher's view of Darboux: it is **Bolzano's theorem applied to $f'(x)$**. Since $f$ is differentiable, $f'$ is continuous (teacher's argument). $f'$ changes sign at the two end points, so its value in between must be 0 [slide 30].

![Slide 28: Bolzano: f(a) > 0 and f(b) < 0, so the continuous curve must cross the x-axis (root of f(x)) between a and b](slides/p28.jpg)

![Slide 29: derivative intermediate value: f'(a) +ve and f'(b) -ve, so f'(c) = 0 at the peak c in between](slides/p29.jpg)

### 2.7 Limits practice (revision of indeterminate forms)
- **Degree vs radian:** $\sin x^\circ$ means the angle is in degrees. Convert to radians first: $x^\circ=\frac{\pi}{180}x$ rad, so $\lim_{x\to0}\frac{\sin x^\circ}{x}=\frac{\pi}{180}$, not 1 [slide 32].
- **$0\times\infty$ form:** rewrite as a quotient ($\frac{\log\sin x}{1/x}$) to get $\frac{\infty}{\infty}$, then apply L'Hospital [slide 33].
- **Limit at $\infty$ equal to 0 with unknown coefficients:** combine into one fraction. If the $x^2$ coefficient $\ne0$ the limit goes to $\infty$; if the $x$ coefficient $\ne0$ the limit is finite but non-zero. For the limit to be 0, make both coefficients zero [slide 34].
- **$\infty-\infty$ form:** take $x$ common to get $\frac{1-\sqrt[n]{\cdots}}{1/x}$, which is a $\frac00$ form; then use L'Hospital [slides 35, 36].
- **$0^\infty$ and $\infty^0$ forms:** take logs, $\log y = (\text{exponent})\cdot\log(\text{base})$. Evaluate the limit of $\log y$, then exponentiate [slide 37].

## 3. Definitions

- **Differential of $y$**: for $y=f(x)$, $dy=\frac{dy}{dx}\,dx$, i.e. the differential coefficient of $y$ with respect to $x$ times the change in $x$. For small changes, $\Delta y\approx\frac{dy}{dx}\Delta x$ [slide 2].
- **Slope of tangent at $P(x_1,y_1)$**: $\left(\frac{dy}{dx}\right)_{(x_1,y_1)}=\tan\theta$, where $\theta$ is the angle between the tangent and the x-axis [slide 7].
- **Normal at $P$**: the line perpendicular to the tangent at $P$ and passing through $P$ [slide 8].
- **Perpendicular lines**: two lines that cut each other at $90^\circ$; the product of their slopes is $-1$ [slide 8].
- **Secant / chord**: the straight line joining the end points $A(a,f(a))$ and $B(b,f(b))$ of the curve; slope $\frac{f(b)-f(a)}{b-a}$ [slide 22].
- **Concave downwards**: $y''<0$; the curve bends like a cap, indicating a maximum [slide 17].
- **Concave upwards**: $y''>0$; the curve bends like a cup, indicating a minimum [slide 17].
- **Maxima**: a point where values on either side are less than the value there [slide 16].
- **Minima**: a point where values on either side are more than the value there [slide 16].
- **Root of $f(x)$**: a point where $f(x)=0$, i.e. where the graph meets the x-axis [slide 28].
- **Implicit function**: a relation like $x^3+3xy+y^3=2$ in which $y$ is not given explicitly as $f(x)$ [slide 9].
- **Rolle's theorem**: if a real-valued $f$ is (1) continuous on $[a,b]$, (2) differentiable on $(a,b)$, and $f(a)=f(b)$, then at least one $c\in(a,b)$ has $f'(c)=0$ [slide 14].
- **Lagrange's MVT**: if a real-valued $f$ is (1) continuous on $[a,b]$ and (2) differentiable on $(a,b)$, then at least one $c\in(a,b)$ has $f'(c)=\frac{f(b)-f(a)}{b-a}$ [slide 21].
- **Cauchy's MVT**: if $f,g$ are (1) continuous on $[a,b]$, (2) differentiable on $(a,b)$, with $g'(x)\neq0$, then at least one $c\in(a,b)$ has $\frac{f'(c)}{g'(c)}=\frac{f(b)-f(a)}{g(b)-g(a)}$ [slide 26].
- **Bolzano theorem**: if $f$ is continuous on $[a,b]$ (the slide also says differentiable; the teacher notes this is not necessary) and $f(a)f(b)<0$, at least one root of $f$ lies between $a$ and $b$ [slide 28].
- **Intermediate Value Theorem (slide version)**: if $f$ is continuous and differentiable on $[a,b]$ and $f'(a)\ne f'(b)$, at least one $c$ has $f'(c)$ between $f'(a)$ and $f'(b)$ [slide 29].
- **Darboux theorem**: if $f$ is continuous and differentiable on $[a,b]$ and $f'(a)f'(b)<0$, at least one $c$ with $a<c<b$ has $f'(c)=0$ [slide 30].

## 4. Formulas

| Formula | Meaning of symbols | Conditions / when valid | Source |
|---|---|---|---|
| $\Delta y = \frac{dy}{dx}\cdot\Delta x$ | $\Delta x$: small change in $x$; $\Delta y$: resulting change in $y$ | Small $\Delta x$ only | [slide 2] |
| $\frac{dy}{dx}\approx\frac{f(x+\Delta x)-f(x)}{\Delta x}$ | Numerator is $\Delta y$ | Small $\Delta x$ | [slide 2] |
| $f(x+\Delta x)\approx f(x)+\frac{dy}{dx}\Delta x$ | Linear (first-order) Taylor approximation | Small $\Delta x$ | [slide 2] |
| $y = y_0+\Delta y$ | $y_0=f(x_0)$ at a convenient nearby point | Approximation step | [slides 3, 4] |
| Area of circle $A=\pi r^2$, $\frac{dA}{dr}=2\pi r$ | $r$: radius | Used for $\Delta A=2\pi r\,\Delta r$ | [slide 4] |
| Cylinder volume $V=\pi r^2h$, $\frac{dV}{dh}=\pi r^2$ | $r$: radius (fixed), $h$: liquid height | $r$ constant, so $dV/dh$ does not depend on $h$ | [slide 6] |
| $\left(\frac{dy}{dx}\right)_P=\tan\theta$ | $\theta$: angle of tangent with the x-axis | $f$ differentiable at $P$ | [slide 7] |
| $m_1m_2=-1$, $m_2=-\frac{1}{m_1}$ | Slopes of two perpendicular lines | Neither line vertical/horizontal | [slide 8] |
| Slope of normal $=-\frac{1}{(dy/dx)_{(x_1,y_1)}}=-\left(\frac{dx}{dy}\right)_{(x_1,y_1)}$ | | $dy/dx\neq0$ | [slide 8] |
| Tangent: $y-y_1=\left.\frac{dy}{dx}\right\rvert_{(x_1,y_1)}(x-x_1)$ | Slope-point form | Point $(x_1,y_1)$ on curve | [slide 12] |
| Normal: $y-y_1=\frac{-1}{(dy/dx)_{(x_1,y_1)}}(x-x_1)$ | Slope-point form | $dy/dx\ne0$ | [slide 12] |
| Tangent parallel to x-axis: $\frac{dy}{dx}=0$ | | | [slide 10] |
| Tangent parallel to $y=mx+c$: $\frac{dy}{dx}=m$ | | | [slide 11] |
| Rolle: $f'(c)=0$, $c\in(a,b)$ | | Continuous on $[a,b]$, differentiable on $(a,b)$, $f(a)=f(b)$ | [slide 14] |
| $y''<0$: maximum; $y''>0$: minimum | Concavity | At a point where $dy/dx=0$ | [slides 15, 17] |
| LMVT: $f'(c)=\frac{f(b)-f(a)}{b-a}$ | RHS = slope of chord/secant | Continuous on $[a,b]$, differentiable on $(a,b)$ | [slides 21, 22] |
| CMVT: $\frac{f'(c)}{g'(c)}=\frac{f(b)-f(a)}{g(b)-g(a)}$ | | $f,g$ continuous on $[a,b]$, differentiable on $(a,b)$, $g'(x)\ne0$ | [slide 26] |
| Bolzano: $f(a)\,f(b)<0\Rightarrow$ a root in $(a,b)$ | | $f$ continuous on $[a,b]$ | [slide 28] |
| Derivative IVT: $f'(c)$ lies between $f'(a)$ and $f'(b)$ | | $f$ continuous and differentiable on $[a,b]$, $f'(a)\ne f'(b)$ | [slide 29] |
| Darboux: $f'(a)f'(b)<0\Rightarrow f'(c)=0$, $a<c<b$ | | $f$ continuous and differentiable on $[a,b]$ | [slide 30] |
| $x^\circ=\frac{\pi}{180}x$ rad; $\lim_{x\to0}\frac{\sin x^\circ}{x}=\frac{\pi}{180}$ | Degree-to-radian conversion | | [slide 32] |
| $\lim_{x\to0}\frac{\sin x}{x}=1$ | Standard limit ($x$ in radians) | | [slides 32, 33] |
| $\lim_{x\to0}x\log\sin x=0$ | | $0\cdot\infty$ form | [slide 33] |
| CMVT for $e^x$, $e^{-x}$ on $[a,b]$: $c=\frac{a+b}{2}$ | Arithmetic mean of end points | | [slide 27] |
| LMVT for $\ln x$ on $[1,e]$: $c=e-1$ | | | [slide 25] |

## 5. Derivations

### 5.1 The differential approximation [slide 2]
1. Start from the derivative as a ratio of small changes: $\frac{dy}{dx}\approx\frac{f(x+\Delta x)-f(x)}{\Delta x}$.
2. The numerator is the change in $y$: $f(x+\Delta x)-f(x)=\Delta y$.
3. So $\Delta y=\frac{dy}{dx}\Delta x$.
4. Add $f(x)$ to both sides: $f(x+\Delta x)=f(x)+\frac{dy}{dx}\Delta x$.
5. This is the same as the linear approximation of the Taylor series $f(x+\Delta x)=f(x)+f'(x)\Delta x+\frac{f''(x)}{2!}(\Delta x)^2+\cdots$ with the higher terms dropped (added). That is why it holds only for small $\Delta x$.

### 5.2 Slope of the normal [slide 8]
1. The tangent at $P$ has slope $m_1=\left(\frac{dy}{dx}\right)_P$.
2. The normal is perpendicular to the tangent, so $m_1m_2=-1$.
3. Therefore $m_2=-\frac{1}{m_1}=-\frac{1}{(dy/dx)_P}=-\left(\frac{dx}{dy}\right)_P$.
4. Equation of the normal: $y-y_1=m_2(x-x_1)$ [slide 12].

### 5.3 Rolle's theorem from LMVT [slide 21]
1. LMVT: $f'(c)=\frac{f(b)-f(a)}{b-a}$.
2. If $f(b)=f(a)$, the numerator is 0, so $f'(c)=0$, which is Rolle's theorem.

### 5.4 CMVT from LMVT [slide 26]
1. Apply LMVT to $f$: $f'(c)=\frac{f(b)-f(a)}{b-a}$.
2. Apply LMVT to $g$: $g'(c)=\frac{g(b)-g(a)}{b-a}$.
3. Divide: $\frac{f'(c)}{g'(c)}=\frac{f(b)-f(a)}{g(b)-g(a)}$.
4. (Added caution: this division is the teacher's memory aid. Strictly, LMVT applied separately could give different $c$'s for $f$ and $g$; the rigorous proof of CMVT applies Rolle's theorem to $h(x)=f(x)-\frac{f(b)-f(a)}{g(b)-g(a)}g(x)$.)
5. With $g(x)=x$, $g'(c)=1$ and $g(b)-g(a)=b-a$, so CMVT reduces to LMVT. LMVT is therefore a particular case of CMVT [slide 26].

### 5.5 Darboux from Bolzano [slide 30]
1. $f$ is differentiable, so (teacher's step) $f'(x)$ is continuous.
2. $f'(a)f'(b)<0$, so $f'$ changes sign at the two end points.
3. Apply Bolzano to $f'$: its value somewhere in between must be 0, i.e. $f'(c)=0$ for some $a<c<b$.

## 6. Worked examples and solved questions

### Example 1: approximate $\sqrt{101}$ using differentials [slide 3]
- Let $y=\sqrt{x}$, so $\frac{dy}{dx}=\frac{1}{2\sqrt x}$.
- Take $x_0=100$, $y_0=\sqrt{100}=10$. Then $x=101=100+1$, so $\Delta x=1$.
- $\Delta y=\frac{dy}{dx}\Delta x=\frac{1}{2\sqrt{100}}\times1=\frac{1}{20}$.
- $y=y_0+\Delta y=10+\frac1{20}=$ **10.05**. (Added check: the true value is $10.0499$.)
- **Key idea:** choose a nearby perfect square and evaluate the derivative there.

### Example 2: radius of a circle increases from 5 cm to 5.1 cm; find the increase in area [slide 4]
- $A=\pi r^2$, $r_0=5$ cm, so $A_0=25\pi\ \text{cm}^2$.
- $r=5.1=5+0.1$, so $\Delta r=0.1$ cm.
- $\Delta A=\frac{dA}{dr}\Delta r$ with $\frac{dA}{dr}=2\pi r$.
- $\Delta A=(2\pi\times5)(0.1)=10\pi\times0.1=$ **$\pi\ \text{cm}^2$** (the increase asked for).
- New area $A=A_0+\Delta A=26\pi\ \text{cm}^2$.
- **Key idea:** the increase is $\Delta A\approx 2\pi r\,\Delta r$, the circumference times the thickness of the ring.

### Question 1 (slide version): coffee draining from a conical filter into a cylindrical pot [slides 5, 6]
- **Question:** Coffee drains from a conical filter (height and diameter both 15 cm) into a cylindrical pot of diameter 15 cm at $100\ \text{cm}^3/\text{min}$. Find the rate (cm/min) at which the level in the pot rises when the coffee in the pot is 10 cm deep. Options: (A) $\frac{9}{16\pi}$, (B) $\frac{25}{9\pi}$, (C) $\frac{5}{3\pi}$, (D) $\frac{16}{9\pi}$ [slide 5].
- Solution:
  - Rate of volume flow: written as $\Delta V=100\ \text{cm}^3/\text{min}$ (meaning $dV/dt$) [slide 6].
  - Cylinder volume $V=\pi r^2h$, so $\frac{dV}{dh}=\pi r^2$, with $r=\frac{15}{2}$ cm [slide 6].
  - $\Delta V=\frac{dV}{dh}\cdot\Delta h$, so $\Delta h=\frac{\Delta V}{dV/dh}=\frac{100\ \text{cm}^3/\text{min}}{\pi r^2}=\frac{100}{\pi(15/2)^2}$ [slide 6].
  - $=\frac{100\times4}{225\pi}=\frac{400}{225\pi}$ (added: intermediate step; the slide goes straight to the answer) $=$ **$\frac{16}{9\pi}$ cm/min**, option **(D)** (ticked) [slides 5, 6].
- **Key idea:** only the pot's shape matters. For a cylinder $dV/dh$ is constant, so the cone's dimensions and the "10 cm" level are distractors (added) [slides 5, 6].

![Slide 6: coffee problem: cone draining at 100 cm^3/min into a cylinder of radius 15/2 cm; dh/dt = (dV/dt)/(pi r^2) = 16/(9 pi) cm/min](slides/p06.jpg)

### Example 3: slopes of the tangent and normal to $x^3+3xy+y^3=2$ at $(1,1)$ [slide 9]
- Implicit function. Differentiate: $3x^2+3y+3x\frac{dy}{dx}+3y^2\frac{dy}{dx}=0$.
- $\frac{dy}{dx}=-\frac{3x^2+3y}{3x+3y^2}=-\frac{x^2+y}{x+y^2}$.
- At $(1,1)$: $\frac{dy}{dx}=-\frac22=-1$.
- **Slope of tangent $=-1$**; **slope of normal** $=-\frac{1}{dy/dx}=$ **1**.
- Equations (green ink): tangent $(y-1)=-1(x-1)$, so **$y=2-x$**; normal $(y-1)=1(x-1)$, so **$y=x$**.
- **Key idea:** implicit differentiation (product rule on $3xy$), then slope-point form.

![Slide 9: implicit differentiation of x^3 + 3xy + y^3 = 2 at (1,1): tangent slope -1 (y = 2 - x), normal slope 1 (y = x)](slides/p09.jpg)

### Example 4: point(s) on $y=x^3-3x$ where the tangent is parallel to the x-axis [slide 10]
- Tangent parallel to the x-axis means slope $=0$.
- $\frac{dy}{dx}=3x^2-3=0$, so $x=\pm1$.
- $x=1$: $y=1-3=-2$. $x=-1$: $y=-1+3=2$.
- Points: **$(1,-2)$ and $(-1,2)$**.
- **Key idea:** horizontal tangent means $dy/dx=0$.

### Example 5: point(s) on $y=x^3-2x^2-x$ where the tangent is parallel to $y=3x-2$ [slide 11]
- Compare $y=3x-2$ with $y=mx+c$: slope of the line $m=3$. So find the points on the curve where the slope is 3.
- $\frac{dy}{dx}=3x^2-4x-1=3$, so $3x^2-4x-4=0$.
- $x=\frac{4\pm\sqrt{16+48}}{6}=\frac{4\pm8}{6}=2,\ -\frac23$.
- $x=2$: $y=8-8-2=-2$. $x=-\frac23$: $y=-\frac{8}{27}-\frac{8}{9}+\frac23=-\frac{14}{27}$ (added arithmetic: $-\frac{8}{27}-\frac{24}{27}+\frac{18}{27}$).
- Points: **$\left(-\frac23,-\frac{14}{27}\right)$ and $(2,-2)$**.
- **Key idea:** parallel lines have equal slopes.

![Slide 12: general tangent and normal equations at P(x1, y1) on y = f(x), using slope-point form](slides/p12.jpg)

### Example 6: equations of the tangent and normal to $2y=3-x^2$ at $(1,1)$ [slide 13]
- $2\frac{dy}{dx}=-2x$, so $\frac{dy}{dx}=-x$. At $x=1$: $\frac{dy}{dx}=-1$.
- Slope of tangent $=-1$: $(y-1)=-1(x-1)$, so **$y=2-x$**.
- Slope of normal $=-\frac{1}{dy/dx}=1$: $(y-1)=1(x-1)$, so **$y=x$**.
- **Key idea:** direct use of the slope-point formulas.

### Example 7: Rolle's theorem for $f(x)=(x-1)^2(x-2)^3$, $x\in[1,2]$; find $c$ [slide 18]
- Check the conditions: $f(1)=0$ and $f(2)=0$, so $f(1)=f(2)$. A polynomial is continuous and differentiable.
- We need $c\in(1,2)$ with $f'(c)=0$.
- $f'(x)=2(x-1)(x-2)^3+3(x-1)^2(x-2)^2=(x-1)(x-2)^2\,[2(x-2)+3(x-1)]=0$.
- $x-1=0$ gives $x=1$; $(x-2)^2=0$ gives $x=2$. Both are end points, so they are not in the open interval and are rejected (added explanation).
- $2x-4+3x-3=0$, so $5x-7=0$, giving **$x=1.4=c$**.
- **Key idea:** factorise $f'$ and keep only the root strictly inside $(a,b)$.

![Slide 18: Rolle's theorem on (x-1)^2 (x-2)^3: factorised f'(x) gives x = 1, 2 (end points) and c = 1.4](slides/p18.jpg)

### Example 8: value of $c$ using Rolle's theorem for $f(x)=x^3-4x$, $x\in[-2,2]$ [slide 19]
- $f(-2)=(-2)^3-4(-2)=0$ and $f(2)=8-8=0$, so $f(-2)=f(2)=0$. A polynomial is continuous and differentiable.
- There exists ($\exists$) $c\in(-2,2)$ such that $f'(c)=0$: $f'(x)=3x^2-4$, so $3c^2-4=0$, $c^2=\frac43$.
- **$c=\pm\frac{2}{\sqrt3}$** ($\approx\pm1.155$; both lie in $(-2,2)$).
- **Key idea:** Rolle can give more than one valid $c$.

### Example 9: $f(x)=\frac{\sin x}{e^x}$, $x\in[0,\pi]$; value of $c$ for which Rolle's theorem applies [slide 20]
- $f(x)=e^{-x}\sin x$. $f(0)=0$ and $f(\pi)=0$, so $f(0)=f(\pi)$.
- Both $e^{-x}$ and $\sin x$ are continuous and differentiable, so $f$ is too.
- There exists $c\in(0,\pi)$ such that $f'(c)=0$: $f'(x)=-e^{-x}\sin x+e^{-x}\cos x$.
- $-e^{-c}\sin c+e^{-c}\cos c=0$, so $\sin c=\cos c$, $\tan c=1$, and **$c=\frac{\pi}{4}$**.
- **Key idea:** $e^{-c}\ne0$, so it cancels.

### Example 10: LMVT for $f(x)=x(x-1)(x-2)$, $x\in[0,\tfrac12]$ [slide 23]
- $f(0)=0$. $f(\tfrac12)=\tfrac12\left(\tfrac12-1\right)\left(\tfrac12-2\right)=\tfrac38$.
- Slope of secant $=\frac{f(1/2)-f(0)}{1/2-0}=\frac{3/8}{1/2}=\frac34$.
- $f(x)=x^3-3x^2+2x$, so $f'(x)=3x^2-6x+2$.
- There exists $c\in(0,\tfrac12)$ with $f'(c)=\tfrac34$: $3c^2-6c+2=\tfrac34$, so $c^2-2c+\tfrac{5}{12}=0$.
- $c=1\pm\sqrt{7/12}$, i.e. $c=1.763$ or $0.236$ (slide writes "0.23623"; added: exact value $1-\sqrt{7/12}\approx0.2362$).
- $1.763\notin(0,\tfrac12)$ is rejected. **$c\approx0.236$** is accepted (ticked).
- **Key idea:** always check which root lies in the open interval.

### Example 11: LMVT for $f(x)=x^3-6x^2+11x-6$, $x\in[0,4]$ [slide 24]
- $f(0)=-6$. $f(4)=64-96+44-6=6$.
- Slope of secant $=\frac{6-(-6)}{4}=3$.
- There exists $c\in(0,4)$ with $f'(c)=3$: $f'(x)=3x^2-12x+11$, so $3c^2-12c+11=3$, i.e. $3c^2-12c+8=0$.
- $c=\frac{12\pm\sqrt{144-96}}{6}=2\pm\frac{4\sqrt3}{6}$ $(=2\pm\frac{2}{\sqrt3})$.
- **$c=3.1547$ and $0.8453$**; **both lie in $(0,4)$**, so both are valid (both ticked).
- **Key idea:** LMVT can also give two valid $c$'s.

### Example 12: $f(x)=\ln x$, $x\in[1,e]$; value of $c$ for which LMVT is satisfied [slide 25]
- $f(1)=\ln1=0$. $f(e)=\ln e=1$.
- Slope of secant $=\frac{f(e)-f(1)}{e-1}=\frac{1}{e-1}$.
- There exists $c\in(1,e)$ with $f'(c)=\frac{1}{e-1}$. (The slide writes "$f'(c)=0$" here, a slip; the working uses the secant slope.) $f'(x)=\frac1x$, so $\frac1c=\frac1{e-1}$.
- **$c=e-1=1.718$** (lies in $(1,\,2.718)$).

### Example 13: CMVT with $f(x)=e^x$, $g(x)=e^{-x}$, $x\in[a,b]$ [slide 27]
- $f'(x)=e^x$, $g'(x)=-e^{-x}$.
- $\frac{f'(c)}{g'(c)}=\frac{f(b)-f(a)}{g(b)-g(a)}=\frac{e^b-e^a}{e^{-b}-e^{-a}}$.
- LHS: $\frac{e^c}{-e^{-c}}=-e^{2c}$.
- RHS: $\frac{e^b-e^a}{\frac1{e^b}-\frac1{e^a}}=\frac{e^b-e^a}{\frac{e^a-e^b}{e^ae^b}}=-e^ae^b$ (since $(e^b-e^a)/(e^a-e^b)=-1$).
- $-e^{2c}=-e^{a}e^{b}=-e^{a+b}$, so $2c=a+b$ and **$c=\frac{a+b}{2}$**.
- **Key idea / result to remember:** for $e^x$ and $e^{-x}$, the CMVT point is the midpoint of the interval.

### Practice Question 1: $\lim_{x\to0}\frac{\sin x^\circ}{x}$ [slide 32]
- $x^\circ$ is in degrees; in radians it is $\frac{\pi}{180}x$.
- $\lim_{x\to0}\frac{\sin(\frac{\pi}{180}x)}{x}=\lim_{x\to0}\frac{\pi}{180}\cdot\frac{\sin(\frac{\pi}{180}x)}{\frac{\pi}{180}x}=$ **$\frac{\pi}{180}$**.
- **Key idea:** $\lim\frac{\sin\theta}{\theta}=1$ only when $\theta$ is in radians.

### Practice Question 2: $\lim_{x\to0}x\log\sin x$; options (A) 0, (B) $\tfrac12$, (C) 1, (D) 2 [slide 33]
- Direct substitution gives $0\cdot\log0=0\times\infty$ (indeterminate).
- Rewrite: $\lim_{x\to0}\frac{\log\sin x}{1/x}$, which is $\frac{\infty}{\infty}$. Apply L'Hospital: $\lim\frac{\frac{1}{\sin x}\cos x}{-\frac1{x^2}}$.
- $=\lim\left(-\cos x\cdot\frac{x^2}{\sin x}\right)=\lim\left(-x\cos x\cdot\frac{x}{\sin x}\right)$, and $\frac{x}{\sin x}\to1$.
- $=-0\times\cos0\times1=$ **0**, option **(A)** (ticked).

### Practice Question 3: $\lim_{x\to\infty}\left(\frac{x^2+1}{x+1}-ax-b\right)=0$ with $a,b\in\mathbb R$; find $a,b$ [slide 34]
- Combine: $\frac{x^2+1-ax^2-bx-ax-b}{x+1}=\frac{x^2(1-a)-x(a+b)+(1-b)}{x+1}$.
- If the $x^2$ coefficient $\ne0$, the limit goes to $\infty$. If the $x$ coefficient $\ne0$, the limit is finite but not zero. For the limit to be 0, both must vanish.
- $1-a=0$ gives **$a=1$**; $a+b=0$ gives **$b=-1$**.

### Practice Question 4: $\lim_{x\to\infty}\left\{x-\sqrt[n]{(x-a_1)(x-a_2)\cdots(x-a_n)}\right\}$, $a_i$ positive rationals [slides 35, 36]
- This is an $\infty-\infty$ form. Take $x$ common: $x\left[1-\sqrt[n]{\left(1-\frac{a_1}{x}\right)\left(1-\frac{a_2}{x}\right)\cdots\left(1-\frac{a_n}{x}\right)}\right]$.
- Write it as $\lim_{x\to\infty}\frac{1-\sqrt[n]{(1-\frac{a_1}{x})\cdots(1-\frac{a_n}{x})}}{1/x}$, a $\frac00$ form [slide 35].
- L'Hospital: numerator derivative $=0-\frac1n[P]^{\frac1n-1}\cdot\left\{\left(+\frac{a_1}{x^2}\right)\left(1-\frac{a_2}{x}\right)\cdots+\left(1-\frac{a_1}{x}\right)\left(+\frac{a_2}{x^2}\right)\cdots+\cdots+\left(1-\frac{a_1}{x}\right)\cdots\left(+\frac{a_n}{x^2}\right)\right\}$, where $P=\prod(1-\frac{a_i}{x})$. Denominator derivative $=-\frac1{x^2}$ [slide 36].
- Cancelling $\frac{1}{x^2}$: $\lim\frac1n[P]^{\frac1n-1}\{a_1(1-\frac{a_2}{x})\cdots+a_2(1-\frac{a_1}{x})\cdots+\cdots+a_n(1-\frac{a_1}{x})\cdots(1-\frac{a_{n-1}}{x})\}$. The slide writes these terms with minus signs, $-a_1(\ldots)$ etc.; the two minus signs cancel (added) [slide 36].
- As $x\to\infty$, every bracket $\to1$, so the limit is **$\frac{a_1+a_2+\cdots+a_n}{n}$** (added: corrected final step; see section 15). The slide's last line reads $\frac{(-1)^n}{n}a_1a_2a_3\cdots a_n$, which appears to be a slip [slide 36].
- **Key idea:** the answer is the arithmetic mean of the $a_i$. (Added shortcut: $\sqrt[n]{\prod(x-a_i)}\approx x-\frac{\sum a_i}{n}$ for large $x$.)

### Practice Question 5: for $x>0$, $\lim_{x\to0}\left((\sin x)^{1/x}+(1/x)^{\sin x}\right)$; options (A) 0, (B) −1, (C) 1, (D) 2 [slide 37]
- The first term is a $0^\infty$ form; the second is $\infty^0$ (annotated above each term).
- $y_1=(\sin x)^{1/x}$: $\log y_1=\frac1x\log(\sin x)$. $\ln y_1=\lim_{x\to0}\frac{\log\sin x}{x}=-\infty$ (added reason: numerator $\to-\infty$, denominator $\to0^+$, i.e. $\frac{-\infty}{0^+}$), so **$y_1=e^{-\infty}=0$**.
- $y_2=(1/x)^{\sin x}$: $\log y_2=\sin x\log\frac1x=-\sin x\log x$. Then $\ln y_2=\lim\left(-\frac{\log x}{\operatorname{cosec}x}\right)$; L'Hospital gives $\lim\frac{-1/x}{-\operatorname{cosec}x\cot x}=\lim\frac{\sin x}{x}\tan x=1\times0=0$. So **$y_2=e^0=1$**.
- Sum $=0+1=$ **1**, option **(C)** (ticked).

## 7. Traps and common mistakes

- The differential approximation $f(x+\Delta x)\approx f(x)+f'(x)\Delta x$ is **valid only for small $\Delta x$** [slide 2].
- In Rolle's theorem and MVT problems, $c$ must lie in the **open** interval $(a,b)$. Reject roots at the end points (Example 7: $x=1,2$) or outside the interval (Example 10: $c=1.763\notin(0,\frac12)$) [slides 18, 23].
- Do not stop after finding one root: Rolle's theorem and LMVT can give **two valid $c$'s** (Example 8: $c=\pm\frac2{\sqrt3}$; Example 11: $c=3.1547,\ 0.8453$, "both $\in(0,4)$") [slides 19, 24].
- Check the conditions (continuity on $[a,b]$, differentiability on $(a,b)$, and $f(a)=f(b)$ for Rolle) before applying a theorem. The teacher checks them every time ("polynomial: cont. & diff.") [slides 18, 19, 20].
- In LMVT, set $f'(c)$ equal to the **secant slope**, not to 0. Example 12's slide shows "$f'(c)=0$" by mistake, but the working uses $\frac{1}{e-1}$ [slide 25].
- Normal slope is $-\frac{1}{dy/dx}$, the **negative reciprocal**, not just the reciprocal [slide 8].
- **Degree vs radian:** $\lim_{x\to0}\frac{\sin x^\circ}{x}=\frac{\pi}{180}$, not 1 [slide 32].
- In the coffee problem, the cone dimensions and the "10 cm" level are distractors. For a cylinder, the level rises at a constant rate (added inference from the working) [slides 5, 6].
- In the Bolzano theorem, differentiability is not needed; continuity on $[a,b]$ is enough [slide 28].
- $0\cdot\infty$, $\infty-\infty$, $0^\infty$, $\infty^0$ forms cannot be evaluated directly. Convert to $\frac00$ or $\frac\infty\infty$ (quotient, common factor, or logarithm) before L'Hospital [slides 33-37].
- (Added caution) Rolle's $c$ is a stationary point. The slide says it is a maximum or minimum, which is true when the graph turns. For a constant function every point qualifies, and a stationary point can also be an inflection point [slide 14].
- (Added caution) The slide argues "$f$ differentiable ⇒ $f'$ continuous" for Darboux. This is not true in general, but Darboux's theorem itself still holds for any differentiable $f$ [slide 30].

## 8. Shortcuts and tricks

- **Approximating roots:** for $\sqrt{N}$ near a perfect square $x_0$, $\sqrt{N}\approx\sqrt{x_0}+\frac{N-x_0}{2\sqrt{x_0}}$ (e.g. $\sqrt{101}\approx10.05$) [slide 3].
- **Area increase of a circle:** $\Delta A\approx2\pi r\,\Delta r$ [slide 4].
- **Liquid level in a cylinder:** $\frac{dh}{dt}=\frac{dV/dt}{\pi r^2}$, independent of the current level [slide 6].
- **Horizontal tangent:** set $dy/dx=0$. **Tangent parallel to $y=mx+c$:** set $dy/dx=m$ [slides 10, 11].
- **Memorise:** CMVT for $e^x$ and $e^{-x}$ on $[a,b]$ gives $c=\frac{a+b}{2}$ [slide 27].
- **Memorise:** LMVT for $\ln x$ on $[1,e]$ gives $c=e-1\approx1.718$ [slide 25].
- **Factorise $f'(x)$ first** in Rolle problems with factored polynomials, e.g. $f'=(x-1)(x-2)^2[5x-7]$ [slide 18].
- **Hierarchy to remember:** Rolle ⊂ Lagrange (LMVT) ⊂ Cauchy (CMVT). Rolle is the special case of LMVT with $f(a)=f(b)$; LMVT is the special case of CMVT with $g(x)=x$ [slides 17, 21, 26].
- **Darboux = Bolzano applied to $f'$** [slide 30].
- **Limits at infinity with unknown constants:** make one fraction and set the coefficients of the higher powers to zero [slide 34].
- **$\lim_{x\to\infty}\left(x-\sqrt[n]{\prod(x-a_i)}\right)=\frac{\sum a_i}{n}$** (added, see Practice Q4) [slides 35, 36].
- **For $f^g$ limits, take logs** and evaluate $\lim g\log f$ [slide 37].

## 9. Exam guidance

- The slide headings for Approximation using Differential, Tangent & Normal, Rolle's theorem, LMVT, CMVT and Bolzano carry the teacher's red/blue "**\*\* SN**" mark, which appears to flag them as important / for short notes [slides 2, 8, 14, 21, 26, 28].
- Question types on the slides (GATE-style MCQ/NAT): rate problems from differentials (coffee filter, MCQ) [slide 5], limits MCQs [slides 33, 37], value-of-$c$ questions for Rolle/LMVT/CMVT [slides 18-27], "which theorem is a special case of which" [slide 39], applicability of LMVT to piecewise/modulus functions [slide 56], root existence via Bolzano/IVT [slides 42, 51], and multiple-correct questions ("which of the following alternative(s) is/are correct") [slide 55].
- For preparation: practise checking the conditions of each theorem, solving $f'(c)=\text{secant slope}$, and filtering roots to $(a,b)$. Solve the full 20-question assignment [slides 38-58].
- No explicit GATE weightage or PYQ year is written on the pages.

## 10. Teacher tips and study advice

- "Then write the equation using slope-point form": find the slope first, then plug into $y-y_1=m(x-x_1)$ [slide 8].
- Before applying a theorem, write the check explicitly: "polynomial function → continuous & differentiable"; "both functions are cont. & diff. ∴ $f(x)$ is cont. & diff." [slides 18, 19, 20].
- Write the existence statement each time: "∃ $c\in(a,b)$ s.t. $f'(c)=\ldots$" ("∃" = "there exist") [slides 19, 20, 23, 24, 25].
- No other study advice is written on the pages.

## 11. Motivation

None in this lecture.

## 12. Student doubts and Q&A

None in this lecture.

## 13. Links to other topics and subjects

- **Builds on:** differentiation, implicit differentiation, continuity and differentiability, limits and L'Hospital's rule (practice questions revise these) [slides 9, 32-37].
- **Taylor series:** the differential approximation is the first-order (linear) Taylor approximation [slide 2].
- **Maxima and minima:** the concavity test ($y''<0$ max, $y''>0$ min) and Rolle's theorem lead into the next part, finding the maxima and minima of single-variable functions [slides 15-17].
- **Mean value theorems for integrals:** Assignment Q2, Q9 and Q15 ask about $\int_a^b f(x)\,dx=f(\xi)(b-a)$ and the mean value $\frac{1}{b-a}\int_a^b f\,dx$. This links to integral calculus and to average values of waveforms in circuits and signals (added link) [slides 40, 46, 52].
- **Numerical methods:** Bolzano's sign-change test is the basis of the bisection method and other root-locating methods (added link) [slide 28].
- **Electrical engineering use (added):** small-signal / linearised models (e.g. linearising a nonlinear device characteristic around an operating point) use the same $\Delta y\approx f'(x_0)\Delta x$ idea [slide 2].

## 14. Assignments and next lecture

**Assignment** [slide 38]. The questions are unsolved on the slides. Answers marked "(added)" are worked out for self-checking and are not from the teacher.

1. Rolle's theorem is a special case of: (a) mean value theorem (b) Leibnitz theorem (c) Taylor series of a function (d) Lagrange's theorem. (Added: Lagrange's mean value theorem, i.e. (a)/(d), which name the same thing.) [slide 39]
2. By the Mean Value Theorem, for continuous $f$ on $[a,b]$ there is $\xi$ with $\int_a^b f(x)dx=$ (a) $f(\xi)(b-a)$ (b) $f(b)(\xi-a)$ (c) $f(a)(b-\xi)$ (d) 0. (Added: (a).) [slide 40]
3. Equation of the normal to $f(x)=(x-8)^{2/3}+1$ at $P(0,5)$: (a) $y=3x-5$ (b) $y=3x+5$ (c) $3y=x+15$ (d) $3y=x-15$. (Added: $f'(0)=\frac23(-8)^{-1/3}=-\frac13$, normal slope 3, so (b) $y=3x+5$.) [slide 41]
4. Using the Intermediate Value Theorem, prove that $3x^5-4x^2=3$ is solvable between 0 and 2. (Added: $g(x)=3x^5-4x^2-3$ has $g(0)=-3<0$ and $g(2)=77>0$, so a root lies in $(0,2)$ by Bolzano.) [slide 42]
5. $f$ differentiable, $g'(x)\ne0$, $f(1)=4$, $f(2)=16$, $f'(x)=8g'(x)$, $g(2)=4$; find $g(1)$: (a) $\frac32$ (b) $\frac52$ (c) $\frac72$ (d) $\frac92$. (Added: CMVT gives $\frac{12}{4-g(1)}=8$, so $g(1)=\frac52$, (b).) [slide 43]
6. Tangents to $y=\cos(x+y)$, $-2\pi\le x\le2\pi$, parallel to $x+2y=0$: (a) $2x+4y+3\pi=0$ (b) $2x+4y-\pi=0$ (c) $2x+4y-3\pi=0$ (d) $2x+4y+\pi=0$. (Added: $y'=\frac{-\sin(x+y)}{1+\sin(x+y)}=-\frac12$ gives $\sin(x+y)=1$, so $y=0$ and $x=\frac\pi2,-\frac{3\pi}2$. Answers (a) and (b).) [slide 44]
7. (There is no Question 07; numbering jumps from 06 to 08) [slides 44, 45]
8. If $\lambda x+my=1$ touches $(ax)^n+(by)^n=1$ and $\left(\frac{\ell}{a}\right)^{\frac{n}{n-2}}+\left(\frac{m}{b}\right)^{\frac{n}{n-2}}=p$, find $p$. (Added: the standard condition is $\left(\frac{\ell}{a}\right)^{\frac{n}{n-1}}+\left(\frac{m}{b}\right)^{\frac{n}{n-1}}=1$, so $p=1$; see section 15 on the exponent.) [slide 45]
9. The mean value of $f(x)$ from $a$ to $b$: (a) $\frac{f(a)+f(b)}2$ (b) $\frac{f(a)+2f(\frac{a+b}2)+f(b)}4$ (c) $\int_a^bf\,dx$ (d) $\frac{\int_a^bf\,dx}{b-a}$. (Added: (d).) [slide 46]
10. Value of $c$ in CMVT for $f(x)=x^e$ (probably $e^x$) and $g(x)=e^{-x}$ on $[2,3]$: (a) 2 (b) 2.5 (c) 3 (d) 1.5. (Added: with $e^x$, $c=\frac{2+3}{2}=2.5$, (b).) [slide 47]
11. $f(x)=x^3-3x-1$ on the closed interval written as $\left[\frac{13}7,-\frac{11}7\right]$; find $c$: (a) −1 (b) 0 (c) 1 (d) ±1. (Added: reading the interval as $[-\frac{11}7,\frac{13}7]$, $f$ has the same value $-\frac{57}{343}$ at both ends, so $3c^2-3=0$ and $c=\pm1$, (d).) [slide 48]
12. $f,g$ differentiable in $(0,1)$ with $f(0)=2=g(1)$, $g(0)=0$, $f(1)=6$; for some $c\in(0,1)$: (a) $2f'(c)=g'(c)$ (b) $2f'(c)=3g'(c)$ (c) $f'(c)=g'(c)$ (d) $f'(c)=2g'(c)$. (Added: CMVT gives $\frac{f'}{g'}=\frac{6-2}{2-0}=2$, (d).) [slide 49]
13. $f(0)=4$, $f'(x)=\frac{3}{x^2+2}$; lower bound of $f(2)$ by MVT: (a) 0 (b) 7 (c) 5 (d) 12. (Added: $f(2)=4+2f'(c)$ with $f'(c)>\frac{3}{6}$, so $f(2)>5$, (c).) [slide 50]
14. A continuous $f$ has no root in $[a,b]$; which is TRUE? (a) $f(a)f(b)=0$ (b) $f(a)f(b)<0$ (c) $f(a)f(b)>0$ (d) $f(a)/f(b)\le0$. (Added: (c).) [slide 51]
15. Repeat of Q9: mean value of $f$ from $a$ to $b$. (Added: $\frac{\int_a^bf\,dx}{b-a}$.) [slide 52]
16. $f$ linear on $[-3,3]$; $c\in(-3,3)$ with $6f'(c)+f(-3)=f(3)$: (a) $c=0$ only (b) $c=\pm1$ only (c) no condition on $c$ (d) does not exist. (Added: for a linear $f$, $f'$ is constant and equals the secant slope, so (c).) [slide 53]
17. Repeat of Q10: CMVT, $f(x)=x^e$ (probably $e^x$), $g(x)=e^{-x}$ on $[2,3]$. (Added: 2.5.) [slide 54]
18. Rolle's theorem applies on $[-3,3]$ to $f(x)=ax^2+b$ for $|x|\le1$, $1$ for $|x|=1$, $c$ for $|x|>1$. The question also prints the lines "$f(n)=1=c$, $f(1^+)=a$, $f(1)=a+1$". Which is/are correct: (a) $a+b+c=2$ (b) $|a|+|b|+|c|=3$ (c) $2a+4b+3c=8$ (d) $4a^2+4b^2+5c^2=15$. (Added: continuity gives $a+b=1$ and $c=1$; differentiability at $x=\pm1$ gives $2a=0$. So $a=0$, $b=1$, $c=1$ and only (a) holds.) [slide 55]
19. In $[0,1]$ LMVT is NOT applicable to: (a) $f=\frac12-x$ for $x<\frac12$, $\left(\frac12-x\right)^2$ for $x\ge\frac12$ (b) $f=\sin x$ / $1$ at $x=0$ (as printed) (c) $x|x|$ (d) $|x|$. (Added: (a). At $x=\frac12$ the left derivative is −1 and the right derivative is 0, so $f$ is not differentiable.) [slide 56]
20. $c$ of CMVT for $\frac1x$ and $\frac1{x^2}$ on $[4,6]$: (a) 4.8 (b) 5 (c) does not exist as $1/x$ is not continuous (d) does not exist as $1/x^2$ is not differentiable. (Added: $\frac{f'}{g'}=\frac c2=\frac{12}{5}$, so $c=4.8$, (a).) [slide 57]
21. Mean value $c$ for $f(x)=\log x$ and $g(x)=\log\frac1x$ on $[1,2]$: (a) 1 only (b) 1.5 only (c) any value between 1 and 2 (d) 1.25. (Added: $g=-f$, so both sides equal −1 for every $c$, (c).) [slide 58]

**Next lecture:** the title says "Application of Derivative **Part-01**", so Part 2 (likely maxima/minima) presumably follows. No next topic is written on the pages [slide 1].

## 15. Unclear or illegible parts

- **"\*\* SN" mark** on several headings [slides 2, 8, 14, 21, 26, 28]: meaning not written. Best guess: "Short Note", i.e. important / write in short notes.
- **Coffee problem notation** [slide 6]: the teacher writes "$\Delta V=100\ \text{cm}^3/\text{min}$" and "$\Delta h=\ldots$ cm/min". These are really rates $dV/dt$ and $dh/dt$; the $\Delta$ is used loosely.
- **Example 10 root** [slide 23]: written "0.23623", with a blue tick near it and "∉ (0, ½)" under 1.763. The exact value is $1-\sqrt{7/12}\approx0.2362$; the extra digits look like a slip.
- **Example 11** [slide 24]: written "$2\pm\frac{4\sqrt3}{6}$". This equals $2\pm\frac{2}{\sqrt3}$ and gives 3.1547 and 0.8453 correctly.
- **Example 12** [slide 25]: written "∃ $c\in(1,e)$ s.t. $f'(c)=0$". The intended condition is $f'(c)=\frac{1}{e-1}$, which the next line uses.
- **Practice Q4 final line** [slide 36]: reads $\left\{\frac{(-1)^n}{n}a_1a_2a_3\cdots a_n\right\}$. Following the slide's own working (sum of $a_i$ terms times $\frac1n$), the correct limit is $\frac{a_1+a_2+\cdots+a_n}{n}$. The handwritten line is probably a slip or an unfinished step.
- **Practice Q5** [slide 37]: written "$\ln y_1=\ln_{x\to0}\frac{\log(\sin x)}{x}$". The second "ln" should be "lim".
- **Slide 15**: "y'' < 0 maximam" and "y'' > 0 ie manima" (with ">" overwritten in ink) read as "maximum" and "minima".
- **Slide 29 "Intermediate Value Theorem"**: the printed inequality $f'(a)<f'(c)<f'(b)$ conflicts with the figure ($f'(a)$ +ve, $f'(b)$ −ve). The intended meaning is "$f'(c)$ lies between $f'(a)$ and $f'(b)$". In standard textbooks this derivative version is part of Darboux's theorem; the usual IVT is about $f$ taking every value between $f(a)$ and $f(b)$.
- **Slide 28 Bolzano**: printed "f(x) is C and D in x ∈ [a, b]"; the handwriting marks "differentiable in (a,b)" as "not neccesary [necessary]".
- **Assignment Q8** [slide 45]: the line is "$\lambda x+my=1$" but the condition uses $\ell$; probably $\ell x+my=1$. The exponent is printed $\frac{n}{n-2}$; the standard result uses $\frac{n}{n-1}$, which gives $p=1$.
- **Assignment Q10/Q17** [slides 47, 54]: "$f(x)=x^e$" is probably a typo for $e^x$ (pairs with $g=e^{-x}$; option 2.5 = midpoint).
- **Assignment Q11** [slide 48]: interval printed as $\left[\frac{13}{7},-\frac{11}{7}\right]$ (reversed); read as $\left[-\frac{11}{7},\frac{13}{7}\right]$.
- **Assignment Q18** [slide 55]: the extra lines "$f(n)=1=c$, $f(1+)=a$, $f(1)=a+1$" and "is/are cf ct" are garbled. Best reading: "correct". The case "$ax^2+b,\ |x|\le1$" overlaps with "$1,\ |x|=1$", probably meant $|x|<1$.
- **Assignment Q19(b)** [slide 56]: printed "$\sin x$, $x=0$; $1$, $x=0$". Probably $\frac{\sin x}{x}$ for $x\neq0$ and $1$ for $x=0$.
- **Assignment Q2, Q3** [slides 40, 41]: option layout is broken across lines on the slide (Q2: "(b) … f(b)(ξ − a)", "(d) … 0"; Q3: "(b) y … = 3x + 5", "(d) 3y = x − … 15"); read as listed in section 14. (Corrected from the draft's "Q2, Q12 [slides 40, 43]".)
- **Assignment Q15** [slide 52]: the fourth option $\frac{\int_a^b f(x)dx}{(b-a)}$ is printed without its "(d)" label; read as option (d), matching Q9 [slide 46].
- **"Bolanzo"** [slides 28, 30]: the printed heading on slide 28 and the handwriting on slide 30 spell it "Bolanzo"; the standard name is **Bolzano**.
- **Slide 7**: the printed text says "slope tangent to the curve $y=f(x)$ at a point P (x, y)" although the point was named $P(x_1,y_1)$ just above; read as $P(x_1,y_1)$.
- **Slide 26 (CMVT)**: printed "there exists at least one value of x such that x ∈ (a, b)" but the formula uses $c$; read as "a value $c\in(a,b)$".
- **Slide 5 options**: the labels "(B)" and "(D)" are printed to the right of $\frac{25}{9\pi}$ and $\frac{16}{9\pi}$; read as (A) $\frac{9}{16\pi}$, (B) $\frac{25}{9\pi}$, (C) $\frac{5}{3\pi}$, (D) $\frac{16}{9\pi}$. The tick is on $\frac{16}{9\pi}$.
- **Slides 14, 21 ("Derivable")**: the printed statements of Rolle and LMVT say "Derivable on (a, b)", which means differentiable on $(a,b)$.

## 16. Class admin and logistics

None in this lecture.

## Audit log
- Checked all 58 pages (slides 1-58) against the draft. Every concept, formula, worked example, handwritten note, ticked answer and assignment question on the pages was already in the notes under the right section. Nothing was missing in substance and nothing needed moving.
- I re-checked every worked answer against the slides and by recomputing: Examples 1-13, coffee Question 1, Practice Q1-Q5, and the added answers to Assignment Q1-Q21 (e.g. Q3 normal $y=3x+5$, Q4 $g(2)=77$, Q5 $g(1)=\frac52$, Q6 (a) and (b), Q11 $f(-\frac{11}{7})=f(\frac{13}{7})=-\frac{57}{343}$, Q13 bound 5, Q18 $a=0,b=1,c=1$, Q20 $c=4.8$). All are correct; no formula errors found.
- Fixed: the coffee-problem step $\frac{400}{225\pi}$ is not on the slide, so it is now marked "(added)" [slide 6].
- Fixed: Practice Q5, "$\frac{-\infty}{0^+}$" is not written on the slide (it only shows "$=-\infty$"), so it is now marked as an added reason; also added $y_1=e^{-\infty}$ [slide 37].
- Fixed (section 15): the draft cited the broken option layouts as "Q2, Q12 [slides 40, 43]". They are actually Q2 and Q3 [slides 40, 41].
- Added to section 15: Q15 option (d) printed without a label [slide 52]; the "Bolanzo" spelling [slides 28, 30]; "P (x, y)" vs $P(x_1,y_1)$ [slide 7]; "value of x" vs $c$ in the CMVT statement [slide 26]; the misplaced option labels in coffee Question 1 [slide 5]; "Derivable" = differentiable [slides 14, 21].
- Slide images: all diagram slides (6, 7, 9, 12, 15, 16, 17, 18, 22, 28, 29) are already embedded. The remaining slides are text, worked algebra or question slides, so no new images were added.
