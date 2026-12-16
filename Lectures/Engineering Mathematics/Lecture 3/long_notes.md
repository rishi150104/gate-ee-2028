# Engineering Mathematics - Lecture 3 : Limits (Part 01): definition, existence, indeterminate forms and methods of evaluation

> PDF-only lecture: there is no video or transcript. Everything below comes from the teacher's slides and handwritten notes, cited as `[slide N]`. Steps marked **(added)** are not on the slides; they were added so you can follow the working.

## 1. Lecture overview

**Agenda (in slide order)**
1. Title: "Limits Part - 01" [slide 1]
2. Definition of a limit: neighbourhood, the $\epsilon$-$\delta$ form [slide 2]
3. When a limit exists: LHL vs RHL, infinite limits [slides 3-4]
4. Limit at a point: three short examples ($25/x$ at 5, $25/x$ at 0, $|x|/x$ at 0) [slide 5]
5. Infinity as a concept, and algebra with $\infty$ [slide 6]
6. The seven standard indeterminate forms; converting them to $0/0$; forms that are not indeterminate [slides 7-9]
7. Functional value vs limiting value, using $\sin x/x$ [slides 10-11]
8. The $h$-method for computing a limit at a point (LHL = RHL algorithm) [slide 12]
9. Oscillatory limits: $\sin(1/x)$, $\cos(1/x)$, $x\sin(1/x)$ [slides 13-15]
10. Theorems on limits: limit laws, polynomials, rational functions, sandwich theorem [slides 16-18]
11. Methods of solving limits (list of 7) [slide 19]
12. Direct substitution; factorisation then substitution [slides 20-22]
13. Limits of the greatest integer function (GIF), the fractional part, and LIF [slides 23-25]
14. Examples 01-05: GIF with modulus, signum-type function, $[\sin^{-1}x]$, $[\sin x/x]$, finding $\delta$ for a given $\epsilon$ [slides 26-31]
15. L'Hospital's rule, with a worked example [slides 32-33]
16. Important series expansions (15 series) [slides 34-36]
17. $\sin x/x$ and $\tan x/x$: series method, "practical" values $1^-$ and $1^+$, and the graphs behind them [slides 37-41]
18. Practice questions (5) [slides 42-47] and assignment questions (19) [slides 48-67]

**Prerequisites assumed**
- Functions, domain and range; modulus, signum, greatest integer function $[x]$, fractional part $\{x\}$, inverse trig functions (domain of $\sin^{-1}x$ is $[-1,1]$) [slides 5, 23-28]
- Basic differentiation, needed for L'Hospital's rule [slides 32-33, 37, 39]
- Binomial expansion and the Maclaurin series of standard functions [slides 34-36]

## 2. Concepts and intuition

### 2.1 What a limit means
- $\lim_{x\to a} f(x) = l$ is read "the limit of $f(x)$ as $x$ **tends to** $a$ is $l$". [slide 2]
- Intuition: as $x$ approaches $a$ from numbers just greater or just smaller than $a$, $f(x)$ tends to move closer to $l$. [slide 2]
- **Neighbourhood of $a$**: the open interval $(a-\delta, a+\delta)$. [slide 2]
- $f(x)$ **may or may not be defined at $x=a$ itself**, but it **must be well defined in the neighbourhood** of $x=a$ (the hatched region on the number line). To find the limit at $x=a$, first make sure $f$ is well defined around $a$. [slide 2]
- Unpacking the inequalities (handwritten) [slide 2]:
  - $|x-a|<\delta \iff -\delta < x-a < \delta \iff a-\delta < x < a+\delta$, so $x$ lies in the neighbourhood.
  - $|f(x)-l|<\epsilon \iff l-\epsilon < f(x) < l+\epsilon$, so $f(x)$ lies in a small band around $l$.

![Slide 2: the δ-neighbourhood of a on the number line; f must be defined around a but need not be defined at a](slides/p02.jpg)

### 2.2 When a limit exists (left and right tendency)
- **Case 1:** the left tendency equals the right tendency, so the limit exists: $\lim_{x\to a} f(x)=l$. In the graph, arrows from both sides meet at $y=l$. [slide 3]
- **Case 2:** the left tendency differs from the right tendency. Approaching from the left gives $y=l_1$ and from the right gives $y=l_2$, so $\lim_{x\to a}f(x)$ **does not exist**. [slide 3]
- The teacher marked this topic "**SN". [slides 3, 4]

![Slide 3: Case 1 (both sides approach the same l, so the limit exists) vs Case 2 (left gives l1, right gives l2, so the limit does not exist)](slides/p03.jpg)

### 2.3 A limit need not be a finite number
- A limit can be $\infty$. Example: a function symmetric about the y-axis that shoots up on both sides of 0 (like $1/x^2$). Here $\lim_{x\to 0^+}f(x)=\infty$ and $\lim_{x\to0^-}f(x)=\infty$, so $\lim_{x\to0}f(x)=\infty$. The orange dotted lines at $0-\delta$ and $0+\delta$ show both sides going to $+\infty$. [slide 4]
- Counter-case (like $1/x$): $\lim_{x\to0^-}f(x)=-\infty$ and $\lim_{x\to0^+}f(x)=+\infty$, so the **limit does not exist**. [slide 4]
- Even if $f(x)$ is well defined in the neighbourhood of $x=a$, that does **not** guarantee $\lim_{x\to a}f(x)=f(a)$, because the LHL may not equal the RHL. [slide 4]

![Slide 4: left graph has both sides going to +∞ (limit = ∞); right graph goes to −∞ on the left and +∞ on the right (limit does not exist)](slides/p04.jpg)

### 2.4 Infinity
- Infinity is a **symbol, not a number**. It describes a variable that keeps increasing and passes every bound. [slide 6]
- Writing $x=\infty$ is meaningless; write $x\to\infty$. [slide 6]
- $-\infty$ describes a variable that keeps decreasing and passes every bound. [slide 6]
- **Infinity does not obey the rules of algebra** (boxed, marked **SN): $\infty+\infty=\infty$, $\infty\times\infty=\infty$, but $\infty-\infty$ and $\infty/\infty$ are **indeterminate**. [slide 6]
- "$\infty$ cannot be treated as a number". This is the reason $\cos(\infty)$ and $\cos(-\infty)$ cannot be given a value. [slide 14]

### 2.5 Indeterminate forms
- There are seven standard indeterminate forms: $\frac00,\ \frac{\infty}{\infty},\ 0\times\infty,\ \infty-\infty,\ 1^\infty,\ 0^0,\ \infty^0$ (marked **SN). [slide 7]
- Examples of how they arise [slide 7]:
  - $\lim_{x\to0}\frac{\sin x}{x}$ gives $\frac{\sin 0}{0}=\frac00$
  - $\lim_{x\to\infty}\frac{e^x}{x}$ gives $\frac{e^\infty}{\infty}=\frac{\infty}{\infty}$
  - $\lim_{x\to0}x\cot x$ gives $0\times\infty$
- Key message (in red): **"we cannot just put $x=a$ in $\lim_{x\to a}f(x)$"** whenever substituting gives an indeterminate form. [slide 7]
- **Every indeterminate form can be converted into $0/0$** [slide 8]:
  - $\lim_{x\to\infty}\frac{e^x}{x}=\lim_{x\to\infty}\frac{x^{-1}}{e^{-x}}=\frac00$
  - $\lim_{x\to0}x\cot x=\lim_{x\to0}\frac{x}{\tan x}=\frac00$
- **Forms that are NOT indeterminate** (marked **SN): $\infty^\infty=\infty$, $0^\infty=0$, $\frac0\infty=0$, $\frac\infty0=\infty$, $\infty+\infty=\infty$. [slide 9]

### 2.6 Functional value vs limiting value
- For $f(x)=\frac{\sin x}{x}$, the graph has its peak at $x=0$. The point exactly at 0 is labelled "function value" (1). Approaching from $0^-$ ("left tendency") and from $0^+$ ("right tendency"), the curve is at height $1^-$, just below 1. [slide 10]
- **Functional value** at $x=0$: $f(x)|_{x=0}=f(0)=1$ (as written on the slide). [slide 11]
- **Limiting value** at $x=0$: $\lim_{x\to0}f(x)$, found from the [slide 11]:
  - LHL: $\lim_{x\to0^-}f(x)=1=l$
  - RHL: $\lim_{x\to0^+}f(x)=1=m$
  - Since $l=m$ (LHL = RHL), the limit exists and equals 1.
- So the functional value is the value **at** the point; the limiting value is what the function **approaches** near the point. They are different ideas, even when they happen to be equal.

![Slide 10: sin x / x near 0; the left and right tendencies approach 1⁻ while the function value is marked at 1](slides/p10.jpg)

### 2.7 Oscillatory limits
- An oscillating function swings between two values, so we cannot pin down the value of the function or its limit. [slide 13]
- "Sine always oscillates between $-1$ and $1$". The same holds for cosine. [slides 13, 14]
- $\sin(1/x)$ and $\cos(1/x)$ as $x\to0$: the argument goes to $\pm\infty$, the function keeps oscillating, so the **limit does not exist (DNE)**. [slides 13, 14]
- $x\sin(1/x)$ as $x\to0$: the factor $x\to0$ while $\sin(1/x)$ stays "finite but uncertain" (bounded between $-1$ and 1). Their product goes to 0, so the limit **exists and equals 0**. [slide 15]

![Slide 15: x sin(1/x); h → 0 multiplies a "finite but uncertain" sine, so LHL = RHL = 0](slides/p15.jpg)

### 2.8 Sandwich (squeeze) theorem idea
- If $f$ is trapped between two functions that have the same limit $L$ at $c$, then $f$ is squeezed to $L$ too. It is also called the **Squeeze Theorem** or the **Pinching Theorem**. [slide 18]

### 2.9 When direct substitution works
- **"Always use [direct substitution] whenever the graph of the function is continuous."** It is usually used for polynomials. [slide 20]
- For $x^2+2x+3$ and $e^x$, the "graph of both functions is continuous, does not break at any point", so you can substitute directly. [slide 20]

### 2.10 GIF, LIF and fractional part near integers
- The graph of $[x]$ (GIF) is a staircase that jumps at every integer. At an integer $I$: the LHL is $I-1$ and the RHL is $I$, so the limit does not exist at any $x\in\mathbb Z$. At a non-integer point, LHL = RHL and the limit exists. [slide 23]
- The graph of $\{x\}=x-[x]$ is a sawtooth: it rises from 0 towards 1 on each unit interval and drops back to 0 at every integer. At an integer the RHL is 0 and the LHL is $1^-\approx1$, so the limit does not exist at $x\in\mathbb Z$. At non-integers LHL = RHL and the limit exists. [slide 24]
- General rule (marked **SN) for GIF, LIF and the fractional part: $\lim_{x\to a}f(x)$ **DNE for all $a\in\mathbb Z$**, and $\lim_{x\to a}f(x)=f(a)$ for all $a\notin\mathbb Z$. [slide 25]

![Slide 23: staircase graph of [x]; at x = 1 the left value is 0 and the right value is 1, so the limit does not exist](slides/p23.jpg)

![Slide 24: sawtooth graph of {x} = x − [x]; at x = 1, RHL = 0 and LHL = 1⁻](slides/p24.jpg)

### 2.11 Domain restriction
- For $\sin^{-1}x$, the domain is $[-1,1]$, so at $x=1$ we cannot go beyond $x=1$. "Only LHL can be computed". The teacher concludes that the limit DNE. [slide 28]

### 2.12 Why $\sin x/x\to1^-$ and $\tan x/x\to1^+$ (graphical interpretation)
- The slope of $\sin x$ at 0 is $\frac{d}{dx}(\sin x)|_{x=0}=\cos0=1$, the same as the slope of $y=x$. So $y=x$ is the tangent to $\sin x$ at the origin. [slide 41]
- For $x>0$ near 0, the line $y=x$ lies **above** $\sin x$. So $\sin x<x$, which gives $\frac{\sin x}{x}<1$ and therefore $\lim_{x\to0}\frac{\sin x}{x}=1^-$. [slide 41]
- $y=x$ is also the tangent to $y=\tan x$ at the origin, but here $x<\tan x$ (the tan curve lies above the line). So $\frac{\tan x}{x}>1$ and $\lim_{x\to0}\frac{\tan x}{x}=1^+$. [slide 41]
- The series confirm this: $\frac{\sin x}{x}=1-\frac{x^2}{3!}+\dots$ (slightly less than 1) and $\frac{\tan x}{x}=1+\frac{x^2}{3}+\dots$ (slightly more than 1). [slides 38, 40]

![Slide 41: y = x lies above sin x (so sin x / x → 1⁻) and below tan x (so tan x / x → 1⁺)](slides/p41.jpg)

## 3. Definitions

- **Limit ($\epsilon$-$\delta$ definition):** $\lim_{x\to a}f(x)=l$ if $|f(x)-l|<\epsilon$ for all $x$ whenever $|x-a|<\delta$, where $\delta$ and $\epsilon$ are sufficiently small positive numbers. [slide 2]
  - The formal version on slide 30 uses a punctured neighbourhood: $|f(x)-L|<\epsilon$ whenever $0<|x-c|<\delta$. [slide 30]
- **Neighbourhood of $a$:** the open interval $(a-\delta, a+\delta)$. [slide 2]
- **"Tending to" ($\to$):** approaching a value without necessarily reaching it. [slide 2]
- **Left Hand Limit (LHL):** $\lim_{x\to a^-}f(x)=\lim_{h\to0}f(a-h)$. [slide 12]
- **Right Hand Limit (RHL):** $\lim_{x\to a^+}f(x)=\lim_{h\to0}f(a+h)$. [slide 12]
- **$h$:** a very small positive number. [slide 12]
- **Existence of a limit:** the limit exists at $x=a$ when LHL = RHL, i.e. both are the same finite number, both are $+\infty$, or both are $-\infty$. If $l\ne m$, the limit does not exist. [slide 12]
- **Determinate form:** substitution gives a unique value. Example: $\lim_{x\to5}\frac{25}{x}=\frac{25}{5}=5$, a "determinate form (unique solution)". [slide 5]
- **Indeterminate form:** an expression such as $0/0$, $\infty/\infty$, $0\cdot\infty$, $\infty-\infty$, $1^\infty$, $0^0$ or $\infty^0$, whose value cannot be decided by substitution alone. [slide 7]
- **Infinity ($\infty$):** a symbol (not a number) for a variable that keeps increasing and passes every bound. **$-\infty$** is the same for a variable that keeps decreasing. [slide 6]
- **Functional value:** the value $f(a)$ of the function at the point itself. [slide 11]
- **Limiting value:** $\lim_{x\to a}f(x)$, the value the function approaches near the point. [slide 11]
- **Oscillatory limit:** the function swings between two values near the point, so no single limit can be found. [slide 13]
- **Greatest Integer Function (GIF), $[x]$:** the greatest integer less than or equal to $x$ (written as "[.] GIF" on the slides). [slides 23, 38, 40]
- **Fractional part:** $\{x\}=x-[x]$. [slide 24]
- **LIF:** listed with GIF and the fractional part as functions whose limit DNE at integers (most likely the least integer function, $\lceil x\rceil$). [slide 25]
- **Signum function:** $\operatorname{sgn}(x)=\frac{|x|}{x}$ ($+1$ for $x>0$, $-1$ for $x<0$). Its limit does not exist at the origin. [slides 5, 27]
- **Sandwich / Squeeze / Pinching theorem:** see the Formulas table and section 2.8. [slide 18]

## 4. Formulas

| Formula | Meaning of symbols | Conditions / when valid | Source |
|---|---|---|---|
| $\lim_{x\to a}f(x)=l \iff \lvert f(x)-l\rvert<\epsilon$ whenever $\lvert x-a\rvert<\delta$ | $\epsilon,\delta$: small positive numbers; $l$: limit | $f$ well defined in the neighbourhood of $a$ | [slide 2] |
| $\lvert x-a\rvert<\delta \iff a-\delta<x<a+\delta$; $\ \lvert f(x)-l\rvert<\epsilon\iff l-\epsilon<f(x)<l+\epsilon$ | neighbourhood and band | always | [slide 2] |
| $\text{LHL}=\lim_{x\to a^-}f(x)=\lim_{h\to0}f(a-h)=l$ | $h$: very small positive number | | [slide 12] |
| $\text{RHL}=\lim_{x\to a^+}f(x)=\lim_{h\to0}f(a+h)=m$ | | | [slide 12] |
| $\lim_{x\to a}f(x)=l=m$ | | exists only if $l=m$ (both finite, both $+\infty$ or both $-\infty$) | [slide 12] |
| $\infty+\infty=\infty,\ \infty\times\infty=\infty$ | | | [slide 6] |
| $\infty-\infty,\ \infty/\infty$: indeterminate | | | [slide 6] |
| Indeterminate: $\frac00,\frac\infty\infty,0\times\infty,\infty-\infty,1^\infty,0^0,\infty^0$ | | | [slide 7] |
| Not indeterminate: $\infty^\infty=\infty,\ 0^\infty=0,\ \frac0\infty=0,\ \frac\infty0=\infty,\ \infty+\infty=\infty$ | | | [slide 9] |
| Sum rule: $\lim(f+g)=L+M$ | $L=\lim_{x\to c}f$, $M=\lim_{x\to c}g$ | $L,M$ real | [slide 16] |
| Difference rule: $\lim(f-g)=L-M$ | | $L,M$ real | [slide 16] |
| Constant multiple rule: $\lim(k\cdot f)=k\cdot L$ | $k$: real constant | | [slide 16] |
| Product rule: $\lim(f\cdot g)=L\cdot M$ | | | [slide 16] |
| Quotient rule: $\lim\frac{f}{g}=\frac LM$ | | $M\ne0$ | [slide 16] |
| Power rule: $\lim[f(x)]^n=L^n$ | | $n$ a positive integer | [slide 16] |
| Root rule: $\lim\sqrt[n]{f(x)}=\sqrt[n]{L}=L^{1/n}$ | | $n$ a positive integer; if $n$ is even, assume $f(x)\ge0$ on an interval containing $c$ (boxed, **SN) | [slide 16] |
| $\lim_{x\to c}P(x)=P(c)=a_nc^n+a_{n-1}c^{n-1}+\dots+a_0$ | $P$: polynomial | always | [slide 17] |
| $\lim_{x\to c}\frac{P(x)}{Q(x)}=\frac{P(c)}{Q(c)}$ | $P,Q$: polynomials | $Q(c)\ne0$ | [slide 17] |
| Sandwich: $g\le f\le h$ near $c$ and $\lim g=\lim h=L \Rightarrow \lim f=L$ | | inequality holds on an open interval containing $c$, except possibly at $c$ | [slide 18] |
| Direct substitution: $\lim_{x\to a}f(x)=(f(x))_{x=a}=f(a)$ | | $f$ continuous at $a$ (graph unbroken) | [slide 20] |
| GIF: $\lim_{x\to I^-}[x]=I-1,\ \lim_{x\to I^+}[x]=I$ | $I$: integer | limit DNE at $x\in\mathbb Z$ | [slide 23] |
| Fractional part: $\{x\}=x-[x]$; at an integer, RHL $=0$ and LHL $=1^-\approx1$ | | limit DNE at $x\in\mathbb Z$ | [slide 24] |
| GIF/LIF/fractional part: $\lim_{x\to a}f(x)$ DNE $\forall a\in\mathbb Z$; $=f(a)$ $\forall a\notin\mathbb Z$ | | | [slide 25] |
| L'Hospital: $\lim_{x\to a}\frac{f}{g}=\lim_{x\to a}\frac{f'}{g'}=\lim\frac{f''}{g''}=\dots$ | | only when the form is $0/0$ or $\infty/\infty$; repeat until the form is removed | [slide 32] |
| $(1+x)^n=1+nx+\frac{n(n-1)}{2!}x^2+\dots = 1+{}^nC_1x+{}^nC_2x^2+{}^nC_3x^3+\dots$ | binomial expansion | | [slide 34] |
| $a^x=1+x\log a+\frac{(x\log a)^2}{2!}+\dots$ | $\log$ = natural log | put $a=e$ ($\ln e=1$) to get $e^x$ | [slide 34] |
| $e^x=1+x+\frac{x^2}{2!}+\frac{x^3}{3!}+\dots$ | | all $x$ | [slide 34] |
| $\log(1+x)=x-\frac{x^2}{2}+\frac{x^3}{3}-\frac{x^4}{4}+\dots$ | natural log | $\lvert x\rvert<1$ | [slide 34] |
| $\log(1-x)=-x-\frac{x^2}{2}-\frac{x^3}{3}-\frac{x^4}{4}-\dots$ | put $-x$ in place of $x$ | $\lvert x\rvert<1$ | [slide 34] |
| $(1+x)^{1/x}=e\left(1-\frac x2+\frac{11}{24}x^2-\dots\right)$ | | marked "Not VI" (not very important) | [slide 34] |
| $\sin x=x-\frac{x^3}{3!}+\frac{x^5}{5!}-\dots$ | | odd powers from $e^x$, alternating signs | [slide 34] |
| $\cos x=1-\frac{x^2}{2!}+\frac{x^4}{4!}-\frac{x^6}{6!}+\dots$ | | even powers from $e^x$, alternating signs | [slide 35] |
| $\tan x=x+\frac{x^3}{3}+\frac{2x^5}{15}+\dots$ | | | [slide 35] |
| $\sinh x=x+\frac{x^3}{3!}+\frac{x^5}{5!}+\dots$ | | odd powers from $e^x$, all + | [slide 35] |
| $\cosh x=1+\frac{x^2}{2!}+\frac{x^4}{4!}+\frac{x^6}{6!}+\dots$ | | even powers from $e^x$, all + | [slide 35] |
| $\tanh x=x-\frac{x^3}{3}+\frac{2x^5}{15}-\dots$ | | | [slide 35] |
| $\sin^{-1}x=x+\frac12\frac{x^3}{3}+\frac{1\cdot3}{2\cdot4}\frac{x^5}{5}+\dots$ | | $\lvert x\rvert<1$; "Not very important" | [slide 36] |
| $\cos^{-1}x=\frac\pi2-\sin^{-1}x$ | | "Not very important" | [slide 36] |
| $\tan^{-1}x=x-\frac{x^3}{3}+\frac{x^5}{5}-\frac{x^7}{7}+\dots$ | | $\lvert x\rvert<1$; "Not very important" | [slide 36] |
| $\lim_{x\to0}\frac{\sin x}{x}=1$ (practically $1^-$); $\ \lim_{x\to0}\left[\frac{\sin x}{x}\right]=0$ | $[\cdot]$ = GIF | | [slide 38] |
| $\lim_{x\to0}\frac{\tan x}{x}=1$ (practically $1^+$); $\ \lim_{x\to0}\left[\frac{\tan x}{x}\right]=1$ | $[\cdot]$ = GIF | | [slide 40] |
| $\frac{d}{dx}\sin x\big\rvert_{x=0}=\cos0=1$ (the same slope as $y=x$) | | | [slide 41] |
| $\lim_{x\to2}\ln x=\ln2=0.693$ | | direct substitution | [slide 20] |

## 5. Derivations

### 5.1 Converting the $\epsilon$-$\delta$ inequalities to intervals [slide 2]
1. $|x-a|<\delta$
2. $-\delta<x-a<\delta$
3. $a-\delta<x<a+\delta$, i.e. $x$ lies in the neighbourhood $(a-\delta,a+\delta)$.
4. Similarly, $|f(x)-l|<\epsilon \Rightarrow l-\epsilon<f(x)<l+\epsilon$.

### 5.2 Algorithm for a limit at a point (the $h$-method) [slide 12]
- Problem: find $\lim_{x\to a}f(x)$.
- **Step 1:** compute $\text{LHL}=\lim_{h\to0}f(a-h)=l$ and $\text{RHL}=\lim_{h\to0}f(a+h)=m$, where $h$ is a very small positive number.
- **Step 2:** if $l=m$ (both finite, both $+\infty$ or both $-\infty$), then (i) the limit exists at $x=a$ and (ii) $\lim_{x\to a}f(x)=l=m$.
- If $l\ne m$, the limit does not exist.

### 5.3 Converting indeterminate forms to $0/0$ [slide 8]
- $\infty/\infty \to 0/0$: $\frac{e^x}{x}=\frac{x^{-1}}{e^{-x}}$. Divide the numerator and the denominator by $x\,e^x$ **(added)**. As $x\to\infty$ both go to 0.
- $0\cdot\infty \to 0/0$: $x\cot x=\frac{x}{\tan x}$. As $x\to0$ both go to 0.

### 5.4 Why $\sin x/x\to1$ by series [slide 37]
1. $\frac{\sin x}{x}=\frac{x-\frac{x^3}{3!}+\frac{x^5}{5!}-\frac{x^7}{7!}+\dots}{x}$
2. $=1-\frac{x^2}{3!}+\frac{x^4}{5!}-\frac{x^6}{7!}+\dots$
3. Let $x\to0$: the result is $1$, "but actually [the] value is slightly less than 1", because a positive $x^2/3!$ is subtracted.
- Cross-check: at $x=0$, $\frac{\sin0}{0}=\frac00$. L'Hospital gives $\lim_{x\to0}\frac{\cos x}{1}=\cos0=1$.

### 5.5 Why $\tan x/x\to1$ by series [slide 39]
1. $\frac{\tan x}{x}=\frac{x+\frac{x^3}{3}+\frac{2x^5}{15}+\dots}{x}=1+\frac{x^2}{3}+\frac{2x^4}{15}+\dots$
2. Let $x\to0$: the result is $1$, "but practically [the] value is slightly more than 1".
- Cross-check: at $x=0$, $\frac{\tan 0}{0}=\frac00$. L'Hospital gives $\lim_{x\to0}\frac{\sec^2x}{1}=\sec^20=1$.

### 5.6 Two-step method to find $\delta$ for a given $\epsilon$ [slide 30]
Goal: find $\delta>0$ such that $|f(x)-L|<\epsilon$ whenever $0<|x-c|<\delta$.
1. Solve the inequality $|f(x)-L|<\epsilon$ to find an open interval $(a,b)$ containing $c$ on which it holds for all $x\ne c$. The inequality does not need to hold at $x=c$: the value of $f$ at $c$ does not affect whether the limit exists.
2. Find $\delta>0$ so that the centred interval $(c-\delta,c+\delta)$ lies inside $(a,b)$. The inequality then holds for all $x\ne c$ in this $\delta$-interval.

### 5.7 Recipes for remembering the series [slides 34, 35]
- $a^x \to e^x$: put $a=e$; since $\ln e=1$, every $\log a$ becomes 1. "natural log only".
- $\log(1-x)$: put $-x$ in place of $x$ in $\log(1+x)$.
- $\sin x$: take the odd powers of $x$ from $e^x$, then alternate + and − signs.
- $\cos x$: take the even powers of $x$ from $e^x$, then alternate + and − signs.
- $\sinh x$: odd powers from $e^x$, all signs +.
- $\cosh x$: even powers from $e^x$, all signs +.
- Binomial: $(1+x)^n=1+{}^nC_1x+{}^nC_2x^2+{}^nC_3x^3+\dots$

## 6. Worked examples and solved questions

### Example A: $\lim_{x\to5}\frac{25}{x}$ [slide 5]
- Direct substitution: $\frac{25}{5}=5$. This is a **determinate form (unique solution)**.
- Checking both sides: as $x\to5^-$, $\frac{25}{x}\to5^+$, and as $x\to5^+$, $\frac{25}{x}\to5^-$. So LHL = RHL = 5. (The slide's labels for this check are muddled; see section 15.)
- **Answer: 5.** Tests: what a determinate form is.

### Example B: $\lim_{x\to0}\frac{25}{x}$ [slide 5]
- RHL: $\lim_{x\to0^+}\frac{25}{x}\to+\infty$. LHL: $\lim_{x\to0^-}\frac{25}{x}\to-\infty$.
- **Answer: the limit does not exist.** Tests: infinite one-sided limits with opposite signs.

### Example C: $\lim_{x\to0}\frac{|x|}{x}=\lim_{x\to0}\operatorname{sgn}(x)$ [slide 5]
- RHL: $\lim_{x\to0^+}\frac{x}{x}=1$. LHL: $\lim_{x\to0^-}\frac{-x}{x}=-1$.
- **Answer: the limit does not exist.** Tests: the signum function (its limit DNE at the origin).

![Slide 5: solved checks for 25/x at 5 (determinate), 25/x at 0 (±∞, so DNE) and |x|/x at 0 (±1, so DNE)](slides/p05.jpg)

### Example D: $\lim_{x\to0}\frac{\sin x}{x}$, functional vs limiting value [slides 10, 11]
- LHL $=1=l$ and RHL $=1=m$. Since $l=m$, the limit exists and equals 1. The slide takes the functional value as $f(0)=1$.

### Example E: $\lim_{x\to0}\sin\left(\frac1x\right)$ [slide 13]
- LHL: $\lim_{h\to0}\sin\left(\frac{1}{0-h}\right)=\lim_{h\to0}\sin\left(-\frac1h\right)=\sin(-\infty)$
- RHL: $\lim_{h\to0}\sin\left(\frac{1}{0+h}\right)=\lim_{h\to0}\sin\left(\frac1h\right)=\sin(\infty)$
- Sine always oscillates between $-1$ and $1$, so no value can be fixed.
- **Answer: the limit DNE at $x=0$.**

### Example F: $\lim_{x\to0}\cos\left(\frac1x\right)$ [slide 14]
- LHL: $\lim_{h\to0}\cos\left(-\frac1h\right)=\cos(-\infty)=\cos(\infty)$ (cosine is even).
- RHL: $\lim_{h\to0}\cos\left(\frac1h\right)=\cos(\infty)$.
- These look "equal", but $\cos(\infty)$ only says the value lies somewhere between $-1$ and $1$. Since $\infty$ cannot be treated as a number, no definite value exists.
- **Answer: the limit DNE.** Tests: getting the same expression on both sides is not the same as getting the same number.

### Example G: $\lim_{x\to0}x\sin\left(\frac1x\right)$ [slide 15]
- LHL: $\lim_{h\to0}(0-h)\sin\left(\frac{1}{0-h}\right)=\lim_{h\to0}-h\sin\left(-\frac1h\right)=\lim_{h\to0}h\sin\left(\frac1h\right)$. Here $h\to0$ and $\sin(1/h)$ is "finite but uncertain", so the LHL is 0.
- RHL: $\lim_{h\to0}(0+h)\sin\left(\frac{1}{0+h}\right)=\lim_{h\to0}h\sin\left(\frac1h\right)=0$ (zero times a bounded quantity).
- LHL = RHL, so the limit exists. **Answer: $\lim_{x\to0}x\sin(1/x)=0$.**

### Example H: Sandwich theorem [slide 18]
- Given $1-\frac{x^2}{4}\le u(x)\le1+\frac{x^2}{2}$ for all $x\ne0$, find $\lim_{x\to0}u(x)$.
- $\lim_{x\to0}\left(1-\frac{x^2}{4}\right)=1$ and $\lim_{x\to0}\left(1+\frac{x^2}{2}\right)=1$.
- **Answer: $\lim_{x\to0}u(x)=1$.**

### Example I: Direct substitution [slide 20]
- $\lim_{x\to2}(x^2+2x+3)=2^2+2\times2+3=11$
- $\lim_{x\to0}e^x=e^0=1$
- $\lim_{x\to\pi/3}\cos x=\cos\frac\pi3=\frac12$
- $\lim_{x\to2}\ln x=\ln2=0.693$

### Example J: $\lim_{x\to2}\frac{x^2-4}{x-2}$, factorise then substitute [slide 21]
- Substitution: $\frac{2^2-4}{2-2}=\frac{4-4}{2-2}=\frac00$, an indeterminate form.
- Factorise: $\lim_{x\to2}\frac{(x+2)(x-2)}{(x-2)}=\lim_{x\to2}(x+2)=4$.
- **Answer: 4.** (This is also Assignment Q1 [slide 49].)

### Example K: $\lim_{x\to1}\frac{x^2-3x+2}{x-1}$ [slide 22]
- Substitution: $\frac{1-3+2}{1-1}=\frac00$.
- $\lim_{x\to1}\frac{(x-1)(x-2)}{(x-1)}=\lim_{x\to1}(x-2)=-1$.
- **Answer: $-1$.**

### Example L: $\lim_{x\to1}\frac{x^3-x^2\log x+\log x-1}{x^2-1}$ [slide 22]
- Substitution: $\frac{1^3-1^2\log1+\log1-1}{1-1}=\frac00$.
- Regroup: $\frac{(x^3-1)-\log x\,(x^2-1)}{x^2-1}$.
- Split: $\lim_{x\to1}\left\{\frac{(x-1)(x^2+x+1)}{(x-1)(x+1)}-\log x\right\}$
- $=\frac{3}{2}-\log1=\frac32$.
- **Answer: $3/2$.** Tests: grouping terms to expose a common factor.

### Example M: $\lim_{x\to1}[x]$ and $\lim_{x\to1}\{x\}$ [slides 23, 24]
- $[x]$ at $x=1$: LHL $=0$, RHL $=1$, so the limit DNE.
- $\{x\}$ at $x=1$: RHL $=0$, LHL $=1^-\approx1$, so the limit DNE.

### Example 01: $\lim_{x\to0}\left[\sin\left(\frac{|x|}{x}\right)\right]$, $[\cdot]$ = GIF [slide 26]
- LHL: $\lim_{h\to0}\left[\sin\left(\frac{|0-h|}{-h}\right)\right]=\lim_{h\to0}\left[\sin\left(\frac{h}{-h}\right)\right]=\lim_{h\to0}[\sin(-1)]=\lim_{h\to0}[-\sin1]=-1$.
  - Why: $-\sin1\approx-0.84$ lies between $-1$ and $0$ (the slide notes "$-1\to0$"), so its GIF is $-1$.
- RHL: $\lim_{h\to0}\left[\sin\left(\frac{|0+h|}{h}\right)\right]=\lim_{h\to0}\left[\sin\left(\frac hh\right)\right]=\lim_{h\to0}[\sin1]=0$, since $\sin1\approx0.84\in[0,1)$.
- LHL ≠ RHL. **Answer: the limit DNE.**

![Slide 26: Example 01; the LHL gives [−sin 1] = −1 and the RHL gives [sin 1] = 0, so the limit does not exist](slides/p26.jpg)

### Example 02: $f(x)=\frac{|x-4|}{x-4}$ for $x\ne4$, $f(4)=0$; find the LHL and RHL [slide 27]
- LHL: $\lim_{h\to0}\frac{|4-h-4|}{4-h-4}=\lim_{h\to0}\frac{|-h|}{-h}=\lim_{h\to0}\frac{h}{-h}=-1$
- RHL: $\lim_{h\to0}\frac{|4+h-4|}{4+h-4}=\lim_{h\to0}\frac{|h|}{h}=\lim_{h\to0}\frac hh=1$
- LHL ≠ RHL, so the limit DNE. This is the signum function shifted to $x=4$. Note: "signum function limit DNE at origin".

### Example 03: $\lim_{x\to1}[\sin^{-1}x]$ [slide 28]
- $\sin^{-1}1=\frac\pi2$ and $\left[\frac\pi2\right]=1$.
- The domain of $\sin^{-1}x$ is $[-1,1]$, so only the LHL can be computed. "We cannot compute RHL at 1, i.e. we cannot go beyond $x=1$."
- **Teacher's answer: the limit DNE.** Tests: domain restrictions at the edge of the domain (see section 7 for the textbook view).

### Example 04: $\lim_{x\to0^+}\left[\frac{\sin x}{x}\right]$, $[\cdot]$ = GIF [slide 29]
- Near $0^+$ the curve $\frac{\sin x}{x}$ is just below 1 ($1^-$), as the graph shows.
- So the limit is $[1^-]=0$. **Answer: 0.**

![Slide 29: the graph of sin x / x is just below 1 at 0⁺, so its greatest integer is 0](slides/p29.jpg)

### Example 05: for $\lim_{x\to5}\sqrt{x-1}=2$, find $\delta>0$ that works for $\epsilon=1$ [slide 31]
- We need $|\sqrt{x-1}-2|<1$ whenever $0<|x-5|<\delta$.
- Step 1 (solve the $\epsilon$-inequality):
  - $-1<\sqrt{x-1}-2<1$
  - $1<\sqrt{x-1}<3$
  - $1<x-1<9$
  - $2<x<10$
- Step 2 (fit the centred interval inside): $-\delta<x-5<\delta$ must be a **subset** of $-3<x-5<5$ (that is, $2<x<10$ shifted by 5). The nearer endpoint is 3 away, so $\delta=3$. Then $|x-5|<3$, i.e. $-3<x-5<3$, which is part of the derived interval.
- **Answer: $\delta=3$** (or any smaller positive number). Slide 67 (Q19) gives the same reasoning in words.

![Slide 31: Example 05; solving |√(x−1) − 2| < 1 gives 2 < x < 10, and the centred interval around 5 that fits inside has δ = 3](slides/p31.jpg)

### Example N: L'Hospital, $\lim_{x\to2}\frac{x^6-24x-16}{x^3+2x-12}$ [slides 32, 33]
- Substitution: $\frac{64-48-16}{8+4-12}=\frac00$.
- Differentiate the top and the bottom: $\lim_{x\to2}\frac{6x^5-24}{3x^2+2}=\frac{6\times2^5-24}{3\times2^2+2}=\frac{168}{14}=12$.
- **Answer: 12.**

### Question 01: $\lim_{x\to0}\frac{\sin x}{x}$ [slide 37]
- By series (see section 5.4): the answer is 1, practically slightly less than 1. By L'Hospital: $\cos 0=1$.

### Question 02: $\lim_{x\to0}\frac{\tan x}{x}$ [slide 39]
- By series (see section 5.5): the answer is 1, practically slightly more than 1. By L'Hospital: $\sec^2 0=1$.

### Important Notes [slides 38, 40]
- $\lim_{x\to0}\frac{\sin x}{x}=1$; practically $1^-$; therefore $\lim_{x\to0}\left[\frac{\sin x}{x}\right]=0$.
- $\lim_{x\to0}\frac{\tan x}{x}=1$; practically $1^+$; therefore $\lim_{x\to0}\left[\frac{\tan x}{x}\right]=1$.

### Practice questions (slides 42-47): not solved on the slides. Solutions below are **(added)**
- **P-Q1** $\lim_{x\to0}\frac{\sin x^\circ}{x}$ [slide 43]. **(added)** $x^\circ=\frac{\pi x}{180}$ radians, so the limit is $\lim\frac{\sin(\pi x/180)}{x}=\frac{\pi}{180}$.
- **P-Q2** $\lim_{x\to0}x\log\sin x$; options (A) 0, (B) 1/2, (C) 1, (D) 2 [slide 44]. **(added)** This is a $0\cdot(-\infty)$ form. Since $\sin x\approx x$, the expression behaves like $x\ln x$. Write $\frac{\ln\sin x}{1/x}$ and apply L'Hospital: $\frac{\cot x}{-1/x^2}=-x^2\cot x=-\frac{x^2}{\tan x}\to0$. **(A) 0.**
- **P-Q3** $\lim_{x\to\infty}\left(\frac{x^2+1}{x+1}-ax-b\right)=0$, $a,b\in\mathbb R$; find $a$ and $b$ [slide 45]. **(added)** $\frac{x^2+1}{x+1}=x-1+\frac{2}{x+1}$, so the expression is $(1-a)x+(-1-b)+\frac2{x+1}$. For the limit to be 0, $a=1$ and $b=-1$.
- **P-Q4** $\lim_{x\to\infty}\left\{x-\sqrt[n]{(x-a_1)(x-a_2)\cdots(x-a_n)}\right\}$, $a_i$ positive rationals [slide 46]. **(added)** $\sqrt[n]{\prod(x-a_i)}=x\prod\left(1-\frac{a_i}{x}\right)^{1/n}\approx x\left(1-\frac{\sum a_i}{nx}\right)$, so the limit is $\frac{a_1+a_2+\dots+a_n}{n}$ (the arithmetic mean).
- **P-Q5** For $x>0$, $\lim_{x\to0}\left((\sin x)^{1/x}+(1/x)^{\sin x}\right)$; options (A) 0, (B) −1, (C) 1, (D) 2 [slide 47]. **(added)** $(\sin x)^{1/x}$ has the form $0^\infty=0$ (not indeterminate, see slide 9). $(1/x)^{\sin x}=e^{-\sin x\ln x}$, and $\sin x\ln x\approx x\ln x\to0$, so this term $\to e^0=1$. The sum is 1, **(C) 1.**

## 7. Traps and common mistakes

- **Do not just put $x=a$** in $\lim_{x\to a}f(x)$ when doing so gives an indeterminate form. [slide 7]
- **Infinity is not a number.** $x=\infty$ is meaningless (write $x\to\infty$). $\infty-\infty$ and $\infty/\infty$ are not 0 or 1; they are indeterminate. [slides 6, 14]
- **Same symbol is not the same value:** in $\cos(1/x)$, both sides give $\cos(\infty)$, yet the limit DNE, because $\cos(\infty)$ is just "somewhere in $[-1,1]$". [slide 14]
- **Do not confuse forms that look indeterminate with ones that are not:** $0^\infty=0$, $\infty^\infty=\infty$, $0/\infty=0$, $\infty/0=\infty$ are **not** indeterminate, while $1^\infty$, $0^0$, $\infty^0$ **are**. [slides 7, 9]
- **Defined at $a$ does not guarantee $\lim=f(a)$:** a function can be well defined around $a$ and still have LHL ≠ RHL. [slide 4]
- **A function need not be defined at $a$** for the limit to exist; what matters is the neighbourhood. [slides 2, 30]
- **Infinite limits:** if both sides go to $+\infty$ (or both to $-\infty$) the limit is $\infty$ (or $-\infty$). If one side goes to $+\infty$ and the other to $-\infty$ (like $25/x$ or $1/x$ at 0), the limit DNE. [slides 4, 5, 12]
- **GIF / fractional part / LIF at integers:** the limit always DNE at integer points. Do not substitute directly there. [slides 23-25]
- **GIF of a "1" limit:** $\lim\frac{\sin x}{x}=1$ but $\lim\left[\frac{\sin x}{x}\right]=0$, while $\lim\left[\frac{\tan x}{x}\right]=1$. The side from which the value approaches 1 decides the answer. [slides 29, 38, 40, 41]
- **Domain edges:** for $[\sin^{-1}x]$ at $x=1$ you cannot take an RHL, since $x$ cannot go beyond 1. The teacher's verdict is "limit DNE". [slide 28] **(added)** Note: some textbooks accept a one-sided limit at an endpoint of the domain. Follow the teacher's convention unless the question says otherwise.
- **Signs with $h$:** for the LHL, substitute $x=a-h$, and remember $|{-h}|=h$. So $\frac{|-h|}{-h}=-1$, not $+1$. [slides 26, 27]
- **L'Hospital only for $0/0$ or $\infty/\infty$:** first check the form by direct substitution, then differentiate the numerator and the denominator **separately** (not as a quotient), and repeat while the form persists. [slide 32]
- **Root rule with even $n$** needs $f(x)\ge0$ near $c$. [slide 16]
- **Quotient rule** needs $M\ne0$. **Rational function substitution** needs $Q(c)\ne0$. [slides 16, 17]
- **$\log$ series** are valid only for $|x|<1$. "Natural log only" in the $a^x$ series. [slide 34]
- **Degrees vs radians (added):** $\lim\frac{\sin x}{x}=1$ holds only for $x$ in radians. If the angle is in degrees ($\sin x^\circ$), convert first: $x^\circ=\frac{\pi x}{180}$, so the limit is $\frac{\pi}{180}$, not 1. [slide 43]

## 8. Shortcuts and tricks

- **Continuous function means substitute.** If the graph does not break at the point (polynomials, $e^x$, $\cos x$, $\ln x$ inside its domain), the limit is just $f(a)$. [slide 20]
- **$0/0$ with polynomials:** cancel the common factor $(x-a)$, then substitute. [slides 21, 22]
- **Convert everything to $0/0$** (or $\infty/\infty$) so that L'Hospital or series can be applied: $\frac{e^x}{x}=\frac{x^{-1}}{e^{-x}}$, $x\cot x=\frac{x}{\tan x}$. [slide 8]
- **Series method:** expand, divide, then let $x\to0$. Remember $\frac{\sin x}{x}=1-\frac{x^2}{6}+\dots$ and $\frac{\tan x}{x}=1+\frac{x^2}{3}+\dots$ [slides 37-40]
- **Memory tricks for series** [slides 34, 35]:
  - $\sin x$: odd terms of $e^x$ with alternating signs; $\cos x$: even terms of $e^x$ with alternating signs.
  - $\sinh x$: odd terms of $e^x$, all +; $\cosh x$: even terms of $e^x$, all +.
  - $\log(1-x)$ from $\log(1+x)$: put $-x$ for $x$.
  - $e^x$ from $a^x$: put $a=e$.
- **Results to memorise** [slides 23, 25, 27, 38, 40, 41]:
  - $\sin x/x\to1^-$ and $[\sin x/x]\to0$
  - $\tan x/x\to1^+$ and $[\tan x/x]\to1$
  - The signum function's limit DNE at 0
  - The GIF, LIF and fractional-part limits DNE at integers
  - $x\sin(1/x)\to0$, while $\sin(1/x)$ and $\cos(1/x)$ DNE at 0
- **Graph check:** compare the curve with its tangent $y=x$ at the origin to see whether the ratio approaches from below or from above. [slide 41]
- **Zero × bounded = 0:** $h\cdot(\text{finite but uncertain})\to0$. [slide 15]
- **Sandwich:** if lower and upper bounds have the same limit, read off the answer directly. [slide 18]
- **Seven methods checklist** for any limit problem [slide 19]:
  1. Direct substitution
  2. Direct substitution after cancelling a common factor
  3. Basic method (LHL, RHL): GIF and modulus
  4. L'Hospital's rule
  5. Series expansion
  6. Rationalisation
  7. Newton-Leibnitz theorem
- **MCQ elimination (added):** for $\lim_{x\to\infty}$ of a ratio, compare the highest powers. For example, in $\frac{x^3-\cos x}{x^2+\sin^2x}$ the numerator degree is greater, so the limit is $\infty$. Bounded terms like $\sin x$ and $\cos x$ do not matter at infinity.

## 9. Exam guidance

- The teacher marked these slides "**SN" as must-know points (most likely "short note"):
  - Existence of limits [slides 3, 4]
  - Concept of infinity and its algebra [slide 6]
  - The indeterminate forms [slide 7]
  - Non-indeterminate forms [slide 9]
  - The $h$-method algorithm [slide 12]
  - Limit laws (especially the root rule) [slide 16]
  - Limits of polynomials and rational functions [slide 17]
  - The sandwich theorem [slide 18]
  - Direct substitution [slide 20]
  - The GIF/LIF/fractional-part rule [slide 25]
  - The important series [slides 34, 35]
  - The $\sin x/x$ and $\tan x/x$ notes [slides 38, 40]
- **Low priority:** the inverse-trig series are marked "Not very important" [slide 36], and the $(1+x)^{1/x}$ series is marked "Not VI" [slide 34].
- **Question types in the practice and assignment sets:**
  - MCQs with options (0, 1/2, 1, 2, ∞, "does not exist") [slides 44, 47, 50, 55-60, 62-64]
  - Fill-in-the-blank numerical answers (NAT style) [slides 56, 57, 60]
  - Find unknown constants $a,b$ [slides 45, 65]
  - Find $\delta$ for a given $\epsilon$ [slides 31, 67]
- No specific GATE year or weightage is written on the slides.

## 10. Teacher tips and study advice

- "Always use [direct substitution] whenever [the] graph of [the] function is continuous"; it is "usually followed in polynomials". [slide 20]
- Before finding a limit at $x=a$, first make sure $f(x)$ is well defined in the neighbourhood of $x=a$. [slide 2]
- When an expression looks like $0/0$, try factorising first (methods 1 to 2), then L'Hospital or series (methods 4 to 5). [slides 19-22, 32-37]
- Learn the series by pattern (odd/even powers of $e^x$, sign alternation) rather than by rote. [slides 34, 35]
- Spend less time on the inverse-trig series ("Not very important"). [slide 36]
- No other study advice is written on the slides.

## 11. Motivation

None in this lecture.

## 12. Student doubts and Q&A

None in this lecture.

## 13. Links to other topics and subjects

- **Builds on:** functions and graphs (modulus, signum, GIF, fractional part, inverse trig domains), differentiation (L'Hospital, the slope of $\sin x$ at 0), and binomial and Maclaurin series. [slides 5, 23-28, 32, 34-36, 41]
- **Leads to (added):**
  - Continuity: the limit equals the functional value. Slide 20's "graph does not break" is the intuitive form.
  - Differentiability: the derivative is defined as a limit.
  - Mean value theorems, maxima and minima.
  - Definite integrals: the Newton-Leibnitz theorem is listed as method 7 [slide 19], which suggests limits involving integrals will come up later.
- **Use in EE (added):**
  - $\frac{\sin x}{x}$ is the **sinc** function of Signals & Systems and Communications; its peak value at 0 is exactly the limit studied here [slides 10, 37].
  - The initial and final value theorems in Laplace/Z-transforms are limits.
  - Small-angle approximations ($\sin x\approx x$, $\tan x\approx x$) are used in power-system stability and in control.
  - Series expansions are used in linearising circuits.

## 14. Assignments and next lecture

**Practice questions** [slides 42-47]: P-Q1 to P-Q5 are listed in section 6, with solutions marked (added).

**Assignment questions** [slides 48-67]. Answers are **(added)**; check them against your own working.

| Q | Question | Answer (added) | Source |
|---|---|---|---|
| 1 | $\lim_{x\to2}\frac{x^2-4}{x-2}$ | 4 (factorise) | [slide 49] |
| 2 | $\lim_{x\to3}\frac{2x^2-7x+3}{5x^2-12x-9}$; (A) −1/3 (B) 5/18 (C) 0 (D) 2/5 | $\frac{(2x-1)(x-3)}{(5x+3)(x-3)}\to\frac{5}{18}$, **(B)** | [slide 50] |
| 3 | $\lim_{x\to1}\frac{x^2-\sqrt x}{\sqrt x-1}$ | With $t=\sqrt x$: $\frac{t(t^3-1)}{t-1}=t(t^2+t+1)\to3$ | [slide 51] |
| 4 | $\lim_{x\to2}\frac{5}{\sqrt2-\sqrt x}$ | LHL $\to+\infty$, RHL $\to-\infty$, so **DNE** | [slide 52] |
| 5 | $f(x)=\frac1{x^2}$, $\lim_{x\to0}f(x)$ | Both sides $\to+\infty$, so the limit is $\infty$ (as on slide 4) | [slide 53] |
| 6 | $f(x)=\frac{\sqrt{x+3}}{x+1}$, $\lim_{x\to-3}f(x)$ | Only the RHL exists ($=0/(-2)=0$). By the teacher's convention [slide 28], DNE; one-sided textbook value 0 | [slide 54] |
| 7 | $\lim_{x\to\infty}\left[1-\frac{a^4}{x^4}\right]$; (A) 1 (B) $\exp[-a^4]$ (C) ∞ (D) 0 | Plain brackets: **(A) 1**. If $[\cdot]$ is GIF: $[1^-]=0$. See section 15 | [slide 55] |
| 8 | $\lim_{x\to\pi/4}\frac{\sin2(x-\pi/4)}{x-\pi/4}$; (A) 0 (B) 1/2 (C) 1 (D) 2 | **(D) 2** | [slide 56] |
| 9 | $\lim_{x\to0}\frac{-\sin x}{2\sin x+x\cos x}$ | $\frac{-x}{2x+x}\to-\frac13$ | [slide 57] |
| 10 | $\lim_{n\to\infty}\frac{n}{\sqrt{n^2+n}}$; (A) 1/2 (B) 0 (C) ∞ (D) 1 | **(D) 1** | [slide 58] |
| 11 | $\lim_{x\to0}\frac{\log_e(1+4x)}{e^{3x}-1}$; (A) 0 (B) 1/12 (C) 4/3 (D) 1 | $\frac{4x}{3x}$, **(C) 4/3** | [slide 59] |
| 12 | $\lim_{x\to0}\frac{e^{2x}-1}{\sin4x}$; (A) 0 (B) 0.5 (C) 1 (D) 2 | $\frac{2x}{4x}$, **(B) 0.5** | [slide 60] |
| 13 | $\lim_{x\to0}\frac1x\ln\sqrt{\frac{1+x}{1-x}}$ | $\frac1{2x}[\ln(1+x)-\ln(1-x)]=\frac1{2x}\left(2x+\frac{2x^3}{3}+\dots\right)\to1$ | [slide 61] |
| 14 | $\lim_{x\to\infty}\frac{x^3-\cos x}{x^2+(\sin x)^2}$; (A) ∞ (B) 0 (C) 2 (D) DNE | **(A) ∞** | [slide 62] |
| 15 | $\lim_{x\to0}\frac{x^2+x-\sin x}{x^2}$; (A) 0 (B) ∞ (C) 1 (D) none | $1+\frac{x-\sin x}{x^2}=1+\frac{x^3/6}{x^2}\to1$, **(C) 1** | [slide 63] |
| 16 | $\lim_{x\to\infty}\left(\sqrt{x^2+x-1}-x\right)$; (A) 0 (B) ∞ (C) 1/2 (D) −∞ | Rationalise: $\frac{x-1}{\sqrt{x^2+x-1}+x}\to\frac12$, **(C)** | [slide 64] |
| 17 | $\lim_{x\to\infty}\left(\frac{x^2+x+1}{x+1}-ax-b\right)=4$ | $\frac{x^2+x+1}{x+1}=x+\frac1{x+1}$, so $a=1$ and $b=-4$ | [slide 65] |
| 18 | $\lim_{n\to\infty}\left[\left(\frac1{2\cdot3}+\frac1{2^2\cdot3}\right)+\left(\frac1{2^2\cdot3^2}+\frac1{2^2\cdot3^2}\right)+\dots+\left(\frac{2}{2^n\cdot3^n}+\frac1{2^{n+1}\cdot3^n}\right)\right]$ | Read as $\sum_{k\ge1}\left(\frac1{6^k}+\frac1{2\cdot6^k}\right)=\frac32\cdot\frac15=\frac3{10}$ (see section 15 on typos) | [slide 66] |
| 19 | Find $\delta$ so that $5-\delta<x<5+\delta$ lies inside $(2,10)$ | $\delta=3$ (or smaller): $\lvert\sqrt{x-1}-2\rvert<1$ whenever $0<\lvert x-5\rvert<3$ | [slide 67] |

- **Next lecture:** the title "Limits Part - 01" [slide 1] implies Limits Part 02 comes next. The slides do not name its content; methods 6 (rationalisation) and 7 (Newton-Leibnitz) from slide 19 were not worked through here.

## 15. Unclear or illegible parts

- **Slide 4, left graph:** the three printed lines read $\lim_{x\to0^+}f(x)=\infty$, $\lim_{x\to0}f(x)=\infty$, $\lim_{x\to0}f(x)=\infty$. The middle line is most likely meant to be $\lim_{x\to0^-}f(x)=\infty$ (LHL), with the last line as the conclusion.
- **Slide 4, right graph:** the handwritten "$-\infty$" (for $x\to0^-$) and "$\infty$" (for $x\to0^+$) are written over the printed values and are partly smudged. Best reading: LHL $=-\infty$, RHL $=+\infty$, limit DNE.
- **Slide 5, LHL/RHL at $x=5$:** the slide writes "LHL: $\lim_{x\to5^-}25/x=5^+$" and "RHL: $\lim_{x\to5^-}25/x=5^+$". The RHL subscript should be $x\to5^+$, and then $25/x\to5^-$. Best reading: LHL $\to5^+$, RHL $\to5^-$, and both equal 5.
- **Slide 11, "$\lim_{x\to1}f(x)$ exist":** this should read $x\to0$ (the slide is about $\sin x/x$ at 0).
- **Slide 11, "$f(0)=1$":** strictly, $\frac{\sin x}{x}$ is $0/0$ (undefined) at $x=0$, as slide 37 itself shows. The slide treats the function value as 1, i.e. as if $f(0)$ were defined to be 1 (as for the sinc function). Keep in mind that the functional value at 0 exists only if $f(0)$ is defined separately.
- **Slide 12:** the RHL is written $\lim_{x\to0^+}f(x)$; it should be $\lim_{x\to a^+}f(x)$.
- **Slide 7:** forms 6 and 7 are printed as "$0^\circ$" and "$\infty^\circ$". They mean $0^0$ and $\infty^0$.
- **Slide 23:** the handwritten mark between "LHL" and "RHL" for non-integer points is scribbled over. Best reading: "LHL = RHL, limit exists".
- **Slide 26:** the small note "$-1\to0$" under $[-\sin1]$. Best reading: $-\sin1$ lies between $-1$ and $0$, so its GIF is $-1$.
- **Slide 34, series (6):** printed garbled as "$e^{\frac12\log1\cdots1}-e^{1-\frac x2\cdot\frac13}\cdots-c(1-\frac x2+\frac{11}{24}x^2-\dots)$". Best reading of the intended result: $(1+x)^{1/x}=e\left(1-\frac x2+\frac{11}{24}x^2-\dots\right)$. The teacher marked it "Not VI".
- **Slide 34 (7) and slide 35 (10):** the printed $x^3$ in the third term was corrected by hand to $x^5$ ($\frac{x^5}{5!}$).
- **Slide 36 (15):** printed as $\tan^{-1}x=x-\frac{x^3}{3}+\frac{x^3}{5}-\dots$. The third term should be $\frac{x^5}{5}$.
- **Slide 43 (Practice Q1):** printed as $\sin x^{0}$ (a superscript zero). Best reading: $\sin x^\circ$, i.e. $x$ in degrees (read literally, $\sin x^0=\sin1$ is a constant and $\frac{\sin1}{x}$ has LHL $-\infty$ and RHL $+\infty$, which would make the question pointless).
- **Slide 50 (Assignment Q2):** the layout is scrambled (the limit symbol and the expression are repeated in the options area). Read it as $\lim_{x\to3}\frac{2x^2-7x+3}{5x^2-12x-9}$.
- **Slide 54 (Assignment Q6):** "the va[lim]e of" is overlapping text. Read it as "the value of $\lim_{x\to-3}f(x)$".
- **Slide 55 (Assignment Q7):** it is unclear whether the brackets in $\left[1-\frac{a^4}{x^4}\right]$ are plain brackets or the GIF. The option $\exp[-a^4]$ suggests the original question may have had an exponent (e.g. $(1-a^4/x^4)^{x^4}\to e^{-a^4}$). As printed with plain brackets, the answer is 1.
- **Slide 66 (Assignment Q18):** the terms look inconsistent: the second bracket repeats $\frac1{2^2\cdot3^2}$, and the last bracket has numerator 2. Best reading of the intended pattern: $\sum_{k=1}^{n}\left(\frac1{2^k3^k}+\frac1{2^{k+1}3^k}\right)$, whose limit is $\frac3{10}$.
- **Slide 67 (Q19):** the text says "$0<|x-5|<8$ will automatically place $x$ between 2 and 10". This should be $0<|x-5|<3$ (the final line of the slide uses 3).
- **"**SN" mark** (on many slides): the meaning is not written. Best guess: "short note" or "star note", i.e. important, must-revise content.

## 16. Class admin and logistics

None in this lecture.

## Audit log
- Checked all 67 pages against the draft, one by one. Every slide's content (definitions, graphs, handwritten notes, worked examples, the 15 series, the 5 practice questions and 19 assignment questions) was already in the notes under the right section. Nothing was missing, misplaced or dropped.
- Re-checked every worked answer against the slides and found them all correct: Example A-N, Examples 01-05, L'Hospital example ($168/14=12$) [slide 33], factorisation examples ($4$, $-1$, $3/2$) [slides 21, 22], sandwich example ($1$) [slide 18] and $\delta=3$ [slide 31]. Also re-derived every (added) practice and assignment answer and found them correct.
- Added to section 15: slide 4 left graph (the middle printed line $\lim_{x\to0}f(x)=\infty$ is most likely meant to be the LHL, $x\to0^-$) [slide 4].
- Added to section 15: slide 4 right graph (the handwritten $-\infty$ and $\infty$ are written over the printed values; best reading given) [slide 4].
- Added to section 15: Practice Q1 is printed as $\sin x^{0}$; read it as $\sin x^\circ$ (degrees) [slide 43].
- Added to section 7: a degrees-vs-radians trap, marked (added), linked to Practice Q1 [slide 43].
- All embedded slide images are kept (slides 2, 3, 4, 5, 10, 15, 23, 24, 26, 29, 31, 41). These already cover every diagram slide, so no new image was needed.
