# GATE practice problems: Differentiability (100 questions)

Easy to hard. Answers with a one-line method are at the end: **try first, then check**.

Differentiability covers: corners and modulus, piecewise functions with unknown constants, higher derivatives at a joint, derivative as a limit, and the mean value theorems (Rolle, Lagrange, Cauchy, integral form).

| Level | Questions | GATE PYQs | Adapted from a PYQ | New |
|---|---|---|---|---|
| Level 1: Basic | 1-15 | 4 | 3 | 8 |
| Level 2: Easy to medium | 16-40 | 8 | 10 | 7 |
| Level 3: GATE level | 41-80 | 5 | 10 | 25 |
| Level 4: Mixed test | 81-100 | 0 | 9 | 11 |
| **Total** | 100 | **17** | **32** | **51** |

**Why only 17 PYQs:** that is every usable question on this topic in the EE, EC, IN, ME, CE and CH papers (2007-2026). "Adapted" means a real GATE question with the function or numbers changed; it is **not** itself a GATE question.

**The most important habit:** before you write anything, say **which type it is, which method you will use, why it is allowed, and roughly how big the answer should be.** Rewriting the question is only one of the steps. To choose a method, use 8.8 and 9.6 of `Limits_Continuity_Differentiability_From_Zero.md`; for checks, 8.9 and 9.8. After solving, check your answer before you look at the key.

**How to use it**
1. Do about 10 a day, in order, with written working.
2. Wrong or stuck for 5 minutes? Mark it, read the method, and redo it the next day without looking.
3. Take Level 4 in one sitting. **17 out of 20 or more** means the topic is done. Repeat your wrong ones after 3 weeks.

MCQ = one correct option. MSQ = one or more correct. NAT = type a number.
Calculated answers were checked by computer. For theory questions the key counter-example or condition was checked where possible, and the reasoning is given. All 300 questions in the three sets were then solved a second time by separate solvers who could not see this key; every answer agreed.


---

## Level 1: Basic

15 questions. Aim: under 1 minute each, all correct.

**1.** $f(x)=x^3$. Find $\displaystyle\lim_{h\to0}\frac{f(2+h)-f(2)}{h}$. *(New; 1 mark, NAT)*

**2.** Consider the function $f(x)=|x|$ in the interval $-1\le x\le1$. At the point $x=0$, $f(x)$ is *(ME 2012, Q.12; 1 mark, MCQ)*

(A) continuous and differentiable &emsp; (B) non-continuous and differentiable &emsp; (C) continuous and non-differentiable &emsp; (D) neither continuous nor differentiable

**3.** At $x=3$, the function $f(x)=|x-3|$ is *(Adapted from ME 2012, Q.12; 1 mark, MCQ)*

(A) continuous and differentiable &emsp; (B) continuous but not differentiable &emsp; (C) differentiable but not continuous &emsp; (D) neither continuous nor differentiable

**4.** The function $y=|2-3x|$ *(ME 2010, Q.5; 1 mark, MCQ)*

- (A) is continuous $\forall x\in\mathbb{R}$ and differentiable $\forall x\in\mathbb{R}$
- (B) is continuous $\forall x\in\mathbb{R}$ and differentiable $\forall x\in\mathbb{R}$ except at $x=3/2$
- (C) is continuous $\forall x\in\mathbb{R}$ and differentiable $\forall x\in\mathbb{R}$ except at $x=2/3$
- (D) is continuous $\forall x\in\mathbb{R}$ except at $x=3$ and differentiable $\forall x\in\mathbb{R}$

**5.** The function $|5-4x|$ is not differentiable at $x=$ *(Adapted from ME 2010, Q.5; 1 mark, NAT)*

**6.** For $f(x)=|x|$, the left hand derivative at $x=0$ is *(New; 1 mark, NAT)*

**7.** At $x=0$, the function $f(x)=|x|$ has *(ME 2015 Set 2, Q.12; 1 mark, MCQ)*

(A) a minimum &emsp; (B) a maximum &emsp; (C) a point of inflexion &emsp; (D) neither a maximum nor minimum

**8.** The function $f(x)=2-|x|$ has *(Adapted from ME 2015 Set 2, Q.12; 1 mark, MCQ)*

- (A) a maximum at $x=0$ with $f'(0)=0$
- (B) a maximum at $x=0$ where $f'$ does not exist
- (C) a minimum at $x=0$
- (D) no extremum

**9.** Minimum of the real valued function $f(x)=(x-1)^{2/3}$ occurs at $x$ equal to *(EE 2014 Set 2, Q.3; 1 mark, MCQ)*

(A) $-\infty$ &emsp; (B) $0$ &emsp; (C) $1$ &emsp; (D) $\infty$

**10.** The number of points where $|x|+|x-1|+|x-2|$ is not differentiable is *(New; 1 mark, NAT)*

**11.** If $f$ is differentiable at $x=a$, then at $x=a$ it is certainly *(New; 1 mark, MCQ)*

(A) continuous &emsp; (B) zero &emsp; (C) a maximum or a minimum &emsp; (D) twice differentiable

**12.** The derivative of $\ln|x|$ at $x=-2$ is *(New; 1 mark, NAT)*

**13.** $f(x) = \begin{cases} x^2, & x \le 1 \cr 2x-1, & x>1 \end{cases}$. Then $f'(1)$ is *(New; 1 mark, MCQ)*

(A) $0$ &emsp; (B) $1$ &emsp; (C) $2$ &emsp; (D) does not exist

**14.** $f(x) = \begin{cases} x^2, & x \le 1 \cr 2x+1, & x>1 \end{cases}$. At $x=1$, $f$ is *(New; 1 mark, MCQ)*

- (A) differentiable, since both slopes are 2
- (B) not differentiable, since it is not continuous
- (C) continuous but not differentiable
- (D) differentiable with $f'(1)=3$

**15.** A car covers 150 km in 2 hours. By the mean value theorem, at some instant its speed must have been exactly ______ km/h. *(New; 1 mark, NAT)*


---

## Level 2: Easy to medium

25 questions, one idea each. Aim: under 2 minutes each.

**16.** For the function $f(x)=x|x|$, which one of the following statements is TRUE? *(IN 2026, Q.12; 1 mark, MCQ)*

- (A) $f(x)$ is discontinuous but not differentiable at $x=0$.
- (B) $f(x)$ is discontinuous and differentiable at $x=0$.
- (C) $f(x)$ is continuous but not differentiable at $x=0$.
- (D) $f(x)$ is continuous and differentiable at $x=0$.

**17.** Let $f$ be a real-valued function of a real variable defined as $f(x)=x^2$ for $x\ge0$, and $f(x)=-x^2$ for $x<0$. Which one of the following statements is true? *(EE 2018, Q.11; 1 mark, MCQ)*

- (A) $f(x)$ is discontinuous at $x=0$.
- (B) $f(x)$ is continuous but not differentiable at $x=0$.
- (C) $f(x)$ is differentiable but its first derivative is not continuous at $x=0$.
- (D) $f(x)$ is differentiable but its first derivative is not differentiable at $x=0$.

**18.** $f(x)=x|x|$. Find $f'(-3)$. *(Adapted from EE 2018, Q.11; 1 mark, NAT)*

**19.** Consider the function $f(x)=|x|^3$, where $x$ is real. Then the function $f(x)$ at $x=0$ is *(IN 2007, Q.24; 2 marks, MCQ)*

(A) continuous but not differentiable &emsp; (B) once differentiable but not twice &emsp; (C) twice differentiable but not thrice &emsp; (D) thrice differentiable

**20.** $f(x)=|x|^5$. How many times can $f$ be differentiated at $x=0$? *(Adapted from IN 2007, Q.24; 1 mark, NAT)*

**21.** $f(x)=(x-2)|x-2|$. Then $f'(2)$ is *(Adapted from IN 2026, Q.12; 1 mark, MCQ)*

(A) $0$ &emsp; (B) $1$ &emsp; (C) $2$ &emsp; (D) does not exist

**22.** For the function $f(x) = \begin{cases} -x, & x<0 \cr x^2, & x \ge 0 \end{cases}$ the CORRECT statement(s) is/are *(CH 2021, Q.16; 1 mark, MSQ)*

(A) $f(x)$ is continuous at $x=1$ &emsp; (B) $f(x)$ is differentiable at $x=1$ &emsp; (C) $f(x)$ is continuous at $x=0$ &emsp; (D) $f(x)$ is differentiable at $x=0$

**23.** For $f(x) = \begin{cases} 2x, & x<1 \cr x^2+1, & x \ge 1 \end{cases}$ the correct statement(s) is/are *(Adapted from CH 2021, Q.16; 1 mark, MSQ)*

(A) $f$ is continuous at $x=1$ &emsp; (B) $f$ is differentiable at $x=1$ &emsp; (C) $f'(1)=2$ &emsp; (D) $f$ is twice differentiable at $x=1$

**24.** $f(x) = \begin{cases} x^2+1, & x \le 1 \cr ax+b, & x>1 \end{cases}$ is differentiable at $x=1$. Then $(a,b)$ is *(Adapted from EE 2017 Set 1, Q.26; 2 marks, MCQ)*

(A) $(2,0)$ &emsp; (B) $(1,1)$ &emsp; (C) $(2,1)$ &emsp; (D) $(0,2)$

**25.** $f(x) = \begin{cases} x^2+3x+a, & x \le 1 \cr bx+2, & x>1 \end{cases}$ is differentiable for all $x$. Find $a$. *(New; 2 marks, NAT)*

**26.** For the function $f(x)=e^x|\sin x|;\ x\in\mathbb{R}$, which of the following statements is/are TRUE? *(CE 2023 Set 1, Q.48; 2 marks, MSQ)*

(A) The function is continuous at all $x$ &emsp; (B) The function is differentiable at all $x$ &emsp; (C) The function is periodic &emsp; (D) The function is bounded

**27.** The number of points in $(0,2\pi)$ where $e^x|\cos x|$ is not differentiable is *(Adapted from CE 2023 Set 1, Q.48; 1 mark, NAT)*

**28.** The number of points where $|x^2-4|$ is not differentiable is *(New; 1 mark, NAT)*

**29.** The number of points where $|x^2-2x+1|$ is not differentiable is *(New; 1 mark, NAT)*

**30.** The number of points where $f(x)=\max\lbrace x^2,\ 2-x\rbrace$ is not differentiable is *(Adapted from CE 2022 Set 1, Q.45; 2 marks, NAT)*

**31.** According to the Mean Value Theorem, for a continuous function $f(x)$ in the interval $[a,b]$, there exists a value $\xi$ in this interval such that $\displaystyle\int_a^bf(x)\thinspace dx=$ *(ME 2018 Set 1, Q.3; 1 mark, MCQ)*

(A) $f(\xi)(b-a)$ &emsp; (B) $f(b)(\xi-a)$ &emsp; (C) $f(a)(b-\xi)$ &emsp; (D) $0$

**32.** $f(x)=x^2$ on $[0,3]$. The $\xi$ for which $\int_0^3f\thinspace dx=3f(\xi)$ is *(Adapted from ME 2018 Set 1, Q.3; 1 mark, MCQ)*

(A) $1$ &emsp; (B) $\frac{3}{2}$ &emsp; (C) $\sqrt{3}$ &emsp; (D) $2$

**33.** Let $f(x)=x^2-2x+2$ be a continuous function defined on $x\in[1,3]$. The point $x$ at which the tangent of $f(x)$ becomes parallel to the straight line joining $f(1)$ and $f(3)$ is *(ME 2021 Set 1, Q.34; 2 marks, MCQ)*

(A) $0$ &emsp; (B) $1$ &emsp; (C) $2$ &emsp; (D) $3$

**34.** The MVT point $c$ for $f(x)=x^2-4x+5$ on $[1,5]$ is *(Adapted from ME 2021 Set 1, Q.34; 1 mark, NAT)*

**35.** The Lagrange mean-value theorem is satisfied for $f(x)=x^3+5$, in the interval $(1,4)$ at a value (rounded off to the second decimal place) of $x$ equal to ______. *(CH 2016, Q.29; 2 marks, NAT)*

**36.** The MVT point for $f(x)=x^3+2x$ on $(0,3)$ is ______ (two decimals). *(Adapted from CH 2016, Q.29; 2 marks, NAT)*

**37.** Rolle's theorem on $f(x)=x^2-5x+6$ in $[2,3]$ gives $c=$ *(New; 1 mark, NAT)*

**38.** Rolle's theorem does not apply to $f(x)=|x|$ on $[-1,1]$ because *(New; 1 mark, MCQ)*

- (A) $f(-1)\ne f(1)$
- (B) $f$ is not continuous on $[-1,1]$
- (C) $f$ is not differentiable at a point of $(-1,1)$
- (D) $f$ has no minimum

**39.** $f$ is differentiable and $f'(3)=4$. Find $\displaystyle\lim_{h\to0}\frac{f(3+h)-f(3-h)}{h}$. *(New; 1 mark, NAT)*

**40.** $f$ is differentiable and $f'(1)=5$. Find $\displaystyle\lim_{h\to0}\frac{f(1+2h)-f(1)}{h}$. *(New; 1 mark, NAT)*


---

## Level 3: GATE level

40 questions. Aim: 2 to 3 minutes for 1 mark, 4 to 5 for 2 marks.

**41.** A function $f(x)$ is defined as $f(x) = \begin{cases} e^x, & x<1 \cr \ln x+ax^2+bx, & x \ge 1 \end{cases}$, where $x\in\mathbb{R}$. Which one of the following statements is TRUE? *(EE 2017 Set 1, Q.26; 2 marks, MCQ)*

- (A) $f(x)$ is NOT differentiable at $x=1$ for any values of $a$ and $b$.
- (B) $f(x)$ is differentiable at $x=1$ for the unique values of $a$ and $b$.
- (C) $f(x)$ is differentiable at $x=1$ for all values of $a$ and $b$ such that $a+b=e$.
- (D) $f(x)$ is differentiable at $x=1$ for all values of $a$ and $b$.

**42.** $f(x) = \begin{cases} e^{2x}, & x<0 \cr \ln(1+ax)+b, & x \ge 0 \end{cases}$ is differentiable at 0. Then $(a,b)$ is *(Adapted from EE 2017 Set 1, Q.26; 2 marks, MCQ)*

(A) $(1,2)$ &emsp; (B) $(2,1)$ &emsp; (C) $(2,0)$ &emsp; (D) $(1,1)$

**43.** $f(x) = \begin{cases} \sin x, & x<0 \cr ax^2+bx+c, & x \ge 0 \end{cases}$ is differentiable at $x=0$ *(Adapted from EE 2017 Set 1, Q.26; 2 marks, MCQ)*

(A) for no $a,b,c$ &emsp; (B) only for $a=0,\ b=1,\ c=0$ &emsp; (C) for $b=1,\ c=0$ and any $a$ &emsp; (D) for $c=0$ and any $a,b$

**44.** Consider the function $f(t)=(\max(0,t))^2$ for $-\infty<t<\infty$, where $\max(a,b)$ denotes the maximum of $a$ and $b$. Which of the following statements is/are true? *(EE 2024, Q.44; 2 marks, MSQ)*

- (A) $f(t)$ is not differentiable.
- (B) $f(t)$ is differentiable and its derivative is continuous.
- (C) $f(t)$ is differentiable but its derivative is not continuous.
- (D) $f(t)$ and its derivative are differentiable.

**45.** $f(t)=(\max(0,t))^3$. At $t=0$, *(Adapted from EE 2024, Q.44; 2 marks, MCQ)*

(A) $f'$ does not exist &emsp; (B) $f'$ exists but $f''$ does not &emsp; (C) $f''$ exists but $f'''$ does not &emsp; (D) all derivatives exist

**46.** $f(x) = \begin{cases} \sin x, & x<0 \cr x, & x \ge 0 \end{cases}$. At $x=0$, the highest derivative that exists is the *(Adapted from CH 2021, Q.16; 2 marks, MCQ)*

(A) first &emsp; (B) second &emsp; (C) third &emsp; (D) none

**47.** A function $y=5x^2+10x$ is defined over an open interval $x=(1,2)$. At least at one point in this interval, $\dfrac{dy}{dx}$ is exactly *(EE 2013, Q.46; 2 marks, MCQ)*

(A) $20$ &emsp; (B) $25$ &emsp; (C) $30$ &emsp; (D) $35$

**48.** $y=3x^2+4x$ on the open interval $(1,3)$. At least at one point, $\dfrac{dy}{dx}$ is exactly *(Adapted from EE 2013, Q.46; 2 marks, MCQ)*

(A) $8$ &emsp; (B) $16$ &emsp; (C) $24$ &emsp; (D) $28$

**49.** A function $f(x)=1-x^2+x^3$ is defined in the closed interval $[-1,1]$. The value of $x$, in the open interval $(-1,1)$ for which the mean value theorem is satisfied, is *(EC 2015, Q.12; 1 mark, MCQ)*

(A) $-\frac{1}{2}$ &emsp; (B) $-\frac{1}{3}$ &emsp; (C) $\frac{1}{3}$ &emsp; (D) $\frac{1}{2}$

**50.** The MVT point for $f(x)=x^3-x$ on $[0,2]$ is ______ (two decimals). *(Adapted from EC 2015, Q.12; 2 marks, NAT)*

**51.** Consider a differentiable function $f(x)$ on the set of real numbers such that $f(-1)=0$ and $|f'(x)|\le2$. Given these conditions, which one of the following inequalities is necessarily true for all $x\in[-2,2]$? *(EC 2019, Q.26; 2 marks, MCQ)*

(A) $f(x)\le\frac12|x+1|$ &emsp; (B) $f(x)\le2|x+1|$ &emsp; (C) $f(x)\le\frac12|x|$ &emsp; (D) $f(x)\le2|x|$

**52.** $f$ is differentiable, $f(0)=1$ and $|f'(x)|\le3$ for all $x$. The largest possible value of $f(2)$ is *(Adapted from EC 2019, Q.26; 2 marks, NAT)*

**53.** $f(1)=10$ and $f'(x)\ge2$ for $1\le x\le4$. The smallest possible value of $f(4)$ is *(Adapted from EC 2019, Q.26; 2 marks, NAT)*

**54.** $f(x)=x\sin\frac1x$ for $x\ne0$, $f(0)=0$. At $x=0$, $f$ is *(New; 1 mark, MCQ)*

(A) continuous and differentiable &emsp; (B) continuous but not differentiable &emsp; (C) differentiable but not continuous &emsp; (D) neither continuous nor differentiable

**55.** $f(x)=x^2\sin\frac1x$ for $x\ne0$, $f(0)=0$. Then at $x=0$ *(New; 2 marks, MCQ)*

- (A) $f$ is not continuous
- (B) $f$ is continuous but not differentiable
- (C) $f$ is differentiable but $f'$ is not continuous
- (D) $f'$ is continuous

**56.** $f(x)=x^p\sin\frac1x$ for $x>0$ and $f(x)=0$ for $x\le0$. $f$ is differentiable at 0 exactly when *(New; 2 marks, MCQ)*

(A) $p>0$ &emsp; (B) $p>1$ &emsp; (C) $p\ge1$ &emsp; (D) $p>2$

**57.** At $x=0$, $f(x)=x^{1/3}$ is *(New; 1 mark, MCQ)*

(A) continuous and differentiable &emsp; (B) continuous but not differentiable &emsp; (C) differentiable but not continuous &emsp; (D) neither continuous nor differentiable

**58.** Which of these functions are differentiable at $x=0$? *(New; 2 marks, MSQ)*

(A) $|x|\sin x$ &emsp; (B) $|x|\cos x$ &emsp; (C) $\sin|x|$ &emsp; (D) $\cos|x|$

**59.** The number of points where $(x^2-1)\thinspace |x^2-3x+2|$ is not differentiable is *(New; 2 marks, NAT)*

**60.** The number of points where $\big||x|-1\big|$ is not differentiable is *(New; 2 marks, NAT)*

**61.** The number of points in $(0,2\pi)$ where $\max\lbrace \sin x,\cos x\rbrace$ is not differentiable is *(Adapted from CE 2022 Set 1, Q.45; 2 marks, NAT)*

**62.** At $x=0$, $f(x)=\sqrt{1-\cos2x}$ is *(New; 1 mark, MCQ)*

(A) continuous and differentiable &emsp; (B) continuous but not differentiable &emsp; (C) differentiable but not continuous &emsp; (D) neither continuous nor differentiable

**63.** $f(x)=\dfrac{x}{1+|x|}$. Then $f'(0)$ is *(New; 1 mark, MCQ)*

(A) $0$ &emsp; (B) $1$ &emsp; (C) $-1$ &emsp; (D) does not exist

**64.** $f(x)=\dfrac{1-\cos x}{x}$ for $x\ne0$ and $f(0)=0$. Find $f'(0)$. *(Adapted from CE 2011, Q.27; 2 marks, NAT)*

**65.** $f(x)=x\thinspace e^{-\left(\frac{1}{|x|}+\frac1x\right)}$ for $x\ne0$, $f(0)=0$. At $x=0$, $f$ is *(New; 2 marks, MCQ)*

(A) continuous and differentiable &emsp; (B) continuous but not differentiable &emsp; (C) differentiable but not continuous &emsp; (D) neither continuous nor differentiable

**66.** $f(x) = \begin{cases} ax^2-b, & |x|<1 \cr \dfrac{1}{|x|}, & |x| \ge 1 \end{cases}$ is differentiable at $x=1$. Then $(a,b)$ is *(New; 2 marks, MCQ)*

(A) $(\frac12,-\frac12)$ &emsp; (B) $(-\frac12,-\frac32)$ &emsp; (C) $(-\frac12,\frac32)$ &emsp; (D) $(-1,-2)$

**67.** $f(x)=a\sin x+b\thinspace e^{|x|}+c|x|^3$ is differentiable at $x=0$ when *(New; 2 marks, MCQ)*

(A) $a=0$ &emsp; (B) $b=0$ &emsp; (C) $c=0$ &emsp; (D) $a+b=0$

**68.** $f(x+y)=f(x)f(y)$ for all $x,y$, $f(5)=2$ and $f'(0)=3$. Find $f'(5)$. *(New; 2 marks, NAT)*

**69.** $f(x)=x^3+x$ and $g=f^{-1}$. Find $g'(2)$. *(New; 2 marks, NAT)*

**70.** $f(2)=3$ and $f'(2)=4$. Find $\displaystyle\lim_{x\to2}\frac{x f(2)-2f(x)}{x-2}$. *(New; 2 marks, NAT)*

**71.** Rolle's theorem on $f(x)=e^x\sin x$ in $[0,\pi]$ gives $c=$ *(New; 2 marks, MCQ)*

(A) $\frac{\pi}{4}$ &emsp; (B) $\frac{\pi}{2}$ &emsp; (C) $\frac{3 \pi}{4}$ &emsp; (D) $\frac{2 \pi}{3}$

**72.** $f(x)=(x-1)(x-2)(x-3)(x-4)$. The number of real roots of $f'(x)=0$ is *(New; 2 marks, NAT)*

**73.** The MVT point for $f(x)=\ln x$ on $[1,e]$ is *(New; 1 mark, MCQ)*

(A) $-1 + e$ &emsp; (B) $\frac{e}{2}$ &emsp; (C) $e^{\frac{1}{2}}$ &emsp; (D) $\frac{1}{2} + \frac{e}{2}$

**74.** For which functions does Lagrange's theorem apply on $[-1,1]$? *(New; 2 marks, MSQ)*

(A) $x^3$ &emsp; (B) $1/x$ &emsp; (C) $|x|$ &emsp; (D) $x|x|$

**75.** Cauchy's mean value theorem for $f=x^2$ and $g=x^3$ on $[1,2]$ gives $c=$ ______ (two decimals). *(New; 2 marks, NAT)*

**76.** $v(t)=|t|$ volts is applied across a 2 F capacitor. Just before and just after $t=0$, the current (in A) is *(New; 2 marks, MCQ)*

(A) $2$ and $2$ &emsp; (B) $-2$ and $2$ &emsp; (C) $0$ and $0$ &emsp; (D) $-1$ and $1$

**77.** $\dfrac a3+\dfrac b2+c=0$ with $a,b,c$ not all zero. Then $ax^2+bx+c=0$ has *(New; 2 marks, MCQ)*

(A) at least one root in $(0,1)$ &emsp; (B) no root in $(0,1)$ &emsp; (C) both roots in $(1,2)$ &emsp; (D) complex roots only

**78.** $f$ is differentiable on $[0,2]$ with $f'(0)=-1$ and $f'(2)=3$. Then *(New; 2 marks, MCQ)*

(A) $f'(c)=2$ for some $c\in(0,2)$ &emsp; (B) $f'$ must be continuous &emsp; (C) $f(2)>f(0)$ &emsp; (D) $f(c)=0$ for some $c$

**79.** $f(x,y)=\dfrac{xy}{x^2+y^2}$ for $(x,y)\ne(0,0)$, $f(0,0)=0$. At the origin *(New; 2 marks, MCQ)*

- (A) $f$ is continuous
- (B) $f_x$ and $f_y$ both exist but $f$ is not continuous
- (C) $f_x$ exists but $f_y$ does not
- (D) neither partial derivative exists

**80.** The number of points where $\sin^{-1}\dfrac{2x}{1+x^2}$ is not differentiable is *(New; 2 marks, NAT)*


---

## Level 4: Mixed test

20 questions, 45 minutes, no notes, GATE calculator only. Sources are hidden until the answer key.

**81.** $f(x)=x^4$ for $x\ge0$ and $f(x)=-x^4$ for $x<0$. How many times is $f$ differentiable at 0? *(2 marks, NAT)*

**82.** $f(x) = \begin{cases} \dfrac{x(e^{1/x}-1)}{e^{1/x}+1}, & x \ne 0 \cr 0, & x=0 \end{cases}$. At $x=0$, $f$ is *(2 marks, MCQ)*

(A) continuous and differentiable &emsp; (B) continuous but not differentiable &emsp; (C) differentiable but not continuous &emsp; (D) neither continuous nor differentiable

**83.** $f(x) = \begin{cases} a\ln x+b, & x \ge 1 \cr x^2+x, & x<1 \end{cases}$ is differentiable at $x=1$. Find $a+b$. *(2 marks, NAT)*

**84.** $f'(a)=5$. Find $\displaystyle\lim_{h\to0}\frac{f(a+3h)-f(a-2h)}{h}$. *(2 marks, NAT)*

**85.** $|f(x)-f(y)|\le(x-y)^2$ for all real $x,y$ and $f(0)=1$. Find $f(10)$. *(2 marks, NAT)*

**86.** Cauchy's mean value theorem for $e^x$ and $e^{-x}$ on $[a,b]$ gives $c=$ *(2 marks, MCQ)*

(A) $\sqrt{ab}$ &emsp; (B) $\frac{a+b}{2}$ &emsp; (C) $\frac{2ab}{a+b}$ &emsp; (D) $b-a$

**87.** $f$ is continuous on $[0,4]$ and $\displaystyle\int_0^4f(x)\thinspace dx=20$. Then $f(\xi)=$ ______ for some $\xi\in(0,4)$. *(2 marks, NAT)*

**88.** The number of points in $\left(-\frac\pi2,\frac{5\pi}2\right)$ where $|\sin x|$ is not differentiable is *(1 mark, NAT)*

**89.** Which statements are always true? *(1 mark, MSQ)*

- (A) If $f'(a)$ exists, then $\lim_{x\to a}f(x)=f(a)$
- (B) If $f$ is not continuous at $a$, then $f'(a)$ does not exist
- (C) If $f'(a)$ exists, then $f'$ is continuous at $a$
- (D) If $f$ is continuous at $a$, then $f'(a)$ exists

**90.** $f(x)=x^2|x|$. Then $f''(0)$ is *(1 mark, MCQ)*

(A) $0$ &emsp; (B) $6$ &emsp; (C) $-6$ &emsp; (D) does not exist

**91.** $f(x)=e^{-1/x^2}$ for $x\ne0$, $f(0)=0$. Then $f'(0)$ is *(1 mark, MCQ)*

(A) $0$ &emsp; (B) $1$ &emsp; (C) $\infty$ &emsp; (D) does not exist

**92.** $f(x)=px^2+qx+r$ with $p\ne0$. The MVT point on $[2,8]$ is *(1 mark, NAT)*

**93.** The number of points where $|2x-1|+|x|+|x+3|$ is not differentiable is *(1 mark, NAT)*

**94.** At $x=1$, $f(x)=x|x-1|$ is *(1 mark, MCQ)*

(A) continuous and differentiable &emsp; (B) continuous but not differentiable &emsp; (C) differentiable but not continuous &emsp; (D) neither continuous nor differentiable

**95.** For all real $a,b$, $|\sin a-\sin b|\le$ *(1 mark, MCQ)*

(A) $|a-b|$ &emsp; (B) $\frac{|a-b|}{2}$ &emsp; (C) $|\cos a-\cos b|$ &emsp; (D) $\frac{(a-b)^2}{2}$

**96.** $f(x)=(x-2)^{4/5}$. At $x=2$, $f$ has *(1 mark, MCQ)*

(A) a minimum with $f'(2)=0$ &emsp; (B) a minimum where $f'$ does not exist &emsp; (C) a maximum &emsp; (D) a point of inflexion

**97.** The minimum value of $|x-1|+|x-3|$ is *(1 mark, NAT)*

**98.** The number of points in $(0,3)$ where $f(x)=[x]+|x-1|$ is not differentiable is ($[\thinspace \cdot\thinspace ]$ = greatest integer) *(2 marks, NAT)*

**99.** The MVT point for $f(x)=\sqrt x$ on $[4,9]$ is *(1 mark, NAT)*

**100.** $F(x)=\displaystyle\int_0^x|t-1|\thinspace dt$. At $x=1$, *(2 marks, MCQ)*

(A) $F$ is not continuous &emsp; (B) $F$ is continuous but not differentiable &emsp; (C) $F'$ exists but $F''$ does not &emsp; (D) $F''$ exists


---

# Quick answer key

For fast marking. The method for each question is in the next part.

| | | | | |
|---|---|---|---|---|
| 1: **12** | 2: **C** | 3: **B** | 4: **C** | 5: **1.25** |
| 6: **-1** | 7: **A** | 8: **B** | 9: **C** | 10: **3** |
| 11: **A** | 12: **-0.5** | 13: **C** | 14: **B** | 15: **75** |
| 16: **D** | 17: **D** | 18: **6** | 19: **C** | 20: **4** |
| 21: **A** | 22: **A,B,C** | 23: **A,B,C** | 24: **A** | 25: **3** |
| 26: **A** | 27: **2** | 28: **2** | 29: **0** | 30: **2** |
| 31: **A** | 32: **C** | 33: **C** | 34: **3** | 35: **2.65** |
| 36: **1.73** | 37: **2.5** | 38: **C** | 39: **8** | 40: **10** |
| 41: **B** | 42: **B** | 43: **C** | 44: **B** | 45: **C** |
| 46: **B** | 47: **B** | 48: **B** | 49: **B** | 50: **1.15** |
| 51: **B** | 52: **7** | 53: **16** | 54: **B** | 55: **C** |
| 56: **B** | 57: **B** | 58: **A,D** | 59: **1** | 60: **3** |
| 61: **2** | 62: **B** | 63: **B** | 64: **0.5** | 65: **B** |
| 66: **B** | 67: **B** | 68: **6** | 69: **0.25** | 70: **-5** |
| 71: **C** | 72: **3** | 73: **A** | 74: **A,D** | 75: **1.56** |
| 76: **B** | 77: **A** | 78: **A** | 79: **B** | 80: **2** |
| 81: **3** | 82: **B** | 83: **5** | 84: **25** | 85: **1** |
| 86: **B** | 87: **5** | 88: **3** | 89: **A,B** | 90: **A** |
| 91: **A** | 92: **5** | 93: **3** | 94: **B** | 95: **A** |
| 96: **B** | 97: **2** | 98: **2** | 99: **6.25** | 100: **C** |

---

# Answers and methods

✓ in the Source column means the answer matches the **official GATE key** printed in the paper PDF. The papers for 2007-2011, 2013 and 2022-2026 have no key in the repo, so those answers rest on two separate solutions that agree.


## Level 1: Basic

| Q | Answer | Method | Source |
|---|---|---|---|
| 1 | **$12$** | This is $f'(2)=3\cdot2^2$. | New |
| 2 | **(C)** continuous and non-differentiable | Slopes: $-1$ on the left, $+1$ on the right. | ME 2012, Q.12 ✓ |
| 3 | **(B)** continuous but not differentiable | Same corner, moved to 3. | Adapted from ME 2012, Q.12 |
| 4 | **(C)** is continuous $\forall x\in\mathbb{R}$ and differentiable $\forall x\in\mathbb{R}$ except at $x=2/3$ | The corner is where the inside is 0: $x=\frac23$. | ME 2010, Q.5 |
| 5 | **$\frac{5}{4}$** | Inside $=0$. | Adapted from ME 2010, Q.5 |
| 6 | **$-1$** | For $x<0$, $f=-x$. | New |
| 7 | **(A)** a minimum | $\vert x\vert \ge0$ with equality at 0. A minimum can sit at a corner; $f'=0$ isn't required. | ME 2015 Set 2, Q.12 ✓ |
| 8 | **(B)** a maximum at $x=0$ where $f'$ does not exist | An upside-down V. | Adapted from ME 2015 Set 2, Q.12 |
| 9 | **(C)** $1$ | It is a square of a cube root, so $\ge0$, and is 0 at $x=1$. $f'$ doesn't exist there (a cusp). | EE 2014 Set 2, Q.3 ✓ |
| 10 | **$3$** | One corner per modulus. | New |
| 11 | **(A)** continuous | Differentiable implies continuous. | New |
| 12 | **$-\frac{1}{2}$** | $\frac{d}{dx}\ln\vert x\vert =\frac1x$ for negative $x$ too. | New |
| 13 | **(C)** $2$ | Values: 1 and 1. Slopes: 2 and 2. | New |
| 14 | **(B)** not differentiable, since it is not continuous | Values: 1 and 3. **Always check continuity before comparing slopes.** | New |
| 15 | **$75$** | Mean value theorem: some instantaneous speed equals the average speed. | New |

## Level 2: Easy to medium

| Q | Answer | Method | Source |
|---|---|---|---|
| 16 | **(D)** $f(x)$ is continuous and differentiable at $x=0$. | $x^2$ and $-x^2$: both have value 0 and slope 0 at 0. | IN 2026, Q.12 |
| 17 | **(D)** $f(x)$ is differentiable but its first derivative is not differentiable at $x=0$. | $f'(x)=2\vert x\vert$: continuous, with a corner at 0. | EE 2018, Q.11 ✓ |
| 18 | **$6$** | $f'=2\vert x\vert$. | Adapted from EE 2018, Q.11 |
| 19 | **(C)** twice differentiable but not thrice | $f''=6\vert x\vert$, which has a corner at 0. | IN 2007, Q.24 |
| 20 | **$4$** | The 4th derivative is $120\vert x\vert$. Rule: $\vert x\vert ^n$ with $n$ odd gives $n-1$ times. | Adapted from IN 2007, Q.24 |
| 21 | **(A)** $0$ | The factor $x-2$ kills the corner. | Adapted from IN 2026, Q.12 |
| 22 | **(A, B, C)** | At 1 it is just $x^2$. At 0 the slopes are $-1$ and $0$. | CH 2021, Q.16 ✓ |
| 23 | **(A, B, C)** | Values 2, 2. Slopes 2, 2. Second derivatives 0 and 2 differ. | Adapted from CH 2021, Q.16 |
| 24 | **(A)** $(2,0)$ | Slope: $a=2$. Value: $a+b=2$. | Adapted from EE 2017 Set 1, Q.26 |
| 25 | **$3$** | Slope: $b=5$. Value: $4+a=b+2=7$. | New |
| 26 | **(A)** The function is continuous at all $x$ | Corners at $x=n\pi$. The factor $e^x$ grows, so it is neither periodic nor bounded. | CE 2023 Set 1, Q.48 |
| 27 | **$2$** | $\cos x=0$ at $\frac\pi2,\frac{3\pi}2$. $e^x$ is never 0, so it can't remove a corner. | Adapted from CE 2023 Set 1, Q.48 |
| 28 | **$2$** | At $\pm2$, simple roots of the inside. | New |
| 29 | **$0$** | It is $(x-1)^2$, never negative: a double root gives no corner. | New |
| 30 | **$2$** | Curves cross at $x^2=2-x$: $x=1,-2$, with different slopes. | Adapted from CE 2022 Set 1, Q.45 |
| 31 | **(A)** $f(\xi)(b-a)$ | Area = average height times width. | ME 2018 Set 1, Q.3 ✓ |
| 32 | **(C)** $\sqrt{3}$ | $9=3\xi^2$. | Adapted from ME 2018 Set 1, Q.3 |
| 33 | **(C)** $2$ | For any quadratic the MVT point is the midpoint. | ME 2021 Set 1, Q.34 ✓ |
| 34 | **$3$** | Midpoint. | Adapted from ME 2021 Set 1, Q.34 |
| 35 | **2.65** | $3c^2=\frac{69-6}{3}=21$, $c=\sqrt7$. | CH 2016, Q.29 ✓ |
| 36 | **1.73** | $3c^2+2=\frac{33}{3}=11$. | Adapted from CH 2016, Q.29 |
| 37 | **$\frac{5}{2}$** | $f'=2x-5=0$. | New |
| 38 | **(C)** $f$ is not differentiable at a point of $(-1,1)$ | The corner at 0 breaks the differentiability condition. | New |
| 39 | **$8$** | The total gap is $2h$, so it is $2f'(3)$. | New |
| 40 | **$10$** | $2f'(1)$. | New |

## Level 3: GATE level

| Q | Answer | Method | Source |
|---|---|---|---|
| 41 | **(B)** $f(x)$ is differentiable at $x=1$ for the unique values of $a$ and $b$. | Value: $a+b=e$. Slope: $1+2a+b=e$. So $a=-1$, $b=e+1$, unique. Option C uses only continuity. | EE 2017 Set 1, Q.26 ✓ |
| 42 | **(B)** $(2,1)$ | Value: $b=1$. Slope: $2=a$. | Adapted from EE 2017 Set 1, Q.26 |
| 43 | **(C)** for $b=1,\ c=0$ and any $a$ | $c=0$ and $b=1$. The term $ax^2$ has zero value and slope at 0. | Adapted from EE 2017 Set 1, Q.26 |
| 44 | **(B)** $f(t)$ is differentiable and its derivative is continuous. | $f'=2\max(0,t)$: continuous, but with a corner at 0. | EE 2024, Q.44 |
| 45 | **(C)** $f''$ exists but $f'''$ does not | $f''=6\max(0,t)$ has a corner. | Adapted from EE 2024, Q.44 |
| 46 | **(B)** second | $f'$: 1 and 1. $f''$: 0 and 0. $f'''$: $-1$ and 0. | Adapted from CH 2021, Q.16 |
| 47 | **(B)** $25$ | MVT: $\frac{40-15}{1}=25$. Also $y'=10x+10$ lies strictly between 20 and 30. | EE 2013, Q.46 |
| 48 | **(B)** $16$ | MVT: $\frac{39-7}{2}=16$. $y'=6x+4$ stays between 10 and 22. | Adapted from EE 2013, Q.46 |
| 49 | **(B)** $-\frac{1}{3}$ | $3x^2-2x=\frac{1-(-1)}{2}=1$ gives $x=1,-\frac13$. Reject 1: it is an end point. | EC 2015, Q.12 ✓ |
| 50 | **1.15** | $3c^2-1=3$, $c=\frac{2}{\sqrt3}$. | Adapted from EC 2015, Q.12 |
| 51 | **(B)** $f(x)\le2\vert x+1\vert$ | MVT between $-1$ and $x$: $\vert f(x)-0\vert \le2\vert x+1\vert$. Test $f=2(x+1)$: it breaks A, C and D. | EC 2019, Q.26 ✓ |
| 52 | **$7$** | $f(2)\le1+3\cdot2$, reached by $f=1+3x$. | Adapted from EC 2019, Q.26 |
| 53 | **$16$** | $f(4)-f(1)=3f'(c)\ge6$. | Adapted from EC 2019, Q.26 |
| 54 | **(B)** continuous but not differentiable | Squeeze gives continuity. The quotient $\sin\frac1h$ has no limit. | New |
| 55 | **(C)** $f$ is differentiable but $f'$ is not continuous | $f'(0)=\lim h\sin\frac1h=0$. For $x\ne0$, $f'=2x\sin\frac1x-\cos\frac1x$ keeps oscillating. | New |
| 56 | **(B)** $p>1$ | Quotient: $h^{p-1}\sin\frac1h\to0$ only if $p>1$. ($p>0$ is continuity; $p>2$ makes $f'$ continuous.) | New |
| 57 | **(B)** continuous but not differentiable | $\frac{h^{1/3}}{h}=h^{-2/3}\to\infty$: a vertical tangent. | New |
| 58 | **(A, D)** | $\vert x\vert g(x)$ is differentiable at 0 exactly when $g(0)=0$. $\cos\vert x\vert =\cos x$. $\sin\vert x\vert$ has slopes $\pm1$. | New |
| 59 | **$1$** | $\vert x^2-3x+2\vert$ has corners at 1 and 2. The factor $x^2-1$ is 0 at 1 and removes that one. | New |
| 60 | **$3$** | At 0 (inner modulus) and at $\pm1$ (outer). | New |
| 61 | **$2$** | They cross at $\frac\pi4$ and $\frac{5\pi}4$ with different slopes. | Adapted from CE 2022 Set 1, Q.45 |
| 62 | **(B)** continuous but not differentiable | $\sqrt{2\sin^2x}=\sqrt2\thinspace \vert \sin x\vert$. Never drop the modulus. | New |
| 63 | **(B)** $1$ | $\frac{f(h)}{h}=\frac{1}{1+\vert h\vert }\to1$ from both sides. | New |
| 64 | **$\frac{1}{2}$** | $\frac{f(h)-0}{h}=\frac{1-\cos h}{h^2}$. | Adapted from CE 2011, Q.27 |
| 65 | **(B)** continuous but not differentiable | $x>0$: $xe^{-2/x}$, slope 0. $x<0$: just $x$, slope 1. | New |
| 66 | **(B)** $(-\frac12,-\frac32)$ | Slope: $2a=-1$. Value: $a-b=1$. | New |
| 67 | **(B)** $b=0$ | $\sin x$ and $\vert x\vert ^3$ are smooth enough at 0. $e^{\vert x\vert }$ has slopes $\pm1$. | New |
| 68 | **$6$** | $f'(5)=\lim\frac{f(5)f(h)-f(5)}{h}=f(5)f'(0)$ (as $f(0)=1$). | New |
| 69 | **$\frac{1}{4}$** | $f(1)=2$, so $g'(2)=\frac{1}{f'(1)}=\frac14$. Use $x=1$, not 2, in $f'$. | New |
| 70 | **$-5$** | L'Hospital: $f(2)-2f'(2)=3-8$. | New |
| 71 | **(C)** $\frac{3 \pi}{4}$ | $e^x(\sin x+\cos x)=0$, so $\tan c=-1$. | New |
| 72 | **$3$** | Rolle gives one root in each of the 3 gaps, and $f'$ is a cubic, so exactly 3. | New |
| 73 | **(A)** $-1 + e$ | $\frac1c=\frac{1}{e-1}$. | New |
| 74 | **(A, D)** | $1/x$ isn't continuous at 0 and $\vert x\vert$ isn't differentiable there. | New |
| 75 | **1.56** | $\frac{2c}{3c^2}=\frac{4-1}{8-1}$, so $c=\frac{14}{9}$. | New |
| 76 | **(B)** $-2$ and $2$ | $i=C\frac{dv}{dt}$: a corner in $v$ is a jump in $i$. | New |
| 77 | **(A)** at least one root in $(0,1)$ | $F=\frac{ax^3}3+\frac{bx^2}2+cx$ has $F(0)=F(1)=0$. Rolle: $F'=ax^2+bx+c=0$ in between. | New |
| 78 | **(A)** $f'(c)=2$ for some $c\in(0,2)$ | A derivative can't skip values, even when it isn't continuous (Darboux). $f'$ takes everything between $-1$ and 3. | New |
| 79 | **(B)** $f_x$ and $f_y$ both exist but $f$ is not continuous | $f=0$ along both axes, so $f_x=f_y=0$. But along $y=x$ it is $\frac12$. For two variables, partial derivatives don't guarantee continuity. | New |
| 80 | **$2$** | The inside reaches $\pm1$ at $x=\pm1$, where the slope changes from $\frac{2}{1+x^2}$ to $-\frac{2}{1+x^2}$. | New |

## Level 4: Mixed test

| Q | Answer | Method | Source |
|---|---|---|---|
| 81 | **$3$** | $f'''=24\vert x\vert$. Each piece of degree $n$ with a sign change gives $n-1$ times. | Adapted from EE 2018, Q.11 |
| 82 | **(B)** continuous but not differentiable | The fraction tends to $\pm1$: slope 1 on the right, $-1$ on the left. It behaves like $\vert x\vert$. | New |
| 83 | **$5$** | Slope: $a=3$. Value: $b=2$. | Adapted from EE 2017 Set 1, Q.26 |
| 84 | **$25$** | Total gap $5h$, so $5f'(a)$. | New |
| 85 | **$1$** | Divide by $\vert x-y\vert$: $\vert f'\vert \le0$, so $f$ is constant. | New |
| 86 | **(B)** $\frac{a+b}{2}$ | $-e^{2c}=\frac{e^b-e^a}{e^{-b}-e^{-a}}=-e^{a+b}$. | New |
| 87 | **$5$** | Average value $\frac{20}{4}$ is always reached. | Adapted from ME 2018 Set 1, Q.3 |
| 88 | **$3$** | $0,\pi,2\pi$. | Adapted from CE 2023 Set 1, Q.48 |
| 89 | **(A, B)** | (B) is (A) reversed. (C) fails for $x^2\sin\frac1x$; (D) fails for $\vert x\vert$. | Adapted from EC 2016 Set 1, Q.3 |
| 90 | **(A)** $0$ | $f=\vert x\vert ^3$ and $f''=6\vert x\vert$. | Adapted from IN 2007, Q.24 |
| 91 | **(A)** $0$ | $\frac{e^{-1/h^2}}{h}\to0$: the exponential wins. | New |
| 92 | **$5$** | The midpoint, for every quadratic. | New |
| 93 | **$3$** | $\frac12,0,-3$. | Adapted from ME 2010, Q.5 |
| 94 | **(B)** continuous but not differentiable | The factor $x$ is 1, not 0, at the corner. Slopes $-1$ and $1$. | New |
| 95 | **(A)** $\vert a-b\vert$ | MVT: $\sin a-\sin b=(a-b)\cos c$. Near 0 the bounds B and D fail. | New |
| 96 | **(B)** a minimum where $f'$ does not exist | $\frac{h^{4/5}}{h}=h^{-1/5}\to\pm\infty$: a cusp. | Adapted from EE 2014 Set 2, Q.3 |
| 97 | **$2$** | Between 1 and 3 it equals the distance between them. | Adapted from ME 2015 Set 2, Q.12 |
| 98 | **$2$** | At 1 and 2 it isn't even continuous. | New |
| 99 | **$\frac{25}{4}$** | $\frac{1}{2\sqrt c}=\frac15$. | New |
| 100 | **(C)** $F'$ exists but $F''$ does not | $F'=\vert x-1\vert$: integrating smooths once. | New |
