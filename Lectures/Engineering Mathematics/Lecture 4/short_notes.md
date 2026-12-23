# Engineering Mathematics - Lecture 4 : Limits Part-02 (inverse-trig, log and exponential limits, indeterminate forms $1^\infty$, $0^0$, $\infty^0$, $\infty-\infty$, finding parameters, double limits, Newton–Leibniz) - Short notes

> PDF-only lecture: every item is tagged `[slide N]`.

## Key concepts
- **Exact vs practical value:** several standard limits equal 1 exactly, but approach it from one side ($1^+$ above, $1^-$ below). The side decides the greatest-integer value: $[1^+]=1$, $[1^-]=0$ [slides 2–5].
- **Graph test:** compare the curve with $y=x$ near the origin. Above the line gives $1^+$, below gives $1^-$ ($\sin^{-1}x$, $\tan x$, $e^x-1$ above; $\sin x$, $\tan^{-1}x$, $\ln(1+x)$ below) [slides 6, 8, 10]. **Correction:** this reads the side for $x>0$. For $x<0$, dividing by a negative $x$ reverses it. $\sin$, $\tan$ and their inverses are odd, so both sides agree; for $e^x-1$ and $\ln(1+x)$ the two sides differ.
- **Inverse or reciprocal flips the side:** $\frac{\sin x}{x}\to1^-$ but $\frac{\sin^{-1}x}{x},\frac{x}{\sin x}\to1^+$; $\frac{\tan x}{x}\to1^+$ but $\frac{\tan^{-1}x}{x},\frac{x}{\tan x}\to1^-$ [slide 7].

![Slide 7: tree diagram of 1⁺/1⁻ for sin, tan, their inverses and reciprocals](slides/p07.jpg)

- **$0/0$, $\infty/\infty$:** L'Hospital, repeated until the form is no longer indeterminate [slides 15–18].
- **$0\times\infty$:** write $f g=\frac{f}{1/g}$ to get $0/0$ or $\infty/\infty$, then L'Hospital [slides 16–18].
- **Case 02, $1^\infty$:** $f\to1$, $g\to\infty$; use $e^{L}$ with $L=\lim(f-1)g$ [slide 19].
- **Case 03, $\infty^0$ / $0^0$:** take logs: $\ln y=\lim g\ln f=L$, $y=e^L$ [slide 26].
- **Case 04, $\infty-\infty$:** LCM ("general form") or rationalise to get $0/0$ or $\infty/\infty$, then L'Hospital [slide 29].

![Slide 29: Case 04 tree, ∞ − ∞ goes to 0/0 or ∞/∞ by the general form or by rationalising, then L'Hospital](slides/p29.jpg)

- **Finding parameters:** Taylor-expand, make every negative-power-of-$x$ coefficient zero, then set the constant term equal to the given limit [slides 33–34].
- **Double limit:** compute iterated limits $L_1=\lim_{x\to a}\lim_{y\to b}f=l$ and $L_2=\lim_{y\to b}\lim_{x\to a}f=m$; $l=m$ means the limit is $l$, $l\neq m$ means DNE [slide 38].
- **Newton–Leibniz:** differentiate an integral with variable limits directly, without integrating first [slide 40].

## Formula sheet
- $\lim_{x\to0}\frac{\sin^{-1}x}{x}=1^+$, $\left[\cdot\right]\to1$; series $\frac{\sin^{-1}x}{x}=1+\frac{x^2}{3!}+\dots$ [slides 2, 3]
- $\lim_{x\to0}\frac{\tan^{-1}x}{x}=1^-$, $\left[\cdot\right]\to0$; series $1-\frac{x^2}{3}+\dots$ [slides 4, 5]
- $\ln(1+x)=x-\frac{x^2}{2}+\frac{x^3}{3}-\dots$ ($-1<x\le1$); $\lim_{x\to0}\frac{\ln(1+x)}{x}=1$. $x\to0^+$: $1^-$, $\left[\cdot\right]\to0$; $x\to0^-$: $1^+$, $\left[\cdot\right]\to1$; so two-sided $\left[\cdot\right]$ DNE (slide gives only $1^-$ and 0) [slide 8]
- $e^x=1+x+\frac{x^2}{2!}+\dots$; $\lim_{x\to0}\frac{e^x-1}{x}=1$. $x\to0^+$: $1^+$, $\left[\cdot\right]\to1$; $x\to0^-$: $1^-$, $\left[\cdot\right]\to0$; so two-sided $\left[\cdot\right]$ DNE (slide gives only $1^+$ and 1) [slide 10]
- $\lim_{x\to0}\frac{a^x-1}{x}=\ln a$ ($a>0$) [slide 11]
- $\lim_{x\to0}\frac{\log_a(1+x)}{x}=\log_a e$; e.g. $\lim\frac{\log_{10}(1+h)}{h}=\log_{10}e=0.4343$ [slides 9, 13]
- $\lim_{x\to a}\frac{x^n-a^n}{x-a}=na^{n-1}$ [slide 12]
- $\lim_{x\to0}\frac{\sin x}{x}=1^-$, $\lim_{x\to0}\frac{\tan x}{x}=1^+$, $\lim_{x\to\infty}\frac{\sin x}{x}=0$ [slides 12, 13]
- $\lim_{x\to0}\frac{1-\cos mx}{x^2}=\frac{m^2}{2}$, $\lim_{x\to0}\frac{1-\cos mx}{1-\cos nx}=\frac{m^2}{n^2}$ [slides 12, 13]
- $\lim_{x\to0}(1+x)^{1/x}=e$, $\lim_{x\to\infty}(1+\frac1x)^x=e$, $\lim_{x\to\infty}(1+\frac ax)^{x/a}=e$ [slide 13]
- **$1^\infty$:** $\lim f^g=e^{L}$, $L=\lim[f(x)-1]\,g(x)$ (needs $f\to1$, $g\to\infty$; uses $\ln(1+h)\approx h$) [slide 19]

![Slide 19: derivation of the 1^∞ shortcut lim f^g = e^L with L = lim [f(x) − 1] g(x)](slides/p19.jpg)

- **$\infty^0$, $0^0$:** $\ln y=\lim g\ln f=L$, $y=e^L$ [slide 26]
- Shortcuts: $\frac{a^x-b^x}{x}\to\ln\frac ab$; $\frac{(ab)^x-a^x-b^x+1}{x^2}=\frac{(a^x-1)(b^x-1)}{x^2}\to\ln a\ln b$ [slide 11]
- Series for parameter questions: $\cos x=1-\frac{x^2}{2!}+\frac{x^4}{4!}-\dots$, $\sin x=x-\frac{x^3}{3!}+\frac{x^5}{5!}-\dots$ [slides 33, 34]
- **Newton–Leibniz:** $\frac{d}{dx}\int_{h(x)}^{g(x)}f(t)\,dt=f(g(x))\,g'(x)-f(h(x))\,h'(x)$ (limits depend on $x$) [slide 40]

![Slide 40: Newton–Leibniz theorem, boxed formula d/dx ∫ from h(x) to g(x) of f(t) dt = f(g(x))·g'(x) − f(h(x))·h'(x)](slides/p40.jpg)

## Traps to remember
- With a greatest-integer bracket, "limit = 1" is not enough: find $1^+$ or $1^-$ first [slides 3, 5, 8, 10].
- Do not mix up $(1+x)^{1/x}$ with $x\to0$ and $(1+\frac1x)^x$ with $x\to\infty$ (circled on the slide) [slide 13].
- After each L'Hospital step, substitute again; it may still be $0/0$ (Q7, Q13, Q18 needed two or more steps) [slides 15, 23, 30].
- Keep chain-rule factors: $\frac{d}{dx}\cot\frac{\pi x}{2}$ brings an extra $\frac\pi2$ (Q9) [slide 17].
- Use the $1^\infty$ shortcut only when the base tends to 1. In Q22 the base tends to $\frac{1-a}{2}$, so base and exponent were evaluated separately [slides 35–36].
- Taking $\ln$ needs a positive base: in Q22 the accepted $a=2$ gives base $\to-\frac12$ (added caution) [slides 35–36].
- In parameter questions, kill all negative powers of $x$ before matching the constant term [slides 33–34].
- Newton–Leibniz: multiply by the derivative of the limit; a constant limit contributes 0 [slides 40, 41].
- Trust your working over the options: Q15 gave $a=1$, marked "NOT" (none of the options) [slide 25].

## Exam pointers
- Slides marked "**SN" (must-know): $\sin^{-1}$/$\tan^{-1}$ notes and graphs, log and exp limits, the standard limits table (1)–(15), Case 02 and Case 03, double limits, Newton–Leibniz [slides 3, 5, 6, 8, 10, 12, 13, 19, 20, 26, 38, 40].
- Approach: substitute first to identify the form, then pick the tool: L'Hospital ($0/0$, $\infty/\infty$, $0\times\infty$), $e^L$ shortcut ($1^\infty$), logs ($0^0$, $\infty^0$), LCM/rationalise ($\infty-\infty$) [slides 14–31].
- For $x\to\infty$ put $h=\frac1x$; for $x\to a$ put $h=x-a$ [slides 9, 24].
- MCQ and numerical questions both appear (Q15, Q23, assignment Q2, Q11, Q12, Q19, Q20) [slides 25, 37, 44, 53, 54, 61, 62]. No GATE weightage is written on the slides.

## Quick self-test
1. $\lim_{x\to0}\left[\frac{\tan^{-1}x}{x}\right]$ and $\lim_{x\to0^+}\left[\frac{e^x-1}{x}\right]$?
   **Answer:** 0 (value is $1^-$) and 1 (value is $1^+$ from the right) [slides 5, 10]. From the left the second one is 0, so for two-sided $x\to0$ it DNE.
2. $\lim_{x\to0}\left(\frac{\tan x}{x}\right)^{1/x^2}$?
   **Answer:** $1^\infty$; $L=\lim\frac{\tan x-x}{x^3}=\frac13$, so $e^{1/3}$ [slide 23].
3. $\lim_{x\to0}x^x$?
   **Answer:** $0^0$; $L=\lim x\ln x=\lim\frac{\ln x}{1/x}=0$, so $e^0=1$ [slide 28].
4. $\lim_{x\to0}\left(\frac1{x^2}-\frac1{\sin^2x}\right)$?
   **Answer:** LCM then L'Hospital twice: $-\frac13$ [slide 30].
5. If $\lim_{x\to0}\frac{A+B\cos x+C\sin x}{x^2}=2$, find $A,B,C$.
   **Answer:** $A+B=0$, $C=0$, $-\frac B2=2$, so $A=4$, $B=-4$, $C=0$ [slide 33].
