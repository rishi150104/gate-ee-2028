# Engineering Mathematics - Lecture 2 : Standard function graphs (trig, inverse trig, exponential, log), conic sections, graph transformations and composite functions

> PDF-only lecture: there was no recording, so these notes come only from the teacher's slides and handwritten notes (77 pages). Everything is tagged `[slide N]`. Steps or answers that are not on the slides are marked **(added)**.

## 1. Lecture overview

- **Title on the cover slide:** "Introduction to Calculus Part-02 and Limits Part-01" [slide 1]
- **Agenda, in slide order:**
  1. Graphs and properties of the six trigonometric functions: sin, cos, sec, tan, cot, cosec [slides 2-6, 8]
  2. Important points: undefined values vs oscillatory values [slide 7]
  3. Inverse trigonometric functions $\sin^{-1}x$, $\cos^{-1}x$, $\tan^{-1}x$: why the domain must be restricted [slides 9-14]
  4. Exponential function $a^x$ (growth and decay) [slides 15-16]
  5. Logarithmic function $\log_a x$ as the inverse of $a^x$ [slides 17-19]
  6. Solved questions: greatest integer function, $e^{-\ln x}$, a linear function [slides 20-22]
  7. Logistic function $\frac{1}{1+e^{-x}}$ [slide 23]
  8. Important note: symmetry tests, even and odd functions [slide 24]
  9. Conic sections: the four standard parabolas, the ellipse, the hyperbola, identifying a conic from its general equation, asymptotes and the rectangular hyperbola [slides 25-33]
  10. Sinc function [slides 34-35]
  11. Transformations of graphs: vertical/horizontal translation, scaling, reflection, $|f(x)|$, $f(|x|)$, $|y|=f(x)$, with examples [slides 36-49]
  12. Algebra of functions ($f\pm g$, $fg$, $f/g$) and composite functions $f\circ g$, with examples [slides 50-53]
  13. Solved questions on symmetry, even/odd and composition [slides 54-56]
  14. Assignment: 20 questions, including the first limit question [slides 57-77]
- **Prerequisites assumed:** Lecture 1 (functions, domain, range, one-one / many-one functions, greatest integer function), basic trigonometry, and coordinate geometry of lines. [slides 9, 12, 20]

## 2. Concepts and intuition

### 2.1 Trigonometric functions: graphs and key properties

![Slide 2: sine curve marked with zeros at multiples of pi, peaks at pi/2 and range [-1,1]](slides/p02.jpg)

- **Sine:** $\sin(-x)=-\sin x$, so it is an **odd function**. It is **periodic with period $2\pi$** and its range is $[-1,1]$. $\sin x = 0$ for all $x=m\pi$, $m\in\mathbb{Z}$ (the teacher wrote "$\forall$ = for all" and "$\mathbb{Z}$ = integer"). The x-axis is in **radians**. Maximum 1 at $\pi/2$; minimum $-1$ at $3\pi/2$ and $-\pi/2$. [slide 2]

![Slide 3: cosine curve, symmetric about the y-axis, zeros at odd multiples of pi/2](slides/p03.jpg)

- **Cosine:** $\cos(-x)=\cos x$, so it is an **even function**, **symmetric about the y-axis**. It is periodic with period $2\pi$, domain $(-\infty,\infty)$, range $[-1,1]$. $\cos x=0$ for all $x=(2m+1)\frac{\pi}{2}$, $m\in\mathbb{Z}$. [slide 3]

![Slide 4: sec x (black branches) drawn over cos x (yellow); vertical asymptotes where cos x = 0](slides/p04.jpg)

- **Secant:** $\sec x=\frac{1}{\cos x}$. Domain $=\mathbb{R}-\{(2m+1)\frac{\pi}{2},\ m\in\mathbb{Z}\}$, because there $\cos x=0$ and $\sec x\to\pm\infty$. Range $=(-\infty,-1]\cup[1,\infty)$. Each sec branch touches the cos curve at its peaks and troughs ($\pm1$) and opens away from it. [slide 4]

![Slide 5: tan x branches, period pi, asymptotes at odd multiples of pi/2, tan(pi/4)=1](slides/p05.jpg)

- **Tangent:** $\tan x=\frac{\sin x}{\cos x}$. Domain: $\mathbb{R}-\{(2m+1)\frac{\pi}{2},\ m\in\mathbb{Z}\}$. **Period $=\pi$** (not $2\pi$). It is an **odd function**, $\tan(-x)=-\tan x$, "symmetric in 1st & 3rd quadrant". The graph marks $\tan(\pi/4)=1$. [slide 5]
- **Cotangent:** $\cot x=\frac{1}{\tan x}=\frac{\cos x}{\sin x}$. Domain $=\mathbb{R}-\{x=m\pi,\ m\in\mathbb{Z}\}$. Period $=\pi$. **Odd function**, $\cot(-x)=-\cot x$. Each branch falls from $+\infty$ (just right of $m\pi$) to $-\infty$ (just left of $(m+1)\pi$), crossing zero at $\pi/2,\ 3\pi/2,\dots$ [slide 6]

![Slide 8: cosec x (green) drawn over sin x (red), asymptotes at multiples of pi](slides/p08.jpg)

- **Cosecant:** $\operatorname{cosec}x=\frac{1}{\sin x}$. Domain $=\mathbb{R}-\{x=m\pi,\ m\in\mathbb{Z}\}$. The cosec branches touch the sine curve at $\pm1$ and open away from it (same idea as sec over cos). [slide 8]
  - Range **(added)**: $(-\infty,-1]\cup[1,\infty)$; period $2\pi$; odd function.

### 2.2 Undefined value vs oscillatory value

- **Undefined value** ($\to\pm\infty$): e.g. $f(x)=\tan x$ gives $f(\pi/2)=+\infty$, an undefined value. [slide 7]
- **Oscillatory value** (finite but uncertain): e.g. $f(x)=\sin\left(\frac{2}{x}\right)$ gives $f(0)=\sin(\infty)$. This is an oscillatory value: "always sin will lie b/w $-1$ & $1$", so it is finite, but which value it takes cannot be fixed. [slide 7]
- **(added)** Why this matters: both ideas come back in Limits. A limit that blows up to $\pm\infty$ and a limit that oscillates (such as $\sin(1/x)$ as $x\to0$) both **do not exist**, but for different reasons.

### 2.3 Inverse trigonometric functions: why the domain is restricted

- $y=\sin x$ is a **many-one function**. To consider $\sin^{-1}x$ we **must restrict the domain** of $\sin x$ to $-\frac{\pi}{2}\le x\le\frac{\pi}{2}$, where it is **one-one**. [slide 9]
- **Horizontal line test:** "if a horizontal line cuts the curve at multiple points" then the function is many-one, so it has no inverse unless you restrict it. [slide 12]

![Slide 10: the red one-one piece of sin x on [-pi/2, pi/2] reflected to give sin^-1 x](slides/p10.png)

- **Building $\sin^{-1}x$:** take the red, one-one piece of $\sin x$ on $[-\pi/2,\pi/2]$ and reflect it about $y=x$ (axes swapped). This gives $\sin^{-1}x$ with **domain $[-1,1]$** and **range $[-\frac{\pi}{2},\frac{\pi}{2}]$**. The yellow curve on the right is the full $x=\sin y$; only the red part is the function. [slides 9-10]
- **$\cos^{-1}x$:** restrict the domain of $\cos x$ to $0\to\pi$ "in order to make it one-one". On $[0,\pi]$, cos is **monotonically decreasing**, hence one-one. So $\cos^{-1}x$ has **domain $[-1,1]$** and **range $[0,\pi]$**. The graph falls from $(-1,\pi)$ through $(0,\pi/2)$ to $(1,0)$. [slides 11-12]

![Slide 12: horizontal-line test on cos x, the decreasing piece on [0, pi], and the resulting cos^-1 x](slides/p12.png)

- **$\tan^{-1}x$:** restrict the domain of $\tan x$ to $(-\frac{\pi}{2},\frac{\pi}{2})$. There it is **monotonically increasing**, so one-one, and the "inverse is possible". $\tan^{-1}x$ has **domain $(-\infty,\infty)$** and **range $(-\frac{\pi}{2},\frac{\pi}{2})$**. Its horizontal asymptotes are $y=\pm\pi/2$. [slides 13-14]
- **Key idea:** a function that is **monotonic** (strictly increasing or decreasing) on an interval is one-one there, so it can be inverted on that interval. [slides 12-13]

### 2.4 Exponential function $y=a^x$

![Slide 15: e^x growth and e^-x decay, both passing through (0,1)](slides/p15.jpg)

- $y=a^x$ is the **exponential** function. [slide 15]
  - If $a>1$: as $x\uparrow$, $y\uparrow$. This is **exponential growth**. Example: $e^x$, since $e=2.718>1$.
  - If $a<1$ (i.e. $0<a<1$): as $x\uparrow$, $y\downarrow$. This is **exponential decay**. Example: $e^{-x}=\left(\frac{1}{e}\right)^x$ with $\frac1e<1$.
- Both $e^x$ and $e^{-x}$ pass through $(0,1)$, stay above the x-axis, and have the x-axis as an asymptote. [slide 15]
- The textbook slide shows the two shapes again: $0<a<1$ is decay, $a>1$ is growth. [slide 16]

### 2.5 Logarithmic function $y=\log_a x$

![Slide 18: a^x and its inverse log_a x for a>1; log has domain (0,inf), range (-inf,inf), crosses x-axis at 1](slides/p18.png)

- $y=\log_a x$ is the **inverse of $a^x$**: its graph is the mirror image of $a^x$ about $y=x$. [slide 17]
- **$a>1$** (marked "**more important**"): increasing, crosses the x-axis at $x=1$, **domain $(0,\infty)$**, **range $(-\infty,\infty)$**. Since $e>1$, the same curve applies to $\log_e x=\ln x$. [slides 17-18]
- **$0<a<1$:** $a^x$ decreases through $(0,1)$, and $\log_a x$ decreases through $(1,0)$; positive for $x<1$ and negative for $x>1$. [slides 17, 19]

### 2.6 Logistic function

![Slide 23: logistic S-curve rising from 0 (x to -inf) to 1 (x to +inf)](slides/p23.jpg)

- $f(x)=\frac{1}{1+e^{-x}}$ is an S-shaped curve. As $x\to-\infty$, $e^{-x}\to\infty$, so $f(-\infty)=0$. As $x\to\infty$, $e^{-x}\to0$, so $f(\infty)=\frac{1}{1+0}=1$. The graph rises smoothly from 0 to 1. [slide 23]
- **(added)** $f(0)=\frac12$; the horizontal asymptotes are $y=0$ and $y=1$.

### 2.7 Symmetry of curves; even and odd functions

- **Symmetry tests** (replace and see whether the equation is unchanged): [slide 24]
  - $y\to-y$ leaves the function unchanged: the curve is **symmetric about the x-axis**.
  - $x\to-x$ leaves it unchanged: **symmetric about the y-axis**.
  - $y\to x$ (swap $x$ and $y$) leaves it unchanged: **symmetric about $y=x$**.
- **Even function:** $f(-x)=f(x)$. **Odd function:** $f(-x)=-f(x)$. Each must hold for every $x$ in the function's domain. [slide 24]
- Examples from the trig slides: sin, tan, cot (and cosec) are odd; cos (and sec) are even. [slides 2-6]

### 2.8 Conic sections

**Parabola** (eccentricity $e=1$) [slides 25-28]

![Slide 25: parabola y^2=4ax with vertex, focus (a,0), directrix x=-a, latus rectum x=a of length 4a](slides/p25.jpg)

- **(i) $y^2=4ax$:** the power of $x$ is 1, so the curve is **symmetric about the x-axis** and opens to the right. Vertex $(0,0)$, focus $(a,0)$, axis is the x-axis ($y=0$), directrix $x=-a$, latus rectum $x=a$, latus-rectum length $4a$ (it runs from $(a,2a)$ to $(a,-2a)$). This curve "**cannot be treated as a function**": it is **one-many**, because each $x>0$ gives two values of $y$. [slide 25]
- **(ii) $y^2=-4ax$:** "due to minus, take reflection about y-axis", so it opens to the left. Vertex $(0,0)$, focus $(-a,0)$, axis $y=0$, directrix $x=+a$, latus rectum $x=-a$, length $4a$. (The teacher corrected the printed signs by hand.) [slide 26]
- **(iii) $x^2=4ay$** (printed as "(ii)"): the power of $y$ is 1, so it is **symmetric about the y-axis** and opens upward. Vertex $(0,0)$, focus $(0,a)$, axis is the y-axis, directrix $y=-a$, latus rectum $y=a$, length $4a$. [slide 27]
- **(iv) $x^2=-4ay$:** "take mirror image about x-axis", so it opens downward. Vertex $(0,0)$, focus $(0,-a)$, axis is the y-axis ($x=0$), directrix $y=a$, latus rectum $y=-a$ (handwritten), length $4a$. **Eccentricity $=1$** for every parabola. [slide 28]
- **Rule of thumb:** the variable that appears to the **first power** tells you the axis: $y^2=\pm4ax$ has the x-axis as axis, and $x^2=\pm4ay$ has the y-axis. The **sign** tells you which way it opens. [slides 25-28]

**Ellipse** ($e<1$) [slides 29-30]

![Slide 29: ellipse with a>b: major axis on x, foci (+-ae,0), directrices x=+-a/e](slides/p29.jpg)

- $\frac{x^2}{a^2}+\frac{y^2}{b^2}=1$ with $a^2>b^2$: eccentricity $e=\sqrt{1-\frac{b^2}{a^2}}$, and $e<1$ for an ellipse. Since $a>b$, the **major axis is along the x-axis** (length $2a$, from $-a$ to $a$) and the **minor axis is along the y-axis** (from $-b$ to $b$). Foci $(\pm ae,0)$; directrices $x=\pm\frac{a}{e}$. [slide 29]
- If $b^2>a^2$ ($b>a$): the **major axis is along the y-axis** (length $2b$) and the minor axis along the x-axis (length $2a$). Foci $(0,\pm be)$; directrices $y=\pm\frac{b}{e}$. [slide 30]
  - **(added)** In this case $e=\sqrt{1-\frac{a^2}{b^2}}$.
- **If $a=b$:** $e=0$ and the ellipse becomes a **circle** $x^2+y^2=a^2$ with centre $(0,0)$ and radius $a$. [slide 30]

**Hyperbola** ($e>1$) [slide 31]

![Slide 31: hyperbola x^2/a^2 - y^2/b^2 = 1 with vertices (+-a,0), foci (+-ae,0), directrices and asymptotes; sketch of the conjugate y^2/b^2 - x^2/a^2 = 1](slides/p31.jpg)

- $\frac{x^2}{a^2}-\frac{y^2}{b^2}=1$ with $e>1$ and $e=\sqrt{1+\frac{b^2}{a^2}}$. [slide 31]
- "x: +ve, y: −ve, so the **axis of hyperbola = x**": the term with the plus sign decides the transverse axis. Vertices $(\pm a,0)$; foci $(\pm ae,0)$; directrices $x=\pm\frac{a}{e}$. The foci and directrices have the "same as ellipse" form. The hyperbola has two **asymptotes** through the origin. The teacher marked the centre "(0,0)" and put dots on the vertices $(\pm a,0)$. [slide 31]
- $\frac{y^2}{b^2}-\frac{x^2}{a^2}=1$: now $y$ has the plus sign, so the hyperbola opens up and down (the teacher's sketch shows branches above and below with dashed asymptotes). [slide 31]
- **(added)** The asymptotes of $\frac{x^2}{a^2}-\frac{y^2}{b^2}=1$ are $y=\pm\frac{b}{a}x$.

**Identifying a conic from its general equation** (marked **"\*\*SN"**) [slide 32]

- General conic: $Ax^2+Bxy+Cy^2+Dx+Ey+F=0$ with constants $A,\dots,F$.
  1. $A$ and $C$ non-zero, **equal**, $B=0$, same sign: **circle**.
  2. $A$ and $C$ non-zero, **unequal**, same sign: **ellipse**.
  3. $A$ **or** $C$ is zero: **parabola**.
  4. $A$ and $C$ non-zero with **different signs**: **hyperbola**.

**Asymptotes and rectangular hyperbolas** [slide 33]

![Slide 33: rectangular hyperbola x^2-y^2=a^2 with perpendicular asymptotes y=+-x, and xy=c^2 with the axes as asymptotes](slides/p33.jpg)

- **$x^2-y^2=a^2$ (rectangular hyperbola):** its asymptotes $y=x$ and $y=-x$ are **perpendicular**, which is why it is called rectangular. The teacher marked the right angles. [slide 33]
- **$xy=c^2$:** the asymptotes are the **x-axis and y-axis**. The branches lie in the 1st and 3rd quadrants and pass through $(c,c)$ and $(-c,-c)$. The teacher also marked the right angle between these two asymptotes (the axes) at the origin, so $xy=c^2$ is rectangular too. [slide 33]

### 2.9 Sinc function

![Slide 34: sinc(x)=sin x / x, value 1 at x=0, zeros at nonzero multiples of pi, decaying ripples](slides/p34.jpg)

- $\operatorname{sinc}(x)=\frac{\sin x}{x}$ (un-normalised) or $\operatorname{sinc}(x)=\frac{\sin(\pi x)}{\pi x}$ (normalised; the printed slide calls both "unnormallized", see section 15). [slide 34]
- At $x=0$, $\operatorname{sinc}(x)=1$. $\operatorname{sinc}(x)=0$ wherever $\sin x=0$, i.e. $x=m\pi$, $m\in\mathbb{Z}$ (excluding $m=0$, see section 7). [slide 34]
- **Properties:** (1) $\operatorname{sinc}x$ is an **even** function of $x$. (2) $\operatorname{sinc}x=0$ for $x=\pm n\pi$, because there $\frac{\sin x}{x}=0$. [slide 35]
- **(added)** Even because $\frac{\sin(-x)}{-x}=\frac{-\sin x}{-x}=\frac{\sin x}{x}$ (odd ÷ odd = even). The value 1 at $x=0$ is the standard limit $\lim_{x\to0}\frac{\sin x}{x}=1$, which belongs to the Limits chapter.

### 2.10 Transformations of graphs

- **Vertical translation** (with $c>0$): $y=f(x)+c$ moves the graph **up** by $c$ units; $y=f(x)-c$ moves it **down** by $c$. [slide 36]
  - Example: from $y=|x|$, the graph of $|x|+3$ is the same V with its vertex at $(0,3)$, and $|x|-6$ has its vertex at $(0,-6)$. [slide 37]
- **Horizontal translation** ($c>0$): $y=f(x-c)$ moves the graph **right** by $c$; $y=f(x+c)$ moves it **left** by $c$. [slide 38]
  - Example: $|x-2|$ has its vertex at $x=2$ and $|x+2|$ at $x=-2$. [slide 39]
- **Scaling** ($c>1$): [slide 40]
  - $y=cf(x)$ **stretches vertically** by a factor $c$: "multiply y-axis values by c".
  - $y=\frac1c f(x)$ **compresses vertically** by $c$: "divide y-axis value by c".
  - $y=f(cx)$ **compresses horizontally** by $c$: "divide x-axis values by c".
  - $y=f(x/c)$ **stretches horizontally** by $c$: "multiply all x-axis values by c".
- **Reflection** ($c=-1$): $y=-f(x)$ reflects across the **x-axis**; $y=f(-x)$ reflects across the **y-axis**. [slide 40]
  - Example: from $f(x)=e^x$, the graph of $f(5x)=e^{5x}$ still passes through $(0,1)$, but its "width reduces by a factor of 5". $f(-x)=e^{-x}$ is the mirror image about the y-axis. [slide 41]
  - Example: from $f(x)=\sqrt x$, the graph of $-f(x)$ is the mirror image below the x-axis, and $2f(x)$ has its height ("h") doubled. [slide 42]
- **$y=|f(x)|$:** take the mirror image of the part of the graph **below the x-axis**, i.e. make the negative part of the graph positive. [slide 43]
  - Example: $|\ln x|$: the part of $\ln x$ for $0<x<1$ (below the axis) flips up, so the graph has a V-shaped corner at $x=1$. [slide 43]

![Slide 44: |x^2-2x-3|: the part of the parabola between roots -1 and 3 flipped above the axis; corners at the roots are 'not diff.'](slides/p44.jpg)

  - Example: $|x^2-2x-3|$. Factorise: $(x+1)(x-3)=x^2-2x-3$, so the roots are $-1$ and $3$. The part between the roots (below the axis) is flipped up. At $x=-1$ and $x=3$ the graph has sharp corners: "**not diff.**" (not differentiable). [slide 44]
- **$y=f(|x|)$:** **remove the left portion** of the curve ($x<0$) and **take the mirror image of the right portion about the y-axis**. $f(|x|)$ is always even, because $f(|-x|)=f(|x|)$. [slide 45]

![Slide 45: e^x turned into e^|x| by keeping the right half and mirroring it](slides/p45.jpg)

  - Example: from $e^x$, the graph of $e^{|x|}$ is a V-like curve with minimum 1 at $x=0$. On the $e^x$ sketch the teacher drew the left part ($x<0$) in a different colour (blue), marking the part that gets thrown away. Only the right part (pink) is kept and mirrored. [slide 45]
  - For $f(-|x|)$: first draw $f(-x)$ (flip about the y-axis), then apply the $|x|$ rule to it. [slide 45]
- **$|y|=f(x)$:** **remove the lower portion** of the curve ($y<0$) and **take the mirror image of the upper half about the x-axis**. [slide 46]
  - Example: $|y|=\sin x$. Wherever $\sin x\ge0$, the arch is drawn together with its mirror image below the axis, forming closed loops. Where $\sin x<0$ there is no graph. [slide 46]
- **Combined example: $|y|=|e^{-|x|}-1|$, done step by step** [slides 47-48]:
  1. Start with $e^{-x}$ (decay curve).
  2. Get $e^{-|x|}$ (rule $f(|x|)$): a peak of 1 at $x=0$, decaying on both sides.
  3. Get $e^{-|x|}-1$ (shift down by 1): peak at 0, tending to $-1$ on both sides, so it lies entirely below the axis.
  4. Get $|e^{-|x|}-1|$ (rule $|f(x)|$): flip it up. It is 0 at $x=0$ and rises towards 1 on both sides.
  5. Get $|y|=|e^{-|x|}-1|$ (rule $|y|=f(x)$): mirror the whole curve about the x-axis, giving an "X"-like pair of curves crossing at the origin.

![Slide 47: four-step construction e^-x, e^-|x|, e^-|x| - 1, |e^-|x| - 1|](slides/p47.jpg)

![Slide 48: final step, |e^-|x| - 1| mirrored about the x-axis to give |y| = |e^-|x| - 1|, an X-shaped pair of curves through the origin](slides/p48.jpg)

### 2.11 Algebra of functions and composite functions

- Like numbers, functions can be added, subtracted, multiplied and divided (except where the denominator is zero). For $x\in D(f)\cap D(g)$: $(f+g)(x)=f(x)+g(x)$, $(f-g)(x)=f(x)-g(x)$, $(fg)(x)=f(x)g(x)$, and $\left(\frac fg\right)(x)=\frac{f(x)}{g(x)}$ where $g(x)\ne0$. [slide 50]
- The "+" on the left of $(f+g)(x)=f(x)+g(x)$ means **addition of functions**; the "+" on the right means **addition of the real numbers** $f(x)$ and $g(x)$. [slide 50]
- **Composite function** (marked **"\*\*SN"**): composition is another way of combining functions, where the **output of one function becomes the input of the second**. $(f\circ g)(x)=f(g(x))$, read "f composed with g". [slide 51]
- **Domain of $f\circ g$:** the numbers $x$ in the domain of $g$ for which $g(x)$ lies in the domain of $f$. So $f\circ g$ can be formed when the **range of $g$ lies in the domain of $f$**. To find $(f\circ g)(x)$, first find $g(x)$, then find $f(g(x))$. [slides 51-52]
- **Machine diagram:** $x\to[g]\to g(x)\to[f]\to f(g(x))$. Arrow diagram: $x\xrightarrow{g}g(x)\xrightarrow{f}f(g(x))$, and the direct arrow $x\to f(g(x))$ is $f\circ g$. [slide 52]

![Slide 52: machine diagram and arrow diagram for f o g](slides/p52.jpg)

- **Practical rule** (handwritten): "replace $x$ by $g(x)$ inside $f(x)$". [slide 53]

## 3. Definitions

- **Odd function:** $f(-x)=-f(x)$ for every $x$ in the domain, e.g. $\sin x$, $\tan x$, $\cot x$. [slides 2, 5, 6, 24]
- **Even function:** $f(-x)=f(x)$ for every $x$ in the domain; the graph is symmetric about the y-axis, e.g. $\cos x$, $\operatorname{sinc}x$. [slides 3, 24, 35]
- **Periodic function / period:** the graph repeats after a fixed interval. The period is $2\pi$ for sin and cos, and $\pi$ for tan and cot. [slides 2, 3, 5, 6]
- **$\forall$:** "for all". **$m\in\mathbb{Z}$:** $m$ is an integer. [slide 2]
- **Undefined value:** a value that tends to $\pm\infty$, e.g. $\tan(\pi/2)$. [slide 7]
- **Oscillatory value:** a value that is finite but uncertain, e.g. $\sin(\infty)$, which is somewhere in $[-1,1]$. [slide 7]
- **Many-one function:** many inputs map to the same output; a horizontal line cuts the graph at several points. [slides 9, 12]
- **One-one function:** each output comes from exactly one input; it can be inverted. [slides 9, 12, 13]
- **Monotonically increasing / decreasing:** always rising or always falling on an interval. Such a function is one-one there. [slides 12, 13]
- **Inverse trigonometric function:** the inverse of a trig function after its domain has been restricted to make it one-one: $\sin^{-1}:[-1,1]\to[-\frac\pi2,\frac\pi2]$, $\cos^{-1}:[-1,1]\to[0,\pi]$, $\tan^{-1}:\mathbb{R}\to(-\frac\pi2,\frac\pi2)$. [slides 9-14]
- **Exponential growth / decay:** $a^x$ with $a>1$ (growth) or $0<a<1$ (decay). [slides 15-16]
- **Logarithmic function:** $\log_a x$, the inverse of $a^x$. $\ln x=\log_e x$. [slides 17-18]
- **Greatest integer function $[[x]]$:** the greatest integer less than or equal to $x$ (the floor). [slide 20]
- **Logistic function:** $f(x)=\frac{1}{1+e^{-x}}$. [slide 23]
- **Vertex, focus, axis, directrix, latus rectum** (parabola): the turning point; the fixed point $(a,0)$; the line of symmetry; the fixed line $x=-a$; and the chord through the focus perpendicular to the axis (length $4a$). [slide 25]
- **Eccentricity $e$:** $e=1$ for a parabola, $e<1$ for an ellipse, $e=0$ for a circle, $e>1$ for a hyperbola. [slides 28-31]
- **Major / minor axis:** the longer / shorter axis of the ellipse. [slides 29-30]
- **Asymptote:** a line that the curve approaches but never meets. [slides 31, 33]
- **Rectangular hyperbola:** a hyperbola whose asymptotes are perpendicular, e.g. $x^2-y^2=a^2$. $xy=c^2$ is also rectangular, with the axes as asymptotes. [slide 33]
- **Sinc function:** $\frac{\sin x}{x}$ (or $\frac{\sin\pi x}{\pi x}$). [slide 34]
- **Vertical / horizontal translation:** a shift of the graph up/down or left/right. [slides 36, 38]
- **Composite function $f\circ g$:** $(f\circ g)(x)=f(g(x))$. [slide 51]

## 4. Formulas

| Formula | Meaning of symbols | Conditions / when valid | Source |
|---|---|---|---|
| $\sin(-x)=-\sin x$; period $2\pi$; range $[-1,1]$ | sine is odd | all real $x$ | [slide 2] |
| $\sin x=0 \iff x=m\pi$ | $m$ integer | — | [slide 2] |
| $\cos(-x)=\cos x$; period $2\pi$; domain $\mathbb{R}$; range $[-1,1]$ | cosine is even | — | [slide 3] |
| $\cos x=0 \iff x=(2m+1)\frac{\pi}{2}$ | $m\in\mathbb{Z}$ | — | [slide 3] |
| $\sec x=\frac1{\cos x}$; domain $\mathbb{R}-\{(2m+1)\frac\pi2\}$; range $(-\infty,-1]\cup[1,\infty)$ | $\sec\to\pm\infty$ where $\cos=0$ | — | [slide 4] |
| $\tan x=\frac{\sin x}{\cos x}$; domain $\mathbb{R}-\{(2m+1)\frac\pi2\}$; period $\pi$; $\tan(-x)=-\tan x$ | — | — | [slide 5] |
| $\cot x=\frac1{\tan x}=\frac{\cos x}{\sin x}$; domain $\mathbb{R}-\{m\pi\}$; period $\pi$; $\cot(-x)=-\cot x$ | — | — | [slide 6] |
| $\operatorname{cosec}x=\frac1{\sin x}$; domain $\mathbb{R}-\{m\pi\}$ | — | — | [slide 8] |
| $y=\sin^{-1}x$: $-1\le x\le1$, $-\frac\pi2\le y\le\frac\pi2$ | principal branch | sin restricted to $[-\frac\pi2,\frac\pi2]$ | [slides 9-10] |
| $y=\cos^{-1}x$: $-1\le x\le1$, $0\le y\le\pi$ | principal branch | cos restricted to $[0,\pi]$ | [slides 11-12] |
| $y=\tan^{-1}x$: $-\infty<x<\infty$, $-\frac\pi2<y<\frac\pi2$ | principal branch | tan restricted to $(-\frac\pi2,\frac\pi2)$ | [slides 13-14] |
| $y=a^x$: growth if $a>1$, decay if $0<a<1$; passes through $(0,1)$ | $a$ = base | $a>0$ | [slides 15-16] |
| $e=2.718>1$; $e^{-x}=\left(\frac1e\right)^x$ | — | — | [slide 15] |
| $y=\log_a x$: domain $(0,\infty)$, range $(-\infty,\infty)$, passes through $(1,0)$ | inverse of $a^x$ | $a>0,\ a\ne1$ | [slides 17-19] |
| $\log_e x=\ln x$ | natural log | — | [slide 18] |
| $-\ln x=\ln\frac1x$; $e^{\ln u}=u$ | $e$ and $\ln$ are inverse functions | $x,u>0$ | [slide 21] |
| $y=mx+c$ | $m$ = slope, $c$ = intercept | linear function | [slide 22] |
| $f(x)=\frac1{1+e^{-x}}$; $f(-\infty)=0$, $f(\infty)=1$ | logistic | — | [slide 23] |
| $y\to-y$ unchanged: symmetric about x-axis; $x\to-x$ unchanged: about y-axis; $x\leftrightarrow y$ unchanged: about $y=x$ | symmetry tests | — | [slide 24] |
| Even: $f(-x)=f(x)$; Odd: $f(-x)=-f(x)$ | — | every $x$ in the domain | [slide 24] |
| $y^2=4ax$: V$(0,0)$, F$(a,0)$, axis $y=0$, directrix $x=-a$, LR $x=a$, LR length $4a$ | $a>0$ | opens right | [slide 25] |
| $y^2=-4ax$: F$(-a,0)$, directrix $x=a$, LR $x=-a$, length $4a$ | — | opens left | [slide 26] |
| $x^2=4ay$: F$(0,a)$, axis = y-axis, directrix $y=-a$, LR $y=a$, length $4a$ | — | opens up | [slide 27] |
| $x^2=-4ay$: F$(0,-a)$, axis $x=0$, directrix $y=a$, LR $y=-a$, length $4a$; $e=1$ | — | opens down | [slide 28] |
| Ellipse $\frac{x^2}{a^2}+\frac{y^2}{b^2}=1$, $a>b$: $e=\sqrt{1-\frac{b^2}{a^2}}<1$, foci $(\pm ae,0)$, directrices $x=\pm\frac ae$ | major axis on x | $a^2>b^2$ | [slide 29] |
| Ellipse with $b>a$: foci $(0,\pm be)$, directrices $y=\pm\frac be$; **(added)** $e=\sqrt{1-\frac{a^2}{b^2}}$ | major axis on y | $b^2>a^2$ | [slide 30] |
| $a=b$: $e=0$, circle $x^2+y^2=a^2$ | centre $(0,0)$, radius $a$ | — | [slide 30] |
| Hyperbola $\frac{x^2}{a^2}-\frac{y^2}{b^2}=1$: $e=\sqrt{1+\frac{b^2}{a^2}}>1$, vertices $(\pm a,0)$, foci $(\pm ae,0)$, directrices $x=\pm\frac ae$ | transverse axis = x | — | [slide 31] |
| **(added)** Hyperbola asymptotes $y=\pm\frac bax$ | — | — | [slide 31] |
| $Ax^2+Bxy+Cy^2+Dx+Ey+F=0$: circle ($A=C$, $B=0$, same sign); ellipse ($A\ne C$, same sign); parabola ($A$ or $C=0$); hyperbola ($A,C$ opposite signs) | conic test | $A,C$ non-zero except in the parabola case | [slide 32] |
| $x^2-y^2=a^2$: asymptotes $y=\pm x$ (perpendicular) | rectangular hyperbola | — | [slide 33] |
| $xy=c^2$: asymptotes are the x- and y-axes; passes through $(c,c)$, $(-c,-c)$ | — | — | [slide 33] |
| $\operatorname{sinc}x=\frac{\sin x}{x}$ or $\frac{\sin\pi x}{\pi x}$; $\operatorname{sinc}0=1$; zeros at $x=\pm n\pi$ ($n\ne0$); even | — | — | [slides 34-35] |
| $f(x)\pm c$: shift up/down by $c$ | — | $c>0$ | [slide 36] |
| $f(x\mp c)$: shift right/left by $c$ | — | $c>0$ | [slide 38] |
| $cf(x)$ vertical stretch; $\frac1cf(x)$ vertical compression; $f(cx)$ horizontal compression; $f(x/c)$ horizontal stretch | — | $c>1$ | [slide 40] |
| $-f(x)$: reflect in x-axis; $f(-x)$: reflect in y-axis | — | — | [slide 40] |
| $|f(x)|$: flip the part below the x-axis up | — | — | [slide 43] |
| $f(|x|)$: drop $x<0$, mirror the $x\ge0$ part in the y-axis | — | — | [slide 45] |
| $|y|=f(x)$: drop $y<0$, mirror the upper part in the x-axis | — | — | [slide 46] |
| $(f\pm g)(x)=f(x)\pm g(x)$; $(fg)(x)=f(x)g(x)$; $(f/g)(x)=\frac{f(x)}{g(x)}$ | — | $x\in D(f)\cap D(g)$; $g(x)\ne0$ for $f/g$ | [slide 50] |
| $(f\circ g)(x)=f(g(x))$ | f composed with g | $x\in D(g)$ and $g(x)\in D(f)$ | [slides 51-52] |

## 5. Derivations

**5.1 Why $\sin^{-1}x$ has domain $[-1,1]$ and range $[-\pi/2,\pi/2]$** [slides 9-10]
1. $y=\sin x$ is many-one: the same $y$ value repeats every $2\pi$ (horizontal line test).
2. Restrict $\sin x$ to $[-\pi/2,\pi/2]$. There it rises monotonically from $-1$ to $1$, so it is one-one.
3. The inverse swaps the roles of $x$ and $y$: the old range $[-1,1]$ becomes the domain, and the old (restricted) domain $[-\pi/2,\pi/2]$ becomes the range.
4. Graphically, reflect the red piece about $y=x$.

**5.2 Same reasoning for $\cos^{-1}x$ and $\tan^{-1}x$** [slides 11-14]
- $\cos x$ is monotonically decreasing on $[0,\pi]$, so $\cos^{-1}:[-1,1]\to[0,\pi]$.
- $\tan x$ is monotonically increasing on $(-\pi/2,\pi/2)$ and takes all real values, so $\tan^{-1}:(-\infty,\infty)\to(-\pi/2,\pi/2)$.

**5.3 Why $e^{-x}$ is a decay curve** [slide 15]
- $e^{-x}=\left(\frac1e\right)^x$, and $\frac1e<1$ (because $e=2.718>1$), so by the $a<1$ rule $y$ falls as $x$ rises.

**5.4 Limits of the logistic function** [slide 23]
- As $x\to-\infty$: $e^{-x}\to\infty$, so $f=\frac{1}{1+\infty}\to0$.
- As $x\to\infty$: $e^{-x}\to0$, so $f=\frac{1}{1+0}=1$.

**5.5 Parabola variants by reflection** [slides 26, 28]
- $y^2=-4ax$ is $y^2=4ax$ with $x\to-x$, so reflect about the y-axis: every x-coordinate (focus, directrix, LR) changes sign.
- $x^2=-4ay$ is $x^2=4ay$ with $y\to-y$, so take the mirror image about the x-axis.

**5.6 Zeros of sinc** [slides 34-35]
- $\operatorname{sinc}x=\frac{\sin x}{x}=0$ when $\sin x=0$ (and $x\ne0$), i.e. $x=\pm n\pi$. At $x=0$ the value is 1.

**5.7 Why $f(|x|)$ is always even** [slide 45]
- $f(|-x|)=f(|x|)$, so replacing $x$ by $-x$ changes nothing, and the graph is symmetric about the y-axis.

**5.8 Domain of a composite** [slide 53]
- For $f(x)=\sqrt x$ and $g(x)=x+1$: $f$ needs its input $\ge0$, so $f\circ g$ needs $g(x)\ge0$, i.e. $x+1\ge0$, i.e. $x\ge-1$.

## 6. Worked examples and solved questions

**Q1 (greatest integer function)** [slide 20]
- Find: (1) $[[7.1]]$ (2) $[[1.8]]$ (3) $[[\pi]]$ (4) $[[-6.8]]$ (5) $[[-2.1]]$ (6) $[[0]]$
- Answers: **7, 1, 3, −7, −3, 0.**
- Key idea: take the greatest integer $\le x$. For negative non-integers this goes **down**, away from zero: $[[-6.8]]=-7$, not $-6$; and $[[-2.1]]=-3$. For $[[\pi]]$, $\pi=3.14\ldots$ gives 3.

**Q2** [slide 21]
- The expression $e^{-\ln x}$ for $x>0$ equals: (a) $-x$ (b) $x$ (c) $x^{-1}$ (d) $-x^{-1}$
- Solution: $-\ln x=\ln\frac1x$, so $e^{-\ln x}=e^{\ln(1/x)}=\frac1x$. **Answer (c) $x^{-1}$.**
- Key idea: "$e$ & $\ln$ are inverse functions": first move the minus sign inside the log as a reciprocal, then cancel $e$ with $\ln$.

**Q3** [slide 22]
- A function $f(x)$ is linear, with value 29 at $x=-2$ and 39 at $x=3$. Find its value at $x=5$. Options: (a) 59 (b) 45 (c) 43 (d) 35.
- Solution: let $y=mx+c$. Then $29=-2m+c$ and $39=3m+c$. Subtracting gives $5m=10$, so $m=2$ and $c=33$. Hence $y=2x+33$, and at $x=5$, $y=43$. **Answer (c) 43.**
- Key idea: a linear function is fixed by two points.

**Transformation examples** [slides 37, 39, 41-49]
- $y=|x|+3$ and $y=|x|-6$: the V moves up 3 / down 6. [slide 37]
- $y=|x-2|$ and $y=|x+2|$: the V moves right 2 / left 2. [slide 39]
- $f(x)=e^x$: $f(5x)$ is narrower by a factor of 5; $f(-x)=e^{-x}$ is its mirror image. [slide 41]
- $f(x)=\sqrt x$: $-f(x)$ is reflected below the x-axis; $2f(x)$ has double the height. [slide 42]
- $|\ln x|$ [slide 43]; $|x^2-2x-3|$ with roots $-1,3$ and non-differentiable corners [slide 44]; $e^{|x|}$ [slide 45]; $|y|=\sin x$ [slide 46]; $|y|=|e^{-|x|}-1|$ in four steps [slides 47-48]. See section 2.10.

**Composite function example** [slide 53]
- If $f(x)=\sqrt x$ and $g(x)=x+1$, find (a) $(f\circ g)(x)$ (b) $(g\circ g)(x)$.
- (a) Replace $x$ by $g(x)$ inside $f$: $f\circ g(x)=\sqrt{x+1}$. Domain of $f$ is $x\ge0$, so $f\circ g$ needs $g(x)\ge0$, i.e. $x+1\ge0$, i.e. **$x\ge-1$** (domain $[-1,\infty)$).
- (b) $g\circ g(x)=g(x)+1$ (put $g(x)$ in place of $x$) $=x+1+1=$ **$x+2$**, with domain $(-\infty,\infty)$.

**Question 01 (symmetry)** [slide 54]
- The curve $x^2+y^2=3axy$ is: (a) symmetrical about the x-axis (b) symmetrical about the y-axis (c) symmetrical about the line $y=x$ (d) tangential to $x=y=a/3$.
- Solution: "exchange $x$ & $y$": the equation becomes $y^2+x^2=3ayx$, so the "function remains same". **Answer (c).**
- **(added)** Check of the others: $y\to-y$ gives $x^2+y^2=-3axy$, which is different, so (a) is false; (b) is false for the same reason.

**Question 02 (even/odd)** [slide 55]
- $f(x)=e^x$ is: (a) even (b) odd (c) neither even nor odd (d) none.
- Solution: the graph of $e^x$ is neither symmetric about the y-axis nor about the origin ($f(0)=1\ne0$). **Answer (c) neither even nor odd.**
- **(added)** Algebraically: $f(-x)=e^{-x}$, which is neither $e^x$ nor $-e^x$.

**Question 03 (composition)** [slide 56]
- Let $f(x)=x-7$ and $g(x)=x^2$. Graph $f$ and $g$ together with $f\circ g$ and $g\circ f$.
- $f\circ g(x)=g(x)-7=x^2-7$, domain $(-\infty,\infty)$.
- $g\circ f(x)=(f(x))^2=(x-7)^2$, domain $(-\infty,\infty)$.
- **(added)** Graphs: $x^2-7$ is the parabola $x^2$ shifted down 7 (vertex $(0,-7)$). $(x-7)^2$ is $x^2$ shifted right 7 (vertex $(7,0)$). This shows $f\circ g\ne g\circ f$.

## 7. Traps and common mistakes

- **The period of tan and cot is $\pi$, not $2\pi$.** sin, cos, sec and cosec have period $2\pi$. [slides 2-6]
- **sec and tan are undefined where $\cos x=0$** ($x=(2m+1)\pi/2$); **cot and cosec are undefined where $\sin x=0$** ($x=m\pi$). Don't mix up these two sets. [slides 4-6, 8]
- **Undefined vs oscillatory:** $\tan(\pi/2)$ is undefined (it goes to $\infty$), but $\sin(\infty)$ is finite yet uncertain (oscillatory). Don't call $\sin(2/x)$ at $x=0$ "infinite". [slide 7]
- **You cannot invert a many-one function without restricting its domain.** Use the principal ranges: $\sin^{-1}\in[-\pi/2,\pi/2]$, $\cos^{-1}\in[0,\pi]$, $\tan^{-1}\in(-\pi/2,\pi/2)$. Don't swap the sin and cos ranges. [slides 9-14]
- **The range of $\tan^{-1}$ is open:** $\pm\pi/2$ are never reached; they are asymptotes. The handwritten slide 14 writes $[-\pi/2,\pi/2]$, but the printed slide 13 correctly gives $-\pi/2<y<\pi/2$. [slides 13-14]
- **$a^x$ passes through $(0,1)$, not $(0,a)$.** The printed slide 16 labels the y-intercept "a", while the teacher's own graphs (slides 15, 18, 19) mark 1. [slides 15-16, 18-19]
- **$\log_a x$ is defined only for $x>0$.** [slide 18]
- **Greatest integer of a negative number:** $[[-6.8]]=-7$ and $[[-2.1]]=-3$. It goes down, not toward zero. [slide 20]
- **$e^{-\ln x}$ is $1/x$, not $-x$**, because the minus sign goes inside the log as a reciprocal. [slide 21]
- **$y^2=4ax$ is not a function** of $x$ (it is one-many), even though it is a valid curve. [slide 25]
- **Parabola signs:** for $y^2=-4ax$ and $x^2=-4ay$, the focus, directrix and latus rectum all change sign. The printed tables on slides 26-28 have sign/axis slips that the teacher corrected (see section 15). [slides 26-28]
- **Ellipse orientation depends on which denominator is larger:** if $a>b$, the major axis is the x-axis; if $b>a$, it is the y-axis (and then use $b$ for foci and directrices). [slides 29-30]
- **Hyperbola axis:** the transverse axis is along the variable with the **positive** sign, not the one with the larger denominator. [slide 31]
- **Conic test:** look at the signs of the $x^2$ and $y^2$ coefficients $A$ and $C$, not at $D,E,F$. "$A$ or $C$ zero" means parabola. [slide 32]
- **$\operatorname{sinc}(0)=1$, not 0:** the zeros are at $\pm n\pi$ with $n\ne0$. [slides 34-35]
- **Direction of horizontal shifts is "opposite" to the sign:** $f(x-c)$ moves **right**, $f(x+c)$ moves **left**. [slide 38]
- **Direction of horizontal scaling is also "opposite":** $f(cx)$ with $c>1$ **compresses** (divide the x-values by $c$), while $f(x/c)$ **stretches**. [slide 40]
- **Don't confuse $|f(x)|$, $f(|x|)$ and $|y|=f(x)$:**
  - $|f(x)|$ flips the part **below the x-axis** up;
  - $f(|x|)$ **throws away the left half** and mirrors the right half;
  - $|y|=f(x)$ **throws away the lower half** and mirrors the upper half downward. [slides 43, 45, 46]
- **$|y|=f(x)$ has no points where $f(x)<0$.** [slide 46]
- **Taking $|\cdot|$ creates sharp corners at the roots,** where the graph is not differentiable (e.g. $|x^2-2x-3|$ at $x=-1,3$). [slide 44]
- **Order in composition matters:** $(f\circ g)(x)=f(g(x))$, so $g$ acts first. In general $f\circ g\ne g\circ f$ (e.g. $x^2-7$ vs $(x-7)^2$). [slides 51, 56]
- **The domain of $f\circ g$ is not just the domain of $g$:** you also need $g(x)\in D(f)$, e.g. $\sqrt{x+1}$ needs $x\ge-1$. [slides 51, 53]
- **For $f/g$, exclude the points where $g(x)=0$,** and use $D(f)\cap D(g)$ for every combination. [slide 50]

## 8. Shortcuts and tricks

- **Memorise the trig table:**

| Function | Domain | Range | Period | Parity |
|---|---|---|---|---|
| sin | $\mathbb{R}$ | $[-1,1]$ | $2\pi$ | odd |
| cos | $\mathbb{R}$ | $[-1,1]$ | $2\pi$ | even |
| tan | $\mathbb{R}-\{(2m+1)\pi/2\}$ | $\mathbb{R}$ | $\pi$ | odd |
| cot | $\mathbb{R}-\{m\pi\}$ | $\mathbb{R}$ | $\pi$ | odd |
| sec | $\mathbb{R}-\{(2m+1)\pi/2\}$ | $(-\infty,-1]\cup[1,\infty)$ | $2\pi$ | even |
| cosec | $\mathbb{R}-\{m\pi\}$ | $(-\infty,-1]\cup[1,\infty)$ | $2\pi$ | odd |

  Source: [slides 2-6, 8]. The range of tan and cot, the periods of sec and cosec, and the parity of sec and cosec are **(added)**.
- **Reciprocal graphs (sec over cos, cosec over sin):** draw the base curve first. The reciprocal touches it at $\pm1$, opens away from it, and has vertical asymptotes at the zeros of the base curve. [slides 4, 8]
- **Inverse function graph = mirror in $y=x$:** swap domain and range. This works for $\sin^{-1}$, $\cos^{-1}$, $\tan^{-1}$, and for $\log_a x$ from $a^x$. [slides 10, 12, 14, 18-19]
- **"$e$ and $\ln$ cancel":** $e^{\ln u}=u$. Pull any coefficient inside the log first: $e^{k\ln x}=x^k$ (so $e^{-\ln x}=x^{-1}$). [slide 21]
- **Symmetry MCQ trick:** substitute $y\to-y$, $x\to-x$ or $x\leftrightarrow y$, and see whether the equation is unchanged. This settles questions like $x^2+y^2=3axy$ in seconds. [slides 24, 54]
- **Quick conic identification (\*\*SN):** look only at the coefficients $A$ (of $x^2$) and $C$ (of $y^2$):
  - $A=C$ with $B=0$: circle;
  - same sign but unequal: ellipse;
  - one of them zero: parabola;
  - opposite signs: hyperbola. [slide 32]
- **Parabola orientation at a glance:** the variable to the first power gives the axis, and its sign gives the opening direction. LR length is always $4a$; $e=1$. [slides 25-28]
- **Eccentricity ladder:** circle $e=0$ < ellipse $e<1$ < parabola $e=1$ < hyperbola $e>1$. [slides 28-31]
- **Graph-building chain:** start from a known base graph, then apply one transformation at a time (shift, scale, reflect, $|x|$, $|f|$, $|y|$), as in $e^{-x}\to e^{-|x|}\to e^{-|x|}-1\to|e^{-|x|}-1|\to|y|=|e^{-|x|}-1|$. [slides 47-48]
- **For $|{\rm quadratic}|$:** factorise to find the roots, then flip the part between the roots (if it is below the axis). [slide 44]
- **Composition:** "replace $x$ by $g(x)$ inside $f(x)$". For the domain, apply the domain condition of the outer function to the inner function's output. [slide 53]

## 9. Exam guidance

- The slides mark two topics as **"\*\*SN"**: identifying a conic from its general equation [slide 32] and composite functions [slide 51]. (See section 15 for what "SN" probably means; treat these as must-revise.)
- **$\log_a x$ with $a>1$** is marked "**more important**" (the $\ln x$ case). [slide 17]
- **Question types seen in class and in the assignment:**
  - one-step evaluation (greatest integer, $e^{-\ln x}$, $f(g(-3))$);
  - symmetry and even/odd MCQs;
  - identifying a conic;
  - domain and range;
  - "which graph matches this function" and "which equation matches this graph" (including graphs with $|x|$, $|y|$);
  - composite functions;
  - and a geometry-plus-motion numerical question (the ant on a circle). [slides 20-22, 54-56, 58-77]
- The assignment questions are in GATE MCQ / numerical-answer style. Years are not given on the slides. [slides 58-77]
- **How to prepare (added):** be able to sketch every standard graph from memory (trig, inverse trig, $a^x$, $\log_a x$, logistic, sinc, the conics). Practise the transformation rules until you can apply them in order without errors. The graph-recognition MCQs depend on exactly this.

## 10. Teacher tips and study advice

- The pages contain no written study advice beyond the emphasis marks: "**more important**" on $\log_a x$ for $a>1$ [slide 17], "**\*\*SN**" on conic identification and composite functions [slides 32, 51], and "**HW**" on $|y|=|\sin x+\frac12|$ [slide 49].

## 11. Motivation

None in this lecture.

## 12. Student doubts and Q&A

None in this lecture.

## 13. Links to other topics and subjects

- **Builds on Lecture 1:** functions, domain and range, one-one vs many-one, greatest integer function. [slides 9, 12, 20]
- **Leads into Limits (and then continuity and differentiability):** the title promises "Limits Part-01", and Assignment Q1 is the first limit question. [slides 1, 58]
  - The "undefined" vs "oscillatory" values on slide 7 are exactly the two ways a limit fails to exist.
  - The logistic $f(\pm\infty)$ evaluations are limits at infinity. [slide 23]
  - $\operatorname{sinc}(0)=1$ is the standard limit $\lim_{x\to0}\frac{\sin x}{x}=1$. [slide 34]
  - The "not diff." corners of $|x^2-2x-3|$ are a preview of differentiability. [slide 44]
- **Integration / area:** Assignment Q19 asks for the graph of $F(x)=\int_{-5}^{x}f(y)\,dy$, i.e. reading an integral as accumulated area. [slide 76]
- **(added) Uses in EE subjects:**
  - **Signals & Systems:** sinc (the Fourier transform of a rectangular pulse), even/odd signals, time shifting $f(x-c)$, time scaling $f(cx)$ (a compression), time reversal $f(-x)$.
  - **Exponential growth/decay:** RC/RL transients ($e^{-t/\tau}$).
  - **sin, cos, tan:** AC phasors and power-factor angles.
  - **Logistic curve:** sigmoid-type responses.
  - **Conics:** field plots, e.g. equipotentials and the $xy=c^2$ hyperbolas in electromagnetics.
  - **Composite functions:** cascaded blocks in control-system block diagrams (the "machine diagram" on slide 52 is the same picture).

## 14. Assignments and next lecture

- **Homework (marked HW):** plot $|y|=\left|\sin x+\frac12\right|$. The teacher's sketch shows $|\sin x+\frac12|$ (red: big arches up to 1.5, small flipped humps up to 0.5) and its mirror image below the axis (green). [slide 49]

![Slide 49: HW sketch of |y| = |sin x + 1/2|: red curve |sin x + 1/2| above the axis, green mirror image below](slides/p49.jpg)

  - **(added)** Steps: $\sin x$, then shift up by $\frac12$ (range $[-\frac12,\frac32]$), then flip the parts below the axis with $|\cdot|$ (they become humps of height $\frac12$, with zeros at $\sin x=-\frac12$, i.e. $x=\frac{7\pi}{6},\frac{11\pi}{6},\dots$), then mirror the whole curve about the x-axis for $|y|$.
- **Assignment** [slides 57-77]. The answer key below is **(added)**; the slides give no answers.

| Q | Question (as on slide) | Answer **(added)** |
|---|---|---|
| 1 | $\lim_{x\to3}(x^2-10)$ [slide 58] | Polynomial, so substitute directly: $9-10=-1$ |
| 2 | Conic type of $9x^2+16y^2-18x+32y-71=0$. Options (1) Circle (2) Hyperbola (3) Ellipse (4) Parabola [slide 59] | $A=9$, $C=16$: same sign, unequal, so an **ellipse, option (3)**. Completing squares: $9(x-1)^2+16(y+1)^2=96$ |
| 3 | Identify the graph of $4x^2-25y^2-24x+250y-489=0$. Options (1) Circle (2) Hyperbola (3) Ellipse (4) Parabola [slide 60] | $A=4$, $C=-25$: opposite signs, so a **hyperbola, option (2)**. Completing squares: $4(x-3)^2-25(y-5)^2=-100$, i.e. $\frac{(y-5)^2}{4}-\frac{(x-3)^2}{25}=1$, centre $(3,5)$, opening up and down |
| 4 | $f(x)=3x+2$, $g(x)=x^2-1$; find $f(g(-3))$. Options (A) 26 (B) 29 (C) 45 (D) 35 [slide 61] | $g(-3)=8$, $f(8)=26$, so **(A)** |
| 5 | Domain and range of $f(x)=\frac1{x+3}$ [slide 62] | Domain $\mathbb{R}-\{-3\}$, range $\mathbb{R}-\{0\}$ |
| 6 | $g(t)$ with domain $[-4,0]$, range $[-3,0]$ (V-shape, min $-3$ at $t=-2$); domain and range of (A) $-g(t)$ (B) $g(t)+3$ [slide 63] | (A) domain $[-4,0]$, range $[0,3]$ (flipped: an inverted V with peak 3 at $t=-2$). (B) domain $[-4,0]$, range $[0,3]$ (shifted up: a V touching 0 at $t=-2$, reaching 3 at the ends) |
| 7 | Graph $y=|x^2-1|$ [slide 64] | Parabola $x^2-1$ with the part between $-1$ and $1$ flipped up: a "W" shape, zeros at $\pm1$, local max 1 at $x=0$, corners at $\pm1$ |
| 8 | Domain and range of $|\sin x|$ [slide 65] | Domain $\mathbb{R}$, range $[0,1]$ (period $\pi$) |
| 9 | $f(x)=\cos x$, $g(x)=3x^2$; show $g\circ f\ne f\circ g$ [slide 66] | $g\circ f=3\cos^2x$, $f\circ g=\cos(3x^2)$. At $x=0$: $3\ne1$ |
| 10 | $f(x)=x^2$, $g(x)=2x+1$; find $(f+g)(x)$ [slide 67] | $x^2+2x+1=(x+1)^2$ |
| 11 | $f(x)=\sqrt x$, $g(x)=x$ on the non-negative reals; find $(f/g)(x)$ [slide 68] | $\frac{\sqrt x}{x}=\frac1{\sqrt x}$ for $x>0$ ($x=0$ excluded since $g(0)=0$) |
| 12 | $g(x)=1-x$, $h(x)=\frac{x}{x-1}$; find $\frac{g(h(x))}{h(g(x))}$. Options (a) $\frac{h(x)}{g(x)}$ (b) $\frac{-1}{x}$ (c) $\frac{g(x)}{h(x)}$ (d) $\frac{x}{(1-x)^2}$ [slide 69] | $g(h)=\frac{-1}{x-1}$ and $h(g)=\frac{x-1}{x}$, so the ratio is $\frac{-x}{(x-1)^2}$. Also $\frac{h}{g}=\frac{x}{(x-1)(1-x)}=\frac{-x}{(x-1)^2}$, so **(a)** |
| 13 | Which function(s) describe the graph on the ranges shown? (A) $y=2x+4$, $-3\le x\le-1$ (B) $y=|x-1|$, $-1\le x\le2$ (C) "y = for $-1\le x\le2$" (blank) (D) $y=1$, $2\le x\le3$ [slide 70] | The graph joins $(-3,-2)$, $(-2,0)$, $(-1,2)$, $(0,1)$, $(1,0)$, $(2,1)$, $(3,1)$. Check: $2x+4$ gives $-2$ at $x=-3$ and $2$ at $x=-1$; $|x-1|$ gives $2,1,0,1$ at $x=-1,0,1,2$; $y=1$ on $[2,3]$. **(A), (B), (D)** are correct; (C) is incomplete on the slide |
| 14 | Write the function for the W-shaped graph [slide 71] | The graph passes through $(-3,1)$, $(-2,0)$, $(-1,-1)$, $(0,0)$, $(1,-1)$, $(2,0)$, $(3,1)$, so $y=\big||x|-1\big|-1$ |
| 15 | Ant on $(x-2)^2+y^2=4$ goes from $(4,0)$ counter-clockwise at 1.57 m/s; time to reach $(2,2)$ [slide 72] | Circle with centre $(2,0)$, $r=2$. $(4,0)\to(2,2)$ is a quarter circle, so arc $=\frac{2\pi r}{4}=\pi$ m. Time $=\pi/1.57=$ **2 s** |
| 16 | Equation of the thick line (up the +y axis; for $y<0$ the line through $(2,-1)$). Options (a) $x=y-|y|$ (b) $x=-(y-|y|)$ (c) $x=y+|y|$ (d) $x=-(y+|y|)$ [slide 73] | For $y\ge0$, $x=0$; for $y<0$, $x=-2y$ (passes $(2,-1)$). This is $x=-(y-|y|)$, so **(b)** |
| 17 | Graph $|x|+|y|=1+x$ [slide 74] | For $x\ge0$: $|y|=1$, two rays $y=\pm1$. For $x<0$: $|y|=1+2x$ (needs $x\ge-\frac12$), segments from $(-\frac12,0)$ to $(0,\pm1)$. The shape is an arrowhead opening to the right |
| 18 | Which graph is $f(x)=e^{-x}(x^2+x+1)$? [slide 75] | $f(0)=1$, $f>0$ always; $f'(x)=e^{-x}x(1-x)$, so it rises to a max at $x=1$ ($3/e\approx1.1$) then decays to 0. **(B)** |
| 19 | $f(x)$: $-2$ on the left, $+2$ on the right (odd-symmetric trapezoids on $[-5,5]$); graph of $F(x)=\int_{-5}^{x}f(y)\,dy$ [slide 76] | Area accumulates negatively to a minimum at $x=0$, then returns to 0 at $x=5$; smooth (integral of a continuous function). **(C)** |
| 20 | $f:\mathbb{N}^+\to\mathbb{N}^+$ with "$f(n)=$ if $n$ is even" (expression missing), $f(n)=f(n+5)$ if $n$ is odd; maximum size of the set of distinct values $R$ [slide 77] | In the standard version, $f(n)=f(n/2)$ for even $n$, and the answer is **2** (see section 15) |

- **Assignment figures** (embedded so the graph questions can be attempted from these notes):

![Slide 63: Assignment Q6, V-shaped g(t) on [-4,0] with minimum -3 at t=-2](slides/p63.jpg)

![Slide 70: Assignment Q13, piecewise-linear graph on [-3,3]](slides/p70.jpg)

![Slide 71: Assignment Q14, W-shaped graph](slides/p71.jpg)

![Slide 73: Assignment Q16, thick line: up the +y axis, and through (2,-1) for y<0](slides/p73.jpg)

![Slide 75: Assignment Q18, four candidate graphs for e^-x (x^2+x+1)](slides/p75.jpg)

![Slide 76: Assignment Q19, f(x) and four candidate graphs of F(x)](slides/p76.jpg)

- **Next lecture:** not stated on the slides. The title ("…and Limits Part-01") and Assignment Q1 suggest Limits continue next. [slides 1, 58]

## 15. Unclear or possibly mistranscribed parts

- **Title vs content:** the cover says "Limits Part-01" [slide 1], but no limit theory appears in the slides; the only limit item is Assignment Q1 [slide 58]. The limits teaching may have been delivered separately or will follow next class.
- **"\*\*SN"** written next to the conic-identification heading [slide 32] and composite functions [slide 51]. Most likely "Short Note" / "Special Note", i.e. "put this in your short notes / very important".
- **Slide 14:** the handwritten range of $\tan^{-1}x$ is $[-\frac\pi2,\frac\pi2]$ with closed brackets. The correct range is the open interval $(-\frac\pi2,\frac\pi2)$, as printed on slide 13.
- **Slide 16:** the printed graphs label the y-intercept of $y=a^x$ as "a". It should be 1, since $a^0=1$.
- **Slide 26:** the teacher overwrote the printed focus "(a,0)" with "(−a,0)", the directrix with "x = +a", and the latus rectum with "x = −a". The handwritten corrections are the right values.
- **Slide 27:** labelled "(ii)" again; it is really case (iii), $x^2=4ay$. The printed "Axis: y-axis or $y=0$" should read "$x=0$".
- **Slide 28:** the printed table gives "Eqn. of Latus Rectum: $y=a$". For $x^2=-4ay$ it should be $y=-a$, which the teacher wrote on the figure. The figure label "y² = −4ay" should read "x² = −4ay".
- **Slide 29:** the printed figure places the labels $F_1$, $F_2$ at the directrix positions $x=\pm a/e$. The teacher's handwritten foci are $(\pm ae,0)$, which is correct.
- **Slide 30:** both directrices are printed as "$y=b/e$"; the lower one should be $y=-b/e$. The slide does not give $e$ for the $b>a$ case; $e=\sqrt{1-a^2/b^2}$ is added in these notes.
- **Slide 31:** the handwritten "same as ellipse" arrows point at the focus $(-ae,0)$ and the directrix $x=-a/e$. Best reading: the foci and directrices have the same form as for the ellipse.
- **Slide 33:** numbering starts at "(ii)". Item (i), probably the general hyperbola's asymptotes $y=\pm\frac bax$, is not on the page.
- **Slide 34:** both forms are printed as "unnormallized". In standard usage $\frac{\sin x}{x}$ is un-normalised and $\frac{\sin\pi x}{\pi x}$ is **normalised** (zeros at integers). The teacher also made a small green mark on the "c" of the second "sinc".
- **Slide 34 (handwritten):** "$\operatorname{sinc}(x)=0\ \forall\ x$ s.t. $\sin x=0$, i.e. $x=m\pi\ \forall m\in\mathbb{Z}$" should exclude $m=0$, since $\operatorname{sinc}(0)=1$, as the same slide states.
- **Slide 46:** in the sketch of $|y|=\sin x$, short line segments are drawn along the x-axis where $\sin x<0$. Strictly there are no points there (except the zeros), so read the segments as "no graph here".
- **Slide 45 (handwritten):** "$f(-|x|)\to f(-x)$: flip about y-axis $\to f(-|x|)$ use transformation below". Best reading: first form $f(-x)$, then apply the $f(|x|)$ rule (drop the left half and mirror the right half) to that function.
- **Slide 70, option (C):** printed as "y = for $-1\le x\le2$". The expression is missing; it was probably another formula for the same piece.
- **Slide 77, Q20:** "f(n) = if n is even" is missing its expression. In the well-known version of this question it is $f(n)=f(n/2)$ for even $n$, and the answer is 2.
- **Slide 7:** "f(o) = sin(∞)" means $f(0)$.
- **Slide 24:** the third test is printed as "y → x: fₙ remains same → symmetrical about y = x". It means **interchange** $x$ and $y$ (replace $y$ by $x$ and $x$ by $y$), which is how the teacher used it on slide 54 ("exchange x & y").
- **Slide 25:** the figure has extra blue dashed lines from the focus to points on the curve and an orange dashed vertical line to the right of the latus rectum, which cuts the parabola twice. Best reading: the orange line illustrates "one-many" (one $x$, two $y$ values); the blue lines are construction lines from the printed figure.
- **Slide 76 (Assignment Q19):** the four option graphs have their vertical axes labelled "f(x)", but they are candidate graphs of $F(x)$.
- **Slides 50, 52 (printed typos):** "multiplies" should be "multiplied"; "g(x) lie sin the domain" should be "g(x) lies in the domain".

## 16. Class admin and logistics

None in this lecture.

## Audit log

- I checked all 77 pages against the draft. Every formula and worked answer (slides 2-56) matches the slides, and every added assignment answer (Q1-Q20) was re-derived and is correct. No errors needed fixing, and nothing was out of place.
- Added: the teacher's "(0,0)" centre mark and vertex dots on the hyperbola figure [slide 31].
- Added: the right angle the teacher marked between the axes for $xy=c^2$ [slide 33].
- Added: on $e^x$ the left part is drawn in a different colour to show the part that gets removed for $f(|x|)$ [slide 45].
- Embedded slide images that were missing: p48 (final $|y|=|e^{-|x|}-1|$) in 2.10; p49 (the HW sketch) in section 14; and the assignment figures p63, p70, p71, p73, p75, p76 in section 14.
- Added **(added)** construction steps for the HW $|y|=|\sin x+\frac12|$ [slide 49].
- Assignment Q2 and Q3: added the printed option lists and the option numbers of the answers (ellipse = (3), hyperbola = (2)). Q3 also gets **(added)** completing squares: $\frac{(y-5)^2}{4}-\frac{(x-3)^2}{25}=1$ [slides 59-60].
- Assignment Q13: added the missing graph points $(-2,0)$, $(0,1)$ and a point-by-point check of options (A), (B), (D) [slide 70].
- Section 15 additions:
  - "y → x" on slide 24 means interchange $x$ and $y$ [slide 24];
  - the orange and blue construction lines on the parabola figure [slide 25];
  - the Q19 option axes are labelled f(x) instead of F(x) [slide 76];
  - printed typos [slides 50, 52].
