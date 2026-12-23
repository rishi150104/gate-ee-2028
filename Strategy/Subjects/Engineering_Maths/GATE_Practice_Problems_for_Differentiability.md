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

**Full solutions** (every step, with the reason, a check and the common mistake) are at the end of this file. Read them only after you have tried the question.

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

**68.** $f(x+y)=f(x)f(y)$ for all $x,y$, $f(5)=32$ and $f'(0)=\ln2$. Find $f'(5)$ (two decimals). *(New; 2 marks, NAT)*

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
| 66: **B** | 67: **B** | 68: **22.18** | 69: **0.25** | 70: **-5** |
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
| 68 | **$22.18$** | $f'(5)=\lim\frac{f(5)f(h)-f(5)}{h}=f(5)f'(0)=32\ln2$ (as $f(0)=1$). | New |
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

---

# Full solutions

Read a solution only after your own try. Each one tells you the type, the method and why it is allowed, the steps, a quick check, and the common mistake where there is a real one.

## Level 1: Basic

**1.** *Type:* a limit that is a derivative in disguise. *Method, and why:* compare it with the definition $f'(a)=\lim_{h\to0}\frac{f(a+h)-f(a)}{h}$. Here $a=2$, so the limit is just $f'(2)$. This is allowed because $x^3$ is a polynomial, so $f'(2)$ exists. It saves expanding $(2+h)^3$.

1. Match the parts: $f(2+h)-f(2)$ on top and $h$ below. This is the definition of $f'(2)$.
2. Differentiate with the power rule: $f'(x)=3x^2$.
3. Put $x=2$: $f'(2)=3\cdot4=12$.

**Answer: 12** *Check:* do it the long way. $(2+h)^3-8=12h+6h^2+h^3$. Divide by $h$: $12+6h+h^2$, which goes to 12 ✓. *Common mistake:* putting $h=0$ at once, getting $\frac00$ and answering 0. The form $\frac00$ means "work more", not 0.

**2.** *Type:* modulus at the point where its inside is 0. *Method, and why:* write $|x|$ as two pieces, check the values first, then the slope from each side. A modulus has different formulas on the two sides, so one derivative formula can't cover both.

1. For $x\ge0$, $|x|=x$. For $x<0$, $|x|=-x$.
2. Continuity: the left limit is 0, the right limit is 0, and $f(0)=0$. All three agree, so $f$ is continuous.
3. Slopes: the left piece $-x$ has slope $-1$. The right piece $x$ has slope $+1$. They differ, so $f'(0)$ does not exist.

**Answer: (C)** *Check:* sketch it. The graph is a V drawn without lifting the pen (continuous), with a sharp point at 0 (no single tangent) ✓. Option B can be removed without any work: a differentiable function is always continuous. *Common mistake:* "continuous, so it must be smooth" gives (A). Continuity never guarantees a derivative.

**3.** *Type:* a shifted modulus. *Method, and why:* find where the inside is 0, then compare the two slopes there. Putting $x-3$ in place of $x$ only slides the graph of $|x|$ to the right by 3. Sliding does not change any slope.

1. The inside $x-3$ is 0 at $x=3$. That is the point asked about.
2. Values: $3-x$ gives 0 from the left, $x-3$ gives 0 from the right, and $f(3)=0$. So $f$ is continuous.
3. Slopes: the left piece $3-x$ has slope $-1$, the right piece $x-3$ has slope $+1$. They differ, so $f$ is not differentiable.

**Answer: (B)** *Check:* use points near 3. $\frac{f(2.9)-f(3)}{-0.1}=\frac{0.1}{-0.1}=-1$ and $\frac{f(3.1)-f(3)}{0.1}=\frac{0.1}{0.1}=1$ ✓. *Common mistake:* checking the corner at $x=0$ out of habit. At 0 this function is smooth, and that leads to (A).

**4.** *Type:* find the corner of a modulus of a straight line. *Method, and why:* $|g(x)|$ is continuous whenever $g$ is. It can lose its derivative only where $g(x)=0$, because everywhere else it is just $g$ or $-g$. So solve $g(x)=0$ and test that one point.

1. Solve $2-3x=0$: $3x=2$, so $x=\frac23$.
2. For $x<\frac23$ the inside is positive, so $y=2-3x$ with slope $-3$.
3. For $x>\frac23$ the inside is negative, so $y=3x-2$ with slope $+3$. The slopes differ, so there is a corner at $\frac23$. Both pieces give 0 there, so $y$ is continuous.

**Answer: (C)** *Check:* put the suspects in: $2-3\cdot\frac23=0$ ✓, but $2-3\cdot\frac32=-2.5\ne0$, so $\frac32$ is not a corner. (D) says "differentiable everywhere but not continuous at 3", which is impossible. *Common mistake:* turning the fraction upside down, $x=\frac32$, which gives (B).

**5.** *Type:* find the corner of a modulus. *Method, and why:* solve inside $=0$. Away from that point the function is a straight line, so nothing else can go wrong.

1. $5-4x=0$ gives $4x=5$, so $x=\frac54=1.25$.
2. Confirm it is a real corner. On the left the function is $5-4x$ with slope $-4$. On the right it is $4x-5$ with slope $+4$. They differ.

**Answer: 1.25** *Check:* $4\times1.25=5$, so the inside is 0 ✓. *Common mistake:* answering $\frac45=0.8$. Put it back: $5-4(0.8)=1.8$, not 0.

**6.** *Type:* one-sided derivative. *Method, and why:* "left hand" means that we come from $x<0$. So use only the formula valid there, inside the definition.

1. Take $h<0$. Then $|h|=-h$, for example $|-3|=-(-3)=3$.
2. $\frac{f(0+h)-f(0)}{h}=\frac{-h-0}{h}=-1$.
3. This is $-1$ for every negative $h$, so its limit is $-1$.

**Answer: -1** *Check:* on the graph, the left arm of the V goes down as you move right, so its slope must be negative ✓. *Common mistake:* answering $+1$, because "a modulus is positive". The *value* $|x|$ is never negative, but its *slope* can be.

**7.** *Type:* maximum or minimum at a corner. *Method, and why:* use the meaning of a minimum: compare $f(0)$ with the values near it. Do not use $f'=0$ here, because $f'(0)$ does not exist. The meaning always works.

1. $f(0)=0$.
2. For every other $x$, $|x|>0$. So 0 is the smallest value, and $x=0$ is a minimum.

**Answer: (A)** *Check:* $f(-0.1)=0.1$, $f(0)=0$, $f(0.1)=0.1$. Both neighbours are higher ✓. *Common mistake:* "$f'(0)$ does not exist, so there is no maximum or minimum" gives (D). An extremum can sit where $f'=0$ **or** where $f'$ does not exist.

**8.** *Type:* extremum at a corner, with an upside-down modulus. *Method, and why:* first compare values to find max or min, then compare slopes to see whether $f'(0)$ exists. The options mix these two facts, so check each one.

1. $|x|\ge0$, so $2-|x|\le2$. The value 2 is reached only at $x=0$. So there is a maximum at 0.
2. Left of 0: $f=2-(-x)=2+x$, slope $+1$. Right of 0: $f=2-x$, slope $-1$.
3. The slopes differ, so $f'(0)$ does not exist.

**Answer: (B)** *Check:* the graph is an upside-down V with its tip at height 2 ✓. Values: $f(\pm1)=1<2$ ✓. *Common mistake:* "maximum means $f'=0$" gives (A). That rule holds only where $f'$ exists.

**9.** *Type:* minimum at a cusp. *Method, and why:* read the power $\frac23$ as "cube root, then square". A square is never negative, so the minimum is where it becomes 0. This is quicker than solving $f'=0$, and $f'=0$ has no solution here.

1. $(x-1)^{2/3}=\left(\sqrt[3]{x-1}\right)^2\ge0$ for every real $x$.
2. It is 0 only when $x-1=0$, that is $x=1$. So the minimum is at $x=1$.

**Answer: (C)** *Check:* $f(0)=(-1)^{2/3}=1$ and $f(2)=1$, both bigger than $f(1)=0$ ✓. At $\pm\infty$ the function grows without limit, so (A) and (D) are out. *Common mistake:* working out $f'(x)=\frac{2}{3(x-1)^{1/3}}$, finding that it is never 0, and deciding that there is no minimum. Always add the points where $f'$ does not exist to your list.

**10.** *Type:* count the corners of a sum of moduli. *Method, and why:* each modulus can fail only where its own inside is 0. So list those points, then check that no corner is cancelled by another term.

1. The insides are 0 at $x=0$, $x=1$ and $x=2$. Three suspects.
2. At $x=0$, only $|x|$ has a corner. The other two are smooth there. A corner plus smooth functions is still a corner.
3. The same happens at 1 and at 2. So all 3 stay.

**Answer: 3** *Check:* find the slope on each stretch. For $x<0$: $-1-1-1=-3$. For $0<x<1$: $1-1-1=-1$. For $1<x<2$: $1+1-1=1$. For $x>2$: $3$. The slope changes at exactly 3 points ✓.

**11.** *Type:* theory, "what must be true". *Method, and why:* one option has a proof. For the others, one counter-example each is enough, because the word is "certainly".

1. (A) True. Write $f(x)-f(a)=\frac{f(x)-f(a)}{x-a}\cdot(x-a)$. As $x\to a$ this goes to $f'(a)\cdot0=0$. So $f(x)\to f(a)$, which is continuity.
2. (B) False. $f=x+5$ at 0 is differentiable, but its value is 5. (C) False. $f=x$ at 0 is differentiable, but it is still rising there: no maximum or minimum.
3. (D) False. $f=x|x|$ has $f'=2|x|$, which has a corner at 0. So it is differentiable once, not twice.

**Answer: (A)** *Check:* picture it. If the graph had a break at $a$, no single tangent line could be drawn there ✓. *Common mistake:* mixing this up with "$f'(a)=0$ at a maximum or minimum" and picking (C). That rule starts from an extremum; it does not start from differentiability.

**12.** *Type:* derivative at a point far from the trouble spot. *Method, and why:* the modulus matters only near 0. At $x=-2$, all nearby $x$ are negative, so replace $|x|$ by $-x$ and use the ordinary rules.

1. For $x<0$: $\ln|x|=\ln(-x)$.
2. Chain rule: the derivative is $\frac{1}{-x}\cdot(-1)=\frac1x$.
3. At $x=-2$: $\frac{1}{-2}=-0.5$.

**Answer: -0.5** *Check:* calculator: $\frac{\ln1.99-\ln2.01}{0.02}\approx-0.5$, using $x=-1.99$ and $x=-2.01$ ✓. The sign is right too: moving right from $-2$ makes $|x|$ smaller, so $\ln|x|$ falls. *Common mistake:* writing $\frac{1}{|x|}=+0.5$. This forgets the $-1$ from the chain rule.

**13.** *Type:* piecewise function, derivative at the joint. *Method, and why:* values first, then slopes. Comparing the slopes of the pieces is allowed because both pieces are smooth polynomials, once we know that the values agree.

1. Values at 1: left $1^2=1$, right $2(1)-1=1$. Equal, so $f$ is continuous.
2. Slopes at 1: left $2x=2$, right $2$. Equal.
3. So $f'(1)$ exists and is 2.

**Answer: (C)** *Check:* $y=2x-1$ is exactly the tangent line to $y=x^2$ at $(1,1)$. The curve runs smoothly into its own tangent ✓. *Common mistake:* "two formulas, so not differentiable" gives (D). A joint is only a suspect; you must test it.

**14.** *Type:* the continuity trap. *Method, and why:* check the values before the slopes. If the values differ, the function is not differentiable and the slopes do not matter.

1. Values at 1: left $1^2=1$, right limit $2(1)+1=3$. They are different, so $f$ jumps at 1.
2. Not continuous means not differentiable. Stop here.

**Answer: (B)** *Check:* use the definition from the right: $\frac{f(1+h)-f(1)}{h}=\frac{(3+2h)-1}{h}=\frac2h+2$, which goes to $\infty$. So the right-hand derivative does not exist, although the line has slope 2 ✓. *Common mistake:* comparing only the slopes, 2 and 2, gives (A). Two parallel pieces at different heights do not join.

**15.** *Type:* Lagrange's mean value theorem in words. *Method, and why:* the theorem says that at some inside instant, the slope equals the average slope. Position is the function, and speed is its slope.

1. Conditions: the position $s(t)$ of a real car has no jump, so it is continuous on $[0,2]$. The car has a speed at every instant, so $s$ is differentiable on $(0,2)$. Both hold.
2. Average speed $=\frac{s(2)-s(0)}{2-0}=\frac{150}{2}=75$ km/h. By the theorem, $s'(c)=75$ at some instant $c$.

**Answer: 75** *Check:* suppose that the speed was always below 75. Then the distance would be less than 150 km. If always above, more than 150 km. So it must meet 75 at some time ✓.

## Level 2: Easy to medium

**16.** *Type:* modulus times a factor that is 0 at the corner. *Method, and why:* split into two pieces and test at 0. You can also predict the answer: $|x|\cdot k(x)$ is differentiable at 0 exactly when $k(0)=0$. Here $k(x)=x$, so expect "differentiable".

1. For $x\ge0$: $f=x\cdot x=x^2$. For $x<0$: $f=x\cdot(-x)=-x^2$.
2. Values at 0: both pieces give 0, and $f(0)=0$. Continuous.
3. Slopes at 0: right $2x=0$, left $-2x=0$. Equal, so $f'(0)=0$ exists.

**Answer: (D)** *Check:* by the definition, $\frac{h|h|-0}{h}=|h|\to0$ from both sides ✓. (B) can be removed at once, because a discontinuous function is never differentiable. *Common mistake:* "it has a modulus, so there is a corner" gives (C). The factor $x$ flattens the corner.

**17.** *Type:* how many times differentiable, at a joint. *Method, and why:* the options ask about $f$, then $f'$, then the derivative of $f'$. So climb one step at a time, and stop at the first step that fails.

1. $f$ at 0: left $-0^2=0$, right $0^2=0$. Continuous, so (A) is false.
2. $f'$ at 0: right $2x\to0$, left $-2x\to0$. Equal, so $f'(0)=0$. So (B) is false.
3. Now write $f'$ in full: $2x$ for $x\ge0$ and $-2x$ for $x<0$. That is $f'(x)=2|x|$.
4. $2|x|$ is continuous at 0, so (C) is false. It has slopes $-2$ and $2$ at 0, so $f'$ is not differentiable. (D) is true.

**Answer: (D)** *Check:* the slope of $f'$ from the definition is $\frac{2|h|-0}{h}$, which is $+2$ on the right and $-2$ on the left ✓. *Common mistake:* stopping after "both pieces give slope 0" and not testing $f'$ itself. (C) and (D) both start with "differentiable", so you must go one step further.

**18.** *Type:* derivative of a modulus function away from the corner. *Method, and why:* at $x=-3$ every nearby $x$ is negative. So one formula is enough, and no left and right slopes are needed.

1. For $x<0$: $f=x(-x)=-x^2$.
2. $f'(x)=-2x$.
3. $f'(-3)=-2(-3)=6$.

**Answer: 6** *Check:* the general formula $f'(x)=2|x|$ gives $2\cdot3=6$ ✓. The sign makes sense: $f(-3)=-9$ and $f(-2)=-4$, so $f$ is rising. *Common mistake:* using $x^2$, which gives $2x=-6$. That formula is only for $x\ge0$.

**19.** *Type:* how many times is it differentiable? *Method, and why:* write the two pieces, differentiate both, and compare at 0. Repeat until they differ.

1. $f=x^3$ for $x\ge0$ and $-x^3$ for $x<0$. Values at 0: 0 and 0 ✓.
2. $f'$: $3x^2$ and $-3x^2$. At 0: 0 and 0 ✓. Once differentiable.
3. $f''$: $6x$ and $-6x$. At 0: 0 and 0 ✓. Twice differentiable. Together this is $f''=6|x|$.
4. $f'''$: $6$ and $-6$. They differ ✗. So there is no third derivative at 0.

**Answer: (C)** *Check:* $6|x|$ is a V, and a V has a corner. So exactly one more derivative after $f'$ exists, and no more ✓. *Common mistake:* "every modulus has a corner" gives (A). The power 3 smooths the corner two times.

**20.** *Type:* how many times is it differentiable? *Method, and why:* same method as for $|x|^3$. Each derivative lowers the power by 1, and the two sides disagree only when the power has reached 0.

1. $f=x^5$ on the right and $-x^5$ on the left.
2. The derivatives on the right are $5x^4,\ 20x^3,\ 60x^2,\ 120x$. On the left they are the same with a minus sign.
3. All four of these are 0 at $x=0$ on both sides. So the first four derivatives exist at 0.
4. The fifth is $120$ on the right and $-120$ on the left. They differ, so it does not exist.

**Answer: 4** *Check:* the 4th derivative is $120|x|$, a V with a corner ✓. Rule: $|x|^n$ with $n$ odd can be differentiated $n-1$ times at 0. *Common mistake:* answering 5 from the power, or using this rule for even $n$. $|x|^4=x^4$ is a polynomial, so it can be differentiated for ever.

**21.** *Type:* modulus times a factor that is 0 at the same point. *Method, and why:* use the definition at $x=2$. It is one line, because the outside factor cancels with $h$.

1. $f(2)=0\cdot|0|=0$. Also $f(2+h)=h|h|$.
2. $\frac{f(2+h)-f(2)}{h}=\frac{h|h|}{h}=|h|$.
3. As $h\to0$ from either side, $|h|\to0$. So $f'(2)=0$.

**Answer: (A)** *Check:* the pieces are $(x-2)^2$ on the right and $-(x-2)^2$ on the left. Their slopes at 2 are $2(0)=0$ and $-2(0)=0$ ✓. *Common mistake:* seeing the corner of $|x-2|$ and choosing (D). The factor $(x-2)$ is 0 exactly there, and it removes the corner.

**22.** *Type:* MSQ, piecewise function at a joint and at an ordinary point. *Method, and why:* first ask "is this point a joint?" The point $x=1$ is not a joint, so use the one formula that holds around it. The point $x=0$ is the joint, so test values and then slopes.

1. (A) Near $x=1$ all $x$ are positive, so $f=x^2$, a polynomial. Continuous. True.
2. (B) The same polynomial is differentiable at 1, with $f'(1)=2$. True.
3. (C) At 0: left limit $-0=0$, right limit $0^2=0$, $f(0)=0$. Continuous. True.
4. (D) Slopes at 0: left $-1$, right $2x=0$. They differ. False.

**Answer: (A,B,C)** *Check:* sketch: a line coming down to 0 with slope $-1$, then a parabola starting out flat. There is a kink at 0 and nothing else ✓. *Common mistake:* treating $x=1$ as a joint and looking for a second formula there. The rule changes only at 0.

**23.** *Type:* MSQ, joint at $x=1$, up to the second derivative. *Method, and why:* climb: values, slopes, second derivatives. Each option asks about one step of the climb.

1. (A) Values: left $2(1)=2$, right $1^2+1=2$. Equal. True.
2. (B) Slopes: left $2$, right $2x=2$. Equal, and $f$ is continuous, so $f$ is differentiable. True.
3. (C) The common slope is 2, so $f'(1)=2$. True.
4. (D) $f'$ is $2$ on the left and $2x$ on the right. Its slopes are $0$ and $2$. They differ. False.

**Answer: (A,B,C)** *Check:* $y=2x$ is the tangent line to $y=x^2+1$ at $(1,2)$, so the join is smooth. But a line has no bend and a parabola does, so the second derivatives can't agree ✓. *Common mistake:* ticking (D) because "it joined smoothly". A smooth join tells you only about the first derivative.

**24.** *Type:* piecewise with unknown constants. *Method, and why:* two unknowns need two equations. The values give one and the slopes give the other. Both pieces are smooth, so comparing slopes is allowed.

1. Slopes at 1: left $2x=2$, right $a$. So $a=2$.
2. Values at 1: left $1+1=2$, right $a+b$. So $a+b=2$.
3. Put $a=2$ in: $b=0$.

**Answer: (A)** *Check:* the right piece is $2x$. At 1 its value is 2 and its slope is 2, the same as $x^2+1$ ✓. *Common mistake:* using only the values. (B) $(1,1)$ and (D) $(0,2)$ also give $a+b=2$, but their slopes are 1 and 0. Using only the slope leaves (C) $(2,1)$ open, but its value is 3.

**25.** *Type:* piecewise with unknown constants. *Method, and why:* two equations again. Start with the slope, because $a$ disappears when you differentiate, and you get $b$ at once.

1. Slopes at 1: left $2x+3=5$, right $b$. So $b=5$.
2. Values at 1: left $1+3+a=4+a$, right $b+2=7$.
3. $4+a=7$ gives $a=3$. Away from 1 both pieces are polynomials, so $f$ is differentiable for all $x$.

**Answer: 3** *Check:* with $a=3,\ b=5$: values $1+3+3=7$ and $5+2=7$ ✓. Slopes 5 and 5 ✓. *Common mistake:* giving $b=5$ as the answer. Read which letter is asked for.

**26.** *Type:* MSQ about $e^x|\sin x|$. *Method, and why:* test each property separately. For a "true for all $x$" claim, one bad point or one growing sequence is enough to reject it.

1. (A) $e^x$, $\sin x$ and the modulus are all continuous. Products and compositions of continuous functions are continuous. True.
2. (B) Test $x=0$. The quotient is $\frac{e^h|\sin h|}{h}$. It goes to $1$ from the right and $-1$ from the left. No derivative at 0. False.
3. (D) At $x=\frac\pi2+2n\pi$, $|\sin x|=1$ and $f=e^x$. This grows without limit as $n$ grows. Not bounded. False.
4. (C) A continuous periodic function repeats one finite stretch, so it must be bounded. $f$ is not bounded, so it is not periodic. False.

**Answer: (A)** *Check:* numbers: $f(\frac\pi2)=4.81$ and $f(\frac{3\pi}2)=111.3$. The humps of $|\sin x|$ repeat every $\pi$, but these heights do not ✓. *Common mistake:* ticking (C) because $|\sin x|$ is periodic. The growing factor $e^x$ destroys the repetition.

**27.** *Type:* count the corners of $k(x)|g(x)|$. *Method, and why:* corners can be only where $g=0$. Such a corner disappears only if $k=0$ at the same point. So find the zeros of $\cos x$ and look at the factor $e^x$.

1. $\cos x=0$ in $(0,2\pi)$ at $x=\frac\pi2$ and $x=\frac{3\pi}2$.
2. At both, the slope of $\cos x$ is $-\sin x=\mp1$, not 0. So $\cos x$ really crosses 0, and $|\cos x|$ has a corner.
3. $e^x$ is never 0, so it can't remove a corner. Both stay.

**Answer: 2** *Check:* at $\frac\pi2$ the slopes are $-e^{\pi/2}$ on the left and $+e^{\pi/2}$ on the right. They are different ✓. *Common mistake:* counting $0,\pi,2\pi$. Those are the zeros of $\sin x$, not of $\cos x$.

**28.** *Type:* modulus of a quadratic. *Method, and why:* solve inside $=0$, then make sure that each root is simple (the inside changes sign there). Only a sign change folds the graph into a corner.

1. $x^2-4=0$ gives $x=2$ and $x=-2$.
2. The slope of the inside is $2x$: $4$ at $x=2$ and $-4$ at $x=-2$. Neither is 0, so both roots are simple.
3. At $x=2$ the slope of $|x^2-4|$ goes from $-4$ to $4$. At $x=-2$ it also goes from $-4$ to $4$. Two corners.

**Answer: 2** *Check:* sketch the parabola and flip up the part between $-2$ and $2$. Two sharp points on the axis. At $x=0$ there is a smooth hill of height 4 ✓. *Common mistake:* counting $x=0$ as a third point because it is a turning point. The slope there is 0 from both sides, so it is smooth.

**29.** *Type:* modulus with a double root (a trap). *Method, and why:* factor the inside before counting. If the inside is a perfect square, it is never negative, and the modulus does nothing.

1. $x^2-2x+1=(x-1)^2$.
2. A square is never negative, so $|(x-1)^2|=(x-1)^2$.
3. This is a polynomial. It is differentiable everywhere, so the count is 0.

**Answer: 0** *Check:* at $x=1$ the slope of $(x-1)^2$ is $2(x-1)=0$ from both sides ✓. *Common mistake:* "the inside is 0 at $x=1$, so 1 corner". The inside touches 0 there but does not cross it, so nothing is folded.

**30.** *Type:* maximum of two curves. *Method, and why:* the max follows one curve, then changes to the other where they cross. Both curves are smooth, so only the crossings are suspects. At each crossing compare the two slopes.

1. Crossings: $x^2=2-x$, so $x^2+x-2=0$, so $(x+2)(x-1)=0$. This gives $x=-2$ and $x=1$.
2. At $x=1$: the slopes are $2x=2$ and $-1$. Different, so a corner.
3. At $x=-2$: the slopes are $2x=-4$ and $-1$. Different, so a corner.

**Answer: 2** *Check:* test which curve is on top. At $x=0$ the line is higher ($2>0$). At $x=-3$ and at $x=2$ the parabola is higher ($9>5$ and $4>0$). So the max does change curve at both points ✓. *Common mistake:* stopping at the crossing that is easy to see, $x=1$, and answering 1. A quadratic has two roots, so solve it fully.

**31.** *Type:* the mean value theorem for integrals. *Method, and why:* use its picture: area under the curve = average height times width. Because $f$ is continuous, it really takes its average height at some $\xi$.

1. The width of the interval is $b-a$.
2. $f$ is continuous on $[a,b]$, so it has a smallest value $m$ and a largest value $M$. The area lies between $m(b-a)$ and $M(b-a)$.
3. So $\frac{\text{area}}{b-a}$ lies between $m$ and $M$. A continuous function takes every value in between, so it equals $f(\xi)$ for some $\xi$.
4. Multiply back: $\int_a^bf(x)\thinspace dx=f(\xi)(b-a)$.

**Answer: (A)** *Check:* test every option with $f=x$ on $[1,2]$. The area is $1.5$. (A) $\xi\cdot1=1.5$ gives $\xi=1.5$, inside ✓. (C) $1\cdot(2-\xi)=1.5$ needs $\xi=0.5$, outside. (D) is 0, wrong. (B) $2(\xi-1)=1.5$ gives $\xi=1.75$, so test (B) again with $f=2-x$: there $f(2)=0$, but the area is $0.5$, so (B) fails.

**32.** *Type:* integral mean value theorem with numbers. *Method, and why:* find the area, divide by the width to get the average height, then solve $f(\xi)=$ that height. The condition holds: $x^2$ is continuous on $[0,3]$.

1. $\int_0^3x^2\thinspace dx=\left[\frac{x^3}3\right]_0^3=9$.
2. $9=3f(\xi)=3\xi^2$, so $\xi^2=3$.
3. $\xi=\pm\sqrt3$. Only $\sqrt3\approx1.73$ is in $[0,3]$.

**Answer: (C)** *Check:* $f(\sqrt3)=3$, and $3\times3=9$, the area ✓. *Common mistake:* choosing the midpoint $\frac32$, option (B). The midpoint rule is for **slopes** of a quadratic (Lagrange), not for its area.

**33.** *Type:* Lagrange's theorem in geometry words. *Method, and why:* "tangent parallel to the chord" means $f'(c)=$ slope of the chord. For any quadratic this $c$ is the midpoint, so you can answer in seconds and then confirm.

1. Conditions: a polynomial is continuous on $[1,3]$ and differentiable on $(1,3)$ ✓.
2. $f(1)=1-2+2=1$ and $f(3)=9-6+2=5$. Chord slope $=\frac{5-1}{3-1}=2$.
3. $f'(x)=2x-2=2$ gives $x=2$. It is inside $(1,3)$ ✓.

**Answer: (C)** *Check:* the midpoint of 1 and 3 is 2 ✓. *Common mistake:* setting $f'(x)=0$, which gives $x=1$, option (B). That finds a level tangent, but the chord is not level.

**34.** *Type:* Lagrange's theorem for a quadratic. *Method, and why:* for every quadratic the point is the midpoint of the interval, so no slope work is needed. (Reason: the slope of a quadratic changes at a steady rate, so its average is reached exactly half-way.)

1. Conditions: polynomial, so continuous on $[1,5]$ and differentiable inside ✓.
2. Midpoint: $c=\frac{1+5}2=3$.

**Answer: 3** *Check:* do it in full. $f(1)=2$ and $f(5)=10$, so the average slope is $\frac84=2$. $f'(3)=2\cdot3-4=2$ ✓. *Common mistake:* answering 2 from $2x-4=0$. That is Rolle's condition, but $f(1)\ne f(5)$.

**35.** *Type:* Lagrange's theorem for a cubic. *Method, and why:* average slope, then $f'(c)$ equal to it, then keep the root inside. The midpoint shortcut is only for quadratics, so do the full work.

1. Conditions: polynomial, continuous on $[1,4]$ and differentiable on $(1,4)$ ✓.
2. $f(4)=64+5=69$ and $f(1)=1+5=6$. Average slope $=\frac{69-6}{4-1}=\frac{63}3=21$.
3. $f'(c)=3c^2=21$, so $c^2=7$ and $c=\pm\sqrt7$.
4. $-\sqrt7$ is outside $(1,4)$. $\sqrt7=2.6458$ is inside. Rounded: 2.65.

**Answer: 2.65** *Check:* $3\times2.6458^2=21.0$ ✓. It is near the midpoint 2.5, as expected. *Common mistake:* answering 2.50 with the midpoint rule. The slope there is $3(6.25)=18.75$, not 21.

**36.** *Type:* Lagrange's theorem for a cubic. *Method, and why:* the same recipe: average slope, solve, keep the inside root.

1. Conditions: polynomial, so both hold on $[0,3]$ ✓.
2. $f(3)=27+6=33$ and $f(0)=0$. Average slope $=\frac{33}3=11$.
3. $f'(c)=3c^2+2=11$, so $3c^2=9$, $c^2=3$.
4. $c=\sqrt3=1.732$ is inside $(0,3)$. $-\sqrt3$ is not.

**Answer: 1.73** *Check:* $3(1.732)^2+2=9+2=11$ ✓. *Common mistake:* losing the $+2$ in $f'$. Then $3c^2=11$ gives 1.91, a wrong number.

**37.** *Type:* Rolle's theorem. *Method, and why:* Rolle needs three conditions. When they hold, solve $f'(c)=0$.

1. Conditions: a polynomial is continuous and differentiable ✓. $f(2)=4-10+6=0$ and $f(3)=9-15+6=0$, so the ends are equal ✓.
2. $f'(c)=2c-5=0$ gives $c=2.5$, which is inside $(2,3)$ ✓.

**Answer: 2.5** *Check:* 2 and 3 are the roots of the parabola, and its lowest point is half-way between them ✓.

**38.** *Type:* which condition of Rolle's theorem fails? *Method, and why:* test the three conditions one by one. The options are built from them.

1. (A) $f(-1)=1$ and $f(1)=1$. They are equal, so (A) is a false statement.
2. (B) $|x|$ is continuous everywhere, so (B) is a false statement.
3. (C) At $x=0$, inside $(-1,1)$, the slopes are $-1$ and $1$. There is no derivative there. This condition fails, so (C) is the reason.
4. (D) $f$ does have a minimum, 0 at $x=0$. Also, "has a minimum" is not a condition of Rolle's theorem.

**Answer: (C)** *Check:* does the conclusion fail too? The slope of $|x|$ is only ever $-1$ or $1$, never 0. So there is no $c$, which agrees with the theorem not applying ✓. *Common mistake:* mixing up "corner" with "break" and choosing (B). A corner has no jump.

**39.** *Type:* a limit that is a hidden derivative, with steps on both sides. *Method, and why:* subtract and add $f(3)$ on top. This makes two copies of the definition. It uses only the fact that $f'(3)$ exists, which is given.

1. Top: $f(3+h)-f(3-h)=[f(3+h)-f(3)]-[f(3-h)-f(3)]$.
2. First part: $\frac{f(3+h)-f(3)}h\to f'(3)=4$.
3. Second part: put $k=-h$. Then $\frac{f(3-h)-f(3)}h=\frac{f(3+k)-f(3)}{-k}\to-f'(3)=-4$.
4. Total: $4-(-4)=8$.

**Answer: 8** *Check:* choose an easy function with slope 4: $f=4x$. The quotient is $\frac{4(3+h)-4(3-h)}h=\frac{8h}h=8$ ✓. *Common mistake:* answering 4. The two points are $2h$ apart, but the bottom is only $h$, so the result doubles.

**40.** *Type:* a limit that is a hidden derivative, with a scaled step. *Method, and why:* make the bottom equal to the step inside $f$. The step is $2h$, so we need $2h$ below.

1. Multiply top and bottom by 2: $\frac{f(1+2h)-f(1)}h=2\cdot\frac{f(1+2h)-f(1)}{2h}$.
2. Let $k=2h$. As $h\to0$, $k\to0$ too. The fraction becomes $\frac{f(1+k)-f(1)}k\to f'(1)=5$.
3. The limit is $2\cdot5=10$.

**Answer: 10** *Check:* with $f=5x$: $\frac{5(1+2h)-5}h=\frac{10h}h=10$ ✓. *Common mistake:* answering 5, by treating $2h$ as if it were $h$.

## Level 3: GATE level

**41.** *Type:* piecewise with two unknown constants. *Method, and why:* values equal, then slopes equal. Both pieces are smooth near $x=1$ ($\ln x$ is fine for $x>0$), so comparing slopes is allowed. Then ask how many pairs $(a,b)$ solve both equations.

1. Values at 1: left $e^1=e$. Right $\ln1+a+b=a+b$. So $a+b=e$.
2. Slopes: left $(e^x)'=e^x$, which is $e$ at 1. Right $\frac1x+2ax+b$, which is $1+2a+b$ at 1. So $1+2a+b=e$.
3. Subtract the first equation from the second: $1+a=0$, so $a=-1$.
4. Then $b=e-a=e+1$.
5. Two independent equations gave exactly one pair. So the values are unique.

**Answer: (B)** *Check:* put them back: value $-1+(e+1)=e$ ✓, slope $1-2+(e+1)=e$ ✓. *Common mistake:* stopping after $a+b=e$ gives (C). That is only continuity. Test it with $a=0,\ b=e$: the right slope is $1+e$, not $e$.

**42.** *Type:* piecewise with two unknown constants. *Method, and why:* values, then slopes, at the joint 0. Near 0, $1+ax$ is close to 1, so the logarithm is smooth there and slopes may be compared.

1. Values at 0: left $e^0=1$. Right $\ln1+b=b$. So $b=1$.
2. Left slope: $(e^{2x})'=2e^{2x}$, which is $2$ at 0. The 2 comes from the chain rule.
3. Right slope: $\frac{a}{1+ax}$, which is $a$ at 0.
4. So $a=2$.

**Answer: (B)** *Check:* for small $x$, $e^{2x}\approx1+2x$ and $\ln(1+2x)+1\approx2x+1$. The same line ✓. *Common mistake:* losing the chain factor 2 gives $a=1$ and option (D). Mixing the order of the pair gives (A). Taking $e^0=0$ gives (C).

**43.** *Type:* piecewise with three unknowns. *Method, and why:* there are only two conditions (value and slope) for three letters. So expect that one letter stays free. Find which one.

1. Values at 0: left $\sin0=0$. Right $c$. So $c=0$.
2. Slopes at 0: left $\cos0=1$. Right $2ax+b$, which is $b$ at 0. So $b=1$.
3. The letter $a$ is multiplied by $x$ in the slope, so it disappears at 0. No condition falls on $a$.

**Answer: (C)** *Check:* take $a=100,\ b=1,\ c=0$: the quotient on the right is $\frac{100h^2+h}h=100h+1\to1$, the same as on the left ✓. *Common mistake:* also matching the second derivatives ($0$ and $2a$), which forces $a=0$ and gives (B). The question asks for only one derivative.

**44.** *Type:* MSQ, square of a max. *Method, and why:* remove the max first by writing two pieces. Then climb: $f$, $f'$, and the derivative of $f'$.

1. For $t\ge0$: $\max(0,t)=t$, so $f=t^2$. For $t<0$: $\max(0,t)=0$, so $f=0$.
2. (A) Values at 0: 0 and 0. Slopes at 0: $2t=0$ and $0$. Equal, so $f$ is differentiable. (A) is false.
3. $f'(t)=2t$ for $t\ge0$ and $0$ for $t<0$. That is $2\max(0,t)$.
4. (B) and (C): at 0, $f'$ has left limit 0, right limit 0 and value 0. So $f'$ is continuous. (B) is true and (C) is false.
5. (D) The slopes of $f'$ at 0 are $0$ on the left and $2$ on the right. They differ, so $f'$ is not differentiable. (D) is false.

**Answer: (B)** *Check:* by the definition, $\frac{f(h)}h$ is $h$ on the right and $0$ on the left; both go to 0, so $f'(0)=0$ ✓. *Common mistake:* ticking (D) too. "The derivative is continuous" does not mean "the derivative is differentiable".

**45.** *Type:* how many times is it differentiable? *Method, and why:* write two pieces, then compare one derivative after another at 0 until they differ.

1. $f=t^3$ for $t\ge0$ and $0$ for $t<0$. Values at 0 agree.
2. $f'$: $3t^2$ and $0$. Both 0 at $t=0$. So $f'(0)=0$ exists.
3. $f''$: $6t$ and $0$. Both 0 at $t=0$. So $f''(0)=0$ exists.
4. $f'''$: $6$ and $0$. They differ. So $f'''(0)$ does not exist.

**Answer: (C)** *Check:* $f''=6\max(0,t)$ is flat and then a ramp, so it has a corner at 0 ✓. *Common mistake:* copying the answer for the square, which stops one step earlier, gives (B). Each extra power gives one more derivative.

**46.** *Type:* highest derivative at a joint. *Method, and why:* climb again. Keep a small table of both sides at 0, so that no step is missed.

1. Values: $\sin0=0$ and $0$. Equal.
2. First: left $\cos x\to1$, right $1$. Equal. So $f'(0)=1$.
3. Second: left $-\sin x\to0$, right $0$. Equal. So $f''(0)=0$.
4. Third: left $-\cos x\to-1$, right $0$. Different. So $f'''(0)$ does not exist.

**Answer: (B)** *Check:* the series is $\sin x=x-\frac{x^3}6+\dots$ It agrees with $x$ up to the $x^2$ term. The first difference is in $x^3$, so the third derivative is the one that fails ✓. *Common mistake:* stopping at the first derivative because "the slopes match, finished", which gives (A). The question asks for the highest one.

**47.** *Type:* Lagrange's theorem, "at least at one point the slope is exactly". *Method, and why:* the theorem guarantees one slope value: the average slope. That number must be the answer.

1. Conditions: a polynomial is continuous on $[1,2]$ and differentiable on $(1,2)$ ✓.
2. $y(2)=5\cdot4+20=40$ and $y(1)=5+10=15$.
3. Average slope $=\frac{40-15}{2-1}=25$. So $y'=25$ at some inside point.

**Answer: (B)** *Check:* $y'=10x+10=25$ gives $x=1.5$, the midpoint ✓. For the other options: $y'$ runs from 20 to 30, but the ends $x=1$ and $x=2$ are not in the open interval. So 20 and 30 are never reached, and 35 is too big. *Common mistake:* putting an end point into $y'$, which gives 20 (A) or 30 (C).

**48.** *Type:* Lagrange's theorem. *Method, and why:* the guaranteed slope is the average slope. Take care with the width: here it is 2, not 1.

1. Conditions: polynomial, so both hold on $[1,3]$ ✓.
2. $y(3)=27+12=39$ and $y(1)=3+4=7$.
3. Average slope $=\frac{39-7}{3-1}=\frac{32}2=16$.

**Answer: (B)** *Check:* $y'=6x+4=16$ gives $x=2$, the midpoint ✓. On $(1,3)$, $y'$ stays between 10 and 22. So 8, 24 and 28 are impossible. *Common mistake:* forgetting to divide by the width gives 32. That is not in the options, which tells you to look again.

**49.** *Type:* Lagrange's theorem with two roots. *Method, and why:* average slope, solve $f'(c)=$ that slope, then reject any root that is not strictly inside. The last step decides this question.

1. Conditions: polynomial, so continuous on $[-1,1]$ and differentiable on $(-1,1)$ ✓.
2. $f(1)=1-1+1=1$. $f(-1)=1-1-1=-1$, because $(-1)^3=-1$.
3. Average slope $=\frac{1-(-1)}{1-(-1)}=\frac22=1$.
4. $f'(x)=3x^2-2x=1$, so $3x^2-2x-1=0$.
5. Factor: $(3x+1)(x-1)=0$, so $x=-\frac13$ or $x=1$.
6. $x=1$ is an end point, not inside. Keep $x=-\frac13$.

**Answer: (B)** *Check:* $f'(-\frac13)=3\cdot\frac19+\frac23=\frac13+\frac23=1$ ✓. *Common mistake:* a sign slip in the factoring gives $\frac13$, option (C). Test it: $f'(\frac13)=\frac13-\frac23=-\frac13\ne1$.

**50.** *Type:* Lagrange's theorem for a cubic. *Method, and why:* average slope, solve, keep the inside root. The midpoint rule does not work for cubics.

1. Conditions: polynomial, so both hold on $[0,2]$ ✓.
2. $f(2)=8-2=6$ and $f(0)=0$. Average slope $=\frac62=3$.
3. $f'(c)=3c^2-1=3$, so $3c^2=4$ and $c^2=\frac43$.
4. $c=\frac2{\sqrt3}=1.1547$ is inside $(0,2)$. The negative root is not.

**Answer: 1.15** *Check:* $3(1.1547)^2-1=4-1=3$ ✓. *Common mistake:* using the midpoint and answering 1.00. There the slope is $3-1=2$, not 3.

**51.** *Type:* a limit on the slope, "which inequality must be true". *Method, and why:* Lagrange's theorem works like a speed limit: change $\le$ (largest slope) $\times$ (distance). Start from $x=-1$, because that is the only point where $f$ is known.

1. $f$ is differentiable everywhere, so it is also continuous. The theorem applies between $-1$ and any other $x$ ✓.
2. $f(x)-f(-1)=f'(c)\thinspace(x-(-1))=f'(c)(x+1)$ for some $c$ in between.
3. Take sizes: $|f(x)-0|=|f'(c)|\thinspace|x+1|\le2|x+1|$.
4. A number is never bigger than its own size, so $f(x)\le|f(x)|\le2|x+1|$. At $x=-1$ both sides are 0, so it is fine there too.

**Answer: (B)** *Check:* kill the others with one allowed function, $f=2(x+1)$ (slope 2, and $f(-1)=0$). At $x=0$, $f=2$. (A) says $2\le\frac12$ ✗. (C) says $2\le0$ ✗. (D) says $2\le0$ ✗. *Common mistake:* measuring the distance from 0 gives (D). The distance must be from the known point $-1$, so it is $|x+1|$.

**52.** *Type:* slope bound, largest possible value. *Method, and why:* two parts are needed. First show that $f(2)$ can't be bigger than some number. Then show a function that reaches it. Without the second part, the bound might not be the true maximum.

1. $f$ is differentiable, so Lagrange's theorem applies on $[0,2]$ ✓.
2. $f(2)-f(0)=f'(c)(2-0)\le3\cdot2=6$.
3. So $f(2)\le1+6=7$.
4. $f=1+3x$ has $f(0)=1$, slope 3, and $f(2)=7$. So 7 is reached.

**Answer: 7** *Check:* think of speed: start at 1 and move at the top speed 3 for 2 seconds. You reach $1+6=7$ ✓. *Common mistake:* answering 6. That is the change; add the starting value 1.

**53.** *Type:* slope bound, smallest possible value. *Method, and why:* the slope is at least 2, so $f$ must climb at least 2 for each step to the right. Lagrange's theorem turns this into an exact inequality.

1. $f'$ exists on $[1,4]$, so $f$ is differentiable and continuous there. The theorem applies ✓.
2. $f(4)-f(1)=f'(c)(4-1)\ge2\cdot3=6$.
3. $f(4)\ge10+6=16$.
4. The line $f=10+2(x-1)$ has $f(1)=10$, slope 2, and $f(4)=16$. So 16 is reached.

**Answer: 16** *Check:* any steeper function ends higher. For example slope 3 gives $10+9=19>16$ ✓. *Common mistake:* using width 4 instead of $4-1=3$, which gives 18.

**54.** *Type:* oscillating function with $f(0)$ given separately. *Method, and why:* squeeze for continuity, and the definition for the derivative. The product rule can't be used at 0, because $\sin\frac1x$ is not defined there.

1. Continuity: $|\sin\frac1x|\le1$, so $-|x|\le x\sin\frac1x\le|x|$. Both ends go to 0, so $f(x)\to0=f(0)$. Continuous.
2. Quotient: $\frac{f(h)-f(0)}h=\frac{h\sin\frac1h}h=\sin\frac1h$.
3. Does this have a limit? At $h=\frac1{2n\pi+\pi/2}$ it is always 1. At $h=\frac1{2n\pi-\pi/2}$ it is always $-1$. Both lists go to 0.
4. Two different values, so there is no limit. $f'(0)$ does not exist.

**Answer: (B)** *Check:* sketch: the graph swings between the lines $y=x$ and $y=-x$. The lines pinch it to 0 (continuous), but the chord from the origin keeps swinging between slopes 1 and $-1$ ✓. *Common mistake:* cancelling $h$ and then writing $\sin\frac1h\to0$, because $h\to0$, which gives (A). In fact $\frac1h\to\infty$.

**55.** *Type:* oscillating function: $f'(0)$, and then the continuity of $f'$. *Method, and why:* two separate jobs. Find $f'(0)$ from the definition. Find $f'(x)$ for $x\ne0$ with the rules, and then look at its limit.

1. $f'(0)=\lim_{h\to0}\frac{h^2\sin\frac1h}h=\lim_{h\to0}h\sin\frac1h$.
2. $|h\sin\frac1h|\le|h|\to0$, so by squeeze $f'(0)=0$. It exists. So $f$ is also continuous, and (A) and (B) are false.
3. For $x\ne0$: product and chain rules give $f'(x)=2x\sin\frac1x+x^2\cos\frac1x\cdot\left(-\frac1{x^2}\right)=2x\sin\frac1x-\cos\frac1x$.
4. As $x\to0$ the first term goes to 0. But $\cos\frac1x$ keeps swinging between $-1$ and $1$, so $f'(x)$ has no limit.
5. For continuity we need $\lim_{x\to0}f'(x)=f'(0)=0$. There is no limit, so $f'$ is not continuous at 0. (D) is false.

**Answer: (C)** *Check:* at $x=\frac1{2n\pi}$, $f'(x)=0-1=-1$, however near 0 we go, but $f'(0)=0$ ✓. *Common mistake:* "$\lim f'(x)$ does not exist, so $f'(0)$ does not exist" gives (B). When the formula for $f'$ has no limit, that proves nothing about $f'(0)$. Use the definition.

**56.** *Type:* find the power that makes $f$ differentiable. *Method, and why:* use the definition from each side. The left side is all zeros, which fixes what the right side must equal.

1. Left: $f(h)=0$ for $h\le0$, so the left-hand derivative is 0.
2. Right: $\frac{f(h)-0}h=\frac{h^p\sin\frac1h}h=h^{p-1}\sin\frac1h$.
3. If $p>1$: $|h^{p-1}\sin\frac1h|\le h^{p-1}\to0$. The right side is 0, equal to the left. Differentiable.
4. If $p=1$: it is $\sin\frac1h$, which has no limit. Not differentiable.
5. If $p<1$: $h^{p-1}$ grows without limit while the sine keeps changing sign. No limit. Not differentiable.

**Answer: (B)** *Check:* two known cases: $p=1$ fails and $p=2$ works ✓. *Common mistake:* (A) $p>0$ is the condition for continuity. (D) $p>2$ is the condition for $f'$ to be continuous. (C) wrongly includes $p=1$.

**57.** *Type:* vertical tangent. *Method, and why:* check the value first, then use the definition at 0. The formula $\frac13x^{-2/3}$ can't be used at 0, because it would divide by 0.

1. Continuity: as $x\to0$ from either side, $\sqrt[3]x\to0=f(0)$. Continuous. (Cube roots of negative numbers are fine.)
2. Quotient: $\frac{h^{1/3}-0}h=h^{-2/3}=\frac1{(\sqrt[3]h)^2}$.
3. The bottom is a square that goes to 0, so the quotient goes to $+\infty$ from both sides. This is not a finite number, so $f'(0)$ does not exist.

**Answer: (B)** *Check:* at $h=0.001$ the quotient is $\frac{0.1}{0.001}=100$. At $h=0.000001$ it is $\frac{0.01}{0.000001}=10000$. It is growing ✓. *Common mistake:* "both sides agree, so it is differentiable" gives (A). They must agree on a **finite** number.

**58.** *Type:* MSQ, modulus mixed with sine and cosine. *Method, and why:* for $|x|\cdot k(x)$ with $k$ continuous, the quotient at 0 is $\frac{|h|}hk(h)$, which goes to $k(0)$ on the right and $-k(0)$ on the left. They agree only if $k(0)=0$. For the others, compare the pieces.

1. (A) $k=\sin x$ and $k(0)=0$. Both slopes are 0. Differentiable.
2. (B) $k=\cos x$ and $k(0)=1$. The slopes are $1$ and $-1$. Not differentiable.
3. (C) For $x>0$ it is $\sin x$, slope $\cos0=1$. For $x<0$ it is $\sin(-x)=-\sin x$, slope $-1$. Not differentiable.
4. (D) $\cos(-x)=\cos x$, so $\cos|x|=\cos x$ for all $x$. Differentiable, with slope 0.

**Answer: (A,D)** *Check:* near 0, $\sin x\approx x$ and $\cos x\approx1$. So (A) is like $x|x|$ (smooth), (B) and (C) are like $|x|$ (corner), and (D) is like $1-\frac{x^2}2$ (smooth) ✓. *Common mistake:* treating (C) and (D) in the same way. Cosine is even, so it hides the modulus. Sine is odd, so it doesn't.

**59.** *Type:* factor times modulus, count the corners. *Method, and why:* list the zeros of the inside, then check the outside factor at each one. A corner disappears where the factor is 0.

1. $x^2-3x+2=(x-1)(x-2)$. The suspects are $x=1$ and $x=2$, both simple roots.
2. At $x=1$: the factor is $x^2-1=0$. The corner is removed. Differentiable.
3. At $x=2$: the factor is $4-1=3\ne0$. The corner stays. Not differentiable.
4. Everywhere else the function is a polynomial near the point. So the count is 1.

**Answer: 1** *Check:* slopes at 2. On the right $|x^2-3x+2|$ has slope $2x-3=1$, on the left $-1$. Times 3: $3$ and $-3$. Different ✓. At 1 the quotient is $\frac{(2h+h^2)\cdot|h|\cdot|h-1|}h=(2+h)|h||h-1|\to0$ ✓. *Common mistake:* counting the zeros of the inside only and answering 2.

**60.** *Type:* modulus inside a modulus. *Method, and why:* list the suspects from both layers: the inner modulus fails at $x=0$, and the outer one can fail where $|x|-1=0$. Then test each.

1. Inner: $x=0$. Near 0, $|x|-1$ is negative, so the function is $1-|x|$. Its slopes are $+1$ on the left and $-1$ on the right. Corner.
2. Outer: $|x|=1$ gives $x=1$ and $x=-1$.
3. At $x=1$: left $1-x$ (slope $-1$), right $x-1$ (slope $+1$). Corner.
4. At $x=-1$: the function is even, so it is a mirror image. Corner.

**Answer: 3** *Check:* the sketch is a W shape: down to $(-1,0)$, up to $(0,1)$, down to $(1,0)$, up again. A W has three sharp points ✓. *Common mistake:* forgetting the middle point $x=0$ and answering 2.

**61.** *Type:* maximum of two curves. *Method, and why:* sine and cosine are smooth, so the max can fail only where they cross. Find the crossings and compare slopes.

1. $\sin x=\cos x$ means $\tan x=1$. (At a crossing $\cos x$ can't be 0, because then $\sin x=\pm1$.)
2. In $(0,2\pi)$: $x=\frac\pi4$ and $x=\frac{5\pi}4$.
3. At $\frac\pi4$: the slope of sine is $\cos\frac\pi4=\frac1{\sqrt2}$, and the slope of cosine is $-\sin\frac\pi4=-\frac1{\sqrt2}$. Different: corner.
4. At $\frac{5\pi}4$: the slopes are $-\frac1{\sqrt2}$ and $+\frac1{\sqrt2}$. Different: corner.

**Answer: 2** *Check:* which one is on top? At $x=0.1$ cosine, at $x=\frac\pi2$ sine, at $x=\frac{3\pi}2$ cosine ($0>-1$). So the max changes curve twice ✓. *Common mistake:* finding only $\frac\pi4$ and answering 1. Tangent repeats every $\pi$, so add $\pi$ and look again.

**62.** *Type:* hidden modulus. *Method, and why:* simplify first with $1-\cos2x=2\sin^2x$. Then remember that $\sqrt{t^2}=|t|$, not $t$. The modulus was hidden inside the root.

1. $\sqrt{1-\cos2x}=\sqrt{2\sin^2x}=\sqrt2\thinspace|\sin x|$.
2. Continuity: as $x\to0$ this goes to 0, and $f(0)=\sqrt{1-1}=0$. Continuous.
3. Slopes at 0: right $\sqrt2\cos0=\sqrt2$. Left $-\sqrt2$. Different, so not differentiable.

**Answer: (B)** *Check:* the function is a square root, so it is never negative, and it is 0 at $x=0$. At $x=\pm0.01$ both values are about $0.01414$: a V shape ✓. *Common mistake:* writing $\sqrt{\sin^2x}=\sin x$ gives a smooth function and option (A).

**63.** *Type:* definition at 0 with a modulus. *Method, and why:* use the definition. The $x$ on top cancels with $h$, and the modulus that remains is harmless. No splitting is needed.

1. $f(0)=\frac0{1+0}=0$.
2. $\frac{f(h)-f(0)}h=\frac1h\cdot\frac h{1+|h|}=\frac1{1+|h|}$.
3. As $h\to0$ from either side, $|h|\to0$. So $f'(0)=1$.

**Answer: (B)** *Check:* by pieces. Right: $\frac x{1+x}$ has slope $\frac1{(1+x)^2}=1$ at 0. Left: $\frac x{1-x}$ has slope $\frac1{(1-x)^2}=1$ at 0 ✓. *Common mistake:* "there is a modulus, so no derivative" gives (D). Always test it.

**64.** *Type:* definition at 0, leading to a standard limit. *Method, and why:* $f(0)$ is given separately, so use the definition. The extra $h$ below turns $\frac{1-\cos h}h$ into $\frac{1-\cos h}{h^2}$, which is a standard limit.

1. $\frac{f(h)-f(0)}h=\frac{\frac{1-\cos h}h-0}h=\frac{1-\cos h}{h^2}$.
2. Use $1-\cos h=2\sin^2\frac h2$: the quotient is $\frac{2\sin^2(h/2)}{h^2}=\frac12\left(\frac{\sin(h/2)}{h/2}\right)^2$.
3. $\frac{\sin t}t\to1$, so the limit is $\frac12$.

**Answer: 0.5** *Check:* the series $\cos x=1-\frac{x^2}2+\dots$ gives $f\approx\frac x2$ near 0, a line with slope $\frac12$ ✓. On the calculator at $h=0.1$: $\frac{1-\cos0.1}{0.01}\approx0.4996$ ✓. *Common mistake:* finding $\lim_{x\to0}f(x)=0$ and answering 0. That is the value of $f$, not its slope.

**65.** *Type:* modulus inside an exponent. *Method, and why:* the power $\frac1{|x|}+\frac1x$ is quite different on the two sides. So split it first, then use the definition on each side.

1. $x>0$: $\frac1{|x|}+\frac1x=\frac2x$, so $f=x\thinspace e^{-2/x}$.
2. $x<0$: $\frac1{|x|}=-\frac1x$, so the power is 0, and $f=x\cdot e^0=x$.
3. Continuity: on the right, $e^{-2/x}\to0$, so $f\to0$. On the left, $f=x\to0$. And $f(0)=0$. Continuous.
4. Right slope: $\frac{f(h)}h=e^{-2/h}\to0$, because $-\frac2h\to-\infty$.
5. Left slope: $\frac{f(h)}h=\frac hh=1$. $0\ne1$, so not differentiable.

**Answer: (B)** *Check:* at $h=0.1$ the right quotient is $e^{-20}$, almost 0. At $h=-0.1$ the left quotient is exactly 1 ✓. *Common mistake:* using $e^{-2/x}$ on both sides. For $x<0$ that would explode, and it would give (D).

**66.** *Type:* piecewise with constants and a modulus in the condition. *Method, and why:* first turn the modulus conditions into ordinary ones near $x=1$. Just below 1 we have $|x|<1$, and just above 1 we have $|x|\ge1$. There $x>0$, so $\frac1{|x|}=\frac1x$. Both pieces are smooth, so compare values and slopes.

1. Slopes at 1: left $2ax=2a$. Right $-\frac1{x^2}=-1$. So $a=-\frac12$.
2. Values at 1: left $a-b$, right $1$. So $a-b=1$.
3. $b=a-1=-\frac12-1=-\frac32$.

**Answer: (B)** *Check:* left value: $-\frac12+\frac32=1$ ✓. Left slope: $2(-\frac12)=-1$ ✓. Other options: (A) has $a-b=1$ but slope $2a=1$ ✗. (D) has $a-b=1$ but slope $-2$ ✗. *Common mistake:* reading the left piece as $ax^2+b$ gives $b=+\frac32$, option (C). There $a-b=-2\ne1$.

**67.** *Type:* a sum of terms with a modulus, find the condition. *Method, and why:* look at each term alone. A sum of differentiable terms is differentiable, so only the term with a corner needs its constant to be 0.

1. $a\sin x$ is smooth. No condition on $a$.
2. $c|x|^3$: the quotient at 0 is $\frac{c|h|^3}h=c\thinspace h|h|\to0$. Differentiable. No condition on $c$.
3. $b\thinspace e^{|x|}$: for $x>0$ it is $be^x$ with slope $b$ at 0. For $x<0$ it is $be^{-x}$ with slope $-b$.
4. The total slopes are $a+b$ on the right and $a-b$ on the left. They are equal only if $2b=0$, so $b=0$.

**Answer: (B)** *Check:* near 0, $e^{|x|}\approx1+|x|$, which has a corner like $|x|$ ✓. *Common mistake:* computing only the right slope $a+b$ and setting it to 0 gives (D). Try $a=1,\ b=-1$: the slopes are $0$ and $2$. Not equal.

**68.** *Type:* a functional equation. *Method, and why:* no formula for $f$ is given, so use the definition of $f'(5)$ and split $f(5+h)$ with the given rule. This uses exactly the two numbers in the question.

1. Find $f(0)$: put $x=5,\ y=0$. $f(5)=f(5)f(0)$, so $32=32f(0)$ and $f(0)=1$.
2. $f'(5)=\lim_{h\to0}\frac{f(5+h)-f(5)}h=\lim_{h\to0}\frac{f(5)f(h)-f(5)}h$.
3. Take out $f(5)$: $f(5)\cdot\lim_{h\to0}\frac{f(h)-1}h$.
4. Since $f(0)=1$, that limit is $\lim_{h\to0}\frac{f(h)-f(0)}h=f'(0)=\ln2$.
5. $f'(5)=32\ln2=32\times0.6931=22.18$.

**Answer: 22.18** *Check:* guess the function. $f=2^x$ obeys the rule, because $2^{x+y}=2^x2^y$. It has $f(5)=32$ ✓ and $f'(0)=\ln2$ ✓. Its derivative is $2^x\ln2$, which is $32\ln2$ at 5 ✓. *Common mistake:* answering $\ln2=0.69$, by taking $f'(5)=f'(0)$.

**69.** *Type:* derivative of an inverse function. *Method, and why:* solving $y=x^3+x$ for $x$ is hard. The rule $g'(b)=\frac1{f'(a)}$ with $f(a)=b$ avoids it. It is allowed because $f'(x)=3x^2+1>0$: $f$ always rises, so the inverse exists, and we never divide by 0.

1. Find $a$ with $f(a)=2$: $a^3+a=2$. Try $a=1$: $1+1=2$ ✓. So $g(2)=1$.
2. $f'(x)=3x^2+1$, so $f'(1)=4$.
3. $g'(2)=\frac1{f'(1)}=\frac14$.

**Answer: 0.25** *Check:* $f(1.01)=1.030301+1.01=2.040301$. So $y$ moves by about $0.0403$ when $x$ moves by $0.01$, and $\frac{0.01}{0.0403}\approx0.248$ ✓. *Common mistake:* using $x=2$ in $f'$: $\frac1{13}$. The 2 in $g'(2)$ is an **output** of $f$, not an input.

**70.** *Type:* a limit that hides a derivative. *Method, and why:* put $x=2$: the top is $2f(2)-2f(2)=0$, so the form is $\frac00$. We build $\frac{f(x)-f(2)}{x-2}$ by adding and subtracting $2f(2)$. This needs only $f'(2)$, which is given. L'Hospital is quicker to write, but it also needs $f'$ near 2 with a limit there.

1. Top: $xf(2)-2f(x)=xf(2)-2f(2)+2f(2)-2f(x)$.
2. Group: $=(x-2)f(2)-2\left(f(x)-f(2)\right)$.
3. Divide by $x-2$: $f(2)-2\cdot\frac{f(x)-f(2)}{x-2}$.
4. As $x\to2$ this goes to $f(2)-2f'(2)=3-2\cdot4=-5$.

**Answer: -5** *Check:* choose $f=4x-5$ (it has $f(2)=3$ and slope 4). The top is $3x-8x+10=-5(x-2)$. Divide by $x-2$: $-5$ ✓. *Common mistake:* differentiating $xf(2)$ as if $f(2)$ were a function. $f(2)=3$ is a constant, so the derivative of $xf(2)$ is just 3.

**71.** *Type:* Rolle's theorem. *Method, and why:* check the three conditions, then solve $f'(c)=0$. The exponential is never 0, so it can be divided out.

1. Conditions: $e^x$ and $\sin x$ are continuous and differentiable everywhere, so their product is too ✓. $f(0)=1\cdot0=0$ and $f(\pi)=e^\pi\cdot0=0$, equal ✓.
2. Product rule: $f'(x)=e^x\sin x+e^x\cos x=e^x(\sin x+\cos x)$.
3. $e^x\ne0$, so $\sin c+\cos c=0$, which gives $\tan c=-1$.
4. In $(0,\pi)$ tangent is negative only between $\frac\pi2$ and $\pi$. So $c=\pi-\frac\pi4=\frac{3\pi}4$.

**Answer: (C)** *Check:* $\sin\frac{3\pi}4+\cos\frac{3\pi}4=\frac1{\sqrt2}-\frac1{\sqrt2}=0$ ✓. *Common mistake:* losing the minus sign, $\tan c=1$, gives $\frac\pi4$ (A). Finding the peak of $\sin x$ alone gives $\frac\pi2$ (B).

**72.** *Type:* count the roots of $f'$. *Method, and why:* Rolle gives "at least" one root in each gap, and the degree gives "at most". Together they give an exact number, and nothing has to be expanded.

1. $f$ is a polynomial, so it is continuous and differentiable everywhere ✓. $f(1)=f(2)=f(3)=f(4)=0$, so the ends are equal on each gap ✓.
2. Rolle on $[1,2]$, $[2,3]$ and $[3,4]$ gives a root of $f'$ inside each. The gaps do not overlap, so these are at least 3 different roots.
3. $f$ has degree 4, so $f'$ has degree 3. A cubic has at most 3 real roots.
4. At least 3 and at most 3: exactly 3.

**Answer: 3** *Check:* the function is balanced about $x=2.5$. Put $u=x-2.5$: $f=(u^2-\frac14)(u^2-\frac94)$, so $f'=4u^3-5u=u(4u^2-5)$. Roots $u=0$ and $u=\pm\sqrt{1.25}\approx\pm1.118$: three real roots ✓. *Common mistake:* answering 4, the number of roots of $f$ itself.

**73.** *Type:* Lagrange's theorem for a logarithm. *Method, and why:* average slope, then $f'(c)=\frac1c$ equal to it. The midpoint rule is not allowed, because $\ln x$ is not a quadratic.

1. Conditions: $\ln x$ is continuous and differentiable for all $x>0$, so also on $[1,e]$ ✓.
2. Average slope $=\frac{\ln e-\ln1}{e-1}=\frac{1-0}{e-1}=\frac1{e-1}$.
3. $\frac1c=\frac1{e-1}$ gives $c=e-1\approx1.718$. It is between 1 and $2.718$ ✓.

**Answer: (A)** *Check:* $f'(1.718)=0.582$ and $\frac1{1.718}=0.582$ ✓. *Common mistake:* taking the midpoint $\frac{1+e}2\approx1.859$ gives (D). Its slope is $0.538$, not $0.582$.

**74.** *Type:* MSQ, check the conditions of Lagrange's theorem. *Method, and why:* no $c$ is asked for. Only test, for each function: continuous on $[-1,1]$? Differentiable on $(-1,1)$? The only suspicious point is 0.

1. (A) $x^3$ is a polynomial. Both conditions hold. Applies.
2. (B) $\frac1x$ is not defined at 0 and runs off to $\pm\infty$ there. Not continuous on $[-1,1]$. Does not apply.
3. (C) $|x|$ is continuous, but the slopes at 0 are $-1$ and $1$. Not differentiable inside. Does not apply.
4. (D) $x|x|$ is $x^2$ and $-x^2$. The values at 0 agree (0), and the slopes agree (0). Both conditions hold. Applies.

**Answer: (A,D)** *Check:* does a $c$ exist? (A): average slope 1, $3c^2=1$, $c=\pm0.577$ ✓. (D): average slope $\frac{1-(-1)}2=1$, $2|c|=1$, $c=\pm\frac12$ ✓. (B): average slope 1, but $-\frac1{c^2}$ is always negative, so none. (C): average slope 0, but the slope is only $\pm1$, so none. *Common mistake:* rejecting (D) because it contains a modulus.

**75.** *Type:* Cauchy's mean value theorem. *Method, and why:* two functions and a ratio of slopes. Use $\frac{f'(c)}{g'(c)}=\frac{f(b)-f(a)}{g(b)-g(a)}$, with the **same** $c$ above and below.

1. Conditions: both are polynomials, so they are continuous and differentiable ✓. $g'(x)=3x^2\ne0$ on $(1,2)$, so we never divide by 0 ✓.
2. Right side: $\frac{4-1}{8-1}=\frac37$.
3. Left side: $\frac{2c}{3c^2}=\frac2{3c}$. Cancelling $c$ is allowed because $c$ is not 0.
4. $\frac2{3c}=\frac37$, so $9c=14$ and $c=\frac{14}9=1.5556$. It is inside $(1,2)$ ✓.

**Answer: 1.56** *Check:* $\frac2{3\times1.5556}=0.4286$ and $\frac37=0.4286$ ✓. *Common mistake:* using Lagrange for each function separately. That gives two different points, $1.5$ and $1.53$, but Cauchy needs one common $c$.

**76.** *Type:* a corner in an electrical question. *Method, and why:* for a capacitor $i=C\frac{dv}{dt}$. So the current is the slope of the voltage times $C$. "Just before" and "just after" are the left and right slopes.

1. Just before 0: $v=-t$, so $\frac{dv}{dt}=-1$ and $i=2(-1)=-2$ A.
2. Just after 0: $v=t$, so $\frac{dv}{dt}=1$ and $i=2(1)=2$ A.

**Answer: (B)** *Check:* before 0 the voltage falls, so the capacitor gives charge back and the current is negative. After 0 it charges, and the current is positive ✓. *Common mistake:* forgetting to multiply by $C=2$ gives (D). Using $v(0)=0$ and saying "no voltage, so no current" gives (C). The current depends on the slope of $v$, not on its value.

**77.** *Type:* Rolle's theorem on a function that you build. *Method, and why:* the numbers $\frac a3,\frac b2,c$ are what you get when you integrate $ax^2+bx+c$ from 0 to 1. So take the antiderivative $F$ and use Rolle on it: a root of $F'$ is a root of the quadratic.

1. Let $F(x)=\frac{ax^3}3+\frac{bx^2}2+cx$. Then $F'(x)=ax^2+bx+c$.
2. $F(0)=0$. $F(1)=\frac a3+\frac b2+c=0$, which is given.
3. Conditions: $F$ is a polynomial, so it is continuous on $[0,1]$ and differentiable inside ✓. $F(0)=F(1)$ ✓.
4. Rolle: $F'(k)=0$ for some $k$ in $(0,1)$. So $ak^2+bk+c=0$: a root in $(0,1)$.

**Answer: (A)** *Check:* an example: $a=3,\ b=0,\ c=-1$ gives $1+0-1=0$ ✓. The equation $3x^2=1$ has the root $x=0.577$, in $(0,1)$ ✓. This one example already removes (B), (C) and (D). *Common mistake:* working with the discriminant $b^2-4ac$. It can say that the roots are real, but not where they are.

**78.** *Type:* theory, a derivative does not skip values (Darboux's theorem). *Method, and why:* a derivative takes every value between any two of its values, even if the derivative is not continuous. Here is the reason for the value 2, using a helper function. Then give each wrong option a counter-example.

1. (A) Let $g(x)=f(x)-2x$. Then $g'(0)=-1-2=-3<0$ and $g'(2)=3-2=1>0$.
2. $g$ is continuous on $[0,2]$, so it has a lowest point. It goes down when it leaves 0, and it comes up when it reaches 2. So the lowest point is not at an end; it is inside. There $g'(c)=0$, so $f'(c)=2$. True.
3. (B) False. Add to $x^2-x$ the extra term $x^2(x-2)^2(x-1)^2\sin\frac1{x-1}$, taken as 0 at $x=1$. The end slopes stay $-1$ and 3. The derivative exists at $x=1$ but swings near it, as with $x^2\sin\frac1x$. So $f'$ need not be continuous.
4. (C) False. $f=x^3-2x^2-x$ has $f'=3x^2-4x-1$, so $f'(0)=-1$ and $f'(2)=3$. But $f(2)=8-8-2=-2$ and $f(0)=0$.
5. (D) False. $f=x^2-x+10$ has the right end slopes, but its lowest value is $9.75$, so it is never 0.

**Answer: (A)** *Check:* with the simple example $f=x^2-x$: $f'=2x-1=2$ at $x=1.5$, inside $(0,2)$ ✓. *Common mistake:* thinking that (B) must be true because $f'$ takes all the middle values. The middle-value property does not need continuity.

**79.** *Type:* two variables, partial derivatives against continuity. *Method, and why:* find $f_x$ and $f_y$ at the origin from the definition, because the formula there is $\frac00$. Test continuity by coming in along different straight lines.

1. $f_x(0,0)=\lim_{h\to0}\frac{f(h,0)-f(0,0)}h$. Here $f(h,0)=\frac{h\cdot0}{h^2}=0$, so the limit is 0. It exists.
2. $f_y(0,0)$: in the same way $f(0,h)=0$, so $f_y=0$. It exists.
3. Along $y=x$: $f=\frac{x^2}{x^2+x^2}=\frac12$, which does not go to $f(0,0)=0$.
4. So there is no continuity at the origin.

**Answer: (B)** *Check:* along $y=mx$, $f=\frac{m}{1+m^2}$. For $m=0,1,2$ it is $0,\ 0.5,\ 0.4$: different values for different lines, so there is no limit ✓. *Common mistake:* carrying over the one-variable rule "derivative exists, so continuous" gives (A). $f_x$ and $f_y$ look only along the two axes and miss every other direction.

**80.** *Type:* inverse sine of an expression that reaches $\pm1$. *Method, and why:* $\sin^{-1}u$ has the derivative $\frac1{\sqrt{1-u^2}}$, which fails only at $u=\pm1$. So find where the inside is $\pm1$ and compare the slopes there.

1. $\frac{2x}{1+x^2}=1$ gives $x^2-2x+1=0$, so $x=1$. In the same way $-1$ is reached at $x=-1$.
2. $1-u^2=\frac{(1+x^2)^2-4x^2}{(1+x^2)^2}=\frac{(1-x^2)^2}{(1+x^2)^2}$. So $\sqrt{1-u^2}=\frac{|1-x^2|}{1+x^2}$. Keep the modulus.
3. $u'=\frac{2(1+x^2)-2x\cdot2x}{(1+x^2)^2}=\frac{2(1-x^2)}{(1+x^2)^2}$.
4. Chain rule: $y'=\frac{u'}{\sqrt{1-u^2}}=\frac2{1+x^2}\cdot\frac{1-x^2}{|1-x^2|}$.
5. The last fraction is $+1$ for $|x|<1$ and $-1$ for $|x|>1$. At $x=1$ the slope goes from $1$ to $-1$. At $x=-1$ it goes from $-1$ to $1$. Two corners.

**Answer: 2** *Check:* put $x=\tan\theta$: the inside is $\sin2\theta$. At $x=1$ the function reaches its top value $\frac\pi2$ with a sharp point, and at $x=-1$ its lowest value $-\frac\pi2$ ✓. *Common mistake:* writing $\sqrt{(1-x^2)^2}=1-x^2$, or $y=2\tan^{-1}x$ for all $x$. That holds only for $|x|\le1$, and it gives the answer 0.

## Level 4: Mixed test

**81.** *Type:* how many times is it differentiable? *Method, and why:* the power is even, but the sign changes at 0, so this is $x^3|x|$, not $x^4$. Climb the derivatives and compare both sides at 0.

1. Values at 0: 0 and 0.
2. $f'$: $4x^3$ on the right, $-4x^3$ on the left. Both 0 at $x=0$ ✓.
3. $f''$: $12x^2$ and $-12x^2$. Both 0 ✓.
4. $f'''$: $24x$ and $-24x$. Both 0 ✓. Together this is $24|x|$.
5. Fourth: $24$ and $-24$. They differ ✗.

**Answer: 3** *Check:* $24|x|$ is a V, so no further derivative exists at 0 ✓. *Common mistake:* "$x^4$ is a polynomial, so it can be differentiated for ever". The minus sign on the left breaks this.

**82.** *Type:* $e^{1/x}$ at 0. *Method, and why:* $\frac1x$ goes to $+\infty$ on the right and $-\infty$ on the left, so the two sides must be done separately. The factor $x$ cancels with $h$ in the definition.

1. Call the fraction $q(x)=\frac{e^{1/x}-1}{e^{1/x}+1}$, so $f=x\thinspace q(x)$.
2. Right: divide top and bottom by $e^{1/x}$: $q=\frac{1-e^{-1/x}}{1+e^{-1/x}}\to\frac{1-0}{1+0}=1$.
3. Left: $e^{1/x}\to0$, so $q\to\frac{0-1}{0+1}=-1$.
4. Continuity: $q$ stays between $-1$ and $1$, so $|f|\le|x|\to0=f(0)$. Continuous.
5. Derivative: $\frac{f(h)-0}h=q(h)$, which goes to $1$ on the right and $-1$ on the left. Not equal.

**Answer: (B)** *Check:* at $h=0.1$: $q=\frac{e^{10}-1}{e^{10}+1}\approx0.9999$. At $h=-0.1$: $\approx-0.9999$. So $f$ behaves like $|x|$ ✓. *Common mistake:* seeing two different limits of $q$ and calling $f$ discontinuous, (D). It is $q$ that jumps. The factor $x$ makes $f$ continuous.

**83.** *Type:* piecewise with unknown constants. *Method, and why:* slopes first, because $b$ disappears when you differentiate. Then values. Both pieces are smooth near 1.

1. Slopes at 1: $\frac ax=a$ on the right, $2x+1=3$ on the left. So $a=3$.
2. Values at 1: right $a\ln1+b=b$, because $\ln1=0$. Left $1+1=2$. So $b=2$.
3. $a+b=5$.

**Answer: 5** *Check:* with $3\ln x+2$: value 2 and slope 3 at $x=1$. The left piece has the same value and slope ✓. *Common mistake:* taking $\ln1=1$, which gives $a+b=2$ from the values. Remember that $\ln1=0$ and $\ln e=1$.

**84.** *Type:* a limit that is a hidden derivative. *Method, and why:* put $f(a)$ in the middle and make two copies of the definition. Only the existence of $f'(a)$ is needed.

1. Top: $[f(a+3h)-f(a)]-[f(a-2h)-f(a)]$.
2. $\frac{f(a+3h)-f(a)}h=3\cdot\frac{f(a+3h)-f(a)}{3h}\to3f'(a)$.
3. $\frac{f(a-2h)-f(a)}h=-2\cdot\frac{f(a-2h)-f(a)}{-2h}\to-2f'(a)$.
4. Total: $3f'(a)-(-2f'(a))=5f'(a)=5\cdot5=25$.

**Answer: 25** *Check:* with $f=5x$: $\frac{5(a+3h)-5(a-2h)}h=\frac{25h}h=25$ ✓. *Common mistake:* $3-2=1$, which gives 5. The two points lie on opposite sides of $a$, so the gaps add up.

**85.** *Type:* an inequality that forces $f'=0$. *Method, and why:* divide by $|x-y|$ to make a slope on the left. The square on the right leaves one factor that still goes to 0.

1. For $x\ne y$, divide by $|x-y|$: $\left|\frac{f(x)-f(y)}{x-y}\right|\le|x-y|$.
2. Let $x\to y$. The right side goes to 0, so by squeeze the slope goes to 0. So $f'(y)$ exists and is 0, for every $y$.
3. $f$ is differentiable everywhere, so Lagrange's theorem applies on $[0,10]$: $f(10)-f(0)=f'(c)\cdot10=0$.
4. $f(10)=f(0)=1$.

**Answer: 1** *Check:* without derivatives: cut $[0,10]$ into $n$ equal steps. Each step changes $f$ by at most $\left(\frac{10}n\right)^2$, so the total is at most $n\cdot\frac{100}{n^2}=\frac{100}n\to0$. So nothing changes ✓. *Common mistake:* putting $x=10,\ y=0$ directly. This gives only $|f(10)-1|\le100$, which is true but does not fix the value.

**86.** *Type:* Cauchy's mean value theorem. *Method, and why:* one common $c$ for two functions. Write both sides, and simplify the right side before you solve.

1. Conditions: $e^x$ and $e^{-x}$ are continuous and differentiable everywhere ✓. $g'(x)=-e^{-x}$ is never 0 ✓.
2. Left side: $\frac{f'(c)}{g'(c)}=\frac{e^c}{-e^{-c}}=-e^{2c}$.
3. Bottom of the right side: $e^{-b}-e^{-a}=\frac1{e^b}-\frac1{e^a}=\frac{e^a-e^b}{e^{a+b}}$.
4. Right side: $(e^b-e^a)\cdot\frac{e^{a+b}}{e^a-e^b}=-e^{a+b}$.
5. $-e^{2c}=-e^{a+b}$, so $2c=a+b$ and $c=\frac{a+b}2$.

**Answer: (B)** *Check:* $c$ must lie between $a$ and $b$ for every interval. The midpoint always does ✓. On $[-1,1]$, (A) is $\sqrt{-1}$, (C) divides by 0, and (D) is 2, which is outside. *Common mistake:* losing the minus sign of $(e^{-x})'$. Then one side is positive and the other negative, and there is no solution.

**87.** *Type:* integral mean value theorem. *Method, and why:* $f$ is continuous, so it takes its average value somewhere. The average is area divided by width. No formula for $f$ is needed.

1. Condition: $f$ is continuous on $[0,4]$ ✓.
2. Average $=\frac1{4-0}\int_0^4f(x)\thinspace dx=\frac{20}4=5$.
3. So $f(\xi)=5$ for some $\xi$ in $(0,4)$.

**Answer: 5** *Check:* if $f$ were always above 5, the area would be more than 20. If always below 5, less than 20. So a continuous $f$ must meet 5 ✓. *Common mistake:* answering 20, the area itself. An area is not a height.

**88.** *Type:* count the corners of $|\sin x|$. *Method, and why:* corners are at the zeros of $\sin x$, if its slope there is not 0. Then keep only the zeros inside the given open interval.

1. $\sin x=0$ at $x=n\pi$. The slope there is $\cos n\pi=\pm1\ne0$, so each zero is a corner.
2. The interval runs from about $-1.57$ to $7.85$.
3. Inside: $0$, $\pi=3.14$, $2\pi=6.28$. Outside: $-\pi=-3.14$ and $3\pi=9.42$.

**Answer: 3** *Check:* the interval has length $3\pi$, and the zeros come every $\pi$. So 3 zeros is reasonable ✓. *Common mistake:* counting the ends $-\frac\pi2$ and $\frac{5\pi}2$. There $|\sin x|=1$, a smooth top, and the interval is open anyway.

**89.** *Type:* MSQ, theory. *Method, and why:* for "always true" you need a proof, and for "false" one counter-example is enough. Keep $|x|$ and $x^2\sin\frac1x$ ready as test functions.

1. (A) True. $f(x)-f(a)=\frac{f(x)-f(a)}{x-a}(x-a)\to f'(a)\cdot0=0$. So $\lim_{x\to a}f(x)=f(a)$.
2. (B) True. It is (A) said backwards: if $f'(a)$ did exist, (A) would make $f$ continuous. But it is not continuous. So $f'(a)$ can't exist.
3. (C) False. $f=x^2\sin\frac1x$ with $f(0)=0$ has $f'(0)=0$. But $f'(x)=2x\sin\frac1x-\cos\frac1x$ has no limit at 0.
4. (D) False. $|x|$ is continuous at 0 and has no derivative there.

**Answer: (A,B)** *Check:* keep the order in mind: $f'$ continuous ⟹ $f$ differentiable ⟹ $f$ continuous. The arrows go only one way. (C) and (D) both try to go against an arrow ✓. *Common mistake:* ticking (C) because it is true for all everyday functions. "Always" includes the strange ones.

**90.** *Type:* second derivative at a joint. *Method, and why:* $x^2|x|$ is $|x|^3$. Differentiate the pieces two times and compare at 0 each time.

1. $f=x^3$ for $x\ge0$ and $-x^3$ for $x<0$.
2. $f'=3x^2$ and $-3x^2$. Both 0 at 0, so $f'(0)=0$. Together $f'=3x|x|$.
3. $f''(0)=\lim_{h\to0}\frac{f'(h)-f'(0)}h=\lim_{h\to0}\frac{3h|h|}h=\lim_{h\to0}3|h|=0$.

**Answer: (A)** *Check:* by pieces, $f''=6x$ and $-6x$, both 0 at $x=0$ ✓. *Common mistake:* going one derivative too far. $6$ and $-6$ belong to $f'''$. That leads to (B), (C), or "they differ", (D).

**91.** *Type:* definition at 0 with a very fast exponential. *Method, and why:* $f(0)$ is given separately, so use the definition. Then put $u=\frac1h$ to turn the unclear form $\frac00$ into "exponential against power", where the exponential wins.

1. $\frac{f(h)-f(0)}h=\frac{e^{-1/h^2}}h$. As $h\to0$ this is $\frac00$.
2. Put $u=\frac1h$. Then it is $u\thinspace e^{-u^2}=\frac u{e^{u^2}}$, with $u\to+\infty$ or $u\to-\infty$.
3. This is $\frac\infty\infty$ in size, so L'Hospital is allowed: $\frac1{2u\thinspace e^{u^2}}\to0$ on both sides.
4. So $f'(0)=0$.

**Answer: (A)** *Check:* at $h=0.2$: $\frac{e^{-25}}{0.2}\approx7\times10^{-11}$, almost 0 ✓. Also $f$ is even and has a derivative at 0, so the slope there must be 0 ✓. *Common mistake:* "dividing by $h\to0$ gives $\infty$", option (C). The top goes to 0 far faster than $h$.

**92.** *Type:* Lagrange's theorem for a general quadratic. *Method, and why:* the letters $p,q,r$ must cancel, because the question expects a number. The result is the midpoint. Here is the proof, so that you can trust the shortcut.

1. Conditions: a polynomial is continuous and differentiable ✓.
2. $f(8)-f(2)=p(64-4)+q(8-2)=60p+6q$. The $r$ cancels.
3. Average slope: $\frac{60p+6q}6=10p+q$.
4. $f'(c)=2pc+q=10p+q$, so $2pc=10p$. Since $p\ne0$, divide: $c=5$. It is inside $(2,8)$ ✓.

**Answer: 5** *Check:* midpoint: $\frac{2+8}2=5$ ✓. With $f=x^2$: average slope $\frac{64-4}6=10=2\cdot5$ ✓. *Common mistake:* answering $-\frac q{2p}$, the turning point. That comes from $f'=0$, but the average slope here is not 0.

**93.** *Type:* count the corners of a sum of moduli. *Method, and why:* one suspect for each modulus, where its inside is 0. If all the points are different, no corner can cancel another.

1. $2x-1=0$ gives $x=\frac12$. $|x|$ gives $x=0$. $x+3=0$ gives $x=-3$.
2. At each point only one term has a corner and the other two are smooth. So each corner stays.
3. Three different points: 3 corners.

**Answer: 3** *Check:* slopes on each stretch. $x<-3$: $-2-1-1=-4$. $-3<x<0$: $-2-1+1=-2$. $0<x<\frac12$: $-2+1+1=0$. $x>\frac12$: $4$. The slope changes 3 times ✓.

**94.** *Type:* factor times modulus. *Method, and why:* look at the factor at the corner. The corner is at $x=1$, so what matters is the factor's value at 1, not at 0.

1. Continuity: $x$ and $|x-1|$ are continuous, so their product is continuous.
2. Quotient at 1: $f(1)=0$, so it is $\frac{(1+h)|h|}h$.
3. Right ($h>0$): $1+h\to1$. Left ($h<0$): $-(1+h)\to-1$. Not equal.

**Answer: (B)** *Check:* by pieces: right $x^2-x$ has slope $2x-1=1$ at 1. Left $x-x^2$ has slope $1-2x=-1$ ✓. *Common mistake:* remembering "$x$ times a modulus is smooth" from $x|x|$ gives (A). There the factor is 0 at the corner. Here it is 1.

**95.** *Type:* an inequality from Lagrange's theorem. *Method, and why:* a difference of two values of the same function suggests Lagrange. The slope of sine is a cosine, and its size is at most 1.

1. $\sin x$ is continuous and differentiable everywhere, so the theorem holds between $a$ and $b$ (for $a\ne b$) ✓.
2. $\sin a-\sin b=\cos c\cdot(a-b)$ for some $c$ in between.
3. Take sizes: $|\sin a-\sin b|=|\cos c|\thinspace|a-b|\le1\cdot|a-b|$.
4. If $a=b$, both sides are 0, so it is still true.

**Answer: (A)** *Check:* kill the others with $a=0.1,\ b=0$. The left side is $0.0998$. (B) gives $0.05$, too small. (C) gives $|0.9950-1|=0.005$, too small. (D) gives $0.005$, too small. (A) gives $0.1$ ✓. *Common mistake:* testing only far-apart numbers such as $a=\pi,\ b=0$, where every option passes. Test close numbers too.

**96.** *Type:* extremum at a cusp. *Method, and why:* read $\frac45$ as "fifth root, then 4th power". An even power is never negative, which gives the minimum. Then use the definition for the slope.

1. $f=\left(\sqrt[5]{x-2}\right)^4\ge0$, and it is 0 only at $x=2$. So there is a minimum at 2.
2. Quotient: $\frac{f(2+h)-f(2)}h=\frac{h^{4/5}}h=h^{-1/5}=\frac1{\sqrt[5]h}$.
3. As $h\to0^+$ it goes to $+\infty$. As $h\to0^-$ it goes to $-\infty$. So $f'(2)$ does not exist.

**Answer: (B)** *Check:* $f(1)=1$ and $f(3)=1$, both above $f(2)=0$ ✓. $f'(x)=\frac4{5(x-2)^{1/5}}$ divides by 0 at 2 ✓. *Common mistake:* "minimum, so $f'=0$" gives (A). $f'=0$ is needed only when $f'$ exists.

**97.** *Type:* smallest value of a sum of moduli. *Method, and why:* read $|x-1|$ as the distance from $x$ to 1, and $|x-3|$ as the distance from $x$ to 3. The sum of two distances is smallest when $x$ lies between the two points. No calculus is needed.

1. For $1\le x\le3$: the sum is $(x-1)+(3-x)=2$. It is constant.
2. For $x>3$: $(x-1)+(x-3)=2x-4$, which is more than 2.
3. For $x<1$: $(1-x)+(3-x)=4-2x$, which is more than 2.

**Answer: 2** *Check:* $x=2$ gives $1+1=2$. $x=0$ gives $1+3=4$. $x=4$ gives $3+1=4$ ✓. *Common mistake:* making both terms 0 at once and answering 0. They are 0 at different points. Setting $f'=0$ finds the whole flat part, so do not look for a single point only.

**98.** *Type:* greatest integer plus a modulus. *Method, and why:* list the suspects from both parts: $[x]$ jumps at whole numbers, and $|x-1|$ has a corner at 1. Count **points**, not reasons. Test continuity first.

1. In $(0,3)$ the whole numbers are 1 and 2. The points 0 and 3 are not included.
2. At $x=1$: left limit $0+0=0$, value $1+0=1$. A jump, so not continuous and not differentiable. The corner of $|x-1|$ is at this same point, so count it once.
3. At $x=2$: left limit $1+1=2$, value $2+1=3$. A jump, so not differentiable.
4. Everywhere else $[x]$ is constant and $|x-1|$ is a straight line, so $f$ is differentiable. Total 2.

**Answer: 2** *Check:* the pieces are: $(0,1)$: $1-x$; $[1,2)$: $1+(x-1)=x$; $[2,3)$: $2+(x-1)=x+1$. Three smooth pieces, with two breaks between them ✓. *Common mistake:* answering 3, by counting the jump at 1 and the corner at 1 separately.

**99.** *Type:* Lagrange's theorem for a root function. *Method, and why:* average slope, then $f'(c)$ equal to it. The midpoint rule is only for quadratics.

1. Conditions: $\sqrt x$ is continuous on $[4,9]$ and differentiable there, because $x>0$ ✓.
2. Average slope $=\frac{3-2}{9-4}=\frac15$.
3. $f'(c)=\frac1{2\sqrt c}=\frac15$, so $2\sqrt c=5$ and $\sqrt c=2.5$.
4. $c=6.25$, which is inside $(4,9)$ ✓.

**Answer: 6.25** *Check:* $\frac1{2\sqrt{6.25}}=\frac15$ ✓. *Common mistake:* the midpoint gives $6.5$. Another slip is to stop at $\sqrt c=2.5$ and answer 2.5, which is not even in the interval.

**100.** *Type:* derivative of an integral, then one more. *Method, and why:* no need to work out the integral. The fundamental theorem says that $F'(x)$ is the function inside, evaluated at $x$. It holds because $|t-1|$ is continuous.

1. $|t-1|$ is continuous for all $t$, so $F'(x)=|x-1|$ for all $x$. At $x=1$, $F'(1)=0$ exists. So $F$ is differentiable and continuous there, and (A) and (B) are false.
2. $F''(1)$ is the derivative of $|x-1|$ at 1. The slopes are $-1$ on the left and $1$ on the right. It does not exist, so (D) is false.

**Answer: (C)** *Check:* work it out. For $x\le1$: $F=x-\frac{x^2}2$. For $x\ge1$: $F=\frac12+\frac{(x-1)^2}2$. At 1: values $\frac12,\frac12$ ✓; slopes $0,0$ ✓; second derivatives $-1$ and $1$ ✗. *Common mistake:* passing the corner of $|t-1|$ straight on to $F$ gives (B). Integrating makes a function one step smoother.
