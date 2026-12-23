# Engineering Mathematics - Lecture 4 : Limits Part-02 (inverse-trig, log and exponential limits, indeterminate forms $1^\infty$, $0^0$, $\infty^0$, $\infty-\infty$, finding parameters, double limits, Newton–Leibniz)

> PDF-only lecture: there is no recording, so the teacher's handwritten slides are the only source. Every item is tagged `[slide N]`.

## 1. Lecture overview

**What is covered, in slide order:**
1. Title: "LIMITS PART-02". This lecture continues Limits Part-01, so question numbering starts at Question 04 [slide 1, slide 2].
2. Inverse-trig limits: $\lim \frac{\sin^{-1}x}{x}$ and $\lim \frac{\tan^{-1}x}{x}$, their "practical" values $1^+$ and $1^-$, and the greatest-integer versions [slides 2–5].
3. Graphical view of inverse limits, plus a summary of $1^+$ and $1^-$ for sin, tan and their inverses and reciprocals [slides 6–7].
4. Logarithmic limits: graph, Taylor series and examples [slides 8–9].
5. Exponential limits: graph, Taylor series, $\frac{a^x-1}{x}=\ln a$, examples [slides 10–11].
6. Table of standard limits (1)–(15) [slides 12–13].
7. Questions 06–10: $0/0$, $\infty/\infty$, $0\times\infty$ forms solved with L'Hospital [slides 14–18].
8. **Case 02:** the $1^\infty$ form and its shortcut $e^{L}$ with $L=\lim[f(x)-1]\,g(x)$. Includes the derivation, a note on $1^{-\infty}$, and Questions 11–15 [slides 19–25].
9. **Case 03:** the $\infty^0$ and $0^0$ forms, solved by taking logs (Questions 16–17) [slides 26–28].
10. **Case 04:** the $\infty-\infty$ form, solved by LCM or rationalising and then L'Hospital (Questions 18–19) [slides 29–31].
11. Finding an unknown parameter when the limit is given (Questions 20–23) [slides 32–37].
12. Double limits (limits of two-variable functions, Question 24) [slides 38–39].
13. Newton–Leibniz theorem (differentiating an integral with variable limits, Question 25) [slides 40–41].
14. Assignment: Questions 01–20 [slides 42–62].

**Prerequisites assumed:**
- Limits Part-01: the idea of a limit, indeterminate forms, L'Hospital's rule, $\lim \frac{\sin x}{x}=1^-$, $\lim\frac{\tan x}{x}=1^+$, and the greatest-integer function $[\,\cdot\,]$ [slide 7, slide 12].
- Derivatives of the standard functions (including $\sin^{-1}x$, $\tan^{-1}x$, $\cot x$, $\operatorname{cosec}x$, $\sec x$, $\ln x$, $a^x$) [slides 2, 4, 11, 16–18].
- Maclaurin/Taylor series of $\sin x$, $\cos x$, $e^x$ and $\ln(1+x)$ [slides 8, 10, 27, 33, 34].

## 2. Concepts and intuition

### 2.1 "Exact" vs "practical" value of a limit ($1^+$ and $1^-$)
- $\lim_{x\to0}\frac{\sin^{-1}x}{x}$ is $\frac{0}{0}$. L'Hospital gives exactly 1. But the ratio approaches 1 **from above**, so "practically" the limit is $1^+$ [slide 2].
- $\lim_{x\to0}\frac{\tan^{-1}x}{x}$ is also $\frac{0}{0}$. L'Hospital gives 1, but the ratio approaches 1 **from below**, so practically it is $1^-$ [slide 4].
- **Why it matters:** the plain limit is 1 in both cases. The side from which it approaches 1 decides the greatest-integer value:
  - $\left[\frac{\sin^{-1}x}{x}\right]\to1$
  - $\left[\frac{\tan^{-1}x}{x}\right]\to0$

  [slide 3, slide 5]
- **Series reasoning:**
  - $\frac{\sin^{-1}x}{x}=1+\frac{x^2}{3!}+\dots$, which is "1 + some value" $=1^+$ [slide 3].
  - $\frac{\tan^{-1}x}{x}=1-\frac{x^2}{3}+\dots$, which is "1 − some value" $=1^-$ [slide 5].

![Slide 3: series of sin⁻¹x/x showing "1 + some value = 1⁺" and the three versions of the limit](slides/p03.jpg)

### 2.2 Graphical interpretation (compare each curve with the line $y=x$)
- Near the origin, $y=\sin^{-1}x$ (orange) lies **above** $y=x$ for $x>0$, so $\frac{\sin^{-1}x}{x}>1$. $y=\sin x$ lies **below** $y=x$, so $\frac{\sin x}{x}<1$ [slide 6].
- $y=\tan x$ rises **above** $y=x$, so $\frac{\tan x}{x}>1$. $y=\tan^{-1}x$ (orange) flattens **below** $y=x$, so $\frac{\tan^{-1}x}{x}<1$ [slide 6].
- An inverse function is the mirror image of the function in $y=x$. If $\sin x$ is below the line, $\sin^{-1}x$ is above it, and likewise for tan. That is why the sign flips between a function and its inverse [slide 6, slide 7].

![Slide 6: sin x, sin⁻¹x, tan x and tan⁻¹x compared with y = x; look at which side of the dashed line each curve lies on](slides/p06.jpg)

### 2.3 Important observations: inverse and reciprocal flip the side
- $\lim\frac{\sin x}{x}=1^-$. Both $\lim\frac{\sin^{-1}x}{x}=1^+$ and $\lim\frac{x}{\sin x}=1^+$ [slide 7].
- $\lim\frac{\tan x}{x}=1^+$. Both $\lim\frac{\tan^{-1}x}{x}=1^-$ and $\lim\frac{x}{\tan x}=1^-$ [slide 7].
- In short, taking the inverse function or the reciprocal switches $1^-$ and $1^+$ [slide 7].

![Slide 7: tree diagram of 1⁺/1⁻ for sin, tan, their inverses and reciprocals](slides/p07.jpg)

### 2.4 Logarithmic limits
- $y=\log(1+x)$ is $\log x$ **shifted left by 1 unit**. It passes through the origin and has the vertical asymptote $x=-1$ [slide 8].
  - On the graph the teacher marks the point $x=1$ where $\log x$ (yellow) cuts the x-axis, and draws an arrow from it to the origin: the shift moves that crossing from $x=1$ to $x=0$ [slide 8].
- $\log(1+x)$ lies below $y=x$ (it touches the line at the origin), so $\log(1+x)<x$ and, for $x>0$, $\frac{\log(1+x)}{x}<1$ [slide 8]. For $x<0$ the division by a negative $x$ reverses this to $>1$ (correction, see Section 15).
- From the series, $\frac{\ln(1+x)}{x}=1-\frac{x}{2}+\dots$, so $\lim_{x\to0^+}\frac{\ln(1+x)}{x}=1^-$ and $\lim_{x\to0^+}\left[\frac{\ln(1+x)}{x}\right]=0$ [slide 8]. From the left the value is $1^+$ and the bracket gives 1, so the two-sided bracket limit DNE (correction).
- **Shifting trick:** when $x\to a$, put $x-a=h\to0$ to turn the limit into a standard one [slide 9].

![Slide 8: log x (yellow) shifted left by 1 to give log(1+x) (green), lying below y = x; Taylor series on the right](slides/p08.jpg)

### 2.5 Exponential limits
- $e^x-1$ is $e^x$ **shifted down by 1**. It passes through the origin and has the horizontal asymptote $y=-1$ [slide 10].
  - On the graph the teacher marks the y-intercept 1 of $e^x$ (orange) and its horizontal asymptote $y=0$ (red, the negative x-axis). After the downward shift these become the origin and $y=-1$ for $e^x-1$ (green) [slide 10].
- $e^x-1$ lies above $y=x$, so $e^x-1>x$ and, for $x>0$, $\frac{e^x-1}{x}>1$ [slide 10]. For $x<0$ this reverses to $<1$ (correction, see Section 15).
- From the series, $\frac{e^x-1}{x}=1+\frac{x}{2!}+\frac{x^2}{3!}+\dots$, so for $x\to0^+$ the limit is $1^+$ and the greatest-integer limit is 1 [slide 10]. From the left the value is $1^-$ and the bracket gives 0, so the two-sided bracket limit DNE (correction).
- **Generalisation** (boxed on the slide): $\lim_{x\to0}\frac{e^x-1}{x}=1$ and $\lim_{x\to0}\frac{a^x-1}{x}=\log_e a$ [slide 11].

![Slide 10: e^x (orange) shifted down by 1 to give e^x − 1 (green), lying above y = x; series and the 1⁺ result](slides/p10.jpg)

### 2.6 Indeterminate forms covered and how to handle each
- **$0/0$ and $\infty/\infty$:** apply L'Hospital directly. Repeat it if the result is still indeterminate [slides 15–18].
- **$0\times\infty$:** rewrite $f\cdot g$ as $\frac{f}{1/g}$ or $\frac{g}{1/f}$ to get $0/0$ or $\infty/\infty$, then apply L'Hospital. Examples: $\ln x/\cot x$, $(x-1)/\cot\frac{\pi x}{2}$, $\ln x/\operatorname{cosec}x$ [slides 16–18].
- **Case 02, $1^\infty$:** use the shortcut $\lim f^g=e^{L}$ with $L=\lim[f(x)-1]\,g(x)$ [slide 19].
- **Case 03, $\infty^0$ or $0^0$:** take $\log_e$ of both sides, so $\ln y=\lim g(x)\ln f(x)=L$ and $y=e^{L}$ [slide 26].
- **Case 04, $\infty-\infty$:** turn it into $0/0$ or $\infty/\infty$ either by the "general form" (common denominator/LCM) or by rationalising, then apply L'Hospital [slide 29].

![Slide 29: Case 04 tree, ∞ − ∞ goes to 0/0 or ∞/∞ by the general form or by rationalising, then L'Hospital](slides/p29.jpg)

### 2.7 Finding an unknown parameter when the limit is given
- Expand the numerator with Taylor series and group the terms by powers of $x$. For the limit to be finite, every coefficient of a **negative power** of $x$ must be zero. The constant term must equal the given limit. This gives equations for the unknowns [slides 33–34].
- When the limit is in exponential form, take logs and use L'Hospital on each part (Q22). Combine with inequalities if needed (AM–GM in Q23) [slides 35–37].

### 2.8 Double limits (multivariable functions)
- $\lim_{x\to a,\,y\to b}f(x,y)$ is also written $\lim_{(x,y)\to(a,b)}f(x,y)$. It is a limit of a **multivariable function** [slide 38].
- Compute the two iterated limits $L_1=\lim_{x\to a}\{\lim_{y\to b}f\}=l$ and $L_2=\lim_{y\to b}\{\lim_{x\to a}f\}=m$.
  - If $l=m$, the limit exists and equals $l=m$.
  - If $l\neq m$, the limit does not exist (DNE).

  [slide 38]

### 2.9 Newton–Leibniz theorem
- If $F'(x)=f(x)$, then $\int_a^b f(x)\,dx=F(b)-F(a)$ [slide 40].
- When the limits of a definite integral are functions of $x$ and the integrand is a function of $t$ (or vice versa), use the theorem to differentiate the integral directly. You do not need to integrate first [slide 40].
  - The slide's own wording is: "When the limits of a definite integral are functions of t, and the integrands are functions of x or vice versa". Because of the "vice versa", the meaning is the same: the variable in the limits and the variable of integration differ (see Section 15) [slide 40].
- It is useful inside limits: an integral with a variable upper limit becomes a simple function after one L'Hospital step (Q25) [slide 41].

![Slide 40: Newton–Leibniz theorem, boxed formula d/dx ∫ from h(x) to g(x) of f(t) dt = f(g(x))·g'(x) − f(h(x))·h'(x)](slides/p40.jpg)

## 3. Definitions

- **Indeterminate form:** an expression whose value cannot be found by direct substitution, e.g. $\frac{0}{0}$, $\frac{\infty}{\infty}$, $0\times\infty$, $1^\infty$, $0^0$, $\infty^0$, $\infty-\infty$. The slides write "Indeterminate" next to each such form [slides 2, 4, 11, 17, 18, 29].
- **$1^+$ (practical value):** the expression approaches 1 through values **greater** than 1 [slide 2, slide 3].
- **$1^-$:** the expression approaches 1 through values **less** than 1 [slide 4, slide 5].
- **$[\,\cdot\,]$ (greatest integer function):**
  - $[1^+]=1$, used for $\left[\frac{\sin^{-1}x}{x}\right]$ and (only for $x\to0^+$) $\left[\frac{e^x-1}{x}\right]$.
  - $[1^-]=0$, used for $\left[\frac{\tan^{-1}x}{x}\right]$ and (only for $x\to0^+$) $\left[\frac{\ln(1+x)}{x}\right]$.

  [slides 3, 5, 8, 10]
- **Case 02 ($1^\infty$ form):** $\lim_{x\to a}[f(x)]^{g(x)}$ with $\lim f(x)=1$ and $\lim g(x)=\infty$ [slide 19].
- **Case 03 ($\infty^0$ / $0^0$ form):** $\lim[f(x)]^{g(x)}$ that comes out as $\infty^0$ or $0^0$ on substitution [slide 26].
- **Case 04 ($\infty-\infty$ form):** a difference of two quantities that both tend to infinity [slide 29].
- **Double limit:** $\lim_{(x,y)\to(a,b)}f(x,y)$ of a multivariable function [slide 38].
- **Iterated limits $L_1$, $L_2$:**
  - $L_1=\lim_{x\to a}\{\lim_{y\to b}f(x,y)\}=l$
  - $L_2=\lim_{y\to b}\{\lim_{x\to a}f(x,y)\}=m$

  [slide 38]
- **DNE:** "does not exist" [slide 38].
- **Newton–Leibniz theorem:** the rule for differentiating a definite integral whose limits depend on $x$ (formula in Section 4) [slide 40].

## 4. Formulas

| Formula | Meaning of symbols | Conditions / when valid | Source |
|---|---|---|---|
| $\lim_{x\to0}\frac{\sin^{-1}x}{x}=1$ (practically $1^+$) | ratio approaches 1 from above | $x\to0$ | [slide 2, slide 3] |
| $\lim_{x\to0}\left[\frac{\sin^{-1}x}{x}\right]=1$ | $[\,]$ = greatest integer | because the value is $1^+$ | [slide 3] |
| $\sin^{-1}x=x+\frac{x^3}{3!}+\frac{x^5}{5!}+\dots$ (as written on slide) | Maclaurin series | small $x$; see Section 15 for the true $x^5$ coefficient | [slide 3] |
| $\frac{\sin^{-1}x}{x}=1+\frac{x^2}{3!}+\frac{x^4}{5!}+\dots$ | "1 + some value" | small $x$ | [slide 3] |
| $\lim_{x\to0}\frac{\tan^{-1}x}{x}=1$ (practically $1^-$) | approaches 1 from below | $x\to0$ | [slide 4, slide 5] |
| $\lim_{x\to0}\left[\frac{\tan^{-1}x}{x}\right]=0$ | greatest integer of $1^-$ | | [slide 5] |
| $\tan^{-1}x=x-\frac{x^3}{3}+\dots$, so $\frac{\tan^{-1}x}{x}=1-\frac{x^2}{3}+\dots$ | "1 − some value" | small $x$ | [slide 5] |
| $\frac{d}{dx}\sin^{-1}x=\frac{1}{\sqrt{1-x^2}}$, $\frac{d}{dx}\tan^{-1}x=\frac{1}{1+x^2}$ | derivatives used in L'Hospital | | [slide 2, slide 4] |
| $\frac{\sin x}{x}<1$, $\frac{\sin^{-1}x}{x}>1$, $\frac{\tan x}{x}>1$, $\frac{\tan^{-1}x}{x}<1$ | comparison with $y=x$ | near $x=0$ | [slide 6] |
| $\lim\frac{x}{\sin x}=1^+$, $\lim\frac{x}{\tan x}=1^-$ | reciprocals | $x\to0$ | [slide 7] |
| $\log_e(1+x)=x-\frac{x^2}{2}+\frac{x^3}{3}-\frac{x^4}{4}+\dots$ | Taylor series | $-1<x\le1$ | [slide 8] |
| $\frac{\log_e(1+x)}{x}=1-\frac{x}{2}+\frac{x^2}{3}-\frac{x^3}{4}+\dots$; limit $=1^-$; $\lim\left[\frac{\log_e(1+x)}{x}\right]=0$ | from the left: $1^+$ and 1, so two-sided $[\cdot]$ DNE | $x\to0^+$ | [slide 8] |
| $\lim_{h\to0}\frac{\log_{10}(1+h)}{h}=\frac{1}{\log_e10}=\log_{10}e=0.4343$ | change of base | | [slide 9] |
| $e^x=1+x+\frac{x^2}{2!}+\frac{x^3}{3!}+\dots$ | Taylor series | all $x$ | [slide 10, slide 27] |
| $\frac{e^x-1}{x}=1+\frac{x}{2!}+\frac{x^2}{3!}+\dots$; $\lim=1^+$; $\lim\left[\frac{e^x-1}{x}\right]=1$ | from the left: $1^-$ and 0, so two-sided $[\cdot]$ DNE | $x\to0^+$ | [slide 10] |
| $\lim_{x\to0}\frac{a^x-1}{x}=\log_e a=\ln a$ | $a>0$ | | [slide 11, slide 12, slide 14] |
| (1) $\lim_{x\to a}\frac{x^n-a^n}{x-a}=na^{n-1}$ | provable by L'Hospital | | [slide 12] |
| (2) $\lim_{x\to0}\frac{\sin x}{x}=1^-$ | | | [slide 12] |
| (3) $\lim_{x\to0}\frac{\tan x}{x}=1^+$ | | | [slide 12] |
| (4) $\lim_{x\to0}\frac{e^x-1}{x}=1$ | slide writes $1^+$, true only for $x\to0^+$ | | [slide 12] |
| (5) $\lim_{x\to0}\frac{a^x-1}{x}=\ln a$ | | | [slide 12] |
| (6) $\lim\frac{1-\cos mx}{x^2}=\frac{m^2}{2}$ | $m$ constant | $x\to0$ (not written on slide) | [slide 12] |
| (7) $\lim_{x\to0}\frac{1-\cos mx}{1-\cos nx}=\frac{m^2}{n^2}$ | | | [slide 13] |
| (8) $\lim_{x\to0}(1+x)^{1/x}=e$ | note $x\to0$ (circled) | | [slide 13] |
| (9) $\lim_{x\to\infty}(1+1/x)^{x}=e$ | note $x\to\infty$ (circled) | | [slide 13] |
| (10) $\lim_{x\to\infty}(1+a/x)^{x/a}=e$ | | | [slide 13] |
| (11) $\lim_{x\to\infty}\frac{\sin x}{x}=0$ | bounded ÷ ∞ | | [slide 13] |
| (12) $\lim_{x\to0}\frac{\ln(1+x)}{x}=1$ | slide writes $1^-$, true only for $x\to0^+$ | | [slide 13] |
| (13) $\lim_{x\to0}\frac{\log_a(1+x)}{x}=\log_a e$ | | | [slide 13] |
| (14) $\lim_{x\to0}\frac{\sin^{-1}x}{x}=1^+$ | | | [slide 13] |
| (15) $\lim_{x\to0}\frac{\tan^{-1}x}{x}=1^-$ | | | [slide 13] |
| **Case 02:** $\lim_{x\to a}[f(x)]^{g(x)}=e^{L}$, $L=\lim_{x\to a}[f(x)-1]\,g(x)$ | $f\to1$, $g\to\infty$ | $1^\infty$ form | [slide 19] |
| $\lim_{h\to0}\ln(1+h)=h$ (i.e. $\ln(1+h)\approx h$) | from $\frac{\ln(1+h)}{h}\to1$ | $h\to0$ | [slide 19] |
| $\lim[f(x)]^{g(x)}=1^{-\infty}=\frac{1}{1^{\infty}}=\frac{1}{e^{L}}$, $L=\lim[f(x)-1]g(x)$ | | as written on slide; see Section 15 | [slide 20] |
| **Case 03:** $\ln y=\lim g(x)\ln f(x)=L$, so $y=e^{L}$ | | $\infty^0$ or $0^0$ form | [slide 26] |
| **Case 04:** $\infty-\infty$ → general form (LCM) or rationalise → $0/0$ or $\infty/\infty$ → L'Hospital | | | [slide 29] |
| Double limit: $l=m$ means the limit exists $=l=m$; $l\ne m$ means DNE | $l=L_1$, $m=L_2$ iterated limits | | [slide 38] |
| $\int_a^b f(x)\,dx=F(b)-F(a)$ | $F'=f$ | | [slide 40] |
| $\frac{d}{dx}\int_{h(x)}^{g(x)}f(t)\,dt=f(g(x))\,g'(x)-f(h(x))\,h'(x)$ | Newton–Leibniz | limits are functions of $x$ | [slide 40] |
| $\cos x=1-\frac{x^2}{2!}+\frac{x^4}{4!}-\dots$, $\sin x=x-\frac{x^3}{3!}+\frac{x^5}{5!}-\dots$ | used in parameter questions | all $x$ | [slide 33, slide 34] |
| $1+b^2\ge2b$ (from $(1-b)^2\ge0$) | AM–GM type inequality | equality at $b=1$ | [slide 37] |

## 5. Derivations

### 5.1 Why $\lim\frac{\sin^{-1}x}{x}=1^+$ and $\lim\frac{\tan^{-1}x}{x}=1^-$ [slides 2–5]
1. Substituting $x=0$ gives $\frac{\sin^{-1}0}{0}=\frac00$, which is indeterminate.
2. L'Hospital: $\lim\frac{1/\sqrt{1-x^2}}{1}=1$.
3. Series: $\frac{\sin^{-1}x}{x}=1+\frac{x^2}{3!}+\dots$. The added terms are positive for $x\neq0$, so the value is "1 + some value" $=1^+$.
4. For $\tan^{-1}$: L'Hospital gives $\frac{1/(1+x^2)}{1}\to1$. The series $\frac{\tan^{-1}x}{x}=1-\frac{x^2}{3}+\dots$ gives "1 − some value" $=1^-$.

### 5.2 Log and exponential limits from series [slide 8, slide 10]
- Divide $\ln(1+x)=x-\frac{x^2}{2}+\dots$ by $x$ to get $1-\frac{x}{2}+\dots$. This tends to $1^-$ for $x\to0^+$ and $1^+$ for $x\to0^-$.
- $e^x-1=x+\frac{x^2}{2!}+\dots$; divide by $x$ to get $1+\frac{x}{2!}+\dots$. This tends to $1^+$ for $x\to0^+$ and $1^-$ for $x\to0^-$.

### 5.3 $\lim_{x\to0}\frac{a^x-1}{x}=\ln a$ (added)
- L'Hospital: $\lim\frac{a^x\ln a}{1}=a^0\ln a=\ln a$. The slide uses this result directly [slide 11, slide 14].

### 5.4 Case 02 formula: $\lim f^g=e^{L}$ for the $1^\infty$ form [slide 19]
1. Let $y=\lim_{x\to a}[f(x)]^{g(x)}$ with $f(x)\to1$ and $g(x)\to\infty$ as $x\to a$.
2. Take logs: $\ln y=\lim g(x)\ln f(x)$.
3. Write $f(x)=1+(f(x)-1)$ and set $h=f(x)-1\to0$. Then $\ln y=\lim g(x)\ln(1+(f(x)-1))=\lim_{h\to0}g(x)\ln(1+h)$.
4. Since $\lim_{h\to0}\frac{\ln(1+h)}{h}=1$, near the limit $\ln(1+h)$ can be replaced by $h$.
5. So $\ln y=\lim g(x)\cdot h=\lim_{x\to a}g(x)[f(x)-1]=L$.
6. Therefore $y=e^{L}$.

![Slide 19: derivation of the 1^∞ shortcut lim f^g = e^L with L = lim [f(x) − 1] g(x)](slides/p19.jpg)

### 5.5 Case 03 method [slide 26]
- $y=\lim f^g$ gives $\ln y=\lim g(x)\ln f(x)=L$, so $y=e^{L}$. Here $L$ is usually a $0\times\infty$ form, which you convert to $0/0$ or $\infty/\infty$ for L'Hospital.

### 5.6 Standard limit (1) by L'Hospital [slide 12]
- (added) $\lim_{x\to a}\frac{x^n-a^n}{x-a}=\lim\frac{nx^{n-1}}{1}=na^{n-1}$.

## 6. Worked examples and solved questions

### Question 04: $\lim_{x\to0}\frac{\sin^{-1}x}{x}$ [slide 2]
- Substitution gives $\frac{\sin^{-1}0}{0}=\frac00$, which is indeterminate.
- L'Hospital: $\lim\frac{\frac{d}{dx}(\sin^{-1}x)}{\frac{d}{dx}x}=\lim\frac{1/\sqrt{1-x^2}}{1}=1$.
- **Answer:** 1, practically $1^+$.
- **Key idea:** inverse-trig $0/0$ limit, and the side from which it approaches 1.

### Question 05: $\lim_{x\to0}\frac{\tan^{-1}x}{x}$ [slide 4]
- Substitution gives $\frac{\tan^{-1}0}{0}=\frac00$, which is indeterminate.
- L'Hospital: $\lim\frac{1/(1+x^2)}{1}=1$.
- **Answer:** 1, practically $1^-$.

### Examples on log limits [slide 9]
- **(a)** $\lim_{x\to a}\frac{\log\{1+(x-a)\}}{x-a}$. Put $x-a=h\to0$. The limit becomes $\lim_{h\to0}\frac{\log(1+h)}{h}=1$.
- **(b)** $\lim_{h\to0}\frac{\log_{10}(1+h)}{h}$:
  - Change base: $=\lim\frac{\log_e(1+h)}{\log_e10\cdot h}$.
  - $=\frac{1}{\log_e10}\lim\frac{\log_e(1+h)}{h}=\frac{1}{\log_e10}=\log_{10}e$.
  - **Answer:** $0.4343$.

### Examples on exponential limits [slide 11]
- **(1)** $\lim_{x\to0}\frac{a^x-b^x}{x}$:
  - Substitution: $\frac{a^0-b^0}{0}=\frac{1-1}{0}=\frac00$, which is indeterminate.
  - **Method A (split):** $\frac{a^x-b^x}{x}=\frac{a^x-1}{x}-\frac{b^x-1}{x}$, which tends to $\ln a-\ln b$.
  - **Method B (L'Hospital):** $\lim\frac{a^x\log_ea-b^x\log_eb}{1}=\log_ea-\log_eb$.
  - **Answer:** $\log_e\frac ab=\ln\frac{a}{b}$.
- **(2)** $\lim_{x\to0}\frac{(ab)^x-a^x-b^x+1}{x^2}$:
  - Factorise the numerator: $a^x b^x-a^x-b^x+1=a^x(b^x-1)-1(b^x-1)=(a^x-1)(b^x-1)$.
  - So the limit is $\lim\frac{a^x-1}{x}\cdot\frac{b^x-1}{x}=\ln a\cdot\ln b$.
  - **Answer:** $\ln a\cdot\ln b$.
  - **Key idea:** factorise into two standard limits.

![Slide 11: a^x − b^x over x by splitting and by L'Hospital; (ab)^x − a^x − b^x + 1 factorised into (a^x − 1)(b^x − 1)](slides/p11.jpg)

### Question 06: $\lim_{x\to0}\frac{a^x-1}{x}$ [slide 14]
- **Answer:** $\log_e a$ (standard limit).

### Question 07: $\lim_{x\to0}\frac{x\cos x-\ln(1+x)}{x^2}$ [slide 15]
1. Substitution: $\frac{0\cos0-\ln(1+0)}{0^2}=\frac{0-0}{0}=\frac00$.
2. First L'Hospital: $\lim\frac{\cos x-x\sin x-\frac{1}{1+x}}{2x}$. At $x=0$ this is $\frac{\cos0-0-1}{0}=\frac00$ again.
3. Second L'Hospital: $\lim\frac{-\sin x-\sin x-x\cos x+\frac{1}{(1+x)^2}}{2}$.
4. At $x=0$: $\frac{-\sin0-\sin0-0\cdot\cos0+1}{2}$.
- **Answer:** $\frac12$.
- **Key idea:** apply L'Hospital repeatedly until the form is no longer indeterminate.

### Question 08: problem based on $0\times\infty$ or $\frac{\infty}{\infty}$: $\lim_{x\to0}\frac{\ln x}{\cot x}$ [slide 16]
1. Substitution: $\frac{\ln0}{\cot0}=\frac{\infty}{\infty}$.
2. L'Hospital: $\lim\frac{1/x}{-\operatorname{cosec}^2x}=\lim\left(-\frac{\sin^2x}{x}\right)$, which is $\frac00$.
3. L'Hospital again: $\lim\left(-\frac{2\sin x\cos x}{1}\right)=0$.
- **Answer:** 0.

### Question 09: $\lim_{x\to1}(x-1)\tan\frac{\pi x}{2}$ [slide 17]
1. Substitution: $(1-1)\tan\frac{\pi}{2}=0\times\infty$, an indeterminate form.
2. Rewrite as $\lim_{x\to1}\frac{x-1}{\cot\frac{\pi}{2}x}=\frac{0}{\cot\frac\pi2}=\frac00$.
3. L'Hospital: $\lim_{x\to1}\frac{1}{-\operatorname{cosec}^2\!\left(\frac\pi2x\right)\cdot\frac\pi2}=-\frac{2}{\pi}\sin^2\frac\pi2$.
- **Answer:** $-\frac{2}{\pi}$.
- **Key idea:** $0\times\infty$ → move one factor to the denominator as its reciprocal; remember the chain-rule factor $\frac\pi2$.

### Question 10: $\lim_{x\to0}\sin x\ln x$ [slide 18]
1. Substitution: $\sin0\cdot\ln0=0\times(-\infty)$, which is indeterminate.
2. Rewrite as $\lim\frac{\ln x}{\operatorname{cosec}x}$, which is $\frac{\infty}{\infty}$.
3. L'Hospital: $\lim\frac{1/x}{-\operatorname{cosec}x\cot x}=\lim\frac{1}{x\cos x}(-\sin^2x)$, which is $\frac00$.
4. L'Hospital again: $\lim\frac{-2\sin x\cos x}{\cos x-x\sin x}=\frac{-2\sin0\cos0}{\cos0-0\cdot\sin0}=0$.
- **Answer:** 0.

### Question 11: $\lim_{x\to0}(1+x)^{1/x}$ [slide 21]
- The form is $1^\infty$: $f(x)=1+x\to1$ and $g(x)=\frac1x\to\infty$.
- $L=\lim(f-1)g=\lim(1+x-1)\cdot\frac1x=\lim x\cdot\frac1x=1$.
- **Answer:** $e^{L}=e^1=e$.

### Question 12: $\lim_{x\to0}(1-\sin x)^{1/\sin x}$ [slide 22]
- Substitution gives $(1-\sin0)^{1/\sin0}=(1)^\infty$. Here $f=1-\sin x$ and $g=\frac1{\sin x}$.
- $L=\lim(1-\sin x-1)\cdot\frac1{\sin x}=\lim\frac{-\sin x}{\sin x}=-1$.
- **Answer:** $e^{-1}=\frac1e$.

### Question 13: $\lim_{x\to0}\left(\frac{\tan x}{x}\right)^{1/x^2}$ [slide 23]
- The form is $1^\infty$: $f=\frac{\tan x}{x}\to1$ and $g=\frac1{x^2}\to\infty$.
- Find $L$:
  1. $L=\lim\left(\frac{\tan x}{x}-1\right)\frac{1}{x^2}=\lim\frac{\tan x-x}{x^3}$.
  2. L'Hospital: $=\lim\frac{\sec^2x-1}{3x^2}$.
  3. L'Hospital again: $=\lim\frac{2\sec x\cdot\sec x\tan x-0}{6x}=\lim\frac{\sec^2x}{3}\cdot\frac{\tan x}{x}=\frac13$.
- **Answer:** $e^{1/3}$.

![Slide 23: Question 13, (tan x / x)^(1/x²) by the 1^∞ shortcut and two L'Hospital steps giving e^(1/3)](slides/p23.jpg)

### Question 14: $\lim_{x\to\infty}\left(\sin\frac1x+\cos\frac1x\right)^x$ [slide 24]
- $f=\sin\frac1x+\cos\frac1x$, so $\lim_{x\to\infty}f=\sin0+\cos0=1$. $g=x\to\infty$. The form is $1^\infty$.
- Find $L$:
  1. $L=\lim_{x\to\infty}\left(\sin\frac1x+\cos\frac1x-1\right)x$.
  2. Put $\frac1x=h\to0$: $L=\lim_{h\to0}\frac{\sin h+\cos h-1}{h}$.
  3. L'Hospital: $=\lim\frac{\cos h-\sin h}{1}=1$.
- **Answer:** $e$.
- **Key idea:** when $x\to\infty$, substitute $h=1/x$.

### Question 15: if $\lim_{x\to\infty}\left(1+\frac ax-\frac4{x^2}\right)^{2x}=e^2$, find $a$ [slide 25]
- Options: (a) 2, (b) $\frac32$, (c) $\frac12$, (d) $\frac23$.
- $\lim\left(1+\frac ax-\frac4{x^2}\right)=1$ and $\lim 2x\to\infty$, so the form is $1^\infty$. Since the limit is $e^{L}=e^2$, $L=2$.
- $L=\lim\left(1+\frac ax-\frac4{x^2}-1\right)\cdot2x=\lim\left(2a-\frac8x\right)=2a$.
- $2a=2$, so $a=1$.
- **Answer:** $a=1$. This is not among the options; the teacher wrote "NOT", i.e. none of the given options.

![Slide 25: Question 15, finding a from a given 1^∞ limit; answer a = 1, marked NOT (none of the options)](slides/p25.jpg)

### Question 16: $\lim_{x\to\infty}(1+x^2)^{e^{-x}}$ [slide 27]
- $f=1+x^2\to\infty$ and $g=e^{-x}\to0$, so the form is $\infty^0$ (Case 03).
- $L=\lim g\ln f=\lim e^{-x}\ln(1+x^2)=\lim\frac{\ln(1+x^2)}{e^x}$, which is $\frac\infty\infty$.
- L'Hospital: $\lim\frac{2x/(1+x^2)}{e^x}=\lim\frac{2x}{(1+x^2)e^x}=0$.
- **Answer:** $e^0=1$.
- The $e^x$ series is written at the top of the slide as a reminder that $e^x$ grows faster than any power of $x$.

### Question 17: $\lim_{x\to0}x^x$ [slide 28]
- The form is $0^0$, with $f=x$ and $g=x$.
- Find $L$:
  1. $L=\lim g\ln f=\lim x\ln x$, which is $0\times(-\infty)$.
  2. Rewrite: $=\lim\frac{\ln x}{1/x}$.
  3. L'Hospital: $=\lim\frac{1/x}{-1/x^2}=\lim(-x)=0$.
- **Answer:** $e^0=1$.

### Question 18: $\lim_{x\to0}\left(\frac1{x^2}-\frac1{\sin^2x}\right)$ [slide 30]
1. Substitution: $\frac10-\frac10=\infty-\infty$.
2. Take the LCM: $\lim\frac{\sin^2x-x^2}{x^2\sin^2x}$, which is $\frac00$.
3. Write the denominator as $x^4\cdot\frac{\sin^2x}{x^2}$. Since $\frac{\sin^2x}{x^2}\to1$, the limit becomes $\lim\frac{\sin^2x-x^2}{x^4}$.
4. L'Hospital: $\lim\frac{2\sin x\cos x-2x}{4x^3}=\lim\frac{\sin2x-2x}{4x^3}$.
5. L'Hospital: $\lim\frac{2(\cos2x-1)}{12x^2}=\lim\frac{-4\sin^2x}{12x^2}$, using $\cos2x-1=-2\sin^2x$.
6. $=\lim-\frac{4}{12}\left(\frac{\sin x}{x}\right)^2=-\frac13$.
- **Answer:** $-\frac{1}{3}$.

![Slide 30: Question 18, the ∞ − ∞ form converted by LCM, then repeated L'Hospital giving −1/3](slides/p30.jpg)

### Question 19: $\lim_{n\to\infty}\left(\sqrt{n^2+n}-\sqrt{n^2+1}\right)$ [slide 31]
1. Rationalise: multiply and divide by $\sqrt{n^2+n}+\sqrt{n^2+1}$.
2. $=\lim\frac{n^2+n-n^2-1}{\sqrt{n^2+n}+\sqrt{n^2+1}}=\lim\frac{n(1-1/n)}{n\left[\sqrt{1+1/n}+\sqrt{1+1/n^2}\right]}$.
3. $=\frac{1-0}{\sqrt{1+0}+\sqrt{1+0}}$.
- **Answer:** $\frac12$.

### Question 20: $\lim_{x\to0}\frac{A+B\cos x+C\sin x}{x^2}=2$; find $A,B,C$ [slide 33]
1. Expand: $\frac{A+B\left(1-\frac{x^2}{2!}+\frac{x^4}{4!}-\dots\right)+C\left(x-\frac{x^3}{3!}+\frac{x^5}{5!}-\dots\right)}{x^2}$.
2. Group the terms: $\frac{(A+B)-\frac{Bx^2}{2!}+Cx-\frac{Cx^3}{3!}+B\left(\frac{x^4}{4!}-\frac{x^6}{6!}\right)+C\left(\frac{x^5}{5!}-\frac{x^7}{7!}\right)}{x^2}$.
3. Divide by $x^2$: $\lim\left\{\frac{A+B}{x^2}-\frac B2+\frac Cx-\frac{Cx}{3!}+B\left(\frac{x^2}{4!}-\dots\right)+C\left(\frac{x^3}{5!}-\dots\right)\right\}=2$.
4. For a finite limit, the $\frac{1}{x^2}$ and $\frac1x$ coefficients must vanish: $A+B=0$ and $C=0$.
5. The constant term must equal the limit: $-\frac B2=2$, so $B=-4$, and then $A=-B=4$.
- **Answer:** $A=4$, $B=-4$, $C=0$.

![Slide 33: Question 20, series expansion and matching coefficients to find A = 4, B = −4, C = 0](slides/p33.jpg)

### Question 21: $\lim_{x\to0}\frac{x(1+a\cos x)-b\sin x}{x^3}=1$; find $a,b$ [slide 34]
1. Expand: $\frac{x\left(1+a-\frac{ax^2}{2!}+\frac{ax^4}{4!}-\frac{ax^6}{6!}+\dots\right)-b\left(x-\frac{x^3}{3!}+\frac{x^5}{5!}-\dots\right)}{x^3}$.
2. Collect terms: $\lim\left[\frac{1+a-b}{x^2}-\frac{a}{2!}+\frac{b}{3!}+x^2\left(\frac{a}{4!}-\frac{b}{5!}\right)+\dots\right]=1$.
3. The $1/x^2$ coefficient must vanish: $1+a-b=0$, i.e. $b-a=1$.
4. The constant term must equal 1: $-\frac a2+\frac b6=1$, i.e. $b-3a=6$.
5. Subtract: $2a=-5$, so $a=-\frac52$ and $b=-\frac32$.
- **Answer:** $a=-\frac52$, $b=-\frac32$.

### Question 22: the largest non-negative integer $a$ for which $\lim_{x\to1}\left\{\frac{-ax+\sin(x-1)+a}{x+\sin(x-1)-1}\right\}^{\frac{1-x}{1-\sqrt x}}=\frac14$ [slides 35–36]
1. Call the limit $y$. Then $\ln y=\lim_{x\to1}\left(\frac{1-x}{1-\sqrt x}\right)\ln\left(\frac{-ax+\sin(x-1)+a}{x+\sin(x-1)-1}\right)$.
2. Exponent: $\lim\frac{1-x}{1-\sqrt x}=\lim\frac{-1}{-\frac1{2\sqrt x}}=2$ by L'Hospital.
3. Base: it is $\frac00$ at $x=1$, so by L'Hospital $\lim\frac{-a+\cos(x-1)}{1+\cos(x-1)}=\frac{-a+1}{2}$.
4. So the limit is $\left(\frac{-a+1}{2}\right)^2=\frac14$, giving $\frac{-a+1}{2}=\pm\frac12$.
   - With $+\frac12$: $-a+1=1$, so $a=0$.
   - With $-\frac12$: $-a+1=-1$, so $a=2$.
- **Answer:** $a=2$, the largest of the two.
- **Key idea:** the base tends to a finite value, not 1, so evaluate the base and exponent limits separately (added remark).
- **Caution (added):** for $a=2$ the base tends to $\frac{1-2}{2}=-\frac12$, a negative number. Then $\ln(\text{base})$ in step 1 is not defined over the reals, and a negative base raised to a non-integer power is not real. The slide (and the usual answer key) still takes $a=2$ as the answer, since $\left(-\frac12\right)^2=\frac14$. Strictly over the reals, $a=0$ is the only value with a positive base. See Section 15 [slides 35–36].

![Slide 35: Question 22, splitting the exponent and the base, each by L'Hospital](slides/p35.jpg)

### Question 23: if $\lim_{x\to0}[1+x\ln(1+b^2)]^{1/x}=2b\sin^2\theta$ with $b>0$ and $\theta\in(-\pi,\pi)$, find $\theta$ [slide 37]
- Options: (a) $\pm\frac\pi4$, (b) $\pm\frac\pi3$, (c) $\pm\frac\pi6$, (d) $\pm\frac\pi2$ (ticked).
- The form is $1^\infty$, with $f=1+x\ln(1+b^2)$ and $g=\frac1x$.
- $L=\lim[f-1]g=\lim x\ln(1+b^2)\cdot\frac1x=\ln(1+b^2)$.
- So the limit is $e^{\ln(1+b^2)}=1+b^2$, which gives $1+b^2=2b\sin^2\theta$.
- **Method 1 (inequality):**
  - $(1-b)^2\ge0$ gives $1+b^2\ge2b$.
  - Since $\sin^2\theta\le1$, $1+b^2\ge2b\sin^2\theta$.
  - Equality needs $\sin^2\theta=1$ (and $b=1$), i.e. $\theta=\frac\pi2$.
- **Method 2 (boxed, discriminant):**
  - Treat it as a quadratic in $b$: $b^2-2b\sin^2\theta+1=0$, so $b=\frac{2\sin^2\theta\pm\sqrt{4\sin^4\theta-4}}{2}$.
  - For real $b$: $4\sin^4\theta-4\ge0$, so $\sin^4\theta\ge1$, hence $\sin^4\theta=1$.
  - So $\theta=\pm\frac\pi2$.
- **Answer:** (d) $\pm\frac{\pi}{2}$.

![Slide 37: Question 23, the 1^∞ shortcut followed by the inequality and discriminant arguments giving θ = ±π/2](slides/p37.jpg)

### Question 24: $\lim_{x\to1,\,y\to2}\frac{3x^2y}{x^2+y^2+5}$ [slide 39]
- $L_1=\lim_{x\to1}\left\{\lim_{y\to2}\frac{3x^2y}{x^2+y^2+5}\right\}=\lim_{x\to1}\frac{6x^2}{x^2+9}=\frac6{10}$.
- $L_2=\lim_{y\to2}\left\{\lim_{x\to1}\frac{3x^2y}{x^2+y^2+5}\right\}=\lim_{y\to2}\frac{3y}{y^2+6}=\frac6{10}$.
- The two iterated limits are equal.
- **Answer:** the limit exists and equals $0.6$.

### Question 25: $\lim_{x\to0}\left\{\frac{x-\int_0^x\cos t^2\,dt}{x^3-6x}\right\}$ [slide 41]
1. Substitution: $\frac{0-\int_0^0\cos t^2dt}{0^3-6\cdot0}=\frac00$.
2. L'Hospital, with Newton–Leibniz for the integral:
   - Numerator: $1-\left(\frac{dx}{dx}\cos x^2-\frac{d}{dx}(0)\cos0^2\right)=1-\cos x^2$.
   - Denominator (as written on the slide): $x^2-6$. It should be $3x^2-6$; see Section 15.
3. At $x=0$: $\frac{1-\cos0}{0-6}=0$.
- **Answer:** 0. The answer is the same with the corrected denominator, $\frac{0}{-6}=0$.

![Slide 41: Question 25, L'Hospital with Newton–Leibniz differentiation of ∫₀ˣ cos t² dt](slides/p41.jpg)

## 7. Traps and common mistakes

- **Exact value vs practical value:** do not stop at "limit = 1" when a greatest-integer bracket is present.
  - $\left[\frac{\sin^{-1}x}{x}\right]\to1$, $\left[\frac{\tan^{-1}x}{x}\right]\to0$ from both sides.
  - $\left[\frac{\ln(1+x)}{x}\right]\to0$ and $\left[\frac{e^x-1}{x}\right]\to1$ only for $x\to0^+$. From the left they give 1 and 0, so for two-sided $x\to0$ both DNE (correction).

  [slides 3, 5, 8, 10]
- **Inverse and reciprocal flip the side.** $\frac{\sin x}{x}\to1^-$ but $\frac{\sin^{-1}x}{x}\to1^+$ and $\frac{x}{\sin x}\to1^+$. $\frac{\tan x}{x}\to1^+$ but $\frac{\tan^{-1}x}{x}\to1^-$ and $\frac{x}{\tan x}\to1^-$ [slide 7].
- **Watch where $x$ tends.** The slide circles $x\to0$ in $(1+x)^{1/x}=e$ and $x\to\infty$ in $(1+1/x)^x=e$. Mixing them up gives a wrong answer [slide 13].
- **After one L'Hospital step, substitute again.** It may still be $0/0$; in Q7, Q8, Q10, Q13 and Q18 L'Hospital was applied two or more times [slides 15, 16, 18, 23, 30].
- **Chain-rule factors in L'Hospital.** Differentiating $\cot\frac{\pi x}{2}$ gives an extra factor $\frac\pi2$ (Q9) [slide 17].
- **$1^\infty$ shortcut only when the base → 1.** In Q22 the base tends to $\frac{1-a}{2}$, not 1, so the limits were evaluated separately [slides 35–36].
- **Taking logs needs a positive base.** In Q22 the accepted answer $a=2$ makes the base tend to $-\frac12$, where $\ln$ is undefined. Check the sign of the base before writing $\ln y$ (added caution) [slides 35–36].
- **In parameter questions, every negative power of $x$ must have zero coefficient.** Otherwise the limit is infinite; only then match the constant term (Q20, Q21) [slides 33–34].
- **Check the options.** In Q15 the computed $a=1$ matched none of the options, and the teacher marked "NOT". Trust your working [slide 25].
- **Double limits (added caution):** equal iterated limits ($l=m$) is the test given on the slide. Strictly, it is necessary but not sufficient for the limit to exist; if $l\ne m$, the limit certainly does not exist [slide 38].
- **Newton–Leibniz:** do not forget to multiply by the derivative of the limit, $g'(x)$. A constant limit contributes 0 [slide 40, slide 41].

## 8. Shortcuts and tricks

- **$1^\infty$ shortcut:** $\lim f^g=e^{\lim (f-1)g}$. This is much faster than taking logs every time [slide 19].
- **Factorisation trick:** $(ab)^x-a^x-b^x+1=(a^x-1)(b^x-1)$, which gives $\ln a\ln b$ directly [slide 11].
- **Split trick:** $\frac{a^x-b^x}{x}=\frac{a^x-1}{x}-\frac{b^x-1}{x}\to\ln\frac ab$ [slide 11].
- **Change of base:** $\log_{10}(1+h)=\frac{\ln(1+h)}{\ln10}$, so $\lim\frac{\log_{10}(1+h)}{h}=\log_{10}e\approx0.4343$ [slide 9].
- **Substitution:** for $x\to a$ use $h=x-a\to0$ [slide 9]. For $x\to\infty$ use $h=\frac1x\to0$ [slide 24].
- **Replace a known limit early.** In Q18, $\frac{\sin^2x}{x^2}\to1$ was pulled out before differentiating, which makes the algebra simpler [slide 30].
- **Use graphs to see $1^\pm$:** compare the curve with $y=x$. Above the line means $1^+$; below means $1^-$ [slides 6, 8, 10].
- **Memorise the standard limits table (1)–(15)** (marked "**SN") [slides 12–13]:
  - $\frac{1-\cos mx}{x^2}\to\frac{m^2}{2}$ and $\frac{1-\cos mx}{1-\cos nx}\to\frac{m^2}{n^2}$.
  - $\frac{x^n-a^n}{x-a}\to na^{n-1}$.
  - $\frac{\log_a(1+x)}{x}\to\log_a e$.
- **Rationalise** square-root differences as $n\to\infty$, then divide numerator and denominator by $n$ [slide 31].
- **MCQ elimination with inequalities:** $1+b^2\ge2b\ge2b\sin^2\theta$, so equality forces $\sin^2\theta=1$ (Q23) [slide 37].

## 9. Exam guidance

- Many slides carry the teacher's "**SN" mark, which appears to flag must-know content:
  - Important Notes on $\sin^{-1}$ and $\tan^{-1}$, and the graphical interpretation [slides 3, 5, 6].
  - Logarithmic and exponential limits [slides 8, 10].
  - The Standard Limits tables [slides 12, 13].
  - Case 02 ($1^\infty$) and its Important Note; Case 03 [slides 19, 20, 26].
  - Double limits and the Newton–Leibniz formula [slides 38, 40].
- MCQ-style questions with options appear in the lecture (Q15, Q23) and the assignment (Q11, Q12, Q19). Fill-in-the-blank/numerical questions also appear (Q15 blank, Assignment Q2, Q20) [slides 25, 37, 44, 53, 54, 61, 62].
- No explicit GATE weightage or PYQ years are written on the slides.

## 10. Teacher tips and study advice

None in this lecture (no study advice is written on the slides).

## 11. Motivation

None in this lecture.

## 12. Student doubts and Q&A

None in this lecture.

## 13. Links to other topics and subjects

- **Builds on:** Limits Part-01 (Questions 01–03, L'Hospital's rule, $\frac{\sin x}{x}$, $\frac{\tan x}{x}$), and differentiation of standard functions [slide 1, slides 2–4, slide 12].
- **Taylor/Maclaurin series:** used for the $1^\pm$ reasoning and the parameter questions. They will reappear in calculus (series expansions, mean value theorems) [slides 3, 5, 8, 10, 33, 34].
- **Double limits:** the first step towards multivariable calculus (continuity and partial derivatives of $f(x,y)$) [slide 38].
- **Newton–Leibniz theorem:** connects limits with integral calculus (definite integrals, the fundamental theorem of calculus) [slide 40].
- **Greatest integer function:** links to continuity and differentiability questions on piecewise functions (also in Assignment Q12) [slides 3, 5, 54].

## 14. Assignments and next lecture

**Assignment (Questions 01–20)** [slides 42–62]:
1. $\lim_{x\to0}\frac{\sqrt{1+x}-\sqrt{1-x}}{x}$ (marked $=\frac00$) [slide 43]
2. The value of $\lim_{x\to0^+}\frac{\sqrt x}{1-e^{2\sqrt x}}$ is ____ [slide 44]
3. $\lim_{x\to0}(\cos x)^{1/x^2}$ [slide 45]
4. $\lim_{x\to0}\left(\frac{a^x+b^x}{2}\right)^{1/x}$ [slide 46]
5. $\lim_{x\to0}\left\{\frac{a^x+b^x+c^x+d^x}{4}\right\}^{1/x}$ [slide 47]
6. $\lim_{x\to\infty}\left(\frac{3x-4}{3x+2}\right)^{\frac{x+1}{3}}$ [slide 48]
7. $\lim_{x\to\pi/2}\frac{\sin^22x}{\left(x-\frac\pi2\right)^2}$ [slide 49]
8. $\lim_{x\to0}(\cos x+a\sin bx)^{1/x}$ [slide 50]
9. $\lim_{x\to0}(2\cos x+3\sin4x)^{1/x}$ [slide 51]
10. $\lim_{x\to0}\frac{1-\cos3x}{x\sin2x}$ (marked $=\frac00$) [slide 52]
11. The limit $p=\lim_{x\to\pi}\left(\frac{x^2+\alpha x+2\pi^2}{x-\pi+2\sin x}\right)$ has a finite value for real $\alpha$. Find $\alpha$ and $p$ [slide 53]:
    - (a) $\alpha=-3\pi$, $p=\pi$
    - (b) $\alpha=-2\pi$, $p=2\pi$
    - (c) $\alpha=\pi$, $p=\pi$
    - (d) $\alpha=2\pi$, $p=3\pi$
12. $\lim_{x\to0}\frac{\sin[\cos x]}{1+[\cos x]}$, options (a) 0, (b) 1, (c) 2, (d) 3 [slide 54]
13. $\frac{d}{dx}\left\{\int_0^{\sin^2x}\sin^{-1}\sqrt t\,dt\right\}$ [slide 55]
14. $\frac{d}{dx}\left\{\int_{1/x}^{\sqrt x}\sin(t^2)\,dt\right\}$ [slide 56]
15. $l=\lim_{x\to\pi/4}\frac{\int_2^{\sec^2x}f(t)\,dt}{x^2-\frac{\pi^2}{16}}$ [slide 57]
16. Find $a,b$: $\lim_{x\to0}\frac{a\sinh x+b\sin x}{x^3}=\frac53$ (slide prints "a sin hx") [slide 58]
17. Find $a,b,c$ such that $\lim_{x\to0}\frac{x(a+b\cos x)-c\sin x}{x^5}=1$ [slide 59]
18. $\lim_{x\to0}\left(\frac1x\right)\ln\left(\frac{e^x+e^{2x}+e^{3x}+\dots+e^{nx}}{n}\right)=9$; find $n$ [slide 60]
19. If $\lim_{n\to\infty}\left(\sqrt{n^2-n-1}+n\alpha+\beta\right)=0$, find $8(\alpha+\beta)$; options (a) 4, (b) −8, (c) −4, (d) 8 [slide 61]
20. If $\beta=\lim_{x\to0}\frac{e^{x^3}-(1-x^{x})^{2/2}+\left((1-x^2)^{2/2}-1\right)\sin x}{x\sin^2x}$ (as printed; see Section 15), find $6\beta$ [slide 62]

**Next lecture:** not stated on the slides.

## 15. Unclear or illegible parts

- **"**SN" marks** on many slides [slides 3, 5, 6, 8, 10, 12, 13, 19, 20, 26, 38, 40]. Best guess: "Star Note" or "Short Note", meaning important and to be written in short notes.
- **Slide 3, $\sin^{-1}x$ series:** written as $x+\frac{x^3}{3!}+\frac{x^5}{5!}+\dots$. The correct series is $x+\frac{x^3}{6}+\frac{3x^5}{40}+\dots$. The first correction term $\frac{x^3}{3!}$ is right, so the conclusion $1^+$ still holds, but the $x^5$ coefficient on the slide is wrong.
- **Slide 6, label "$y=\tan x<x$":** the graph and the inequality $\frac{\tan x}{x}>1$ on the same slide show that $\tan x>x$ for small $x>0$. The "< x" label looks like a printing error.
- **Slide 12, standard limit (6):** $\text{Lt}\frac{1-\cos mx}{x^2}=\frac{m^2}{2}$ has no "$x\to$" written. It is meant to be $x\to0$.
- **Slide 16, Q8 ($\lim_{x\to0}\frac{\ln x}{\cot x}$):** $\ln x$ is defined only for $x>0$, so this is really $x\to0^+$. Similarly $\ln 0$ is written as $\infty$, but it is actually $-\infty$; the sign does not change the method.
- **Slide 20, "Important Note":** $\lim[f(x)]^{g(x)}=1^{-\infty}=\frac{1}{1^\infty}=\frac{1}{e^{L}}$ with $L=\lim[f(x)-1]g(x)$. Best reading: when the exponent tends to $-\infty$, write it as the reciprocal of a $1^{+\infty}$ form. Here $L$ must be computed with $|g|$ (i.e. $-g$). Using the original $g$ in $e^{L}$ already gives the right answer without the reciprocal, so do not apply both.
- **Slide 25, Q15:** the answer $a=1$ is not among the options, and the teacher wrote "NOT". The question or options may have a misprint, e.g. a different right-hand side than $e^2$.
- **Slide 26, Case 03:** the limit is written as $x\to0$, but the method applies to any $x\to a$ (Q16 uses $x\to\infty$).
- **Slide 27, Q16:** the original printed "$x\to0$" has been overwritten by hand as "$x\to\infty$". The solution uses $x\to\infty$.
- **Slide 34, Q21:** the line "$b-a=1$" follows from $1+a-b=0$, and "$b-3a=6$" from $-\frac a2+\frac b6=1$. Both are legible. Final values: $a=-\frac52$, $b=-\frac32$.
- **Slide 41, Q25:** the derivative of the denominator $x^3-6x$ is written as $x^2-6$. It should be $3x^2-6$. The final answer 0 is unaffected.
- **Slides 35–36, Q22:** the working takes $\ln$ of the base, but for the chosen answer $a=2$ the base tends to $-\frac12$. Over the reals that step (and the expression itself near $x=1$) is not defined; only $a=0$ gives a positive base. The slide's "Ans: $a=2$" is kept as written, since it matches the standard answer key for this question.
- **Slide 40, wording:** the text says the limits are "functions of t" and the integrands "functions of x". The boxed formula has it the other way round (limits $g(x)$, $h(x)$; integrand $f(t)$). The "or vice versa" covers both, so the formula itself is correct.
- **Slide 10, series:** the second line prints "x3/3!" instead of $\frac{x^3}{3!}$. This is only a typesetting slip.
- **Slide 58, Assignment Q16:** printed as "a sin hx". Most likely $a\sinh x$ (hyperbolic sine).
- **Slide 61, Assignment Q19:** printed "Of $\lim_{n\to\infty}$ …". Read it as "If".
- **Slide 62, Assignment Q20:** the exponents are garbled ("$(1-x^{x})^{2/2}$", "$(1-x^2)^{2/2}$"). Probable intended question: $\beta=\lim_{x\to0}\frac{e^{x^3}-(1-x^3)^{1/3}+\left((1-x^2)^{1/2}-1\right)\sin x}{x\sin^2x}$.
- **Slides 8 and 10, side of 1:** the slides give $\frac{\ln(1+x)}{x}\to1^-$ and $\frac{e^x-1}{x}\to1^+$ for $x\to0$. The next series terms, $-\frac x2$ and $+\frac x2$, change sign with $x$, so these hold only for $x\to0^+$. The two-sided limits without brackets are still 1, but $\left[\frac{\ln(1+x)}{x}\right]$ and $\left[\frac{e^x-1}{x}\right]$ DNE at 0.

## 16. Class admin and logistics

None in this lecture.

## Audit log
- Checked every page (slides 1–62) against the notes. All formulas and worked answers match the slides: Q04–Q25, standard limits (1)–(15), the Case 02/03/04 methods, double limits and Newton–Leibniz. The errors already flagged in Section 15 were re-checked and confirmed: the sin⁻¹x series coefficient, the "tan x < x" label, and the Q25 denominator derivative.
- Added to Section 2.4: the graph annotations on the log-limit slide (the point $x=1$ of $\log x$ shifting to the origin) [slide 8].
- Added to Section 2.5: the graph annotations on the exponential-limit slide (the y-intercept 1 of $e^x$ and its asymptote shifting down) [slide 10].
- Added to Section 2.9 and Section 15: the slide's exact wording of the Newton–Leibniz condition, with a note that "vice versa" covers it [slide 40].
- Added to Q22 (Section 6), Section 7 and Section 15: a caution that the accepted answer $a=2$ gives a negative base ($-\frac12$), so the $\ln$ step is not valid over the reals [slides 35–36].
- Added to Section 15: the "x3" typesetting slip in the $e^x-1$ series [slide 10], and the "Of" misprint for "If" in Assignment Q19 [slide 61].
- Embedded two more slide images: the Case 04 tree diagram [slide 29] and the Newton–Leibniz boxed formula [slide 40].
- Nothing else was missing. All existing content and image embeds are kept unchanged.
