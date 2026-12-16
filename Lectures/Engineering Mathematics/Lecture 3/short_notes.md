# Engineering Mathematics - Lecture 3 : Limits (Part 01): definition, existence, indeterminate forms and methods of evaluation - Short notes

> PDF-only lecture: every source is a page of the teacher's notes, cited as `[slide N]`. Items marked **(added)** are not on the slides.

## Key concepts
- **Limit:** $\lim_{x\to a}f(x)=l$ means $f(x)$ gets close to $l$ as $x$ gets close to $a$ from both sides. $f$ need not be defined **at** $a$, but must be defined in the neighbourhood $(a-\delta,a+\delta)$. [slide 2]
- **Existence:** the limit exists only if LHL = RHL (same finite value, or both $+\infty$, or both $-\infty$). If one side goes to $+\infty$ and the other to $-\infty$, the limit DNE. [slides 3, 4, 12]

![Slide 3: Case 1 (both sides approach the same l, so the limit exists) vs Case 2 (left gives l1, right gives l2, so the limit does not exist)](slides/p03.jpg)

- **Infinity is a symbol, not a number:** write $x\to\infty$, never $x=\infty$. It does not obey the rules of algebra. [slide 6]
- **Indeterminate form:** substitution gives no unique value, so you cannot just put $x=a$. Every indeterminate form can be converted to $0/0$. [slides 7, 8]
- **Functional value vs limiting value:** $f(a)$ is the value **at** the point; $\lim_{x\to a}f(x)$ is what $f$ **approaches** near it. [slides 10, 11]
- **Oscillatory limits:** $\sin(1/x)$ and $\cos(1/x)$ keep swinging in $[-1,1]$ as $x\to0$, so the limit DNE. But $x\sin(1/x)\to0$ (zero × bounded). [slides 13-15]

![Slide 15: x sin(1/x); h → 0 multiplies a "finite but uncertain" sine, so LHL = RHL = 0](slides/p15.jpg)

- **Direct substitution** works whenever the graph is continuous (unbroken) at the point: polynomials, $e^x$, $\cos x$, $\ln x$ in its domain. [slide 20]
- **GIF, LIF, fractional part:** the limit DNE at every integer; at non-integers it equals $f(a)$. [slides 23-25]

![Slide 23: staircase graph of [x]; at x = 1 the left value is 0 and the right value is 1, so the limit does not exist](slides/p23.jpg)

- **$\sin x/x\to1^-$, $\tan x/x\to1^+$:** $y=x$ is the tangent to both at 0; it lies above $\sin x$ and below $\tan x$. [slide 41]

![Slide 41: y = x lies above sin x (so sin x / x → 1⁻) and below tan x (so tan x / x → 1⁺)](slides/p41.jpg)

- **Seven methods:** (1) direct substitution, (2) cancel common factor then substitute, (3) LHL/RHL for GIF and modulus, (4) L'Hospital, (5) series, (6) rationalisation, (7) Newton-Leibnitz. [slide 19]

## Formula sheet
**Definition and existence**
- $\lim_{x\to a}f(x)=l \iff |f(x)-l|<\epsilon$ whenever $0<|x-a|<\delta$; $|x-a|<\delta\iff a-\delta<x<a+\delta$, $|f(x)-l|<\epsilon\iff l-\epsilon<f(x)<l+\epsilon$. [slides 2, 30]
- $h$-method: LHL $=\lim_{h\to0}f(a-h)=l$, RHL $=\lim_{h\to0}f(a+h)=m$ ($h$ small, positive); limit $=l=m$ only if $l=m$. [slide 12]

**Infinity and forms**
- $\infty+\infty=\infty$, $\infty\times\infty=\infty$. [slide 6]
- Indeterminate: $\frac00,\ \frac\infty\infty,\ 0\times\infty,\ \infty-\infty,\ 1^\infty,\ 0^0,\ \infty^0$. [slide 7]
- Not indeterminate: $\infty^\infty=\infty,\ 0^\infty=0,\ \frac0\infty=0,\ \frac\infty0=\infty,\ \infty+\infty=\infty$. [slide 9]
- To $0/0$: $\frac{e^x}{x}=\frac{x^{-1}}{e^{-x}}$, $\ x\cot x=\frac{x}{\tan x}$. [slide 8]

**Limit laws** ($L=\lim f$, $M=\lim g$, both real) [slides 16, 17]
- $\lim(f\pm g)=L\pm M$; $\lim kf=kL$; $\lim fg=LM$; $\lim\frac fg=\frac LM$ (needs $M\ne0$).
- $\lim f^n=L^n$ ($n$ positive integer); $\lim\sqrt[n]{f}=L^{1/n}$ (if $n$ even, needs $f(x)\ge0$ near $c$).
- Polynomial: $\lim_{x\to c}P(x)=P(c)$; rational: $\lim_{x\to c}\frac{P}{Q}=\frac{P(c)}{Q(c)}$ (needs $Q(c)\ne0$).
- Sandwich: $g\le f\le h$ near $c$ (except possibly at $c$) and $\lim g=\lim h=L\Rightarrow\lim f=L$. [slide 18]
- Direct substitution: $\lim_{x\to a}f(x)=f(a)$ if $f$ continuous at $a$. [slide 20]

**GIF / fractional part** [slides 23-25]
- $\lim_{x\to I^-}[x]=I-1$, $\lim_{x\to I^+}[x]=I$ ($I$ integer). $\{x\}=x-[x]$: at an integer RHL $=0$, LHL $=1^-$.

**L'Hospital** [slide 32]
- $\lim\frac fg=\lim\frac{f'}{g'}=\lim\frac{f''}{g''}=\dots$, only for $0/0$ or $\infty/\infty$; repeat while the form persists.

**Series** [slides 34-36]
- $(1+x)^n=1+nx+\frac{n(n-1)}{2!}x^2+\dots$
- $a^x=1+x\log a+\frac{(x\log a)^2}{2!}+\dots$ (natural log); $e^x=1+x+\frac{x^2}{2!}+\frac{x^3}{3!}+\dots$
- $\log(1+x)=x-\frac{x^2}2+\frac{x^3}3-\dots$; $\log(1-x)=-x-\frac{x^2}2-\frac{x^3}3-\dots$ ($|x|<1$)
- $\sin x=x-\frac{x^3}{3!}+\frac{x^5}{5!}-\dots$; $\cos x=1-\frac{x^2}{2!}+\frac{x^4}{4!}-\dots$
- $\tan x=x+\frac{x^3}3+\frac{2x^5}{15}+\dots$; $\tanh x=x-\frac{x^3}3+\frac{2x^5}{15}-\dots$
- $\sinh x=x+\frac{x^3}{3!}+\frac{x^5}{5!}+\dots$; $\cosh x=1+\frac{x^2}{2!}+\frac{x^4}{4!}+\dots$
- Low priority: $(1+x)^{1/x}=e\left(1-\frac x2+\frac{11}{24}x^2-\dots\right)$; $\sin^{-1}x=x+\frac12\frac{x^3}3+\frac{1\cdot3}{2\cdot4}\frac{x^5}5+\dots$; $\cos^{-1}x=\frac\pi2-\sin^{-1}x$; $\tan^{-1}x=x-\frac{x^3}3+\frac{x^5}5-\dots$ ($|x|<1$)

**Standard results** [slides 37-41]
- $\frac{\sin x}{x}=1-\frac{x^2}{3!}+\dots\to1^-$, so $\lim_{x\to0}\left[\frac{\sin x}{x}\right]=0$.
- $\frac{\tan x}{x}=1+\frac{x^2}{3}+\dots\to1^+$, so $\lim_{x\to0}\left[\frac{\tan x}{x}\right]=1$.

## Traps to remember
- Never substitute $x=a$ blindly when it gives an indeterminate form. [slide 7]
- $\infty-\infty$ and $\infty/\infty$ are **not** 0 or 1. $1^\infty,0^0,\infty^0$ **are** indeterminate; $0^\infty,\infty^\infty,0/\infty,\infty/0$ are **not**. [slides 6, 7, 9]
- Same expression is not the same value: $\cos(1/x)$ gives $\cos(\infty)$ on both sides, yet the limit DNE. [slide 14]
- $25/x$ or $1/x$ at 0: $-\infty$ vs $+\infty$, so DNE; $1/x^2$ at 0: both $+\infty$, so limit $=\infty$. [slides 4, 5]
- LHL with $h$: $x=a-h$ and $|-h|=h$, so $\frac{|-h|}{-h}=-1$. Signum limit DNE at 0. [slides 26, 27]
- GIF of a limit near 1 depends on the side: $[\sin x/x]\to0$ but $[\tan x/x]\to1$. [slides 29, 38, 40]
- Domain edge: $[\sin^{-1}x]$ at $x=1$ has no RHL; teacher's verdict: DNE. [slide 28]
- L'Hospital: differentiate top and bottom **separately**, and only for $0/0$ or $\infty/\infty$. [slide 32]
- **(added)** $\sin x/x\to1$ only in radians; $\lim\frac{\sin x^\circ}{x}=\frac{\pi}{180}$. [slide 43]

## Exam pointers
- Marked must-know (**SN): existence (LHL = RHL), infinity algebra, the 7 indeterminate and the non-indeterminate forms, $h$-method, limit laws (root rule), sandwich theorem, GIF/LIF/fractional-part rule, series, $\sin x/x$ and $\tan x/x$ notes. [slides 3-4, 6-7, 9, 12, 16-18, 20, 25, 34-35, 38, 40]
- Question types: MCQs with options like 0, 1/2, 1, 2, ∞, DNE; NAT values; finding constants $a,b$; finding $\delta$ for a given $\epsilon$. [slides 31, 44-67]
- Approach: substitute → if $0/0$, factorise → else L'Hospital or series → for GIF, modulus, signum or integer points use LHL/RHL with $h$. [slides 19-22, 32]
- Finding $\delta$: solve $|f(x)-L|<\epsilon$ for an interval around $c$, then take $\delta$ = distance from $c$ to the nearer endpoint (Example 05: $2<x<10$ around 5 gives $\delta=3$). [slides 30, 31]

![Slide 31: Example 05; solving |√(x−1) − 2| < 1 gives 2 < x < 10, and the centred interval around 5 that fits inside has δ = 3](slides/p31.jpg)

- **(added)** For $x\to\infty$ ratios, compare highest powers; bounded $\sin x,\cos x$ terms do not matter. [slide 62]
- Low priority: inverse-trig series and $(1+x)^{1/x}$ ("Not very important"). [slides 34, 36]

## Quick self-test
1. $\lim_{x\to0}\left[\sin\left(\frac{|x|}{x}\right)\right]$, $[\cdot]$ = GIF? [slide 26]
   **Answer:** LHL $=[-\sin1]=-1$, RHL $=[\sin1]=0$, so DNE.
2. $\lim_{x\to2}\frac{x^6-24x-16}{x^3+2x-12}$? [slides 32, 33]
   **Answer:** $0/0$; L'Hospital: $\frac{6(32)-24}{3(4)+2}=\frac{168}{14}=12$.
3. Which of $0^\infty$, $1^\infty$, $\infty/0$, $\infty^0$ are indeterminate? [slides 7, 9]
   **Answer:** $1^\infty$ and $\infty^0$. ($0^\infty=0$, $\infty/0=\infty$.)
4. $\lim_{x\to0}\left[\frac{\tan x}{x}\right]$ and $\lim_{x\to0}\left[\frac{\sin x}{x}\right]$? [slides 38, 40]
   **Answer:** 1 (since $\tan x/x\to1^+$) and 0 (since $\sin x/x\to1^-$).
5. $\lim_{x\to1}\frac{x^3-x^2\log x+\log x-1}{x^2-1}$? [slide 22]
   **Answer:** $\frac{(x^3-1)-\log x(x^2-1)}{x^2-1}=\frac{x^2+x+1}{x+1}-\log x\to\frac32$.
