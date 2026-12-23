# GATE practice problems: Continuity (100 questions)

Easy to hard. Answers with a one-line method are at the end: **try first, then check**.

Continuity covers: finding a constant, types of discontinuity, greatest integer and piecewise functions, composite functions, the intermediate value theorem, and two variables. The official EE syllabus lists only the mean value theorems, but EE has asked continuity directly (2009, 2010, 2015, 2017, 2020, 2021).

| Level | Questions | GATE PYQs | Adapted from a PYQ | New |
|---|---|---|---|---|
| Level 1: Basic | 1-15 | 2 | 4 | 9 |
| Level 2: Easy to medium | 16-40 | 4 | 11 | 10 |
| Level 3: GATE level | 41-80 | 8 | 14 | 18 |
| Level 4: Mixed test | 81-100 | 0 | 8 | 12 |
| **Total** | 100 | **14** | **37** | **49** |

**Why only 14 PYQs:** that is every usable question on this topic in the EE, EC, IN, ME, CE and CH papers (2007-2026). "Adapted" means a real GATE question with the function or numbers changed; it is **not** itself a GATE question.

**The most important habit:** before you write anything, say **which type it is, which method you will use, why it is allowed, and roughly how big the answer should be.** Rewriting the question is only one of the steps. To choose a method, use 7.10 of `Limits_Continuity_Differentiability_From_Zero.md`; for checks, 7.11. After solving, check your answer before you look at the key.

**How to use it**
1. Do about 10 a day, in order, with written working.
2. Wrong or stuck for 5 minutes? Mark it, read the method, and redo it the next day without looking.
3. Take Level 4 in one sitting. **17 out of 20 or more** means the topic is done. Repeat your wrong ones after 3 weeks.

MCQ = one correct option. MSQ = one or more correct. NAT = type a number.
Calculated answers were checked by computer. For theory questions the key counter-example or condition was checked where possible, and the reasoning is given. All 300 questions in the three sets were then solved a second time by separate solvers who could not see this key; every answer agreed.


---

## Level 1: Basic

15 questions. Aim: under 1 minute each, all correct.

**1.** $f(x) = \begin{cases} x+3, & x<2 \cr 2x+1, & x \ge 2 \end{cases}$. At $x=2$, $f$ is *(New; 1 mark, MCQ)*

(A) continuous &emsp; (B) discontinuous, jump of 1 &emsp; (C) discontinuous, jump of 5 &emsp; (D) not defined

**2.** If a function is continuous at a point, *(ME 2014 Set 3, Q.2; 1 mark, MCQ)*

- (A) the limit of the function may not exist at the point
- (B) the function must be derivable at the point
- (C) the limit of the function at the point tends to infinity
- (D) the limit must exist at the point and the value of limit should be same as the value of the function at that point

**3.** $f(x) = \dfrac{x^2-4}{x-2}$ for $x\ne2$. What value must $f(2)$ have for $f$ to be continuous? *(New; 1 mark, NAT)*

**4.** $f(x) = \begin{cases} kx+1, & x \le 3 \cr x^2-2, & x>3 \end{cases}$ is continuous at $x=3$. Find $k$. *(New; 1 mark, NAT)*

**5.** Which of these is NOT continuous at $x=0$? *(New; 1 mark, MCQ)*

(A) $|x|$ &emsp; (B) $\cos x$ &emsp; (C) $x^2$ &emsp; (D) $\dfrac{|x|}{x}$ with $f(0)=0$

**6.** $f(x) = \dfrac{\sin 3x}{x}$ for $x \ne 0$ and $f(0) = k$. Find $k$ so that $f$ is continuous at $x = 0$. *(Adapted from IN 2008, Q.2; 1 mark, NAT)*

**7.** $f(x) = \dfrac{\sin(x/3)}{x}$ for $x \ne 0$ and $f(0) = k$. Find $k$ so that $f$ is continuous at $x = 0$. *(Adapted from EC 2007, Q.4; 1 mark, NAT)*

**8.** The values of $x$ for which the function $f(x) = \dfrac{x^2-3x-4}{x^2+3x-4}$ is NOT continuous are *(ME 2016 Set 2, Q.2; 1 mark, MCQ)*

(A) 4 and $-1$ &emsp; (B) 4 and 1 &emsp; (C) $-4$ and 1 &emsp; (D) $-4$ and $-1$

**9.** The number of points of discontinuity of $\tan x$ in $[0, 2\pi]$ (count points where it is not defined) is *(New; 1 mark, NAT)*

**10.** $[x]$ is the greatest integer function. The number of discontinuities of $[x]$ in $(0.5, 3.5)$ is *(New; 1 mark, NAT)*

**11.** The discontinuity of $f(x) = \dfrac{x^2-1}{x-1}$ at $x=1$ is *(New; 1 mark, MCQ)*

(A) removable &emsp; (B) jump &emsp; (C) infinite &emsp; (D) oscillatory

**12.** The discontinuity of $f(x) = \dfrac{1}{x^2}$ at $x=0$ is *(New; 1 mark, MCQ)*

(A) removable &emsp; (B) jump &emsp; (C) infinite &emsp; (D) oscillatory

**13.** The size of the jump of $f(x) = \dfrac{|x|}{x}$ at $x=0$ is *(New; 1 mark, NAT)*

**14.** $f(x) = \dfrac{1-\cos 2x}{x^2}$ for $x \ne 0$ and $f(0) = k$. Find $k$ so that $f$ is continuous at $x = 0$. *(Adapted from ME 2012, Q.14; 1 mark, NAT)*

**15.** The function $f(x) = \dfrac{x^2-5x+6}{x^2-9}$ has *(Adapted from ME 2016 Set 2, Q.2; 1 mark, MCQ)*

- (A) removable discontinuities at $3$ and $-3$
- (B) a removable one at $3$ and an infinite one at $-3$
- (C) an infinite one at $3$ and a removable one at $-3$
- (D) infinite discontinuities at $3$ and $-3$


---

## Level 2: Easy to medium

25 questions, one idea each. Aim: under 2 minutes each.

**16.** $f(x) = \dfrac{e^{3x}-1}{\sin 2x}$ for $x \ne 0$ and $f(0) = k$. Find $k$ so that $f$ is continuous at $x = 0$. *(Adapted from ME 2014 Set 2, Q.2; 1 mark, NAT)*

**17.** $f(x) = \dfrac{\ln(1+6x)}{e^{2x}-1}$ for $x \ne 0$ and $f(0) = k$. Find $k$ so that $f$ is continuous at $x = 0$. *(Adapted from ME 2016 Set 3, Q.2; 1 mark, NAT)*

**18.** $f(x) = \dfrac{4x}{e^{2x}-1}$ for $x \ne 0$ and $f(0) = k$. Find $k$ so that $f$ is continuous at $x = 0$. *(Adapted from CH 2023, Q.11; 1 mark, NAT)*

**19.** $f(x) = \dfrac{x^{1/3}-3}{x-27}$ for $x \ne 27$ and $f(27) = k$. Find $k$ so that $f$ is continuous at $x = 27$. *(Adapted from ME 2008, Q.3; 1 mark, NAT)*

**20.** $f(x) = \dfrac{\tan 2x}{x^2-4x}$ for $x \ne 0$ and $f(0) = k$. Find $k$ so that $f$ is continuous at $x = 0$. *(Adapted from CE 2017 Set 1, Q.21; 1 mark, NAT)*

**21.** $f(x) = \dfrac{x^2+\sin 2x}{x}$ for $x \ne 0$ and $f(0) = k$. Find $k$ so that $f$ is continuous at $x = 0$. *(Adapted from ME 2017 Set 1, Q.2; 1 mark, NAT)*

**22.** $f(x) = \dfrac{\lambda\sin(2x/3)}{x}$ for $x\ne0$ and $f(0)=1$. Find $\lambda$ so that $f$ is continuous at $0$. *(Adapted from CE 2010, Q.1; 1 mark, MCQ)*

(A) $\frac{2}{3}$ &emsp; (B) $1$ &emsp; (C) $\frac{3}{2}$ &emsp; (D) $0$

**23.** What should be the value of $\lambda$ such that the function defined below is continuous at $x=\pi/2$? $f(x) = \begin{cases} \dfrac{\lambda\cos x}{\frac{\pi}{2}-x}, & \text{if } x \ne \pi/2 \cr 1, & \text{if } x = \pi/2 \end{cases}$ *(CE 2011, Q.27; 2 marks, MCQ)*

(A) $0$ &emsp; (B) $\frac{2}{\pi}$ &emsp; (C) $1$ &emsp; (D) $\frac{\pi}{2}$

**24.** $f(x) = \dfrac{5^x-1}{x}$ for $x \ne 0$ and $f(0) = k$. Find $k$ so that $f$ is continuous at $x = 0$. *(Adapted from CE 2014 Set 2, Q.26; 1 mark, MCQ)*

(A) $\ln 5$ &emsp; (B) $5$ &emsp; (C) $1$ &emsp; (D) $\frac{1}{\ln 5}$

**25.** $f(x) = x^2\sin\dfrac1x$ for $x \ne 0$ and $f(0) = k$. Find $k$ so that $f$ is continuous at $x = 0$. *(Adapted from IN 2023, Q.23; 1 mark, NAT)*

**26.** The discontinuity of $f(x) = \sin\dfrac1x$ at $x=0$ is *(New; 1 mark, MCQ)*

(A) removable &emsp; (B) jump &emsp; (C) infinite &emsp; (D) oscillatory

**27.** The size of the jump of $f(x) = \tan^{-1}\dfrac1x$ at $x=0$ is *(New; 1 mark, MCQ)*

(A) $\frac{\pi}{2}$ &emsp; (B) $\pi$ &emsp; (C) $2 \pi$ &emsp; (D) $1$

**28.** Given the following statements about a function $f:\mathbb{R}\to\mathbb{R}$, select the right option:<br>P: If $f(x)$ is continuous at $x=x_0$, then it is also differentiable at $x=x_0$.<br>Q: If $f(x)$ is continuous at $x=x_0$, then it may not be differentiable at $x=x_0$.<br>R: If $f(x)$ is differentiable at $x=x_0$, then it is also continuous at $x=x_0$. *(EC 2016 Set 1, Q.3; 1 mark, MCQ)*

(A) P is true, Q is false, R is false &emsp; (B) P is false, Q is true, R is true &emsp; (C) P is false, Q is true, R is false &emsp; (D) P is true, Q is false, R is true

**29.** For the integral $I = \displaystyle\int_{-1}^{1}\frac{1}{x^2}\thinspace dx$, which of the following statements is TRUE? *(CE 2023 Set 1, Q.11; 1 mark, MCQ)*

(A) $I=0$ &emsp; (B) $I=2$ &emsp; (C) $I=-2$ &emsp; (D) The integral does not converge

**30.** $f(x) = \begin{cases} x+1, & x \le 1 \cr ax+b, & 1<x<3 \cr x+5, & x \ge 3 \end{cases}$ is continuous everywhere. Then $(a,b)$ is *(New; 1 mark, MCQ)*

(A) $(3,-1)$ &emsp; (B) $(2,0)$ &emsp; (C) $(3,1)$ &emsp; (D) $(-1,3)$

**31.** $f(x) = \begin{cases} k^2x, & x \le 1 \cr kx+6, & x>1 \end{cases}$ is continuous. The possible values of $k$ are *(New; 1 mark, MCQ)*

(A) $3$ and $-2$ &emsp; (B) $-3$ and $2$ &emsp; (C) $6$ and $-1$ &emsp; (D) $3$ only

**32.** $g(x) = \begin{cases} -x, & x \le 1 \cr x+1, & x>1 \end{cases}$ and $f(x) = \begin{cases} 1-x, & x \le 0 \cr x^2, & x>0 \end{cases}$. The number of discontinuities of $f(g(x))$ on the whole real line is *(Adapted from EE 2017 Set 2, Q.26; 2 marks, NAT)*

**33.** The number of discontinuities of $|x-1|+|x-2|$ is *(New; 1 mark, NAT)*

**34.** The largest set on which $f(x) = \sqrt{4-x^2}$ is continuous is *(New; 1 mark, MCQ)*

(A) $(-2,2)$ &emsp; (B) $[-2,2]$ &emsp; (C) $\mathbb{R}$ &emsp; (D) $(-\infty,-2]\cup[2,\infty)$

**35.** Which interval must contain a root of $x^3+x-5=0$? *(New; 1 mark, MCQ)*

(A) $(0,1)$ &emsp; (B) $(1,2)$ &emsp; (C) $(2,3)$ &emsp; (D) $(-1,0)$

**36.** If a continuous function $f(x)$ does not have a root in the interval $[a,b]$, then which one of the following statements is TRUE? *(EE 2015 Set 1, Q.12; 1 mark, MCQ)*

(A) $f(a)\cdot f(b)=0$ &emsp; (B) $f(a)\cdot f(b)<0$ &emsp; (C) $f(a)\cdot f(b)>0$ &emsp; (D) $f(a)/f(b)\le0$

**37.** $f$ is continuous on $[a,b]$ and $f(a)\cdot f(b)>0$. Then in $(a,b)$, $f$ *(Adapted from EE 2015 Set 1, Q.12; 1 mark, MCQ)*

(A) has no root &emsp; (B) has exactly one root &emsp; (C) has an odd number of roots &emsp; (D) may or may not have roots

**38.** In a circuit with finite sources and no impulses, which quantity cannot jump at the switching instant $t=0$? *(New; 1 mark, MCQ)*

(A) capacitor current &emsp; (B) capacitor voltage &emsp; (C) inductor voltage &emsp; (D) resistor current

**39.** $v(t) = \begin{cases} t, & 0 \le t<3 \cr a\thinspace e^{-(t-3)}, & t \ge 3 \end{cases}$ is a capacitor voltage. Find $a$. *(New; 1 mark, NAT)*

**40.** $f(x) = \dfrac{\sqrt{1+x}-1}{x}$ for $x \ne 0$. The value $f(0)$ that makes $f$ continuous is *(New; 1 mark, NAT)*


---

## Level 3: GATE level

40 questions. Aim: 2 to 3 minutes for 1 mark, 4 to 5 for 2 marks.

**41.** $f(x) = \dfrac{e^{2x}-2x-1}{\cos x-1}$ for $x \ne 0$ and $f(0) = k$. Find $k$ so that $f$ is continuous at $x = 0$. *(Adapted from CH 2026, Q.22; 1 mark, NAT)*

**42.** $f(x) = \dfrac{e^{2x}-(1+2x+2x^2)}{x^3}$ for $x \ne 0$ and $f(0) = k$. Find $k$ so that $f$ is continuous at $x = 0$. *(Adapted from ME 2007, Q.27; 2 marks, NAT)*

**43.** $f(x) = \dfrac{x-\sin x}{x(1-\cos x)}$ for $x \ne 0$ and $f(0) = k$. Find $k$ so that $f$ is continuous at $x = 0$. *(Adapted from ME 2014 Set 1, Q.2; 1 mark, NAT)*

**44.** $f(x) = \dfrac{1-\cos(2x^2)}{x^4}$ for $x \ne 0$ and $f(0) = k$. Find $k$ so that $f$ is continuous at $x = 0$. *(Adapted from ME 2015 Set 1, Q.14; 1 mark, NAT)*

**45.** $f(x) = \dfrac{\sin 3x}{x+2\sin x}$ for $x \ne 0$ and $f(0) = k$. Find $k$ so that $f$ is continuous at $x = 0$. *(Adapted from ME 2015 Set 3, Q.26; 1 mark, NAT)*

**46.** $f(x) = \dfrac{x\sin x}{1-\cos 2x}$ for $x \ne 0$ and $f(0) = k$. Find $k$ so that $f$ is continuous at $x = 0$. *(Adapted from CE 2019 Set 2, Q.3; 1 mark, NAT)*

**47.** $f(x) = \dfrac{x}{x-1}-\dfrac{1}{\ln x}$ for $x \ne 1$ and $f(1) = k$. Find $k$ so that $f$ is continuous at $x = 1$. *(Adapted from CE 2021 Set 1, Q.18; 2 marks, NAT)*

**48.** $f(x) = (1+x)^{2/x}$ for $x \ne 0$ and $f(0) = k$. Find $k$ so that $f$ is continuous at $x = 0$. *(Adapted from CE 2015 Set 2, Q.14; 1 mark, MCQ)*

(A) $1$ &emsp; (B) $2$ &emsp; (C) $e$ &emsp; (D) $e^{2}$

**49.** $f(x) = (1+3x)^{1/x}$ for $x \ne 0$ and $f(0) = k$. Find $k$ so that $f$ is continuous at $x = 0$. *(Adapted from EC 2014 Set 2, Q.4; 1 mark, MCQ)*

(A) $e^{\frac{1}{3}}$ &emsp; (B) $e^{3}$ &emsp; (C) $3$ &emsp; (D) $1$

**50.** $f(x) = \dfrac{\lambda(1-\sin x)}{(\frac\pi2-x)^2}$ for $x\ne\frac\pi2$ and $f(\frac\pi2)=1$. Find $\lambda$ so that $f$ is continuous. *(Adapted from CE 2011, Q.27; 2 marks, NAT)*

**51.** $f(x) = \dfrac{x^2+ax+6}{x-2}$ for $x\ne2$ and $f(2)=k$. If $f$ is continuous at 2, then *(Adapted from ME 2022 Set 1, Q.11; 2 marks, MCQ)*

(A) $a=-5,\ k=-1$ &emsp; (B) $a=-5,\ k=1$ &emsp; (C) $a=5,\ k=-1$ &emsp; (D) $a=-1,\ k=5$

**52.** Let $g(x) = \begin{cases} -x, & x \le 1 \cr x+1, & x \ge 1 \end{cases}$ and $f(x) = \begin{cases} 1-x, & x \le 0 \cr x^2, & x>0 \end{cases}$. Consider the composition of $f$ and $g$, i.e., $(f\circ g)(x)=f(g(x))$. The number of discontinuities in $(f\circ g)(x)$ present in the interval $(-\infty,0)$ is: (Note: the paper prints $x=1$ in both lines of $g$; this does not affect the answer.) *(EE 2017 Set 2, Q.26; 2 marks, MCQ)*

(A) $0$ &emsp; (B) $1$ &emsp; (C) $2$ &emsp; (D) $4$

**53.** Let $\max\lbrace a,b\rbrace$ denote the maximum of two real numbers $a$ and $b$. Which of the following statement(s) is/are TRUE about the function $f(x)=\max\lbrace 3-x,\ x-1\rbrace$? *(CE 2022 Set 1, Q.45; 2 marks, MSQ)*

(A) It is continuous on its domain. &emsp; (B) It has a local minimum at $x=2$. &emsp; (C) It has a local maximum at $x=2$. &emsp; (D) It is differentiable on its domain.

**54.** At $t=0$, the function $f(t)=\dfrac{\sin t}{t}$ has (Note: take $f(0)=1$, its limiting value.) *(EE 2010, Q.26; 2 marks, MCQ)*

(A) a minimum &emsp; (B) a discontinuity &emsp; (C) a point of inflection &emsp; (D) a maximum

**55.** $f(x) = \begin{cases} -2\sin x, & x \le -\frac{\pi}{2} \cr a\sin x+b, & -\frac{\pi}{2}<x<\frac{\pi}{2} \cr \cos x, & x \ge \frac{\pi}{2} \end{cases}$ is continuous. Then $(a,b)$ is *(New; 2 marks, MCQ)*

(A) $(1,-1)$ &emsp; (B) $(-1,1)$ &emsp; (C) $(1,1)$ &emsp; (D) $(-1,-1)$

**56.** $f(x)=[x]+[-x]$, where $[\thinspace \cdot\thinspace ]$ is the greatest integer function. At $x=2$ the discontinuity is *(New; 1 mark, MCQ)*

(A) removable &emsp; (B) jump &emsp; (C) infinite &emsp; (D) oscillatory

**57.** The number of discontinuities of $x[x]$ in $(-2.5, 2.5)$ is ($[\thinspace \cdot\thinspace ]$ = greatest integer) *(New; 2 marks, NAT)*

**58.** The number of discontinuities of $[x^2]$ in $(0,2)$ is ($[\thinspace \cdot\thinspace ]$ = greatest integer) *(New; 2 marks, NAT)*

**59.** The number of discontinuities of $[\sin x]$ in $(0,2\pi)$ is ($[\thinspace \cdot\thinspace ]$ = greatest integer) *(New; 2 marks, NAT)*

**60.** The number of points where $\operatorname{sgn}(x^2-3x+2)$ is discontinuous is *(New; 1 mark, NAT)*

**61.** $f(u)=\dfrac{1}{u^2+u-2}$ and $u=\dfrac{1}{x-1}$. The number of points of discontinuity of $f$ as a function of $x$ (count points where it is not defined) is *(New; 2 marks, NAT)*

**62.** The number of points of discontinuity of $\dfrac{1}{\ln|x|}$ (count points where it is not defined) is *(New; 1 mark, NAT)*

**63.** $f(x)=\dfrac{1}{1+e^{1/x}}$ for $x\ne0$. At $x=0$ the discontinuity is *(New; 2 marks, MCQ)*

(A) removable &emsp; (B) jump &emsp; (C) infinite &emsp; (D) oscillatory

**64.** $f(x) = \begin{cases} x, & x \text{ rational} \cr 1-x, & x \text{ irrational} \end{cases}$. $f$ is continuous *(New; 2 marks, MCQ)*

(A) everywhere &emsp; (B) nowhere &emsp; (C) only at $x=\frac12$ &emsp; (D) only at $x=0$

**65.** $f(x)=\displaystyle\lim_{n\to\infty}\frac{x^{2n}}{1+x^{2n}}$. The number of discontinuities of $f$ is *(New; 2 marks, NAT)*

**66.** In the open interval $(0,1)$, the polynomial $p(x)=x^4-4x^3+2$ has *(EE 2021, Q.26; 2 marks, MCQ)*

(A) two real roots &emsp; (B) one real root &emsp; (C) three real roots &emsp; (D) no real roots

**67.** The number of roots of $x^3-6x+2=0$ in $(0,1)$ is *(Adapted from EE 2021, Q.26; 2 marks, NAT)*

**68.** The number of roots of $e^x=3x$ in $(0,2)$ is *(New; 2 marks, NAT)*

**69.** $ax^3+bx^2+cx+d$ is a polynomial on real $x$ over real coefficients $a,b,c,d$ wherein $a\ne0$. Which of the following statements is true? *(EE 2020, Q.1; 1 mark, MCQ)*

- (A) $d$ can be chosen to ensure that $x=0$ is a root for any given set $a,b,c$.
- (B) No choice of coefficients can make all roots identical.
- (C) $a,b,c,d$ can be chosen to ensure that all roots are complex.
- (D) $c$ alone cannot ensure that all roots are real.

**70.** A cubic polynomial with real coefficients *(EE 2009, Q.38; 2 marks, MCQ)*

- (A) can possibly have no extrema and no zero crossings
- (B) may have up to three extrema and upto 2 zero crossings
- (C) cannot have more than two extrema and more than three zero crossings
- (D) will always have an equal number of extrema and zero crossings

**71.** Consider a non-negative function $f(x)$ which is continuous and bounded over the interval $[2,8]$. Let $M$ and $m$ denote, respectively, the maximum and the minimum values of $f(x)$ over the interval. Among the combinations of $\alpha$ and $\beta$ given below, choose the one(s) for which the inequality $\beta \le \displaystyle\int_2^8 f(x)\thinspace dx \le \alpha$ is guaranteed to hold. *(EC 2025, Q.51; 2 marks, MSQ)*

(A) $\beta=5m,\ \alpha=7M$ &emsp; (B) $\beta=6m,\ \alpha=5M$ &emsp; (C) $\beta=7m,\ \alpha=6M$ &emsp; (D) $\beta=7m,\ \alpha=5M$

**72.** Let $f(x)$ be a continuous function defined in $[0,2]\to\mathbb{R}$ and satisfying the equation $\displaystyle\int_0^2 f(x)[x-f(x)]\thinspace dx=\frac23$. The value of $f(1)$ is *(CE 2026 Set 1, Q.36; 2 marks, MCQ)*

(A) $1$ &emsp; (B) $2$ &emsp; (C) $\frac{1}{2}$ &emsp; (D) $0$

**73.** $\displaystyle\int_{-1}^{1}\frac{dx}{\sqrt{|x|}}$ equals *(Adapted from CE 2023 Set 1, Q.11; 2 marks, MCQ)*

(A) $0$ &emsp; (B) $2$ &emsp; (C) $4$ &emsp; (D) does not converge

**74.** $f(x,y)=\dfrac{xy}{x^2+y^2}$ for $(x,y)\ne(0,0)$ and $f(0,0)=k$. For which $k$ is $f$ continuous at the origin? *(Adapted from CE 2016 Set 2, Q.5; 2 marks, MCQ)*

(A) $0$ &emsp; (B) $\frac{1}{2}$ &emsp; (C) $1$ &emsp; (D) no value of $k$

**75.** $f(x,y)=\dfrac{x^2y}{x^2+y^2}$ for $(x,y)\ne(0,0)$. The value $f(0,0)$ that makes $f$ continuous is *(New; 2 marks, NAT)*

**76.** $f$ and $g$ are defined on $\mathbb{R}$, $f$ is discontinuous at 0 and $g$ is continuous at 0. Which statements are always true? *(New; 2 marks, MSQ)*

- (A) $f+g$ is discontinuous at 0
- (B) $fg$ is discontinuous at 0
- (C) $|f|$ is discontinuous at 0
- (D) $fg$ is continuous at 0 if $g(0)=0$ and $f$ is bounded

**77.** $f$ is continuous on the closed interval $[a,b]$. Which statements are always true? *(New; 2 marks, MSQ)*

- (A) $f$ is bounded on $[a,b]$
- (B) $f$ attains a maximum on $[a,b]$
- (C) $f$ is differentiable on $(a,b)$
- (D) $f$ takes every value between $f(a)$ and $f(b)$

**78.** $f(x)=\dfrac{8^x-4^x-2^x+1}{x^2}$ for $x\ne0$. $f(0)$ for continuity is *(New; 2 marks, MCQ)*

(A) $(\ln 2)^{2}$ &emsp; (B) $2 (\ln 2)^{2}$ &emsp; (C) $3 \ln 2$ &emsp; (D) $2 \ln 2$

**79.** $f(x) = \begin{cases} \dfrac{1-\cos4x}{x^2}, & x<0 \cr a, & x=0 \cr \dfrac{\sqrt x}{\sqrt{16+\sqrt x}-4}, & x>0 \end{cases}$ is continuous at 0. Find $a$. *(New; 2 marks, NAT)*

**80.** $F(x)=\displaystyle\int_0^x[t]\thinspace dt$, where $[\thinspace \cdot\thinspace ]$ is the greatest integer function. At $x=1$, $F$ is *(New; 1 mark, MCQ)*

(A) continuous and differentiable &emsp; (B) continuous but not differentiable &emsp; (C) differentiable but not continuous &emsp; (D) neither continuous nor differentiable


---

## Level 4: Mixed test

20 questions, 45 minutes, no notes, GATE calculator only. Sources are hidden until the answer key.

**81.** The number of discontinuities of the sawtooth $x(t)=t-[t]$ in $(0,10)$ is ($[\thinspace \cdot\thinspace ]$ = greatest integer) *(1 mark, NAT)*

**82.** $f(x) = \begin{cases} x^2, & x \text{ rational} \cr 3x-2, & x \text{ irrational} \end{cases}$. The number of points where $f$ is continuous is *(2 marks, NAT)*

**83.** $f(x) = \begin{cases} (1+|\sin x|)^{a/|\sin x|}, & -\frac{\pi}{6}<x<0 \cr b, & x=0 \cr e^{\tan2x/\tan3x}, & 0<x<\frac{\pi}{6} \end{cases}$ is continuous at 0. Then *(2 marks, MCQ)*

(A) $a=\frac23,\ b=e^{2/3}$ &emsp; (B) $a=\frac32,\ b=e^{3/2}$ &emsp; (C) $a=\frac23,\ b=\frac23$ &emsp; (D) $a=1,\ b=e$

**84.** $\lim_{x\to a}f(x)$ exists and is finite. Then at $x=a$, $f$ *(1 mark, MCQ)*

- (A) is continuous
- (B) is defined but may be discontinuous
- (C) is either continuous or has a removable discontinuity
- (D) has a jump discontinuity

**85.** $f$ is continuous, $f(x+y)=f(x)+f(y)$ for all real $x,y$, and $f(1)=3$. Find $f(2.5)$. *(2 marks, NAT)*

**86.** The least number of real roots of a polynomial of degree 5 with real coefficients is *(1 mark, NAT)*

**87.** $f(x) = \begin{cases} \dfrac{\sin(\pi x)}{x-1}, & x \ne 1 \cr k, & x=1 \end{cases}$ is continuous. Then $k$ is *(2 marks, MCQ)*

(A) $\pi$ &emsp; (B) $-\pi$ &emsp; (C) $0$ &emsp; (D) $1$

**88.** $g$ is differentiable with $g(0)=0$, $g'(0)=3$. $f(x)=\dfrac{1}{x^2}\displaystyle\int_0^{g(x)}2t\thinspace dt$ for $x\ne0$. $f(0)$ for continuity is *(2 marks, NAT)*

**89.** Which functions can be made continuous at $x=0$ by choosing $f(0)$? *(2 marks, MSQ)*

(A) $x\sin\frac1x$ &emsp; (B) $\frac{|x|}{x}$ &emsp; (C) $\frac{\sin x}{|x|}$ &emsp; (D) $\frac{1-\cos x}{x}$

**90.** $f(x) = \dfrac{1-e^{-2(1-x)}}{1-x}$ for $x \ne 1$ and $f(1) = k$. Find $k$ so that $f$ is continuous at $x = 1$. *(1 mark, NAT)*

**91.** $f:[0,1]\to[0,1]$ is continuous. Which statement must be true? *(1 mark, MCQ)*

(A) $f(c)=c$ for some $c\in[0,1]$ &emsp; (B) $f(c)=0$ for some $c\in[0,1]$ &emsp; (C) $f$ is increasing &emsp; (D) $f(0)=0$ and $f(1)=1$

**92.** $f$ is continuous on $[1,5]$ with minimum 2 and maximum 7. Which of these could be the value of $\displaystyle\int_1^5f(x)\thinspace dx$? *(2 marks, MSQ)*

(A) $6$ &emsp; (B) $15$ &emsp; (C) $27$ &emsp; (D) $30$

**93.** $f(x)=\dfrac{\ln(1+ax)-\ln(1-bx)}{x}$ for $x\ne0$. $f(0)$ for continuity is *(2 marks, MCQ)*

(A) $a-b$ &emsp; (B) $a+b$ &emsp; (C) $ab$ &emsp; (D) $b-a$

**94.** $f:[0,3]\to\mathbb{R}$ is continuous and takes only rational values. $f(0)=4$. Find $f(3)$. *(1 mark, NAT)*

**95.** $x(t)=r(t)-r(t-1)-u(t-2)$, where $r$ is the unit ramp and $u$ the unit step. The number of discontinuities of $x(t)$ is *(1 mark, NAT)*

**96.** $f(x)=(x-\frac\pi2)\tan x$ for $x\ne\frac\pi2$. The value $f(\frac\pi2)$ that makes $f$ continuous is *(1 mark, MCQ)*

(A) $0$ &emsp; (B) $1$ &emsp; (C) $-1$ &emsp; (D) no such value

**97.** The discontinuity of $f(x)=\dfrac{\cos x}{(x-\frac\pi2)^3}$ at $x=\frac\pi2$ is *(1 mark, MCQ)*

(A) removable &emsp; (B) jump &emsp; (C) infinite &emsp; (D) oscillatory

**98.** $f(x)=e^{-1/x^2}$ for $x\ne0$. $f(0)$ for continuity is *(1 mark, NAT)*

**99.** $f$ is continuous on $[0,1]$ and $\displaystyle\int_0^1f(x)[2x-f(x)]\thinspace dx=\frac13$. Find $f(\frac12)$. *(2 marks, NAT)*

**100.** $f(x)=[x]^2-[x^2]$, where $[\thinspace \cdot\thinspace ]$ is the greatest integer function. Among the integers, $f$ is continuous *(2 marks, MCQ)*

(A) at all of them &emsp; (B) at none of them &emsp; (C) only at $x=1$ &emsp; (D) only at $x=0$


---

# Quick answer key

For fast marking. The method for each question is in the next part.

| | | | | |
|---|---|---|---|---|
| 1: **A** | 2: **D** | 3: **4** | 4: **2** | 5: **D** |
| 6: **3** | 7: $\frac{1}{3}$ ≈ **0.333** | 8: **C** | 9: **2** | 10: **3** |
| 11: **A** | 12: **C** | 13: **2** | 14: **2** | 15: **B** |
| 16: **1.5** | 17: **3** | 18: **2** | 19: $\frac{1}{27}$ ≈ **0.037** | 20: **-0.5** |
| 21: **2** | 22: **C** | 23: **C** | 24: **A** | 25: **0** |
| 26: **D** | 27: **B** | 28: **B** | 29: **D** | 30: **A** |
| 31: **A** | 32: **2** | 33: **0** | 34: **B** | 35: **B** |
| 36: **C** | 37: **D** | 38: **B** | 39: **3** | 40: **0.5** |
| 41: **-4** | 42: $\frac{4}{3}$ ≈ **1.333** | 43: $\frac{1}{3}$ ≈ **0.333** | 44: **2** | 45: **1** |
| 46: **0.5** | 47: **0.5** | 48: **D** | 49: **B** | 50: **2** |
| 51: **A** | 52: **A** | 53: **A,B** | 54: **D** | 55: **B** |
| 56: **A** | 57: **4** | 58: **3** | 59: **2** | 60: **2** |
| 61: **3** | 62: **3** | 63: **B** | 64: **C** | 65: **2** |
| 66: **B** | 67: **1** | 68: **2** | 69: **A** | 70: **C** |
| 71: **A** | 72: **C** | 73: **C** | 74: **D** | 75: **0** |
| 76: **A,D** | 77: **A,B,D** | 78: **B** | 79: **8** | 80: **B** |
| 81: **9** | 82: **2** | 83: **A** | 84: **C** | 85: **7.5** |
| 86: **1** | 87: **B** | 88: **9** | 89: **A,D** | 90: **2** |
| 91: **A** | 92: **B,C** | 93: **B** | 94: **4** | 95: **1** |
| 96: **C** | 97: **C** | 98: **0** | 99: **0.5** | 100: **C** |

---

# Answers and methods

✓ in the Source column means the answer matches the **official GATE key** printed in the paper PDF. The papers for 2007-2011, 2013 and 2022-2026 have no key in the repo, so those answers rest on two separate solutions that agree.


## Level 1: Basic

| Q | Answer | Method | Source |
|---|---|---|---|
| 1 | **(A)** continuous | Left limit 5, right limit 5, value 5. | New |
| 2 | **(D)** the limit must exist at the point and the value of limit should be same as the value of the function at that point | This is the definition: left limit = right limit = value. | ME 2014 Set 3, Q.2 ✓ |
| 3 | **$4$** | Cancel: $x+2$. | New |
| 4 | **$2$** | $3k+1 = 7$. | New |
| 5 | **(D)** $\dfrac{\vert x\vert }{x}$ with $f(0)=0$ | It jumps from $-1$ to $1$. | New |
| 6 | **$3$** | $\sin(ax)/x \to a$. | Adapted from IN 2008, Q.2 |
| 7 | **$\frac{1}{3}$** | $\sin(ax)/x \to a$. | Adapted from EC 2007, Q.4 |
| 8 | **(C)** $-4$ and 1 | Denominator $(x+4)(x-1) = 0$. A rational function breaks only where the denominator is 0. | ME 2016 Set 2, Q.2 ✓ |
| 9 | **$2$** | $\cos x=0$ at $\frac\pi2$ and $\frac{3\pi}2$. | New |
| 10 | **$3$** | It jumps at every integer: 1, 2, 3. | New |
| 11 | **(A)** removable | The limit exists (2). Only the value is missing, so one point can repair it. | New |
| 12 | **(C)** infinite | $f \to \infty$. | New |
| 13 | **$2$** | From $-1$ to $1$. | New |
| 14 | **$2$** | $1-\cos u \sim \frac{u^2}{2}$ with $u=2x$. | Adapted from ME 2012, Q.14 |
| 15 | **(B)** a removable one at $3$ and an infinite one at $-3$ | $\frac{(x-2)(x-3)}{(x-3)(x+3)}$: the factor $x-3$ cancels, $x+3$ doesn't. | Adapted from ME 2016 Set 2, Q.2 |

## Level 2: Easy to medium

| Q | Answer | Method | Source |
|---|---|---|---|
| 16 | **$\frac{3}{2}$** | $\frac{3x}{2x}$. | Adapted from ME 2014 Set 2, Q.2 |
| 17 | **$3$** | $\frac{6x}{2x}$. | Adapted from ME 2016 Set 3, Q.2 |
| 18 | **$2$** | $\frac{4x}{2x}$. | Adapted from CH 2023, Q.11 |
| 19 | **$\frac{1}{27}$** | Derivative of $x^{1/3}$ at 27: $\frac13\cdot\frac19$. | Adapted from ME 2008, Q.3 |
| 20 | **$-\frac{1}{2}$** | $\frac{2x}{x(x-4)} \to \frac{2}{-4}$. | Adapted from CE 2017 Set 1, Q.21 |
| 21 | **$2$** | $x+\frac{\sin2x}{x}$. | Adapted from ME 2017 Set 1, Q.2 |
| 22 | **(C)** $\frac{3}{2}$ | $\frac{2\lambda}{3} = 1$. | Adapted from CE 2010, Q.1 |
| 23 | **(C)** $1$ | Let $h=\frac\pi2-x$: $\frac{\lambda\sin h}{h} \to \lambda$. | CE 2011, Q.27 |
| 24 | **(A)** $\ln 5$ | $\frac{a^x-1}{x} \to \ln a$. | Adapted from CE 2014 Set 2, Q.26 |
| 25 | **$0$** | Squeezed between $-x^2$ and $x^2$. | Adapted from IN 2023, Q.23 |
| 26 | **(D)** oscillatory | It keeps swinging between $-1$ and $1$; no one-sided limit exists. | New |
| 27 | **(B)** $\pi$ | From $-\frac\pi2$ to $\frac\pi2$. | New |
| 28 | **(B)** P is false, Q is true, R is true | Differentiable implies continuous, not the reverse ($\vert x\vert$). | EC 2016 Set 1, Q.3 ✓ |
| 29 | **(D)** The integral does not converge | The integrand is infinite at 0, inside the interval. Each half, $\int_0^1 x^{-2}dx$, diverges. Blind use of $-1/x$ gives $-2$, the trap. | CE 2023 Set 1, Q.11 |
| 30 | **(A)** $(3,-1)$ | $a+b=2$ and $3a+b=8$. | New |
| 31 | **(A)** $3$ and $-2$ | $k^2-k-6=0$. | New |
| 32 | **$2$** | For $x<0$ it is $x^2$; for $0\le x\le1$ it is $1+x$; for $x>1$ it is $(x+1)^2$. It breaks at $0$ ($0\to1$) and at $1$ ($2\to4$). | Adapted from EE 2017 Set 2, Q.26 |
| 33 | **$0$** | A modulus of a continuous function is continuous, and so is a sum. | New |
| 34 | **(B)** $[-2,2]$ | At an end point of the domain only the one-sided limit is needed. | New |
| 35 | **(B)** $(1,2)$ | $f(1)=-3$ and $f(2)=5$ have opposite signs. | New |
| 36 | **(C)** $f(a)\cdot f(b)>0$ | If the signs were opposite, the intermediate value theorem would force a root. | EE 2015 Set 1, Q.12 ✓ |
| 37 | **(D)** may or may not have roots | $x^2-1$ on $[-2,2]$ has two roots, $x^2+1$ has none. The theorem works only one way. | Adapted from EE 2015 Set 1, Q.12 |
| 38 | **(B)** capacitor voltage | $v_C = \frac1C\int i\thinspace dt$. An integral of a bounded function is continuous. (The other one is inductor current.) | New |
| 39 | **$3$** | The voltage can't jump: $a = 3$. | New |
| 40 | **$\frac{1}{2}$** | Conjugate: $\frac{1}{\sqrt{1+x}+1}$. | New |

## Level 3: GATE level

| Q | Answer | Method | Source |
|---|---|---|---|
| 41 | **$-4$** | $\frac{2x^2}{-x^2/2}$. | Adapted from CH 2026, Q.22 |
| 42 | **$\frac{4}{3}$** | Next term: $\frac{(2x)^3}{6}$. | Adapted from ME 2007, Q.27 |
| 43 | **$\frac{1}{3}$** | $\frac{x^3/6}{x^3/2}$. | Adapted from ME 2014 Set 1, Q.2 |
| 44 | **$2$** | $\frac{(2x^2)^2}{2}$. | Adapted from ME 2015 Set 1, Q.14 |
| 45 | **$1$** | Divide by $x$: $\frac{3}{1+2}$. | Adapted from ME 2015 Set 3, Q.26 |
| 46 | **$\frac{1}{2}$** | $\frac{x^2}{2x^2}$. | Adapted from CE 2019 Set 2, Q.3 |
| 47 | **$\frac{1}{2}$** | $1-\left(\frac1{\ln x}-\frac1{x-1}\right) = 1-\frac12$. | Adapted from CE 2021 Set 1, Q.18 |
| 48 | **(D)** $e^{2}$ | $1^\infty$: exponent $\frac2x\cdot x = 2$. | Adapted from CE 2015 Set 2, Q.14 |
| 49 | **(B)** $e^{3}$ | $1^\infty$: exponent $\frac1x\cdot3x = 3$. | Adapted from EC 2014 Set 2, Q.4 |
| 50 | **$2$** | Let $h=\frac\pi2-x$: $\frac{1-\cos h}{h^2} \to \frac12$. | Adapted from CE 2011, Q.27 |
| 51 | **(A)** $a=-5,\ k=-1$ | The numerator must vanish at 2: $a=-5$. Then $(x-2)(x-3)$ leaves $x-3$. | Adapted from ME 2022 Set 1, Q.11 |
| 52 | **(A)** $0$ | For $x<0$: $g=-x>0$, so $f(g)=x^2$, continuous. The breaks are at 0 and 1, outside the open interval. | EE 2017 Set 2, Q.26 ✓ |
| 53 | **(A, B)** | The lines meet at $x=2$ in a V: continuous, lowest point there, but a corner. | CE 2022 Set 1, Q.45 |
| 54 | **(D)** a maximum | The gap at 0 is removable with $f(0)=1$, and $f<1$ on both sides. The accepted answer is the maximum, not the discontinuity. | EE 2010, Q.26 |
| 55 | **(B)** $(-1,1)$ | $-a+b=2$ and $a+b=0$. | New |
| 56 | **(A)** removable | It is 0 at integers and $-1$ everywhere else, so the limit at 2 is $-1$ and only the value is wrong. | New |
| 57 | **$4$** | At integer $n$ the jump is $n$. So it breaks at $-2,-1,1,2$ but not at 0. | New |
| 58 | **$3$** | $x^2$ is an integer at $1,\sqrt2,\sqrt3$. | New |
| 59 | **$2$** | At $\frac\pi2$ the value is 1 but the neighbours are 0. At $\pi$ it drops from 0 to $-1$. At $\frac{3\pi}2$ it stays at $-1$. | New |
| 60 | **$2$** | Where the inside changes sign: 1 and 2. | New |
| 61 | **$3$** | $x=1$ (where $u$ breaks), and $u=1,-2$, i.e. $x=2,\frac12$. Don't forget the inner function. | New |
| 62 | **$3$** | $x=0$ (not defined) and $\ln\vert x\vert =0$ at $x=\pm1$. | New |
| 63 | **(B)** jump | Left limit 1, right limit 0. | New |
| 64 | **(C)** only at $x=\frac12$ | The two rules must agree: $x=1-x$. | New |
| 65 | **$2$** | $f=0$ for $\vert x\vert <1$, $\frac12$ at $\pm1$, and $1$ for $\vert x\vert >1$. | New |
| 66 | **(B)** one real root | $p(0)=2$, $p(1)=-1$: at least one. $p'=4x^2(x-3)<0$: at most one. | EE 2021, Q.26 ✓ |
| 67 | **$1$** | $p(0)=2$, $p(1)=-3$, and $p'=3x^2-6<0$ on $(0,1)$. | Adapted from EE 2021, Q.26 |
| 68 | **$2$** | $f=e^x-3x$: $f(0)=1$, $f(1)=-0.28$, $f(2)=1.39$. Two sign changes, and $f$ is convex, so no more. | New |
| 69 | **(A)** $d$ can be chosen to ensure that $x=0$ is a root for any given set $a,b,c$. | Take $d=0$. (B) $(x-1)^3$. (C) an odd degree always has a real root. (D) a large $c$ of sign opposite to $a$ gives three real roots, so strictly it is false, but it is loosely worded and the **official key accepted A or D**. | EE 2020, Q.1 ✓ |
| 70 | **(C)** cannot have more than two extrema and more than three zero crossings | The derivative is quadratic: at most 2 extrema. The cubic has at most 3 zeros, and at least one. | EE 2009, Q.38 |
| 71 | **(A)** $\beta=5m,\ \alpha=7M$ | The length is 6, so $6m \le I \le 6M$. Any $\beta\le6m$ with $\alpha\ge6M$ works (as $f\ge0$). | EC 2025, Q.51 |
| 72 | **(C)** $\frac{1}{2}$ | $\int_0^2\frac{x^2}{4}dx=\frac23$ too, so $\int_0^2\left(f-\frac x2\right)^2dx=0$. $f$ is continuous, so $f=\frac x2$ everywhere. | CE 2026 Set 1, Q.36 |
| 73 | **(C)** $4$ | The integrand is infinite at 0, but $2\int_0^1x^{-1/2}dx=4$ is finite. An infinite discontinuity doesn't always mean divergence: check the power ($<1$ converges). | Adapted from CE 2023 Set 1, Q.11 |
| 74 | **(D)** no value of $k$ | The limit doesn't exist: $\frac{m}{1+m^2}$ along $y=mx$. | Adapted from CE 2016 Set 2, Q.5 |
| 75 | **$0$** | $\left\vert \frac{x^2}{x^2+y^2}\right\vert \le1$, so $\vert f\vert \le\vert y\vert \to0$. | New |
| 76 | **(A, D)** | (A) otherwise $f=(f+g)-g$ would be continuous. (B) take $g=0$. (C) take $f=\pm1$. (D) squeeze. | New |
| 77 | **(A, B, D)** | Boundedness, extreme value and intermediate value theorems. (C) fails for $\vert x\vert$. | New |
| 78 | **(B)** $2 (\ln 2)^{2}$ | $(4^x-1)(2^x-1)$, so $\ln4\cdot\ln2$. | New |
| 79 | **$8$** | Left: $\frac{16x^2/2}{x^2}=8$. Right: conjugate gives $\sqrt{16+\sqrt x}+4 \to 8$. | New |
| 80 | **(B)** continuous but not differentiable | The integral of a bounded function is always continuous. The slope changes from 0 to 1. | New |

## Level 4: Mixed test

| Q | Answer | Method | Source |
|---|---|---|---|
| 81 | **$9$** | At $1,2,\dots,9$; the end points are not included. | New |
| 82 | **$2$** | $x^2=3x-2$ at 1 and 2. | New |
| 83 | **(A)** $a=\frac23,\ b=e^{2/3}$ | Left: $e^a$. Right: $e^{2/3}$. | New |
| 84 | **(C)** is either continuous or has a removable discontinuity | The limit says nothing about the value: $f(a)$ may be missing or different. | Adapted from ME 2014 Set 3, Q.2 |
| 85 | **$7.5$** | The only continuous solutions are $f(x)=cx$; here $c=3$. | New |
| 86 | **$1$** | Odd degree: opposite signs at $\pm\infty$, so at least one. $x^5+3x+1$ has exactly one. | Adapted from EE 2009, Q.38 |
| 87 | **(B)** $-\pi$ | Let $x=1+h$: $\frac{\sin(\pi+\pi h)}{h}=\frac{-\sin\pi h}{h}$. | New |
| 88 | **$9$** | $\left(\frac{g(x)}{x}\right)^2\to3^2$. | Adapted from CH 2010, Q.30 |
| 89 | **(A, D)** | (A) limit 0. (B) and (C) jump from $-1$ to $1$. (D) limit 0. | New |
| 90 | **$2$** | Let $t=1-x$: $\frac{1-e^{-2t}}{t}$. | Adapted from ME 2020 Set 1, Q.2 |
| 91 | **(A)** $f(c)=c$ for some $c\in[0,1]$ | $h(x)=f(x)-x$ has $h(0)\ge0$ and $h(1)\le0$. The constant $f=\frac12$ kills the others. | New |
| 92 | **(B, C)** | $4\cdot2\le I\le4\cdot7$, i.e. between 8 and 28. | Adapted from EC 2025, Q.51 |
| 93 | **(B)** $a+b$ | $\frac{ax-(-bx)}{x}$. | New |
| 94 | **$4$** | If it changed, it would have to pass through irrational values. So it is constant. | New |
| 95 | **$1$** | Ramps are continuous. Only the step at $t=2$ jumps. | New |
| 96 | **(C)** $-1$ | Let $h=x-\frac\pi2$: $h\cdot(-\cot h)\to-1$. | Adapted from CH 2019, Q.2 |
| 97 | **(C)** infinite | $-\frac{\sin h}{h^3}\to-\infty$. | Adapted from CH 2009, Q.21 |
| 98 | **$0$** | The exponent goes to $-\infty$ from both sides. | New |
| 99 | **$\frac{1}{2}$** | $\int_0^1x^2dx=\frac13$, so $\int(f-x)^2=0$ and $f=x$. | Adapted from CE 2026 Set 1, Q.36 |
| 100 | **(C)** only at $x=1$ | At 1: left $0-0$, value $0$, right $1-1$. At 0 the left limit is $1-0=1$ but the value is 0. At 2: left $1-3=-2$, value 0. | New |
