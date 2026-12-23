# GATE practice problems: Continuity (100 questions)

Easy to hard. Answers with a one-line method are at the end: **try first, then check**.

**Full worked solutions** for all 100 questions are in the last part, `# Full solutions`. Read them only after you have tried the question.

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

---

# Full solutions

Read these only after you have tried the question. Each one names the type first, then says why the method is allowed, then works it out, then checks it.

Four things are used again and again:
- **Continuous at $a$** means: left limit = right limit = value $f(a)$.
- **Small-$x$ replacements**, allowed when the replaced piece is multiplied or divided and its inside goes to 0: $\sin x\approx x$, $\tan x\approx x$, $e^x-1\approx x$, $\ln(1+x)\approx x$, $1-\cos x\approx\frac{x^2}{2}$.
- **When main terms cancel** in a sum or difference, the replacement is not enough. Use a series, a conjugate, or L'Hospital.
- **One limit or two?** If the same formula works on both sides of $a$, one limit is enough. If the rule changes at $a$, find both sides.

## Level 1: Basic

**1.** *Type:* a piecewise function, test the joint. *Method, and why:* the rule changes at $x=2$, so compare left limit, right limit and value. Each piece is a straight line, so you may simply put $x=2$ into it.

1. Left limit (rule $x+3$): $2+3=5$.
2. Right limit (rule $2x+1$): $2(2)+1=5$.
3. Value: the "=" sign is in $x\ge2$, so use $2x+1$: $f(2)=5$.
4. All three are 5.

**Answer: (A) continuous** *Check:* $f(1.99)=4.99$ and $f(2.01)=5.02$. Both are close to 5, so there is no jump. *Common mistake:* seeing two different formulas and assuming a break. Different formulas can still meet.

**2.** *Type:* the definition of continuity. *Method, and why:* this is a concept question, so there is nothing to calculate. Test every option against "left limit = right limit = value".

1. (A) False. The limit is one of the three things that must be equal, so it must exist.
2. (B) False. $\lvert x\rvert$ is continuous at 0 but has a corner there, so it has no derivative.
3. (C) False. The limit must equal $f(a)$, which is a finite number.
4. (D) True. It is exactly the definition.

**Answer: (D) the limit exists and equals the value** *Check:* try $f(x)=x$ at 0. The limit is 0 and the value is 0, so (D) holds, while (C) does not. *Common mistake:* choosing (B). The true direction is the other one: derivable implies continuous.

**3.** *Type:* find the missing value. *Method, and why:* for continuity the value must equal the limit. Putting $x=2$ gives $\frac00$, so factor and cancel. Cancelling is allowed because in a limit $x$ is near 2 but never equal to 2, so $x-2\ne0$.

1. $x^2-4=(x-2)(x+2)$.
2. $\dfrac{(x-2)(x+2)}{x-2}=x+2$ for $x\ne2$.
3. As $x\to2$, $x+2\to4$. So $f(2)$ must be 4.

**Answer: 4** *Check:* at $x=2.01$ the fraction is $\frac{0.0401}{0.01}=4.01$, close to 4. *Common mistake:* answering 0 because the top is 0. The bottom is also 0, so nothing is decided yet.

**4.** *Type:* find the constant at one joint. *Method, and why:* one joint gives one equation: left limit = right limit. Both pieces are polynomials, so put $x=3$ directly.

1. Left side and value (rule $kx+1$): $3k+1$.
2. Right side (rule $x^2-2$): $9-2=7$.
3. Set them equal: $3k+1=7$, so $3k=6$ and $k=2$.

**Answer: 2** *Check:* put it back. $2(3)+1=7$, which matches the right side.

**5.** *Type:* find the broken function. *Method, and why:* go through the options. First remove the functions you know are continuous everywhere, then test what is left.

1. (A) $\lvert x\rvert$: both sides go to 0 and the value is 0. Continuous (a corner is not a break).
2. (B) $\cos x$: continuous everywhere.
3. (C) $x^2$: a polynomial, continuous everywhere.
4. (D) For $x>0$, $\frac{\lvert x\rvert}{x}=\frac{x}{x}=1$. For $x<0$, $\frac{\lvert x\rvert}{x}=\frac{-x}{x}=-1$. The two sides differ, so it is broken.

**Answer: (D) $\frac{\lvert x\rvert}{x}$ with $f(0)=0$** *Check:* $f(-0.01)=-1$, $f(0)=0$, $f(0.01)=1$. Three different numbers. *Common mistake:* choosing (A). A corner stops the derivative, not the continuity.

**6.** *Type:* find the constant. *Method, and why:* the same formula works on both sides of 0, so one limit is enough. The form is $\frac00$ with a sine, so build the standard limit $\frac{\sin u}{u}\to1$.

1. The inside of the sine is $u=3x$. Multiply top and bottom by 3: $\dfrac{\sin3x}{x}=3\cdot\dfrac{\sin3x}{3x}$.
2. As $x\to0$, $3x\to0$ too, so $\dfrac{\sin3x}{3x}\to1$.
3. The limit is $3\cdot1=3$, and $k$ must equal it.

**Answer: 3** *Check:* at $x=0.01$ (radians), $\frac{\sin0.03}{0.01}=2.9996$. *Common mistake:* saying "$\frac{\sin}{x}$ is 1" and answering 1. The bottom must match the inside of the sine.

**7.** *Type:* find the constant. *Method, and why:* same as question 6. Make the bottom match the inside of the sine, which is $\frac x3$ here.

1. $x=3\cdot\dfrac x3$, so $\dfrac{\sin(x/3)}{x}=\dfrac13\cdot\dfrac{\sin(x/3)}{x/3}$.
2. The second factor goes to 1, so the limit is $\frac13$.

**Answer: $\frac{1}{3}$ (0.333)** *Check:* at $x=0.01$ the value is $0.333333$. For size: $\sin(x/3)$ is about one third of $x$, so the answer must be below 1. *Common mistake:* answering 3 by turning the factor upside down.

**8.** *Type:* where is a rational function discontinuous? *Method, and why:* the top and the bottom are polynomials, which never break. A fraction of them can break only where the bottom is 0. So solve bottom $=0$ and ignore the zeros of the top.

1. Bottom: $x^2+3x-4$. Two numbers with product $-4$ and sum $3$: $4$ and $-1$.
2. So $x^2+3x-4=(x+4)(x-1)=0$, which gives $x=-4$ and $x=1$.
3. Both really are breaks, because the function is not defined there.

**Answer: (C) $-4$ and 1** *Check:* put them back in the bottom. $16-12-4=0$ and $1+3-4=0$. *Common mistake:* solving top $=0$, which gives 4 and $-1$, option (A). There the function is just 0, not broken.

**9.** *Type:* count the breaks. *Method, and why:* $\tan x=\dfrac{\sin x}{\cos x}$. The sine and cosine never break, so look only at $\cos x=0$.

1. $\cos x=0$ at $x=\frac\pi2,\frac{3\pi}2,\frac{5\pi}2,\dots$
2. Inside $[0,2\pi]$: $\frac\pi2$ and $\frac{3\pi}2$. The next one, $\frac{5\pi}2$, is bigger than $2\pi$.
3. At each one $\tan x$ goes to $\pm\infty$, so both are infinite breaks.

**Answer: 2** *Check:* $\tan$ repeats every $\pi$ with one break in each period. The interval has length $2\pi$, so expect 2. *Common mistake:* counting $0,\pi,2\pi$. Those are zeros of $\tan x$.

**10.** *Type:* count the breaks of $[x]$. *Method, and why:* $[x]$ stays constant between whole numbers and steps up at each whole number. So count the integers strictly inside the interval.

1. The integers inside $(0.5,3.5)$ are 1, 2, 3.
2. Test one of them: just left of 1, $[x]=0$. At 1, $[x]=1$. So it does jump. The same happens at 2 and 3.

**Answer: 3** *Check:* the values taken are 0, 1, 2, 3. Four flat pieces have three steps between them.

**11.** *Type:* name the kind of break. *Method, and why:* the kind depends on the limit. So find the limit first. It is $\frac00$, so factor and cancel ($x\ne1$ in a limit, so cancelling is allowed).

1. $\dfrac{x^2-1}{x-1}=\dfrac{(x-1)(x+1)}{x-1}=x+1$ for $x\ne1$.
2. As $x\to1$, this goes to 2. The limit exists and is finite.
3. $f(1)$ itself is missing, because the original bottom is 0. Limit present, value missing: a removable break.

**Answer: (A) removable** *Check:* $f(0.99)=1.99$ and $f(1.01)=2.01$. Same number from both sides, so it is not a jump and not infinite. *Common mistake:* choosing (C) because the bottom is 0. Bottom 0 means infinite only when the top does not also go to 0.

**12.** *Type:* name the kind of break. *Method, and why:* look at what $f$ does near 0. The top is 1, not 0, so nothing cancels.

1. $x^2$ is positive on both sides of 0 and becomes very small.
2. So $\frac{1}{x^2}$ grows without any limit: $+\infty$ from both sides.
3. No finite value of $f(0)$ can repair this.

**Answer: (C) infinite** *Check:* at $x=\pm0.01$, $f=10000$. *Common mistake:* choosing (A) because both sides "agree". Both go to $+\infty$, but infinity is not a number, so the limit is not a finite value.

**13.** *Type:* size of a jump. *Method, and why:* the jump is right limit minus left limit. The modulus changes its rule at 0, so do the two sides separately.

1. Right, $x>0$: $\lvert x\rvert=x$, so $f=\frac xx=1$.
2. Left, $x<0$: $\lvert x\rvert=-x$, so $f=\frac{-x}{x}=-1$.
3. Jump $=1-(-1)=2$.

**Answer: 2** *Check:* on a sketch the graph is a flat line at $-1$, then a flat line at $1$. The gap is 2. *Common mistake:* computing $1-1=0$ by losing the minus sign.

**14.** *Type:* find the constant. *Method, and why:* $\frac00$ with $1-\cos$. The whole top is one piece, so the replacement $1-\cos u\approx\frac{u^2}{2}$ is allowed. It is shorter than L'Hospital, which would be needed twice.

1. The inside is $u=2x$, so $1-\cos2x\approx\dfrac{(2x)^2}{2}=\dfrac{4x^2}{2}=2x^2$.
2. $\dfrac{2x^2}{x^2}=2$, so $k=2$.

**Answer: 2** *Check:* another way, $1-\cos2x=2\sin^2x$, so $f=2\left(\frac{\sin x}{x}\right)^2\to2$. At $x=0.01$, $f=1.9999$. *Common mistake:* forgetting to square the 2 in $(2x)^2$, which gives 1.

**15.** *Type:* find the breaks and name each kind. *Method, and why:* factor both parts. A factor that cancels leaves a hole. A factor that stays in the bottom makes the function infinite.

1. Top: $x^2-5x+6=(x-2)(x-3)$. Bottom: $x^2-9=(x-3)(x+3)$.
2. The bottom is 0 at $3$ and $-3$, so these are the only breaks.
3. At 3: the factor $x-3$ cancels, leaving $\dfrac{x-2}{x+3}\to\dfrac16$. A finite limit, so removable.
4. At $-3$: the bottom $x+3\to0$ but the top $x-2\to-5$, not 0. So $f\to\pm\infty$: infinite.

**Answer: (B) removable at $3$, infinite at $-3$** *Check:* $f(3.01)=0.168$, near $\frac16$. $f(-3.01)=501$, very large. *Common mistake:* choosing (D) because the bottom is 0 at both. Always look at the top too.

## Level 2: Easy to medium

**16.** *Type:* find the constant. *Method, and why:* $\frac00$ with $e^u-1$ and a sine. Both are single factors (one on top, one below), so the small-$x$ replacements are allowed.

1. $e^{3x}-1\approx3x$ and $\sin2x\approx2x$.
2. $\dfrac{3x}{2x}=\dfrac32$, so $k=1.5$.

**Answer: 1.5** *Check:* at $x=0.001$, $f=1.5023$. L'Hospital also gives $\dfrac{3e^{3x}}{2\cos2x}\to\dfrac32$. *Common mistake:* saying "both parts go to 0, so the ratio is 1".

**17.** *Type:* find the constant. *Method, and why:* $\frac00$ with $\ln(1+u)$ over $e^v-1$. Both are single factors, so replace each one.

1. $\ln(1+6x)\approx6x$ and $e^{2x}-1\approx2x$.
2. $\dfrac{6x}{2x}=3$.

**Answer: 3** *Check:* at $x=0.001$, $f=2.988$. At $x=-0.001$, $f=3.012$. The two sides close in on 3.

**18.** *Type:* find the constant. *Method, and why:* $\frac00$, and the bottom is the standard form $e^u-1$ with $u=2x$.

1. $e^{2x}-1\approx2x$.
2. $\dfrac{4x}{2x}=2$.

**Answer: 2** *Check:* at $x=0.01$, $f=\frac{0.04}{0.020201}=1.980$, near 2. *Common mistake:* answering 4 by using $e^{2x}-1\approx x$. The inside of the power is $2x$.

**19.** *Type:* find the constant, away from 0. *Method, and why:* $\frac00$ at $x=27$. The pattern $\dfrac{g(x)-g(a)}{x-a}$ is the definition of the derivative $g'(a)$. Here $g(x)=x^{1/3}$ and $g(27)=3$. This is shorter than factoring a difference of cubes.

1. $g'(x)=\frac13x^{-2/3}$.
2. $27^{2/3}=(27^{1/3})^2=3^2=9$, so $27^{-2/3}=\frac19$.
3. $g'(27)=\frac13\cdot\frac19=\frac1{27}$.

**Answer: $\frac{1}{27}$ (0.037)** *Check:* by factoring, let $t=x^{1/3}$. Then $\dfrac{t-3}{t^3-27}=\dfrac{1}{t^2+3t+9}\to\dfrac{1}{9+9+9}=\dfrac1{27}$. *Common mistake:* using $27^{2/3}=18$ (two thirds of 27). The power means cube root, then square.

**20.** *Type:* find the constant. *Method, and why:* $\frac00$. Factor the bottom first, so you can see which part goes to 0 and which part is just a number.

1. $x^2-4x=x(x-4)$.
2. $\tan2x\approx2x$, a single factor on top, so it is allowed.
3. $\dfrac{2x}{x(x-4)}=\dfrac{2}{x-4}$. The $x$ cancels because $x\ne0$ in the limit.
4. As $x\to0$: $\dfrac{2}{-4}=-\dfrac12$.

**Answer: $-0.5$** *Check:* at $x=0.01$, $f=-0.5013$. The sign makes sense: for small positive $x$ the top is positive and $x^2-4x$ is negative. *Common mistake:* losing the minus sign, or keeping $x^2$ and dropping $4x$. Near 0 the lower power is the bigger one, so $-4x$ matters most.

**21.** *Type:* find the constant. *Method, and why:* there is a sum on top and one single term below. So split the fraction into two and take each limit. Splitting is allowed because both limits exist.

1. $\dfrac{x^2+\sin2x}{x}=\dfrac{x^2}{x}+\dfrac{\sin2x}{x}=x+\dfrac{\sin2x}{x}$.
2. $x\to0$ and $\dfrac{\sin2x}{x}\to2$.
3. The sum is $0+2=2$.

**Answer: 2** *Check:* at $x=0.01$, $f=2.0099$. *Common mistake:* replacing the whole top by $x^2$ or by $2x$ without looking. Near 0 the lower power is the bigger one, so $2x$ decides and $x^2$ dies.

**22.** *Type:* find an unknown inside the function. *Method, and why:* the value $f(0)=1$ is given, so set the limit equal to 1 and solve for $\lambda$.

1. $\sin\frac{2x}3\approx\frac{2x}3$.
2. The limit is $\lambda\cdot\dfrac{2x/3}{x}=\dfrac{2\lambda}{3}$.
3. $\dfrac{2\lambda}3=1$ gives $\lambda=\dfrac32$.

**Answer: (C) $\frac{3}{2}$** *Check:* put it back. $\frac32\cdot\frac23=1$, which is the value given. *Common mistake:* stopping at the limit $\frac23$ and choosing (A). The question asks for $\lambda$, not the limit.

**23.** *Type:* find an unknown, at a point other than 0. *Method, and why:* $\frac00$ at $\frac\pi2$. The standard limits work only when the variable goes to 0, so shift: let $h=\frac\pi2-x$. Then $h\to0$.

1. $x=\frac\pi2-h$, so $\cos x=\cos\left(\frac\pi2-h\right)=\sin h$.
2. The bottom is $\frac\pi2-x=h$.
3. $f=\dfrac{\lambda\sin h}{h}\to\lambda$.
4. This must equal $f(\frac\pi2)=1$, so $\lambda=1$.

**Answer: (C) $1$** *Check:* with $\lambda=1$ and $x=\frac\pi2-0.01$, $f=\frac{\sin0.01}{0.01}=0.99998$. *Common mistake:* putting $\cos\frac\pi2=0$ on top and deciding that no $\lambda$ matters, or that $\lambda=0$. Look at the bottom too: it is $\frac00$.

**24.** *Type:* find the constant. *Method, and why:* $\frac00$ with $a^x-1$. Turn $5^x$ into a power of $e$, because we know the limit for $e^u-1$.

1. $5=e^{\ln5}$, so $5^x=e^{x\ln5}$.
2. $e^{x\ln5}-1\approx x\ln5$, because $x\ln5\to0$.
3. $\dfrac{x\ln5}{x}=\ln5$.

**Answer: (A) $\ln 5$** *Check:* $\ln5=1.609$, and at $x=0.01$ the function is $1.622$. This also removes the options: 5, 1 and $\frac1{\ln5}=0.621$ are all far away. *Common mistake:* choosing (C) by using $e^x-1\approx x$ for a base that is not $e$.

**25.** *Type:* find the constant, with an oscillating part. *Method, and why:* $\sin\frac1x$ has no limit at 0, so the product rule for limits cannot be used. But $\sin\frac1x$ always stays between $-1$ and $1$, so the squeeze theorem works.

1. $-1\le\sin\frac1x\le1$ for every $x\ne0$.
2. Multiply by $x^2$. It is positive, so the signs do not turn: $-x^2\le x^2\sin\frac1x\le x^2$.
3. Both ends go to 0, so the middle goes to 0 and $k=0$.

**Answer: 0** *Check:* at $x=0.01$ the size can be at most $0.0001$, and the actual value is $-0.00005$. *Common mistake:* writing $\sin\frac1x\approx\frac1x$. That replacement needs the inside to go to 0, but here $\frac1x\to\infty$.

**26.** *Type:* name the kind of break. *Method, and why:* watch the inside. As $x\to0$, $\frac1x$ grows without limit, so the sine goes through complete waves again and again. To prove there is no limit, find two paths with different values.

1. Take $x=\dfrac{1}{2n\pi+\pi/2}$, which goes to 0 as $n$ grows. Then $\sin\frac1x=1$ every time.
2. Take $x=\dfrac{1}{2n\pi-\pi/2}$, which also goes to 0. Then $\sin\frac1x=-1$ every time.
3. So the function never settles, even on one side.
4. Removable and jump both need one-sided limits, so they are out. Infinite is out because the values stay between $-1$ and $1$.

**Answer: (D) oscillatory** *Check:* compare with question 25. There the factor $x^2$ pressed the waves down to 0. Here nothing does. *Common mistake:* choosing (B). A jump needs both one-sided limits to exist.

**27.** *Type:* size of a jump. *Method, and why:* $\frac1x$ goes to $+\infty$ on one side of 0 and $-\infty$ on the other, so do the two sides separately.

1. Right, $x\to0^+$: $\frac1x\to+\infty$, and $\tan^{-1}$ of a huge positive number goes to $\frac\pi2$.
2. Left, $x\to0^-$: $\frac1x\to-\infty$, so $\tan^{-1}\frac1x\to-\frac\pi2$.
3. Jump $=\frac\pi2-\left(-\frac\pi2\right)=\pi$.

**Answer: (B) $\pi$** *Check:* at $x=\pm0.001$ the values are $\pm1.5698$. The difference is $3.1396$, near $\pi$. *Common mistake:* finding only the right side and choosing (A) $\frac\pi2$.

**28.** *Type:* continuity against differentiability. *Method, and why:* judge each statement alone. One counter-example is enough to make a statement false. A "may" statement needs only one example to be true.

1. P is false. $f(x)=\lvert x\rvert$ is continuous at 0, but the slope is $-1$ on the left and $1$ on the right, so there is no derivative.
2. Q is true. The same example shows that it can happen.
3. R is true. For $x\ne x_0$, write $f(x)-f(x_0)=\dfrac{f(x)-f(x_0)}{x-x_0}\cdot(x-x_0)$. This goes to $f'(x_0)\cdot0=0$, so $f(x)\to f(x_0)$.

**Answer: (B) P false, Q true, R true** *Check:* P and Q say opposite things, so exactly one is true. That does not remove an option by itself, but R being true removes (A) and (C), and P false removes (D).

**29.** *Type:* an integral with an infinite break inside the interval. *Method, and why:* before you put in limits, ask whether the function is continuous on $[-1,1]$. It is not: $\frac1{x^2}\to\infty$ at 0. So the usual formula is not allowed. Split the integral at 0 and stop at a small distance $\varepsilon$.

1. Right half: $\displaystyle\int_\varepsilon^1\frac{dx}{x^2}=\left[-\frac1x\right]_\varepsilon^1=-1+\frac1\varepsilon$.
2. As $\varepsilon\to0^+$, $\frac1\varepsilon\to\infty$. So this half has no finite value.
3. For the whole integral to converge, both halves must converge. One already fails, so stop here.

**Answer: (D) the integral does not converge** *Check:* kill the other options. The function is more than 1 everywhere inside the interval of length 2, so the area must be more than 2. This removes 0, 2 and $-2$. *Common mistake:* writing $\left[-\frac1x\right]_{-1}^1=-1-1=-2$, option (C). A negative area for a positive function is a sure sign that something is wrong.

**30.** *Type:* two joints, two unknowns. *Method, and why:* each joint gives one equation. All pieces are straight lines, so put the joint value directly.

1. At $x=1$: left is $1+1=2$, right is $a+b$. So $a+b=2$.
2. At $x=3$: left is $3a+b$, right is $3+5=8$. So $3a+b=8$.
3. Subtract the first from the second: $2a=6$, so $a=3$.
4. $b=2-a=2-3=-1$.

**Answer: (A) $(3,-1)$** *Check:* the middle rule is $3x-1$. At 1 it gives 2 and at 3 it gives 8. Both joints match. *Common mistake:* testing options at one joint only. $(2,0)$ and $(-1,3)$ also satisfy $a+b=2$, but they fail at $x=3$.

**31.** *Type:* find the constant, with an equation of degree 2. *Method, and why:* one joint at $x=1$, so set the left value equal to the right limit. Keep every root of the equation, unless the question rules one out.

1. Left limit and value: $k^2\cdot1=k^2$.
2. Right limit: $k\cdot1+6=k+6$.
3. $k^2=k+6$, so $k^2-k-6=0$.
4. Two numbers with product $-6$ and sum $-1$: $-3$ and $2$. So $(k-3)(k+2)=0$.
5. $k=3$ or $k=-2$.

**Answer: (A) $3$ and $-2$** *Check:* $k=3$: $9=9$. $k=-2$: $4=4$. *Common mistake:* a sign slip in factoring gives $-3$ and $2$, option (B). Testing $k=2$: $4\ne8$, so it is out.

**32.** *Type:* a function inside a function, count the breaks. *Method, and why:* first find the value of $g$, because its sign decides which rule of $f$ is used. Then test every place where a rule changes. The places to suspect are the joint of $g$ ($x=1$) and where $g(x)=0$ (the joint of $f$).

1. For $x<0$: $g=-x$ is positive, so use $u^2$: $f(g)=(-x)^2=x^2$.
2. For $0\le x\le1$: $g=-x$ is zero or negative, so use $1-u$: $f(g)=1-(-x)=1+x$.
3. For $x>1$: $g=x+1$ is positive, so $f(g)=(x+1)^2$.
4. At $x=0$: left limit $0^2=0$, right limit and value $1+0=1$. They differ: a break.
5. At $x=1$: left limit and value $1+1=2$, right limit $(1+1)^2=4$. They differ: a break.
6. Inside each piece there is a polynomial, so there are no other breaks.

**Answer: 2** *Check:* near 0, $f(g(-0.01))=0.0001$ and $f(g(0.01))=1.01$. Near 1, $f(g(0.99))=1.99$ and $f(g(1.01))=4.04$. Two clear jumps. *Common mistake:* testing only $x=1$, the joint you can see, and answering 1. The joint of the outer function hides at $g(x)=0$.

**33.** *Type:* count the breaks of a sum of moduli. *Method, and why:* use the rules for building continuous functions, so no calculation is needed. $x-1$ is continuous, the modulus of a continuous function is continuous, and a sum of continuous functions is continuous.

1. $\lvert x-1\rvert$ is continuous everywhere. So is $\lvert x-2\rvert$.
2. Their sum is continuous everywhere, so there are 0 breaks.

**Answer: 0** *Check:* at $x=1$: for $x<1$ the sum is $(1-x)+(2-x)=3-2x\to1$. For $1<x<2$ it is $(x-1)+(2-x)=1$. They meet. *Common mistake:* answering 2 by counting the corners at 1 and 2. Those are points where it is not differentiable.

**34.** *Type:* domain and continuity. *Method, and why:* a square root is continuous wherever it is defined. So find the domain, then think about the end points. At an end point only the side inside the domain exists, so only a one-sided limit is needed.

1. We need $4-x^2\ge0$, so $x^2\le4$, so $-2\le x\le2$.
2. Inside $(-2,2)$ the function is continuous.
3. At $x=2$, only the left side exists: $\sqrt{4-x^2}\to0=f(2)$. Continuous there.
4. At $x=-2$, the same from the right. So both end points are included.

**Answer: (B) $[-2,2]$** *Check:* the graph is the upper half of a circle of radius 2. You can draw it from end to end without lifting the pen. *Common mistake:* choosing (A) by leaving out the ends. At an end of the domain the one-sided limit is all you need.

**35.** *Type:* locate a root. *Method, and why:* use the intermediate value theorem (IVT). It is allowed because a polynomial is continuous everywhere. Look for two neighbouring points with opposite signs. This is much quicker than solving a cubic.

1. Let $f(x)=x^3+x-5$.
2. $f(-1)=-7$, $f(0)=-5$, $f(1)=-3$, $f(2)=8+2-5=5$, $f(3)=25$.
3. The sign changes only between 1 and 2, so a root must lie there.

**Answer: (B) $(1,2)$** *Check:* $f'(x)=3x^2+1>0$, so $f$ always rises and has only one root. So no other interval can contain one. The root is about $1.516$.

**36.** *Type:* the IVT read backwards. *Method, and why:* the IVT says: continuous with opposite signs at the ends means there is a root. So if there is no root, the signs cannot be opposite. Turning a true "if A then B" into "if not B then not A" is always allowed.

1. (A) $f(a)f(b)=0$ would mean $f(a)=0$ or $f(b)=0$. Then an end point is a root, and there are none. False.
2. (B) $f(a)f(b)<0$ means opposite signs. The IVT would then force a root. False.
3. (C) Neither end is 0 and the signs are not opposite, so they are the same and the product is positive. True.
4. (D) $\frac{f(a)}{f(b)}\le0$ again means opposite signs or $f(a)=0$. False.

**Answer: (C) $f(a)\cdot f(b)>0$** *Check:* take $f(x)=x^2+1$ on $[0,1]$. It has no root, and $f(0)f(1)=1\cdot2=2>0$.

**37.** *Type:* what the IVT does not say. *Method, and why:* the IVT speaks only about opposite signs. For equal signs it says nothing. So look for examples that break each definite statement.

1. Take $[-2,2]$ and $f=x^2-1$. The ends give $3$ and $3$, product positive. The roots are $\pm1$: two of them. So (A), (B) and (C) are not always true.
2. Take $[-2,2]$ and $f=x^2+1$. The ends give $5$ and $5$, product positive. There is no root.
3. Both situations are possible, so only (D) is safe.

**Answer: (D) may or may not have roots** *Check:* sketch a curve that starts and ends above the axis. It can stay above, or dip below and come back. *Common mistake:* choosing (A) by reading question 36 in reverse. "No root means same signs" is true. "Same signs means no root" is not.

**38.** *Type:* continuity in circuits. *Method, and why:* a quantity that is the integral of a bounded function cannot jump, because the area collected in zero time is zero. So look for the quantity that is an integral.

1. (B) $v_C(t)=v_C(0)+\frac1C\int_0^ti\thinspace dt$. With no impulse, $i$ is bounded, so $v_C$ cannot jump. This is the answer.
2. (A) Capacitor current $i=C\frac{dv}{dt}$ is a slope. A slope can change suddenly: when a switch closes in an RC circuit, $i$ goes from 0 to $\frac VR$ at once.
3. (C) Inductor voltage $v=L\frac{di}{dt}$ is also a slope, so it can jump.
4. (D) Resistor current follows its voltage, $i=\frac vR$. If that voltage jumps, the current jumps.

**Answer: (B) capacitor voltage** *Check:* use energy. $\frac12Cv^2$ cannot change suddenly with finite power, so $v$ cannot jump. *Common mistake:* mixing up the pair. The two that cannot jump are capacitor **voltage** and inductor **current**.

**39.** *Type:* find the constant, from a physical rule. *Method, and why:* a capacitor voltage cannot jump (question 38), so $v$ must be continuous at the joint $t=3$. Set left limit equal to value.

1. Left limit (rule $t$): $3$.
2. Value at $t=3$ (rule $a\thinspace e^{-(t-3)}$): $a\thinspace e^0=a$.
3. So $a=3$.

**Answer: 3** *Check:* the voltage rises to 3 V, then decays starting from 3 V. The two parts join. *Common mistake:* using $e^{-3}$ instead of $e^0$. The power is $-(t-3)$, which is 0 at $t=3$.

**40.** *Type:* find the missing value. *Method, and why:* $\frac00$ with a root and a minus. Multiply by the conjugate to remove the root. This is allowed because we multiply by 1.

1. $\dfrac{\sqrt{1+x}-1}{x}\cdot\dfrac{\sqrt{1+x}+1}{\sqrt{1+x}+1}=\dfrac{(1+x)-1}{x(\sqrt{1+x}+1)}$.
2. The top is $x$. Cancel it with the $x$ below: $\dfrac{1}{\sqrt{1+x}+1}$.
3. As $x\to0$: $\dfrac{1}{1+1}=\dfrac12$.

**Answer: 0.5** *Check:* at $x=0.01$, $f=0.4988$. Also, this is the derivative of $\sqrt x$ at 1, which is $\frac{1}{2\sqrt1}=\frac12$.

## Level 3: GATE level

**41.** *Type:* find the constant, $\frac00$ where the first terms cancel. *Method, and why:* do not replace $e^{2x}-1$ by $2x$ here. The top would become $2x-2x=0$, which only says that we need one more term. So use the series up to $x^2$.

1. $e^u=1+u+\frac{u^2}2+\dots$ with $u=2x$: $e^{2x}=1+2x+2x^2+\dots$
2. Top: $e^{2x}-2x-1=2x^2+\dots$
3. Bottom: $\cos x-1\approx-\dfrac{x^2}2$. Note the minus sign.
4. Ratio: $\dfrac{2x^2}{-x^2/2}=2\cdot(-2)=-4$.

**Answer: $-4$** *Check:* L'Hospital twice: $\dfrac{2e^{2x}-2}{-\sin x}$, still $\frac00$, then $\dfrac{4e^{2x}}{-\cos x}\to-4$. At $x=0.001$, $f=-4.003$. *Common mistake:* answering $4$ by using $1-\cos x$ instead of $\cos x-1$.

**42.** *Type:* find the constant, series remainder. *Method, and why:* the bracket $1+2x+2x^2$ is exactly the start of the series of $e^{2x}$. So the top is the next term, and the bottom $x^3$ matches it. L'Hospital would need three rounds.

1. $e^{2x}=1+2x+\dfrac{(2x)^2}{2!}+\dfrac{(2x)^3}{3!}+\dots$
2. $\dfrac{(2x)^2}{2}=2x^2$ and $\dfrac{(2x)^3}{6}=\dfrac{8x^3}6=\dfrac{4x^3}3$.
3. Subtract the bracket. Only $\dfrac{4x^3}{3}+\dots$ is left, and all further terms have $x^4$ or higher.
4. Divide by $x^3$: $\dfrac43$. The further terms still contain $x$, so they go to 0.

**Answer: $\frac{4}{3}$ (1.333)** *Check:* at $x=0.1$: $e^{0.2}=1.221403$, bracket $=1.22$, difference $0.001403$, divided by $0.001$ gives $1.403$. At $x=0.01$ it is $1.340$, moving to $1.333$. *Common mistake:* writing $\frac{x^3}{6}$ and forgetting the cube of 2, which gives $\frac16$.

**43.** *Type:* find the constant, $\frac00$ with a cancelling difference. *Method, and why:* $x-\sin x$ needs the series, because $\sin x\approx x$ would give 0. The factor $1-\cos x$ in the bottom is multiplied, so it may be replaced.

1. $\sin x=x-\dfrac{x^3}{6}+\dots$, so $x-\sin x\approx\dfrac{x^3}6$.
2. Bottom: $x(1-\cos x)\approx x\cdot\dfrac{x^2}2=\dfrac{x^3}2$.
3. Ratio: $\dfrac{x^3/6}{x^3/2}=\dfrac26=\dfrac13$.

**Answer: $\frac{1}{3}$ (0.333)** *Check:* both parts have the power $x^3$, so a finite non-zero answer is expected. At $x=0.01$, $f=0.333334$. *Common mistake:* replacing $\sin x$ by $x$ inside the difference, which gives 0.

**44.** *Type:* find the constant. *Method, and why:* $1-\cos u$ with $u=2x^2$, which goes to 0. The whole top is one piece, so the replacement $\frac{u^2}{2}$ is allowed.

1. $1-\cos(2x^2)\approx\dfrac{(2x^2)^2}2$.
2. $(2x^2)^2=4x^4$, so the top is about $2x^4$.
3. $\dfrac{2x^4}{x^4}=2$.

**Answer: 2** *Check:* $1-\cos(2x^2)=2\sin^2(x^2)$, so $f=2\left(\dfrac{\sin x^2}{x^2}\right)^2\to2$. Same answer. *Common mistake:* $(2x^2)^2$ is $4x^4$, not $2x^4$. With $2x^4$ you would get 1.

**45.** *Type:* find the constant, a sum in the bottom. *Method, and why:* divide top and bottom by $x$, so each part becomes a standard limit. This is safer than replacing inside a sum, because you can see that nothing cancels.

1. $\dfrac{\sin3x}{x+2\sin x}=\dfrac{\frac{\sin3x}{x}}{1+2\frac{\sin x}{x}}$.
2. Top $\to3$. Bottom $\to1+2\cdot1=3$, which is not 0, so dividing the limits is allowed.
3. $\dfrac33=1$.

**Answer: 1** *Check:* L'Hospital: $\dfrac{3\cos3x}{1+2\cos x}\to\dfrac33=1$. At $x=0.01$, $f=0.99986$. *Common mistake:* cancelling only the $x$ and getting $\frac{3}{2}$ or $3$. Every term in the bottom must be divided by $x$.

**46.** *Type:* find the constant. *Method, and why:* $\frac00$ with only products on top and one $1-\cos$ piece below, so replace each piece.

1. Top: $x\sin x\approx x\cdot x=x^2$.
2. Bottom: $1-\cos2x\approx\dfrac{(2x)^2}{2}=2x^2$.
3. $\dfrac{x^2}{2x^2}=\dfrac12$.

**Answer: 0.5** *Check:* use $1-\cos2x=2\sin^2x$. Then $f=\dfrac{x\sin x}{2\sin^2x}=\dfrac{x}{2\sin x}\to\dfrac12$. *Common mistake:* using $\frac{x^2}2$ for the bottom, which gives 2. The inside is $2x$.

**47.** *Type:* find the constant, form $\infty-\infty$ at $x=1$. *Method, and why:* both terms blow up at 1, so you cannot subtract them directly. First shift to 0 with $x=1+h$, then join into one fraction. That turns it into $\frac00$.

1. $\dfrac{x}{x-1}=\dfrac{1+h}{h}$ and $\dfrac1{\ln x}=\dfrac1{\ln(1+h)}$.
2. Join: $\dfrac{(1+h)\ln(1+h)-h}{h\ln(1+h)}$.
3. Series: $\ln(1+h)=h-\frac{h^2}2+\dots$ The first terms on top will cancel, so keep the $h^2$ terms.
4. $(1+h)\left(h-\frac{h^2}2\right)=h-\frac{h^2}2+h^2+\dots=h+\frac{h^2}2+\dots$
5. Top: $h+\frac{h^2}2-h=\frac{h^2}2$. Bottom: $h\cdot h=h^2$.
6. Ratio: $\dfrac12$.

**Answer: 0.5** *Check:* at $x=1.01$, $f=0.5008$. At $x=0.99$, $f=0.4992$. *Common mistake:* saying $\infty-\infty=0$. The two infinities grow at slightly different speeds, and the difference that is left is $\frac12$.

**48.** *Type:* find the constant, form $1^\infty$. *Method, and why:* the base goes to 1 and the power goes to infinity. So the answer is not simply 1. Take $\ln$ to bring the power down, because then it becomes an ordinary limit.

1. $\ln f=\dfrac2x\ln(1+x)$.
2. $\ln(1+x)\approx x$, so $\ln f\to\dfrac2x\cdot x=2$.
3. Undo the $\ln$: $f\to e^2$. This is allowed because $e^u$ is continuous.

**Answer: (D) $e^{2}$** *Check:* $e^2=7.389$, and at $x=0.001$, $f=7.382$. *Common mistake:* choosing (A), "1 to any power is 1". The base is only near 1. Choosing (B) means you forgot to undo the $\ln$.

**49.** *Type:* find the constant, form $1^\infty$. *Method, and why:* use the shortcut for this form: if the base is $1+u$ with $u\to0$ and the power is $p$, the limit is $e^{\lim u\cdot p}$. It is the $\ln$ method of question 48, already done.

1. $u=3x\to0$ and $p=\dfrac1x\to\infty$ in size. So it is really $1^\infty$ and the shortcut is allowed.
2. $u\cdot p=3x\cdot\dfrac1x=3$.
3. The limit is $e^3$.

**Answer: (B) $e^{3}$** *Check:* $e^3=20.09$. At $x=0.001$, $f=1.003^{1000}=20.00$. *Common mistake:* choosing (A) $e^{1/3}$ by dividing where you should multiply, or (C) $3$ by forgetting the $e$.

**50.** *Type:* find an unknown at $\frac\pi2$. *Method, and why:* the form is $\frac00$ away from 0, so shift with $h=\frac\pi2-x$. Then the standard limits can be used.

1. $\sin x=\sin\left(\frac\pi2-h\right)=\cos h$.
2. $f=\dfrac{\lambda(1-\cos h)}{h^2}$.
3. $1-\cos h\approx\dfrac{h^2}2$, so the limit is $\dfrac\lambda2$.
4. It must equal $f(\frac\pi2)=1$: $\dfrac\lambda2=1$, so $\lambda=2$.

**Answer: 2** *Check:* with $\lambda=2$ and $x=\frac\pi2+0.01$, $f=0.99999$. *Common mistake:* answering $\frac12$, which is the limit without $\lambda$, not $\lambda$ itself.

**51.** *Type:* two unknowns from one continuity condition. *Method, and why:* the bottom goes to 0 at $x=2$. If the top did not go to 0 as well, $f$ would go to infinity and no $k$ could help. So the top must be 0 at 2. That gives $a$, and then the limit gives $k$.

1. Top at $x=2$: $4+2a+6=0$, so $2a=-10$ and $a=-5$.
2. Top becomes $x^2-5x+6=(x-2)(x-3)$.
3. Cancel: $\dfrac{(x-2)(x-3)}{x-2}=x-3$ for $x\ne2$.
4. As $x\to2$: $2-3=-1$. So $k=-1$.

**Answer: (A) $a=-5,\ k=-1$** *Check:* at $x=2.01$: top is $4.0401-10.05+6=-0.0099$, bottom $0.01$, ratio $-0.99$. Near $-1$. *Common mistake:* a sign slip, $3-2=1$, gives (B).

**52.** *Type:* a function inside a function, on a given interval. *Method, and why:* read the interval first. Only $x<0$ matters, so most of the rules are not needed. Find the sign of the inner value, then choose the rule of $f$.

1. For $x<0$ we have $x\le1$, so $g(x)=-x$.
2. $x$ is negative, so $-x$ is positive: $g(x)>0$.
3. A positive input to $f$ uses the rule $u^2$: $f(g(x))=(-x)^2=x^2$.
4. $x^2$ is a polynomial, so it has no breaks in $(-\infty,0)$.

**Answer: (A) $0$** *Check:* at $x=-1$: $g=1$, $f(1)=1=(-1)^2$. At $x=-2$: $g=2$, $f(2)=4=(-2)^2$. *Common mistake:* counting breaks on the whole line. They are at 0 and 1 (question 32), which gives 2, option (C). But the open interval $(-\infty,0)$ does not contain them.

**53.** *Type:* maximum of two lines, more than one correct option. *Method, and why:* find where the lines cross, then write the function as two pieces. After that each option is a simple test.

1. $3-x=x-1$ gives $2x=4$, so $x=2$. Both are 1 there.
2. For $x<2$, for example $x=0$: $3$ against $-1$, so $f=3-x$. For $x>2$, for example $x=4$: $-1$ against $3$, so $f=x-1$.
3. (A) True. At 2 the left limit is 1, the right limit is 1 and the value is 1. Straight lines are continuous everywhere else.
4. (B) True. The function falls until $x=2$ (slope $-1$), then rises (slope $1$). So 2 is a minimum.
5. (C) False, for the same reason: values near 2 are bigger than 1.
6. (D) False. At 2 the left slope is $-1$ and the right slope is $1$. They differ, so there is a corner.

**Answer: (A, B)** *Check:* $f(1.9)=1.1$, $f(2)=1$, $f(2.1)=1.1$. A V shape, also written as $f=1+\lvert x-2\rvert$. *Common mistake:* the word "max" makes (C) look right. Taking the larger of two lines gives a V, whose lowest point is at the crossing.

**54.** *Type:* removable break and behaviour near a point. *Method, and why:* find the limit at 0 first. Then compare the function on both sides with that value, because a maximum means "larger than everything nearby".

1. $\dfrac{\sin t}t\to1$ as $t\to0$. With $f(0)=1$ the function is continuous, so (B) is out.
2. Series: $\dfrac{\sin t}t=1-\dfrac{t^2}6+\dots$
3. For small $t\ne0$ this is a little less than 1, on both sides, because $t^2$ is positive on both sides.
4. So $f(0)=1$ is larger than all nearby values: a maximum. This removes (A).
5. (C) A point of inflection needs the bending to change sign. Here $f''(0)=-\frac13$, negative, so the curve bends down on both sides.

**Answer: (D) a maximum** *Check:* $f(\pm0.1)=0.99833$, less than 1 on both sides. *Common mistake:* choosing (B), because the formula gives $\frac00$. This is a removable hole and the question tells you to fill it with 1.

**55.** *Type:* two joints, two unknowns. *Method, and why:* write one equation at each joint. All the pieces are sines and cosines, so put the joint value directly.

1. At $x=-\frac\pi2$: $\sin\left(-\frac\pi2\right)=-1$. Left value: $-2(-1)=2$. Right limit: $a(-1)+b=-a+b$. So $-a+b=2$.
2. At $x=\frac\pi2$: $\sin\frac\pi2=1$, $\cos\frac\pi2=0$. Left limit: $a+b$. Right value: $0$. So $a+b=0$.
3. Add the two equations: $2b=2$, so $b=1$.
4. $a=-b=-1$.

**Answer: (B) $(-1,1)$** *Check:* the middle rule is $-\sin x+1$. At $-\frac\pi2$ it is $1+1=2$. At $\frac\pi2$ it is $-1+1=0$. Both match. *Common mistake:* forgetting that $\sin\left(-\frac\pi2\right)=-1$. The option $(1,-1)$ also satisfies $a+b=0$, but gives $-2$ at the first joint.

**56.** *Type:* name the kind of break, greatest integer. *Method, and why:* find left limit, right limit and value separately, because $[\ ]$ changes at whole numbers. Use real numbers near 2 so that you do not make a sign slip.

1. Just left, $x=1.99$: $[1.99]=1$ and $[-1.99]=-2$. Sum $-1$.
2. Just right, $x=2.01$: $[2.01]=2$ and $[-2.01]=-3$. Sum $-1$.
3. At $x=2$: $[2]=2$ and $[-2]=-2$. Sum $0$.
4. Both sides agree ($-1$), but the value is $0$. Limit exists, value is wrong: removable.

**Answer: (A) removable** *Check:* setting $f(2)=-1$ would repair the break. That is the test for "removable". *Common mistake:* choosing (B) because $[x]$ jumps. Each part jumps, but one goes up by 1 while the other goes down by 1. Also remember that $[-1.99]$ is $-2$, not $-1$.

**57.** *Type:* count the breaks, greatest integer with a factor. *Method, and why:* $[x]$ can break only at integers and $x$ never breaks. So the integers are the suspects. Test each one, because the factor $x$ can remove a jump.

1. Suspects in $(-2.5,2.5)$: $-2,-1,0,1,2$.
2. At an integer $n$: left limit is $n(n-1)$, because $[x]=n-1$ just before $n$. Right limit and value are $n\cdot n=n^2$.
3. Jump: $n^2-n(n-1)=n$.
4. For $n=-2,-1,1,2$ the jump is not 0: four breaks.
5. For $n=0$ the jump is 0: left $0\cdot(-1)=0$, right $0$, value $0$. Continuous.

**Answer: 4** *Check:* near 0: $f(-0.01)=(-0.01)(-1)=0.01$ and $f(0.01)=0$. Both near 0. Near 1: $f(0.99)=0$ but $f(1)=1$. *Common mistake:* counting all five integers without testing 0.

**58.** *Type:* count the breaks of $[\text{something}]$. *Method, and why:* $[u]$ breaks only when $u$ crosses a whole number. Here $u=x^2$ always rises on $(0,2)$, so it crosses each whole number once and really steps up there.

1. When $x$ goes from 0 to 2, $x^2$ goes from 0 to 4, ends not included.
2. Whole numbers strictly between: 1, 2, 3.
3. Solve $x^2=1,2,3$: $x=1,\sqrt2,\sqrt3$. All are inside $(0,2)$.

**Answer: 3** *Check:* the function takes the values 0, 1, 2, 3 in order. Four flat pieces, three steps. *Common mistake:* counting only integer $x$ and answering 1. It is the inside, $x^2$, that must be a whole number. Another slip is counting $x=2$, which is not in the interval.

**59.** *Type:* count the breaks of $[\sin x]$. *Method, and why:* the suspects are where $\sin x$ is a whole number: $-1$, $0$ or $1$. But the sine does not always cross that number. Sometimes it only touches it and turns back. So test each suspect on both sides.

1. In $(0,2\pi)$: $\sin x=1$ at $\frac\pi2$, $\sin x=0$ at $\pi$, $\sin x=-1$ at $\frac{3\pi}2$.
2. At $\frac\pi2$: on both sides $\sin x$ is a little less than 1, so $[\sin x]=0$. At the point it is 1. A break (removable).
3. At $\pi$: on the left $\sin x$ is small and positive, $[\sin x]=0$. On the right it is small and negative, $[\sin x]=-1$. A break (jump).
4. At $\frac{3\pi}2$: on both sides $\sin x$ is a little more than $-1$, so $[\sin x]=-1$. At the point it is also $-1$. No break.

**Answer: 2** *Check:* list the values along the interval: $0$, then a single $1$, then $0$, then $-1$ all the way to $2\pi$. Two places change. *Common mistake:* counting all three suspects and answering 3.

**60.** *Type:* sign function. *Method, and why:* $\operatorname{sgn}(u)$ is $1$ for $u>0$, $0$ for $u=0$, $-1$ for $u<0$. It breaks where $u$ reaches 0 but is not 0 nearby. So find the zeros of the inside, then test them.

1. $x^2-3x+2=(x-1)(x-2)$, zero at 1 and 2.
2. Signs: for $x<1$ positive, for $1<x<2$ negative, for $x>2$ positive.
3. At 1 the function goes $1,0,-1$: a break. At 2 it goes $-1,0,1$: a break.

**Answer: 2** *Check:* test numbers: inside at $0$ is $2$, at $1.5$ is $-0.25$, at $3$ is $2$. The signs are $+,-,+$, so two changes.

**61.** *Type:* a function inside a function, count the breaks. *Method, and why:* a composite can break in two ways: the inner function breaks, or the inner value lands where the outer function breaks. List both kinds.

1. The inner function $u=\frac1{x-1}$ breaks at $x=1$.
2. The outer function breaks where $u^2+u-2=0$, so $(u+2)(u-1)=0$, so $u=1$ or $u=-2$.
3. $u=1$: $\dfrac1{x-1}=1$, so $x-1=1$ and $x=2$.
4. $u=-2$: $\dfrac1{x-1}=-2$, so $x-1=-\frac12$ and $x=\frac12$.
5. Total: $x=\frac12,1,2$.

**Answer: 3** *Check:* simplifying gives $f=\dfrac{(x-1)^2}{(2x-1)(2-x)}$. It shows $\frac12$ and $2$. The point $x=1$ has a finite limit (0) but $u$ is not defined there, so it is still a break (removable). *Common mistake:* answering 2 by forgetting $x=1$. Simplifying first hides this point.

**62.** *Type:* count the points where a function is not defined. *Method, and why:* a fraction can break where the bottom is 0, or where the bottom itself is not defined. Check both.

1. $\ln\lvert x\rvert$ is not defined at $x=0$, so $f$ is not defined there. One point.
2. $\ln\lvert x\rvert=0$ when $\lvert x\rvert=1$, so $x=1$ and $x=-1$. Two more points.
3. Total 3.

**Answer: 3** *Check:* name each kind. At $\pm1$ the bottom goes to 0, so $f\to\pm\infty$: infinite. At 0, $\ln\lvert x\rvert\to-\infty$, so $f\to0$: a removable hole. *Common mistake:* missing $x=0$ because the limit there is fine, or missing $x=-1$ by ignoring the modulus.

**63.** *Type:* name the kind of break, with $e^{1/x}$. *Method, and why:* $\frac1x$ goes to $+\infty$ on the right and $-\infty$ on the left. So $e^{1/x}$ behaves in two completely different ways, and you must do both sides.

1. Right, $x\to0^+$: $\frac1x\to+\infty$, $e^{1/x}\to\infty$, so $f\to\dfrac1{1+\infty}=0$.
2. Left, $x\to0^-$: $\frac1x\to-\infty$, $e^{1/x}\to0$, so $f\to\dfrac1{1+0}=1$.
3. Both one-sided limits are finite, but $1\ne0$: a jump.

**Answer: (B) jump** *Check:* at $x=-0.1$: $e^{-10}=0.000045$, $f=0.99995$. At $x=0.1$: $e^{10}=22026$, $f=0.000045$. *Common mistake:* doing only the right side, getting 0, and choosing (A). Choosing (C) is also wrong: $e^{1/x}$ becomes infinite, but $f$ stays between 0 and 1.

**64.** *Type:* one rule for rational, another for irrational $x$. *Method, and why:* near every point there are both rational and irrational numbers. So as $x\to c$, $f$ takes values near $c$ and also values near $1-c$. A limit exists only when these two are the same number.

1. Along rational $x\to c$: $f=x\to c$.
2. Along irrational $x\to c$: $f=1-x\to1-c$.
3. The limit exists only if $c=1-c$, so $2c=1$ and $c=\frac12$.
4. At $c=\frac12$ (a rational number) the value is $f(\frac12)=\frac12$, the same as the limit. Continuous.

**Answer: (C) only at $x=\frac12$** *Check:* at $x=0$ the rational rule gives values near 0 and the irrational rule gives values near 1. No limit, so (D) and (A) fail. *Common mistake:* choosing (B), "the graph is full of holes". One point can still work.

**65.** *Type:* a function defined by a limit. *Method, and why:* first find a simple formula for $f(x)$. $x^{2n}=(x^2)^n$ behaves in three ways, depending on whether $x^2$ is less than, equal to, or greater than 1. So do three cases.

1. $\lvert x\rvert<1$: $x^{2n}\to0$, so $f=\dfrac0{1+0}=0$.
2. $\lvert x\rvert=1$: $x^{2n}=1$, so $f=\dfrac1{1+1}=\dfrac12$.
3. $\lvert x\rvert>1$: divide top and bottom by $x^{2n}$: $\dfrac1{x^{-2n}+1}\to\dfrac1{0+1}=1$.
4. At $x=1$: left limit 0, value $\frac12$, right limit 1. A break.
5. At $x=-1$: left limit 1, value $\frac12$, right limit 0. A break.

**Answer: 2** *Check:* with $n=1000$: $x=0.99$ gives about $0$, $x=1$ gives $0.5$, $x=1.01$ gives about $1$. *Common mistake:* thinking that each function $\frac{x^{2n}}{1+x^{2n}}$ is continuous, so the limit must be too. A limit of continuous functions can break. Also do not forget $x=-1$.

**66.** *Type:* count the roots exactly. *Method, and why:* solving a degree 4 equation is not needed. Use two tools: the IVT gives "at least", and the sign of the derivative gives "at most".

1. $p(0)=2$ and $p(1)=1-4+2=-1$. Opposite signs, and a polynomial is continuous, so there is **at least one** root.
2. $p'(x)=4x^3-12x^2=4x^2(x-3)$.
3. For $0<x<1$: $4x^2>0$ and $x-3<0$, so $p'<0$. The function always falls.
4. A function that always falls can cross zero **at most once**.
5. At least one and at most one: exactly one.

**Answer: (B) one real root** *Check:* the root is at about $0.860$, because $p(0.8)=0.36$ and $p(0.9)=-0.26$. *Common mistake:* stopping after step 1. The IVT alone cannot tell one root from three.

**67.** *Type:* count the roots exactly. *Method, and why:* same two tools as question 66: signs at the ends, then the sign of the derivative.

1. $p(x)=x^3-6x+2$: $p(0)=2$, $p(1)=1-6+2=-3$. Opposite signs, so at least one root.
2. $p'(x)=3x^2-6$. For $0<x<1$, $3x^2<3$, so $p'<3-6=-3<0$. Always falling.
3. So there is at most one root. Together: exactly one.

**Answer: 1** *Check:* the root is about $0.340$: $0.0393-2.04+2\approx0$. *Common mistake:* answering 3, the total number of real roots (about $-2.60$, $0.34$, $2.26$). The question asks only about $(0,1)$.

**68.** *Type:* count the roots of a mixed equation. *Method, and why:* move everything to one side: $f(x)=e^x-3x$. If you test only the ends, both are positive, and the IVT says nothing. So find the lowest point first. It cuts the interval into a falling part and a rising part.

1. $f'(x)=e^x-3=0$ at $x=\ln3\approx1.099$, which is inside $(0,2)$.
2. $f'<0$ before it and $f'>0$ after it. So $f$ falls, then rises.
3. $f(0)=1$, $f(\ln3)=3-3\ln3=-0.296$, $f(2)=e^2-6=1.389$.
4. On $(0,\ln3)$: from $1$ to $-0.296$, always falling: exactly one root.
5. On $(\ln3,2)$: from $-0.296$ to $1.389$, always rising: exactly one root.

**Answer: 2** *Check:* the roots are about $0.619$ and $1.512$. For the first, $e^{0.619}=1.857=3(0.619)$. *Common mistake:* seeing $f(0)>0$ and $f(2)>0$ and answering 0. Same signs at the ends does not mean no root.

**69.** *Type:* theory of cubic polynomials. *Method, and why:* test each option with a simple example. Three facts help: $x=0$ is a root exactly when the constant term is 0, an odd degree always has a real root, and one example is enough to break a "no choice" or "cannot" statement.

1. (A) True. Put $x=0$: only $d$ is left. Choose $d=0$ and $x=0$ is a root, whatever $a,b,c$ are.
2. (B) False. $(x-1)^3=x^3-3x^2+3x-1$ has all three roots equal to 1.
3. (C) False. The two ends of a cubic go to $+\infty$ and $-\infty$, so by the IVT it crosses zero at least once. One root is always real.
4. (D) Strictly, false. If $c$ is made very large with the sign opposite to $a$, the cubic gets three real roots. For example $x^3-100x+5$ has roots near $-10.02$, $0.05$ and $9.97$. So $c$ alone can do it. But the wording is loose, and the **official key accepted A or D**.

**Answer: (A) $d$ can be chosen so that $x=0$ is a root** *Check:* try $a=2,b=-7,c=4$ with $d=0$: $x(2x^2-7x+4)$. Yes, 0 is a root. *Common mistake:* choosing (C), because a quadratic can have only complex roots. A cubic cannot.

**70.** *Type:* theory of cubic polynomials. *Method, and why:* extrema come from the derivative, which is quadratic. Zero crossings come from the degree. So count the roots of each.

1. The derivative is a quadratic, so it has at most 2 real roots. So there are at most 2 extrema.
2. A cubic has at most 3 real roots, so there are at most 3 zero crossings. It has at least 1, because its ends go to opposite infinities.
3. (A) False. "No zero crossings" is impossible.
4. (B) False. Three extrema is impossible.
5. (C) True, from steps 1 and 2.
6. (D) False. $x^3$ has 0 extrema and 1 zero crossing.

**Answer: (C) at most two extrema and at most three zero crossings** *Check:* $x^3-3x$ reaches both limits: extrema at $\pm1$ and crossings at $0,\pm\sqrt3$. *Common mistake:* choosing (A) because "no extrema" is possible. The second half of the sentence is false, so the whole statement is false.

**71.** *Type:* bounds of an integral, more than one correct option possible. *Method, and why:* only $m$ and $M$ are known, so compare the area with two rectangles on the same base. An option is guaranteed only if it holds for every allowed $f$. One counter-example is enough to reject it.

1. The width is $8-2=6$. Since $m\le f\le M$: $6m\le I\le6M$.
2. $f\ge0$, so $m\ge0$ and $M\ge0$. So a smaller multiple of $m$ is a lower bound too, and a larger multiple of $M$ is an upper bound too.
3. (A) $5m\le6m\le I\le6M\le7M$. Always holds.
4. (B) Take $f=1$: $I=6$, but $5M=5$. Then $I\le5M$ fails.
5. (C) Take $f=1$: $I=6$, but $7m=7$. Then $7m\le I$ fails.
6. (D) With $f=1$, both sides fail.

**Answer: (A) $\beta=5m,\ \alpha=7M$** *Check:* the constant $f=1$ (allowed: continuous, bounded, non-negative) gives $5\le6\le7$ in (A). *Common mistake:* rejecting (A) because it is not the exact pair $(6m,6M)$. The question asks for a bound that holds, not the tightest one.

**72.** *Type:* find a value from one integral equation. *Method, and why:* one equation usually cannot fix a whole function. The way out is a perfect square: if the integral of a square is 0 and the function is continuous, the function itself is 0 everywhere. So complete the square in $f$.

1. Inside: $xf-f^2$. Compare with $\left(f-\frac x2\right)^2=f^2-xf+\frac{x^2}4$.
2. So $xf-f^2=\dfrac{x^2}4-\left(f-\dfrac x2\right)^2$.
3. $\displaystyle\int_0^2\frac{x^2}4\thinspace dx=\left[\frac{x^3}{12}\right]_0^2=\frac8{12}=\frac23$.
4. The equation becomes $\dfrac23-\displaystyle\int_0^2\left(f-\frac x2\right)^2dx=\frac23$. So $\displaystyle\int_0^2\left(f-\frac x2\right)^2dx=0$.
5. A square is never negative. If it were positive at one point, continuity would make it positive near that point too, and the area would be more than 0. So $f(x)=\dfrac x2$ everywhere.
6. $f(1)=\dfrac12$.

**Answer: (C) $\frac{1}{2}$** *Check:* put $f=\frac x2$ back: $\int_0^2\frac x2\left(x-\frac x2\right)dx=\int_0^2\frac{x^2}4dx=\frac23$. *Common mistake:* trying $f=x$, option (A). Then $x-f=0$ and the integral is 0, not $\frac23$.

**73.** *Type:* an integral with an infinite break. *Method, and why:* the function is infinite at 0, inside the interval, so split there. The function is even, so the two halves are equal and one calculation is enough. Then check whether the half is finite.

1. $\displaystyle\int_{-1}^1\frac{dx}{\sqrt{\lvert x\rvert}}=2\int_0^1x^{-1/2}\thinspace dx$, if the half converges.
2. $\displaystyle\int_\varepsilon^1x^{-1/2}\thinspace dx=\left[2\sqrt x\right]_\varepsilon^1=2-2\sqrt\varepsilon$.
3. As $\varepsilon\to0^+$ this goes to 2, which is finite. So it converges.
4. Total: $2\cdot2=4$.

**Answer: (C) $4$** *Check:* the function is at least 1 on the interval of length 2, so the area must be more than 2. This removes 0 and 2. *Common mistake:* choosing (D), by thinking that infinite height always means infinite area. The rule is: $\int_0^1\frac{dx}{x^p}$ is finite when $p<1$. Here $p=\frac12$. In question 29, $p=2$. Choosing (B) means you did only one half.

**74.** *Type:* continuity with two variables. *Method, and why:* in two variables you can reach the origin along any path, and all of them must give the same limit. Top and bottom both have degree 2, which is a warning that the limit may depend on the path. So try straight lines $y=mx$.

1. Put $y=mx$: $f=\dfrac{x\cdot mx}{x^2+m^2x^2}=\dfrac{mx^2}{x^2(1+m^2)}=\dfrac m{1+m^2}$.
2. $x$ has gone completely. The answer depends on $m$.
3. $m=0$ (the $x$-axis) gives 0. $m=1$ gives $\frac12$.
4. Two paths, two limits: the limit does not exist. So no value of $k$ can help.

**Answer: (D) no value of $k$** *Check:* polar form gives $f=\cos\theta\sin\theta$. It depends on the angle, not on the distance $r$. *Common mistake:* testing only the two axes. Both give 0, which leads to (A). Always try $y=x$ as well.

**75.** *Type:* continuity with two variables. *Method, and why:* the top has degree 3 and the bottom degree 2, so we expect the limit 0. But testing paths can only show that a limit does not exist. To prove that it does exist, use a squeeze that covers all paths at once.

1. $x^2\le x^2+y^2$, so $0\le\dfrac{x^2}{x^2+y^2}\le1$.
2. $\lvert f\rvert=\dfrac{x^2}{x^2+y^2}\cdot\lvert y\rvert\le\lvert y\rvert$.
3. As $(x,y)\to(0,0)$, $\lvert y\rvert\to0$. So $f\to0$ along every path.
4. For continuity, $f(0,0)=0$.

**Answer: 0** *Check:* polar form gives $f=r\cos^2\theta\sin\theta$. Its size is at most $r$, which goes to 0. *Common mistake:* deciding "no limit" because question 74 looks similar. Compare the degrees of top and bottom.

**76.** *Type:* theory, true or false for combinations. *Method, and why:* to show "always true" you need a reason. To show "not always" you need one example. Try the simplest functions: 0, constants, and a step.

1. (A) True. Suppose $f+g$ were continuous at 0. Then $f=(f+g)-g$ is a difference of two continuous functions, so $f$ would be continuous. But it is not.
2. (B) False. Take $g=0$ everywhere. Then $fg=0$, which is continuous, for any $f$.
3. (C) False. Take $f=1$ for $x\ge0$ and $f=-1$ for $x<0$. It is discontinuous at 0, but $\lvert f\rvert=1$ everywhere, continuous.
4. (D) True. $f$ bounded means $\lvert f\rvert\le K$ for some number $K$. Then $\lvert fg\rvert\le K\lvert g\rvert\to K\cdot0=0$. The value is $f(0)g(0)=0$ too. So $fg$ is continuous.

**Answer: (A, D)** *Check:* for (D), $f=\sin\frac1x$ with $f(0)=0$, and $g=x$: the product $x\sin\frac1x$ is squeezed to 0. "Bounded" is needed: $f=\frac1x$ with $f(0)=0$, and $g=x$, give a product that is 1 near 0 but 0 at 0. *Common mistake:* choosing (B) because "broken times good is broken". A factor 0 can hide the break.

**77.** *Type:* theorems for a closed interval. *Method, and why:* match each option with a theorem. All three classic theorems need exactly what is given: continuous, on a closed interval.

1. (A) True. A continuous function on a closed interval is bounded (boundedness theorem).
2. (B) True. It reaches a largest and a smallest value (extreme value theorem).
3. (C) False. $\lvert x\rvert$ on $[-1,1]$ is continuous, but it has no derivative at 0.
4. (D) True. This is the intermediate value theorem.

**Answer: (A, B, D)** *Check:* see why "closed" matters. $\frac1x$ on the open interval $(0,1)$ is continuous but not bounded, so (A) and (B) would fail there. *Common mistake:* including (C). Continuity never gives a derivative.

**78.** *Type:* find the value, $\frac00$ with several powers. *Method, and why:* replacing each power separately is risky, because the first terms cancel ($3-2-1=0$). It is better to factor the top, so that each factor is a standard limit.

1. $8^x=4^x\cdot2^x$. So the top is $4^x2^x-4^x-2^x+1$.
2. Group: $4^x(2^x-1)-(2^x-1)=(4^x-1)(2^x-1)$.
3. $f=\dfrac{4^x-1}x\cdot\dfrac{2^x-1}x$. One $x$ goes to each factor.
4. $\dfrac{a^x-1}x\to\ln a$, so the limit is $\ln4\cdot\ln2$.
5. $\ln4=\ln2^2=2\ln2$. So the limit is $2(\ln2)^2$.

**Answer: (B) $2 (\ln 2)^{2}$** *Check:* $2(0.6931)^2=0.961$. At $x=0.001$, $f=0.962$. The other options are $0.480$, $2.079$ and $1.386$. *Common mistake:* writing $\ln4\cdot\ln2$ as $(\ln2)^2$ gives (A). The 2 from $\ln4$ must stay.

**79.** *Type:* find the constant, different rules on each side. *Method, and why:* three things must be equal: left limit, right limit and $a$. The left side has a $1-\cos$, so use its replacement. The right side has a root minus a number, so use the conjugate.

1. Left: $1-\cos4x\approx\dfrac{(4x)^2}2=\dfrac{16x^2}{2}=8x^2$. Divided by $x^2$: $8$.
2. Right: let $s=\sqrt x$, so $s\to0^+$. The function is $\dfrac s{\sqrt{16+s}-4}$, which is $\frac00$.
3. Multiply top and bottom by $\sqrt{16+s}+4$. The bottom becomes $(16+s)-16=s$.
4. $\dfrac{s(\sqrt{16+s}+4)}s=\sqrt{16+s}+4\to4+4=8$.
5. Both sides are 8, so $a=8$.

**Answer: 8** *Check:* $f(-0.01)=7.999$ and $f(0.0001)=8.001$. *Common mistake:* finding one side only. Here both agree, but if they did not, the answer would be "no such $a$".

**80.** *Type:* a function defined by an integral. *Method, and why:* find $F$ on each side of 1 from areas under the steps of $[t]$. Then test the joint for continuity first and slope second.

1. For $0\le x<1$: $[t]=0$, so $F(x)=0$.
2. For $1\le x<2$: $[t]=1$ from 1 onwards, so $F(x)=0+(x-1)=x-1$.
3. Continuity at 1: left limit $0$, right limit $1-1=0$, value $0$. Continuous.
4. Slope at 1: left $0$, right $1$. They differ, so it is not differentiable.

**Answer: (B) continuous but not differentiable** *Check:* sketch: flat along the axis until 1, then a line going up. A corner, no gap. *Common mistake:* choosing (D) because $[t]$ jumps at 1. An integral smooths its function by one level: a jump in $[t]$ becomes only a corner in $F$.

## Level 4: Mixed test

**81.** *Type:* count the breaks of a sawtooth. *Method, and why:* $t$ never breaks and $[t]$ breaks at every integer. So $t-[t]$ breaks at every integer strictly inside the interval, because there is nothing to cancel the jump.

1. Just before an integer $n$: $t-[t]\to n-(n-1)=1$.
2. At $n$: $n-n=0$. So it drops from 1 to 0 at each integer.
3. Integers in the open interval $(0,10)$: $1,2,\dots,9$. That is 9.

**Answer: 9** *Check:* there are 10 teeth, one for each unit of length. Ten teeth have 9 drops between them. *Common mistake:* answering 10 or 11 by counting $t=10$ or $t=0$. The round brackets leave them out.

**82.** *Type:* one rule for rational, another for irrational $x$. *Method, and why:* near any point both kinds of number appear, so the limit exists only where both rules give the same number. Set the two rules equal.

1. $x^2=3x-2$, so $x^2-3x+2=0$.
2. $(x-1)(x-2)=0$, so $x=1$ or $x=2$.
3. At $x=1$ both rules go to 1, and $f(1)=1^2=1$. Continuous.
4. At $x=2$ both rules go to 4, and $f(2)=2^2=4$. Continuous.
5. At any other point the two rules go to different numbers, so there is no limit.

**Answer: 2** *Check:* $3(1)-2=1$ and $3(2)-2=4$. At $x=0$ the rules give 0 and $-2$: no limit there.

**83.** *Type:* find two constants, with different rules on each side. *Method, and why:* left limit, right limit and $b$ must all be equal. The left side is the form $1^\infty$, so use the $e^{u\cdot p}$ shortcut. The right side has tangents in the power, so find the limit of the power first.

1. Left: let $u=\lvert\sin x\rvert$, so $u\to0^+$. The function is $(1+u)^{a/u}$.
2. Exponent: $u\cdot\dfrac au=a$. So the left limit is $e^a$.
3. Right: $\tan2x\approx2x$ and $\tan3x\approx3x$, so the power goes to $\dfrac{2x}{3x}=\dfrac23$. The right limit is $e^{2/3}$.
4. $e^a=e^{2/3}$, so $a=\frac23$.
5. $b$ is the value at 0, so $b=e^{2/3}$.

**Answer: (A) $a=\frac23,\ b=e^{2/3}$** *Check:* $e^{2/3}=1.9477$. With $a=\frac23$, the left rule gives $1.9471$ at $x=-0.001$ and the right rule gives $1.9477$ at $x=0.001$. *Common mistake:* choosing (C) by giving $b$ the limit of the power, not the limit of the function.

**84.** *Type:* theory: what does a limit tell us? *Method, and why:* a limit describes the points near $a$, never the point $a$ itself. So look at all the things that could happen at $a$ and see which option covers them all.

1. Only three cases are possible: $f(a)$ equals the limit, $f(a)$ is a different number, or $f(a)$ is not defined.
2. In the first case $f$ is continuous. In the other two the break is removable, because putting $f(a)=$ limit repairs it. So (C) covers everything.
3. (A) False: $\frac{\sin x}x$ has limit 1 at 0, but it is not defined there.
4. (B) False: the same example is not defined at the point.
5. (D) False: a jump means that left and right limits differ, so the limit would not exist.

**Answer: (C) continuous or a removable discontinuity** *Check:* $x+1$ (continuous) and $\frac{x^2-1}{x-1}$ (hole) both have a limit at 1. Both fit (C). *Common mistake:* choosing (A). A limit is only one of the things needed for continuity.

**85.** *Type:* a rule for $f(x+y)$. *Method, and why:* use the rule to build $f(2.5)$ from $f(1)$. It adds, so use $2.5+2.5=5=1+1+1+1+1$. For a general real $x$, continuity gives $f(x)=cx$. This is the quick way.

1. $f(5)=f(1)+f(1)+f(1)+f(1)+f(1)=5\cdot3=15$.
2. $f(5)=f(2.5+2.5)=2f(2.5)$.
3. So $f(2.5)=\dfrac{15}2=7.5$.
4. Quick way: the continuous solutions are $f(x)=cx$, and $f(1)=3$ gives $c=3$. So $f(2.5)=3(2.5)=7.5$.

**Answer: 7.5** *Check:* $f(x)=3x$ satisfies the rule: $3(x+y)=3x+3y$. *Common mistake:* mixing it up with $f(x+y)=f(x)f(y)$, whose solution is $a^x$. That would give $3^{2.5}=15.6$.

**86.** *Type:* roots of an odd-degree polynomial. *Method, and why:* "least number" needs two steps: show that there is always at least that many, then give an example with exactly that many.

1. For a large positive $x$ the term $x^5$ decides the sign, and for a large negative $x$ it decides too, with the opposite sign. So the ends have opposite signs.
2. A polynomial is continuous, so the IVT gives at least one real root. So 0 is impossible.
3. Example: $x^5+3x+1$ has derivative $5x^4+3>0$. It always rises, so it has exactly one real root.
4. So the least number is 1.

**Answer: 1** *Check:* complex roots of a real polynomial come in pairs. From 5 roots you can remove 2 or 4, never all 5. So 1, 3 or 5 are left (counting repeats). *Common mistake:* answering 0, which is possible only for an even degree, such as $x^4+1$.

**87.** *Type:* find the constant at $x=1$. *Method, and why:* $\frac00$, because $\sin\pi=0$. Do not write $\sin(\pi x)\approx\pi x$: the inside goes to $\pi$, not to 0. Shift first with $x=1+h$.

1. $\sin(\pi x)=\sin(\pi+\pi h)=-\sin(\pi h)$, because $\sin(\pi+\theta)=-\sin\theta$.
2. The bottom is $x-1=h$.
3. $\dfrac{-\sin(\pi h)}h\to-\pi$, because now $\pi h\to0$.

**Answer: (B) $-\pi$** *Check:* at $x=1.01$: $\frac{\sin(1.01\pi)}{0.01}=-3.141$. L'Hospital also gives $\pi\cos\pi=-\pi$. *Common mistake:* losing the minus sign and choosing (A). Just after 1, the sine is negative and the bottom is positive, so the answer must be negative.

**88.** *Type:* a limit with an integral inside. *Method, and why:* this integral is easy, so work it out first. That is shorter than differentiating under the integral. Then use the definition of $g'(0)$.

1. $\displaystyle\int_0^{g(x)}2t\thinspace dt=\left[t^2\right]_0^{g(x)}=(g(x))^2$.
2. $f(x)=\dfrac{(g(x))^2}{x^2}=\left(\dfrac{g(x)}x\right)^2$.
3. $g(0)=0$, so $\dfrac{g(x)}x=\dfrac{g(x)-g(0)}{x-0}\to g'(0)=3$.
4. Squaring is continuous, so $f\to3^2=9$.

**Answer: 9** *Check:* take $g(x)=3x$, which fits the data. Then $f=\frac{9x^2}{x^2}=9$. *Common mistake:* forgetting to square and answering 3. Using L'Hospital twice needs $g''$, which the question does not promise.

**89.** *Type:* is the break removable? More than one correct option. *Method, and why:* you can choose $f(0)$ to repair the function only when the limit at 0 exists and is finite. So find the limit for each. If there is a modulus, do both sides.

1. (A) Yes. $\lvert x\sin\frac1x\rvert\le\lvert x\rvert\to0$. The limit is 0.
2. (B) No. Right limit 1, left limit $-1$: a jump.
3. (C) No. For $x>0$: $\frac{\sin x}x\to1$. For $x<0$: $\frac{\sin x}{-x}\to-1$. A jump.
4. (D) Yes. $1-\cos x\approx\frac{x^2}2$, so $\dfrac{1-\cos x}x\approx\dfrac x2\to0$. The limit is 0.

**Answer: (A, D)** *Check:* at $x=\pm0.01$, (C) gives about $\pm1$, and (D) gives about $\pm0.005$. *Common mistake:* including (C), because $\frac{\sin x}x\to1$. The modulus turns the sign on the left side.

**90.** *Type:* find the constant at $x=1$. *Method, and why:* the same bracket $1-x$ appears in both places, so call it $t$. Then $t\to0$ and it becomes a standard limit.

1. Let $t=1-x$. Then $f=\dfrac{1-e^{-2t}}t$.
2. $e^{-2t}-1\approx-2t$, so $1-e^{-2t}\approx2t$.
3. $\dfrac{2t}t=2$.

**Answer: 2** *Check:* at $x=0.99$, $t=0.01$: $\frac{1-e^{-0.02}}{0.01}=1.980$. *Common mistake:* a sign slip gives $-2$. For $t>0$, $e^{-2t}<1$, so the top is positive and the answer must be positive.

**91.** *Type:* a fixed point, by the IVT. *Method, and why:* "$f(c)=c$" is not yet a root question. Make it one: let $h(x)=f(x)-x$. A root of $h$ is a point where $f(c)=c$, and $h$ is continuous, so the IVT is allowed.

1. The values of $f$ lie in $[0,1]$. So $h(0)=f(0)-0\ge0$.
2. $h(1)=f(1)-1\le0$, because $f(1)\le1$.
3. If either one is 0, that end is the point $c$. If not, the signs are opposite and the IVT gives a root between. So (A) is always true.
4. The constant $f(x)=\frac12$ removes the others: it is never 0, so (B) is false. It is not increasing, so (C) is false. $f(0)=\frac12\ne0$, so (D) is false.

**Answer: (A) $f(c)=c$ for some $c\in[0,1]$** *Check:* for $f=\frac12$, the point is $c=\frac12$. On a sketch, a curve from the left wall to the right wall of the unit square must meet the diagonal $y=x$. *Common mistake:* choosing (B) or (D), by thinking that $f$ must take every value in $[0,1]$. $[0,1]$ only limits where the values may lie.

**92.** *Type:* bounds of an integral, more than one correct option. *Method, and why:* compare the area with two rectangles. The width is $5-1=4$, not 5.

1. Smallest rectangle: $4\cdot2=8$. Largest: $4\cdot7=28$.
2. So $8\le I\le28$. In fact it is strictly between, because a continuous $f$ takes both values 2 and 7, and cannot be 2 everywhere or 7 everywhere.
3. (A) $6<8$: impossible.
4. (B) $15$ is between 8 and 28: possible.
5. (C) $27$ is between 8 and 28: possible, if $f$ stays near 7 most of the time and dips quickly to 2.
6. (D) $30>28$: impossible.

**Answer: (B, C)** *Check:* turn to averages. $\frac{15}4=3.75$ and $\frac{27}4=6.75$ lie between 2 and 7. $\frac64=1.5$ and $\frac{30}4=7.5$ do not. *Common mistake:* using width 5 gives 10 to 35, and then (D) looks possible.

**93.** *Type:* find the value, $\frac00$ with two logs. *Method, and why:* split into two fractions, because each has its own finite limit. Watch the sign inside the second log.

1. $\dfrac{\ln(1+ax)}x\to a$.
2. $\ln(1-bx)=\ln(1+(-bx))\approx-bx$, so $\dfrac{\ln(1-bx)}x\to-b$.
3. Subtract: $a-(-b)=a+b$.

**Answer: (B) $a+b$** *Check:* take $a=2$, $b=3$, $x=0.001$: $f=5.003$, near $2+3=5$. The other options give $-1$, $6$ and $1$. *Common mistake:* losing one of the two minus signs, which gives (A) $a-b$.

**94.** *Type:* what the IVT forces. *Method, and why:* a continuous function cannot skip values. Between any two different numbers there is an irrational number. Put these two facts together.

1. Suppose $f(3)$ is some number other than 4.
2. By the IVT, $f$ takes every value between 4 and $f(3)$.
3. Some of those values are irrational. But $f$ takes only rational values, so this is impossible.
4. So $f(3)=4$. In the same way $f$ is 4 at every point.

**Answer: 4** *Check:* test a possible change: going from 4 to 5 would mean passing through $\sqrt{17}\approx4.123$, which is irrational. *Common mistake:* thinking that there is not enough information. The words "only rational values" are the information.

**95.** *Type:* breaks of a signal. *Method, and why:* look at each building block. The ramp $r(t)$ is $0$ and then $t$, joined at 0, so it is continuous. The step $u(t)$ jumps by 1. A sum breaks only where some part breaks.

1. $r(t)$: at 0, left limit 0 and right limit 0. Only a corner.
2. $r(t-1)$: the same, a corner at $t=1$.
3. $u(t-2)$: jumps from 0 to 1 at $t=2$. With the minus sign, $x(t)$ drops by 1 there.
4. Nothing else breaks at $t=2$, so nothing can cancel this jump. One break.

**Answer: 1** *Check:* follow the values: 0 until $t=0$, rises to 1 at $t=1$, stays at 1 until $t=2$, then drops to 0. One jump. *Common mistake:* answering 3 by counting $t=0$ and $t=1$. There only the slope changes.

**96.** *Type:* find the value, form $0\cdot\infty$ at $\frac\pi2$. *Method, and why:* one factor goes to 0 and the other to infinity. Shift with $h=x-\frac\pi2$, then write the tangent as sine over cosine. It becomes a $\frac00$ standard limit.

1. $x=\frac\pi2+h$. $\sin\left(\frac\pi2+h\right)=\cos h$ and $\cos\left(\frac\pi2+h\right)=-\sin h$.
2. $\tan x=\dfrac{\cos h}{-\sin h}$.
3. $f=h\cdot\dfrac{\cos h}{-\sin h}=-\cos h\cdot\dfrac h{\sin h}$.
4. $\cos h\to1$ and $\dfrac h{\sin h}\to1$, so $f\to-1$.

**Answer: (C) $-1$** *Check:* at $x=\frac\pi2\pm0.01$, $f=-0.99997$ on both sides. *Common mistake:* choosing (A), "0 times anything is 0". Infinity is not a number, so $0\cdot\infty$ must be worked out. Choosing (B) means that you lost the minus sign in $\cos\left(\frac\pi2+h\right)$.

**97.** *Type:* name the kind of break. *Method, and why:* the top goes to 0 too, so do not decide from the bottom alone. Shift and compare the powers of $h$ in the top and the bottom.

1. Let $h=x-\frac\pi2$. Then $\cos x=\cos\left(\frac\pi2+h\right)=-\sin h$.
2. $f=\dfrac{-\sin h}{h^3}=-\dfrac{\sin h}h\cdot\dfrac1{h^2}$.
3. $\dfrac{\sin h}h\to1$ and $\dfrac1{h^2}\to+\infty$. So $f\to-\infty$ from both sides.

**Answer: (C) infinite** *Check:* at $h=\pm0.01$, $f\approx-10000$. *Common mistake:* choosing (A), because it is $\frac00$. One power of $h$ cancels, but two are left in the bottom. With $h$ instead of $h^3$ below, it would be removable.

**98.** *Type:* find the value, exponential with $\frac1{x^2}$. *Method, and why:* find where the power goes, then use what $e^u$ does there. $x^2$ is positive on both sides, so both sides behave the same.

1. As $x\to0$, $x^2\to0^+$, so $\frac1{x^2}\to+\infty$.
2. So $-\frac1{x^2}\to-\infty$.
3. $e^u\to0$ as $u\to-\infty$. So $f(0)=0$.

**Answer: 0** *Check:* at $x=\pm0.2$, $f=e^{-25}\approx1.4\times10^{-11}$. Already almost 0. *Common mistake:* writing $e^{-1/0}=e^0=1$. Division by 0 is not 0. Compare with $e^{1/x}$, where the two sides are different.

**99.** *Type:* find a value from one integral equation. *Method, and why:* same idea as question 72. Complete the square in $f$, and hope that the leftover integral matches the given number. If it does, the square must be 0 everywhere.

1. $f(2x-f)=2xf-f^2=x^2-(f-x)^2$. To check, expand $(f-x)^2=f^2-2xf+x^2$.
2. $\displaystyle\int_0^1x^2\thinspace dx=\frac13$, exactly the given number.
3. So $\dfrac13-\displaystyle\int_0^1(f-x)^2\thinspace dx=\frac13$, which gives $\displaystyle\int_0^1(f-x)^2\thinspace dx=0$.
4. A continuous square with total area 0 is 0 everywhere. So $f(x)=x$.
5. $f(\frac12)=\frac12$.

**Answer: 0.5** *Check:* put $f=x$ back: $\int_0^1x(2x-x)\thinspace dx=\int_0^1x^2dx=\frac13$. *Common mistake:* copying question 72 and using $f=\frac x2$. Here the bracket has $2x$, and half of $2x$ is $x$.

**100.** *Type:* continuity at integers, two greatest integer parts. *Method, and why:* both parts can jump at an integer, and the jumps may cancel. So take a general integer $n$ and compare left limit, right limit and value. Be careful: $x^2$ rises for positive $x$ and falls for negative $x$.

1. Value at any integer $n$: $n^2-n^2=0$. So both side limits must be 0.
2. Take $n\ge1$. Just left of $n$: $[x]=n-1$, and $x^2$ is just below $n^2$, so $[x^2]=n^2-1$. Left limit: $(n-1)^2-(n^2-1)=2-2n$.
3. $2-2n=0$ only for $n=1$. So every $n\ge2$ is a break.
4. Finish $n=1$. Just right of 1: $[x]=1$ and $[x^2]=1$, so $1-1=0$. Left limit 0, value 0, right limit 0: continuous.
5. Take $n\le0$. Just left of $n$: $[x]=n-1$, and $x^2$ is just above $n^2$, so $[x^2]=n^2$. Left limit: $(n-1)^2-n^2=1-2n$. This is an odd number, so it is never 0. Every $n\le0$ is a break.

**Answer: (C) only at $x=1$** *Check:* with numbers: $f(0.99)=0-0=0$ and $f(1.01)=1-1=0$. $f(-0.01)=1-0=1$ but $f(0)=0$. $f(1.99)=1-3=-2$ but $f(2)=0$. *Common mistake:* choosing (D). The right side of 0 is fine, so 0 looks good, but on the left $[x]=-1$ and $(-1)^2=1$. Choosing (B) means assuming that every jump survives.
