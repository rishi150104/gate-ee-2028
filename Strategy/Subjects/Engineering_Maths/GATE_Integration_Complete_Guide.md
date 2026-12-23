# GATE Integration: Complete Guide

**The idea is easy.** An integral adds up thin strips. To find it you run differentiation backwards, then put in the two limits. You can learn that in an evening.

**The marks need five skills, not one.** In a GATE integral you must (1) know exactly when each rule is allowed, (2) recognise the type in a few seconds, (3) choose the method that is shortest for *this* integral, (4) change the integrand until a rule fits, and (5) carry the working to the end without a slip, then check it. Changing the integrand (Part 4) is one skill out of the five. A student who only learns the tricks still loses marks to a wrong limit, a dropped $\frac12$, or an integral that never existed. So this guide gives the same space to all five.

Every GATE question on single-variable integration that was found in the EE, EC, IN, CE and CH papers (2007-2026) is listed and answered in Part 11: 195 questions (EE 56, EC 41, IN 41, CE 35, CH 22). Every calculated answer was checked with sympy and, separately, by numerical integration; theory statements were reasoned and tested with counter-examples. 94 of the 195 answers were also compared with the official key printed in the paper (marked ✓ in Part 11). "(reconstructed)" means part of the printed question could not be read.

**What is not here:** double and triple integrals, change of order, line, surface and volume integrals with the vector theorems (these are the next topic), numerical integration (trapezoidal, Simpson), contour integration, and the evaluation of Laplace and Fourier transforms. The ME papers have not been searched yet, and CS papers aren't in the repo.

## How to use it

| Day | Do |
|---|---|
| 1 | Part 1 (the idea) and Part 2 (the toolkit). Learn the table in 2.1 by heart. |
| 2 | Part 3 (choosing the method) and Moves 1 to 7 |
| 3 | Moves 8 to 13, then types 5.1 to 5.4 |
| 4 | Types 5.5 to 5.10 |
| 5 | Types 5.11 to 5.17 and Part 6 (no slips) |
| 6 | Part 7 (integrals inside EE subjects), Parts 8 and 9 |
| 7 | Part 12: the 25 practice questions, timed. Then the 100-question set in `GATE_Practice_Problems_for_Integration.md`. |
| Before the exam | Part 10 (one page) and Part 11 (cover the answers and say the key step) |

**Cover each solution and try for 2 minutes first.** Before you write anything, say in one sentence which type it is and which method you will use.

## Contents

- **0.** Find your question in 10 seconds
- **1.** The basics: what an integral is
- **2.** The toolkit (reference)
- **3.** Which method? Decide before you write
- **4.** The 13 moves: change the integrand until a rule fits
- **5.** The question types (17 types, each with solved GATE questions)
- **6.** Carrying it through without slips
- **7.** Integration inside EE subjects
- **8.** Stuck? What to do next
- **9.** Traps and exam tactics, and the calculator check
- **10.** One-page revision sheet
- **11.** Every GATE question, with its section
- **12.** Practice: 25 questions with answers

---

# 0. Find your question in 10 seconds

Look at the **limits first**, then at the integrand.

| You see | The obvious method stalls because | Do this | Go to |
|---|---|---|---|
| a function inside a function, and its derivative beside it | you did not notice the derivative | name the inside $u$; change the limits | 5.1, Move 3 |
| a product of two different kinds ($x e^x$, $x\sin x$, $x^2\ln x$) | no substitution removes both | by parts; $u$ by ILATE | 5.2 |
| $\ln x$, $\tan^{-1}x$, $\sin^{-1}x$ alone | no standard formula | by parts with a hidden 1 | 5.2, Move 9 |
| $e^{ax}\sin bx$ | by parts never ends | by parts twice, then solve for the integral | Move 9 |
| a polynomial over a polynomial | no rule for a quotient | divide if top-heavy, then partial fractions or complete the square | 5.3, Moves 2, 4, 8 |
| $\sin^m x\cos^n x$ | powers | odd power: peel one off. Both even: half-angle. $0$ to $\frac\pi2$: Wallis | 5.4 |
| limits $-a$ to $a$ | long working | odd part gives 0, even part doubles | 5.5 |
| limits $0$ to $a$ and a messy fraction such as $\dfrac{f(x)}{f(x)+f(a-x)}$ | no antiderivative exists | replace $x$ by $a-x$ and add | 5.6 |
| $\lvert\ \rvert$, $[x]$, $\max$, a function given in pieces | one formula does not cover the range | cut the range where the formula changes | 5.7 |
| a periodic function over many periods | long range | one period, times the number of periods | 5.8 |
| a limit $\infty$ with $e^{-ax}$ or $e^{-x^2}$ | it is not an ordinary integral | Gamma or Gaussian table; rescale | 5.9, Move 12 |
| "converges", "diverges", "is finite", "does not exist" | you tried to compute it | $p$-test at the bad point | 5.10 |
| the integrand blows up **inside** the range ($\frac1{x^2}$ on $[-1,1]$) | the formula gives a wrong number | stop: split at the bad point and test each piece | 5.10 |
| $\dfrac{d}{dx}\int_{a(x)}^{b(x)}$, or an integral with $x$ in a limit | you tried to integrate first | Leibniz rule: do not integrate | 5.11 |
| $\lim_{n\to\infty}$ of a sum with $\frac1n$ | you summed the series | turn it into $\int_0^1$ | 5.12 |
| "area bounded by", "area enclosed" | which curve is on top? | sketch, find crossings, top minus bottom | 5.13 |
| "length of the curve" | the root looks hard | $\sqrt{1+y'^2}$ usually becomes a perfect square | 5.14 |
| "revolved about", "volume generated" | disc or shell? which axis? | disc $\pi\int y^2dx$ about the $x$-axis | 5.15 |
| "mean value", "average", "RMS" of a function | forgetting to divide | $\frac1{b-a}\int$; RMS: square first, root last | 5.16, 7.1 |
| "which statement is true", $f$ not given, a bound | no formula to integrate | test with $f=1$, $f=x$; compare areas | 5.17 |
| a waveform picture: average, RMS, power | drawing an integral | areas of triangles and rectangles | 7.1 |
| energy of a signal, $\int\lvert x(t)\rvert^2dt$ | | square, then integrate piece by piece | 7.2 |
| $a_n$, $b_n$, "Fourier coefficient", $\int\sin mx\sin nx$ | long by-parts | symmetry and orthogonality first | 7.3 |
| $x(t)*h(t)$, "convolution" | the limits | flip, slide, find the overlap | 7.4 |
| a density $f(x)$: find $k$, a probability, a mean | | total area is 1; $E[X]=\int xf$ | 7.5 |
| $\delta(t-a)$ inside an integral | | pick the value at $t=a$, if $a$ is inside the limits | 7.6 |

---

# 1. The basics: what an integral is

Read this part slowly once. Everything later stands on these six ideas.

## 1.1 One symbol, two meanings

**Meaning 1: undoing a derivative.** $\int f(x)\thinspace dx$ asks: *which function has $f$ as its derivative?*
The derivative of $x^2$ is $2x$. So $\int 2x\thinspace dx=x^2+C$.
This is called the **indefinite integral** or **antiderivative**. The answer is a *function*.

**Meaning 2: adding up thin strips.** $\int_a^b f(x)\thinspace dx$ is the **area between the curve and the $x$-axis**, from $x=a$ to $x=b$.
Cut the region into thin vertical strips. Each strip has height $f(x)$ and width $dx$, so its area is $f(x)\thinspace dx$. The sign $\int$ is a long S, for "sum".
This is called the **definite integral**. The answer is a *number*.

*Picture:* $f$ is the speed of a car. The area under the speed graph from 2 pm to 5 pm is the distance covered in those three hours.

## 1.2 The bridge between them (the fundamental theorem)

> If $F'(x)=f(x)$, then $\displaystyle\int_a^b f(x)\thinspace dx=F(b)-F(a)$.

So to find an area you don't add strips. You **find an antiderivative and subtract: top value minus bottom value.**

$\displaystyle\int_1^3 2x\thinspace dx=\Big[x^2\Big]_1^3=9-1=8$.

The other half of the same theorem: **the derivative of an area function is the height.**

> $\dfrac{d}{dx}\displaystyle\int_a^x f(t)\thinspace dt=f(x)$.

*Why:* move the right edge a tiny step $dx$. The area grows by one strip, $f(x)\thinspace dx$. Growth per step is $f(x)$.

## 1.3 Area can be negative

The integral counts area **below** the axis as **negative**.

$\displaystyle\int_0^{2\pi}\sin x\thinspace dx=0$: the hump above the axis ($+2$) and the hump below ($-2$) cancel.

| The question says | It wants | For $\sin x$ on $[0,2\pi]$ |
|---|---|---|
| "the value of the integral" | signed total | 0 |
| "the area bounded by the curve and the $x$-axis" | every piece counted positive: $\int\lvert f\rvert\thinspace dx$ | 4 |

GATE puts both numbers in the options.

## 1.4 The $+C$

$x^2$, $x^2+5$ and $x^2-100$ all have derivative $2x$. So an indefinite integral always carries $+C$.

Two consequences:
- **Two answers that look different can both be right.** $\int\sin x\cos x\thinspace dx$ is $\frac12\sin^2x+C$, and also $-\frac12\cos^2x+C$, and also $-\frac14\cos2x+C$. They differ only by constants. To compare options, **differentiate them**; don't try to match shapes.
- In a definite integral the $C$ cancels in $F(b)-F(a)$. Never write it there.

## 1.5 What is always allowed, and what never is

| Rule | In symbols |
|---|---|
| Constants come out | $\int kf=k\int f$ |
| Sums split | $\int(f+g)=\int f+\int g$ |
| Swap the limits, change the sign | $\int_a^b f=-\int_b^a f$ |
| Same limits give zero | $\int_a^a f=0$ |
| Break the interval anywhere | $\int_a^b f=\int_a^c f+\int_c^b f$ |
| The letter doesn't matter | $\int_a^b f(x)\thinspace dx=\int_a^b f(t)\thinspace dt$ |

**Never allowed:** $\int f\cdot g=\int f\cdot\int g$. **Wrong.** There is no product rule and no quotient rule for integrals. That is the whole reason this topic needs methods. Differentiation is a machine; integration is a search.

## 1.6 When does the answer exist?

- $f$ continuous on a closed, finite interval $[a,b]$: the integral always exists. No worry.
- A limit is $\infty$, **or** $f$ blows up somewhere in $[a,b]$ (like $\frac1x$ at 0): this is an **improper integral**. It may be a finite number (*converges*) or not (*diverges*). You must check before you compute. See 5.9 and 5.10.

> **Look inside the interval before you integrate.** $\displaystyle\int_{-1}^1\frac{dx}{x^2}$ looks harmless. Blind working gives $\left[-\frac1x\right]_{-1}^1=-2$. A negative area for a positive function! The function is infinite at 0, and the integral diverges. (**GATE, CE 2023.**)

---

# 2. The toolkit (reference)

No examples here. Come back to this part when a later section names a formula.

## 2.1 Standard antiderivatives ($+C$ everywhere)

| $f(x)$ | $\int f\thinspace dx$ | | $f(x)$ | $\int f\thinspace dx$ |
|---|---|---|---|---|
| $x^n$ ($n\ne-1$) | $\dfrac{x^{n+1}}{n+1}$ | | $\dfrac1x$ | $\ln\lvert x\rvert$ |
| $e^{ax}$ | $\dfrac{e^{ax}}a$ | | $a^x$ | $\dfrac{a^x}{\ln a}$ |
| $\sin ax$ | $-\dfrac{\cos ax}a$ | | $\cos ax$ | $\dfrac{\sin ax}a$ |
| $\tan x$ | $\ln\lvert\sec x\rvert$ | | $\cot x$ | $\ln\lvert\sin x\rvert$ |
| $\sec x$ | $\ln\lvert\sec x+\tan x\rvert$ | | $\operatorname{cosec}x$ | $\ln\left\lvert\tan\frac x2\right\rvert$ |
| $\sec^2x$ | $\tan x$ | | $\operatorname{cosec}^2x$ | $-\cot x$ |
| $\sec x\tan x$ | $\sec x$ | | $\ln x$ | $x\ln x-x$ |
| $\dfrac1{x^2+a^2}$ | $\dfrac1a\tan^{-1}\dfrac xa$ | | $\dfrac1{\sqrt{a^2-x^2}}$ | $\sin^{-1}\dfrac xa$ |
| $\dfrac1{x^2-a^2}$ | $\dfrac1{2a}\ln\left\lvert\dfrac{x-a}{x+a}\right\rvert$ | | $\dfrac1{\sqrt{x^2\pm a^2}}$ | $\ln\left\lvert x+\sqrt{x^2\pm a^2}\right\rvert$ |
| $\sqrt{a^2-x^2}$ | $\dfrac x2\sqrt{a^2-x^2}+\dfrac{a^2}2\sin^{-1}\dfrac xa$ | | $\sinh x$, $\cosh x$ | $\cosh x$, $\sinh x$ |

**Three shapes that give the answer at sight**

| Shape | Answer | Why |
|---|---|---|
| $\dfrac{f'(x)}{f(x)}$ | $\ln\lvert f(x)\rvert$ | the top is the derivative of the bottom |
| $f(x)^n\thinspace f'(x)$ | $\dfrac{f(x)^{n+1}}{n+1}$ | chain rule backwards |
| $e^x\big(f(x)+f'(x)\big)$ | $e^xf(x)$ | product rule backwards |

**The linear rule.** If $\int f(x)\thinspace dx=F(x)$, then $\int f(ax+b)\thinspace dx=\dfrac1aF(ax+b)$. **Divide by the coefficient of $x$.** It works only when the inside is a straight line $ax+b$.

**Two by-parts results worth remembering**

$$\int e^{ax}\sin bx\thinspace dx=\frac{e^{ax}}{a^2+b^2}(a\sin bx-b\cos bx),\qquad \int e^{ax}\cos bx\thinspace dx=\frac{e^{ax}}{a^2+b^2}(a\cos bx+b\sin bx)$$

## 2.2 Properties of definite integrals

| # | Property | Use it when |
|---|---|---|
| P1 | $\int_a^b f(x)\thinspace dx=\int_a^b f(a+b-x)\thinspace dx$ (King's rule) | the integrand looks hopeless but the limits are "nice" ($0$ to $\frac\pi2$, $0$ to $\pi$, $0$ to $a$) |
| P2 | $\int_0^a f(x)\thinspace dx=\int_0^a f(a-x)\thinspace dx$ | the same rule with $a=0$ at the bottom |
| P3 | $\int_{-a}^a f=2\int_0^a f$ if $f$ is **even**, i.e. $f(-x)=f(x)$ | limits are $-a$ to $a$ |
| P4 | $\int_{-a}^a f=0$ if $f$ is **odd**, i.e. $f(-x)=-f(x)$ | limits are $-a$ to $a$ |
| P5 | $\int_0^{2a}f=2\int_0^af$ if $f(2a-x)=f(x)$; and $=0$ if $f(2a-x)=-f(x)$ | $\sin$ and $\cos$ powers on $[0,\pi]$ or $[0,2\pi]$ |
| P6 | $\int_0^{nT}f=n\int_0^Tf$, and $\int_a^{a+T}f=\int_0^Tf$, if $f$ has period $T$ | many periods, or a shifted start |
| P7 | If $m\le f(x)\le M$ on $[a,b]$ then $m(b-a)\le\int_a^bf\le M(b-a)$ | "the integral lies between" |
| P8 | $\left\lvert\int_a^bf\right\rvert\le\int_a^b\lvert f\rvert$ | estimates |

**Even and odd, quickly.** Even: $x^2$, $x^4$, $\cos x$, $\lvert x\rvert$, $e^{-x^2}$, constants. Odd: $x$, $x^3$, $\sin x$, $\tan x$.
even × even = even. odd × odd = even. **even × odd = odd.** A sum of an even and an odd function is neither: split it and treat the two parts separately.

## 2.3 Powers of sine and cosine from $0$ to $\frac\pi2$ (Wallis)

$$\int_0^{\pi/2}\sin^nx\thinspace dx=\int_0^{\pi/2}\cos^nx\thinspace dx=\frac{(n-1)(n-3)\cdots}{n(n-2)\cdots}\times\Big(\frac\pi2\text{ only if }n\text{ is even}\Big)$$

Go down in steps of 2 until you reach 1 or 2.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| value | 1 | $\frac\pi4$ | $\frac23$ | $\frac{3\pi}{16}$ | $\frac8{15}$ | $\frac{5\pi}{32}$ |

**Mixed powers:**

$$\int_0^{\pi/2}\sin^mx\cos^nx\thinspace dx=\frac{[(m-1)(m-3)\cdots]\thinspace[(n-1)(n-3)\cdots]}{(m+n)(m+n-2)\cdots}\times\Big(\frac\pi2\text{ only if }m\text{ and }n\text{ are both even}\Big)$$

**Averages over a full period (use these daily in EE):** the average of $\sin^2$ or $\cos^2$ is $\frac12$. The average of $\sin$, $\cos$, or $\sin\cdot\cos$ is 0. So $\int_0^{2\pi}\sin^2x\thinspace dx=\pi$ and $\int_0^{\pi}\sin^2x\thinspace dx=\frac\pi2$.

**Orthogonality** ($m,n$ positive whole numbers, over any full period $2\pi$): $\int\sin mx\cos nx=0$ always. $\int\sin mx\sin nx=\int\cos mx\cos nx=0$ if $m\ne n$, and $\pi$ if $m=n$.

## 2.4 Integrals to $\infty$ that GATE expects you to know

| Integral | Value | Condition |
|---|---|---|
| $\int_0^\infty e^{-ax}\thinspace dx$ | $\dfrac1a$ | $a>0$ |
| $\int_0^\infty x^ne^{-ax}\thinspace dx$ | $\dfrac{n!}{a^{n+1}}$ | $n=0,1,2,\dots$ |
| $\int_0^\infty e^{-ax}\cos bx\thinspace dx$ | $\dfrac a{a^2+b^2}$ | $a>0$ |
| $\int_0^\infty e^{-ax}\sin bx\thinspace dx$ | $\dfrac b{a^2+b^2}$ | $a>0$ |
| $\int_0^\infty e^{-ax^2}\thinspace dx$ | $\dfrac12\sqrt{\dfrac\pi a}$ | $a>0$ |
| $\int_{-\infty}^\infty e^{-x^2/2}\thinspace dx$ | $\sqrt{2\pi}$ | |
| $\int_0^\infty\dfrac{dx}{x^2+a^2}$ | $\dfrac\pi{2a}$ | $a>0$ |
| $\int_0^\infty\dfrac{\sin ax}x\thinspace dx$ | $\dfrac\pi2$ | $a>0$ (it is $-\frac\pi2$ for $a<0$) |

**Gamma function** (the factorial made continuous):

$$\Gamma(n)=\int_0^\infty x^{n-1}e^{-x}\thinspace dx,\qquad\Gamma(n+1)=n\thinspace\Gamma(n),\qquad\Gamma(n+1)=n!\ \text{for whole }n,\qquad\Gamma\left(\tfrac12\right)=\sqrt\pi$$

So $\Gamma(1)=1$, $\Gamma(5)=24$, $\Gamma\left(\frac32\right)=\frac12\sqrt\pi$, $\Gamma\left(\frac52\right)=\frac34\sqrt\pi$. **The power of $x$ is one less than the number inside $\Gamma$.**

**Beta function:**

$$B(m,n)=\int_0^1x^{m-1}(1-x)^{n-1}\thinspace dx=\frac{\Gamma(m)\Gamma(n)}{\Gamma(m+n)}=2\int_0^{\pi/2}\sin^{2m-1}\theta\cos^{2n-1}\theta\thinspace d\theta$$

For whole numbers: $\displaystyle\int_0^1x^p(1-x)^q\thinspace dx=\frac{p!\thinspace q!}{(p+q+1)!}$.

## 2.5 Does it converge? (the $p$-test)

| Integral | Converges when | Diverges when |
|---|---|---|
| $\displaystyle\int_1^\infty\frac{dx}{x^p}$ (trouble at $\infty$) | $p>1$ | $p\le1$ |
| $\displaystyle\int_0^1\frac{dx}{x^p}$ (trouble at 0) | $p<1$ | $p\ge1$ |
| $\displaystyle\int_0^\infty e^{-ax}\thinspace dx$ | $a>0$ | $a\le0$ |

$\frac1x$ **diverges at both ends.** It is the border case. Memory: at $\infty$ you need the function to die *faster* than $\frac1x$; at 0 you need it to blow up *slower* than $\frac1x$.

**Comparison:** if $0\le f\le g$ and $\int g$ converges, so does $\int f$. If $f\ge g\ge0$ and $\int g$ diverges, so does $\int f$. In practice: **keep only the biggest term at the trouble point** and apply the $p$-test to what is left.

## 2.6 Formulas for lengths, areas and volumes

| Quantity | Formula |
|---|---|
| Area under $y=f(x)$, $a$ to $b$ | $\int_a^b\lvert y\rvert\thinspace dx$ |
| Area between two curves | $\int_a^b(\text{upper}-\text{lower})\thinspace dx$, where $a,b$ are the crossing points |
| Area using horizontal strips | $\int_c^d(\text{right}-\text{left})\thinspace dy$ |
| Area in polar form | $\frac12\int r^2\thinspace d\theta$ |
| Area for $x(t),y(t)$ | $\int y\thinspace\dfrac{dx}{dt}\thinspace dt$ |
| Arc length of $y=f(x)$ | $\int_a^b\sqrt{1+\left(\dfrac{dy}{dx}\right)^2}\thinspace dx$ |
| Arc length for $x(t),y(t)$ | $\int\sqrt{\left(\dfrac{dx}{dt}\right)^2+\left(\dfrac{dy}{dt}\right)^2}\thinspace dt$ |
| Arc length in polar form | $\int\sqrt{r^2+\left(\dfrac{dr}{d\theta}\right)^2}\thinspace d\theta$ |
| Volume, region under $y=f(x)$ turned about the $x$-axis (discs) | $\pi\int_a^by^2\thinspace dx$ |
| Volume, turned about the $y$-axis (shells) | $2\pi\int_a^bx\thinspace y\thinspace dx$ |
| Volume with a hole (washers) | $\pi\int(R_{\text{outer}}^2-R_{\text{inner}}^2)\thinspace dx$ |
| Surface of revolution about the $x$-axis | $2\pi\int_a^by\sqrt{1+\left(\dfrac{dy}{dx}\right)^2}\thinspace dx$ |
| Mean (average) value of $f$ on $[a,b]$ | $\dfrac1{b-a}\int_a^bf\thinspace dx$ |
| RMS value of $f$ on $[a,b]$ | $\sqrt{\dfrac1{b-a}\int_a^bf^2\thinspace dx}$ |

## 2.7 Differentiating an integral (Leibniz rule)

$$\frac d{dx}\int_{u(x)}^{v(x)}f(t)\thinspace dt=f\big(v(x)\big)\thinspace v'(x)-f\big(u(x)\big)\thinspace u'(x)$$

In words: **put the top limit in, multiply by its derivative; minus the same for the bottom limit.** No integration is done.

If $x$ also sits inside the integrand: add $\displaystyle\int_u^v\frac{\partial f(x,t)}{\partial x}\thinspace dt$.

## 2.8 A sum that is secretly an integral

$$\lim_{n\to\infty}\frac1n\sum_{k=1}^nf\left(\frac kn\right)=\int_0^1f(x)\thinspace dx$$

Replace $\frac kn\to x$, $\frac1n\to dx$, $\sum\to\int$.

---

# 3. Which method? Decide before you write

A derivative never needs a decision: you apply the rules in order. An integral needs one decision at the start, and most lost marks come from a wrong first choice. **Spend the first 15 seconds on these questions, in this order.**

## 3.1 The five questions

1. **Is it definite?** Then look at the **limits first**.
   - $-a$ to $a$ → is the integrand odd or even? (5.5)
   - $0$ to $\frac\pi2$, $0$ to $\pi$, $0$ to $a$ → Wallis (2.3) or King's rule (5.6)
   - a limit is $\infty$, or the integrand blows up inside → improper (5.9, 5.10)
   - a modulus, a step, a bracket function → split the interval (5.7)
2. **Is it a standard form already**, or a standard form with $ax+b$ inside? Write the answer (2.1).
3. **Is one part the derivative of another part?** → substitution (5.1).
4. **Is it a product of two different kinds of function** ($x\cdot e^x$, $x\cdot\sin x$, $x^2\ln x$), or a lone $\ln x$ or $\tan^{-1}x$? → by parts (5.2).
5. **Is it a fraction of polynomials?** → divide if the top is not smaller, then partial fractions or complete the square (5.3).

If none fits, **change the integrand** with a move from Part 4, then ask the five questions again.

## 3.2 The method table

| The integrand is | First choice | If that stalls |
|---|---|---|
| a polynomial, or a sum of standard forms | term by term | |
| $g(ax+b)$ with $g$ standard | linear rule: divide by $a$ | |
| $f(g(x))\cdot g'(x)$, perhaps with a missing constant | substitute $u=g(x)$ | fix the constant; if a spare $x$ is left, write it in terms of $u$ |
| $\dfrac{f'}{f}$ | $\ln\lvert f\rvert$ | |
| polynomial × $e^{ax}$, $\sin ax$ or $\cos ax$ | by parts, the polynomial is $u$ (the table method) | |
| polynomial × $\ln x$ or $\tan^{-1}x$ | by parts, the $\ln$ or $\tan^{-1}$ is $u$ | |
| $e^{ax}\sin bx$, $e^{ax}\cos bx$ | by parts twice, then solve for the integral | the formula in 2.1 |
| $\dfrac{\text{polynomial}}{\text{polynomial}}$, bottom factors | partial fractions | |
| the same, bottom does **not** factor | complete the square → $\tan^{-1}$ | split the top into (derivative of bottom) + constant |
| $\sin^mx\cos^nx$, one power odd | peel off one factor, substitute | |
| $\sin^mx\cos^nx$, both even | lower the powers with $\cos2x$ | Wallis if the limits are $0,\frac\pi2$ |
| $\sin ax\cos bx$ and friends | product-to-sum | orthogonality if over a full period |
| $\sqrt{a^2-x^2}$ | is it the area of a circle piece? | $x=a\sin\theta$ |
| $\dfrac1{a+b\cos x}$, $\dfrac1{a+b\sin x}$ | $t=\tan\frac x2$ | |
| $\dfrac{f(x)}{f(x)+f(a+b-x)}$ on $[a,b]$ | King's rule: answer $\frac{b-a}2$ | |
| $x\cdot g(\sin x)$ on $[0,\pi]$ | King's rule removes the $x$ | |
| $x^ne^{-ax}$ or $e^{-ax^2}$ on $[0,\infty)$ | Gamma or Gaussian formula (2.4) | rescale first |
| $x^p(1-x)^q$ on $[0,1]$ | Beta formula (2.4) | King's rule, then expand |

## 3.3 By parts: who is $u$? (ILATE)

$$\int u\thinspace dv=uv-\int v\thinspace du$$

By parts trades one integral for another. It helps only if the new one is **easier**. So let $u$ be the part that gets simpler when differentiated. Take $u$ as the type that comes **first** in this list:

**I**nverse trig → **L**og → **A**lgebraic ($x^n$) → **T**rig → **E**xponential

*Why this order:* $\ln x$ and $\tan^{-1}x$ have no easy integral but a very easy derivative. $e^x$ is equally easy both ways, so it can always be the part you integrate.

## 3.4 Substitution or by parts? The one-line test

Both start from a product. Look at the two factors:
- one factor is (almost) the **derivative of the inside** of the other → **substitution.** $x\thinspace e^{x^2}$: $x$ is half the derivative of $x^2$.
- the factors are **unrelated** → **by parts.** $x\thinspace e^{x}$: nothing is the derivative of an inside.

| Integrand | Method | Answer |
|---|---|---|
| $x\thinspace e^{x^2}$ | substitution $u=x^2$ | $\frac12e^{x^2}$ |
| $x\thinspace e^{x}$ | by parts | $(x-1)e^x$ |
| $\dfrac{\ln x}x$ | substitution $u=\ln x$ | $\frac12(\ln x)^2$ |
| $x\ln x$ | by parts | $\frac{x^2}2\ln x-\frac{x^2}4$ |
| $\sin x\cos x$ | substitution $u=\sin x$ | $\frac12\sin^2x$ |
| $x\cos x$ | by parts | $x\sin x+\cos x$ |
| $\dfrac x{1+x^2}$ | $\dfrac{f'}f$ | $\frac12\ln(1+x^2)$ |
| $\dfrac1{1+x^2}$ | standard | $\tan^{-1}x$ |
| $\dfrac x{\sqrt{1-x^2}}$ | substitution $u=1-x^2$ | $-\sqrt{1-x^2}$ |
| $\dfrac1{\sqrt{1-x^2}}$ | standard | $\sin^{-1}x$ |

The last four rows are the pairs students mix up most. **One extra $x$ on top changes the method.**

## 3.5 Definite integrals: compute, or avoid computing?

For a definite integral you often **never need the antiderivative**.

| Shortcut | Saves you from |
|---|---|
| odd function on $[-a,a]$ → 0 | everything |
| King's rule | integrals that have no elementary antiderivative at all |
| Wallis | repeated reduction |
| Gamma / Gaussian formulas | repeated by parts, or an impossible antiderivative ($e^{-x^2}$ has none) |
| geometry: $\int_0^a\sqrt{a^2-x^2}\thinspace dx$ is a quarter circle, $\frac{\pi a^2}4$ | a trig substitution |
| average of $\sin^2$ over a period is $\frac12$ | the $\cos2x$ identity |

**Rule of thumb:** if the antiderivative looks hard, GATE did not intend you to find it. Look at the limits again.

---

# 4. The 13 moves: change the integrand until a rule fits

A method (Part 3) is chosen for an integrand **as it stands**. Often no method fits as it stands. Then you rewrite it. These are the rewrites GATE questions need. A move is one tool among several: after it, go back to Part 3 and choose the method.

| Group | Moves |
|---|---|
| Algebra on a fraction | 1 split, 2 add and subtract, 4 complete the square, 7 multiply top and bottom, 8 partial fractions |
| Find the hidden derivative | 3 fix the constant, 6 peel one off, 9 the hidden 1 |
| Trig | 5 lower the power, 13 trig substitution |
| Use the limits | 10 flip, 11 fold or cut the interval, 12 rescale to a known integral |

## Move 1. Split the fraction

**Signal:** one term at the bottom, several on top.
**Why:** each piece becomes a standard power.

$\dfrac{x^2+3x+1}{x}=x+3+\dfrac1x\ \Rightarrow\ \dfrac{x^2}2+3x+\ln\lvert x\rvert$.

$\dfrac{(1+\sqrt x)^2}{\sqrt x}=x^{-1/2}+2+x^{1/2}$. (Expand a square first.)

**Never split the bottom.** $\dfrac1{x+1}\ne\dfrac1x+1$. **Wrong.**

## Move 2. Add and subtract (make the top look like the bottom)

**Signal:** top and bottom have the **same degree**, or the top is one degree higher.
**Why:** a fraction is easy only when the top is smaller than the bottom.

| Integrand | Rewrite | Integral |
|---|---|---|
| $\dfrac x{x+1}$ | $\dfrac{(x+1)-1}{x+1}=1-\dfrac1{x+1}$ | $x-\ln\lvert x+1\rvert$ |
| $\dfrac{x^2}{1+x^2}$ | $1-\dfrac1{1+x^2}$ | $x-\tan^{-1}x$ |
| $\dfrac{x^2}{x-1}$ | $\dfrac{(x^2-1)+1}{x-1}=x+1+\dfrac1{x-1}$ | $\dfrac{x^2}2+x+\ln\lvert x-1\rvert$ |
| $\dfrac{e^x}{1+e^x}$ | already $\dfrac{f'}f$ | $\ln(1+e^x)$ |
| $\dfrac1{1+e^x}$ | $\dfrac{(1+e^x)-e^x}{1+e^x}=1-\dfrac{e^x}{1+e^x}$ | $x-\ln(1+e^x)$ |

If the top is two or more degrees higher, do a long division instead. The idea is the same.

## Move 3. Spot the derivative, and fix the constant

**Signal:** an "inside" function, and outside it something that is *almost* its derivative.
**Steps:** (1) name the inside $u$. (2) Write $du$. (3) Compare with what you have and put the missing constant in front. (4) Change the limits.

$\displaystyle\int x^2\sqrt{1+x^3}\thinspace dx$: inside $u=1+x^3$, $du=3x^2dx$. You have $x^2dx=\frac{du}3$. So $\frac13\int\sqrt u\thinspace du=\frac29(1+x^3)^{3/2}$.

**You may fix a missing constant. You may not fix a missing $x$.** $\int e^{x^2}dx$ has no $x$ outside, and no constant can repair that. (It has no elementary antiderivative at all.)

Hidden derivatives worth knowing by sight:

| You see | Inside | Because |
|---|---|---|
| $\dfrac1x$ next to $\ln x$ | $\ln x$ | $(\ln x)'=\frac1x$ |
| $\dfrac1{1+x^2}$ next to $\tan^{-1}x$ | $\tan^{-1}x$ | |
| $\sec^2x$ next to $\tan x$ | $\tan x$ | |
| $\dfrac1{\sqrt x}$ next to $\sqrt x$ | $\sqrt x$ | $(\sqrt x)'=\frac1{2\sqrt x}$ |
| $e^x$ next to a function of $e^x$ | $e^x$ | |
| $\cos x$ next to a function of $\sin x$ | $\sin x$ | |
| $\dfrac1{x^2}$ next to a function of $\dfrac1x$ | $\dfrac1x$ | $\left(\frac1x\right)'=-\frac1{x^2}$ |

## Move 4. Complete the square at the bottom

**Signal:** $\dfrac1{\text{quadratic}}$ or $\dfrac1{\sqrt{\text{quadratic}}}$, and the quadratic has **no real factors**.
**Why:** it becomes $\dfrac1{u^2+a^2}$ or $\dfrac1{\sqrt{a^2-u^2}}$, both standard.

$\dfrac1{x^2+2x+5}=\dfrac1{(x+1)^2+2^2}\ \Rightarrow\ \dfrac12\tan^{-1}\dfrac{x+1}2$.

$\dfrac1{\sqrt{3+2x-x^2}}=\dfrac1{\sqrt{4-(x-1)^2}}\ \Rightarrow\ \sin^{-1}\dfrac{x-1}2$.

**With $x$ on top:** write the top as $A\cdot(\text{derivative of the bottom})+B$.
$\dfrac{x+3}{x^2+2x+5}=\dfrac{\frac12(2x+2)+2}{x^2+2x+5}\ \Rightarrow\ \dfrac12\ln(x^2+2x+5)+\tan^{-1}\dfrac{x+1}2$.

**Does it factor?** Check $b^2-4ac$. Negative: complete the square. Positive: partial fractions (Move 8).

## Move 5. Lower the power with an identity

**Signal:** $\sin^2$, $\cos^2$, a product of two different sines or cosines, $\tan^2$, $\sqrt{1\pm\cos}$.

| Replace | By |
|---|---|
| $\sin^2x$ | $\dfrac{1-\cos2x}2$ |
| $\cos^2x$ | $\dfrac{1+\cos2x}2$ |
| $\sin x\cos x$ | $\dfrac{\sin2x}2$ |
| $\tan^2x$ | $\sec^2x-1$ |
| $\sin A\cos B$ | $\frac12[\sin(A+B)+\sin(A-B)]$ |
| $\cos A\cos B$ | $\frac12[\cos(A-B)+\cos(A+B)]$ |
| $\sin A\sin B$ | $\frac12[\cos(A-B)-\cos(A+B)]$ |
| $1+\cos2x$, $1-\cos2x$ | $2\cos^2x$, $2\sin^2x$ |

$\displaystyle\int\sin^2x\thinspace dx=\frac x2-\frac{\sin2x}4$. $\displaystyle\int\tan^2x\thinspace dx=\tan x-x$.

**A square root of a square is a modulus:** $\sqrt{1+\cos2x}=\sqrt2\thinspace\lvert\cos x\rvert$, not $\sqrt2\cos x$. On $[0,\pi]$ this decides between $2\sqrt2$ and 0.

## Move 6. Odd power: peel one off

**Signal:** $\sin^mx\cos^nx$ with **at least one odd power**.
**Steps:** take one factor from the odd power and keep it for $du$. Turn the rest into the other function with $\sin^2+\cos^2=1$.

$\displaystyle\int\sin^3x\thinspace dx=\int(1-\cos^2x)\sin x\thinspace dx$. Let $u=\cos x$: $-\int(1-u^2)\thinspace du=-\cos x+\dfrac{\cos^3x}3$.

$\displaystyle\int_0^{\pi/2}\sin^2x\cos^3x\thinspace dx$: peel a $\cos x$, $u=\sin x$: $\int_0^1u^2(1-u^2)\thinspace du=\frac13-\frac15=\frac2{15}$.

Both powers even: there is nothing to peel. Use Move 5, or Wallis if the limits are $0$ to $\frac\pi2$.

## Move 7. Multiply top and bottom by the same thing

**Signal:** $1\pm\sin x$, $1\pm\cos x$ or a difference of roots at the bottom; or negative exponentials.

| Integrand | Multiply by | Becomes |
|---|---|---|
| $\dfrac1{1+\sin x}$ | $1-\sin x$ | $\dfrac{1-\sin x}{\cos^2x}=\sec^2x-\sec x\tan x\ \Rightarrow\ \tan x-\sec x$ |
| $\dfrac1{\sqrt{x+1}-\sqrt x}$ | $\sqrt{x+1}+\sqrt x$ | $\sqrt{x+1}+\sqrt x$ |
| $\dfrac1{e^x+e^{-x}}$ | $e^x$ | $\dfrac{e^x}{e^{2x}+1}\ \Rightarrow\ \tan^{-1}(e^x)$ |
| $\dfrac1{1+e^{-x}}$ | $e^x$ | $\dfrac{e^x}{e^x+1}\ \Rightarrow\ \ln(1+e^x)$ |
| $\dfrac1{1+\tan x}$ | $\cos x$ | $\dfrac{\cos x}{\cos x+\sin x}$, ready for King's rule on $\left[0,\frac\pi2\right]$ |

## Move 8. Partial fractions by cover-up

**Signal:** a polynomial fraction whose bottom **factors**, and whose top is smaller than the bottom (else Move 2 first).

**Cover-up rule** for different linear factors. To find the constant over $(x-a)$: cover that factor in the original fraction and put $x=a$ in what remains.

$\dfrac{1}{(x+1)(x+2)}=\dfrac A{x+1}+\dfrac B{x+2}$. Cover $(x+1)$, put $x=-1$: $A=\frac1{-1+2}=1$. Cover $(x+2)$, put $x=-2$: $B=\frac1{-2+1}=-1$.

| Bottom contains | Write |
|---|---|
| $(x-a)(x-b)$ | $\dfrac A{x-a}+\dfrac B{x-b}$ |
| $(x-a)^2$ | $\dfrac A{x-a}+\dfrac B{(x-a)^2}$ |
| $x^2+a^2$ (no real factors) | $\dfrac{Ax+B}{x^2+a^2}$ |

**Two that are worth memorising**

$$\frac1{(x+a)(x+b)}=\frac1{b-a}\left(\frac1{x+a}-\frac1{x+b}\right),\qquad\frac1{x(x+1)}=\frac1x-\frac1{x+1}$$

**Only even powers?** Treat $x^2$ as one letter. $\dfrac1{(x^2+1)(x^2+4)}=\dfrac13\left(\dfrac1{x^2+1}-\dfrac1{x^2+4}\right)$.

## Move 9. The hidden 1, and the loop

**Signal A:** a single function with no easy integral: $\ln x$, $\tan^{-1}x$, $\sin^{-1}x$.
Write it as $1\cdot f(x)$ and use by parts with $u=f$, $dv=1\thinspace dx$.

$\displaystyle\int\ln x\thinspace dx=x\ln x-\int x\cdot\frac1x\thinspace dx=x\ln x-x$.

**Signal B:** $e^{ax}\sin bx$ or $e^{ax}\cos bx$. By parts twice brings the **same integral back**. That is not a failure. Call it $I$ and solve the equation.

$I=\displaystyle\int e^x\sin x\thinspace dx=e^x\sin x-\int e^x\cos x\thinspace dx=e^x\sin x-e^x\cos x-I$. So $I=\dfrac{e^x}2(\sin x-\cos x)$.

**Keep the same choice of $u$ both times** (the trig part both times, or $e^x$ both times). If you switch, you undo the first step and get $I=I$.

## Move 10. Flip the variable (King's rule)

**Signal:** a definite integral that resists everything, with limits $0$ to $\frac\pi2$, $0$ to $\pi$ or $0$ to $a$.
**The rule:** replacing $x$ by $(a+b-x)$ does not change $\int_a^b$. You are reading the same area from right to left.

**Steps:** (1) call the integral $I$. (2) Write it again with $x\to a+b-x$. (3) **Add** the two forms. (4) The sum is usually a constant, or loses its $x$.

$I=\displaystyle\int_0^{\pi/2}\frac{\sin x}{\sin x+\cos x}\thinspace dx$. Flip ($x\to\frac\pi2-x$ swaps $\sin$ and $\cos$): $I=\displaystyle\int_0^{\pi/2}\frac{\cos x}{\cos x+\sin x}\thinspace dx$. Add: $2I=\displaystyle\int_0^{\pi/2}1\thinspace dx=\frac\pi2$. So $I=\frac\pi4$.

What the flip does:

| Interval | $x\to$ | Effect |
|---|---|---|
| $\left[0,\frac\pi2\right]$ | $\frac\pi2-x$ | $\sin\leftrightarrow\cos$, $\tan\leftrightarrow\cot$ |
| $[0,\pi]$ | $\pi-x$ | $\sin$ stays, $\cos\to-\cos$, a loose $x\to\pi-x$ |
| $[0,a]$ | $a-x$ | $x\leftrightarrow a-x$ |
| $[a,b]$ | $a+b-x$ | the two ends swap |

## Move 11. Fold or cut the interval

**Signal:** limits $-a$ to $a$; or a modulus, a step, a function defined in pieces.

- **Fold** (limits $-a$ to $a$): odd part → 0, even part → $2\int_0^a$. Split a mixed integrand into its odd and even terms first.
- **Cut** (modulus or pieces): find where the inside changes sign, break the interval there, and remove the modulus with the correct sign on each piece.

$\displaystyle\int_{-1}^1(x^3+x^2)\thinspace dx=0+2\int_0^1x^2dx=\frac23$.

$\displaystyle\int_0^3\lvert x-1\rvert\thinspace dx=\int_0^1(1-x)\thinspace dx+\int_1^3(x-1)\thinspace dx=\frac12+2=\frac52$. (Two triangles; you can read it off a sketch.)

## Move 12. Rescale to a known integral

**Signal:** $0$ to $\infty$ with $e^{-(\text{something})}$.
**Why:** $\int_0^\infty x^{n-1}e^{-x}dx=\Gamma(n)$ and $\int_0^\infty e^{-x^2}dx=\frac{\sqrt\pi}2$ are known. Make yours look like one of them.

| Integrand on $[0,\infty)$ | Substitute | Result |
|---|---|---|
| $x^ne^{-ax}$ | $u=ax$ | $\dfrac{\Gamma(n+1)}{a^{n+1}}$ |
| $e^{-ax^2}$ | $u=\sqrt a\thinspace x$ | $\dfrac12\sqrt{\dfrac\pi a}$ |
| $x^ne^{-x^2}$ | $u=x^2$ | $\dfrac12\Gamma\left(\dfrac{n+1}2\right)$ |
| $e^{-x^2/2\sigma^2}$ on $(-\infty,\infty)$ | $u=\dfrac x{\sigma\sqrt2}$ | $\sigma\sqrt{2\pi}$ |

$\displaystyle\int_0^\infty x^2e^{-x^2}dx$: $u=x^2$, $dx=\dfrac{du}{2\sqrt u}$, so $\dfrac12\displaystyle\int_0^\infty u^{1/2}e^{-u}du=\frac12\Gamma\left(\frac32\right)=\frac{\sqrt\pi}4$.

**Complete the square in the exponent** when it has a linear term: $e^{-x^2+2x}=e^{1}\cdot e^{-(x-1)^2}$, and a shift does not change $\int_{-\infty}^\infty$.

## Move 13. Trig substitution

**Signal:** $\sqrt{a^2-x^2}$, or $(a^2+x^2)$ to a power, and nothing simpler works.

| You see | Put | It becomes | $dx$ |
|---|---|---|---|
| $\sqrt{a^2-x^2}$ | $x=a\sin\theta$ | $a\cos\theta$ | $a\cos\theta\thinspace d\theta$ |
| $a^2+x^2$ | $x=a\tan\theta$ | $a^2\sec^2\theta$ | $a\sec^2\theta\thinspace d\theta$ |
| $\sqrt{x^2-a^2}$ | $x=a\sec\theta$ | $a\tan\theta$ | $a\sec\theta\tan\theta\thinspace d\theta$ |

$\displaystyle\int_0^\infty\frac{dx}{(1+x^2)^2}$: $x=\tan\theta$, limits $0\to\frac\pi2$: $\displaystyle\int_0^{\pi/2}\frac{\sec^2\theta}{\sec^4\theta}\thinspace d\theta=\int_0^{\pi/2}\cos^2\theta\thinspace d\theta=\frac\pi4$.

**Try these first, they are faster:** an $x$ outside the root → Move 3. The whole thing is a circle area → geometry (3.5).

---

# 5. The question types

Seventeen types. Each one has the same seven parts: **Recognise it → The obvious method → Where it stalls → The fix → Worked GATE questions → The trap → Check it.**
The counts are for the mathematics questions of Part 11 (list A). The questions from core subjects are in Part 7.

| Type | Section | GATE questions (list A) |
|---|---|---|
| substitution | 5.1 | 4 |
| by parts | 5.2 | 4 |
| fractions of polynomials | 5.3 | 0 (standard pattern, not found in these papers) |
| powers of sine and cosine | 5.4 | 2 |
| even and odd | 5.5 | 2 |
| King's rule | 5.6 | 3 |
| modulus, steps, pieces | 5.7 | 7 |
| periodic | 5.8 | 1 |
| integrals to infinity (value) | 5.9 | 9 |
| convergence | 5.10 | 1 |
| derivative of an integral | 5.11 | 4 |
| limit of a sum | 5.12 | 0 (standard pattern, not found in these papers) |
| area | 5.13 | 10 |
| arc length | 5.14 | 1 |
| volume and surface of revolution | 5.15 | 4 |
| mean and RMS of a function | 5.16 | 0 (standard pattern, not found in these papers) |
| statements, bounds, unknown functions | 5.17 | 4 |

## 5.1 Type 1: substitution

**Recognise it.** A function sits inside another function, and the derivative of the inside one is also there (perhaps without its constant). GATE wording: "The value of the integral...", or "$\int f(x)\thinspace dx$ is equal to" with four functions as options.

**The obvious method.**
1. Name the inside function $u$.
2. Write $du=u'(x)\thinspace dx$ and solve for the piece you have ($x\thinspace dx=\frac{du}2$ and so on).
3. Change the limits to $u$-values.
4. Integrate in $u$. For an indefinite integral, go back to $x$ at the end.

**Where it stalls.**
- After substituting, an $x$ is **left over**.
- You picked the wrong inside function and the integral got worse.
- Nothing looks like a derivative of anything.

**The fix.**
1. *Left-over $x$:* write it in terms of $u$. $\int x\sqrt{x+1}\thinspace dx$: $u=x+1$, so $x=u-1$: $\int(u-1)\sqrt u\thinspace du=\frac25u^{5/2}-\frac23u^{3/2}$.
2. *Wrong inside:* take the **innermost** or the **ugliest** piece (what is under the root, in the exponent, inside the $\ln$).
3. *Nothing fits:* use the table of hidden derivatives in Move 3; multiply top and bottom (Move 7); or it is not a substitution at all → by parts (5.2).
4. *Options are given:* **differentiate the options.** It never fails.

**Worked GATE questions.**

**GATE, CE 2017.** $\displaystyle\int e^{-x-e^{-x}}dx$.
1. Split the power: $e^{-x}\cdot e^{-e^{-x}}$. The inside is $u=e^{-x}$, and its derivative $-e^{-x}$ is standing outside.
2. $du=-e^{-x}dx$. The integral is $-\displaystyle\int e^{-u}du=e^{-u}$.
3. Answer **$e^{-e^{-x}}$**.

**GATE, CE 2017.** $\displaystyle\int_0^1\frac{(\sin^{-1}x)^2}{\sqrt{1-x^2}}dx$.
1. $\frac1{\sqrt{1-x^2}}$ is the derivative of $\sin^{-1}x$. Let $u=\sin^{-1}x$.
2. Limits: $x=0\to u=0$; $x=1\to u=\frac\pi2$.
3. $\displaystyle\int_0^{\pi/2}u^2du=\frac13\left(\frac\pi2\right)^3=$ **$\dfrac{\pi^3}{24}$**.

**GATE, CE 2015.** $\displaystyle\int_0^{\pi/2}\frac{\cos x+i\sin x}{\cos x-i\sin x}dx$. Change it first: top is $e^{ix}$, bottom is $e^{-ix}$, so the integrand is $e^{2ix}$. Linear rule: $\left[\dfrac{e^{2ix}}{2i}\right]_0^{\pi/2}=\dfrac{e^{i\pi}-1}{2i}=\dfrac{-2}{2i}=$ **$i$**.

**GATE, CH 2013.** $\displaystyle\int\frac{dx}{e^x-1}$. No derivative is visible. Multiply top and bottom by $e^{-x}$ (Move 7): $\displaystyle\int\frac{e^{-x}}{1-e^{-x}}\thinspace dx$. Now the top is the derivative of the bottom: **$\ln(1-e^{-x})+C$**. Option (C), $\ln\frac{e^x}{e^x-1}$, is exactly the negative of this.

**The trap.**
- Old limits with the new letter (6.1).
- The constant from $du$ dropped (6.2). CE 2017 offers $\frac{\pi^3}{12}$ and $\frac{\pi^3}{48}$ beside $\frac{\pi^3}{24}$.
- A sign: $\frac1i=-i$, and $u=e^{-x}$ or $u=\cos x$ bring a minus.

**Check it.** Differentiate your answer (indefinite). For a definite one, do the three-point check of 9.3 on the calculator.

## 5.2 Type 2: integration by parts

**Recognise it.** A product of two **unrelated** functions: $x\thinspace e^x$, $x\sin x$, $x^2\ln x$, $e^{-t}\sin t$. Or one function alone that you cannot integrate: $\ln x$, $\tan^{-1}x$.

**The obvious method.**
1. Choose $u$ by ILATE (3.3). The other part, with $dx$, is $dv$.
2. Find $du$ (differentiate) and $v$ (integrate).
3. $\int u\thinspace dv=uv-\int v\thinspace du$. With limits, evaluate $\big[uv\big]$ at once.

**Where it stalls.**
- The new integral is **harder** than the old one.
- The same integral **comes back**.
- $x^3$ or higher: three or four rounds, and the signs get lost.

**The fix.**
1. *Harder:* you chose $u$ the wrong way round. Swap.
2. *Comes back:* good. Call it $I$ and solve (Move 9). Or use the formula in 2.1.
3. *High power:* the table method (6.4).
4. *Limits $0$ to $\infty$ with $e^{-ax}$:* don't do parts at all. $\int_0^\infty x^ne^{-ax}dx=\frac{n!}{a^{n+1}}$, and $\int_0^\infty e^{-ax}\sin bx\thinspace dx=\frac b{a^2+b^2}$.

**Worked GATE questions.**

**GATE, EE 2010.** $P=\displaystyle\int_0^1x\thinspace e^xdx$.
1. $u=x$ (algebraic), $dv=e^xdx$. So $du=dx$, $v=e^x$.
2. $P=\big[xe^x\big]_0^1-\displaystyle\int_0^1e^xdx=e-(e-1)=$ **1**.

In one line: $\int xe^xdx=(x-1)e^x$, and $\big[(x-1)e^x\big]_0^1=0-(-1)=1$.

**GATE, CE 2025.** $\displaystyle\int\ln x\thinspace dx$. The hidden 1: $u=\ln x$, $dv=dx$. $x\ln x-\displaystyle\int x\cdot\frac1xdx=$ **$x\ln x-x+C$**.

**GATE, EC 2015.** The area under $g(t)=e^{-t}\sin(2\pi t)\thinspace u(t)$. The step $u(t)$ only says "start at 0". $\displaystyle\int_0^\infty e^{-t}\sin2\pi t\thinspace dt=\frac b{a^2+b^2}=\frac{2\pi}{1+4\pi^2}=$ **0.155**.

**The trap.**
- **EE 2010 offers $e$:** the bottom limit forgotten, because "at 0 everything is 0". But $(0-1)e^0=-1$.
- CE 2025 offers $x\ln x+x$: a sign slip in $-\int v\thinspace du$.
- By parts used where substitution was meant ($x\thinspace e^{x^2}$). See 3.4.

**Check it.** Differentiate. $\frac d{dx}\big[(x-1)e^x\big]=e^x+(x-1)e^x=xe^x$ ✓. Size check for EE 2010: on $[0,1]$, $xe^x$ runs from 0 to 2.7 and bends upward, so the area is a bit less than the triangle $\frac12\cdot1\cdot2.7=1.36$. The answer 1 fits; $e$ does not.

## 5.3 Type 3: fractions of polynomials

**Recognise it.** $\dfrac{\text{polynomial}}{\text{polynomial}}$.

**The obvious method.** Three questions, in order:
1. **Is the top's degree smaller than the bottom's?** If not, divide first (Move 2).
2. **Is the top the derivative of the bottom** (up to a constant)? Then $\ln\lvert\text{bottom}\rvert$.
3. **Does the bottom factor?** Yes → partial fractions (Move 8). No → complete the square (Move 4).

**Where it stalls.**
- The partial-fraction constants take too long.
- The bottom has a repeated factor or a quadratic factor.
- You get $\ln$ of a negative number.

**The fix.**
1. *Constants:* use cover-up. For $\dfrac1{(x+a)(x+b)}$ use the ready formula $\dfrac1{b-a}\left(\dfrac1{x+a}-\dfrac1{x+b}\right)$.
2. *Repeated factor $(x-a)^2$:* substitute $u=x-a$ and split the fraction (Move 1). No constants to solve.
3. *$\ln$ of a negative:* you forgot the modulus, $\ln\lvert x-a\rvert$. Combine the logs into one ratio before putting limits (6.6).
4. *Only $x^2$ appears:* treat $x^2$ as one letter for the partial fractions.

**Worked examples.**

$\displaystyle\int_0^1\frac{dx}{(x+1)(x+2)}$ (GATE type). Formula: $\dfrac1{x+1}-\dfrac1{x+2}$. $\left[\ln\dfrac{x+1}{x+2}\right]_0^1=\ln\dfrac23-\ln\dfrac12=$ **$\ln\dfrac43$**.

$\displaystyle\int_0^1\frac{x\thinspace dx}{(x+1)^2}$ (GATE type). Repeated factor: $u=x+1$. $\displaystyle\int_1^2\frac{u-1}{u^2}du=\left[\ln u+\frac1u\right]_1^2=$ **$\ln2-\dfrac12$**.

$\displaystyle\int_0^\infty\frac{dx}{(x^2+1)(x^2+4)}$ (GATE type) $=\dfrac13\displaystyle\int_0^\infty\left(\frac1{x^2+1}-\frac1{x^2+4}\right)dx=\frac13\left(\frac\pi2-\frac\pi4\right)=$ **$\dfrac\pi{12}$**.

**The trap.**
- $\int\dfrac{dx}{x^2+a^2}=\dfrac1a\tan^{-1}\dfrac xa$: the $\frac1a$ in front is forgotten.
- $\int\dfrac{dx}{1-x}=-\ln\lvert1-x\rvert$: the minus from the inside is forgotten.
- $\dfrac1{x^2-1}$ treated like $\dfrac1{x^2+1}$. One factors, the other does not.

**Check it.** Put a simple number (not a root of the bottom) into both sides of your partial-fraction split. $x=0$ in $\frac1{(x+1)(x+2)}=\frac1{x+1}-\frac1{x+2}$: $\frac12=1-\frac12$ ✓.

## 5.4 Type 4: powers and products of sine and cosine

**Recognise it.** $\sin^mx\cos^nx$; $\sin ax\cos bx$; limits that are multiples of $\frac\pi2$.

**The obvious method.**

| Integrand | Limits | Do |
|---|---|---|
| $\sin^n$ or $\cos^n$ or $\sin^m\cos^n$ | $0$ to $\frac\pi2$ | Wallis (2.3) |
| the same | $0$ to $\pi$, $0$ to $2\pi$, $-\pi$ to $\pi$ | cut to $\left[0,\frac\pi2\right]$ by symmetry, then Wallis |
| an odd power | any | peel one off (Move 6) |
| both powers even | any | lower the powers (Move 5) |
| $\sin ax\cos bx$ etc. | any | product-to-sum (Move 5) |

**Where it stalls.**
- The limits are not $0$ to $\frac\pi2$.
- The angles are different ($3\theta$ and $6\theta$).
- You are unsure how many copies of $\left[0,\frac\pi2\right]$ a longer interval gives.

**The fix.**
1. *Different angles:* bring everything to one angle with $\sin2A=2\sin A\cos A$, then substitute $\phi=$ that angle. **Change the limits and carry the constant.**
2. *Longer interval:* over $[0,\pi]$, $\sin^n$ doubles; $\cos^n$ doubles if $n$ is even and gives **0** if $n$ is odd. Over $[0,2\pi]$ any **even** power gives 4 copies; any odd power gives 0.
3. *A quick route for $\sin^2$, $\cos^2$:* average $\frac12$ × width, over whole half-periods.

**Worked GATE questions.**

**GATE, IN 2025.** $\displaystyle\int_{-\pi}^{\pi}(\cos^6x+\cos^4x)\thinspace dx$.
1. Even powers over a full period: 4 copies of $\left[0,\frac\pi2\right]$.
2. Wallis: $\cos^6\to\dfrac{5\cdot3\cdot1}{6\cdot4\cdot2}\cdot\dfrac\pi2=\dfrac{5\pi}{32}$; $\cos^4\to\dfrac{3\pi}{16}=\dfrac{6\pi}{32}$.
3. $4\times\dfrac{11\pi}{32}=$ **$\dfrac{11\pi}8$**.

**GATE, CE 2013.** $\displaystyle\int_0^{\pi/6}\cos^43\theta\thinspace\sin^36\theta\thinspace d\theta$.
1. Two angles. $\sin6\theta=2\sin3\theta\cos3\theta$, so $\sin^36\theta=8\sin^33\theta\cos^33\theta$. Integrand: $8\sin^33\theta\cos^73\theta$.
2. $\phi=3\theta$, $d\theta=\frac{d\phi}3$, limits $0$ to $\frac\pi2$: $\dfrac83\displaystyle\int_0^{\pi/2}\sin^3\phi\cos^7\phi\thinspace d\phi$.
3. Wallis: $\dfrac{(2)\cdot(6\cdot4\cdot2)}{10\cdot8\cdot6\cdot4\cdot2}=\dfrac1{40}$. No $\frac\pi2$, since the powers are odd.
4. $\dfrac83\cdot\dfrac1{40}=$ **$\dfrac1{15}$**.

**GATE, EE 2007.** $\dfrac1{2\pi}\displaystyle\int_0^{2\pi}\sin(t-\tau)\cos\tau\thinspace d\tau$. The variable is $\tau$; $t$ is a constant.
1. Product-to-sum: $\sin(t-\tau)\cos\tau=\frac12\big[\sin t+\sin(t-2\tau)\big]$.
2. $\sin(t-2\tau)$ runs through two full cycles in $\tau$: its integral is 0. $\sin t$ is a constant: its average is itself.
3. Answer **$\frac12\sin t$**.

**The trap.**
- CE 2013 offers $\frac83$: the front constant alone. IN 2025 offers $\frac{5\pi}8$: the $\cos^6$ part alone.
- EE 2007 offers 0: "a sine times a cosine averages to zero". True only when **both** depend on $\tau$ at different frequencies. Here the product contains a constant part.
- Putting $\frac\pi2$ into Wallis when a power is odd.

**Check it.** $\cos^6+\cos^4$ has average $\frac5{16}+\frac38=0.69$ over a period; times the width $2\pi$: 4.32. And $\frac{11\pi}8=4.32$ ✓.

## 5.5 Type 5: limits $-a$ to $a$ (even and odd)

**Recognise it.** The limits are equal and opposite. This is a gift: check symmetry **before anything else**.

**The obvious method.**
1. Replace $x$ by $-x$ in the integrand.
2. Same as before → even → $2\int_0^a$. Sign flipped → odd → **0**.
3. A sum: handle each term separately.

**Where it stalls.**
- The integrand is neither even nor odd.
- A modulus is inside.
- The limits are not symmetric, but almost.

**The fix.**
1. *Neither:* split into terms; usually one is odd and dies. If it cannot be split, use $\int_{-a}^af(x)\thinspace dx=\int_0^a[f(x)+f(-x)]\thinspace dx$. This always works.
2. *Modulus:* $\lvert x\rvert$ is **even**. So $x\lvert x\rvert$ and $x\thinspace e^{\lvert x\rvert}$ are odd.
3. *Almost symmetric:* shift. $\int_0^2(x-1)^3dx$ with $u=x-1$ is $\int_{-1}^1u^3du=0$.

**Worked GATE questions.**

**GATE, CE 2021.** $\displaystyle\int_{-1}^1x\thinspace e^{\lvert x\rvert}dx$. $x$ is odd, $e^{\lvert x\rvert}$ is even. Odd × even = odd. Answer **0**.

**GATE, EE 2020.** Which is true for all non-zero integers $m\ne n$, or all non-zero reals $p\ne q$?
(A) $\frac1\pi\int_0^\pi\sin m\theta\sin n\theta\thinspace d\theta=0$ &emsp; (B) $\frac1{2\pi}\int_{-\pi/2}^{\pi/2}\sin p\theta\sin q\theta\thinspace d\theta=0$ &emsp; (C) $\frac1{2\pi}\int_{-\pi}^{\pi}\sin p\theta\cos q\theta\thinspace d\theta=0$ &emsp; (D) $\lim_{\alpha\to\infty}\frac1{2\alpha}\int_{-\alpha}^{\alpha}\sin p\theta\sin q\theta\thinspace d\theta=0$
- (C): $\sin$ is odd, $\cos$ is even, the product is odd, the limits are symmetric. **Always 0**, for any $p,q$. No calculation.
- (A) fails for $n=-m$ (allowed, since $m\ne n$): the integrand is $-\sin^2m\theta$.
- (B) fails for general reals: $p=1,q=2$ gives $\frac43\cdot\frac1{2\pi}$.
- (D) fails for $q=-p$: the average of $-\sin^2p\theta$ is $-\frac12$.

Answer **(C)**.

**GATE, EE 2024.** $x(t)=e^{-t^4}\cos t$. Find $X'(0)$, where $X(\omega)=\int x(t)e^{-j\omega t}dt$. Differentiate under the integral: $X'(0)=-j\displaystyle\int_{-\infty}^\infty t\thinspace e^{-t^4}\cos t\thinspace dt$. $t$ is odd, the rest is even. **0**.

**GATE, EC 2008.** $p(x)=Me^{-2\lvert x\rvert}+Ne^{-3\lvert x\rvert}$ is a probability density. Total area 1, and the function is even: $2\displaystyle\int_0^\infty(Me^{-2x}+Ne^{-3x})\thinspace dx=2\left(\frac M2+\frac N3\right)$. So **$M+\frac23N=1$**.

**The trap.**
- CE 2021: treating $x\thinspace e^{\lvert x\rvert}$ as even and computing $2\int_0^1xe^xdx=2$.
- EC 2008: forgetting the 2 (one side only) gives $\frac M2+\frac N3=1$.
- **Odd on non-symmetric limits is not 0.** $\int_0^1x^3dx=\frac14$.

**Check it.** Put $x=1$ and $x=-1$ into the integrand. Opposite values → odd. For CE 2021: $e$ and $-e$ ✓.

## 5.6 Type 6: King's rule

**Recognise it.** A definite integral with no visible antiderivative: roots of $\sin$ and $\cos$, $\ln(\tan x)$, a loose $x$ multiplied by a function of $\sin x$, huge powers. Limits $0$ to $\frac\pi2$, $0$ to $\pi$, $0$ to $a$, or $0$ to $\infty$.

**The obvious method.** Move 10: write $I$; write it again with $x\to a+b-x$; add.

**Three results to know at sight**

| Shape | Value |
|---|---|
| $\displaystyle\int_a^b\frac{f(x)}{f(x)+f(a+b-x)}\thinspace dx$ | $\dfrac{b-a}2$, half the width, **whatever $f$ is** |
| $\displaystyle\int_0^\pi x\thinspace g(\sin x)\thinspace dx$ | $\dfrac\pi2\displaystyle\int_0^\pi g(\sin x)\thinspace dx$: the $x$ becomes $\frac\pi2$ |
| $\displaystyle\int_0^{\pi/2}\ln(\tan x)\thinspace dx$ | 0 |

**Where it stalls.**
- After the flip, the sum is not a constant.
- The limits are $0$ to $\infty$, where $a+b-x$ makes no sense.
- There is a $\tan$ or $\cot$, and the "$f/(f+f)$" shape is hidden.

**The fix.**
1. *Sum not constant:* it should at least be free of the loose $x$. Then integrate what is left normally.
2. *$0$ to $\infty$:* the flip is $x\to\dfrac1x$ (then $dx\to\dfrac{dx}{x^2}$, and the limits swap back). It works when the integrand has $(1+x^2)$ at the bottom.
3. *$\tan$:* write $\tan=\dfrac{\sin}{\cos}$ and clear the small fractions (Move 7). $\dfrac1{1+\tan^nx}=\dfrac{\cos^nx}{\cos^nx+\sin^nx}$.

**Worked GATE questions.**

**GATE, CE 2011.** $\displaystyle\int_0^a\frac{\sqrt x}{\sqrt x+\sqrt{a-x}}\thinspace dx$. It is $\dfrac{f(x)}{f(x)+f(a-x)}$. Half the width: **$\dfrac a2$**.
(In full: the flip gives $I=\displaystyle\int_0^a\frac{\sqrt{a-x}}{\sqrt{a-x}+\sqrt x}dx$. Add: $2I=\displaystyle\int_0^a1\thinspace dx=a$.)

**GATE, CE 2018.** $\displaystyle\int_0^\pi x\cos^2x\thinspace dx$.
1. Flip $x\to\pi-x$: $\cos^2$ does not change. $I=\displaystyle\int_0^\pi(\pi-x)\cos^2x\thinspace dx$.
2. Add: $2I=\pi\displaystyle\int_0^\pi\cos^2x\thinspace dx=\pi\cdot\frac\pi2$.
3. $I=$ **$\dfrac{\pi^2}4$**.

**GATE, EE 2026.** $\dfrac1\pi\displaystyle\int_0^\infty\frac{x^{2026}}{(1+x^{2026})(1+x^2)}\thinspace dx$.
1. The power 2026 is there to frighten. Call it $n$. Limits $0$ to $\infty$ and $(1+x^2)$ at the bottom: flip with $x\to\frac1x$.
2. $\dfrac{x^n}{1+x^n}$ becomes $\dfrac1{x^n+1}$. And $\dfrac{dx}{1+x^2}$ stays $\dfrac{dx}{1+x^2}$ (check: $\dfrac{1}{1+1/x^2}\cdot\dfrac{dx}{x^2}$). So $I=\displaystyle\int_0^\infty\frac{dx}{(1+x^n)(1+x^2)}$.
3. Add: $2I=\displaystyle\int_0^\infty\frac{dx}{1+x^2}=\frac\pi2$. $I=\frac\pi4$.
4. Answer $\dfrac1\pi\cdot\dfrac\pi4=$ **0.25**. The same for every $n$.

**The trap.**
- Forgetting to halve: CE 2011 offers $a$; CE 2018 offers $\frac{\pi^2}2$.
- Flipping when the limits are not what the rule needs. $\int_0^{\pi/4}\frac{\sin x}{\sin x+\cos x}dx$ is **not** $\frac\pi8$: the flip $x\to\frac\pi4-x$ does not swap $\sin$ and $\cos$.

**Check it.** Put the middle of the interval into $\dfrac f{f+f_{\text{flipped}}}$: you always get $\frac12$. The integrand is balanced about $\frac12$, so its average is $\frac12$. For EE 2026 try $n=0$: the integrand is $\frac12\cdot\frac1{1+x^2}$, and $\frac1\pi\cdot\frac12\cdot\frac\pi2=0.25$ ✓.

## 5.7 Type 7: modulus, steps and functions in pieces

**Recognise it.** $\lvert\ \rvert$, the greatest-integer bracket $[x]$, a function defined by cases, a graph made of straight lines. Words like "distance covered", "total area", "odometer".

**The obvious method.**
1. Find the points where the formula changes: where the inside of a modulus is 0; the integers for $[x]$; the joints of a piecewise definition.
2. Cut the interval at those points.
3. On each piece write the function without the modulus or bracket, and integrate.
4. **If the pieces are straight lines, don't integrate. Add triangles and rectangles.**

**Where it stalls.**
- You can't tell the sign of the inside on each piece.
- $[x]$ with limits that are not whole numbers.
- "Distance" and "displacement" get mixed.

**The fix.**
1. *Sign:* put one test value from each piece into the inside.
2. *$[x]$:* on $[n,n+1)$ it is the constant $n$. The fractional part $x-[x]$ is a saw-tooth with **period 1** that repeats $y=x$ on $[0,1)$.
3. *Distance = $\int\lvert v\rvert\thinspace dt$. Displacement = $\int v\thinspace dt$.* Distance never decreases.

**Worked GATE questions.**

**GATE, EE 2014.** A particle starts at the origin with $v=\frac\pi2\cos\left(\frac\pi2t\right)$ m/s. At $t=3$ s, find (distance covered) − (magnitude of displacement).
1. Position: $x(t)=\sin\left(\frac\pi2t\right)$.
2. $v$ changes sign at $t=1$. Cut there. From 0 to 1 the particle goes from 0 to 1: distance 1. From 1 to 3 it goes from 1 to $-1$: distance 2. Total 3.
3. Displacement at $t=3$: $\sin\frac{3\pi}2=-1$, magnitude 1.
4. Difference: **2**.

**GATE, EE 2018.** $f(x)=x-[x]$. Find $\displaystyle\int_{0.25}^{1.25}f(x)\thinspace dx$.
*Slow way:* cut at 1. $\displaystyle\int_{0.25}^1x\thinspace dx+\int_1^{1.25}(x-1)\thinspace dx=\frac{15}{32}+\frac1{32}=\frac12$.
*Fast way:* the period is 1 and the interval has length 1. One full period from anywhere: $\displaystyle\int_0^1x\thinspace dx=$ **0.5**.

**GATE, IN 2020 (Aptitude).** Area under $y=[x]$ for $x\in[1,4]$. Steps of height 1, 2, 3, each of width 1: **6**.

**GATE, IN 2026.** $f(t)=1$ on $[0,2]$, $-t+3$ on $[2,3]$, 0 otherwise. $\int_{-\infty}^\infty f$ is a rectangle $2\times1$ plus a triangle $\frac12\cdot1\cdot1$: **2.5**.

**GATE, EC 2016 (Aptitude).** Velocity graph through $(0,0),(1,1),(2,1),(3,2),(4,0),(5,0),(6,-1),(7,0)$. The odometer adds distance, so count every area as positive: $0.5+1+1.5+1+0+0.5+0.5=$ **5**.

**GATE, EC 2007.** A straight line through $(-1,0)$ and $(0,1)$; find $\int_1^2y\thinspace dx$. The line is $y=x+1$. A trapezium with sides 2 and 3 and width 1: **2.5**.

**The trap.**
- EC 2016 offers 4: the signed area (displacement). EE 2014 without the modulus gives 0.
- IN 2020 offers 3 and 4: counting the steps, or using the end value.
- Removing a modulus with the same sign on every piece.

**Check it.** Sketch it. An area made of straight pieces can be counted in squares.

## 5.8 Type 8: periodic integrands

**Recognise it.** $\sin$, $\cos$, $\lvert\sin x\rvert$, a saw-tooth or square wave, with limits covering many periods, or a full period starting at an odd place.

**The obvious method.**
1. Find the period $T$.
2. $\int_0^{nT}f=n\int_0^Tf$. And $\int_a^{a+T}f=\int_0^Tf$: **a full period gives the same area wherever it starts.**
3. Left-over part of a period: integrate that separately.

**Where it stalls.**
- You have the wrong period.
- The interval is not a whole number of periods.

**The fix.**
1. Periods to remember: $\sin x$, $\cos x$: $2\pi$. $\lvert\sin x\rvert$, $\sin^2x$, $\cos^2x$, $\tan x$: $\pi$. $\sin ax$: $\frac{2\pi}a$. $x-[x]$: 1.
2. Whole periods first, then the remainder: $\int_0^{2.5\pi}\lvert\sin x\rvert\thinspace dx=2\cdot2+\int_0^{\pi/2}\sin x\thinspace dx=5$.
3. Over whole periods: $\sin$ and $\cos$ of any frequency integrate to **0**; $\sin^2$ and $\cos^2$ average $\frac12$; products of different harmonics integrate to 0.

**Worked GATE questions.** EE 2018 (the fast way in 5.7) and EE 2007 (5.4) are both solved by "a full period".

$\displaystyle\int_0^{100\pi}\lvert\sin x\rvert\thinspace dx$ (GATE type): period $\pi$, one hump has area 2, so **200**.

**The trap.** Using period $2\pi$ for $\lvert\sin x\rvert$ or $\sin^2x$ and getting half the number of copies. And an integral over many periods of $\sin x$ **without** the modulus is 0.

**Check it.** Average value × length. $\lvert\sin x\rvert$ has average $\frac2\pi$; times $100\pi$: 200 ✓.

## 5.9 Type 9: integrals to infinity (find the value)

**Recognise it.** A limit is $\infty$. The integrand has $e^{-ax}$, $e^{-x^2}$, $\dfrac1{1+x^2}$ or $\dfrac{\sin x}x$. Often dressed as "area under the curve", "Gaussian", "probability density", or a signal $x(t)u(t)$.

**The obvious method.**
1. Write the antiderivative $F$.
2. The value is $\lim_{b\to\infty}F(b)-F(a)$.

**Where it stalls.**
- **There is no antiderivative** in ordinary functions: $e^{-x^2}$, $\dfrac{\sin x}x$.
- By parts has to be repeated many times ($x^5e^{-x}$).
- The limit at infinity is a fight between two things ($x^2e^{-x}$).

**The fix.** Don't integrate. **Recognise** (table 2.4), and rescale first if needed (Move 12).

| You see | It is |
|---|---|
| $x^ne^{-ax}$ on $[0,\infty)$ | $\dfrac{n!}{a^{n+1}}$ (Gamma) |
| $e^{-ax^2}$, perhaps times an even power of $x$ | Gaussian: $\frac12\sqrt{\frac\pi a}$, or $u=x^2$ then Gamma |
| $x\thinspace e^{-ax^2}$ (an **odd** power of $x$) | plain substitution $u=x^2$. Not a Gaussian |
| $\dfrac{\sin ax}x$ on $[0,\infty)$ | $\dfrac\pi2$ for every $a>0$ (Dirichlet) |
| $\dfrac{\sin ax}{\pi x}$ on $(-\infty,\infty)$ | 1 for every $a>0$ |
| $\dfrac1{a^2+x^2}$ on $[0,\infty)$ | $\dfrac\pi{2a}$ |
| a normal density on $(-\infty,\infty)$ | 1; up to its mean: $\frac12$ |
| $e^{-ax}\cos bx$, $e^{-ax}\sin bx$ on $[0,\infty)$ | $\dfrac a{a^2+b^2}$, $\dfrac b{a^2+b^2}$ |

**Worked GATE questions.**

**GATE, CE 2007.** $\displaystyle\int_0^\infty\frac{\sin t}t\thinspace dt=$ **$\dfrac\pi2$**. A result to remember. (Why: $\int_0^\infty e^{-st}\sin t\thinspace dt=\frac1{1+s^2}$. Integrate both sides in $s$ from 0 to $\infty$: the left side becomes $\int_0^\infty\frac{\sin t}tdt$, the right side $\tan^{-1}\infty=\frac\pi2$.)

**GATE, CE 2016.** $\displaystyle\int_0^\infty\frac{dx}{1+x^2}+\int_0^\infty\frac{\sin x}x\thinspace dx=\frac\pi2+\frac\pi2=$ **$\pi$**.

**GATE, EE 2016.** $2\displaystyle\int_{-\infty}^\infty\frac{\sin2\pi t}{\pi t}\thinspace dt$. The inside is $\frac{\sin at}{\pi t}$ with $a=2\pi$: its integral over the whole line is 1, whatever $a$ is. Answer $2\times1=$ **2**.

**GATE, EC 2015.** $\displaystyle\int_{-\infty}^\infty12\cos(2\pi t)\frac{\sin(4\pi t)}{4\pi t}\thinspace dt$.
1. Product-to-sum (Move 5): $\cos2\pi t\sin4\pi t=\frac12\big[\sin6\pi t+\sin2\pi t\big]$.
2. So the integral is $\dfrac{12}{4\pi}\cdot\dfrac12\displaystyle\int_{-\infty}^\infty\left[\frac{\sin6\pi t}t+\frac{\sin2\pi t}t\right]dt=\dfrac{12}{8\pi}(\pi+\pi)=$ **3**.

**GATE, EC 2017 (Control).** A system $\frac1s$ has input $\frac{\sin t}{\pi t}u(t)$. Find $y(\infty)$. $\frac1s$ integrates: $y(\infty)=\displaystyle\int_0^\infty\frac{\sin t}{\pi t}dt=\frac1\pi\cdot\frac\pi2=$ **0.5**.

**GATE, CE 2014.** $\displaystyle\int_{-\infty}^a\frac1{\sqrt{2\pi}\thinspace b}e^{-\frac12\left(\frac{x-a}b\right)^2}dx$. This is a normal density with mean $a$. Total area 1, symmetric about $a$: **0.5**.

**GATE, EC 2014.** $X$ is Gaussian with mean 0 and variance 1. $E\big[\lvert X\rvert\big]=\displaystyle\int_{-\infty}^\infty\lvert x\rvert\frac1{\sqrt{2\pi}}e^{-x^2/2}dx$.
1. Even: $\dfrac2{\sqrt{2\pi}}\displaystyle\int_0^\infty x\thinspace e^{-x^2/2}dx$.
2. An odd power of $x$ beside the Gaussian: substitution $u=\frac{x^2}2$, $x\thinspace dx=du$. The integral is $\int_0^\infty e^{-u}du=1$.
3. $\dfrac2{\sqrt{2\pi}}=\sqrt{\dfrac2\pi}=$ **0.798**.

**GATE, EC 2015.** Variance of $f(x)=\frac12\lvert x\rvert e^{-\lvert x\rvert}$. The mean is 0 (even density). Variance $=\displaystyle\int x^2f=2\int_0^\infty x^2\cdot\frac12x\thinspace e^{-x}dx=\int_0^\infty x^3e^{-x}dx=3!=$ **6**.

**GATE, EC 2014.** $\displaystyle\int_{-\infty}^\infty\operatorname{sinc}^2(5t)\thinspace dt$ with $\operatorname{sinc}(x)=\dfrac{\sin\pi x}{\pi x}$. Known: $\int_{-\infty}^\infty\operatorname{sinc}^2(x)\thinspace dx=1$. Rescale $u=5t$: **0.2**. (With $\frac{\sin x}x$ instead, the result would be $\frac\pi5$. The official range 0.19 to 0.21 shows which definition GATE uses.)

**GATE, CH 2012 (reconstructed).** $a^2\displaystyle\int_0^\infty x\thinspace e^{-ax}dx=a^2\cdot\frac{1!}{a^2}=$ **1**, for every $a>0$.

**The trap.**
- $\Gamma(n)$ versus $n!$: $\int_0^\infty x^4e^{-x}dx=4!=24=\Gamma(5)$. Not $5!$.
- $\int_0^\infty x^ne^{-ax}dx$: the power of $a$ is $n+1$, not $n$.
- Dirichlet over half the line ($\frac\pi2$) versus the whole line ($\pi$). CE 2007 offers $\pi$; EE 2016 offers 1.
- Thinking that the $a$ in $\frac{\sin at}t$ changes the value. It does not.
- Using the Gaussian formula when an **odd** power of $x$ is present.

**Check it.** Cut the range where the integrand is tiny. $e^{-x}$ is below 0.001 after $x=7$; $e^{-x^2}$ after $x=2.7$. Then use the three-point rule of 9.3 on that finite piece, in two or three sections.

## 5.10 Type 10: does it converge?

**Recognise it.** "Which of the following integrals converges / is bounded / exists", "the integral diverges for", or an innocent-looking integral whose integrand **blows up inside the interval**.

**The obvious method.**
1. Find every trouble point: $\infty$ as a limit, and every $x$ in $[a,b]$ where the integrand becomes infinite.
2. Near each trouble point keep only the dominant term and use the $p$-test (2.5).
3. The integral converges only if **every** trouble point passes.

**Where it stalls.**
- The trouble point is hidden in the middle of the interval.
- The integrand is not a clean power.
- Two trouble points: one passes, one fails.

**The fix.**
1. *Hidden point:* set the bottom to 0 and see if a root lies in $[a,b]$. Then **cut the integral there** and test each half.
2. *Not a power:* replace by its dominant behaviour. Near 0: $\sin x\approx x$, $e^x-1\approx x$, $1-\cos x\approx\frac{x^2}2$, $\ln(1+x)\approx x$. Near $\infty$: keep the highest power on top and at the bottom; $e^{-x}$ beats every power.
3. *Two points:* one failure is enough for divergence.
4. *Shifted trouble point:* $\int_0^1\frac{dx}{(1-x)^p}$ behaves like $\int_0^1\frac{du}{u^p}$.

| Integrand, near the trouble point | Behaves like | Verdict |
|---|---|---|
| $\dfrac1{\sqrt x}$ at 0 | $p=\frac12$ | converges |
| $\dfrac1x$ at 0, or at $\infty$ | $p=1$ | **diverges** |
| $\dfrac1{x^2}$ at 0 | $p=2$ | diverges |
| $\dfrac1{x^2}$ at $\infty$ | $p=2$ | converges |
| $\dfrac{\sin x}x$ at 0 | $\to1$, no trouble | fine |
| $\dfrac1{\sqrt{1-x}}$ at 1 | $p=\frac12$ | converges |
| $\dfrac x{1+x^2}$ at $\infty$ | $\dfrac1x$ | diverges |
| $\dfrac1{1+x^2}$ at $\infty$ | $\dfrac1{x^2}$ | converges |
| $\ln x$ at 0 | slower than any power | converges ($\int_0^1\ln x\thinspace dx=-1$) |
| $\tan x$ at $\frac\pi2$ | $\dfrac1{\frac\pi2-x}$ | diverges |

**Worked GATE questions.**

**GATE, CE 2023.** $I=\displaystyle\int_{-1}^1\frac{dx}{x^2}$. Which is true: $I=0$, $I=2$, $I=-2$, or it does not converge?
1. Trouble point: $x=0$, **inside** the interval.
2. Cut: $\displaystyle\int_0^1\frac{dx}{x^2}$ has $p=2\ge1$ at 0. Diverges.
3. Answer: **does not converge**.

**GATE, EC 2016.** $\displaystyle\int_0^1\frac{dx}{\sqrt{1-x}}$. Trouble at $x=1$ with $p=\frac12<1$: converges. Value: $\big[-2\sqrt{1-x}\big]_0^1=0-(-2)=$ **2**.

**GATE, IN 2008 (Signals).** The Fourier transform of $x(t)=e^{-at}u(-t)$ exists when? The integral runs over $t<0$ only: $\displaystyle\int_{-\infty}^0e^{-at}dt$. As $t\to-\infty$ the integrand must die, so $-at\to-\infty$, so **$a<0$**.

**The trap.**
- **CE 2023 offers $-2$**, the result of $\left[-\frac1x\right]_{-1}^1$ done blindly. A positive function cannot have a negative integral.
- IN 2008 offers "$a>0$", the answer for $e^{-at}u(t)$. The side matters.
- "The integrand goes to 0 at infinity, so it converges." **Wrong.** $\frac1x\to0$, but $\int_1^\infty\frac{dx}x$ diverges. It must go to 0 **fast enough**.

**Check it.** Sign and size. If the function is positive and your answer is negative or zero, you integrated through an infinity.

## 5.11 Type 11: the derivative of an integral

**Recognise it.** $F(x)=\displaystyle\int_a^{x}f(t)\thinspace dt$, with the question about $F'$, about where $F$ increases, its maximum, its graph, its Taylor series, or a limit $\frac00$ with an integral on top.

**The obvious method.** **Do not integrate.** $F'(x)=f(x)$. With general limits, the Leibniz rule (2.7).

**Where it stalls.**
- The limits are both functions of $x$.
- $x$ is at the bottom limit.
- $x$ is also inside the integrand.
- You integrate first out of habit and can't (the integrand has no antiderivative).

**The fix.**
1. *Both limits:* (top put in) × (top)′ − (bottom put in) × (bottom)′.
2. *$x$ at the bottom:* swap the limits and put a minus.
3. *$x$ inside:* pull it out if it is a factor ($\int_0^xx\thinspace f(t)\thinspace dt=x\int_0^xf$, then the product rule), or substitute to move it to the limits, or add the $\frac{\partial}{\partial x}$ term.
4. *What is asked about $F$?* Treat $F'=f$ as known and use ordinary calculus: increasing where $f>0$; turning points where $f$ changes sign; $F''=f'$.

**Worked GATE questions.**

**GATE, EE 2022.** $f(x)=\displaystyle\int_0^xe^t(t-1)(t-2)\thinspace dt$ decreases in which interval?
1. $f'(x)=e^x(x-1)(x-2)$.
2. $e^x>0$. The product $(x-1)(x-2)$ is negative only between its roots.
3. Decreasing on **$(1,2)$**.

**GATE, EC 2016.** $f$ is given as a graph: negative on $(-5,0)$, positive on $(0,5)$, odd, zero outside. $F(x)=\int_{-5}^xf(y)\thinspace dy$. Which graph is $F$?
1. $F'=f$. $f<0$ on $(-5,0)$: $F$ falls. $f>0$ on $(0,5)$: $F$ rises.
2. $F(-5)=0$. $f$ is odd, so the two areas cancel: $F(5)=0$.
3. So $F$ is **negative throughout, with its minimum at 0**, and smooth (since $f$ is continuous). Option (C).

**GATE, EC 2018.** $f(x)=\displaystyle\int_0^xe^{-t^2/2}dt=a_0+a_1x+a_2x^2+\dots$ Find $a_2$.
$a_2=\dfrac{f''(0)}2$. $f'(x)=e^{-x^2/2}$, $f''(x)=-x\thinspace e^{-x^2/2}$, $f''(0)=0$. So **$a_2=0$**.
(Faster: the integrand is even, so its integral from 0 is odd, and an odd function has no even powers.)

**GATE, CH 2010.** $g(0)=0$, $g'(0)=2$. Find $\displaystyle\lim_{x\to0}\int_0^{g(x)}\frac{2t}x\thinspace dt$.
1. The variable is $t$, so $\frac1x$ is a constant and comes out: $\dfrac1x\big[t^2\big]_0^{g(x)}=\dfrac{g(x)^2}x$.
2. Write it as $g(x)\cdot\dfrac{g(x)}x$. The second factor tends to $g'(0)=2$; the first tends to 0.
3. Answer **0**. (Option (B) 2 comes from stopping at $\frac{g(x)}x$.)

**The trap.**
- Forgetting to multiply by the derivative of the limit: $\frac d{dx}\int_0^{x^2}f(t)\thinspace dt=f(x^2)\cdot2x$, not $f(x^2)$.
- EC 2016: options (A) and (B) change sign at 0. That is the shape of $f$, not of its integral.
- EC 2018: the answer 0.5 comes from $\frac{f'(0)}2$.

**Check it.** Take a tiny step $h=0.01$: $F(x+h)-F(x)\approx h\cdot f(x)$. The integrand at $x$ **is** the slope.

## 5.12 Type 12: the limit of a sum

**Recognise it.** $\lim_{n\to\infty}$ of a sum of $n$ terms, each term containing $\frac kn$ (or able to be written so), with a factor $\frac1n$.

**The obvious method.**
1. Pull out $\frac1n$. Write every term as a function of $\frac kn$.
2. Replace $\frac kn\to x$, $\frac1n\to dx$, $\sum\to\int$.
3. Limits: $x=\frac kn$ at the first term (usually 0) and at the last term (usually 1).

**Where it stalls.**
- No $\frac1n$ is visible.
- The sum runs to $2n$ or starts at $n$.

**The fix.**
1. *No $\frac1n$:* divide top and bottom of each term by $n$ (or $n^2$). $\dfrac1{n+k}=\dfrac1n\cdot\dfrac1{1+k/n}$. $\dfrac n{n^2+k^2}=\dfrac1n\cdot\dfrac1{1+(k/n)^2}$.
2. *Other ranges:* the upper limit is $\lim\frac{\text{last }k}n$. A sum to $2n$ gives $\int_0^2$.

**Worked examples.**

$\displaystyle\lim_{n\to\infty}\sum_{k=1}^n\frac1{n+k}$ (GATE type) $=\displaystyle\int_0^1\frac{dx}{1+x}=$ **$\ln2$**.

$\displaystyle\lim_{n\to\infty}\sum_{k=1}^n\frac n{n^2+k^2}$ (GATE type) $=\displaystyle\int_0^1\frac{dx}{1+x^2}=$ **$\dfrac\pi4$**.

$\displaystyle\lim_{n\to\infty}\frac{1^2+2^2+\dots+n^2}{n^3}$ (GATE type) $=\displaystyle\int_0^1x^2dx=$ **$\dfrac13$**.

**The trap.** "Each term goes to 0, so the sum goes to 0." **Wrong:** there are $n$ terms. And "there are infinitely many terms, so it is $\infty$" is wrong too.

**Check it.** Put $n=2$ and $n=4$ on the calculator. $\sum\frac1{n+k}$: $n=2$ gives $0.583$; $n=4$ gives $0.635$; heading to $\ln2=0.693$ ✓.

## 5.13 Type 13: area

**Recognise it.** "The area bounded by / enclosed between / under the curve."

**The obvious method.**
1. **Sketch.** Thirty seconds, always.
2. Find where the curves cross: these are the limits.
3. Area $=\displaystyle\int(\text{upper}-\text{lower})\thinspace dx$.
4. If the curve crosses the axis, or the two curves swap places, cut there and take each piece positive.

**Where it stalls.**
- The upper curve changes along the way.
- The curves are given as $x=$ something in $y$.
- The region is a closed curve (ellipse, $\lvert x\rvert^p+\lvert y\rvert^p=1$).
- The crossing points are not obvious.

**The fix.**
1. *Upper curve changes:* cut the region, or switch to **horizontal strips**: $\int(\text{right}-\text{left})\thinspace dy$.
2. *Closed symmetric curve:* compute one quarter and multiply by 4.
3. *Parabola and a line:* the shortcut $\text{Area}=\dfrac{\lvert a\rvert\thinspace(x_2-x_1)^3}6$, where $a$ is the coefficient of $x^2$ in (upper − lower) and $x_1,x_2$ are the crossing points.
4. *Straight edges only:* it is a polygon. Use geometry.

**Shapes worth knowing**

| Region | Area |
|---|---|
| ellipse $\frac{x^2}{a^2}+\frac{y^2}{b^2}=1$ | $\pi ab$ |
| between $y^2=4ax$ and $x^2=4ay$ | $\dfrac{16a^2}3$ |
| between $y=x$ and $y=x^2$ | $\dfrac16$ |
| parabola $y^2=4ax$ cut off by its latus rectum $x=a$ | $\dfrac{8a^2}3$ |
| parabolic segment | $\frac23$ of the enclosing rectangle |
| one arch of $\sin x$ | 2 |
| inside the cardioid $r=a(1+\cos\theta)$ | $\dfrac{3\pi a^2}2$ |

**Worked GATE questions.**

**GATE, CE 2016.** Area bounded by $y=x^2+1$ and $x+y=3$.
1. Crossings: $x^2+1=3-x$, $x^2+x-2=0$, $x=-2$ and $x=1$.
2. The line is above. $\displaystyle\int_{-2}^1\big[(3-x)-(x^2+1)\big]dx=\int_{-2}^1(2-x-x^2)\thinspace dx$.
3. $\left[2x-\dfrac{x^2}2-\dfrac{x^3}3\right]_{-2}^1=\dfrac76-\left(-\dfrac{10}3\right)=$ **$\dfrac92$**.
Shortcut: $\dfrac{1\cdot(1-(-2))^3}6=\dfrac{27}6=\dfrac92$ ✓.

**GATE, CE 2016.** Area between $x^2=8y$ and $y=8$. Crossings: $x=\pm8$. $\displaystyle\int_{-8}^8\left(8-\frac{x^2}8\right)dx=128-\frac{128}3=$ **85.33**. (Or: $\frac23$ of the rectangle $16\times8$.)

**GATE, CE 2020.** Area of the ellipse $\frac{x^2}{a^2}+\frac{y^2}{b^2}=1$: **$\pi ab$**. (A circle of radius $a$ stretched by $\frac ba$ in one direction. Test: $a=b$ gives $\pi a^2$.)

**GATE, EE 2023.** $\lvert x_1\rvert^p+\lvert x_2\rvert^p=1$. Which are true? (A) $p=2$: area $\pi$. (B) $p\to\infty$: area $\to4$. (C) $p\to0$: area is 1. (D) $p=1$: area 2.
Don't integrate. Draw the curve for each $p$.
- $p=2$: the unit circle. Area $\pi$. ✓
- $p=1$: $\lvert x_1\rvert+\lvert x_2\rvert=1$ is a square standing on a corner, with diagonals of length 2. Area $\frac12\cdot2\cdot2=2$. ✓
- $p\to\infty$: a large power kills everything below 1, so the curve swells to the square with corners $(\pm1,\pm1)$. Area 4. ✓
- $p\to0$: the curve shrinks onto the axes. Area $\to0$, not 1. ✗

Answer **(A), (B), (D)**.

**GATE, CE 2022 (Aptitude).** Two lines through the origin, through $(1,3)$ and $(1,2)$. Area between them on $[0,1]$: $\displaystyle\int_0^1(3x-2x)\thinspace dx=$ **0.5**. (A triangle with base 1 at $x=1$ and height 1.)

**GATE, EC 2016 (Aptitude).** Area bounded by $3x+2y=14$ and $2x-3y=5$ in the first quadrant. The lines meet at $(4,1)$. The region has corners $(0,0)$, $(2.5,0)$, $(4,1)$, $(0,7)$. Area under the first line from 0 to 4 is $\frac{7+1}2\cdot4=16$; subtract the triangle under the second line, $\frac12\cdot1.5\cdot1=0.75$: **15.25**.

**GATE, CH 2024.** Area of the cardioid $r=a(1-\cos\theta)$. Polar form: $\dfrac12\displaystyle\int_0^{2\pi}r^2d\theta=\frac{a^2}2\int_0^{2\pi}(1-2\cos\theta+\cos^2\theta)\thinspace d\theta=\frac{a^2}2(2\pi-0+\pi)=$ **$\dfrac{3\pi a^2}2$**. Option (C), $3\pi a^2$, forgets the $\frac12$.

**The trap.**
- Integrating straight through a sign change: the answer comes out too small, or 0.
- One half of a symmetric region. CE 2016: half is 42.67.
- CE 2016 ($\frac92$) offers $\frac76$, which is the piece from 0 to 1 only: the crossing at $-2$ was missed.
- Quarter of an ellipse offered as the ellipse.

**Check it.** Box it. The region of CE 2016 fits in a box 3 wide and about 2.25 high (area 6.75); a parabolic cap is $\frac23$ of its box: 4.5 ✓.

## 5.14 Type 14: arc length

**Recognise it.** "The length of the curve / of the cable / of the arc between."

**The obvious method.**
1. Find $\dfrac{dy}{dx}$.
2. Form $1+\left(\dfrac{dy}{dx}\right)^2$ and **simplify it before taking the root**.
3. Integrate $\sqrt{\ \cdot\ }$ between the end points.

**Where it stalls.** The root does not simplify, and the integral is hard.

**The fix.**
1. In an exam question the inside is nearly always a **perfect square**, or linear in $x$. Look for it: $1+\tan^2=\sec^2$; $1+\sinh^2=\cosh^2$; $1+\left(\frac{x^2}2-\frac1{2x^2}\right)^2=\left(\frac{x^2}2+\frac1{2x^2}\right)^2$.
2. Parametric curve: use $\int\sqrt{\dot x^2+\dot y^2}\thinspace dt$. Often $\dot x^2+\dot y^2$ collapses with $\sin^2+\cos^2=1$.
3. If the question only asks for the **expression**, stop at the integral.

**Worked GATE questions.**

**GATE, CE 2010.** A cable hangs as $y=4h\dfrac{x^2}{L^2}$, with the origin at its lowest point, span $L$. The expression for its length?
1. $\dfrac{dy}{dx}=\dfrac{8hx}{L^2}$, so $1+y'^2=1+\dfrac{64h^2x^2}{L^4}$.
2. The origin is at the **centre**, so $x$ runs from $-\frac L2$ to $\frac L2$. The curve is symmetric: twice the half.
3. **$2\displaystyle\int_0^{L/2}\sqrt{1+64\frac{h^2x^2}{L^4}}\thinspace dx$**.

$y=\frac23x^{3/2}$ from 0 to 3 (GATE type): $y'=\sqrt x$, length $\displaystyle\int_0^3\sqrt{1+x}\thinspace dx=\frac23(8-1)=$ **$\dfrac{14}3$**.

**The trap.** CE 2010: limits $0$ to $L$ (origin taken at a support), or the factor 2 dropped. In general: forgetting to **square** the derivative, or writing $\sqrt{1+y'}$.

**Check it.** A curve is longer than the straight line between its ends. For $y=\frac23x^{3/2}$: ends $(0,0)$ and $(3,3.46)$, straight distance 4.58; answer 4.67 ✓ (a little more).

## 5.15 Type 15: volume and surface of revolution

**Recognise it.** "Revolved / rotated about the $x$-axis", "volume generated", a bowl, a tank, a cone, a cap of a sphere.

**The obvious method (discs).**
1. Cut the solid **perpendicular to the axis** into thin discs.
2. Each disc has radius = distance from the axis to the curve, and volume $\pi(\text{radius})^2\times\text{thickness}$.
3. Add: $V=\pi\displaystyle\int y^2dx$ (about the $x$-axis), or $V=\pi\displaystyle\int x^2dy$ (about the $y$-axis).

**Where it stalls.**
- The region is turned about the $y$-axis but the curve is $y=f(x)$, and solving for $x$ is ugly.
- The solid has a hole.
- A tank is partly filled.

**The fix.**
1. *About the other axis:* **shells.** $V=2\pi\displaystyle\int x\thinspace y\thinspace dx$. (A thin vertical strip at distance $x$ sweeps a tube of circumference $2\pi x$, height $y$.)
2. *Hole:* washers, $\pi\int(R^2-r^2)$. **Not** $\pi\int(R-r)^2$.
3. *Tank or cap:* put the origin where it makes the radius easy, write (radius)² as a function of the height, and integrate over the height that is filled.
4. *Surface:* $2\pi\int y\thinspace ds$ with $ds=\sqrt{1+y'^2}\thinspace dx$. For a sphere, the area of a zone is $2\pi R\times(\text{height of the zone})$.

**Results worth knowing**

| Solid | Volume | Surface |
|---|---|---|
| sphere, radius $R$ | $\frac43\pi R^3$ | $4\pi R^2$ |
| cone, radius $r$, height $h$ | $\frac13\pi r^2h$ | curved: $\pi r\ell$ |
| cap of a sphere, height $h$ | $\pi h^2\left(R-\frac h3\right)$ | $2\pi Rh$ |
| paraboloid (bowl), radius $r$, height $h$ | $\frac12\pi r^2h$ (half the cylinder) | |

**Worked GATE questions.**

**GATE, CE 2019.** A hemispherical tank of radius 13 m holds water 6 m deep at the centre. Volume of water?
1. Measure $y$ up from the lowest point. The sphere's centre is at height 13.
2. Disc at height $y$: radius² $=13^2-(13-y)^2=26y-y^2$.
3. $V=\pi\displaystyle\int_0^6(26y-y^2)\thinspace dy=\pi\big[13y^2-\tfrac{y^3}3\big]_0^6=\pi(468-72)=$ **$396\pi$**.
Cap formula: $\pi\cdot36\cdot(13-2)=396\pi$ ✓.

**GATE, EC 2017.** Volume of the region $x^2+y^2\le z^3$, $0\le z\le1$. At height $z$ the slice is a disc with radius² $=z^3$. $V=\displaystyle\int_0^1\pi z^3dz=\dfrac\pi4=$ **0.785**.

**GATE, EC 2021 (Aptitude).** A right triangle with both legs 1 is turned about one leg. It is a cone with $r=h=1$: $\frac13\pi r^2h=$ **$\dfrac\pi3$**. (As discs: $\int_0^1\pi(1-y)^2dy$.)

**GATE, EC 2024.** Surface area of the part of a sphere of radius $R$ north of latitude $60^\circ$N. A zone of height $h=R-R\sin60^\circ$. Area $=2\pi Rh=2\pi R^2\left(1-\frac{\sqrt3}2\right)=$ **$(2-\sqrt3)\pi R^2$**.

**The trap.**
- Forgetting to square the radius ($\pi\int y\thinspace dx$), or forgetting $\pi$.
- CE 2019 offers $468\pi$: the $-y^2$ term dropped.
- EC 2024: the flat disc $\pi(R\cos60^\circ)^2$ instead of the curved cap.
- Mixing the axis: about the $y$-axis the radius is $x$.

**Check it.** Compare with a simple solid that contains it. CE 2019: the water sits inside a cylinder of radius $\sqrt{26\cdot6-36}=10.95$ and height 6, volume $720\pi$; a bowl-shaped pool is roughly half of that: $396\pi$ ✓.

## 5.16 Type 16: mean and RMS value of a function

**Recognise it.** "Average value", "mean value", "RMS value", "effective value" of a function or a waveform over an interval or a period.

**The obvious method.**

$$\text{mean}=\frac1{b-a}\int_a^bf\thinspace dx,\qquad\text{RMS}=\sqrt{\frac1{b-a}\int_a^bf^2\thinspace dx}$$

RMS in words, read backwards: **S**quare it, take the **M**ean, then the **R**oot.

**Where it stalls.**
- The square of a sum is long to expand.
- The waveform is given as a picture.

**The fix.**
1. *Sum of a constant and sinusoids of different frequencies:* the cross terms average to zero over a period. So the mean squares **add**:
   $$\text{RMS}^2=A_0^2+\frac{A_1^2}2+\frac{A_2^2}2+\dots$$
2. *Picture:* straight pieces. Mean = (signed area)/(period). For the mean square, a ramp from 0 to $V$ over a time $\tau$ contributes $\dfrac{V^2\tau}3$; a flat part of height $V$ contributes $V^2\tau$.
3. *Same frequency, different phase:* combine into one sinusoid first ($a\sin+b\cos$ has amplitude $\sqrt{a^2+b^2}$), then use rule 1.

Worked questions on waveforms are in 7.1; there are many. A pure-mathematics one:

Mean value of $x^2$ on $[0,3]$ (GATE type): $\frac13\displaystyle\int_0^3x^2dx=$ **3**. RMS of $x$ on $[0,3]$: $\sqrt3$.

**The trap.**
- Dividing by nothing: forgetting $\frac1{b-a}$.
- RMS of $3+4\sin\omega t$ is $\sqrt{9+8}=4.12$. **Not** $3+\frac4{\sqrt2}$, and not 5.
- RMS is never smaller than the magnitude of the mean. If yours is, something is wrong.

**Check it.** $\lvert\text{mean}\rvert\le\text{RMS}\le\text{peak}$.

## 5.17 Type 17: statements, bounds and unknown functions

**Recognise it.** No integral to compute. "Which of the following is always true", "guaranteed to hold", an inequality, or an equation with an unknown $f$ under the integral.

**The obvious method.** Use the properties, not a calculation:
- $m(b-a)\le\displaystyle\int_a^bf\le M(b-a)$ where $m,M$ are the least and greatest values of $f$.
- $\left\lvert\displaystyle\int f\right\rvert\le\displaystyle\int\lvert f\rvert$.
- If $g\ge0$ is continuous and $\displaystyle\int_a^bg=0$, then $g$ is 0 everywhere on $[a,b]$.
- **Mean value theorem for integrals:** a continuous $f$ takes its average value somewhere: $\int_a^bf=f(c)(b-a)$.

**Where it stalls.**
- You cannot tell which statements are "always" true.
- An unknown function is inside the integral.

**The fix.**
1. *"Always true":* test with two or three simple functions, including one that **changes sign** and one constant. One counter-example kills an option.
2. *Unknown $f$ in a quadratic expression:* **complete the square under the integral.**

**Worked GATE questions.**

**GATE, EC 2025.** $f\ge0$ is continuous on $[2,8]$ with maximum $M$ and minimum $m$. For which pairs is $\beta\le\displaystyle\int_2^8f\le\alpha$ guaranteed? (A) $5m,7M$ (B) $6m,5M$ (C) $7m,6M$ (D) $7m,5M$.
1. Width $=8-2=6$. So $6m\le\int\le6M$, and both ends can be reached (a constant function).
2. $\beta$ must be at most $6m$ and $\alpha$ at least $6M$. Since $m,M\ge0$: $5m\le6m$ ✓ and $7M\ge6M$ ✓.
3. Only **(A)**.

**GATE, EC 2025.** $F(\omega)=\displaystyle\int_{-\infty}^\infty f(t)e^{-j\omega t}dt$. Which is always true? $\lvert F(\omega)\rvert\le\displaystyle\int\lvert f(t)e^{-j\omega t}\rvert\thinspace dt=\int\lvert f(t)\rvert\thinspace dt$, because $\lvert e^{-j\omega t}\rvert=1$. Answer **(A)**. The option with $\int f(t)\thinspace dt$ (no modulus) fails for a function that changes sign: $f=t\thinspace e^{-t^2}$ has $\int f=0$ but $F\ne0$.

**GATE, CE 2026.** $f$ is continuous on $[0,2]$ and $\displaystyle\int_0^2f(x)\big[x-f(x)\big]dx=\frac23$. Find $f(1)$.
1. The integrand is $xf-f^2$: a quadratic in $f$. Complete the square: $xf-f^2=\dfrac{x^2}4-\left(f-\dfrac x2\right)^2$.
2. $\displaystyle\int_0^2\frac{x^2}4dx=\frac23$. So $\dfrac23-\displaystyle\int_0^2\left(f-\frac x2\right)^2dx=\dfrac23$.
3. The integral of a square is 0, so the square is 0 everywhere: $f(x)=\dfrac x2$.
4. $f(1)=$ **$\dfrac12$**.

**GATE, CE 2022 (a flawed question).** "$\displaystyle\int\left(x-\frac{x^2}2+\frac{x^3}3-\frac{x^4}4+\dots\right)dx$ is equal to" with options $\frac1{1+x}$, $\frac1{1+x^2}$, $-\frac1{1-x}$, $-\frac1{1-x^2}$ (each + constant). The series is $\ln(1+x)$, and its integral is $(1+x)\ln(1+x)-x+C$. **No option matches.** The options fit the *derivative* of the series, $1-x+x^2-\dots=\frac1{1+x}$, so (A) is what the setters meant. In the exam: recognise the series, see that the options are derivatives, and mark (A).

**The trap.** EC 2025: option (C) uses 7 and 6, mixing up "upper limit minus 1" with the width. And any statement that drops the modulus is false for a sign-changing function.

**Check it.** Try $f=1$ (constant) and one sign-changing function in every option.

---

# 6. Carrying it through without slips

You chose the right method. Now the marks are lost in small steps. These eight habits remove almost all of them.

## 6.1 Change the limits when you change the letter

With $u=g(x)$, the new limits are $g(a)$ and $g(b)$. **Then never go back to $x$.**

$\displaystyle\int_0^2x\thinspace e^{x^2}dx$. Let $u=x^2$, $du=2x\thinspace dx$. Limits: $x=0\to u=0$, $x=2\to u=4$.
$=\frac12\displaystyle\int_0^4e^u\thinspace du=\frac12(e^4-1)$.
**Wrong:** $\frac12\displaystyle\int_0^2e^u\thinspace du=\frac12(e^2-1)$. Old limits with the new letter.

## 6.2 Carry the constant from $du$

$u=3x+1$ gives $dx=\frac{du}3$. $u=x^2$ gives $x\thinspace dx=\frac{du}2$. Write this line **every time**, before the integral sign. The factor $\frac13$ or $\frac12$ is the most common thing dropped, and GATE keeps the answer without it as an option.

## 6.3 Brackets: top minus bottom, with the whole expression

Write $\Big[F(x)\Big]_a^b=\big(F(b)\big)-\big(F(a)\big)$ with **both brackets**.

$\Big[-\cos x\Big]_0^\pi=\big(-\cos\pi\big)-\big(-\cos0\big)=(1)-(-1)=2$.

Two things go wrong here:
- the minus sign of $-\cos x$ meets the minus sign of the subtraction;
- **the bottom limit 0 does not always give 0.** $e^0=1$, $\cos0=1$, $\ln1=0$, $\tan^{-1}0=0$. Check it every time.

## 6.4 By parts with limits

$$\int_a^bu\thinspace dv=\Big[uv\Big]_a^b-\int_a^bv\thinspace du$$

**Evaluate $\big[uv\big]_a^b$ at once**, before you touch the second integral. Otherwise it gets forgotten.

**The table method for polynomial × ($e^{ax}$, $\sin$, $\cos$).** Differentiate the polynomial down a column until it is 0. Integrate the other part down a second column. Multiply along the diagonals with signs $+,-,+,\dots$

$\displaystyle\int x^2e^{-x}\thinspace dx$:

| Sign | Differentiate | Integrate |
|---|---|---|
| $+$ | $x^2$ | $e^{-x}$ |
| $-$ | $2x$ | $-e^{-x}$ |
| $+$ | $2$ | $e^{-x}$ |
| | $0$ | $-e^{-x}$ |

Each row's *Differentiate* entry multiplies the *Integrate* entry **one row below**: $x^2(-e^{-x})-2x(e^{-x})+2(-e^{-x})=-e^{-x}(x^2+2x+2)$.

## 6.5 At infinity, write the limit

$\Big[-e^{-x}(x+1)\Big]_0^\infty$: the top value is $\lim_{x\to\infty}\frac{x+1}{e^x}=0$, because **$e^x$ beats every power of $x$.** The bottom value is $-1$. Answer $0-(-1)=1$.
Useful limits: $x^ne^{-x}\to0$ as $x\to\infty$. $x\ln x\to0$ as $x\to0^+$. $\tan^{-1}(\infty)=\frac\pi2$.

## 6.6 $\ln$ of a ratio

Partial fractions give $\ln\lvert x-1\rvert-\ln\lvert x+1\rvert$. **Combine before putting limits:** $\ln\left\lvert\dfrac{x-1}{x+1}\right\rvert$. Then you subtract two numbers, not four.

## 6.7 Radians, always

Every calculus formula with $\sin$ or $\cos$ assumes **radians**. $\int_0^{90}\sin x\thinspace dx$ in degrees is not 1. Before any trig value on the virtual calculator, look at the **Deg/Rad** switch.

## 6.8 A 10-second sense check

| Check | Example |
|---|---|
| **Sign.** Integrand positive on the interval → answer positive. | $\int_{-1}^1\frac{dx}{x^2}=-2$ is impossible. |
| **Size.** The answer lies between (smallest height × width) and (largest height × width). | $\int_0^1e^{-x^2}dx$ is between $e^{-1}=0.37$ and 1. |
| **Odd/even.** Did a symmetric interval deserve a 0, or a doubling? | |
| **Differentiate back** (indefinite integrals). One line, and it never lies. | $\frac d{dx}(x\ln x-x)=\ln x$ ✓ |
| **Units** in an application. Area in (length)², volume in (length)³. | A volume without $\pi$ from a revolution is suspicious. |

---

# 7. Integration inside EE subjects

GATE EE asks few "pure" integrals. It hides them in Signals, Measurements, Power Electronics and Probability. In the EE papers of 2007-2026 there are about five times as many of these as pure ones. The integral is always easy **if you see the shortcut**; these sections are the shortcuts.

## 7.1 Average and RMS of waveforms (Measurements, Power Electronics, Networks)

**Which meter reads what**

| Meter | Reads |
|---|---|
| PMMC (moving coil) | **average** |
| moving iron, thermocouple, "true RMS" | **RMS** |
| rectifier type ("average reading") | average of $\lvert v\rvert$ (often scaled by 1.11) |

**Values to know** (peak $V_m$)

| Waveform | Average | RMS |
|---|---|---|
| sine | 0 | $\dfrac{V_m}{\sqrt2}$ |
| half-wave rectified sine | $\dfrac{V_m}\pi$ | $\dfrac{V_m}2$ |
| full-wave rectified sine | $\dfrac{2V_m}\pi$ | $\dfrac{V_m}{\sqrt2}$ |
| square wave $\pm V_m$ | 0 | $V_m$ |
| triangular or saw-tooth, $-V_m$ to $V_m$ | 0 | $\dfrac{V_m}{\sqrt3}$ |
| saw-tooth, 0 to $V_m$ | $\dfrac{V_m}2$ | $\dfrac{V_m}{\sqrt3}$ |
| pulse of height $V_m$, on for a fraction $D$ of the period | $DV_m$ | $\sqrt D\thinspace V_m$ |
| $A_0+A_1\sin(\omega t+\dots)+A_2\sin(2\omega t+\dots)$ | $A_0$ | $\sqrt{A_0^2+\frac{A_1^2}2+\frac{A_2^2}2}$ |

**A waveform that is zero for part of the period:** RMS (whole) $=$ RMS (active part) $\times\sqrt{\text{fraction of time active}}$.

**Average power with harmonics.** Average of $v\cdot i$ over a period: **only pairs of the same frequency survive.**

$$P=V_0I_0+\sum_n\frac{V_nI_n}2\cos(\text{phase difference at harmonic }n)$$

($V_n,I_n$ are peak values.) A current harmonic with no voltage partner carries no average power.

**Solved GATE questions**

| Question | Working | Answer |
|---|---|---|
| **EE 2012 (also IN 2012):** PMMC reading; one 20 ms period is a ramp 0 → 10 V in 10 ms, then $-5$ V for 2 ms, then $+5$ V for 8 ms | area $=\frac12(10)(10)-5(2)+5(8)=80$ V·ms; $\div20$ | **4 V** |
| **EE 2014:** saw-tooth 0 → 100 V on a moving iron meter | RMS $=\frac{100}{\sqrt3}$. (50 is the average.) | **57.7 V** |
| **EE 2014:** $V=1+\sin\omega t$ for three cycles, then $-1+\sin\omega t$ for three cycles; moving iron | each part has mean square $1+\frac12$ | **$\sqrt{\frac32}$** |
| **EE 2016:** $v=100+10\sin\omega t-5\sin3\omega t$; (moving iron) − (moving coil) | $\sqrt{100^2+50+12.5}-100$ | **0.312 V** |
| **EE 2017:** mean square of a wave that is 4 for 1 s, $-2$ for 2 s, 0 for 1 s | $\frac{16\cdot1+4\cdot2+0}4$. (Mean **square** is asked: no root.) | **6** |
| **EE 2009:** triangular wave reads 10 V on an average-reading meter; RMS? | mean of $\lvert v\rvert$ is $\frac{V_m}2=10$, so $V_m=20$; RMS $=\frac{V_m}{\sqrt3}$ | **$\frac{20}{\sqrt3}$** |
| **EE 2026:** triangular $i_L$ from $-5$ A to $+5$ A in 10 µs and back in 10 µs; S1 carries it only in the first half; RMS in S1 | active part: $\frac5{\sqrt3}$; times $\sqrt{\frac12}$ | **2.04 A** |
| **IN 2008:** $-6\sqrt2\sin100\pi t+6\sqrt2\cos(300\pi t+\frac\pi4)+6\sqrt2$ on a true RMS meter | $\sqrt{72+36+36}$ | **12 A** |
| **IN 2009:** RMS of $3+2\sin t\cos2t$ | change it: $2\sin t\cos2t=\sin3t-\sin t$. $\sqrt{9+\frac12+\frac12}$ | **$\sqrt{10}$** |
| **IN 2024:** RMS of $4+30\cos t-20\sin t+15\cos3t-10\sin3t$ | same frequency first: amplitudes² are $1300$ and $325$. $\sqrt{16+650+162.5}$ | **28.8 A** |
| **IN 2017:** PMMC; ramp 0 → 1 A in 1 ms, then $-1$ A for 1 ms | $\frac{0.5-1}2$ | **−0.25 A** |
| **EC 2014:** ramp 0 → 1 over the first half period, then 0 | mean square $=\frac13\cdot\frac12$ | **0.408** |
| **EC 2017:** average of a half-wave rectified sine of peak 10 V | $\frac{V_m}\pi$ | **3.18 V** |
| **EE 2021:** full-wave rectified sine, and the same clipped flat at $0.707V_m$ between $\frac\pi4$ and $\frac{3\pi}4$. Ratio of RMS values | mean squares: $\frac{V_m^2}2$, and $\frac{V_m^2}\pi\left[2\int_0^{\pi/4}\sin^2+\frac\pi2\cdot\frac12\right]=V_m^2\left(\frac12-\frac1{2\pi}\right)$ | **1.21** |

| Question (average power) | Working | Answer |
|---|---|---|
| **EE 2012 (also IN 2012):** $v=E_1\sin\omega t+E_3\sin3\omega t$, $i=I_1\sin(\omega t-\phi_1)+I_3\sin(3\omega t-\phi_3)+I_5\sin5\omega t$ | same-frequency pairs only | **$\frac12[E_1I_1\cos\phi_1+E_3I_3\cos\phi_3]$** |
| **EE 2016:** $v=100\sin\omega t$, $i=10\sin(\omega t-60^\circ)+2\sin3\omega t+5\sin5\omega t$ | $\frac12\cdot100\cdot10\cos60^\circ$ | **250 W** |
| **EE 2018:** $v=5-10\cos(\omega t+60^\circ)$, $i=5+X\cos\omega t$, average power 0 | $25-\frac12\cdot10\cdot X\cos60^\circ=0$ | **$X=10$** |
| **EE 2019:** $v=-170\sin(377t-\frac\pi6)$, $i=8\cos(377t+\frac\pi6)$ | product-to-sum: $-1360\cdot\frac12\sin(-\frac\pi3)$ | **588.9 W** |
| **EE 2026:** $v=V_m\sin\omega t$, $i=I_m\sin(\omega t-\theta)$, average over a **half** cycle | $\sin x\sin(x-\theta)=\frac12[\cos\theta-\cos(2x-\theta)]$; the second term still completes a full cycle in half a period | **$\frac{V_mI_m}2\cos\theta$** |
| **IN 2024:** $v=95+200\cos(120\pi t)+90\cos(360\pi t-60^\circ)$, $i=4\cos(120\pi t-60^\circ)+1.5\cos(240\pi t-75^\circ)$ | only 60 Hz is common: $\frac12\cdot200\cdot4\cos60^\circ$ | **200 W** |

**EE 2020 (a statement).** If $y=kx$, then $y_{avg}=k\thinspace x_{avg}$ and $y_{rms}=\lvert k\rvert\thinspace x_{rms}$. The key says "$y_A=kx_A$; $y_R=kx_R$", which is exact for $k\ge0$.

**Traps.** Average for RMS (EE 2014: 50 V). Adding RMS values directly ($3+\frac4{\sqrt2}$). Forgetting the dead part of the period (EC 2014: 0.577). Taking the root when "mean square" is asked (EE 2017). Multiplying a voltage harmonic with a current harmonic of another frequency (EE 2012, option B).

## 7.2 Energy and power of a signal (Signals)

$$E=\int_{-\infty}^\infty\lvert x(t)\rvert^2dt,\qquad P=\frac1T\int_0^T\lvert x(t)\rvert^2dt\ \ (\text{periodic})$$

| Shortcut | Statement |
|---|---|
| straight piece from height $p$ to height $q$ over a width $w$ | $\int x^2=\dfrac w3(p^2+pq+q^2)$ |
| $Ae^{-at}u(t)$ | $E=\dfrac{A^2}{2a}$ |
| $x(t)\to A\thinspace x(at+b)$ | $E\to\dfrac{A^2}{\lvert a\rvert}E$. **Shift and flip change nothing** |
| Parseval | $\displaystyle\int\lvert x\rvert^2dt=\frac1{2\pi}\int\lvert X(\omega)\rvert^2d\omega=\int\lvert X(f)\rvert^2df$ |
| periodic: $A_0+\sum A_n\cos(n\omega t+\dots)$ | $P=A_0^2+\sum\dfrac{A_n^2}2$ |

| Question | Working | Answer |
|---|---|---|
| **EE 2018:** $x=(t-1)u(t-1)-(t-2)u(t-2)-(t-3)u(t-3)+(t-4)u(t-4)$ | draw it: ramp up on $(1,2)$, flat 1 on $(2,3)$, ramp down on $(3,4)$: $\frac13+1+\frac13$ | **$\frac53$** |
| **EE 2024:** energy of $2x(2t-1)$ is $cE$ | $\frac{2^2}2$ | **2** |
| **EE 2025:** $\frac1T\int_0^T\lvert x\rvert^2$ for $x=1+2\cos2\pi t+2\cos4\pi t+2\cos6\pi t$ | $1+3\cdot\frac42$ | **7** |
| **EE 2010:** $x$ is a unit pulse from $-1$ to 1; $\int\lvert X(\omega)\rvert^2d\omega$ | $2\pi\int x^2dt=2\pi\cdot2$ | **$4\pi$** |
| **EC 2015:** power of $g(t)=x\left(\frac{t-1}2\right)$; $x=-3t$ on $(-1,1)$, 0 on $(1,2)$, period 3 | scaling the time axis does not change average power: $\frac13\int_{-1}^19t^2dt$ | **2** |
| **EC 2017:** step input to $h=2\delta(t+2)-3\delta(t+1)+\delta(t-2)$; energy of the output | $y=2u(t+2)-3u(t+1)+u(t-2)$: 2 on $(-2,-1)$, $-1$ on $(-1,2)$, 0 after: $4\cdot1+1\cdot3$ | **7** |
| **EC 2020:** $x$ through $(-1,0),(0,1),(1,3),(2,1),(3,0)$; $\int\lvert X(\omega)\rvert^2d\omega$ | $\int x^2=\frac13+\frac{13}3+\frac{13}3+\frac13=\frac{28}3$; times $2\pi$ | **58.64** |
| **EC 2026:** $x=2$ on $[0,1)$; ratio $E[x(t)]/E[3x(-3t+5)]$ | $\frac1{9/3}$ | **$\frac13$** |
| **EC 2016:** energy of $\frac{\sin4\pi t}{4\pi t}$ | spectrum is a rectangle of height $\frac14$, width 4 Hz: $\frac1{16}\cdot4$ | **0.25** |
| **EC 2023:** white noise, $\frac{N_0}2=\frac12$... power out of $h=e^{-t}u(t)$ | $\frac{N_0}2\int h^2dt=\frac12\int_0^\infty e^{-2t}dt$ | **0.25** |

**Traps.** Forgetting $2\pi$ in Parseval (EE 2010 offers 2 and 4; EC 2020: 9.33). Forgetting that time compression divides the energy (EE 2024: 4; EC 2026: $\frac19$). Cross terms: none survive for different harmonics.

## 7.3 Fourier coefficients (Signals, Power Electronics, Maths)

$$a_0=\frac1T\int_Tf\ (\text{the average}),\qquad a_n=\frac2T\int_Tf\cos n\omega t\thinspace dt,\qquad b_n=\frac2T\int_Tf\sin n\omega t\thinspace dt$$

*(Some books, and some GATE questions, write the constant term as $\frac{a_0}2$. Then $a_0$ is twice the average. Read the question's own formula.)*

**Symmetry does most of the work. Check it before any integral.**

| The function is | Then |
|---|---|
| even, $f(-t)=f(t)$ | only cosines (and the constant): $b_n=0$ |
| odd, $f(-t)=-f(t)$ | only sines: $a_0=a_n=0$ |
| half-wave symmetric, $f(t+\frac T2)=-f(t)$ | only **odd** harmonics |
| average 0 | $a_0=0$ |

Square wave $\pm A$ (odd): $\dfrac{4A}\pi\left[\sin\omega t+\dfrac{\sin3\omega t}3+\dfrac{\sin5\omega t}5+\dots\right]$.

| Question | Working | Answer |
|---|---|---|
| **EE 2014:** constant term of $g(x)=x-[x]$ | the average of a saw-tooth 0 → 1 | **0.5** |
| **EE 2019:** $f=A\sin t$ on $[0,\pi]$, 0 on $(\pi,2\pi)$; $a_1,b_1$ | $b_1=\frac1\pi\int_0^\pi A\sin^2t\thinspace dt=\frac A2$; $a_1=\frac1\pi\int_0^\pi A\sin t\cos t\thinspace dt=0$ | **$a_1=0$, $b_1=\frac A2$** |
| **EE 2010, IN 2016:** second (tenth) harmonic of a square wave | half-wave symmetric: no even harmonics | **0** |
| **EE 2026:** odd square wave $\pm k$; $a_3+b_3=\frac2{3\pi}$ | $a_3=0$, $b_3=\frac{4k}{3\pi}$ | **$k=\frac12$** |
| **IN 2010:** $a_0$; $f$ runs 1 → 1.5 on $(0,\pi)$ and $-1$ → $-1.5$ on $(\pi,2\pi)$ | the two halves average $+1.25$ and $-1.25$ | **0** |
| **IN 2022:** $f=-1-x$ on $[-1,0)$, $1-x$ on $(0,1]$ | $f(-x)=-f(x)$: odd | **only sines** |
| **CE 2020:** $x-x^2$ on $[-\pi,\pi]$, constant term written $\frac{a_0}2$; $a_0$ | $\frac1\pi\int_{-\pi}^\pi(x-x^2)\thinspace dx$; the odd part $x$ dies: $-\frac2\pi\cdot\frac{\pi^3}3$ | **−6.58** |
| **CE 2022:** $\cos^4x=\sum f_n\cos nx$; $f_4+f_5$ | no integral: $\cos^4x=\frac38+\frac12\cos2x+\frac18\cos4x$ | **0.125** |
| **CE 2023:** $px^4+qx^5$ on $[-L,L]$, with $a_n$ on the **sines** | sines pick the odd part ($q$), cosines the even part ($p$) | **(B), (C)** |
| **CE 2025:** $2k$ on $(-1,1)$, 0 on the rest of $(-2,2)$, period 4 | even: cosines. Constant = average $=k$. $a_n=\frac{4k}{n\pi}\sin\frac{n\pi}2$ | **(C)** |
| **CE 2026:** $-1$ on $(-\pi,0)$, $+1$ on $(0,\pi)$ | odd square wave | **$\frac4\pi[\sin x+\frac{\sin3x}3+\dots]$** |
| **EC 2010:** which series: an even wave, $A$ for half the period and $-2A$ for the other half | even: cosines; constant $=\frac{A-2A}2=-\frac A2$ | **(C)** |
| **EC 2026:** $x(t+\frac T2)=-x(t)$ | split the coefficient integral into two halves; they cancel for even $n$ | **$a_{2m}=0$** |

**Orthogonality** ("are these two signals orthogonal?" means: is $\int f_1f_2\thinspace dt=0$?)

| Question | Working | Answer |
|---|---|---|
| **EC 2007:** three staircase signals on thirds of $[0,T]$: $(2,0,-2)$, $(1,-1,2)$, $(1,-3,1)$ | constant pieces: a dot product. $f_1\cdot f_3=2+0-2=0$ | **$f_1$ and $f_3$** |
| **EC 2017:** smallest $T$ making $5\cos(20000\pi t)$ and $5\cos(22000\pi t)$ orthogonal on $[0,T]$ | $\int_0^T\cos a\cos b=\frac12\left[\frac{\sin2000\pi T}{2000\pi}+\frac{\sin42000\pi T}{42000\pi}\right]$; both vanish at $2000\pi T=\pi$ | **0.5 ms** |
| **EC 2026:** $\cos2\pi nt$ and $2\sin4\pi nt$ | orthogonal over a full period $\frac1n$; energies $\frac1{2n}$ and $\frac2n$, not 1; over $\frac1{2n}$ the integral is $\frac4{3\pi n}\ne0$ | **(A), (C), (D)** |

**Traps.** $a_0$ versus $\frac{a_0}2$ (CE 2020: $-3.29$ is half). The average $\frac A\pi$ offered as $b_1$ (EE 2019). A formula for odd harmonics used on an even harmonic (IN 2016).

## 7.4 Convolution (Signals)

$$y(t)=x(t)*h(t)=\int_{-\infty}^\infty x(\tau)\thinspace h(t-\tau)\thinspace d\tau$$

*In words:* flip one signal, slide it by $t$, multiply, and take the area of the overlap.

**Five facts that answer most questions without the integral**

| Fact | Statement |
|---|---|
| with an impulse | $x(t)*\delta(t-a)=x(t-a)$: just a shift |
| with a step | $x(t)*u(t)=\displaystyle\int_{-\infty}^tx(\tau)\thinspace d\tau$: a **running integral**. So step response $=\int_0^th$ |
| shifts add | $x(t-a)*h(t-b)=y(t-a-b)$ |
| **area** | area of $y$ = (area of $x$) × (area of $h$) |
| constant input $c$ | output $=c\times$ (area of $h$) = $c\times$ DC gain |
| widths add | pulses of width $a$ and $b$ give a result of width $a+b$; two equal rectangles give a triangle |

Results: $u*u=t\thinspace u(t)$. $u*t\thinspace u(t)=\frac{t^2}2u(t)$. $e^{-at}u*u=\frac{1-e^{-at}}au(t)$. $e^{-at}u*e^{-bt}u=\frac{e^{-at}-e^{-bt}}{b-a}u(t)$.

| Question | Working | Answer |
|---|---|---|
| **EE 2011:** $e^{-t}*e^{-2t}$ (both for $t>0$) | $\int_0^te^{-\tau}e^{-2(t-\tau)}d\tau=e^{-2t}(e^t-1)$ | **$e^{-t}-e^{-2t}$** |
| **EE 2011:** $h=e^{-t}+e^{-2t}$; step response | $\int_0^th=(1-e^{-t})+\frac12(1-e^{-2t})$ | **$(1.5-e^{-t}-0.5e^{-2t})u(t)$** |
| **EE 2013 (also EC, IN 2013):** $h=t\thinspace u(t)$, input $u(t-1)$ | step response $\frac{t^2}2$, delayed by 1 | **$\frac{(t-1)^2}2u(t-1)$** |
| **EE 2013 (also EC, IN 2013):** $h=\delta(t-1)+\delta(t-3)$; step response at $t=2$ | $u(t-1)+u(t-3)$ at 2 | **1** |
| **EE 2007:** $u(t+1)*r(t-2)$ | $u*r=\frac{t^2}2u(t)$; shifts: $-1+2=1$ | **$\frac12(t-1)^2u(t-1)$** |
| **EE 2015:** peak of $g*g$, $g$ a unit rectangle on $(0,1)$ | triangle on $(0,2)$; peak = full overlap $=1$ | **1** |
| **EE 2023:** $x$ = rectangle on $(-1,1)$; $y$ = line from $-2$ at $t=1$ to $+2$ at $t=5$; where is $x*y$ largest? | $z(t)=\int_{t-1}^{t+1}y$: a window of width 2. Largest when it sits on the most positive part, $(3,5)$ | **$t=4$** |
| **EE 2025:** $\int(x_1*x_2)\thinspace dt$; areas of $x_1,x_2$ are $1.5$ and $1$ | product of areas | **1.5** |
| **EE 2015:** impulse response $e^{-2t}(\sin5t+\cos5t)$; DC gain | $\int_0^\infty h=\frac5{29}+\frac2{29}$ | **0.241** |
| **EC 2011:** $[e^{-2t}u(t)+\delta(t-6)]*u(t)$ | running integral: $\frac12(1-e^{-2t})u(t)+u(t-6)$ | **(D)** |
| **EC 2014:** $h=3$ on $[0,3]$; constant input 5 | $5\times9$ | **45** |
| **EC 2022:** $e^{-t}u(t)*[u(t)-u(t-2)]$ as $t\to\infty$ | for $t>2$: $\int_{t-2}^te^{-\tau}d\tau=e^{-t}(e^2-1)\to0$ | **0** |
| **EC 2023:** area of $x_1*x_2$; $x_1$ has area 3; $x_2$ = impulse 1, pulse of area 2, impulse 2 | $3\times5$ | **15** |
| **IN 2007:** $[\delta(t+1)-\delta(t-1)]*h$, $h$ a triangle on $(0,4)$ | $h(t+1)-h(t-1)$ | **(D)** |
| **IN 2021:** $e^{-3t}u(t)*u(t+3)$ as $t\to\infty$ | the whole area of $e^{-3t}u$ | **0.33** |

**Traps.** Multiplying instead of convolving (EE 2011: $e^{-3t}$). Shifting only the limits and not the function (EE 2013: $\frac{t^2-1}2$). A pulse input is **not** a step: the output of a stable system returns to 0 (EC 2022: 0.9 or 1).

## 7.5 Probability densities (Maths, Communications)

A density $f(x)$ is a function whose **total area is 1**. Everything is an integral:

| Quantity | Integral |
|---|---|
| total | $\int f\thinspace dx=1$ (this finds an unknown constant) |
| $P(a<X<b)$ | $\int_a^bf\thinspace dx$ |
| mean $E[X]$ | $\int x\thinspace f\thinspace dx$ |
| $E[g(X)]$ | $\int g(x)\thinspace f\thinspace dx$ |
| variance | $\int x^2f\thinspace dx-(\text{mean})^2$ |
| CDF | the running integral $\int_{-\infty}^xf$ |

| Density | Mean | Variance | Useful |
|---|---|---|---|
| uniform on $[a,b]$: $\frac1{b-a}$ | $\frac{a+b}2$ | $\frac{(b-a)^2}{12}$ | probability = length ratio |
| exponential $\lambda e^{-\lambda x}$, $x\ge0$ | $\frac1\lambda$ | $\frac1{\lambda^2}$ | $P(X>a)=e^{-\lambda a}$ |
| normal | $\mu$ | $\sigma^2$ | half the area on each side of $\mu$ |

| Question | Working | Answer |
|---|---|---|
| **EE 2008:** $E\lbrace X^3\rbrace$, $X$ uniform on $(0,1)$ | $\int_0^1x^3dx$. (Not the cube of the mean.) | **$\frac14$** |
| **EE 2011:** RMS of a signal uniform on $(-a,a)$ | $\sqrt{\int_{-a}^a\frac{x^2}{2a}dx}$ | **$\frac a{\sqrt3}$** |
| **EE 2013, IN 2013:** $f=e^{-x}$; $P(X>1)$ | $e^{-1}$ | **0.368** |
| **EE 2014:** $f=0.2$ for $\lvert x\rvert\le1$, $0.1$ for $1<\lvert x\rvert\le4$; $P(0.5<X<5)$ | $0.2(0.5)+0.1(3)$ | **0.4** |
| **EE 2014:** $f=kx^2$ on $[1,2]$ | $\frac{7k}3=1$ | **0.43** |
| **EE 2015:** $f=a+bx$ on $(0,1)$, $E[X]=\frac23$; $P(X<0.5)$ | $a+\frac b2=1$ and $\frac a2+\frac b3=\frac23$: $a=0,b=2$. $\int_0^{0.5}2x\thinspace dx$ | **0.25** |
| **EE 2016:** $f=\frac32e^{-3x}u(x)+ae^{4x}u(-x)$ | right half has area $\frac12$, so $\frac a4=\frac12$ | **$a=2$, $P(X\le0)=\frac12$** |
| **EE 2017:** signal green 2 min, red 3 min; arrival uniform; expected wait | $\frac15\int_0^3r\thinspace dr$ | **0.9 min** |
| **EE 2022:** $f=ae^{-2\lvert x\rvert}$ | even: $2a\cdot\frac12=1$ | **1** |
| **IN 2007:** $f=\frac15e^{-x/5}$; $P(X>5)$ | $e^{-1}$ | **$\frac1e$** |
| **IN 2008:** variance of uniform on $(2,10)$ | $\frac{8^2}{12}$ | **$\frac{16}3$** |
| **IN 2014:** $f=\frac{e^{-x/2}}K$ on $[0,\infty)$ | $\int_0^\infty e^{-x/2}dx=2$ | **$K=2$** |
| **IN 2015:** $f=e^{-x}$; $E[e^{3X/4}]$ | $\int_0^\infty e^{-x/4}dx$ | **4** |
| **IN 2019:** $p=\frac A{x^\mu}$ on $[1,\infty)$, $\mu>1$ | $\frac A{\mu-1}=1$ | **$A=\mu-1$** |
| **IN 2024:** $f=e^{-x}$; $P(X>2)$ | $e^{-2}$ | **0.135** |
| **CE 2008:** $f=x^2$ on $[-1,1]$; $P(-\frac13\le x\le\frac13)$ in percent | $\int x^2=\frac2{81}$. (This $f$ has total area $\frac23$, a flaw in the paper.) | **2.47** |
| **CE 2013:** $f=\lambda(x-1)(2-x)$ on $[1,2]$ | shift $u=x-1$: $\lambda\int_0^1u(1-u)\thinspace du=\frac\lambda6$ | **6** |
| **CE 2014:** $f=\frac15$ on $[0,5]$; $P(2<E<4)$ | $\frac25$ | **0.4** |
| **CE 2015:** $f=\frac x4(4-x^2)$ on $[0,2]$; mean | $\frac14\int_0^2(4x^2-x^4)\thinspace dx=\frac14\left(\frac{32}3-\frac{32}5\right)$ | **1.067** |
| **CE 2016:** $f=0.25$ on $[1,5]$; $P(X\le4)$ | $0.25\times3$ | **$\frac34$** |
| **CE 2016:** triangle density (peak at 0) and V-shaped density on $[-a,a]$ | both even: means 0. Variances $\frac{a^2}6$ and $\frac{a^2}2$ | **same mean, different variance** |
| **CE 2017:** $f=a+bx$ on $[0,1]$ valid for which pair? | $a+\frac b2=1$ | **$a=0.5,b=1$** |
| **CE 2018:** three ramps 0 → $h$, 0 → $2h$, 0 → $3h$, each of base 1 | $\frac h2+h+\frac{3h}2=1$ | **$h=\frac13$** |
| **CE 2019:** uniform between $x$ and $y$ | height × width = 1 | **$\frac1{y-x}$** |
| **CE 2025:** 30% trucks uniform on $(30,60)$, 70% cars uniform on $(40,80)$; percent above 50 | $0.3\cdot\frac{10}{30}+0.7\cdot\frac{30}{40}$ | **62.5** |
| **EC 2008:** triangular density on $[-1,1]$; shape of the CDF | running integral: rises slowly, fastest at 0, then flattens: S-shape through $\frac12$ at 0 | **(A)** |
| **EC 2014:** $f=2e^{-2x}$; threshold for equal halves | $1-e^{-2a}=\frac12$ | **0.347** |

**Traps.** $P(X>a)$ versus $P(X<a)$ (0.368 or 0.632). One side only for a density with $\lvert x\rvert$. $E[X^3]\ne(E[X])^3$. A lower limit that is not 0 (CE 2016).

## 7.6 An impulse under the integral (Signals)

$$\int_a^bf(t)\thinspace\delta(t-t_0)\thinspace dt=f(t_0)\ \text{if }a<t_0<b,\ \text{else }0;\qquad\delta(at-b)=\frac1{\lvert a\rvert}\delta\left(t-\frac ba\right)$$

No integration: **put $t_0$ into the rest of the integrand.** Two things to check: is $t_0$ inside the limits, and is there a number multiplying $t$ inside $\delta$?

| Question | Working | Answer |
|---|---|---|
| **EE 2016:** $\int_{-\infty}^\infty e^{-t}\delta(2t-2)\thinspace dt$ | $\delta(2t-2)=\frac12\delta(t-1)$ | **$\frac1{2e}$** |
| **EE 2025:** $\int x(t)\delta(t+3)\thinspace dt$, $x=-t^2$ on $(-4,4)$ | $x(-3)=-9$ | **−9** |
| **IN 2010:** $\int\delta(t-\frac\pi6)\thinspace6\sin t\thinspace dt$ | $6\sin\frac\pi6$ | **3** |
| **IN 2011:** $\frac1{\sqrt{2\pi}}\int t^2e^{-t^2/2}\delta(1-2t)\thinspace dt$ | $\delta(1-2t)=\frac12\delta(t-\frac12)$: $\frac12\cdot\frac14e^{-1/8}$ | **$\frac1{8\sqrt{2\pi}}e^{-1/8}$** |
| **IN 2018:** $\int_0^52x(t-3)\delta(t-4)\thinspace dt$, $x=1$ for $\lvert t\rvert\le2$ | $2x(1)$ | **2** |

**Trap.** The scaling factor $\frac1{\lvert a\rvert}$ (IN 2011 offers the answer without it).

## 7.7 "The value at zero is the area" and other one-line integrals

| Idea | Statement |
|---|---|
| Fourier transform at $\omega=0$ | $X(0)=\int x(t)\thinspace dt$: the area of the signal |
| signal at $t=0$ | $x(0)=\dfrac1{2\pi}\int X(\omega)\thinspace d\omega$ |
| largest $\lvert X(\omega)\rvert$ for $x\ge0$ | it is $X(0)$ |
| DC gain | $H(0)=\int h(t)\thinspace dt$ |
| capacitor | $v=\dfrac1C\int i\thinspace dt$; charge $=\int i\thinspace dt$ |
| energy | $\int v\thinspace i\thinspace dt$ |
| potential | $V_B-V_A=-\int_A^BE\thinspace dx$ |

| Question | Working | Answer |
|---|---|---|
| **EE 2021:** largest $\lvert X(\omega)\rvert$ for the triangle $1-\lvert t\rvert$ | area of the triangle | **1** |
| **EE 2025:** $h(0)$ for an ideal low-pass filter, $\lvert\omega\rvert\le200\pi$ | $\frac1{2\pi}\cdot400\pi$ | **200** |
| **EE 2012 (also IN 2012):** $H=\frac{2\cos\omega\sin2\omega}\omega$; $h(0)$ | $2\cos\omega\sin2\omega=\sin3\omega+\sin\omega$; each $\int_{-\infty}^\infty\frac{\sin a\omega}\omega d\omega=\pi$; $\frac{2\pi}{2\pi}$ | **1** |
| **IN 2020:** $X(j0)$ for $e^{-\lvert t\rvert}$ | $2\int_0^\infty e^{-t}dt$ | **2** |
| **IN 2013:** unit step into $\frac1s$ | $\int_0^t1\thinspace d\tau$ | **$t\thinspace u(t)$** |
| **IN 2016:** 8 A for 1 s into a 1 F capacitor | area of the pulse ÷ C | **8 V** |
| **IN 2024:** current density $J=ks^2$ in a wire of radius $a$ | rings: $\int_0^aks^2\cdot2\pi s\thinspace ds$ | **$\frac{\pi ka^4}2$** |
| **EC 2009:** a battery delivers 2 A for 10 min while its voltage falls linearly from 12 V to 10 V | $2\times$ (area under $v$) $=2\cdot11\cdot600$ J | **13.2 kJ** |
| **EC 2014:** $E$ rises linearly from 20 to 40 kV/cm over 5 µm; $\psi_B-\psi_A$ | minus the trapezium: $-30\thinspace\text{kV/cm}\times5\times10^{-4}$ cm | **−15 V** |
| **EE 2016:** switch turn-on: 600 V while $i$ ramps 0 → 150 A in 1 µs; then 100 A while $v$ ramps 600 → 0 in 1 µs | two triangles of $v\cdot i$: $45+30$ mJ | **75 mJ** |

---

# 8. Stuck? What to do next

Go down this ladder. Move on after 30 seconds at any step.

**Step 1. Read the question again, slowly.** Most "impossible" integrals are misread ones. Check four things:
- the **limits** (is it $0$ to $\pi$ or $0$ to $\frac\pi2$? $-a$ to $a$? does one limit contain $x$?),
- the **letter after $d$** (in $\int\sin(t-\tau)\cos\tau\thinspace d\tau$ the $t$ is a constant),
- what is **asked** (the integral, its derivative, an area, a mean, an RMS, "converges or not"),
- the **units and the rounding** in a NAT question.

**Step 2. Name the type** with the table in Part 0. If two types fit (a product on a symmetric range), the property comes first: it is cheaper than the calculation.

**Step 3. Ask whether you can avoid integrating.** Symmetry (5.5), King's rule (5.6), a periodic integrand (5.8), a known table value (2.4), geometry (a triangle, a semicircle), Leibniz (5.11). Many of the definite integrals in Part 11 need no antiderivative at all.

**Step 4. Change it** with one move from Part 4: split, add and subtract, complete the square, lower the power, flip the variable.

**Step 5. Switch method.** If one method stalls after two lines, do not push. Use this table.

| This stalls | Switch to |
|---|---|
| substitution leaves an $x$ behind | write the left-over $x$ in terms of $u$; if that fails, by parts |
| by parts makes the integral worse | swap $u$ and $dv$ (ILATE) |
| by parts goes round in a circle | good: call the integral $I$ and solve for it (Move 9) |
| partial fractions: the bottom has no real factors | complete the square → $\tan^{-1}$ |
| partial fractions: top degree ≥ bottom degree | divide first, or add and subtract (Move 2) |
| $\sin^2$, $\cos^2$, $\sin^4$ will not integrate | half-angle formulas; Wallis if $0$ to $\frac\pi2$ |
| no antiderivative exists ($e^{-x^2}$, $\frac{\sin x}x$, $\sqrt{\tan x}$ pieces) | it must be a property question: King's rule, symmetry, a table value, or Leibniz |
| a modulus or $[x]$ | cut the range; never integrate through the corner |
| the limits are $-\infty$ to $\infty$ | even/odd first, then Gamma or Gaussian |
| the formula gives a negative value for a positive integrand | the integrand blows up inside the range: improper (5.10) |
| the area comes out negative or zero | curves cross inside the range: split at the crossing |
| a volume about the $y$-axis is hard with discs | shells: $2\pi\int x\thinspace y\thinspace dx$ |
| Fourier coefficient by parts is long | symmetry (even: no $b_n$; odd: no $a_n$), then orthogonality |

**Step 6. Use the options.**
- *Indefinite integral:* **differentiate each option.** The one that gives back the integrand is right. This always works and needs no method.
- *Definite integral with number options:* estimate. The integral lies between (smallest value × width) and (largest value × width). Often only one option is in that band.
- *Letters in the options:* put easy numbers for the letters ($a=1$, $n=1$ or $n=2$) and test each option.
- *Sign:* a positive integrand cannot give a negative or zero answer. An odd integrand on $[-a,a]$ must give 0.

**Step 7. Check or find it on the virtual calculator** with the three-point rule of 9.3. For a NAT question this alone often gives the answer to 2 decimals.

**Step 8. When to stop.**
- **NAT and MSQ have no negative marks.** Always enter your best estimate, even a rough three-point value.
- **MCQ:** a wrong answer costs $\frac13$ mark (1-mark question) or $\frac23$ mark (2-mark question). If you have removed two options, guess: the odds are in your favour. If you have removed none, leave it.
- A 1-mark integral that has taken 3 minutes is the wrong method. Mark it for review and move on.

**Common wrong answers, and what caused them.**

| Your answer is | You probably |
|---|---|
| twice or half the right one | lost the constant from $du$ (6.2), or forgot the 2 from the even rule |
| right size, wrong sign | swapped the limits, or lost the minus in $\int\sin=-\cos$ |
| 0, when the integrand is positive somewhere | integrated through a modulus, or used "odd" on a function that is even |
| the old limits in the new letter | did not change the limits after substituting (6.1) |
| off by the factor $b-a$ | gave the integral when the mean was asked, or the reverse (5.16) |
| the mean square instead of the RMS | forgot the last square root |
| a finite number, and the key says "diverges" | used the formula across a point where the integrand blows up (5.10) |
| $\pi$ times too big or too small | disc formula without $\pi$, or area asked and volume given |
| in degrees | calculator in Deg mode (9.3) |

---

# 9. Traps, exam tactics and the calculator check

## 9.1 The traps GATE uses

1. **A blow-up hidden inside the range.** $\int_{-1}^1\frac{dx}{x^2}$ is not $-2$; it does not exist. (CE 2023 asked exactly this.)
2. **Limits not changed after substitution.** The answer with the old limits is a favourite wrong option.
3. **The missing constant.** $\int e^{-2x}dx$ offered as $e^{-2x}$, $-e^{-2x}$, $-\frac12e^{-2x}$.
4. **Area versus integral.** "Area bounded by $y=\sin x$ and the $x$-axis from 0 to $2\pi$" is 4, the integral is 0. Both are options.
5. **Distance versus displacement.** Distance is $\int\lvert v\rvert dt$ (EE 2014 Set 3, Q.2).
6. **Mean versus mean square versus RMS.** All three are offered (7.1).
7. **Odd and even mixed up.** $x\sin x$ is **even** (odd × odd). $x\cos x$ is odd.
8. **The value at a point picked by an impulse that lies outside the limits.** Then the answer is 0 (7.6).
9. **A sum that looks like a series but is an integral**, and the reverse (5.12).
10. **$\Gamma(n)$ versus $n!$.** $\int_0^\infty x^4e^{-x}dx=\Gamma(5)=4!=24$, not $5!$.
11. **The Gaussian with a scale.** $\int_{-\infty}^\infty e^{-ax^2}dx=\sqrt{\frac\pi a}$: the $a$ goes under the root, at the bottom.
12. **A statement that is true only for continuous or positive $f$.** Test with a function that changes sign (5.17).
13. **Radius versus diameter, and which axis**, in volumes of revolution (5.15).
14. **Rounding.** "Round off to 2 decimal places" with $\pi$ kept as 3.14 gives a third-digit error. Keep the calculator's $\pi$.

## 9.2 Time

- 1 mark: 60 to 90 seconds. If you are integrating by parts twice in a 1-mark question, you missed a property.
- 2 marks: up to 3 minutes. Area and volume questions: spend the first 30 seconds on the sketch.
- **MSQ:** test each statement on its own with a simple function.
- **NAT:** no options to warn you. Do the three-point check before you enter the number.

## 9.3 The three-point check on the virtual calculator

The GATE virtual calculator has **no integrate key**. But three values of the integrand give a very good estimate:

$$\int_a^bf(x)\thinspace dx\approx\frac{b-a}6\Big[f(a)+4f(m)+f(b)\Big],\qquad m=\frac{a+b}2$$

(This is Simpson's rule with one section. It is exact for every polynomial up to degree 3.)

**How to use it.**
1. Put the calculator in **Rad** mode if there is any sine, cosine or tangent. The integral formulas are true only in radians.
2. Compute $f$ at the left end, the middle and the right end. Write the three numbers down.
3. Add: first + 4 × middle + last. Multiply by $\frac{b-a}6$.

*Example 1.* $\int_0^1xe^x\thinspace dx$ (exact value 1). $f(0)=0$, $f(0.5)=0.8244$, $f(1)=2.7183$. Estimate $=\frac16(0+3.2974+2.7183)=1.0026$. ✓

*Example 2.* $\int_0^\pi x\sin x\thinspace dx$ (exact value $\pi=3.1416$). One section: $\frac\pi6\big(0+4\cdot\frac\pi2\cdot1+0\big)=3.29$. Good enough to pick an option. For two decimals, cut the range into two sections and add: $[0,\frac\pi2]$ gives $0.9928$, $[\frac\pi2,\pi]$ gives $2.1560$, total **3.149**.

**Rule of thumb.** One section separates options that differ by 10%. Two sections usually give 2 decimals. Use more sections where the curve bends more.

**Infinite range.** Cut it where the integrand is tiny: $e^{-x}$ is below $0.001$ after $x=7$ and $e^{-x^2}$ after $x=2.7$. Then use two or three sections on the finite piece. *Example:* $\int_0^\infty xe^{-x}dx$ (exact 1) with sections $[0,2]$, $[2,4]$, $[4,8]$: $0.5807+0.3138+0.0903=0.98$ (the small shortfall is the bend near the peak at $x=1$; cut $[0,2]$ in two to remove it).

**When the check lies. Do not trust it if:**
- the integrand **blows up** at an end or inside ($\frac1{\sqrt x}$ at 0): the rule needs finite values;
- the integrand has a **corner or a jump** inside the section ($\lvert x-1\rvert$, $[x]$): put a section boundary at the corner;
- the integrand **wiggles** inside the section ($\sin10x$ on $[0,\pi]$): use sections shorter than a quarter of a wave, or use the property instead;
- the integral **diverges**: the rule will still give a number. Do the $p$-test first (5.10).

**Other calculator checks.**
- *Indefinite integral:* differentiate your answer by hand, or compare $\dfrac{F(x+0.001)-F(x)}{0.001}$ with $f(x)$ at one point.
- *Leibniz answers:* the same quotient on the integral itself is too slow; instead test with a simple integrand.
- *Area or volume:* compare with a box or a cylinder that contains it.

---

# 10. One-page revision sheet

**Meaning.** $\int_a^bf\thinspace dx$ = signed area = $F(b)-F(a)$ with $F'=f$. Allowed only if $f$ is finite on the whole of $[a,b]$.

**Choose the method.** Limits first (symmetric? $0$ to $a$ flip? periodic? infinite?) → can I avoid integrating? → inside function with its derivative (substitute) → product of two kinds (parts, ILATE) → fraction (divide, partial fractions, complete the square) → trig powers (odd: peel; even: half-angle).

| Form | Result |
|---|---|
| $\int x^n$ | $\frac{x^{n+1}}{n+1}$ ($n\ne-1$); $\int\frac1x=\ln\lvert x\rvert$ |
| $\int g(ax+b)$ | $\frac1aG(ax+b)$ |
| $\int\frac{f'}f$ | $\ln\lvert f\rvert$ |
| $\int\frac{dx}{x^2+a^2}$ | $\frac1a\tan^{-1}\frac xa$ |
| $\int\frac{dx}{\sqrt{a^2-x^2}}$ | $\sin^{-1}\frac xa$ |
| $\int\tan x$, $\int\sec x$ | $\ln\lvert\sec x\rvert$, $\ln\lvert\sec x+\tan x\rvert$ |
| $\int u\thinspace dv$ | $uv-\int v\thinspace du$ |
| $\int\ln x$ | $x\ln x-x$ |
| $\int xe^{ax}$ | $e^{ax}\left(\frac xa-\frac1{a^2}\right)$ |
| $\int e^{x}\big(f+f'\big)$ | $e^xf$ |
| $\int_{-a}^a$ odd, even | $0$, $2\int_0^a$ |
| $\int_0^af(x)$ | $=\int_0^af(a-x)$ |
| $\int_a^b\frac{f(x)}{f(x)+f(a+b-x)}$ | $\frac{b-a}2$ |
| $\int_0^{\pi/2}\sin^2=\int_0^{\pi/2}\cos^2$ | $\frac\pi4$; over a full period the mean of $\sin^2$ is $\frac12$ |
| $\int_0^{\pi/2}\sin^nx$ | $\frac{(n-1)(n-3)\cdots}{n(n-2)\cdots}$, times $\frac\pi2$ if $n$ is even |
| $\int_0^\infty x^ne^{-ax}$ | $\frac{n!}{a^{n+1}}$ |
| $\int_{-\infty}^\infty e^{-ax^2}$ | $\sqrt{\frac\pi a}$ |
| $\Gamma(n+1)=n\Gamma(n)$ | $\Gamma(\frac12)=\sqrt\pi$ |
| $\int_0^1x^p(1-x)^q$ | $\frac{p!\thinspace q!}{(p+q+1)!}$ |
| $\int_1^\infty\frac{dx}{x^p}$ | converges only for $p>1$ |
| $\int_0^1\frac{dx}{x^p}$ | converges only for $p<1$ |
| $\frac d{dx}\int_{a(x)}^{b(x)}f(t)\thinspace dt$ | $f(b)\thinspace b'-f(a)\thinspace a'$ |
| $\lim\frac1n\sum f\left(\frac kn\right)$ | $\int_0^1f(x)\thinspace dx$ |
| area between curves | $\int(\text{top}-\text{bottom})\thinspace dx$ |
| arc length | $\int\sqrt{1+y'^2}\thinspace dx$ |
| volume about the $x$-axis | $\pi\int y^2dx$; shells about the $y$-axis $2\pi\int xy\thinspace dx$ |
| surface about the $x$-axis | $2\pi\int y\sqrt{1+y'^2}\thinspace dx$ |
| mean, RMS | $\frac1{b-a}\int f$, $\sqrt{\frac1{b-a}\int f^2}$ |
| sine wave, peak $A$ | RMS $\frac A{\sqrt2}$; rectified mean $\frac{2A}\pi$ (full), $\frac A\pi$ (half) |
| triangle or sawtooth, peak $A$ | RMS $\frac A{\sqrt3}$ |
| DC + AC components | RMS $=\sqrt{V_0^2+V_{1,rms}^2+V_{2,rms}^2+\cdots}$ |
| $\int f(t)\delta(t-a)\thinspace dt$ | $f(a)$ if $a$ is inside the limits, else 0 |
| density | $\int f=1$, $E[X]=\int xf$, $\operatorname{Var}=E[X^2]-E[X]^2$ |

**Before entering the answer:** limits changed? constant from $du$? sign? asked for integral, area, mean or RMS? radians? three-point check done?

---

# 11. Every GATE question, with its section

✓ = the official key is printed in the paper and agrees. Cover the last two columns and say the key step first. The questions themselves are in `Integration_Questions.md`.

## EE

| Question | Section | Answer | Key step |
|---|---|---|---|
| EE 2007, Q.51 | 7.4 | **(C)** $\frac12(t-1)^2u(t-1)$ | $u*r=\frac{t^2}{2}u(t)$; shifts add: $+1$ and $-2$ give a total delay of 1. Trap: dropping the $u(t-1)$ factor. Options (A) and (B) print identically in the scan. |
| EE 2007, Q.52 | 5.8 | **(D)** $\frac12\sin t$ | Write $\sin(t-\tau)\cos\tau=\frac12[\sin t+\sin(t-2\tau)]$; the second term integrates to 0 over a full period. Trap (B): assuming the whole integrand averages to zero. |
| EE 2008, Q.4 | 7.5 | **(C)** $1/4$ | $E\lbrace X^3\rbrace =\int_0^1x^3\thinspace dx=\frac14$. Trap (B) $1/8$: cubing the mean $\frac12$. |
| EE 2009, Q.49 | 7.1 | **(A)** $20/\sqrt3$ | Mean of $\vert v\vert$ for a triangle is $V_p/2=10$, so $V_p=20$; rms of a triangle is $V_p/\sqrt3$. Trap (B): taking 10 V as the peak. Assumes the meter shows the plain rectified average (if it were sine-calibrated, ×1.11, the result 10.4 V is not an option). |
| EE 2010, Q.1 | 5.2 | **(B)** 1 | $\int xe^x=(x-1)e^x$, so $[(x-1)e^x]_0^1=0-(-1)=1$. Trap (C) $e$: forgetting the lower limit. |
| EE 2010, Q.6 | 7.3 | **(A)** 0 | The square wave has half-wave symmetry, $x(t+T/2)=-x(t)$, so all even harmonics vanish. Trap (C) $2/\pi$: a half-remembered fundamental value. |
| EE 2010, Q.31 | 7.2 | **(D)** $4\pi$ | Parseval: $\int\vert X(\omega)\vert^2d\omega=2\pi\int\vert x(t)\vert^2dt=2\pi\times2$. Trap (A) 2: forgetting the $2\pi$. |
| EE 2011, Q.17 | 7.4 | **(A)** $e^{-t}-e^{-2t}$ | $z(t)=\int_0^te^{-\tau}e^{-2(t-\tau)}d\tau=e^{-2t}(e^{t}-1)$. Trap (B): multiplying the signals instead of convolving. |
| EE 2011, Q.30 | 7.5 | **(A)** $a/\sqrt3$ | Mean square $=\int_{-a}^{a}\frac{x^2}{2a}dx=\frac{a^2}{3}$; rms is its square root. |
| EE 2011, Q.41 | 7.4 | **(C)** | Step response $=\int_0^th(\tau)d\tau=(1-e^{-t})+\frac12(1-e^{-2t})$. Trap (B): giving back the impulse response. |
| EE 2012, Q.12 ✓ | 7.1 | **(A)** 4 V | PMMC reads the average: area $=\frac12(10)(10)-5(2)+5(8)=80$ V·ms over 20 ms. Trap (B) 5 V: ignoring the $-5$ V strip. |
| EE 2012, Q.25 ✓ | 7.1 | **(C)** | Average of $v\cdot i$: only same-frequency pairs survive (orthogonality), giving $\frac12E_1I_1\cos\phi_1+\frac12E_3I_3\cos\phi_3$. Trap (B): cross-frequency terms and the 5th harmonic contribute nothing. |
| EE 2012, Q.42 ✓ | 7.7 | **(C)** 1 | $h(0)=\frac{1}{2\pi}\int H\thinspace d\omega$; rewrite $2\cos\omega\sin2\omega=\sin3\omega+\sin\omega$, each $\int_{-\infty}^{\infty}\frac{\sin a\omega}{\omega}d\omega=\pi$. So $h(0)=\frac{2\pi}{2\pi}=1$. |
| EE 2013, Q.4 | 7.4 | **(C)** | $y(t)=\int_0^{t-1}\tau\thinspace d\tau=\frac{(t-1)^2}{2}$ for $t>1$ (ramp response delayed by 1). Trap (D): $\frac{t^2-1}{2}$ from using wrong limits. |
| EE 2013, Q.11 | 7.5 | **(A)** 0.368 | $P=\int_1^\infty e^{-x}dx=e^{-1}$. Trap (C) 0.632 is $P\lbrace X<1\rbrace $. |
| EE 2013, Q.41 | 7.4 | **(B)** 1 | Step response $=\int_0^th=u(t-1)+u(t-3)$; at $t=2$ only the first impulse has been passed. |
| EE 2014 Set 1, Q.26 ✓ | 7.3 | **0.5** | Constant term = average over one period $=\int_0^1x\thinspace dx$. |
| EE 2014 Set 2, Q.19 ✓ | 7.1 | **57.7** V | Moving iron reads rms: $\sqrt{\int_0^1(100\tau)^2d\tau}=100/\sqrt3$. Trap: 50 V is the average (PMMC reading). |
| EE 2014 Set 2, Q.27 ✓ | 7.5 | **0.4** | $0.2(1-0.5)+0.1(4-1)+0$; the density is zero beyond 4. |
| EE 2014 Set 3, Q.2 ✓ | 5.7 | **2** | Distance is $\int_0^3\vert v\vert dt=1+2=3$ (velocity changes sign at $t=1$); displacement is $\sin(3\pi/2)=-1$, magnitude 1. Difference $=2$. |
| EE 2014 Set 3, Q.4 ✓ | 7.5 | **$3/7\approx0.43$** | $\int_1^2kx^2dx=\frac{7k}{3}=1$. |
| EE 2014 Set 3, Q.47 ✓ | 7.1 | **(A)** $\sqrt{3/2}$ | Each piece covers three full cycles, so the cross term $\pm2\sin\omega t$ averages to 0: mean square $=1+\frac12$. Trap (C) $\frac32$: forgetting the square root. |
| EE 2015 Set 1, Q.11 ✓ | 7.5 | **0.25** | $\int f=1$ and $\int xf=\frac23$ give $a=0$, $b=2$; then $\int_0^{0.5}2x\thinspace dx=0.25$. |
| EE 2015 Set 1, Q.20 ✓ | 7.4 | **(D)** 1 | Cascade impulse response $=g*g$, a triangle on $(0,2)$ whose peak equals the full overlap $\int_0^1 1\thinspace d\tau=1$ at $t=1$. |
| EE 2015 Set 2, Q.34 ✓ | 5.9 | **$7/29\approx0.241$** | DC gain $=G(0)=\int_0^\infty h(t)dt=\frac{5}{29}+\frac{2}{29}$ (standard $\int_0^\infty e^{-at}\sin bt$, $\cos bt$ results with $a=2$, $b=5$). |
| EE 2016 Set 1, Q.9 ✓ | 7.6 | **(A)** $\frac{1}{2e}$ | $\delta(2t-2)=\frac12\delta(t-1)$, so the integral is $\frac12e^{-1}$. Trap: missing the scaling factor $\frac12$ gives $1/e$ (not offered); (B) uses 2 instead of $\frac12$. |
| EE 2016 Set 1, Q.45 ✓ | 7.7 | **75** mJ | $T_1$: $600\times\frac{150}{2}\times1\mu s=45$ mJ; $T_2$: $100\times\frac{600}{2}\times1\mu s=30$ mJ. Trap: using 100 A instead of the 150 A peak in $T_1$ gives 60 mJ. |
| EE 2016 Set 1, Q.53 ✓ | 7.1 | **0.312** V | Moving coil reads average 100; moving iron reads rms $\sqrt{100^2+\frac{10^2}{2}+\frac{5^2}{2}}=100.312$. |
| EE 2016 Set 2, Q.12 ✓ | 7.1 | **250** W | Only the fundamental current pairs with the voltage: $\frac12(100)(10)\cos60^\circ$. Harmonic currents give zero average power. |
| EE 2016 Set 2, Q.29 ✓ | 5.9 | **(D)** 2 | Dirichlet integral: $\int_{-\infty}^{\infty}\frac{\sin at}{\pi t}dt=1$ for any $a>0$, so the answer is $2\times1$. Trap (C): forgetting the outside factor 2; trap: thinking the $2\pi$ inside changes the value. |
| EE 2016 Set 2, Q.33 ✓ | 7.5 | **(A)** $2,\ \frac12$ | $\int_0^\infty\frac32e^{-3x}dx=\frac12$, so $\int_{-\infty}^0ae^{4x}dx=\frac a4=\frac12$, $a=2$, and that left half is $P\lbrace X\le0\rbrace $. |
| EE 2017 Set 2, Q.17 ✓ | 7.5 | **0.9** | Wait is 0 on green; on red it is the remaining red time: $E=\frac15\int_0^3r\thinspace dr=\frac{4.5}{5}$. Trap: 1.5 (mean wait given red) without the $\frac35$ weight. |
| EE 2017 Set 2, Q.23 ✓ | 7.1 | **6** | Over one period of 4: $\frac{4^2(1)+(-2)^2(2)+0}{4}$. Trap: taking the square root (rms 2.45) when mean square is asked. |
| EE 2018, Q.18 ✓ | 5.7 | **0.5** | Split at $x=1$: $\int_{0.25}^{1}x\thinspace dx+\int_{1}^{1.25}(x-1)dx$. Quicker: $x-[x]$ has period 1, so any interval of length 1 gives $\int_0^1x\thinspace dx=\frac12$. |
| EE 2018, Q.39 ✓ | 7.2 | **(D)** $5/3$ | The signal is a trapezoid: ramp up on (1,2), flat 1 on (2,3), ramp down on (3,4): $\frac13+1+\frac13$. Trap (C)/(B): missing a piece. |
| EE 2018, Q.48 ✓ | 7.1 | **10** | Average of $v\thinspace i$ = DC×DC + $\frac12$(peak×peak)cos(phase): $25-\frac12(10)X\cos60^\circ=0$. Trap: sign of the $-10\cos$ term. |
| EE 2019, Q.28 ✓ | 7.3 | **(D)** $a_1=0;\ b_1=A/2$ | $b_1=\frac1\pi\int_0^\pi A\sin^2t\thinspace dt=\frac A2$; $a_1=\frac1\pi\int_0^\pi A\sin t\cos t\thinspace dt=0$. Trap (C) $A/\pi$ is $a_0$, the average. |
| EE 2019, Q.43 ✓ | 7.1 | **588.9** W | Product-to-sum: average of $-1360\sin(\theta-\frac\pi6)\cos(\theta+\frac\pi6)$ is $-680\sin(-\frac\pi3)=340\sqrt3$. Trap: sign slip gives $-588.9$. |
| EE 2020, Q.2 ✓ | 5.5 | **(C)** | $\sin p\theta\cos q\theta$ is odd, so its integral over $(-\pi,\pi)$ is 0 for every $p,q$. Traps (A),(D): they fail when $m=-n$ or $p=-q$ (value $-\frac12$); (B) fails for general real $p,q$. |
| EE 2020, Q.6 | 7.1 | **(A)** | Scaling by constant $k$ comes out of the average integral ($y_A=kx_A$) and as $\vert k\vert$ out of the rms ($y_R=\vert k\vert x_R$). (A) is exact only for $k\ge0$; it is the intended answer. |
| EE 2021, Q.43 ✓ | 7.7 | **1** | $\vert X(\omega)\vert\le\int\vert x\vert dt$ with equality at $\omega=0$ since $x\ge0$: the triangle's area $=1$. |
| EE 2021, Q.48 ✓ | 7.1 | **1.21** | Mean squares over a half-cycle: full $=\frac12V_m^2$; clipped $=V_m^2\left(\frac12-\frac{1}{2\pi}\right)$. Ratio $=1/\sqrt{1-1/\pi}$. |
| EE 2022, Q.41 | 5.11 | **(A)** $x\in(1,2)$ | $f'(x)=e^x(x-1)(x-2)$ by the fundamental theorem; it is negative only between the roots 1 and 2. No integration needed. |
| EE 2022, Q.54 | 7.5 | **1** | Even density: $2a\int_0^\infty e^{-2x}dx=a=1$. Trap: 2, from integrating one side only. |
| EE 2023, Q.31 | 7.4 | **4** | $z(t)=\int_{t-1}^{t+1}y(\tau)d\tau$, a sliding window of width 2; it is largest when the window sits on the most positive part of $y$, i.e. (3,5), so $T_1=4$. |
| EE 2023, Q.42 | 5.13 | **(A), (B), (D)** | Area $=4\int_0^1(1-x^p)^{1/p}dx=\dfrac{4\thinspace \Gamma(1+1/p)^2}{\Gamma(1+2/p)}$: circle ($\pi$) at $p=2$, diamond (2) at $p=1$, square (4) as $p\to\infty$. Trap (C): as $p\to0$ the curve collapses onto the axes, area $\to0$, not 1. |
| EE 2024, Q.33 | 5.5 | **0** | $X'(0)=-j\int t\thinspace x(t)\thinspace dt$ and $t\thinspace e^{-t^4}\cos t$ is odd. |
| EE 2024, Q.53 | 7.2 | **2** | Substitute $u=2t-1$: amplitude 2 gives ×4, time compression by 2 gives ×$\frac12$; the shift changes nothing. Trap: 4 (ignoring the compression) or 8. |
| EE 2025, Q.21 | 7.6 | **(A)** $-9$ | Sifting picks $x(-3)=-(-3)^2=-9$; $t=-3$ lies inside the window $(-4,4)$. Trap (B) 9: dropping the minus sign. |
| EE 2025, Q.30 | 7.2 | **7** | Parseval for a periodic signal: $1^2+3\times\frac{2^2}{2}$ (cross terms average to zero). Trap: 13 from $1+4+4+4$. |
| EE 2025, Q.40 | 7.4 | **(A)** 1.5 | Area of a convolution = product of areas: $(1+\frac12)\times(\frac12+\frac12)$. No need to find $y(t)$. |
| EE 2025, Q.61 | 7.7 | **200** | $h(0)=\frac{1}{2\pi}\int_{-200\pi}^{200\pi}1\thinspace d\omega=\frac{400\pi}{2\pi}$. Trap: forgetting $\frac{1}{2\pi}$. |
| EE 2026, Q.36 | 7.3 | **(B)** $\frac12$ | Odd square wave: $a_3=0$, $b_3=\frac{4k}{3\pi}$; set equal to $\frac{2}{3\pi}$. |
| EE 2026, Q.42 | 7.1 | **(C)** $\frac{V_mI_m}{2}\cos\theta$ | $\frac1\pi\int_0^\pi\sin x\sin(x-\theta)dx=\frac12\cos\theta$: the $\cos(2x-\theta)$ term still completes a full cycle over a half period. Trap (D): halving again for the "half cycle". |
| EE 2026, Q.47 | 7.1 | **(B)** 2.04 A | S1 carries $i_L$ only for the first half period: $\sqrt{\frac{1}{20}\int_0^{10}(t-5)^2dt}=\frac{5}{\sqrt3}\cdot\frac{1}{\sqrt2}$. Trap (A) 2.88 A is the rms of the whole triangular current. |
| EE 2026, Q.65 | 5.6 | **0.25** | Put $x\to1/x$: $I=\int_0^\infty\frac{dx}{(1+x^{n})(1+x^2)}$; add the two forms: $2I=\int_0^\infty\frac{dx}{1+x^2}=\frac\pi2$, so $I=\frac\pi4$ and the answer is $\frac14$. The power 2026 is a decoy. |

## EC

| Question | Section | Answer | Key step |
|---|---|---|---|
| EC 2007, Q.2 | 5.13 | **(B)** 2.5 | Read the line off the figure as $y=x+1$, then $\int_1^2 (x+1)dx$ is a trapezium of heights 2 and 3. Trap: (A) 1.0 is just the width of the interval, and using $y=x$ gives 1.5, which is not offered. |
| EC 2007, Q.26 | 7.3 | **(B)** | Orthogonal means $\int_0^Tf_if_j\thinspace dt=0$; with constant levels on thirds it is a dot product: $f_1\cdot f_3=2-0-2=0$, while $f_1\cdot f_2=-2$, $f_2\cdot f_3=6$. |
| EC 2008, Q.24 | 7.5 | **(A)** | CDF is the running integral of the pdf: $\frac{(x+1)^2}{2}$ then $1-\frac{(1-x)^2}{2}$, convex up to $\frac12$ at 0, concave after. Trap: (B) a straight line is the CDF of a uniform pdf. |
| EC 2008, Q.29 | 7.5 | **(A)** $M+\frac23N=1$ | Even integrand: $2\int_0^\infty(Me^{-2x}+Ne^{-3x})dx=M+\frac{2N}{3}$. Trap: forgetting the factor 2 from $\vert x\vert$. |
| EC 2009, Q.4 | 7.1 | **(C)** 13.2 kJ | $E=\int vi\thinspace dt=2\times$ (area under $v$) $=2\times11\times600$. Trap: 220 J from leaving time in minutes; 14.4 kJ from using 12 V throughout. |
| EC 2010, Q.2 | 7.3 | **(C)** | Even waveform gives cosine terms only; dc $=\frac1T\int f\thinspace dt=\frac{A\cdot T/2-2A\cdot T/2}{T}=-\frac A2$. |
| EC 2011, Q.43 | 7.4 | **(D)** | Convolving with $u(t)$ is a running integral: $\int_0^te^{-2\tau}d\tau=\frac12(1-e^{-2t})$, and $\delta(t-6)$ gives $u(t-6)$. Trap: (B) drops the $\frac12$. |
| EC 2013, Q.8 | 7.4 | **(C)** | $y(t)=\int_1^t(t-\tau)d\tau=\frac{(t-1)^2}{2}$ for $t>1$: the ramp response delayed by 1. Trap: (D) shifts only the limit, not the ramp. |
| EC 2013, Q.33 | 7.4 | **(B)** 1 | Step response $=\int_{-\infty}^th(\tau)d\tau=u(t-1)+u(t-3)$; at $t=2$ only the first impulse is inside. |
| EC 2014 Set 1, Q.19 ✓ | 7.4 | **45** | Constant input: output $=5\int h(t)dt=5\times9$ (dc gain is the area of $h$). |
| EC 2014 Set 1, Q.32 ✓ | 7.1 | **0.408** | $x=2t/T$ on the first half only: mean square $=\frac1T\int_0^{T/2}\frac{4t^2}{T^2}dt=\frac16$. Trap: $1/\sqrt3=0.577$ if the zero half is forgotten. |
| EC 2014 Set 2, Q.45 ✓ | 5.9 | **0.2** | Rewrite as the energy of $\mathrm{sinc}(5t)$ and use Parseval: spectrum is $\frac15\thinspace \mathrm{rect}(f/5)$, so energy $=\frac1{25}\cdot5$. Needs $\mathrm{sinc}(x)=\sin\pi x/\pi x$; with $\sin x/x$ it would be $\pi/5$. |
| EC 2014 Set 2, Q.49 ✓ | 7.5 | **0.347** | Set $\int_0^a2e^{-2x}dx=\frac12$: $1-e^{-2a}=\frac12$, $a=\frac{\ln2}{2}$ (the median). |
| EC 2014 Set 4, Q.3 ✓ | 5.9 | **0.798** | Even integrand: $2\int_0^\infty\dfrac{x}{\sqrt{2\pi}}e^{-x^2/2}dx$, substitution $u=x^2/2$ gives $\sqrt{2/\pi}$. |
| EC 2014 Set 4, Q.53 ✓ | 7.7 | **-15** V | $\psi_B-\psi_A=-\int E\thinspace dx$ = minus the trapezium area: $-\frac{20+40}{2}$ kV/cm $\times5\times10^{-4}$ cm. Trap: sign, and μm to cm. |
| EC 2015 Set 1, Q.28 ✓ | 7.2 | **2** | Time shift and scaling do not change average power, so use $x$: $\frac13\int_{-1}^{1}9t^2dt=2$. Trap: dividing by 2 (ramp width) instead of the period 3. |
| EC 2015 Set 2, Q.37 ✓ | 5.9 | **3** | Product to sum: $\sin4\pi t\cos2\pi t=\frac12(\sin6\pi t+\sin2\pi t)$, then each $\int_{-\infty}^{\infty}\frac{\sin at}{t}dt=\pi$. Gives $\frac{12}{4\pi}\cdot\frac12\cdot2\pi$. |
| EC 2015 Set 3, Q.14 ✓ | 5.2 | **0.155** | Standard form $\int_0^\infty e^{-at}\sin bt\thinspace dt=\dfrac{b}{a^2+b^2}$ with $a=1$, $b=2\pi$ (or read it as the Laplace transform at $s=1$). |
| EC 2015 Set 3, Q.60 ✓ | 5.9 | **6** | Mean is 0 by symmetry; variance $=2\int_0^\infty x^2\cdot\frac12xe^{-x}dx=\Gamma(4)=3!$. |
| EC 2016 Set 1, Q.5 ✓ | 5.11 | **(C)** | $F'=f$: $f<0$ on $(-5,0)$ so $F$ falls, $f>0$ on $(0,5)$ so $F$ rises back; odd $f$ gives $F(5)=0$, so $F$ is negative with its minimum at 0, and smooth because $f$ is continuous. Trap: (A)/(B) change sign at 0, which is the shape of $f$, not of its integral. |
| EC 2016 Set 2, Q.10 ✓ | 7.2 | **0.25** | $x(t)=\mathrm{sinc}(4t)$ has spectrum $\frac14\mathrm{rect}(f/4)$; Parseval gives $\frac1{16}\cdot4$. |
| EC 2016 Set 3, GA Q.6 ✓ | 5.7 | **(D)** 5 | Odometer adds distance, so integrate $\vert V\vert$: areas $0.5+1+1.5+1+0+0.5+0.5$. Trap: (C) 4 is the signed area (displacement). |
| EC 2016 Set 3, GA Q.9 ✓ | 5.13 | **(B)** 15.25 | Lines meet at $(4,1)$; region is the quadrilateral $(0,0),(2.5,0),(4,1),(0,7)$: $\int_0^4\frac{14-3x}{2}dx-\int_{2.5}^4\frac{2x-5}{3}dx=16-0.75$. |
| EC 2016 Set 3, Q.4 ✓ | 5.9 | **2** | Put $u=1-x$: $\int_0^1u^{-1/2}du=2$. The integrand blows up at $x=1$ but the power $\frac12<1$, so it converges. |
| EC 2017 Set 1, Q.27 ✓ | 5.15 | **0.785** = π/4 | Slice at height $z$: a disc of radius$^2=z^3$, so $V=\int_0^1\pi z^3dz$. |
| EC 2017 Set 1, Q.50 ✓ | 7.3 | **(B)** 0.5 ms | $\int_0^Tu_0u_1dt\propto\dfrac{\sin2000\pi T}{2000\pi}+\dfrac{\sin42000\pi T}{42000\pi}$; both vanish first at $2000\pi T=\pi$. Trap: (D) 1 ms is the full beat period, not the smallest. |
| EC 2017 Set 2, Q.12 ✓ | 7.1 | **3.18** | Half-wave rectified sine: $\frac1{2\pi}\int_0^\pi10\sin\theta\thinspace d\theta=\frac{10}{\pi}$. Trap: 6.37 is the full-wave value. |
| EC 2017 Set 2, Q.34 ✓ | 5.9 | **0.5** | $1/s$ is an integrator, so $y(\infty)=\int_0^\infty\dfrac{\sin t}{\pi t}dt=\frac1\pi\cdot\frac\pi2$. Trap: 1 from integrating over the whole line. |
| EC 2017 Set 2, Q.35 ✓ | 7.2 | **7** | $y=2u(t+2)-3u(t+1)+u(t-2)$: value 2 on $(-2,-1)$, $-1$ on $(-1,2)$, 0 after; energy $=4\cdot1+1\cdot3$. |
| EC 2018, Q.24 ✓ | 5.11 | **0** | $f'(x)=e^{-x^2/2}$, $f''(x)=-xe^{-x^2/2}$, so $a_2=f''(0)/2=0$ (the integral of an even function is odd, so no even powers). Trap: 0.5 from using $f'(0)/2$. |
| EC 2020, Q.52 ✓ | 7.2 | **58.64** | Parseval in $\omega$: $\int\vert X\vert^2d\omega=2\pi\int x^2dt=2\pi(\frac13+\frac{13}{3}+\frac{13}{3}+\frac13)$. Trap: 9.33 without the $2\pi$. |
| EC 2021, GA Q.8 ✓ | 5.15 | **(A)** π/3 | Right triangle with legs 1 and 1 revolved about a leg: $\int_0^1\pi(1-y)^2dy=\frac13\pi r^2h$ with $r=h=1$. |
| EC 2022, Q.33 | 7.4 | **0.0** | For $t>2$, $y(t)=\int_{t-2}^te^{-\tau}d\tau=e^{-t}(e^2-1)\to0$. Trap: 0.9 ($1-e^{-2}$) is the peak value at $t=2$; 1 would need a step that never switches off. |
| EC 2023, Q.58 | 7.4 | **15** | Area of a convolution is the product of the areas: $3\times(1+2+2)$; an impulse counts with its strength. |
| EC 2023, Q.59 | 7.2 | **0.25** | Output power $=\frac{N_0}{2}\int h^2dt=\frac12\int_0^\infty e^{-2t}dt$. |
| EC 2024, Q.36 | 5.15 | **(A)** $(2-\sqrt3)\pi R^2$ | Zone on a sphere: $\int_{60^\circ}^{90^\circ}2\pi R^2\cos\phi\thinspace d\phi=2\pi R^2(1-\sin60^\circ)$, i.e. $2\pi Rh$ with $h=R(1-\frac{\sqrt3}{2})$. Trap: using the flat disc $\pi(R\cos60^\circ)^2$. |
| EC 2025, Q.18 | 5.17 | **(A)** | $\vert\int g\vert\le\int\vert g\vert$ and $\vert e^{-j\omega t}\vert=1$. Trap (C): fails when $f$ changes sign, e.g. $f=te^{-t^2}$ has $\int f=0$ but $F\neq0$. |
| EC 2025, Q.51 | 5.17 | **(A)** | Interval length is 6, so $6m\le\int\le6M$; since $m,M\ge0$ only $5m\le6m$ and $6M\le7M$ are safe. Trap: (C) uses the upper limit 8 minus 1 instead of the length. |
| EC 2026, Q.37 | 7.3 | **(A)** $a_{2m}=0$ | Split the coefficient integral into two half periods and substitute $t\to t+T/2$ in the second: $a_n\propto(1-(-1)^n)$, zero for even $n$ (half-wave symmetry). |
| EC 2026, Q.43 | 7.2 | **(C)** 1/3 | Amplitude 3 multiplies energy by 9, time compression by 3 divides it by 3, shift and flip do nothing: $4/(9\cdot4/3)$. Trap: (D) 1/9 ignores the time scaling. |
| EC 2026, Q.58 | 7.3 | **(A), (C), (D)** | Over a full period $1/n$ different harmonics integrate to 0 (A), but the energies are $\frac1{2n}$ and $\frac2n$, not 1 (B false). Over the half period $\int_0^{1/2n}2\cos a t\sin2at\thinspace dt=\dfrac{4}{3\pi n}\neq0$ (D). |

## IN

| Question | Section | Answer | Key step |
|---|---|---|---|
| IN 2007, Q.27 | 7.5 | **(A)** $1/e$ | $P(X>5)=\int_5^\infty \frac15 e^{-x/5}dx=e^{-1}$. Trap (B) is $P(X<5)$. |
| IN 2007, Q.57 | 7.4 | **(D)** | Convolving with impulses only shifts: $y(t)=h(t+1)-h(t-1)$, so $+1$ at $t=1$, 0 at $t=2$, $-1$ at $t=3$, ends at $t=5$. Trap (A) stretches the result to $t=7$. |
| IN 2008, Q.15 | 7.1 | **(C)** 12 A | Different frequencies and dc are orthogonal, so mean squares add: $6^2+6^2+(6\sqrt2)^2=144$. Trap (A) reads only the dc term. |
| IN 2008, Q.25 | 7.5 | **(B)** 0.5 | The density is symmetric about its mean 0, so half of the total area lies to the left of 0. |
| IN 2008, Q.26 | 7.5 | **(A)** 16/3 | $\int_2^{10}(x-6)^2\frac18dx=\frac{(10-2)^2}{12}$. Trap (D) 36 is the mean squared. |
| IN 2008, Q.27 | 5.10 | **(C)** | The transform integral runs over $t<0$ only; $\int_{-\infty}^{0}e^{-at}dt$ converges only if $a<0$. Trap (D) is the answer for $u(t)$. |
| IN 2009, Q.40 | 7.1 | **(C)** $\sqrt{10}$ | Rewrite $2\sin t\cos 2t=\sin 3t-\sin t$, then mean square $=9+\frac12+\frac12$. Trap (D) $\sqrt{11}$ treats the product as one sinusoid of amplitude 2. |
| IN 2010, Q.10 | 7.3 | **(A)** 0 | $a_0$ is the average over one period; the $(0,\pi)$ half averages $+1.25$ and the $(\pi,2\pi)$ half $-1.25$. |
| IN 2010, Q.21 | 7.6 | **(B)** 3 | The delta picks the integrand at $t=\pi/6$: $6\sin(\pi/6)=3$. Trap (A) 6 forgets the sine value. |
| IN 2010, Q.22 | 7.1 | **(D)** 90° | A moving-iron meter deflects as the mean square. Mean of $9\sin^2$ is $4.5$, so $4.5\times20°=90°$. Using the peak (9) gives 180°. |
| IN 2011, Q.6 | 7.6 | **(A)** $\frac{1}{8\sqrt{2\pi}}e^{-1/8}$ | Rewrite $\delta(1-2t)=\frac{1}{2}\delta(t-\frac12)$, then put $t=\frac12$: $\frac12\cdot\frac14 e^{-1/8}$. Trap (B) drops the factor $1/\vert -2\vert$. |
| IN 2012, Q.23 | 7.1 | **(A)** 4 V | PMMC reads the average: area $=50-10+40=80$ V·ms over 20 ms. Trap (B) 5 V ignores the negative strip. |
| IN 2012, Q.24 | 7.1 | **(C)** | Only same-frequency pairs give a non-zero average of $v\thinspace i$; the 5th-harmonic current has no voltage partner. Trap (B) multiplies $E_1$ with every current. |
| IN 2013, Q.11 | 7.7 | **(B)** $t\thinspace u(t)$ | $1/s$ is an integrator: $y(t)=\int_0^t 1\thinspace d\tau=t$. Trap (C) integrates twice. |
| IN 2013, Q.16 | 7.5 | **(A)** 0.368 | $\int_1^\infty e^{-x}dx=e^{-1}$. Trap (C) 0.632 is $P(X<1)$. |
| IN 2013, Q.20 | 7.4 | **(C)** $\frac{(t-1)^2}{2}u(t-1)$ | Step response of $t\thinspace u(t)$ is $t^2/2$; delaying the input by 1 delays the output by 1. Trap (D) shifts only the limits, not the integrand. |
| IN 2013, Q.34 | 7.4 | **(B)** 1 | Step response $=\int_{-\infty}^{t}h$; up to $t=2$ only the impulse at 1 has been collected. Trap (C) 2 counts both impulses. |
| IN 2014, Q.2 ✓ | 7.5 | **2** | $\int_0^\infty e^{-x/2}dx=2$ must equal $K$. |
| IN 2014, Q.3 ✓ | 5.7 | **(D)** $\dfrac{dy}{dx}=\vert x\vert$ | Differentiate the picture: slope is $x$ on the right and $-x$ on the left, which is $\vert x\vert$. Or integrate $\vert x\vert$ in two pieces with $y(0)=0$. (B) fits only the right half. |
| IN 2015, Q.37 ✓ | 7.5 | **4** | $E[e^{3X/4}]=\int_0^\infty e^{3x/4}e^{-x}dx=\int_0^\infty e^{-x/4}dx$. |
| IN 2016, GA Q.6 ✓ | 5.7 | **(D)** 5 | The odometer adds distance, $\int\vert v\vert dt$: areas $0.5+1+1.5+1+0+0.5+0.5=5$. The displacement would be 3, the trap (B); leaving out the reverse part gives 4, the trap (C). |
| IN 2016, GA Q.9 ✓ | 5.13 | **(B)** 15.25 | Lines meet at $(4,1)$. Cut at $x=2.5$ (where the second line meets the axis): $\int_0^{2.5}\frac{14-3x}2dx+\int_{2.5}^4\left(\frac{14-3x}2-\frac{2x-5}3\right)dx=12.8125+2.4375$. |
| IN 2016, Q.8 ✓ | 7.7 | **8** | $v=\frac1C\int i\thinspace dt$ = area of the pulse $=8\times1$. |
| IN 2016, Q.36 ✓ | 7.3 | **(A)** 0 | Half-wave symmetric square wave has no even harmonics, so the 10th coefficient integral is zero. Trap (C) uses the odd-harmonic formula $\frac12(\frac{4}{n\pi})^2$. |
| IN 2017, Q.21 ✓ | 7.1 | **(A)** $-0.25$ A | PMMC reads the average: $(0.5-1)/2$ over the 2 ms period. Trap (D) 0.5 is the ramp alone. |
| IN 2018, Q.10 ✓ | 7.6 | **(A)** 2 | $t=4$ lies inside $[0,5]$, so the value is $2x(4-3)=2x(1)=2$ because $\vert 1\vert\le 2$. Trap (C) 0 if the limits or the shift are misread. |
| IN 2018, Q.29 ✓ | 5.17 | **(D)** | Differentiate the options. Only (D) gives both partial derivatives: the $x^2y+xy^2$ part supplies $2xy+y^2$ and $x^2+2xy$. (C) adds an extra $y$ and $x$. |
| IN 2019, Q.27 ✓ | 7.5 | **(A)** $\mu-1$ | $A\int_1^\infty x^{-\mu}dx=\frac{A}{\mu-1}=1$. Trap (C) is the value of the integral, not of $A$. |
| IN 2019, Q.41 ✓ | 7.1 | **(D)** 1000 | Average = peak × duty. Duty $=1\text{ ns}\times1\text{ kHz}=10^{-6}$, so peak $=10^{-3}/10^{-6}=1000$ W. |
| IN 2020, GA Q.5 ✓ | 5.7 | **(D)** 6 | Split at the integers: $[x]=1,2,3$ on $[1,2),[2,3),[3,4)$, area $1+2+3=6$. Trap (B) 3 counts only steps, trap (C) 4 uses the end value. |
| IN 2020, Q.19 ✓ | 7.7 | **2** | At $\omega=0$ the transform is just the area: $2\int_0^\infty e^{-t}dt$. |
| IN 2021, Q.43 ✓ | 7.4 | **0.33** | Convolution with a step is a running integral; as $t\to\infty$ it is the whole area $\int_0^\infty e^{-3\tau}d\tau=\frac13$. The shift by 3 does not matter in the limit. |
| IN 2021, Q.50 ✓ | 7.1 | **111** | A rectifier-type meter measures the rectified average and multiplies by 1.11 (the sine form factor). For a ±100 V square wave the average is 100, so it reads 111, not the true RMS 100. |
| IN 2022, Q.13 | 7.3 | **(B)** | $f(-x)=-f(x)$, so every cosine-coefficient integral (and $a_0$) vanishes; $b_n=\frac{2}{n\pi}$. |
| IN 2024, Q.30 | 7.1 | **200** | Only the 60 Hz pair is common to $v$ and $i$: $\frac12\cdot200\cdot4\cos60^\circ$; the dc voltage has no dc current. |
| IN 2024, Q.31 | 7.1 | **28.8** | Mean squares add: $16+\frac{30^2+20^2}{2}+\frac{15^2+10^2}{2}=828.5$. |
| IN 2024, Q.36 | 7.7 | **(A)** $\pi k a^4/2$ | Use ring area $2\pi s\thinspace ds$: $I=\int_0^a ks^2\cdot2\pi s\thinspace ds$. Trap (B) forgets the extra $s$ from the ring. |
| IN 2024, Q.59 | 7.7 | **$-2.5$** | $V_{out}=-\frac1{RC}\int V_{in}dt$, $RC=2$ ms. Up to 2 ms the area is $5\text{ V}\times1\text{ ms}$, so $V_{out}=-2.5$ V. |
| IN 2024, Q.65 | 7.5 | **0.135** | $\int_2^\infty e^{-x}dx=e^{-2}$. |
| IN 2025, Q.38 | 5.4 | **(C)** $11\pi/8$ | Even powers over a full period: $\int_{-\pi}^{\pi}\cos^{2m}x\thinspace dx=2\pi\cdot\frac{(2m-1)!!}{(2m)!!}$, giving $2\pi(\frac{5}{16}+\frac{3}{8})$. Trap (B) $5\pi/8$ is the $\cos^6$ part alone. |
| IN 2026, Q.57 | 5.7 | **2.5** | Area = rectangle $2\times1$ plus triangle $\frac12\cdot1\cdot1$. |

## CE

| Question | Section | Answer | Key step |
|---|---|---|---|
| CE 2007, Q.25 | 5.9 | **(B)** $\pi/2$ | Standard Dirichlet integral $\int_0^\infty \frac{\sin t}{t}dt=\frac{\pi}{2}$ (recall, or Laplace: $\int_0^\infty\frac{ds}{1+s^2}$). Trap (A) $\pi$ is the value over $(-\infty,\infty)$. |
| CE 2008, Q.25 | 7.5 | **(B)** 2.47 | $P=\int_{-1/3}^{1/3}x^2dx=\frac{2}{81}=0.0247$, i.e. 2.47 %. Trap (A) 0.247 mixes up fraction and percent. Note: the given $f$ has total area $2/3$, not 1 (paper flaw); the expected answer ignores this. |
| CE 2010, Q.30 | 5.14 | **(D)** | $ds=\sqrt{1+(dy/dx)^2}\thinspace dx$ with $dy/dx=8hx/L^2$; origin is at mid-span so limits are $-L/2$ to $L/2$ = $2\int_0^{L/2}$. Trap (A) uses $0$ to $L$; (C) forgets the factor 2; (B) has $h^3$. |
| CE 2011, Q.28 | 5.6 | **(B)** $a/2$ | Replace $x\to a-x$ and add: $2I=\int_0^a 1\thinspace dx=a$. Trap (C) $a$ forgets to halve. |
| CE 2013, Q.28 | 5.4 | **(B)** $1/15$ | Write $\sin 6\theta=2\sin3\theta\cos3\theta$, giving $8\cos^7 3\theta\sin^3 3\theta$; put $u=\cos3\theta$: $\frac{8}{3}\int_0^1 u^7(1-u^2)du=\frac83\cdot\frac1{40}$. Trap (D) $8/3$ is only the front constant. |
| CE 2013, Q.29 | 7.5 | **6** | Total area must be 1: $\lambda\int_1^2(x-1)(2-x)dx=\lambda\cdot\frac16=1$. Shift $u=x-1$ to get $\int_0^1u(1-u)du$. |
| CE 2014 Set 1, Q.3 ✓ | 7.5 | **0.4** | $\int_2^4\frac15dE=\frac25$: a rectangle of width 2, height $1/5$. |
| CE 2014 Set 2, Q.5 ✓ | 5.9 | **(B)** 0.5 | The integrand is the normal density with mean $a$; it is symmetric about $x=a$ and total area is 1, so area up to $a$ is half. Trap (A) 1 is the whole area. |
| CE 2015 Session 2, Q.13 ✓ | 5.1 | **(C)** $i$ | Integrand $=e^{ix}/e^{-ix}=e^{2ix}$; $\int_0^{\pi/2}e^{2ix}dx=\frac{e^{i\pi}-1}{2i}=i$. Trap (D) $-i$ from a sign slip in $1/i=-i$. |
| CE 2015 Session 2, Q.36 ✓ | 7.5 | **$16/15\approx1.067$** | Mean $=\int_0^2x\cdot\frac{x}{4}(4-x^2)dx=\frac14\left(\frac{32}{3}-\frac{32}{5}\right)$. Trap: forgetting the extra $x$ gives 1 (the total area). |
| CE 2016 Set 1, Q.26 ✓ | 7.5 | **(A)** $3/4$ | $\int_1^4 0.25\thinspace dx=0.75$; the lower limit is 1, not 0. Trap: using $0$ to $4$ gives 1. |
| CE 2016 Set 1, Q.27 ✓ | 5.9 | **(B)** $\pi$ | Two standard results: $[\tan^{-1}x]_0^\infty=\pi/2$ and Dirichlet $\int_0^\infty\frac{\sin x}{x}dx=\pi/2$; add. Trap (A) $\pi/2$ counts only one of them. |
| CE 2016 Set 1, Q.28 ✓ | 5.13 | **(B)** $9/2$ | Intersections from $x^2+x-2=0$: $x=-2,1$; area $=\int_{-2}^{1}(2-x-x^2)dx=\frac{(1-(-2))^3}{6}$. Trap (D) 7/6 uses only $0$ to $1$. |
| CE 2016 Set 2, Q.27 ✓ | 7.5 | **(B)** same mean, different variance | Both are even functions so both means are 0; variance is $\int x^2\cdot$pdf: $f$ (peak at centre) gives $a^2/6$, $g$ (mass at the ends) gives $a^2/2$. Trap (A) assumes equal spread. |
| CE 2016 Set 2, Q.29 ✓ | 5.13 | **$256/3\approx 85.33$** | Line meets parabola at $x=\pm8$; area $=\int_{-8}^{8}\left(8-\frac{x^2}{8}\right)dx=128-\frac{128}{3}$. Trap: taking only one half (42.67) or the area under the parabola (42.67). |
| CE 2017 Set 1, Q.3 ✓ | 5.1 | **(B)** $e^{-e^{-x}}$ | Put $u=e^{-x}$, $du=-e^{-x}dx$: $\int -e^{-u}du=e^{-u}$. Quicker: differentiate the options. Trap (A) has the wrong sign in the exponent. |
| CE 2017 Set 1, Q.26 ✓ | 7.5 | **(B)** $a=0.5,\ b=1$ | $\int_0^1(a+bx)dx=a+\frac b2=1$; only (B) satisfies it ((A) gives 3, (C) and (D) give 1/2). |
| CE 2017 Set 2, Q.27 ✓ | 5.1 | **(A)** $\pi^3/24$ | Put $u=\sin^{-1}x$, $du=dx/\sqrt{1-x^2}$: $\int_0^{\pi/2}u^2du=\frac{(\pi/2)^3}{3}$. Trap (B) $\pi^3/12$ from cubing wrongly. |
| CE 2018 Set 1, Q.26 ✓ | 5.6 | **(B)** $\pi^2/4$ | $x\to\pi-x$ leaves $\cos^2x$ unchanged: $2I=\pi\int_0^\pi\cos^2x\thinspace dx=\pi\cdot\frac{\pi}{2}$. Trap (C) $\pi^2/2$ forgets to halve. |
| CE 2018 Set 2, Q.2 ✓ | 7.5 | **(A)** $1/3$ | Area = three triangles of base 1: $\frac h2+h+\frac{3h}{2}=3h=1$. Trap (B) 2/3 from miscounting the triangles. |
| CE 2019 Set 2, Q.26 ✓ | 7.5 | **(B)** $\dfrac{1}{y-x}$ | Constant height $c$ over width $y-x$ must have area 1, so $c=\frac{1}{y-x}$. Trap (A) is negative, impossible for a density. PDF prints this set as "Set No 3". |
| CE 2019 Set 2, Q.27 ✓ | 5.15 | **(C)** $396\pi$ | Slice into discs at height $y$ from the bottom: radius$^2=13^2-(13-y)^2=26y-y^2$; $V=\pi\int_0^6(26y-y^2)dy=\pi(468-72)$. Trap (D) $468\pi$ drops the $-y^2$ term. PDF prints this set as "Set No 3". |
| CE 2020 Set 1, Q.4 ✓ | 5.13 | **(C)** $\pi ab$ | $4\int_0^a b\sqrt{1-x^2/a^2}\thinspace dx$ with $x=a\sin\theta$ gives $4ab\cdot\frac{\pi}{4}$; check with $a=b$ (circle). Trap (A) $\pi ab/4$ is one quadrant. |
| CE 2020 Set 2, Q.39 ✓ | 7.3 | **$-\dfrac{2\pi^2}{3}\approx-6.58$** | $a_0=\frac1\pi\int_{-\pi}^{\pi}(x-x^2)dx$; the odd part $x$ drops out, leaving $-\frac{2}{\pi}\cdot\frac{\pi^3}{3}$. Trap: reporting $a_0/2=-3.29$. |
| CE 2021 Set 2, Q.18 ✓ | 5.5 | **0.0** | $x$ is odd and $e^{\vert x\vert}$ is even, so the integrand is odd on $[-1,1]$: integral is 0. Trap: computing $2\int_0^1xe^xdx=2$. |
| CE 2022 Set 1, Q.2 | 5.13 | **(A)** 0.5 | Lines are $y=3x$ and $y=2x$; area $=\int_0^1(3x-2x)dx=\frac12$. Trap (C) 1.5 is the area under $y=3x$ alone. This is a General Aptitude question. |
| CE 2022 Set 1, Q.30 | 7.3 | **0.125** | Avoid the integral: $\cos^4x=\frac38+\frac12\cos2x+\frac18\cos4x$, so $f_4=\frac18$, $f_5=0$. |
| CE 2022 Set 2, Q.12 | 5.2 | **no printed option is correct** (intended (A)) | The series is $\ln(1+x)$; integrating by parts gives $(1+x)\ln(1+x)-x$. All four options are forms of $1/(1\pm x)$, which is what differentiation gives, so the paper most likely meant $\frac{d}{dx}$ and intended (A). |
| CE 2023 Set 1, Q.11 | 5.10 | **(D)** does not converge | $1/x^2$ blows up at $x=0$ inside the interval; $\int_\epsilon^1 x^{-2}dx=\frac1\epsilon-1\to\infty$. Trap (C) $-2$ comes from applying $[-1/x]_{-1}^{1}$ blindly, an impossible negative value for a positive integrand. |
| CE 2023 Set 1, Q.25 | 7.3 | **(B), (C)** | Here $a_n$ multiplies $\sin$ (reverse of the usual naming): sine picks the odd part $qx^5$, cosine picks the even part $px^4$. Trap (A),(D) from assuming $a_n$ goes with cosine. Printed arguments are $\pi x/L$ without $n$. |
| CE 2025 Set 1, Q.13 | 7.3 | **(C)** | Even function so cosine terms only; constant term = mean $=\frac{2k\cdot2}{4}=k$; $a_n=\frac12\int_{-1}^{1}2k\cos\frac{n\pi x}{2}dx=\frac{4k}{n\pi}\sin\frac{n\pi}{2}$. Trap (A) is the series for height $k$; (D) uses sines. |
| CE 2025 Set 1, Q.63 | 7.5 | **62.5** | $P(\text{truck}>50)=\frac{60-50}{30}=\frac13$, $P(\text{car}>50)=\frac{80-50}{40}=\frac34$; total $0.3\cdot\frac13+0.7\cdot\frac34=0.625$. |
| CE 2025 Set 2, Q.12 | 5.2 | **(A)** $x\ln x-x+C$ | Take $u=\ln x$, $dv=dx$: $x\ln x-\int x\cdot\frac1x dx$. Check by differentiating. Trap (C) has $+x$. |
| CE 2026 Set 1, Q.36 | 5.17 | **(C)** $1/2$ | Complete the square: $\int_0^2\left(f-\frac{x}{2}\right)^2dx=\int_0^2\frac{x^2}{4}dx-\frac23=0$, and a continuous non-negative integrand with zero integral is zero, so $f(x)=x/2$. Trap (A) 1 from guessing $f(x)=x$ (which gives 0, not 2/3). |
| CE 2026 Set 2, Q.13 | 7.3 | **(A)** | Odd function with zero mean: no constant, sine terms only; $b_n=\frac2\pi\int_0^\pi\sin nx\thinspace dx=\frac{4}{n\pi}$ for odd $n$. Trap (C)/(D) add a constant 1; (B) has the sign for the flipped wave. |

## CH

| Question | Section | Answer | Key step |
|---|---|---|---|
| CH 2007, Q.28 | 7.5 | **(D)** $109.39\ \mu$m, $33.83\ \mu$m$^2$ | Mean $=\int_{100}^{120}x\cdot600x^{-2}dx=600\ln1.2=109.39$, which only (D) has. $E[x^2]=\int 600\thinspace dx=12000$, so the exact variance is $12000-109.39^2=33.19$, not the printed 33.83 (paper's arithmetic slip; answer unaffected). |
| CH 2008, Q.75 | 5.16 | **(C)** 3 | Normalised step response $F=C/1$; mean residence time is the area above it: $\int_0^\infty(1-F)dt=1+\dfrac12\cdot4\cdot1=3$ (or $E=dF/dt=\dfrac14$ on 1..5, midpoint 3). Trap (D) 4 is the ramp length. Note: needs the RTD fact $\bar t=\int(1-F)dt$. |
| CH 2009, Q.40 | 5.13 | **(B)** 7.5 | $\bar t=\dfrac{\int tC\thinspace dt}{\int C\thinspace dt}$; a rectangular pulse is symmetric about its midpoint, so $\bar t=7.5$ without integrating. Traps: 5 (start) and 10 (end). |
| CH 2010, Q.13 | 7.5 | **(C)** $\sqrt{kT/m}$ | Match to $\dfrac{1}{\sigma\sqrt{2\pi}}e^{-v^2/2\sigma^2}$: $\dfrac{1}{2\sigma^2}=\dfrac{m}{2kT}$, so $\sigma^2=kT/m$. Trap (B) is the variance, (A) mixes in the factor 2. Note: pattern match, no integral actually needed. |
| CH 2010, Q.30 | 5.11 | **(C)** $0$ | $x$ is a constant inside the integral, so it equals $\dfrac{g(x)^2}{x}$; then $\dfrac{g(x)}{x}\to g'(0)=2$ and $g(x)\to 0$, product $\to 0$. Trap (B) 2: stopping at $g(x)/x$. |
| CH 2011, Q.28 | 5.9 | **(C)** $\pi$ | $\left[\tan^{-1}x\right]_{-\infty}^{\infty}=\dfrac{\pi}{2}-\left(-\dfrac{\pi}{2}\right)$; even integrand, so (B) 0 is the odd-function trap. |
| CH 2012, Q.27 ✓ | 5.9 | **(C)** $1$ | Put $u=ax$: $a^2\int_0^\infty xe^{-ax}dx=\int_0^\infty ue^{-u}du=\Gamma(2)=1$ (needs $a>0$). Note: reconstructed, the PDF font shows the upper limit and the minus sign as wrong glyphs; reading fixed by the key and by the same glyph swaps in Q.28-29. |
| CH 2013, Q.4 | 5.1 | **(D)** $\ln(1-e^{-x})+C$ | Multiply top and bottom by $e^{-x}$: $\int\dfrac{e^{-x}}{1-e^{-x}}dx$, numerator is the derivative of the denominator. Trap (C) is the negative of the answer. |
| CH 2013, Q.35 | 7.7 | **21.7** | $Q=\int_{373.15}^{1273.15}(20+0.005T)dT=18000+0.0025(1273.15^2-373.15^2)=21704$ J. Trap: limits in °C give 20.5. Note: thermodynamics wording, but the only step is the integral. |
| CH 2014, Q.3 ✓ | 7.7 | **(C)** real | $f^*f=\cos^2x+\sin^2x=1$, so the integral is $b-a$: always real, but negative when $b<a$, so (A) positive is the trap. |
| CH 2014, Q.29 ✓ | 7.5 | **(C)** $\mu_1>\mu_2$ and $\sigma_1^2<\sigma_2^2$ | Complete the square and match to the normal form: $f_1$ has $\mu=0$, $\sigma^2=\dfrac{1}{2\pi}$; $f_2$ has $(x+1)^2$ so $\mu=-1$, $\sigma^2=2\pi$. Trap: reading $x^2+2x+1$ as centred at $+1$. Note: pattern match; both integrate to 1. |
| CH 2015, Q.36 ✓ | 7.5 | **94.3** | Number-weighted mean $=\dfrac{\int_{50}^{150}\frac{x}{50+x}dx}{\int_{50}^{150}\frac{dx}{50+x}}$; write $\dfrac{x}{50+x}=1-\dfrac{50}{50+x}$: $\dfrac{100-50\ln2}{\ln2}=94.27$. Trap: midpoint 100. |
| CH 2015, Q.58 ✓ | 5.13 | **(C)** triangle with peak 0.50 min$^{-1}$ at $t=2$ | $E=C/\int_0^\infty C\thinspace dt$; triangle area $=\dfrac12\cdot4\cdot5=10$, so the peak becomes $5/10=0.5$. (B) fails because $E_\theta=\bar tE$ would peak at 1.0, not 2.0. Note: needs the RTD definition of $E$. |
| CH 2017, Q.46 ✓ | 5.13 | **1.0** | $\bar t=\dfrac{\int tC\thinspace dt}{\int C\thinspace dt}$; the triangle is symmetric about $t=1$, so $\bar t=1$ (area 1, first moment 1). Trap: midpoint of the plotted axis, 1.5. |
| CH 2018, Q.25 ✓ | 7.7 | **3.86** | Right side depends on $t$ only: $L=4-\int_0^{0.5}0.6\sqrt t\thinspace dt=4-0.4(0.5)^{3/2}=3.859$. Trap: reading it as $-k\sqrt L$ and solving an ODE (3.42). Note: stated as $dL/dt=$ given function of $t$; drop if any ODE wording is unwanted. |
| CH 2021, Q.35 ✓ | 7.5 | **0.070** | Mean $=\int_1^3 0.5x\thinspace dx=2$, variance $=\int_1^3 0.5(x-2)^2dx=\dfrac13$; then $\sigma_{\bar X}=\sigma/\sqrt n=\sqrt{1/3}/\sqrt{68}$. Trap: dividing by $n$, or reporting $\sigma=0.577$. Note: needs $\sigma_{\bar X}=\sigma/\sqrt n$ after the integral. |
| CH 2024, Q.12 | 7.5 | **(B)** $(-3,\ 1/4)$ | Match to the normal form: $x+3=x-(-3)$ gives $\mu=-3$; $\dfrac{1}{2\sigma^2}=8$ gives $\sigma=\dfrac14$ (prefactor $4=1/\sigma$ agrees). Traps: (A) sign of $\mu$, (D) reads the prefactor 4 as $\sigma$. Note: pattern match. |
| CH 2024, Q.47 | 5.13 | **(A)** $3\pi a^2/2$ | Polar area $\dfrac12\int_0^{2\pi}r^2d\theta=\dfrac{a^2}{2}\int_0^{2\pi}(1-2\cos\theta+\cos^2\theta)d\theta=\dfrac{a^2}{2}(2\pi+\pi)$. Trap (C) forgets the $\dfrac12$. |
| CH 2025, Q.35 | 5.13 | **0.17** (exact $1/6$) if divided by the area; 0.04 if not | The printed $E(t)$ is not normalised: $\int_0^{0.5}(1-2t)dt=\dfrac14$. So $\bar t=\dfrac{\int tE\thinspace dt}{\int E\thinspace dt}=\dfrac{1/24}{1/4}=\dfrac16$; using $\int tE\thinspace dt$ alone gives 0.04. Note: doubtful question, the accepted value cannot be confirmed from the PDF. |
| CH 2025, Q.37 | 7.5 | **(A)** $a^2/3$ | $E[x^2]=\int_0^a x^2\cdot\dfrac1a\thinspace dx=\dfrac{a^2}{3}$. Trap (B) forgets the density $1/a$. |
| CH 2026, Q.41 | 5.13 | **(D)** $6\pi$ | Same cardioid with $a=2$ (sine instead of cosine only rotates it): $\dfrac32\pi a^2=6\pi$. Trap (A) $3\pi$ drops a factor 2. |
| CH 2026, Q.65 | 5.16 | **5** | $y$ is from the centre, so walls are at $\pm0.005$: $\bar u=\dfrac{1}{0.01}\int_{-0.005}^{0.005}(7.5-3\times10^5y^2)dy=7.5-2.5=5$. Trap: integrating 0 to 0.01 gives a negative value. |

---

# 12. Practice: 25 questions with answers

All new, easy to hard. Time: 50 minutes. The answers were checked by computer (theory statements by counter-examples).
**Before each one, name the type and the method you will use.** 21 or more correct means you are ready for the 100-question set, `GATE_Practice_Problems_for_Integration.md`.


## Easy (1 mark each)

**1.** $\displaystyle\int_0^1(3x^2+4x+1)\thinspace dx=$ ______. *(NAT)*

**2.** $\displaystyle\int\frac{x}{x^2+9}\thinspace dx$ equals (plus a constant) *(MCQ)*

(A) $\ln(x^2+9)$ &emsp; (B) $\frac12\ln(x^2+9)$ &emsp; (C) $\frac13\tan^{-1}\frac x3$ &emsp; (D) $-\frac1{x^2+9}$

**3.** $\displaystyle\int_{-2}^{2}(x^5\cos x+3)\thinspace dx=$ ______. *(NAT)*

**4.** $\displaystyle\int_0^{\pi/2}\sin^5x\thinspace dx$ equals *(MCQ)*

(A) $\frac{4\pi}{15}$ &emsp; (B) $\frac{5\pi}{32}$ &emsp; (C) $\frac8{15}$ &emsp; (D) $\frac23$

**5.** $\displaystyle\int_0^\infty x^3e^{-2x}\thinspace dx=$ ______. *(NAT)*

**6.** $\displaystyle\int_0^2\lvert x^2-1\rvert\thinspace dx$ equals *(MCQ)*

(A) $\frac23$ &emsp; (B) $2$ &emsp; (C) $\frac43$ &emsp; (D) $\frac83$

**7.** Which integral converges? *(MCQ)*

(A) $\int_1^\infty\frac{dx}{\sqrt x}$ &emsp; (B) $\int_0^1\frac{dx}{x^2}$ &emsp; (C) $\int_1^\infty\frac{dx}{x^{3/2}}$ &emsp; (D) $\int_0^1\frac{dx}{x}$

**8.** $F(x)=\displaystyle\int_1^{x^2}\sqrt{1+t^3}\thinspace dt$. Then $F'(1)=$ ______ (two decimals). *(NAT)*

**9.** The area enclosed by $y=x^2$ and $y=2x$ is ______ (two decimals). *(NAT)*

**10.** The mean value of $\sin x$ over $[0,\pi]$ is *(MCQ)*

(A) $\frac12$ &emsp; (B) $\frac2\pi$ &emsp; (C) $\frac1{\sqrt2}$ &emsp; (D) $2$


## GATE level (2 marks each)

**11.** $\displaystyle\int_0^{\pi/2}\frac{\sqrt{\cos x}}{\sqrt{\sin x}+\sqrt{\cos x}}\thinspace dx$ equals *(MCQ)*

(A) $0$ &emsp; (B) $\frac\pi8$ &emsp; (C) $\frac\pi4$ &emsp; (D) $\frac\pi2$

**12.** $\displaystyle\int_1^ex\ln x\thinspace dx=$ ______ (two decimals). *(NAT)*

**13.** $\displaystyle\int_0^1\frac{dx}{x^2+4x+3}=$ ______ (three decimals). *(NAT)*

**14.** $\displaystyle\int_0^\pi\frac{x\sin x}{1+\cos^2x}\thinspace dx$ equals *(MCQ)*

(A) $\frac{\pi^2}2$ &emsp; (B) $\frac{\pi^2}4$ &emsp; (C) $\frac{\pi^2}8$ &emsp; (D) $\frac\pi2$

**15.** The region under $y=\sqrt x$ from $x=0$ to $x=4$ is revolved about the $x$-axis. The volume is ______ (one decimal). *(NAT)*

**16.** $f$ is continuous on $[0,1]$. Which statements are always true? *(MSQ)*

(A) $\int_0^1f(x)\thinspace dx=\int_0^1f(1-x)\thinspace dx$ &emsp; (B) $\int_0^1f^2dx\ge\left(\int_0^1f\thinspace dx\right)^2$ &emsp; (C) if $\int_0^1f\thinspace dx=0$ then $f(x)=0$ everywhere &emsp; (D) $\left\lvert\int_0^1f\thinspace dx\right\rvert\le\int_0^1\lvert f\rvert\thinspace dx$

**17.** The RMS value of $v(t)=3+4\sqrt2\sin\omega t$ volts is ______ V. *(NAT)*

**18.** $\displaystyle\lim_{n\to\infty}\frac{\sqrt1+\sqrt2+\dots+\sqrt n}{n\sqrt n}$ equals *(MCQ)*

(A) $\frac12$ &emsp; (B) $\frac23$ &emsp; (C) $1$ &emsp; (D) $\infty$

**19.** The length of the curve $x=\cos^3t$, $y=\sin^3t$ for $0\le t\le\frac\pi2$ is ______. *(NAT)*

**20.** A random variable has density $f(x)=kx(2-x)$ on $[0,2]$ and 0 elsewhere. $E[X^2]=$ ______. *(NAT)*


## Hard (2 marks each)

**21.** $\displaystyle\int_0^{\pi/4}\ln(1+\tan x)\thinspace dx=$ ______ (three decimals). *(NAT)*

**22.** For which values of $p$ does $\displaystyle\int_0^\infty\frac{x^p}{1+x^2}\thinspace dx$ converge? *(MSQ)*

(A) $p=-\frac12$ &emsp; (B) $p=0$ &emsp; (C) $p=1$ &emsp; (D) $p=\frac12$

**23.** $f(x)=x^2+x\displaystyle\int_0^1f(t)\thinspace dt$ for all $x$. Then $f(2)=$ ______ (two decimals). *(NAT)*

**24.** $\displaystyle\int_{-\infty}^\infty x^2e^{-2x^2}\thinspace dx=$ ______ (three decimals). *(NAT)*

**25.** $\displaystyle\lim_{x\to0}\frac1{x^3}\int_0^x(1-\cos2t)\thinspace dt$ equals *(MCQ)*

(A) $0$ &emsp; (B) $\frac13$ &emsp; (C) $\frac23$ &emsp; (D) $2$

## Quick answer key

For fast marking. The method for each question is in the next table.

| | | | | |
|---|---|---|---|---|
| 1: **4** | 2: **B** | 3: **12** | 4: **C** | 5: **0.375** |
| 6: **B** | 7: **C** | 8: **2.83** | 9: **1.33** | 10: **B** |
| 11: **C** | 12: **2.10** | 13: **0.203** | 14: **B** | 15: **25.1** |
| 16: **A, B, D** | 17: **5** | 18: **B** | 19: **1.5** | 20: **1.2** |
| 21: **0.272** | 22: **A, B, D** | 23: **5.33** | 24: **0.313** | 25: **C** |

## Methods

| Q | Answer | Section and method |
|---|---|---|
| 1 | **4** | **2.1.** $\big[x^3+2x^2+x\big]_0^1=1+2+1$. |
| 2 | **(B)** $\frac12\ln(x^2+9)$ | **5.1.** the top is half the derivative of the bottom. **Trap:** (A) drops the $\frac12$; (C) is the answer without the $x$ on top. |
| 3 | **12** | **5.5.** $x^5\cos x$ is odd × even = odd, so it gives 0. The constant gives $3\times4$. |
| 4 | **(C)** $\frac8{15}$ | **5.4.** Wallis, $\frac{4\cdot2}{5\cdot3\cdot1}$. **Trap:** (A) adds $\frac\pi2$, which belongs only to even powers. |
| 5 | **0.375** | **5.9.** $\frac{n!}{a^{n+1}}=\frac{3!}{2^4}=\frac6{16}$. |
| 6 | **(B)** $2$ | **5.7.** cut at $x=1$: $\int_0^1(1-x^2)+\int_1^2(x^2-1)=\frac23+\frac43$. **Trap:** (A) ignores the modulus. |
| 7 | **(C)** $\int_1^\infty\frac{dx}{x^{3/2}}$ | **5.10.** at $\infty$ you need $p>1$; at 0 you need $p<1$. Only (C) fits, and its value is 2. |
| 8 | **2.83** | **5.11.** $F'(x)=\sqrt{1+x^6}\cdot2x$, so $F'(1)=2\sqrt2$. **Trap:** forgetting the $2x$ gives 1.41. |
| 9 | **1.33** | **5.13.** they cross at 0 and 2. $\int_0^2(2x-x^2)dx=4-\frac83=\frac43$. |
| 10 | **(B)** $\frac2\pi$ | **5.16.** area 2, divided by the width $\pi$. **Trap:** (C) is the RMS, (D) is the integral. |
| 11 | **(C)** $\frac\pi4$ | **5.6.** the flip swaps $\sin$ and $\cos$. Half the width of the interval. |
| 12 | **2.10** | **5.2.** $u=\ln x$. $\Big[\frac{x^2}2\ln x-\frac{x^2}4\Big]_1^e=\frac{e^2+1}4$. **Trap:** at $x=1$ the second term is not 0. |
| 13 | **0.203** | **5.3.** $\frac1{(x+1)(x+3)}=\frac12\left(\frac1{x+1}-\frac1{x+3}\right)$, so $\frac12\left[\ln\frac{x+1}{x+3}\right]_0^1=\frac12\ln\frac32$. |
| 14 | **(B)** $\frac{\pi^2}4$ | **5.6.** King's rule turns the loose $x$ into $\frac\pi2$. Then $u=\cos x$: $\frac\pi2\int_{-1}^1\frac{du}{1+u^2}=\frac\pi2\cdot\frac\pi2$. **Trap:** (A) forgets to halve. |
| 15 | **25.1** | **5.15.** $\pi\int_0^4y^2dx=\pi\int_0^4x\thinspace dx=8\pi$. |
| 16 | **(A, B, D)** | **5.17.** (A) is King's rule. (B) says mean square ≥ (mean)², because $\int(f-\bar f)^2\ge0$. (C) fails for $f=x-\frac12$. |
| 17 | **5** | **7.1.** mean squares add: $9+\frac{32}2=25$. **Trap:** $3+4=7$ adds RMS values. |
| 18 | **(B)** $\frac23$ | **5.12.** $\frac1n\sum\sqrt{\frac kn}\to\int_0^1\sqrt x\thinspace dx$. |
| 19 | **1.5** | **5.14.** $\dot x^2+\dot y^2=9\sin^2t\cos^2t$, so the length is $\int_0^{\pi/2}3\sin t\cos t\thinspace dt=\frac32$. |
| 20 | **1.2** | **7.5.** total area $\frac{4k}3=1$, so $k=\frac34$. $\frac34\int_0^2(2x^3-x^4)dx=\frac34(8-6.4)$. **Trap:** the square of the mean is 1. |
| 21 | **0.272** | **5.6.** $1+\tan\left(\frac\pi4-x\right)=\frac2{1+\tan x}$. So $2I=\int_0^{\pi/4}\ln2\thinspace dx$ and $I=\frac\pi8\ln2$. |
| 22 | **(A, B, D)** | **5.10.** near 0 it behaves like $x^p$: need $p>-1$. Near $\infty$ like $x^{p-2}$: need $p<1$. So $-1<p<1$; $p=1$ just fails. |
| 23 | **5.33** | **5.17.** the integral is a **number**; call it $c$. Integrate both sides on $[0,1]$: $c=\frac13+\frac c2$, so $c=\frac23$. $f(2)=4+\frac43$. |
| 24 | **0.313** | **5.9.** even, so $2\int_0^\infty$; $u=2x^2$ gives $\frac1{2\sqrt2}\Gamma\left(\frac32\right)=\frac{\sqrt\pi}{4\sqrt2}$. |
| 25 | **(C)** $\frac23$ | **5.11.** $\frac00$. Differentiate top and bottom: $\frac{1-\cos2x}{3x^2}\to\frac{2x^2}{3x^2}$. **Trap:** (D) forgets the 3. |
