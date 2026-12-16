# Engineering Mathematics - Lecture 9 : Application of Derivatives (Part 1) - Approximation, Tangent & Normal, Mean Value Theorems - Short notes

## Key concepts
- **Differentials:** a small change $\Delta x$ gives $\Delta y\approx\frac{dy}{dx}\Delta x$. This is the linear (first-order) Taylor approximation and holds only for small $\Delta x$ [slide 2].
- **Approximation method:** pick a nearby easy point $x_0$, set $\Delta x=x-x_0$, then $y\approx f(x_0)+f'(x_0)\Delta x$ [slides 3, 4].
- **Tangent slope:** $\left(\frac{dy}{dx}\right)_P=\tan\theta$, where $\theta$ is the tangent's angle with the x-axis. The normal is perpendicular to the tangent at $P$ [slides 7, 8].

![Slide 7: tangent and normal at P(x1, y1); theta is the tangent's angle with the x-axis, so dy/dx = tan(theta)](slides/p07.jpg)

- **Implicit curves:** differentiate both sides with respect to $x$, treating $y$ as $y(x)$, then solve for $dy/dx$ [slide 9].
- **Rolle:** if $f(a)=f(b)$, the graph must turn somewhere in between, so at that point the tangent is horizontal ($f'(c)=0$, a max or min) [slides 14, 15].

![Slide 15: Rolle's theorem geometrically: equal end heights f(a) = f(b) force a horizontal tangent at c (maximum P with y''<0, minimum P' with y''>0)](slides/p15.jpg)

- **Maxima and minima alternate** on a continuous curve. $y''<0$ means concave down (maximum); $y''>0$ means concave up (minimum) [slides 16, 17].
- **LMVT:** the tangent at some $c$ is parallel to the chord AB (slope of tangent = slope of secant) [slides 21, 22].

![Slide 22: LMVT geometry: the tangent at x = c is parallel to the chord joining A(a, f(a)) and B(b, f(b))](slides/p22.jpg)

- **Hierarchy:** Rolle ⊂ LMVT ⊂ CMVT. Rolle is LMVT with $f(a)=f(b)$; LMVT is CMVT with $g(x)=x$. Rolle is the fundamental theorem behind all the MVTs [slides 17, 21, 26].
- **Bolzano:** if a continuous function changes sign between the end points, it has a root in between [slide 28].

![Slide 28: Bolzano: f(a) > 0 and f(b) < 0, so the continuous curve must cross the x-axis (root of f(x)) between a and b](slides/p28.jpg)

- **Darboux = Bolzano applied to $f'$:** if $f'$ changes sign between the end points, then $f'(c)=0$ somewhere in between [slides 29, 30].

## Formula sheet
- $\Delta y=\frac{dy}{dx}\Delta x$ and $f(x+\Delta x)\approx f(x)+f'(x)\Delta x$. Condition: small $\Delta x$ [slide 2].
- $y=y_0+\Delta y$, with $y_0=f(x_0)$ at a convenient nearby point [slides 3, 4].
- Circle: $A=\pi r^2$, so $\Delta A\approx2\pi r\,\Delta r$ [slide 4].
- Cylinder: $V=\pi r^2h$ with $r$ fixed, so $\frac{dV}{dh}=\pi r^2$ and $\frac{dh}{dt}=\frac{dV/dt}{\pi r^2}$ [slide 6].
- Slope of tangent: $m=\left(\frac{dy}{dx}\right)_{(x_1,y_1)}=\tan\theta$ [slide 7].
- Perpendicular lines: $m_1m_2=-1$. Slope of normal $=-\frac{1}{(dy/dx)_P}=-\left(\frac{dx}{dy}\right)_P$. Condition: $dy/dx\ne0$ [slide 8].
- Tangent: $y-y_1=\left(\frac{dy}{dx}\right)_{(x_1,y_1)}(x-x_1)$. Normal: $y-y_1=\frac{-1}{(dy/dx)_{(x_1,y_1)}}(x-x_1)$ [slide 12].
- Tangent parallel to the x-axis: $\frac{dy}{dx}=0$. Tangent parallel to $y=mx+c$: $\frac{dy}{dx}=m$ [slides 10, 11].
- At a point where $dy/dx=0$: $y''<0$ means a maximum, $y''>0$ means a minimum [slides 15, 17].
- **Rolle:** $f'(c)=0$ for some $c\in(a,b)$. Conditions: $f$ continuous on $[a,b]$, differentiable on $(a,b)$, and $f(a)=f(b)$ [slide 14].
- **LMVT:** $f'(c)=\frac{f(b)-f(a)}{b-a}$ for some $c\in(a,b)$. Conditions: $f$ continuous on $[a,b]$ and differentiable on $(a,b)$ [slide 21].
- **CMVT:** $\frac{f'(c)}{g'(c)}=\frac{f(b)-f(a)}{g(b)-g(a)}$ for some $c\in(a,b)$. Conditions: $f,g$ continuous on $[a,b]$, differentiable on $(a,b)$, and $g'(x)\ne0$ [slide 26].
- **Bolzano:** $f(a)f(b)<0\Rightarrow$ there is a root in $(a,b)$. Only continuity on $[a,b]$ is needed [slide 28].
- **Derivative IVT:** $f'(c)$ lies between $f'(a)$ and $f'(b)$. Conditions: $f$ continuous and differentiable on $[a,b]$, and $f'(a)\ne f'(b)$ [slide 29].
- **Darboux:** $f'(a)f'(b)<0\Rightarrow f'(c)=0$ for some $a<c<b$. Conditions: $f$ continuous and differentiable on $[a,b]$ [slide 30].
- Results to memorise: CMVT for $e^x$ and $e^{-x}$ on $[a,b]$ gives $c=\frac{a+b}{2}$ [slide 27]. LMVT for $\ln x$ on $[1,e]$ gives $c=e-1\approx1.718$ [slide 25].
- Limits: $x^\circ=\frac{\pi}{180}x$ rad, so $\lim_{x\to0}\frac{\sin x^\circ}{x}=\frac{\pi}{180}$ [slide 32]. Also $\lim_{x\to0}x\log\sin x=0$ [slide 33].
- (Added) $\lim_{x\to\infty}\left(x-\sqrt[n]{\prod(x-a_i)}\right)=\frac{a_1+\cdots+a_n}{n}$. The slide's last line, $\frac{(-1)^n}{n}a_1\cdots a_n$, looks like a slip [slides 35, 36].

## Traps to remember
- $c$ must lie in the **open** interval $(a,b)$. Reject end-point roots (e.g. $x=1,2$ for $(x-1)^2(x-2)^3$ on $[1,2]$, which leaves $c=1.4$) and roots outside the interval (e.g. $1.763\notin(0,\frac12)$) [slides 18, 23].
- Rolle and LMVT can give **two valid $c$'s**: $x^3-4x$ on $[-2,2]$ gives $c=\pm\frac{2}{\sqrt3}$; LMVT on $[0,4]$ (Example 11) gives $c=3.1547$ and $0.8453$ [slides 19, 24].
- In LMVT, set $f'(c)$ equal to the **secant slope**, not 0. Slide 25 writes "$f'(c)=0$" by mistake [slide 25].
- The normal slope is the **negative** reciprocal $-\frac{1}{dy/dx}$, not just the reciprocal [slide 8].
- $\sin x^\circ$ is in degrees, so the limit is $\frac{\pi}{180}$, not 1 [slide 32].
- Check the theorem's conditions first (continuity, differentiability, and $f(a)=f(b)$ for Rolle) [slides 18-20].
- The differential approximation fails for large $\Delta x$ [slide 2].
- Coffee problem: the cone's size and the "10 cm" depth are distractors (added inference); only the cylinder's $\pi r^2$ matters [slides 5, 6].
- $0\cdot\infty$, $\infty-\infty$, $0^\infty$ and $\infty^0$ forms: first convert to $\frac00$ or $\frac\infty\infty$ (write as a quotient, take a common factor, or take logs), then use L'Hospital [slides 33-37].
- (Added caution) In CMVT, dividing the LMVT for $f$ by the LMVT for $g$ is only a memory aid, because the two $c$'s could differ [slide 26].

## Exam pointers
- The headings marked "\*\* SN" (probably "important / short note") are Approximation, Tangent & Normal, Rolle, LMVT, CMVT and Bolzano [slides 2, 8, 14, 21, 26, 28].
- **Find $c$ (Rolle/LMVT/CMVT):** (1) check the conditions; (2) compute $f(a)$, $f(b)$ and the secant slope; (3) solve $f'(c)=$ that slope; (4) keep only the roots in $(a,b)$ [slides 18-27].
- **Tangent/normal:** find $dy/dx$ at the point (implicitly if needed), then use the slope-point form $y-y_1=m(x-x_1)$ [slides 8-13].
- **Rate problems (MCQ):** $\text{rate of }h=\frac{dV/dt}{dV/dh}$ [slides 5, 6].
- Other question types on the slides: "which theorem is a special case of which" [slide 39]; whether LMVT applies to piecewise or modulus functions (check differentiability at the joining point) [slide 56]; root existence by a sign change (Bolzano) [slides 42, 51]; limits MCQs [slides 33, 37].
- Solve the full 20-question assignment [slides 38-58].

## Quick self-test
1. Approximate $\sqrt{101}$ using differentials. [slide 3]
   **Answer:** $10+\frac{1}{2\sqrt{100}}\times1=10.05$.
2. Find the slopes of the tangent and normal to $x^3+3xy+y^3=2$ at $(1,1)$. [slide 9]
   **Answer:** $\frac{dy}{dx}=-\frac{x^2+y}{x+y^2}=-1$, so the tangent slope is $-1$ ($y=2-x$) and the normal slope is $1$ ($y=x$).
3. Find $c$ for LMVT for $f(x)=\ln x$ on $[1,e]$. [slide 25]
   **Answer:** $\frac1c=\frac{1}{e-1}$, so $c=e-1\approx1.718$.
4. Find $c$ for CMVT with $f=e^x$, $g=e^{-x}$ on $[a,b]$. [slide 27]
   **Answer:** $-e^{2c}=-e^{a+b}$, so $c=\frac{a+b}{2}$, the midpoint.
5. Evaluate $\lim_{x\to0}x\log\sin x$. [slide 33]
   **Answer:** write it as $\frac{\log\sin x}{1/x}$ (an $\frac\infty\infty$ form) and apply L'Hospital to get $-x\cos x\cdot\frac{x}{\sin x}\to0$. The answer is $0$.
