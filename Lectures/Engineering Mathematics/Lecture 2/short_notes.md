# Engineering Mathematics - Lecture 2 : Standard function graphs (trig, inverse trig, exponential, log), conic sections, graph transformations and composite functions - Short notes

> PDF-only lecture: every source is a slide/page number. Items marked **(added)** are not on the slides.

## Key concepts

- **Odd/even trig:** sin, tan, cot, cosec are odd; cos, sec are even. [slides 2-6, 8]
- **Undefined vs oscillatory:** $\tan(\pi/2)\to\infty$ is undefined; $\sin(2/x)$ at $x=0$ is $\sin(\infty)$: finite (in $[-1,1]$) but uncertain. [slide 7]
- **Inverse trig needs a restricted domain:** a many-one function (fails the horizontal line test) has no inverse until you restrict it to an interval where it is monotonic, hence one-one. [slides 9, 12-13]
- **Inverse graph = mirror image in $y=x$:** domain and range swap ($\sin^{-1}$, $\cos^{-1}$, $\tan^{-1}$, $\log_a x$ from $a^x$). [slides 10, 12, 14, 17-19]
- **$a^x$:** growth if $a>1$ (e.g. $e^x$), decay if $0<a<1$ (e.g. $e^{-x}=(1/e)^x$); always through $(0,1)$, x-axis is the asymptote. [slides 15-16]
- **$\log_a x$ ($a>1$, "more important"):** increasing, through $(1,0)$, domain $(0,\infty)$, range $\mathbb{R}$. [slides 17-18]
- **Logistic $\frac{1}{1+e^{-x}}$:** S-curve rising from 0 ($x\to-\infty$) to 1 ($x\to\infty$). [slide 23]
- **Symmetry tests:** $y\to-y$ unchanged: about the x-axis; $x\to-x$ unchanged: about the y-axis; $x\leftrightarrow y$ unchanged: about $y=x$. [slide 24]
- **Parabola:** the variable to the first power gives the axis; the sign gives the opening direction. $y^2=4ax$ is one-many, so it is **not a function**. [slides 25-28]
- **Sinc:** $\frac{\sin x}{x}$ is even, equals 1 at $x=0$, zero at $x=\pm n\pi$ ($n\ne0$). [slides 34-35]
- **Composite:** $(f\circ g)(x)=f(g(x))$. The output of $g$ is the input of $f$: "replace $x$ by $g(x)$ inside $f(x)$". [slides 51-53]

## Formula sheet

**Trig table** [slides 2-6, 8] (tan/cot range, sec/cosec period and parity are **(added)**)

| Fn | Domain | Range | Period | Parity |
|---|---|---|---|---|
| sin | $\mathbb{R}$ | $[-1,1]$ | $2\pi$ | odd |
| cos | $\mathbb{R}$ | $[-1,1]$ | $2\pi$ | even |
| tan | $\mathbb{R}-\{(2m+1)\frac\pi2\}$ | $\mathbb{R}$ | $\pi$ | odd |
| cot | $\mathbb{R}-\{m\pi\}$ | $\mathbb{R}$ | $\pi$ | odd |
| sec | $\mathbb{R}-\{(2m+1)\frac\pi2\}$ | $(-\infty,-1]\cup[1,\infty)$ | $2\pi$ | even |
| cosec | $\mathbb{R}-\{m\pi\}$ | $(-\infty,-1]\cup[1,\infty)$ | $2\pi$ | odd |

- $\sin x=0\iff x=m\pi$; $\cos x=0\iff x=(2m+1)\frac\pi2$, $m\in\mathbb{Z}$. [slides 2-3]
- **Inverse trig (principal branches):** $\sin^{-1}:[-1,1]\to[-\frac\pi2,\frac\pi2]$; $\cos^{-1}:[-1,1]\to[0,\pi]$; $\tan^{-1}:\mathbb{R}\to(-\frac\pi2,\frac\pi2)$ (asymptotes $y=\pm\frac\pi2$). [slides 9-14]
- $y=\log_a x$: domain $(0,\infty)$, range $\mathbb{R}$, for $a>0,\ a\ne1$; $\ln x=\log_e x$. [slides 17-19]
- $-\ln x=\ln\frac1x$, $e^{\ln u}=u$ ($u>0$). [slide 21]
- Logistic: $f(-\infty)=0$, $f(\infty)=1$; **(added)** $f(0)=\frac12$. [slide 23]
- Even: $f(-x)=f(x)$; odd: $f(-x)=-f(x)$, for every $x$ in the domain. [slide 24]

**Parabolas** ($e=1$, latus rectum length $4a$) [slides 25-28]

| Curve | Opens | Focus | Directrix | LR |
|---|---|---|---|---|
| $y^2=4ax$ | right | $(a,0)$ | $x=-a$ | $x=a$ |
| $y^2=-4ax$ | left | $(-a,0)$ | $x=a$ | $x=-a$ |
| $x^2=4ay$ | up | $(0,a)$ | $y=-a$ | $y=a$ |
| $x^2=-4ay$ | down | $(0,-a)$ | $y=a$ | $y=-a$ |

![Slide 25: parabola y^2=4ax with vertex, focus (a,0), directrix x=-a, latus rectum x=a of length 4a](slides/p25.jpg)

- **Ellipse** $\frac{x^2}{a^2}+\frac{y^2}{b^2}=1$, $a>b$: $e=\sqrt{1-\frac{b^2}{a^2}}<1$, major axis on x (length $2a$), foci $(\pm ae,0)$, directrices $x=\pm\frac ae$. If $b>a$: major axis on y, foci $(0,\pm be)$, directrices $y=\pm\frac be$, **(added)** $e=\sqrt{1-\frac{a^2}{b^2}}$. [slides 29-30]
- **Circle:** $a=b\Rightarrow e=0$, $x^2+y^2=a^2$. [slide 30]
- **Hyperbola** $\frac{x^2}{a^2}-\frac{y^2}{b^2}=1$: $e=\sqrt{1+\frac{b^2}{a^2}}>1$, vertices $(\pm a,0)$, foci $(\pm ae,0)$, directrices $x=\pm\frac ae$; **(added)** asymptotes $y=\pm\frac bax$. $\frac{y^2}{b^2}-\frac{x^2}{a^2}=1$ opens up/down. [slide 31]

![Slide 31: hyperbola x^2/a^2 - y^2/b^2 = 1 with vertices (+-a,0), foci (+-ae,0), directrices and asymptotes; sketch of the conjugate y^2/b^2 - x^2/a^2 = 1](slides/p31.jpg)

- **Rectangular hyperbola:** $x^2-y^2=a^2$, asymptotes $y=\pm x$ (perpendicular); $xy=c^2$, asymptotes are the axes, through $(c,c)$, $(-c,-c)$. [slide 33]
- **Conic test (\*\*SN)** for $Ax^2+Bxy+Cy^2+Dx+Ey+F=0$: $A=C$, $B=0$, same sign: circle; $A\ne C$, same sign: ellipse; $A$ or $C=0$: parabola; $A$, $C$ opposite signs: hyperbola. [slide 32]
- **Sinc:** $\frac{\sin x}{x}$ (or $\frac{\sin\pi x}{\pi x}$), $\operatorname{sinc}0=1$. [slide 34]

**Transformations** ($c>0$; for scaling $c>1$) [slides 36-46]
- $f(x)\pm c$: up/down by $c$. $f(x-c)$: **right**; $f(x+c)$: **left**. [slides 36, 38]
- $cf(x)$: vertical stretch; $\frac1cf(x)$: vertical compression; $f(cx)$: horizontal **compression**; $f(x/c)$: horizontal **stretch**. [slide 40]
- $-f(x)$: reflect in the x-axis; $f(-x)$: reflect in the y-axis. [slide 40]
- $|f(x)|$: flip the part below the x-axis up. [slide 43]
- $f(|x|)$: drop $x<0$, mirror the right half in the y-axis (always even). [slide 45]
- $|y|=f(x)$: drop $y<0$, mirror the upper half in the x-axis. [slide 46]

![Slide 44: |x^2-2x-3|: the part of the parabola between roots -1 and 3 flipped above the axis; corners at the roots are 'not diff.'](slides/p44.jpg)

![Slide 47: four-step construction e^-x, e^-|x|, e^-|x| - 1, |e^-|x| - 1|](slides/p47.jpg)

**Algebra of functions** [slides 50-52]
- $(f\pm g)(x)=f(x)\pm g(x)$, $(fg)(x)=f(x)g(x)$ on $D(f)\cap D(g)$; $(f/g)(x)=\frac{f(x)}{g(x)}$ with $g(x)\ne0$.
- $(f\circ g)(x)=f(g(x))$, needs $x\in D(g)$ and $g(x)\in D(f)$.

## Traps to remember

- Period of **tan and cot is $\pi$**, not $2\pi$. [slides 5-6]
- sec, tan undefined at $\cos x=0$ ($(2m+1)\frac\pi2$); cot, cosec undefined at $\sin x=0$ ($m\pi$). [slides 4-6, 8]
- Don't swap principal ranges: $\sin^{-1}\in[-\frac\pi2,\frac\pi2]$, $\cos^{-1}\in[0,\pi]$. The $\tan^{-1}$ range is **open**; slide 14 writes closed brackets by mistake. [slides 9-14]
- $a^x$ passes through $(0,1)$, not $(0,a)$ (slide 16 mislabels it). [slides 15-16]
- $[[-6.8]]=-7$, not $-6$: the greatest integer goes down for negatives. [slide 20]
- $e^{-\ln x}=\frac1x$, not $-x$. [slide 21]
- Hyperbola axis = the variable with the **positive** sign. Ellipse major axis = the larger denominator. [slides 29-31]
- $\operatorname{sinc}(0)=1$, not 0. [slides 34-35]
- Horizontal shift and scaling act "opposite" to how they look: $f(x-c)$ moves right; $f(cx)$ compresses. [slides 38, 40]
- Don't mix up $|f(x)|$, $f(|x|)$ and $|y|=f(x)$; $|y|=f(x)$ has no points where $f(x)<0$. [slides 43, 45, 46]
- $|\cdot|$ makes sharp corners at the roots, which are **not differentiable** (e.g. $|x^2-2x-3|$ at $-1,3$). [slide 44]
- $f\circ g\ne g\circ f$ in general ($x^2-7$ vs $(x-7)^2$); the domain of $f\circ g$ also needs $g(x)\in D(f)$. [slides 51, 53, 56]

## Exam pointers

- **\*\*SN topics:** conic identification [slide 32] and composite functions [slide 51]. Also "more important": $\log_a x$, $a>1$. [slide 17]
- **Conic MCQ:** look only at the signs of $A$ and $C$ (e.g. $9x^2+16y^2\dots$: ellipse; $4x^2-25y^2\dots$: hyperbola). [slides 32, 59-60]
- **Symmetry MCQ:** substitute $y\to-y$, $x\to-x$, $x\leftrightarrow y$ and check if the equation is unchanged. [slides 24, 54]
- **Graph-matching MCQs:** start from a base graph and apply one transformation at a time, e.g. $e^{-x}\to e^{-|x|}\to e^{-|x|}-1\to|e^{-|x|}-1|\to|y|=|e^{-|x|}-1|$. [slides 47-48]
- **One-step evaluations:** greatest integer, $e^{-\ln x}$, $f(g(-3))$, a linear function from two points ($y=mx+c$). [slides 20-22, 61]
- **HW:** plot $|y|=|\sin x+\frac12|$. [slide 49]

## Quick self-test

1. The curve $x^2+y^2=3axy$ is symmetric about? **Answer:** the line $y=x$ (swapping $x$ and $y$ leaves it unchanged). [slide 54]
2. $e^{-\ln x}$ for $x>0$ = ? **Answer:** $x^{-1}$, since $e^{\ln(1/x)}=\frac1x$. [slide 21]
3. A linear $f$ has $f(-2)=29$ and $f(3)=39$. Find $f(5)$. **Answer:** $m=2$, $c=33$, so $f(5)=43$. [slide 22]
4. $f(x)=\sqrt x$, $g(x)=x+1$: find $f\circ g$ and its domain. **Answer:** $\sqrt{x+1}$, $x\ge-1$. [slide 53]
5. Is $e^x$ even, odd or neither? Range of $\tan^{-1}x$? **Answer:** neither ($e^{-x}\ne\pm e^x$); $(-\frac\pi2,\frac\pi2)$, open. [slides 13, 55]
