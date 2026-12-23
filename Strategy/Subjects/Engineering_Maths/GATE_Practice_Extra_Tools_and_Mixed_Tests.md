# GATE practice: extra tools and two mixed tests (65 questions)

This file goes with **Chapter 13** of `Limits_Continuity_Differentiability_From_Zero.md`. Answers and methods are at the end: **try first, then check**.

**Full worked solutions** to all 65 questions are in the last part, *Full solutions*. Read a solution only after you have tried the question.

| Part | Questions | What it trains |
|---|---|---|
| A. Chapter 13 practice | 1-25 (13 GATE PYQs, 12 new) | Taylor series, special derivatives, partial derivatives, two variables |
| B. Mixed test 1 | 26-45 (new) | **Spotting the type yourself.** Limits, continuity and differentiability are mixed. |
| C. Mixed test 2 | 46-65 (new) | The same, one week later |

**Why mixed tests?** In the 100-question sets you already know the topic from the file name. In the exam nobody tells you. So before solving each question, write two things next to it: the **type** (limit form, find the constant, count the breaks, mean value theorem...) and the **method** (substitute, factor, compare both sides, use the definition, test a counter-example...).

**Rules for Parts B and C:** 45 minutes each, no notes, only the GATE on-screen calculator. Q.1-8 of each test carry 1 mark and the other 12 carry 2 marks: 32 marks in total. A wrong MCQ loses $\frac13$ (1 mark) or $\frac23$ (2 marks). MSQ and NAT have no negative marks, and an MSQ gets marks only if **all** the correct options and no wrong one are chosen.

| Marks out of 32 | Meaning |
|---|---|
| 27 or more | Exam-ready |
| 20 to 26 | Redo the wrong ones after 3 days |
| below 20 | Re-read Chapter 3 and Chapter 13, then try again |

MCQ = one correct option. MSQ = one or more correct. NAT = type a number.


---

## Part A: Chapter 13 practice

About 60 to 75 minutes. Do it after reading Chapter 13.

**1.** Consider a function $f(x,y,z)$ given by $f(x,y,z)=(x^2+y^2-2z^2)(y^2+z^2)$. The partial derivative of this function with respect to $x$ at the point $x=2$, $y=1$ and $z=3$ is ______. *(EE 2017 Set 2, Q.18; 1 mark, NAT)*

**2.** Which of the following functions would have only odd powers of $x$ in its Taylor series expansion about the point $x=0$? *(EC 2008, Q.5; 1 mark, MCQ)*

(A) $\sin(x^3)$ &emsp; (B) $\sin(x^2)$ &emsp; (C) $\cos(x^3)$ &emsp; (D) $\cos(x^2)$

**3.** In the Taylor series expansion of $e^x$ about $x=2$, the coefficient of $(x-2)^4$ is *(ME 2008, Q.1; 1 mark, MCQ)*

(A) $\frac1{4!}$ &emsp; (B) $\frac{2^4}{4!}$ &emsp; (C) $\frac{e^2}{4!}$ &emsp; (D) $\frac{e^4}{4!}$

**4.** Let $f(x)=e^{-|x|}$, where $x$ is real. The value of $\dfrac{df}{dx}$ at $x=-1$ is *(CH 2022, Q.13; 1 mark, MCQ)*

(A) $-e$ &emsp; (B) $e$ &emsp; (C) $\frac1e$ &emsp; (D) $-\frac1e$

**5.** The first non-zero term in the Taylor series expansion of $(1-x)-e^{-x}$ about $x=0$ is *(CH 2024, Q.11; 1 mark, MCQ)*

(A) $1$ &emsp; (B) $-1$ &emsp; (C) $\frac{x^{2}}{2}$ &emsp; (D) $-\frac{x^{2}}{2}$

**6.** The partial derivative of the function $f(x,y,z)=e^{1-x\cos y}+xze^{-1/(1+y^2)}$ with respect to $x$ at the point $(1,0,e)$ is *(EC 2020, Q.3; 1 mark, MCQ)*

(A) $-1$ &emsp; (B) $0$ &emsp; (C) $1$ &emsp; (D) $e^{-1}$

**7.** Taylor series expansion of $f(x)=\displaystyle\int_0^xe^{-t^2/2}\thinspace dt$ around $x=0$ has the form $f(x)=a_0+a_1x+a_2x^2+\dots$ The coefficient $a_2$ (correct to two decimal places) is equal to ______. *(EC 2018, Q.24; 1 mark, NAT)*

**8.** The derivative of $\sin^{-1}\left(\dfrac{2x}{1+x^2}\right)$ at $x=\dfrac12$ is ______. *(New; 1 mark, NAT)*

**9.** In the Taylor series expansion of $\exp(x)+\sin(x)$ about the point $x=\pi$, the coefficient of $(x-\pi)^2$ is *(EC 2008, Q.28; 2 marks, MCQ)*

(A) $\exp(\pi)$ &emsp; (B) $0.5\exp(\pi)$ &emsp; (C) $\exp(\pi)+1$ &emsp; (D) $\exp(\pi)-1$

**10.** The Taylor series expansion of $\dfrac{\sin x}{x-\pi}$ at $x=\pi$ is given by *(EC 2009, Q.22; 2 marks, MCQ)*

(A) $1+\frac{(x-\pi)^2}{3!}+\dots$ &emsp; (B) $-1-\frac{(x-\pi)^2}{3!}+\dots$ &emsp; (C) $1-\frac{(x-\pi)^2}{3!}+\dots$ &emsp; (D) $-1+\frac{(x-\pi)^2}{3!}+\dots$

**11.** The Taylor series expansion of $3\sin x+2\cos x$ is *(EC 2014 Set 1, Q.26; 2 marks, MCQ)*

(A) $2+3x-x^2-\frac{x^3}2+\dots$ &emsp; (B) $2-3x+x^2-\frac{x^3}2+\dots$ &emsp; (C) $2+3x+x^2+\frac{x^3}2+\dots$ &emsp; (D) $2-3x-x^2+\frac{x^3}2+\dots$

**12.** The contour on the x-y plane, where the partial derivative of $x^2+y^2$ with respect to $y$ is equal to the partial derivative of $6y+4x$ with respect to $x$, is *(EC 2015 Set 3, Q.12; 1 mark, MCQ)*

(A) $y=2$ &emsp; (B) $x=2$ &emsp; (C) $x+y=4$ &emsp; (D) $x-y=0$

**13.** A particle moves along a curve whose parametric equations are: $x=t^3+2t$, $y=-3e^{-2t}$ and $z=2\sin(5t)$, where $x$, $y$ and $z$ show variations of the distance covered by the particle (in cm) with time $t$ (in s). The magnitude of the acceleration of the particle (in cm/s²) at $t=0$ is ______. *(CE 2014 Set 1, Q.28; 2 marks, NAT)*

**14.** If $y=x^x$ ($x>0$), then $\dfrac{dy}{dx}$ at $x=e$ is *(New; 1 mark, MCQ)*

(A) $e^e$ &emsp; (B) $2e^e$ &emsp; (C) $e^{e+1}$ &emsp; (D) $3e^e$

**15.** For the curve $x^3+y^3=6xy$, the slope of the tangent at the point $(3,3)$ is ______. *(New; 1 mark, NAT)*

**16.** If $x=t-\sin t$ and $y=1-\cos t$, then $\dfrac{d^2y}{dx^2}$ at $t=\pi$ is *(New; 2 marks, MCQ)*

(A) $0$ &emsp; (B) $-\frac{1}{4}$ &emsp; (C) $\frac{1}{4}$ &emsp; (D) $-\frac{1}{2}$

**17.** If $f(x)=\tan^{-1}x$, then the fifth derivative $f^{(5)}(0)$ is ______. *(New; 2 marks, NAT)*

**18.** If $f(x)=x^2e^x$, then the tenth derivative $f^{(10)}(0)$ is ______. *(New; 2 marks, NAT)*

**19.** $\displaystyle\lim_{h\to0}\frac{\ln(3+2h)-2\ln3+\ln(3-2h)}{h^2}$ equals *(New; 2 marks, MCQ)*

(A) $-\frac{4}{9}$ &emsp; (B) $-\frac{1}{9}$ &emsp; (C) $\frac{4}{9}$ &emsp; (D) $0$

**20.** $\displaystyle\lim_{x\to0}\frac{\sin^{-1}x-\tan^{-1}x}{x^3}$ equals ______. *(New; 2 marks, NAT)*

**21.** If $u=\dfrac{x^3+y^3}{x-y}$, then $x\dfrac{\partial u}{\partial x}+y\dfrac{\partial u}{\partial y}$ at $(2,1)$ is ______. *(New; 2 marks, NAT)*

**22.** Let $(x,y)\in\mathbb{R}^2$. The rate of change of the real valued function $V(x,y)=x^2+x+y^2+1$ at the origin in the direction of the point $(1,2)$ is ______ (round off to the nearest integer). *(EE 2025, Q.53; 2 marks, NAT)*

**23.** Let $f(x,y)=\dfrac{xy}{x^2+y^2}$ for $(x,y)\ne(0,0)$ and $f(0,0)=0$. At the origin, which statements are true? *(New; 2 marks, MSQ)*

- (A) $f_x$ and $f_y$ both exist and are 0
- (B) $f$ is continuous
- (C) $f$ is not differentiable
- (D) $f$ tends to $\frac12$ along the line $y=x$

**24.** Let $f(x,y)=\sqrt{|xy|}$. At the origin, which statements are true? *(New; 2 marks, MSQ)*

(A) $f$ is not continuous &emsp; (B) $f_x=f_y=0$ &emsp; (C) $f$ is differentiable &emsp; (D) $f$ is continuous but not differentiable

**25.** The slant asymptote of $y=\dfrac{2x^2+3x+1}{x-1}$ is *(New; 2 marks, MCQ)*

(A) $y=2x$ &emsp; (B) $y=2x+3$ &emsp; (C) $y=2x+5$ &emsp; (D) $y=2x-1$


---

## Part B: Mixed test 1

45 minutes, 32 marks.

**26.** $\displaystyle\lim_{x\to0}\frac{e^{3x}-\cos2x}{\sin x}$ equals *(1 mark, MCQ)*

(A) $1$ &emsp; (B) $5$ &emsp; (C) $3$ &emsp; (D) $0$

**27.** $f(x)=\dfrac{\sqrt{4+x}-2}x$ for $x\ne0$ and $f(0)=k$. If $f$ is continuous at 0, $k=$ ______. *(1 mark, NAT)*

**28.** Which of these functions are differentiable at $x=0$? *(1 mark, MSQ)*

(A) $x|x|$ &emsp; (B) $|\sin x|$ &emsp; (C) $|x|^{3/2}$ &emsp; (D) $\sin|x|$

**29.** $\displaystyle\lim_{x\to\infty}\left(x\sin\frac1x+\frac{\sin x}x\right)$ equals *(1 mark, MCQ)*

(A) $0$ &emsp; (B) $1$ &emsp; (C) $2$ &emsp; (D) does not exist

**30.** The number of points in $(0,3)$ where $f(x)=[x]+|x-1.5|$ is not differentiable is ______. ($[\ ]$ is the greatest integer.) *(1 mark, NAT)*

**31.** $f$ is continuous on $[0,1]$ with $f(0)=1$ and $f(1)=0$. Which statements **must** be true? *(1 mark, MSQ)*

- (A) $f$ is decreasing on $[0,1]$
- (B) $f(c)=\frac12$ for some $c$ in $(0,1)$
- (C) $f(c)=c$ for some $c$ in $(0,1)$
- (D) $f$ is differentiable at some point of $(0,1)$

**32.** $\displaystyle\lim_{x\to0}(1+2\sin x)^{3/x}$ equals *(1 mark, MCQ)*

(A) $e^{2}$ &emsp; (B) $e^{3}$ &emsp; (C) $e^{6}$ &emsp; (D) $1$

**33.** The value of $c$ in Lagrange's mean value theorem for $f(x)=x+\dfrac4x$ on $[1,4]$ is ______. *(1 mark, NAT)*

**34.** Which of these limits exist (as finite numbers)? ($[\ ]$ is the greatest integer.) *(2 marks, MSQ)*

- (A) $\displaystyle\lim_{x\to0}\frac{|x|}x$
- (B) $\displaystyle\lim_{x\to0}x\sin\frac1{x^2}$
- (C) $\displaystyle\lim_{x\to0}e^{-1/x^2}$
- (D) $\displaystyle\lim_{x\to0}[x^2]$

**35.** $f(x)=ax^2+b$ for $x\le1$ and $f(x)=\ln x+3x$ for $x>1$. If $f$ is differentiable at $x=1$, then $3a+b=$ ______. *(2 marks, NAT)*

**36.** $\displaystyle\lim_{x\to0}\frac{\int_0^x\sin(t^2)\thinspace dt}{x^3}$ equals *(2 marks, MCQ)*

(A) $0$ &emsp; (B) $\frac{1}{3}$ &emsp; (C) $1$ &emsp; (D) $\frac{1}{6}$

**37.** Let $f(x)=x^2\sin\dfrac1x$ for $x\ne0$ and $f(0)=0$. Which statements are true? *(2 marks, MSQ)*

(A) $f$ is continuous at 0 &emsp; (B) $f'(x)$ is continuous at 0 &emsp; (C) $f'(0)=0$ &emsp; (D) $|f(x)|\le x^2$ for every $x$

**38.** $\displaystyle\lim_{n\to\infty}\sum_{k=1}^n\frac{k^2}{n^3+k^3}$ equals ______ (round off to 2 decimal places). *(2 marks, NAT)*

**39.** Let $p(x)=x^3-3x+1$. Which statements are true? *(2 marks, MSQ)*

(A) $p$ has exactly one positive root &emsp; (B) $p$ has a root in $(0,1)$ &emsp; (C) $p$ has exactly three real roots &emsp; (D) $p'$ has a root in $(0,2)$

**40.** $\displaystyle\lim_{x\to0}\frac{\tan x-\sin x}{x^2\ln(1+x)}$ equals *(2 marks, MCQ)*

(A) $\frac{1}{2}$ &emsp; (B) $\frac{1}{6}$ &emsp; (C) $\frac{1}{3}$ &emsp; (D) $0$

**41.** $\displaystyle\lim_{x\to\infty}\left(\sqrt{x^2+5x}-\sqrt{x^2-3x}\right)$ equals ______. *(2 marks, NAT)*

**42.** Let $f(x,y)=\dfrac{x^2y}{x^2+y^2}$ for $(x,y)\ne(0,0)$ and $f(0,0)=0$. At the origin, which statements are true? *(2 marks, MSQ)*

(A) $f$ is differentiable &emsp; (B) $f$ is continuous &emsp; (C) $f_x=0$ &emsp; (D) $f_y=0$

**43.** The number of points where $f(x)=\left|x^2-4|x|+3\right|$ is not differentiable is *(2 marks, MCQ)*

(A) $3$ &emsp; (B) $4$ &emsp; (C) $5$ &emsp; (D) $6$

**44.** If $f(x)=\cos2x$, then $\displaystyle\lim_{h\to0}\frac{f(3h)-2f(0)+f(-3h)}{h^2}$ is ______. *(2 marks, NAT)*

**45.** If $\displaystyle\lim_{x\to0}\frac{ax+b\sin x}{x^3}=1$, which statements are true? *(2 marks, MSQ)*

(A) $a+b=0$ &emsp; (B) $b=6$ &emsp; (C) $a=6$ &emsp; (D) $ab=-36$


---

## Part C: Mixed test 2

45 minutes, 32 marks. Take it at least one week after Test 1.

**46.** $\displaystyle\lim_{x\to1}\frac{x^5-1}{x^3-1}$ equals *(1 mark, MCQ)*

(A) $1$ &emsp; (B) $\frac{5}{3}$ &emsp; (C) $\frac{3}{5}$ &emsp; (D) $2$

**47.** Which of these functions are **discontinuous** at $x=2$? ($[\ ]$ is the greatest integer; $\operatorname{sgn}0=0$.) *(1 mark, MSQ)*

- (A) $[x]$
- (B) $|x-2|$
- (C) $\frac{x^2-4}{x-2}$ for $x\ne2$, and 4 at $x=2$
- (D) $\operatorname{sgn}(x-2)$

**48.** If $f(x)=|x^3-3x|$, then $f'(1.5)=$ ______. *(1 mark, NAT)*

**49.** $\displaystyle\lim_{x\to0^+}x^{\sin x}$ equals *(1 mark, MCQ)*

(A) $0$ &emsp; (B) $e$ &emsp; (C) $1$ &emsp; (D) does not exist

**50.** The number of real $x$ at which $f(x)=\dfrac1{\ln|x|}$ is not continuous is ______. ($f$ is not continuous where it is not defined.) *(1 mark, NAT)*

**51.** $f$ is differentiable for all real $x$ and $f(0)=f(2)=5$. Which statements **must** be true? *(1 mark, MSQ)*

- (A) $f'(c)=0$ for some $c$ in $(0,2)$
- (B) $f'$ is continuous
- (C) $f(x)=5$ for some $x$ in $(0,2)$
- (D) the average value of $f'$ over $[0,2]$, that is $\frac{f(2)-f(0)}2$, is 0

**52.** $\displaystyle\lim_{x\to0}\frac{\sin5x-\sin3x}{\tan x}$ equals ______. *(1 mark, NAT)*

**53.** In the Taylor series of $\ln x$ about $x=1$, the coefficient of $(x-1)^2$ is *(1 mark, MCQ)*

(A) $\frac{1}{2}$ &emsp; (B) $-1$ &emsp; (C) $1$ &emsp; (D) $-\frac{1}{2}$

**54.** $\displaystyle\lim_{x\to\infty}\left(\frac{x+3}{x-1}\right)^{x+2}$ equals *(2 marks, MCQ)*

(A) $e^{2}$ &emsp; (B) $e^{4}$ &emsp; (C) $e^{3}$ &emsp; (D) $1$

**55.** Let $f(x)=\max(x,x^2)$ for all real $x$. Which statements are true? *(2 marks, MSQ)*

- (A) $f$ is differentiable at $x=1$
- (B) $f$ is continuous everywhere
- (C) $f$ is not differentiable at exactly two points
- (D) the smallest value of $f$ is 0

**56.** $f(x)=\dfrac{1-\cos kx}{x\sin x}$ for $x\ne0$ and $f(0)=8$. If $f$ is continuous at 0 and $k>0$, then $k=$ ______. *(2 marks, NAT)*

**57.** Which of these limits are equal to $e$? *(2 marks, MSQ)*

- (A) $\displaystyle\lim_{x\to\infty}\left(1+\frac1x\right)^x$
- (B) $\displaystyle\lim_{x\to\infty}\left(1+\frac1{x^2}\right)^x$
- (C) $\displaystyle\lim_{x\to0}(1+x)^{1/x}$
- (D) $\displaystyle\lim_{x\to1}x^{1/(x-1)}$

**58.** $\displaystyle\lim_{x\to0}\frac{x\cos x-\sin x}{x^2\sin x}$ equals ______ (round off to 2 decimal places). *(2 marks, NAT)*

**59.** Let $f(x)=x^3+2x-1$ and let $g$ be its inverse function. Then $g'(2)$ equals *(2 marks, MCQ)*

(A) $\frac{1}{14}$ &emsp; (B) $\frac{1}{5}$ &emsp; (C) $5$ &emsp; (D) $14$

**60.** Let $f(x,y)=\dfrac{xy}{\sqrt{x^2+y^2}}$ for $(x,y)\ne(0,0)$ and $f(0,0)=0$. At the origin, which statements are true? *(2 marks, MSQ)*

- (A) $f$ is continuous
- (B) $f_x$ exists and is 0
- (C) $f$ is differentiable
- (D) along every straight line through the origin, $f\to0$

**61.** $\displaystyle\lim_{n\to\infty}\frac{\sqrt1+\sqrt2+\dots+\sqrt n}{n\sqrt n}$ equals ______ (round off to 2 decimal places). *(2 marks, NAT)*

**62.** A function satisfies $|f(x)-f(y)|\le(x-y)^2$ for all real $x,y$, and $f(0)=3$. Then $f(5)$ equals *(2 marks, MCQ)*

(A) $0$ &emsp; (B) $3$ &emsp; (C) $28$ &emsp; (D) $8$

**63.** $f(x)=x^2$ for rational $x$ and $f(x)=2x-1$ for irrational $x$. Which statements are true? *(2 marks, MSQ)*

(A) $f$ is continuous at $x=0$ &emsp; (B) $f$ is continuous at $x=1$ &emsp; (C) $f'(1)=2$ &emsp; (D) $f$ is discontinuous at every $x\ne1$

**64.** $\displaystyle\lim_{x\to0}\frac{\int_0^{x^2}e^t\thinspace dt}{1-\cos x}$ equals ______. *(2 marks, NAT)*

**65.** Which statements are true? ($[\ ]$ is the greatest integer.) *(2 marks, MSQ)*

- (A) $\displaystyle\lim_{x\to\infty}\left(\sqrt{x^2+x}-x\right)=\frac12$
- (B) $\displaystyle\lim_{x\to-\infty}\left(\sqrt{x^2+x}+x\right)=-\frac12$
- (C) $\displaystyle\lim_{x\to\infty}\frac{[x]}x$ does not exist
- (D) $\displaystyle\lim_{x\to\infty}\frac{3x+\cos x}x=3$


---

# Quick answer key

For fast marking. The method for each question is in the next part.

| | | | | |
|---|---|---|---|---|
| 1: **40** | 2: **A** | 3: **C** | 4: **C** | 5: **D** |
| 6: **B** | 7: **0** | 8: **1.6** | 9: **B** | 10: **D** |
| 11: **A** | 12: **A** | 13: **12** | 14: **B** | 15: **-1** |
| 16: **B** | 17: **24** | 18: **90** | 19: **A** | 20: **0.5** |
| 21: **18** | 22: **0** | 23: **A,C,D** | 24: **B,D** | 25: **C** |
| 26: **C** | 27: **0.25** | 28: **A,C** | 29: **B** | 30: **3** |
| 31: **B,C** | 32: **C** | 33: **2** | 34: **B,C,D** | 35: **7** |
| 36: **B** | 37: **A,C,D** | 38: $0.23$ ≈ **0.231** | 39: **B,C,D** | 40: **A** |
| 41: **4** | 42: **B,C,D** | 43: **C** | 44: **-36** | 45: **A,C,D** |
| 46: **B** | 47: **A,D** | 48: **-3.75** | 49: **C** | 50: **3** |
| 51: **A,D** | 52: **2** | 53: **D** | 54: **B** | 55: **B,C,D** |
| 56: **4** | 57: **A,C,D** | 58: $-0.33$ ≈ **-0.333** | 59: **B** | 60: **A,B,D** |
| 61: $0.67$ ≈ **0.667** | 62: **B** | 63: **B,C,D** | 64: **2** | 65: **A,B,D** |

---

# Answers and methods

✓ in the Source column means the answer matches the **official GATE key** printed in the paper PDF. The papers for 2007-2011, 2013 and 2022-2026 have no key in the repo, so those answers rest on two separate solutions that agree. The new questions were also checked by computer where that is possible.


## Part A: Chapter 13 practice

| Q | Answer | Method | Source |
|---|---|---|---|
| 1 | **$40$** | Freeze $y,z$. The second bracket is then just the number $1+9=10$. $f_x=2x\cdot10=40$. | EE 2017 Set 2, Q.18 ✓ |
| 2 | **(A)** $\sin(x^3)$ | Only odd powers = odd function. $\sin((-x)^3)=-\sin(x^3)$. The other three are even. | EC 2008, Q.5 |
| 3 | **(C)** $\frac{e^2}{4!}$ | Put $x=2+h$: $e^x=e^2\cdot e^h$, and $e^h$ has $\frac{h^4}{4!}$. | ME 2008, Q.1 |
| 4 | **(C)** $\frac1e$ | Remove the modulus first: near $-1$, $\vert x\vert =-x$, so $f=e^x$ and $f'=e^{-1}$. | CH 2022, Q.13 |
| 5 | **(D)** $-\frac{x^{2}}{2}$ | $e^{-x}=1-x+\frac{x^2}2-\dots$ The first two terms cancel; $-\frac{x^2}2$ is left. | CH 2024, Q.11 |
| 6 | **(B)** $0$ | Put $y=0$, $z=e$ **before** differentiating: $f=e^{1-x}+x\cdot e\cdot e^{-1}=e^{1-x}+x$. $f_x=-e^{1-x}+1=0$ at $x=1$. | EC 2020, Q.3 ✓ |
| 7 | **$0$** | An even function inside, integrated from 0, gives an odd function. Odd functions have no $x^2$ term. | EC 2018, Q.24 ✓ |
| 8 | **$1.6$** | Put $x=\tan\theta$: it becomes $\sin^{-1}(\sin2\theta)=2\tan^{-1}x$. Derivative $\frac2{1+x^2}=\frac2{1.25}$. | New |
| 9 | **(B)** $0.5\exp(\pi)$ | $x=\pi+h$: $e^\pi e^h-\sin h$. $h^2$ comes only from $e^h$: $\frac{e^\pi}2$. | EC 2008, Q.28 |
| 10 | **(D)** $-1+\frac{(x-\pi)^2}{3!}+\dots$ | $x=\pi+h$: $\frac{\sin(\pi+h)}h=-\frac{\sin h}h=-1+\frac{h^2}{3!}$. | EC 2009, Q.22 |
| 11 | **(A)** $2+3x-x^2-\frac{x^3}2+\dots$ | $3(x-\frac{x^3}6)+2(1-\frac{x^2}2)$. Fast: the $x$ term is $+3x$ and the $x^2$ term is $-x^2$; only (A). | EC 2014 Set 1, Q.26 ✓ |
| 12 | **(A)** $y=2$ | $\partial_y(x^2+y^2)=2y$ and $\partial_x(6y+4x)=4$. $2y=4$. | EC 2015 Set 3, Q.12 ✓ |
| 13 | **$12$** | Second derivatives at 0: $6t=0$, $-12e^{-2t}=-12$, $-50\sin5t=0$. Size $\sqrt{0+144+0}$. | CE 2014 Set 1, Q.28 ✓ |
| 14 | **(B)** $2e^e$ | $\ln y=x\ln x$, so $\frac{y'}y=\ln x+1=2$. **Trap:** $x\cdot x^{x-1}$ $=e^e$ is wrong: the power rule needs a fixed power. | New |
| 15 | **$-1$** | Differentiate as it stands: $3x^2+3y^2y'=6y+6xy'$. At $(3,3)$: $27+27y'=18+18y'$. *Shortcut:* swapping $x,y$ changes nothing, so on $y=x$ the slope is $-1$. | New |
| 16 | **(B)** $-\frac{1}{4}$ | $\frac{dy}{dx}=\frac{\sin t}{1-\cos t}=\cot\frac t2$. Its $t$-derivative $-\frac12\csc^2\frac t2=-\frac12$. Divide by $\frac{dx}{dt}=2$ **again**: $-\frac14$. | New |
| 17 | **$24$** | Don't differentiate 5 times. $\tan^{-1}x=x-\frac{x^3}3+\frac{x^5}5$. $f^{(5)}(0)=5!\times\frac15$. | New |
| 18 | **$90$** | Coefficient of $x^{10}$ in $x^2e^x$ is $\frac1{8!}$. Times $10!$: $10\times9$. | New |
| 19 | **(A)** $-\frac{4}{9}$ | Second-derivative pattern with step $2h$: $4f''(3)$, $f=\ln x$, $f''=-\frac19$. | New |
| 20 | **$0.5$** | $(x+\frac{x^3}6)-(x-\frac{x^3}3)=\frac{x^3}2$. | New |
| 21 | **$18$** | Replace $x,y$ by $tx,ty$: $u$ becomes $t^2u$, so degree 2. Euler: answer $2u=2\times9$. | New |
| 22 | **$0$** | Gradient at origin $(1,0)$. Unit direction $\frac{(1,2)}{\sqrt5}$. Dot product $\frac1{\sqrt5}=0.447$, which rounds to 0. **Trap:** without the unit vector you get 1. | EE 2025, Q.53 |
| 23 | **(A, C, D)** | On the axes $f=0$, so both partials are 0. Along $y=x$, $f=\frac12\ne0$: not continuous, so not differentiable. **Partials can exist even where $f$ is broken.** | New |
| 24 | **(B, D)** | $\vert xy\vert \to0$: continuous. On the axes $f=0$: partials 0. Test: $\frac{\sqrt{\vert hk\vert}}{\sqrt{h^2+k^2}}$ along $k=h$ is $\frac1{\sqrt2}\ne0$: not differentiable. | New |
| 25 | **(C)** $y=2x+5$ | Divide: $2x^2+3x+1=(x-1)(2x+5)+6$. The leftover $\frac6{x-1}\to0$. | New |

## Part B: Mixed test 1

| Q | Answer | Method | Source |
|---|---|---|---|
| 26 | **(C)** $3$ | Add and subtract 1: $\frac{e^{3x}-1}{\sin x}+\frac{1-\cos2x}{\sin x}\to3+0$. | New |
| 27 | **$0.25$** | Conjugate: $\frac x{x(\sqrt{4+x}+2)}\to\frac14$. | New |
| 28 | **(A, C)** | $\frac{f(h)}h$: $\vert h\vert \to0$ ✓; $\pm1$ ✗; $\pm\vert h\vert ^{1/2}\to0$ ✓; $\pm1$ ✗. | New |
| 29 | **(B)** $1$ | $t=\frac1x$: first part $\frac{\sin t}t\to1$. Second part is squeezed to 0. | New |
| 30 | **$3$** | $[x]$ jumps at 1 and 2; the modulus has a corner at 1.5. | New |
| 31 | **(B, C)** | (B) IVT. (C) Use IVT on $g=f(x)-x$: $g(0)=1$, $g(1)=-1$. (A) It may go up and down. (D) Continuous functions with no derivative anywhere exist. | New |
| 32 | **(C)** $e^{6}$ | $1^\infty$: $e^{\lim\frac3x\cdot2\sin x}=e^6$. | New |
| 33 | **$2$** | $f(1)=f(4)=5$, so $f'(c)=1-\frac4{c^2}=0$. $c=2$ ($-2$ is outside). | New |
| 34 | **(B, C, D)** | (A) $-1$ and 1. (B) squeezed to 0. (C) $e^{-\infty}=0$ from both sides. (D) $x^2$ is slightly above 0 on both sides, so $[x^2]=0$. | New |
| 35 | **$7$** | Values: $a+b=3$. Slopes: $2a=1+3$, so $a=2$, $b=1$. | New |
| 36 | **(B)** $\frac{1}{3}$ | L'Hospital with Leibniz: $\frac{\sin x^2}{3x^2}\to\frac13$. | New |
| 37 | **(A, C, D)** | $\vert \sin\vert \le1$ gives (D), and then (A). $\frac{f(h)}h=h\sin\frac1h\to0$. But $f'=2x\sin\frac1x-\cos\frac1x$ keeps swinging. | New |
| 38 | **$0.23$** | Take $\frac1n$ out: $\frac1n\sum\frac{(k/n)^2}{1+(k/n)^3}\to\int_0^1\frac{x^2}{1+x^3}dx=\frac13\ln2$. | New |
| 39 | **(B, C, D)** | $p(-2)=-1$, $p(0)=1$, $p(1)=-1$, $p(2)=3$: three sign changes, so three roots, two of them positive. $p'(1)=0$. | New |
| 40 | **(A)** $\frac{1}{2}$ | Top $\approx\frac{x^3}2$, bottom $\approx x^3$. | New |
| 41 | **$4$** | Subtract and add $x$: $\frac52-(-\frac32)=4$. | New |
| 42 | **(B, C, D)** | $\vert f\vert \le\vert y\vert \to0$: continuous. $f=0$ on both axes: partials 0. Test $\frac{f(h,k)}{\sqrt{h^2+k^2}}$ on $k=h>0$: $\frac{h/2}{\sqrt2h}\ne0$: not differentiable. | New |
| 43 | **(C)** $5$ | Zeros: $\vert x\vert =1,3$ gives $\pm1,\pm3$ (4 corners). The inner $\vert x\vert$ gives one more at 0. | New |
| 44 | **$-36$** | Second-derivative pattern with step $3h$: $9f''(0)=9\times(-4)$. | New |
| 45 | **(A, C, D)** | $ax+b(x-\frac{x^3}6)$: the $x$ term must vanish, $a+b=0$; and $-\frac b6=1$, so $b=-6$, $a=6$. | New |

## Part C: Mixed test 2

| Q | Answer | Method | Source |
|---|---|---|---|
| 46 | **(B)** $\frac{5}{3}$ | $\frac mn=\frac53$. | New |
| 47 | **(A, D)** | (A) jumps from 1 to 2. (D) jumps from $-1$ to 1. (C) the limit is 4, equal to the value. | New |
| 48 | **$-3.75$** | Find the sign first: $3.375-4.5<0$, so near 1.5 $f=3x-x^3$ and $f'=3-3(2.25)$. | New |
| 49 | **(C)** $1$ | $0^0$: $e^{\sin x\ln x}$, and $\sin x\ln x\approx x\ln x\to0$. | New |
| 50 | **$3$** | $\ln\vert x\vert =0$ at $\pm1$, and $\ln0$ doesn't exist: $x=-1,0,1$. | New |
| 51 | **(A, D)** | (A) Rolle. (D) $\frac{5-5}2$. (B) fails for $x^2\sin\frac1x$ types. (C) fails for $5+x(2-x)$. | New |
| 52 | **$2$** | Split: $5-3$. | New |
| 53 | **(D)** $-\frac{1}{2}$ | $x=1+h$: $\ln(1+h)=h-\frac{h^2}2$. | New |
| 54 | **(B)** $e^{4}$ | Base $-1=\frac4{x-1}$. Times $(x+2)$: 4. | New |
| 55 | **(B, C, D)** | $x^2$ is bigger outside $(0,1)$, $x$ inside. Slopes at 0: 0 and 1. At 1: 1 and 2. Two corners. The lowest point is $f(0)=0$. | New |
| 56 | **$4$** | $\frac{k^2x^2/2}{x^2}=\frac{k^2}2=8$. | New |
| 57 | **(A, C, D)** | Power × (base − 1): 1, $\frac1x\to0$ (so the limit is 1), 1, 1. | New |
| 58 | **$-0.33$** | Top: $(x-\frac{x^3}2)-(x-\frac{x^3}6)=-\frac{x^3}3$. Bottom $x^3$. | New |
| 59 | **(B)** $\frac{1}{5}$ | $f(a)=2$ gives $a=1$. $g'(2)=\frac1{f'(1)}=\frac15$. **Trap:** $\frac1{f'(2)}=\frac1{14}$. | New |
| 60 | **(A, B, D)** | $x=r\cos\theta$, $y=r\sin\theta$: $f=r\cos\theta\sin\theta\to0$. On the $x$-axis $f=0$. Test: $\frac fr=\cos\theta\sin\theta$ depends on $\theta$: not differentiable. | New |
| 61 | **$0.67$** | $\frac1n\sum\sqrt{\frac kn}\to\int_0^1\sqrt x\thinspace dx=\frac23$. | New |
| 62 | **(B)** $3$ | Divide by $\vert x-y\vert$: $\left\vert \frac{f(x)-f(y)}{x-y}\right\vert \le\vert x-y\vert \to0$. So $f'=0$ everywhere: $f$ is constant. | New |
| 63 | **(B, C, D)** | Set the rules equal: $x^2=2x-1$ gives only $x=1$. There both rules also have slope 2. | New |
| 64 | **$2$** | The integral is $e^{x^2}-1\approx x^2$. Bottom $\frac{x^2}2$. | New |
| 65 | **(A, B, D)** | (B) Put $x=-t$: $\sqrt{t^2-t}-t\to-\frac12$. (C) $x-1<[x]\le x$ squeezes it to 1. (D) $\frac{\cos x}x\to0$. | New |

---

# Full solutions

Read a solution **only after you have tried the question**. Each one has the same four parts: what type it is, why this method, the steps, and a check. If you got the question right, still read the *Method* and *Check* lines, because they show how to be faster and safer.

## Part A: Chapter 13 practice

**1.** *Type:* partial derivative at a given point. *Method, and why:* $y$ and $z$ are frozen when we differentiate with respect to $x$. A frozen letter is just a number, so we may put $y=1$, $z=3$ in **before** differentiating. This is shorter than using the product rule on two brackets.

1. Second bracket: $y^2+z^2=1+9=10$.
2. First bracket: $x^2+y^2-2z^2=x^2+1-18=x^2-17$. Keep $x$ as a letter, because we still have to differentiate with respect to it.
3. So along this line $f=10(x^2-17)=10x^2-170$.
4. Differentiate: $f_x=20x$.
5. Only now put $x=2$: $f_x=40$.

**Answer: $40$** *Check:* use points near $x=2$. $\frac{f(2.01)-f(1.99)}{0.02}=\frac{10(4.0401-3.9601)}{0.02}=\frac{0.8}{0.02}=40$. *Common mistake:* putting $x=2$ in at the start too. Then $f$ is a plain number and its derivative looks like 0.

**2.** *Type:* odd and even functions. *Method, and why:* a series with only odd powers changes sign when $x$ becomes $-x$, because $(-x)^{\text{odd}}=-x^{\text{odd}}$. So we look for the odd function. No series has to be written.

1. (A) $\sin((-x)^3)=\sin(-x^3)=-\sin(x^3)$. The sign changes, so it is odd. Only odd powers. ✓
2. (B) $\sin((-x)^2)=\sin(x^2)$. Nothing changes, so it is even. Only even powers. ✗
3. (C) $\cos((-x)^3)=\cos(-x^3)=\cos(x^3)$, because cosine ignores a minus sign. Even. ✗
4. (D) $\cos((-x)^2)=\cos(x^2)$. Even. ✗

**Answer: (A)** *Check:* write the first terms. $\sin(x^3)=x^3-\frac{x^9}{6}+\dots$ has powers 3, 9, 15: all odd. $\sin(x^2)=x^2-\frac{x^6}{6}+\dots$ has powers 2, 6: all even. *Common mistake:* choosing (B) because "sine is odd". Sine is odd, but the inside $x^2$ removes the sign first.

**3.** *Type:* Taylor coefficient about a point that is not 0. *Method, and why:* put $x=2+h$, so that $h=x-2$. Then the question asks for the coefficient of $h^4$, and we can use the series of $e^h$ that we already know.

1. $e^x=e^{2+h}=e^2\cdot e^h$, because powers add.
2. $e^h=1+h+\frac{h^2}{2!}+\frac{h^3}{3!}+\frac{h^4}{4!}+\dots$
3. Multiply by the number $e^2$. The $h^4$ term is $\frac{e^2}{4!}h^4$.
4. $h^4$ is $(x-2)^4$, so its coefficient is $\frac{e^2}{4!}$.

**Answer: (C) $\frac{e^2}{4!}$** *Check:* use the formula $\frac{f^{(4)}(2)}{4!}$. Every derivative of $e^x$ is $e^x$, so $f^{(4)}(2)=e^2$. Same answer. *Common mistake:* (A) is the coefficient about $x=0$. (B) mixes up $e^2$ and $2^4$.

**4.** *Type:* derivative of a function with a modulus. *Method, and why:* remove the modulus first. The point $-1$ is negative, and all points close to it are negative too. So only one rule is needed there.

1. For negative $x$, $|x|=-x$. For example $|-1|=-(-1)=1$.
2. So near $x=-1$: $f(x)=e^{-|x|}=e^{-(-x)}=e^x$.
3. $f'(x)=e^x$.
4. $f'(-1)=e^{-1}=\frac1e$.

**Answer: (C) $\frac1e$** *Check:* sketch. $e^{-|x|}$ is a peak with its top at $x=0$. On the left of the top the curve goes **up**, so the slope must be positive. This kills (A) and (D). Also $f$ is never more than 1, and on the left the slope equals $f$, so (B) $e=2.7$ is too big. *Common mistake:* (D) comes from using $e^{-x}$ and forgetting the sign change; it is the slope at $x=+1$.

**5.** *Type:* first term that survives in a series. *Method, and why:* write the series of $e^{-x}$ and subtract. The word "non-zero" is a hint that the first terms will cancel, so take one or two more terms than you think you need.

1. In $e^u=1+u+\frac{u^2}{2}+\frac{u^3}{6}+\dots$ put $u=-x$.
2. $e^{-x}=1-x+\frac{x^2}{2}-\frac{x^3}{6}+\dots$
3. Subtract, and change **every** sign: $(1-x)-1+x-\frac{x^2}{2}+\frac{x^3}{6}-\dots$
4. $1-1=0$ and $-x+x=0$. The first term left is $-\frac{x^2}{2}$.

**Answer: (D) $-\frac{x^2}{2}$** *Check:* put $x=0.1$. $0.9-e^{-0.1}=0.9-0.90484=-0.00484$, and $-\frac{0.01}{2}=-0.005$. Close, and with the right sign. *Common mistake:* not changing the sign of $\frac{x^2}{2}$ when subtracting gives (C).

**6.** *Type:* partial derivative at a point. *Method, and why:* it looks frightening, but $y=0$ and $z=e$ are frozen. Put them in first and the hard parts become numbers.

1. The point $(1,0,e)$ means $x=1$, $y=0$, $z=e$.
2. First term: $\cos0=1$, so it becomes $e^{1-x}$.
3. Second term: $-\frac1{1+y^2}=-\frac1{1+0}=-1$. So it becomes $x\cdot e\cdot e^{-1}=x$, because $e\cdot e^{-1}=1$.
4. Now $f=e^{1-x}+x$. Only one letter is left.
5. Differentiate: $f_x=-e^{1-x}+1$. The minus comes from the chain rule, because the derivative of $1-x$ is $-1$.
6. At $x=1$: $-e^0+1=-1+1=0$.

**Answer: (B) $0$** *Check:* near $x=1$, $e^{1-x}+x$ at $x=1.01$ is $0.99005+1.01=2.00005$, and at $x=1$ it is $2$. The change is almost nothing, so the slope is 0. *Common mistake:* using only the first term gives (A); using only the second gives (C).

**7.** *Type:* Taylor coefficient of an integral. *Method, and why:* $e^{-t^2/2}$ has no simple integral, so don't try to integrate it. Use odd and even, or the formula $a_2=\frac{f''(0)}{2!}$. Both take one minute.

1. The inside $e^{-t^2/2}$ is even: changing $t$ to $-t$ changes nothing.
2. For an even function, the area from $0$ to $-x$ has the same size as the area from $0$ to $x$. But we now move left, so the sign is opposite. So $f(-x)=-f(x)$, and $f$ is odd.
3. An odd function has only odd powers. $x^2$ is an even power, so its coefficient is 0.

**Answer: $0$** *Check:* use derivatives. $f'(x)=e^{-x^2/2}$ (the integral sign and the derivative cancel). $f''(x)=-xe^{-x^2/2}$, so $f''(0)=0$ and $a_2=0$. Also, integrating $1-\frac{t^2}{2}+\dots$ gives $x-\frac{x^3}{6}+\dots$: no $x^2$. *Common mistake:* giving $-0.5$. That is the $t^2$ coefficient of the function **inside** the integral.

**8.** *Type:* derivative of an inverse trig function with an ugly inside. *Method, and why:* $1+x^2$ is the signal for $x=\tan\theta$, because $1+\tan^2\theta=\sec^2\theta$ is one tidy term. The inverse sine then cancels with a sine. The direct chain rule works too, but needs a full page.

1. Put $x=\tan\theta$. Then $\frac{2x}{1+x^2}=\frac{2\tan\theta}{\sec^2\theta}=2\cdot\frac{\sin\theta}{\cos\theta}\cdot\cos^2\theta=2\sin\theta\cos\theta=\sin2\theta$.
2. So the function is $\sin^{-1}(\sin2\theta)$. This equals $2\theta$ only when $2\theta$ lies between $-\frac\pi2$ and $\frac\pi2$.
3. Is that true here? It needs $\theta$ between $-\frac\pi4$ and $\frac\pi4$, which means $x$ between $-1$ and $1$. Our $x=\frac12$ is fine.
4. So the function is $2\theta=2\tan^{-1}x$.
5. Derivative: $\frac2{1+x^2}$. At $x=\frac12$: $\frac2{1+0.25}=\frac2{1.25}=1.6$.

**Answer: $1.6$** *Check:* with the calculator in radians, find the original function at $0.51$ and at $0.49$, subtract, and divide by $0.02$. You get $1.600$. *Common mistake:* skipping step 3. For $x>1$ the function equals $\pi-2\tan^{-1}x$, and the derivative has a minus sign.

**9.** *Type:* Taylor coefficient about $x=\pi$. *Method, and why:* put $x=\pi+h$, then use the known series in $h$. We want the coefficient of $h^2$.

1. $e^{\pi+h}=e^\pi e^h=e^\pi\left(1+h+\frac{h^2}{2}+\dots\right)$.
2. $\sin(\pi+h)=-\sin h$, because adding $\pi$ flips the sign of sine.
3. $-\sin h=-h+\frac{h^3}{6}-\dots$ It has odd powers only, so it gives nothing to $h^2$.
4. The $h^2$ coefficient is $\frac{e^\pi}{2}=0.5\exp(\pi)$.

**Answer: (B) $0.5\exp(\pi)$** *Check:* use $\frac{f''(\pi)}{2!}$. $f''(x)=e^x-\sin x$, so $f''(\pi)=e^\pi-0$. Half of it is $\frac{e^\pi}{2}$. *Common mistake:* forgetting to divide by $2!$ gives (A).

**10.** *Type:* Taylor series about $\pi$ of a fraction that is $\frac00$ there. *Method, and why:* with $x=\pi+h$ the bottom becomes just $h$, and the top becomes a series that starts with $h$. So $h$ cancels.

1. Bottom: $x-\pi=h$.
2. Top: $\sin(\pi+h)=-\sin h=-\left(h-\frac{h^3}{3!}+\dots\right)=-h+\frac{h^3}{3!}-\dots$
3. Divide every term by $h$: $-1+\frac{h^2}{3!}-\dots$
4. Put $h=x-\pi$ back: $-1+\frac{(x-\pi)^2}{3!}+\dots$

**Answer: (D)** *Check:* take $h=0.1$. $\frac{\sin(\pi+0.1)}{0.1}=-0.99833$. Option (D) gives $-1+\frac{0.01}{6}=-0.99833$ ✓. Option (B) gives $-1.00167$ ✗. *Common mistake:* writing $\sin(\pi+h)=\sin h$ loses the minus sign and gives (C).

**11.** *Type:* series of a sum, with options that differ in signs. *Method, and why:* use the two known series. The options have different signs for $x$ and $x^2$, so those two terms are enough to choose.

1. $3\sin x=3\left(x-\frac{x^3}{6}+\dots\right)=3x-\frac{x^3}{2}+\dots$
2. $2\cos x=2\left(1-\frac{x^2}{2}+\dots\right)=2-x^2+\dots$
3. Add, with the lowest power first: $2+3x-x^2-\frac{x^3}{2}+\dots$

**Answer: (A)** *Check by killing options:* the slope at 0 is $3\cos0-2\sin0=3$, so the $x$ term is $+3x$: (B) and (D) are out. $\cos x$ bends down, so the $x^2$ term is negative: (C) is out. *Number check:* at $x=0.1$ the function is $2.28951$ and (A) gives $2+0.3-0.01-0.0005=2.2895$ ✓.

**12.** *Type:* two partial derivatives set equal. *Method, and why:* "contour" only means the set of points that satisfy an equation. So find the two partial derivatives, set them equal, and see which curve appears.

1. $\frac{\partial}{\partial y}(x^2+y^2)$: here $x$ is frozen, so $x^2$ is a constant and gives 0. The result is $2y$.
2. $\frac{\partial}{\partial x}(6y+4x)$: here $y$ is frozen, so $6y$ gives 0. The result is $4$.
3. Set them equal: $2y=4$, so $y=2$.
4. There is no condition on $x$. So it is the whole horizontal line $y=2$.

**Answer: (A) $y=2$** *Check:* test a point from each line. $(5,2)$ on (A): $2y=4$ ✓. $(2,0)$ on (B): $2y=0$ ✗. $(4,0)$ on (C): $0$ ✗. $(0,0)$ on (D): $0$ ✗. *Common mistake:* differentiating with respect to the wrong letter. $2x=4$ gives (B).

**13.** *Type:* motion given by $x(t),y(t),z(t)$. *Method, and why:* acceleration is the second derivative of position. Find it for each direction separately. The three directions are at right angles, so the magnitude is the square root of the sum of squares.

1. $x=t^3+2t$: $x'=3t^2+2$, $x''=6t$. At $t=0$: $0$.
2. $y=-3e^{-2t}$: each derivative multiplies by $-2$. $y'=6e^{-2t}$, $y''=-12e^{-2t}$. At $t=0$: $-12$.
3. $z=2\sin5t$: $z'=10\cos5t$, $z''=-50\sin5t$. At $t=0$: $0$.
4. Magnitude: $\sqrt{0^2+(-12)^2+0^2}=12$.

**Answer: $12$** *Check:* a magnitude is never negative, and here only one part is not zero, so the answer must be the size of that part. *Common mistake:* stopping at the first derivative. That is the speed, $\sqrt{2^2+6^2+10^2}=11.8$. Another slip is answering $-12$.

**14.** *Type:* $x$ in the base **and** in the power. *Method, and why:* the rule for $x^n$ needs a fixed power. The rule for $a^x$ needs a fixed base. Here neither is fixed, so take $\ln$ to bring the power down.

1. $\ln y=\ln(x^x)=x\ln x$.
2. Differentiate the left side: $\frac{y'}{y}$ (chain rule, because $y$ depends on $x$).
3. Differentiate the right side with the product rule: $1\cdot\ln x+x\cdot\frac1x=\ln x+1$.
4. Multiply by $y$: $y'=x^x(\ln x+1)$.
5. At $x=e$: $\ln e=1$, so $y'=e^e(1+1)=2e^e$.

**Answer: (B) $2e^e$** *Check:* $2e^e=30.31$. With the calculator, $\frac{2.719^{2.719}-2.718^{2.718}}{0.001}$ is about $30.3$ ✓, while $e^e$ is only $15.2$. *Common mistake:* the power rule $x\cdot x^{x-1}=x^x$ gives (A).

**15.** *Type:* hidden $y$ (implicit). *Method, and why:* solving a cubic for $y$ is hard. We don't need $y$ alone, only its slope. So differentiate every term as it stands and write $y'$ each time you differentiate a $y$.

1. $x^3$ gives $3x^2$. $y^3$ gives $3y^2y'$ (chain rule).
2. $6xy$ is a product: $6(1\cdot y+x\cdot y')=6y+6xy'$.
3. Together: $3x^2+3y^2y'=6y+6xy'$.
4. Put in $x=3$, $y=3$ **now**, because numbers are easier to handle than letters: $27+27y'=18+18y'$.
5. $9y'=-9$, so $y'=-1$.

**Answer: $-1$** *Check:* first, the point is on the curve: $27+27=54$ and $6\cdot3\cdot3=54$ ✓. Second, swapping $x$ and $y$ doesn't change the equation, so the curve is a mirror image in the line $y=x$. A smooth curve crossing its mirror line crosses it at a right angle, so the slope is $-1$ ✓. *Common mistake:* writing $6xy'$ only and forgetting $6y$ in step 2.

**16.** *Type:* second derivative with a third letter $t$. *Method, and why:* $\frac{dy}{dx}$ comes out as a function of $t$, not of $x$. So to differentiate it with respect to $x$ we differentiate with respect to $t$ and then divide by $\frac{dx}{dt}$ **once more**.

1. $\frac{dx}{dt}=1-\cos t$ and $\frac{dy}{dt}=\sin t$.
2. $\frac{dy}{dx}=\frac{\sin t}{1-\cos t}$.
3. Simplify before going on. $\sin t=2\sin\frac t2\cos\frac t2$ and $1-\cos t=2\sin^2\frac t2$. So $\frac{dy}{dx}=\frac{\cos\frac t2}{\sin\frac t2}=\cot\frac t2$.
4. Differentiate with respect to $t$: $-\csc^2\frac t2\cdot\frac12$. At $t=\pi$: $\csc\frac\pi2=1$, so this is $-\frac12$.
5. At $t=\pi$: $\frac{dx}{dt}=1-(-1)=2$.
6. Divide again: $\frac{-\frac12}{2}=-\frac14$.

**Answer: (B) $-\frac14$** *Check:* at $t=\pi$, $y=1-(-1)=2$, the highest value $y$ can have. At a highest point the curve bends down, so the answer must be negative or zero: (C) is out. Closer look: put $t=\pi+s$ with small $s$. Then $x-\pi\approx2s$ and $y\approx2-\frac{s^2}{2}=2-\frac{(x-\pi)^2}{8}$, whose second derivative is $-\frac14$ ✓. *Common mistake:* forgetting step 6 gives (D).

**17.** *Type:* high derivative at 0. *Method, and why:* the Taylor coefficient of $x^5$ is $\frac{f^{(5)}(0)}{5!}$. So read the series backwards: $f^{(5)}(0)=5!\times$ coefficient. Five real differentiations of $\tan^{-1}x$ would be very long.

1. The derivative of $\tan^{-1}x$ is $\frac1{1+x^2}$.
2. $\frac1{1+x^2}=1-x^2+x^4-\dots$ (the series $\frac1{1-u}=1+u+u^2+\dots$ with $u=-x^2$).
3. Integrate term by term: $\tan^{-1}x=x-\frac{x^3}{3}+\frac{x^5}{5}-\dots$ The constant is 0, because $\tan^{-1}0=0$.
4. The coefficient of $x^5$ is $+\frac15$.
5. $f^{(5)}(0)=5!\times\frac15=\frac{120}{5}=24$.

**Answer: $24$** *Check:* do it one level lower. $f'(x)=1-x^2+x^4-\dots$, and $f^{(5)}$ is the 4th derivative of $f'$. At 0 only $x^4$ matters, and its 4th derivative is $4!=24$ ✓. *Common mistake:* answering $\frac15$ (no $5!$), or thinking that the bottom has a factorial, $\frac{x^5}{5!}$, as in $\sin x$, which gives 1.

**18.** *Type:* high derivative at 0. *Method, and why:* use $f^{(10)}(0)=10!\times$ (coefficient of $x^{10}$). The series of $e^x$ is known, and multiplying by $x^2$ only moves every power up by 2.

1. $x^2e^x=x^2\left(1+x+\frac{x^2}{2!}+\dots+\frac{x^8}{8!}+\dots\right)$.
2. To get $x^{10}$ we need $x^2\cdot x^8$. So take the $x^8$ term of $e^x$: its coefficient is $\frac1{8!}$.
3. $f^{(10)}(0)=10!\times\frac1{8!}$.
4. $10!=10\times9\times8!$, so the $8!$ cancels: $10\times9=90$.

**Answer: $90$** *Check:* use the product rule for 10 derivatives. At $x=0$ only the term where $x^2$ is differentiated exactly twice survives. That can be chosen in $\binom{10}{2}=45$ ways, and each gives $2\cdot e^0=2$. $45\times2=90$ ✓. *Common mistake:* using $\frac1{10!}$ as the coefficient (forgetting that $x^2$ shifts the powers), which gives 1.

**19.** *Type:* a limit that is secretly a second derivative. *Method, and why:* the shape is $f(a+\text{step})-2f(a)+f(a-\text{step})$ over $h^2$. Recognising it is much quicker than L'Hospital twice. The step here is $2h$, not $h$, so an extra factor appears.

1. Match: $f=\ln x$, $a=3$, step $=2h$.
2. Let $s=2h$. Then $h^2=\frac{s^2}{4}$, so the expression is $4\cdot\frac{f(3+s)-2f(3)+f(3-s)}{s^2}$.
3. As $s\to0$ the fraction goes to $f''(3)$. So the limit is $4f''(3)$.
4. $f'=\frac1x$ and $f''=-\frac1{x^2}$, so $f''(3)=-\frac19$.
5. $4\times\left(-\frac19\right)=-\frac49$.

**Answer: (A) $-\frac49$** *Check:* use log rules. The top is $\ln\frac{(3+2h)(3-2h)}{9}=\ln\left(1-\frac{4h^2}{9}\right)\approx-\frac{4h^2}{9}$. Divide by $h^2$: $-\frac49$ ✓. *Common mistake:* forgetting the factor 4 gives (B). Losing the minus sign of $f''$ gives (C).

**20.** *Type:* $\frac00$ with $x^3$ below. *Method, and why:* both functions start with $x$, so the $x$ terms cancel and the $x^3$ terms decide. Series give them at once. The replacement $\sin^{-1}x\approx x$ is too rough: it leaves $0$ on top. L'Hospital would need three rounds of ugly derivatives.

1. $\sin^{-1}x=x+\frac{x^3}{6}+\dots$
2. $\tan^{-1}x=x-\frac{x^3}{3}+\dots$
3. Subtract: $x-x+\frac{x^3}{6}+\frac{x^3}{3}=\left(\frac16+\frac26\right)x^3=\frac{x^3}{2}$. Minus a minus gives plus.
4. Divide by $x^3$: $\frac12$. The later terms have $x^5$ and more, so after dividing they go to 0.

**Answer: $0.5$** *Check:* at $x=0.1$ (radians): $\frac{0.100167-0.099669}{0.001}=0.499$ ✓. *Common mistake:* the sign in step 3. $\frac16-\frac13=-\frac16$ is wrong. Think: $\sin^{-1}x$ is above $x$ and $\tan^{-1}x$ is below $x$ for $x>0$, so the answer must be positive.

**21.** *Type:* the exact combination $xf_x+yf_y$. *Method, and why:* this combination is the signal for Euler's theorem: if $u(tx,ty)=t^nu(x,y)$, then $xu_x+yu_y=nu$. So no partial derivative is needed.

1. Replace $x$ by $tx$ and $y$ by $ty$: $\frac{t^3x^3+t^3y^3}{tx-ty}=\frac{t^3(x^3+y^3)}{t(x-y)}=t^2u$.
2. The factor is $t^2$, so the degree is $n=2$.
3. Euler: $xu_x+yu_y=2u$.
4. At $(2,1)$: $u=\frac{8+1}{2-1}=9$.
5. $2\times9=18$.

**Answer: $18$** *Check:* do it directly with the quotient rule. $u_x=\frac{3x^2(x-y)-(x^3+y^3)}{(x-y)^2}=\frac{12-9}{1}=3$. $u_y=\frac{3y^2(x-y)+(x^3+y^3)}{(x-y)^2}=\frac{3+9}{1}=12$. Then $2\cdot3+1\cdot12=18$ ✓. *Common mistake:* taking the degree as 3 from the top only, which gives 27. The bottom has degree 1, so $3-1=2$.

**22.** *Type:* rate of change in a direction. *Method, and why:* the rate is (gradient) $\cdot$ (**unit** vector). "Unit" matters because a rate is a change per 1 unit of distance.

1. $V_x=2x+1$ and $V_y=2y$.
2. At the origin: $\nabla V=(1,0)$.
3. The direction from $(0,0)$ to $(1,2)$ is $(1,2)$. Its length is $\sqrt{1^2+2^2}=\sqrt5$.
4. The unit vector is $\left(\frac1{\sqrt5},\frac2{\sqrt5}\right)$.
5. Dot product: $1\cdot\frac1{\sqrt5}+0\cdot\frac2{\sqrt5}=\frac1{\sqrt5}=0.447$.
6. The nearest integer to $0.447$ is $0$.

**Answer: $0$** *Check:* walk a distance $s$ in that direction: $x=\frac s{\sqrt5}$, $y=\frac{2s}{\sqrt5}$. Then $V=x^2+y^2+x+1=s^2+\frac s{\sqrt5}+1$, and its slope at $s=0$ is $\frac1{\sqrt5}=0.447$ ✓. *Common mistake:* using $(1,2)$ without dividing by $\sqrt5$ gives $1$.

**23.** *Type:* two-variable theory at the origin. *Method, and why:* do the tests in order: along the lines, the partials, continuity, then differentiability. If $f$ is not continuous, the last test is free.

1. **(D)** On the line $y=x$: $f=\frac{x\cdot x}{x^2+x^2}=\frac{x^2}{2x^2}=\frac12$. It is $\frac12$ all the way to the origin. So (D) is **true**.
2. **(A)** On the $x$-axis $y=0$, so $f(h,0)=\frac{0}{h^2}=0$. Then $f_x=\lim_{h\to0}\frac{0-0}h=0$. On the $y$-axis the same happens, so $f_y=0$. (A) is **true**.
3. **(B)** Along the axes $f\to0$, but along $y=x$ it goes to $\frac12$. Two different values, so the limit does not exist. (B) is **false**.
4. **(C)** A differentiable function is always continuous. $f$ is not continuous, so it is not differentiable. (C) is **true**.

**Answer: (A), (C), (D)** *Check:* in polar form $f=\frac{r^2\cos\theta\sin\theta}{r^2}=\cos\theta\sin\theta$. There is no $r$ left, so the value depends on the direction even very near the origin: not continuous ✓. *Common mistake:* "both partials exist, so $f$ is continuous". That adds (B). Partials only look along two lines out of infinitely many.

**24.** *Type:* two-variable theory at the origin, with a modulus. *Method, and why:* use $x=r\cos\theta$, $y=r\sin\theta$, because it checks all directions at once. Then test in order: continuity, partials, differentiability.

1. $f=\sqrt{|r\cos\theta\cdot r\sin\theta|}=r\sqrt{|\cos\theta\sin\theta|}$.
2. **(A)** The root is never more than 1, so $0\le f\le r$. As $r\to0$, $f\to0=f(0,0)$. So $f$ **is** continuous, and (A) is **false**.
3. **(B)** On the $x$-axis $f(h,0)=\sqrt0=0$, so $f_x=0$. In the same way $f_y=0$. (B) is **true**.
4. **(C)** With $f_x=f_y=0$, differentiable means $\frac{f}{r}\to0$. But $\frac fr=\sqrt{|\cos\theta\sin\theta|}$, and at $\theta=45^\circ$ this is $\sqrt{\frac12}=0.707$. It does not go to 0. (C) is **false**.
5. **(D)** Continuous from step 2, not differentiable from step 4. (D) is **true**.

**Answer: (B), (D)** *Check:* walk along $y=x$: $f=\sqrt{x^2}=|x|$. That is a corner at 0, and a differentiable surface has no corner in any direction ✓. *Common mistake:* choosing (C) because both partials are 0. The partials only see the two axes.

**25.** *Type:* slant asymptote. *Method, and why:* the top has degree 2 and the bottom degree 1, one more on top, so there is a slant line. Dividing splits the function into a line and a small leftover.

1. $2x^2\div x=2x$. Multiply back: $2x(x-1)=2x^2-2x$. Subtract: $3x-(-2x)=5x$, so $5x+1$ is left.
2. $5x\div x=5$. Multiply back: $5(x-1)=5x-5$. Subtract: $1-(-5)=6$ is left.
3. So $y=2x+5+\frac6{x-1}$.
4. When $x\to\pm\infty$, $\frac6{x-1}\to0$. So the curve comes close to $y=2x+5$.

**Answer: (C) $y=2x+5$** *Check:* at $x=101$: $y=\frac{20402+303+1}{100}=207.06$, and $2x+5=207$. The gap $0.06$ is the leftover $\frac6{100}$ ✓. *Common mistake:* dividing only by $x$ and ignoring the $-1$ gives $2x+3$, option (B). Looking only at $\frac{2x^2}{x}$ gives (A).

## Part B: Mixed test 1

In this part the *Type* line also tells you **which words or symbols in the question give the type away**. That is the skill these tests train.

**26.** *Type:* limit of the form $\frac00$. The signs: $x\to0$, and putting $x=0$ gives $\frac{1-1}{0}$. *Method, and why:* $e^{3x}$ and $\cos2x$ are both close to 1, so subtract 1 and add 1. This splits the question into two standard limits. L'Hospital once is equally short.

1. $e^{3x}-\cos2x=(e^{3x}-1)+(1-\cos2x)$. We added and subtracted 1, so nothing changed.
2. First part: $\frac{e^{3x}-1}{\sin x}\approx\frac{3x}{x}=3$.
3. Second part: $1-\cos2x\approx\frac{(2x)^2}{2}=2x^2$, so $\frac{1-\cos2x}{\sin x}\approx\frac{2x^2}{x}=2x\to0$.
4. Both limits exist, so we may add them: $3+0=3$.

**Answer: (C) $3$** *Check:* L'Hospital: $\frac{3e^{3x}+2\sin2x}{\cos x}\to\frac{3+0}{1}=3$ ✓. At $x=0.01$ the value is $3.07$ ✓. *Common mistake:* treating $\cos2x$ as if it changed by $2x$. That gives $3+2=5$ (B) or $3-2=1$ (A). Cosine starts flat, so its change is only of size $x^2$.

**27.** *Type:* find the constant for continuity. The signs: a formula for $x\ne0$, a letter for $f(0)$, and the word "continuous". *Method, and why:* continuous at 0 means $f(0)=\lim_{x\to0}f(x)$. So $k$ is just a limit. It is $\frac00$ with a square root, so multiply by the conjugate to remove the root.

1. $k=\lim_{x\to0}\frac{\sqrt{4+x}-2}{x}$.
2. Multiply top and bottom by $\sqrt{4+x}+2$. The top becomes $(4+x)-4=x$, from $(a-b)(a+b)=a^2-b^2$.
3. Now we have $\frac{x}{x(\sqrt{4+x}+2)}=\frac1{\sqrt{4+x}+2}$. We may cancel $x$, because $x\ne0$ inside a limit.
4. Put $x=0$: $\frac1{2+2}=\frac14$.

**Answer: $0.25$** *Check:* the limit is the derivative of $\sqrt x$ at $x=4$, and $\frac1{2\sqrt4}=\frac14$ ✓. At $x=0.01$ the value is $0.2498$ ✓. *Common mistake:* answering 0 because "the top is 0". The bottom is 0 as well, so the form is undecided.

**28.** *Type:* differentiable at a strange point. The signs: $|x|$ in every option and the point $x=0$, where the modulus has its corner. *Method, and why:* use the definition $\lim_{h\to0}\frac{f(h)-f(0)}h$. All four functions have $f(0)=0$, so we only need $\frac{f(h)}h$ from both sides.

1. **(A)** $\frac{h|h|}{h}=|h|\to0$ from both sides. Differentiable, with $f'(0)=0$. **True.**
2. **(B)** For small $h>0$: $\frac{|\sin h|}{h}=\frac{\sin h}h\to1$. For $h<0$: $|\sin h|=-\sin h$, so the ratio goes to $-1$. Left and right differ. **False.**
3. **(C)** $\frac{|h|^{3/2}}{h}$ has size $\frac{|h|^{3/2}}{|h|}=|h|^{1/2}$, with a sign $+$ or $-$. The size goes to 0, so both sides go to 0. **True.**
4. **(D)** For $h>0$: $\frac{\sin h}h\to1$. For $h<0$: $\sin|h|=\sin(-h)=-\sin h$, so the ratio goes to $-1$. **False.**

**Answer: (A), (C)** *Check:* near 0, (B) and (D) both look like $|x|$, a sharp corner. (A) looks like $\pm x^2$, and (C) is $|x|$ to a power above 1. Both are flat at 0 ✓. *Common mistake:* "it has a modulus, so it is not differentiable". That would throw away (A) and (C). A corner disappears when the other factor is 0 at the same point.

**29.** *Type:* limit at infinity with sine twice. The signs: $x\to\infty$, once $\sin\frac1x$ (the angle goes to 0) and once $\sin x$ (the angle grows). *Method, and why:* look at each piece alone, because they behave differently. Use $t=\frac1x$ for the first and squeeze for the second.

1. Put $t=\frac1x$. As $x\to\infty$, $t\to0^+$.
2. $x\sin\frac1x=\frac{\sin t}{t}\to1$.
3. For the second piece, $\sin x$ always stays between $-1$ and $1$. So $-\frac1x\le\frac{\sin x}x\le\frac1x$.
4. Both ends go to 0, so $\frac{\sin x}x\to0$.
5. Add: $1+0=1$.

**Answer: (B) $1$** *Check:* at $x=10000$ the value is $0.99997$ ✓. *Common mistake:* writing $\frac{\sin x}x\to1$ for the second piece gives (C). That limit is for $x\to0$. Choosing (D) because $\sin x$ keeps swinging is also wrong: it swings, but it is divided by a huge number.

**30.** *Type:* count the bad points. The signs: "number of points" and "not differentiable", with $[x]$ and a modulus. *Method, and why:* first list the suspects: the integers for $[x]$ and the zero of the modulus. Everywhere else the function is a straight line. Then test each suspect.

1. In the open interval $(0,3)$ the integers are 1 and 2. The ends 0 and 3 are not included.
2. At $x=1$, $[x]$ jumps from 0 to 1. $|x-1.5|$ is continuous, so it cannot repair the jump. $f$ is not continuous there, so it is not differentiable.
3. At $x=2$ the same happens: $[x]$ jumps from 1 to 2.
4. At $x=1.5$, $[x]=1$ on both sides, a constant. $|x-1.5|$ has slope $-1$ on the left and $+1$ on the right: a corner.
5. Total: $1,\ 1.5,\ 2$, which is 3 points.

**Answer: $3$** *Check:* write the rule on each piece. On $(0,1)$: $1.5-x$. On $(1,1.5)$: $2.5-x$. On $(1.5,2)$: $x-0.5$. On $(2,3)$: $x+0.5$. Four different lines, so three joints, and at each joint the value or the slope changes ✓. *Common mistake:* counting only the corner (1), only the jumps (2), or adding the ends 0 and 3 (5).

**31.** *Type:* "must be true" theory question. The signs: $f$ is only known to be **continuous**, two end values are given, and there is no formula. *Method, and why:* continuity on a closed interval points to the intermediate value theorem (IVT). For each statement, either prove it or draw **one** function that breaks it.

1. **(A)** Take $f=1-x+\sin(2\pi x)$. It is continuous, $f(0)=1$ and $f(1)=0$. But its slope at 0 is $-1+2\pi>0$, so it goes up first. **False.**
2. **(B)** $\frac12$ lies between $f(1)=0$ and $f(0)=1$. By IVT a continuous function takes every value in between. **True.**
3. **(C)** Make "$f(c)=c$" into "something $=0$": let $g(x)=f(x)-x$. It is continuous. $g(0)=1-0=1$ and $g(1)=0-1=-1$. The sign changes, so $g(c)=0$ for some $c$ in $(0,1)$. **True.**
4. **(D)** There are continuous functions that have no slope at **any** point (the Weierstrass function is one: it is jagged however close you look). Add a suitable straight line to it to get $f(0)=1$ and $f(1)=0$. The line has a derivative and the other part doesn't, so the sum has none anywhere. **False.**

**Answer: (B), (C)** *Check:* sketch the square from $(0,0)$ to $(1,1)$. The graph starts at the top left and ends at the bottom right. Without lifting the pen it must cross the height $\frac12$ and also the diagonal $y=x$ ✓. *Common mistake:* choosing (A) because the simplest picture is a falling line, or (D) because all the graphs we normally draw are smooth. "Must" means for every possible $f$.

**32.** *Type:* limit of the form $1^\infty$. The signs: the base $1+2\sin x\to1$ and the power $\frac3x\to\pm\infty$. *Method, and why:* for $1^\infty$ the limit is $e^L$ with $L=\lim(\text{power})\times(\text{base}-1)$. This is taking $\ln$ in one step.

1. Base minus 1: $2\sin x$.
2. Times the power: $L=\lim_{x\to0}\frac3x\cdot2\sin x=6\lim_{x\to0}\frac{\sin x}x$.
3. $\frac{\sin x}x\to1$, so $L=6$.
4. The limit is $e^6$.

**Answer: (C) $e^6$** *Check:* at $x=0.001$: $(1.002)^{3000}\approx401$, and $e^6=403.4$ ✓. *Common mistake:* saying "$1$ to any power is 1" gives (D). The base is not 1, it only comes close to 1. Using only the 2 or only the 3 gives (A) or (B).

**33.** *Type:* mean value theorem. The signs: the words "Lagrange's mean value theorem" and an interval. *Method, and why:* find the average slope between the ends and set it equal to $f'(c)$. Check the conditions first, because $\frac4x$ breaks at $x=0$.

1. $x=0$ is not in $[1,4]$, so $f$ is continuous and differentiable there. The theorem can be used.
2. $f(1)=1+4=5$ and $f(4)=4+1=5$.
3. Average slope: $\frac{5-5}{4-1}=0$.
4. $f'(x)=1-\frac4{x^2}$. Set $1-\frac4{c^2}=0$, so $c^2=4$ and $c=\pm2$.
5. $c$ must be inside $(1,4)$, so $c=2$.

**Answer: $2$** *Check:* put it back: $f'(2)=1-\frac44=0$ ✓. Also $f(2)=4$ is lower than both ends, so the curve goes down and up again, and a flat point in the middle makes sense. *Common mistake:* giving the middle of the interval, $2.5$. The middle is correct only for quadratics.

**34.** *Type:* does the limit exist? The signs: "exist" plus modulus, $\sin\frac1{x^2}$, $e^{-1/x^2}$ and $[\ ]$. These are the four usual suspects. *Method, and why:* each one can behave differently on the two sides, or can swing. So for each option check the left side and the right side, or use a squeeze.

1. **(A)** For $x>0$, $\frac{|x|}x=1$. For $x<0$, $\frac{-x}x=-1$. The sides differ. **Does not exist.**
2. **(B)** Sine stays between $-1$ and $1$, so $-|x|\le x\sin\frac1{x^2}\le|x|$. Both ends go to 0. **Exists, equal to 0.**
3. **(C)** $x^2$ is positive on both sides, so $\frac1{x^2}\to+\infty$ on both sides. $e^{-\text{huge}}\to0$. **Exists, equal to 0.**
4. **(D)** For $x$ close to 0 but not 0, $x^2$ is a small positive number such as $0.01$. So $[x^2]=0$ on both sides. **Exists, equal to 0.**

**Answer: (B), (C), (D)** *Check:* put in $x=0.1$ and $x=-0.1$. (A) gives $1$ and $-1$. (C) gives $e^{-100}\approx0$ both times. (D) gives $[0.01]=0$ both times ✓. *Common mistake:* leaving out (C) by remembering $e^{1/x}$, which does have different sides, or leaving out (D) by remembering $[x]$, which jumps at 0. The square makes both sides equal.

**35.** *Type:* find the constants for differentiability. The signs: two rules that meet at $x=1$, letters $a,b$, and "differentiable". *Method, and why:* differentiable needs **two** facts: the values meet (continuity) and the slopes meet. Two unknowns, two equations.

1. Values at $x=1$. Left rule: $a+b$. Right rule: $\ln1+3=0+3=3$. So $a+b=3$.
2. Slopes. Left rule: $2ax$, which is $2a$ at 1. Right rule: $\frac1x+3$, which is $4$ at 1.
3. $2a=4$, so $a=2$.
4. $b=3-a=1$.
5. The question wants $3a+b=6+1=7$.

**Answer: $7$** *Check:* with $a=2,b=1$ the left rule is $2x^2+1$: value 3 and slope 4 at $x=1$. The right rule has value 3 and slope 4 ✓. *Common mistake:* using only the slopes. That gives $a$, but not $b$. Also read the last line: the question asks for $3a+b$, not for $a$ or $b$.

**36.** *Type:* limit with an integral on top. The signs: $\int_0^x$, the bottom $x^3$, and at $x=0$ the integral from 0 to 0 is 0, so the form is $\frac00$. *Method, and why:* $\sin(t^2)$ has no simple integral, but we don't need it. L'Hospital differentiates the top, and the derivative of $\int_0^xg(t)\thinspace dt$ is simply $g(x)$.

1. Top differentiated: $\sin(x^2)$. (The upper limit is just $x$, so there is no extra factor.)
2. Bottom differentiated: $3x^2$.
3. New limit: $\frac{\sin(x^2)}{3x^2}=\frac13\cdot\frac{\sin(x^2)}{x^2}$.
4. With $u=x^2\to0$, $\frac{\sin u}u\to1$. The limit is $\frac13$.

**Answer: (B) $\frac13$** *Check:* another way: for small $t$, $\sin(t^2)\approx t^2$, and $\int_0^xt^2\thinspace dt=\frac{x^3}3$. Divided by $x^3$ this is $\frac13$ ✓. *Common mistake:* replacing the integral by $\sin(x^2)\cdot x\approx x^3$, as if the inside were constant, gives (C). (D) $\frac16$ comes from mixing in the $\frac{x^3}6$ of the sine series.

**37.** *Type:* theory question on the famous swinging function. The signs: $x^2\sin\frac1x$ with a separate value at 0. *Method, and why:* at 0 the formula can't be used, so $f'(0)$ must come from the definition. Away from 0 use the usual rules. Keep these two jobs apart.

1. **(D)** $|\sin(\text{anything})|\le1$, so $|f(x)|=x^2\left|\sin\frac1x\right|\le x^2$. At $x=0$ it says $0\le0$. **True.**
2. **(A)** From (D), $f$ is squeezed between $-x^2$ and $x^2$. So $f(x)\to0=f(0)$. **True.**
3. **(C)** $f'(0)=\lim_{h\to0}\frac{h^2\sin\frac1h-0}h=\lim_{h\to0}h\sin\frac1h=0$ (squeeze again). **True.**
4. **(B)** For $x\ne0$ use the product and chain rules: $f'(x)=2x\sin\frac1x+x^2\cos\frac1x\cdot\left(-\frac1{x^2}\right)=2x\sin\frac1x-\cos\frac1x$.
5. The first part goes to 0. But $\cos\frac1x$ keeps swinging between $-1$ and $1$. So $\lim_{x\to0}f'(x)$ does not exist, and $f'$ is not continuous at 0. **False.**

**Answer: (A), (C), (D)** *Check for (B):* take the points $x=\frac1{2\pi n}$. There $\sin\frac1x=0$ and $\cos\frac1x=1$, so $f'=-1$, however close to 0 we are. But $f'(0)=0$ ✓. *Common mistake:* seeing that $\lim f'(x)$ doesn't exist and deciding that $f'(0)$ doesn't exist. That throws away (C). Always use the definition at such a point.

**38.** *Type:* long sum that turns into an integral. The signs: $n\to\infty$, $\sum_{k=1}^n$, and $k$ and $n$ together with matching powers. *Method, and why:* the number of terms grows while each term goes to 0, so you cannot take the limit term by term. Take out $\frac1n$ and write the rest with $\frac kn$. Then it is a sum of thin strips, which is an area.

1. Divide top and bottom by $n^3$: $\frac{k^2/n^3}{1+k^3/n^3}$.
2. $\frac{k^2}{n^3}=\frac1n\cdot\left(\frac kn\right)^2$. So each term is $\frac1n\cdot\frac{(k/n)^2}{1+(k/n)^3}$.
3. Replace $\frac kn$ by $x$ and $\frac1n$ by $dx$. As $k$ goes from 1 to $n$, $x$ goes from 0 to 1. The limit is $\int_0^1\frac{x^2}{1+x^3}\thinspace dx$.
4. Put $u=1+x^3$, $du=3x^2\thinspace dx$. The limits become 1 and 2. The integral is $\frac13\int_1^2\frac{du}u=\frac13\ln2$.
5. $\frac{0.6931}3=0.231$.

**Answer: $0.23$** *Check:* the real sum for $n=10$ is $0.256$ and for $n=100$ it is $0.2336$. It comes down towards $0.231$ ✓. *Common mistake:* "every term goes to 0, so the sum is 0". There are $n$ terms, and many small things can add up to something. Another slip is forgetting the $\frac13$, which gives $0.69$.

**39.** *Type:* counting roots. The signs: "root in $(0,1)$", "exactly three real roots", and a polynomial, which is continuous everywhere. *Method, and why:* you don't have to solve the cubic. Make a small table of values and look for sign changes. By IVT each sign change gives a root. A cubic has at most 3 roots, so 3 changes settle everything.

1. $p(-2)=-8+6+1=-1$, $p(0)=1$, $p(1)=1-3+1=-1$, $p(2)=8-6+1=3$.
2. Signs: $-,+,-,+$. So there is one root in each of $(-2,0)$, $(0,1)$ and $(1,2)$.
3. **(A)** Two roots are positive, one in $(0,1)$ and one in $(1,2)$. **False.**
4. **(B)** $p(0)=1>0$ and $p(1)=-1<0$. **True.**
5. **(C)** We found three, and a cubic can't have more. **True.**
6. **(D)** $p'(x)=3x^2-3=0$ gives $x=\pm1$, and $x=1$ is in $(0,2)$. **True.**

**Answer: (B), (C), (D)** *Check:* the roots are about $-1.879$, $0.347$, $1.532$. Their sum is 0, as it must be because there is no $x^2$ term ✓. *Common mistake:* testing only $p(0)=1$ and $p(2)=3$, seeing the same sign, and saying "no root between". The same sign at both ends tells you nothing. Here two roots hide there.

**40.** *Type:* $\frac00$ limit with two terms that almost cancel. The signs: $\tan x-\sin x$, and both are about $x$. *Method, and why:* a difference must not be replaced piece by piece. First turn it into a product by factoring. In a product, small-$x$ replacements are safe.

1. $\tan x-\sin x=\frac{\sin x}{\cos x}-\sin x=\tan x-\tan x\cos x=\tan x(1-\cos x)$.
2. For small $x$: $\tan x\approx x$ and $1-\cos x\approx\frac{x^2}2$. So the top is $\approx\frac{x^3}2$.
3. Bottom: $\ln(1+x)\approx x$, so $x^2\ln(1+x)\approx x^3$.
4. The ratio is $\frac{x^3/2}{x^3}=\frac12$.

**Answer: (A) $\frac12$** *Check:* with series, $\tan x-\sin x=\left(x+\frac{x^3}3\right)-\left(x-\frac{x^3}6\right)=\frac{x^3}2$ ✓. At $x=0.01$ the value is $0.5025$ ✓. *Common mistake:* each wrong option is one bad replacement. $\tan x\approx x$ and $\sin x\approx x$ gives $0$ (D). Only $\tan x\approx x$ gives $\frac16$ (B). Only $\sin x\approx x$ gives $\frac13$ (C).

**41.** *Type:* $\infty-\infty$ with square roots. The signs: $x\to\infty$ and two roots subtracted. *Method, and why:* both roots are about $x$, and the answer is the small difference that is left. The conjugate removes the roots from the top and shows this difference.

1. Multiply and divide by $\sqrt{x^2+5x}+\sqrt{x^2-3x}$.
2. The top becomes $(x^2+5x)-(x^2-3x)=8x$. Be careful with the second minus.
3. Bottom: take $x$ out of each root. $\sqrt{x^2+5x}=x\sqrt{1+\frac5x}$ (allowed because $x>0$), and the other is $x\sqrt{1-\frac3x}$.
4. Cancel $x$: $\frac8{\sqrt{1+\frac5x}+\sqrt{1-\frac3x}}$.
5. As $x\to\infty$ both roots go to 1: $\frac8{1+1}=4$.

**Answer: $4$** *Check:* shortcut: $\sqrt{x^2+bx}\approx x+\frac b2$ for large $x$. So $\frac52-\left(-\frac32\right)=4$ ✓. At $x=1000$ the value is $3.998$ ✓. *Common mistake:* "$\infty-\infty=0$" gives 0. A sign slip in step 2 gives $5x-3x=2x$ and the answer 1.

**42.** *Type:* two-variable theory at the origin. The signs: $f(x,y)$ with a separate value at $(0,0)$ and the four words continuous, $f_x$, $f_y$, differentiable. *Method, and why:* the bottom is $x^2+y^2=r^2$, so polar form is best. Do continuity and the partials first. The differentiability test needs them.

1. Polar form: $f=\frac{r^2\cos^2\theta\cdot r\sin\theta}{r^2}=r\cos^2\theta\sin\theta$.
2. **(B)** $|f|\le r\to0=f(0,0)$ in every direction. **True.**
3. **(C)** On the $x$-axis $y=0$, so $f(h,0)=0$ and $f_x=\lim\frac{0-0}h=0$. **True.**
4. **(D)** On the $y$-axis $x=0$, so $f(0,k)=0$ and $f_y=0$. **True.**
5. **(A)** Differentiable needs $\frac{f-x\cdot0-y\cdot0}r\to0$. But $\frac fr=\cos^2\theta\sin\theta$. At $\theta=45^\circ$ this is $\frac12\cdot\frac1{\sqrt2}=0.354$ for every $r$. It does not go to 0. **False.**

**Answer: (B), (C), (D)** *Check:* power of $r$: degree 3 on top, 2 below, so $r^1$. Power 1 means continuous but not differentiable (unless $f$ is just $ax+by$) ✓. Also walk along $y=x$: $f=\frac{x^3}{2x^2}=\frac x2$. The slope there is not 0, but partials of 0 promise a flat surface ✓. *Common mistake:* "continuous and both partials exist, so differentiable" adds (A). That is not a theorem. The theorem needs **continuous** partials.

**43.** *Type:* count the corners. The signs: "number of points", "not differentiable", and a modulus inside another modulus. *Method, and why:* there are two sources of corners: where the **outer** modulus is zero, and where the **inner** $|x|$ is zero. List both, then test each. The function is even, so work with $x>0$ and mirror it.

1. Outer: put $u=|x|$. $u^2-4u+3=(u-1)(u-3)=0$ gives $|x|=1$ or $|x|=3$. So $x=\pm1,\pm3$: four points.
2. Are they real corners? For $x>0$ the inside is $x^2-4x+3$ with slope $2x-4$. At 1 the slope is $-2$, at 3 it is $2$. It is not zero, so the inside crosses the axis and the outer modulus folds it: a corner each time.
3. Inner: at $x=0$. For small $x>0$: $f=3-4x+x^2$, slope $-4$. For small $x<0$: $f=3+4x+x^2$, slope $+4$. The slopes differ: a corner.
4. Total: $4+1=5$.

**Answer: (C) $5$** *Check:* sketch: $f(0)=3$ is a sharp peak. On the right the curve falls to 0 at 1, has a round hump at 2 (height 1), touches 0 at 3 and rises. Mirror it: corners at $-3,-1,0,1,3$ ✓. *Common mistake:* forgetting $x=0$ gives (B). Forgetting the negative side gives $0,1,3$, which is (A). The hump at $x=\pm2$ is smooth: do not count it.

**44.** *Type:* secretly a second derivative. The signs: $f(\ )-2f(0)+f(\ )$ over $h^2$. *Method, and why:* this is the pattern for $f''(0)$, with step $3h$ in place of $h$. A step of $mh$ gives a factor $m^2$.

1. Let $s=3h$, so $h^2=\frac{s^2}9$.
2. The expression becomes $9\cdot\frac{f(s)-2f(0)+f(-s)}{s^2}\to9f''(0)$.
3. $f=\cos2x$, $f'=-2\sin2x$, $f''=-4\cos2x$. So $f''(0)=-4$.
4. $9\times(-4)=-36$.

**Answer: $-36$** *Check:* put the function in: $\cos6h-2+\cos6h=2\cos6h-2=-2(1-\cos6h)\approx-2\cdot\frac{36h^2}2=-36h^2$ ✓. *Common mistake:* forgetting the $9$ gives $-4$. Using 3 in place of $3^2$ gives $-12$.

**45.** *Type:* find the constants from a given limit. The signs: unknown $a,b$, and a limit that "$=1$", a finite number, with $x^3$ below. *Method, and why:* the bottom is as small as $x^3$. For a finite answer the top must have no $x$ term. A series shows the powers separately, so each power gives one equation.

1. $ax+b\sin x=ax+b\left(x-\frac{x^3}6+\dots\right)=(a+b)x-\frac b6x^3+\dots$
2. Divide by $x^3$: $\frac{a+b}{x^2}-\frac b6+\dots$
3. $\frac1{x^2}\to\infty$, so the limit is finite only if $a+b=0$.
4. Then the limit is $-\frac b6$. Set it equal to 1: $b=-6$. So $a=6$.
5. **(A)** $a+b=6-6=0$. **True.**
6. **(B)** $b=-6$, not $6$. **False.**
7. **(C)** $a=6$. **True.** **(D)** $ab=6\cdot(-6)=-36$. **True.**

**Answer: (A), (C), (D)** *Check:* put it back: $\frac{6x-6\sin x}{x^3}$ at $x=0.1$ is $0.9995$ ✓. *Common mistake:* losing the minus in $-\frac b6$ gives $b=6$, option (B). Think: $x-\sin x$ is positive for $x>0$, so $x$ must have the plus sign: $a>0$ and $b<0$.

## Part C: Mixed test 2

Here too the *Type* line names the words or symbols that give the type away.

**46.** *Type:* $\frac00$ limit of powers. The signs: $x\to1$ and both top and bottom are "power minus 1". *Method, and why:* both are zero at $x=1$, so both have the factor $(x-1)$. Cancel it. L'Hospital once is just as quick.

1. $x^5-1=(x-1)(x^4+x^3+x^2+x+1)$.
2. $x^3-1=(x-1)(x^2+x+1)$.
3. Cancel $(x-1)$. It is allowed, because $x\ne1$ inside the limit.
4. Put $x=1$: the top is $1+1+1+1+1=5$ and the bottom is $1+1+1=3$. The limit is $\frac53$.

**Answer: (B) $\frac53$** *Check:* L'Hospital: $\frac{5x^4}{3x^2}\to\frac53$ ✓. At $x=1.01$ the value is $1.683$ ✓ (and $\frac53=1.667$). *Common mistake:* turning it upside down gives (C). The higher power changes faster, so with $x^5$ on top the answer must be more than 1.

**47.** *Type:* spot the break. The signs: the bold word **discontinuous**, and one point $x=2$. *Method, and why:* for each function compare three numbers: left limit, right limit, and the value at 2. If they are not all equal, it is discontinuous. Underline the word "discontinuous" first, because we are used to looking for the opposite.

1. **(A)** Just below 2, $[1.99]=1$. Just above, $[2.01]=2$. The sides differ, so it is **discontinuous: choose it.**
2. **(B)** $|x-2|\to0$ from both sides, and the value is $0$. Continuous. (It has a corner, but a corner is not a break.) **Don't choose.**
3. **(C)** For $x\ne2$: $\frac{(x-2)(x+2)}{x-2}=x+2\to4$. The given value is 4. Continuous. **Don't choose.**
4. **(D)** Left: $x-2<0$, so the sign is $-1$. Right: $+1$. Value: 0. **Discontinuous: choose it.**

**Answer: (A), (D)** *Check:* could you draw the graph through $x=2$ without lifting the pen? (A) no, a step. (B) yes, a V. (C) yes, a straight line with its hole filled. (D) no, a jump ✓. *Common mistake:* answering (B), (C), the continuous ones. Or choosing (C) because the formula gives $\frac00$: the separate value 4 fills the hole.

**48.** *Type:* derivative of a modulus at one point. The signs: $|\ |$ and $f'$ at a number. *Method, and why:* find the sign of the inside at that point, then remove the modulus. The inside is not zero at 1.5, so its sign stays the same nearby and only one rule is needed.

1. Inside at $1.5$: $(1.5)^3-3(1.5)=3.375-4.5=-1.125$. Negative.
2. For a negative inside, the modulus changes the sign: $f(x)=-(x^3-3x)=3x-x^3$ near 1.5.
3. $f'(x)=3-3x^2$.
4. $f'(1.5)=3-3(2.25)=3-6.75=-3.75$.

**Answer: $-3.75$** *Check:* $f(1.5)=1.125$, and $f$ comes down to 0 at $x=\sqrt3=1.732$. The curve is going down, so the slope must be negative ✓. *Common mistake:* dropping the modulus without checking the sign gives $+3.75$.

**49.** *Type:* limit of the form $0^0$. The signs: $x$ in the base and in the power, with $x\to0^+$. *Method, and why:* a power that changes is hard to handle, so bring it down with $\ln$: $x^{\sin x}=e^{\sin x\ln x}$. Then we need only the limit of the power of $e$.

1. The power is $\sin x\ln x$. For small $x$, $\sin x\approx x$, so it behaves like $x\ln x$. (It is a product, so the replacement is allowed.)
2. $x\ln x$ is $0\cdot(-\infty)$. Move one factor down: $\frac{\ln x}{1/x}$, which is $\frac{-\infty}{\infty}$.
3. L'Hospital: $\frac{1/x}{-1/x^2}=-x\to0$.
4. So the limit is $e^0=1$.

**Answer: (C) $1$** *Check:* at $x=0.01$ the value is $0.955$, and at $x=0.001$ it is $0.993$. It rises to 1 ✓. *Common mistake:* "0 to any power is 0" gives (A). Stopping at the power's limit $0$ and forgetting to put it back on $e$ also gives (A).

**50.** *Type:* count the breaks. The signs: "number of real $x$" and "not continuous". The note in brackets is a hint: points where $f$ is not defined count too. *Method, and why:* $f$ is made of continuous pieces, so it can break only where something is not allowed: the log of 0, or division by 0. Look for these two.

1. $\ln|x|$ needs $|x|>0$. It fails at $x=0$. So $f(0)$ is not defined: one point.
2. The bottom must not be 0. $\ln|x|=0$ means $|x|=1$, so $x=1$ and $x=-1$: two more points.
3. Everywhere else $\ln|x|$ is continuous and not zero, so $f$ is continuous.
4. Total: $x=-1,0,1$, which is 3.

**Answer: $3$** *Check:* look at each point. Near $\pm1$, $f\to\pm\infty$: a real break. Near 0, $\ln|x|\to-\infty$, so $f\to0$: the limit exists, but $f(0)$ is missing, so it is a hole. It still counts, by the note ✓. *Common mistake:* forgetting $x=0$ gives 2. Forgetting the modulus, and so $x=-1$, also gives 2.

**51.** *Type:* "must be true" theory question. The signs: "differentiable" and equal end values $f(0)=f(2)$. That is exactly Rolle's theorem. *Method, and why:* prove a statement from a theorem, or break it with one example. We need no formula for $f$.

1. **(A)** $f$ is differentiable, so it is also continuous, and $f(0)=f(2)$. All conditions of Rolle's theorem hold, so $f'(c)=0$ for some $c$ in $(0,2)$. **True.**
2. **(B)** "Differentiable" does not say that $f'$ is continuous. Example: $f=5+x^2(x-2)\sin\frac1x$ with $f(0)=5$. Then $f(2)=5$ too, and $f'$ exists everywhere, but near 0 it swings between about $-2$ and $2$. **False.**
3. **(C)** Take $f=5+x(2-x)$. Then $f(0)=f(2)=5$, but between 0 and 2 both $x$ and $2-x$ are positive, so $f>5$ all the way. **False.**
4. **(D)** The formula is given: $\frac{f(2)-f(0)}2=\frac{5-5}2=0$. **True.**

**Answer: (A), (D)** *Check:* sketch a hill that starts and ends at height 5. It has a flat top, so (A) ✓. It never returns to height 5 inside, so (C) ✗. *Common mistake:* choosing (C) by thinking that IVT gives it. IVT gives values **between** the end values, and here both ends are 5, so it gives nothing new.

**52.** *Type:* $\frac00$ limit with sines. The signs: $x\to0$, and only sine and tangent. *Method, and why:* split the fraction into two standard limits. Splitting is allowed because both parts have finite limits.

1. $\frac{\sin5x-\sin3x}{\tan x}=\frac{\sin5x}{\tan x}-\frac{\sin3x}{\tan x}$.
2. First: $\frac{5x}{x}=5$. Second: $\frac{3x}x=3$.
3. $5-3=2$.

**Answer: $2$** *Check:* L'Hospital: $\frac{5\cos5x-3\cos3x}{\sec^2x}\to\frac{5-3}1=2$ ✓. At $x=0.01$ the value is $1.998$ ✓. *Why is replacing inside a difference safe here?* Because $5x-3x=2x$ does not cancel to 0. In Q.40 everything cancelled, so the next term was needed.

**53.** *Type:* Taylor coefficient about a point other than 0. The signs: "Taylor series", "about $x=1$" and "$(x-1)^2$". *Method, and why:* put $x=1+h$ and use the known series of $\ln(1+h)$. We want the coefficient of $h^2$.

1. $x=1+h$, so $h=x-1$.
2. $\ln x=\ln(1+h)=h-\frac{h^2}2+\frac{h^3}3-\dots$
3. The coefficient of $h^2=(x-1)^2$ is $-\frac12$.

**Answer: (D) $-\frac12$** *Check:* $\frac{f''(1)}{2!}$: $f'=\frac1x$, $f''=-\frac1{x^2}$, $f''(1)=-1$, so $-\frac12$ ✓. With $h=0.1$: $\ln1.1=0.0953$ and $0.1-0.005=0.095$ ✓. *Common mistake:* forgetting $2!$ gives (B). The graph of $\ln x$ bends down, so the sign must be minus: (A) and (C) are out.

**54.** *Type:* limit of the form $1^\infty$. The signs: $x\to\infty$, the base $\frac{x+3}{x-1}\to1$, and the power $x+2\to\infty$. *Method, and why:* use $e^L$ with $L=\lim(\text{power})(\text{base}-1)$. "Base minus 1" is one short subtraction.

1. Base minus 1: $\frac{x+3}{x-1}-1=\frac{(x+3)-(x-1)}{x-1}=\frac4{x-1}$. Careful: $3-(-1)=4$.
2. Times the power: $L=\lim_{x\to\infty}\frac{4(x+2)}{x-1}$.
3. Divide top and bottom by $x$: $\frac{4(1+2/x)}{1-1/x}\to4$.
4. The limit is $e^4$.

**Answer: (B) $e^4$** *Check:* at $x=1000$ the value is $54.8$, and $e^4=54.6$ ✓. *Common mistake:* $3-1=2$ in step 1 gives (A). Looking only at the $+3$ gives (C). "$1^\infty=1$" gives (D).

**55.** *Type:* a function made with max. The signs: $\max(x,x^2)$ and questions about corners. *Method, and why:* first turn "max" into rules. Find where the two curves cross, and see which one is higher in each part. The crossings are the only places where a corner can be.

1. $x^2-x=x(x-1)$. It is zero at 0 and 1. Between them it is negative, so $x$ is higher there. Outside, $x^2$ is higher.
2. So $f=x^2$ for $x\le0$, $f=x$ for $0\le x\le1$, and $f=x^2$ for $x\ge1$.
3. **(B)** The pieces are continuous and they meet: at 0 both are 0, and at 1 both are 1. **True.**
4. **(A)** At $x=1$: the left slope is 1 (from $x$) and the right slope is $2x=2$. They differ. **False.**
5. **(C)** At $x=0$: the left slope is $2x=0$ and the right slope is 1. They differ. So there are corners at 0 and at 1, and nowhere else. Exactly two. **True.**
6. **(D)** $x^2\ge0$ on the outer parts and $x\ge0$ on the middle part, so $f\ge0$. And $f(0)=0$. **True.**

**Answer: (B), (C), (D)** *Check:* test one number in each part. $x=-1$: $\max(-1,1)=1=x^2$. $x=0.5$: $\max(0.5,0.25)=0.5=x$. $x=2$: $\max(2,4)=4=x^2$ ✓. *Common mistake:* thinking $x^2$ is always bigger than $x$. Between 0 and 1 squaring makes a number **smaller**. With $f=x^2$ everywhere you would choose (A) and lose (C).

**56.** *Type:* find the constant for continuity. The signs: a formula for $x\ne0$, a value $f(0)=8$, and the word "continuous". *Method, and why:* continuity says $\lim_{x\to0}f(x)=8$. Find the limit in terms of $k$, then solve. Everything is a product or a quotient, so small-$x$ replacements are safe.

1. Top: $1-\cos kx\approx\frac{(kx)^2}2=\frac{k^2x^2}2$. The $k$ is squared too.
2. Bottom: $x\sin x\approx x\cdot x=x^2$.
3. The limit is $\frac{k^2}2$.
4. $\frac{k^2}2=8$ gives $k^2=16$, so $k=\pm4$.
5. The question says $k>0$, so $k=4$.

**Answer: $4$** *Check:* with $k=4$ and $x=0.01$ the value is $7.999$ ✓. *Common mistake:* forgetting to square $k$: $\frac k2=8$ gives 16. Forgetting the $\frac12$ gives $\sqrt8=2.83$.

**57.** *Type:* four $1^\infty$ limits. The signs: "equal to $e$", and in every option the base goes to 1 while the power goes to infinity. *Method, and why:* use one test for all: find $L=\lim(\text{power})\times(\text{base}-1)$. The limit is $e^L$, so it equals $e$ only when $L=1$.

1. **(A)** $x\cdot\frac1x=1$, so the limit is $e^1$. **True.**
2. **(B)** $x\cdot\frac1{x^2}=\frac1x\to0$, so the limit is $e^0=1$. **False.**
3. **(C)** $\frac1x\cdot x=1$. The limit is $e$. **True.**
4. **(D)** Base minus 1 is $x-1$, and the power is $\frac1{x-1}$. The product is $1$. The limit is $e$. **True.**

**Answer: (A), (C), (D)** *Check:* for (B) at $x=100$: $(1.0001)^{100}=1.01$, near 1 ✓. For (D) at $x=1.001$: $(1.001)^{1000}=2.717$, near $e$ ✓. *Common mistake:* choosing (B) because it "looks like" $\left(1+\frac1x\right)^x$. The power must match the small part: $\left(1+\frac1{x^2}\right)^{x^2}$ would give $e$.

**58.** *Type:* $\frac00$ limit where the first terms cancel. The signs: $x\cos x-\sin x$ is about $x-x$, and the bottom is about $x^3$. *Method, and why:* the $x$ terms cancel, so go up to $x^3$ on top. Series are safest here. L'Hospital also works, but with a product below it gets long unless you first replace $\sin x$ by $x$ in the bottom.

1. $x\cos x=x\left(1-\frac{x^2}2+\dots\right)=x-\frac{x^3}2+\dots$
2. $\sin x=x-\frac{x^3}6+\dots$
3. Subtract: $-\frac{x^3}2+\frac{x^3}6=\left(-\frac36+\frac16\right)x^3=-\frac{x^3}3$.
4. Bottom: $x^2\sin x\approx x^2\cdot x=x^3$.
5. The ratio is $-\frac13=-0.33$.

**Answer: $-0.33$** *Check:* replace the bottom by $x^3$ and use L'Hospital: the top's derivative is $\cos x-x\sin x-\cos x=-x\sin x$, so $\frac{-x\sin x}{3x^2}\to-\frac13$ ✓. At $x=0.1$ the value is $-0.3336$ ✓. *Common mistake:* taking $\sin x\approx x$ on top as well leaves only $-\frac{x^3}2$ and gives $-0.5$. Losing the minus sign gives $0.33$.

**59.** *Type:* derivative of an inverse function. The signs: "inverse function" and $g'$ at a number. *Method, and why:* finding a formula for $g$ means solving a cubic. We don't need it. If $f(a)=b$, then $g'(b)=\frac1{f'(a)}$. The reason: the inverse swaps "up" and "across", so its slope is one over the slope.

1. We need $g'(2)$. Here 2 is an **output** of $f$. So first find $a$ with $f(a)=2$.
2. $a^3+2a-1=2$, so $a^3+2a=3$. Try small whole numbers: $a=1$ gives $1+2=3$ ✓.
3. It is the only one: $f'(x)=3x^2+2$ is always positive, so $f$ always goes up and never repeats a value.
4. $f'(1)=3+2=5$.
5. $g'(2)=\frac15$.

**Answer: (B) $\frac15$** *Check:* $f(1.01)=1.030301+2.02-1=2.0503$. So when the input of $g$ goes from 2 to $2.0503$, its output goes from 1 to $1.01$. The slope is $\frac{0.01}{0.0503}=0.199$ ✓. *Common mistake:* using $x=2$ in $f'$: $f'(2)=14$ gives (A). Forgetting "one over" gives (C) or (D).

**60.** *Type:* two-variable theory at the origin. The signs: $f(x,y)$ with a separate value at $(0,0)$ and the bottom $\sqrt{x^2+y^2}$, which is simply $r$. *Method, and why:* use polar form, because then one line handles every direction.

1. $f=\frac{r\cos\theta\cdot r\sin\theta}r=r\cos\theta\sin\theta$.
2. **(A)** $|f|\le r\to0=f(0,0)$. **True.**
3. **(B)** On the $x$-axis $y=0$, so $f(h,0)=0$ and $f_x=\lim_{h\to0}\frac{0-0}h=0$. **True.** In the same way $f_y=0$.
4. **(D)** A straight line means a fixed $\theta$. Then $f=r\cdot(\text{a fixed number})\to0$. **True.** (It also follows from (A).)
5. **(C)** Differentiable needs $\frac{f-0-0}r\to0$. But $\frac fr=\cos\theta\sin\theta$, which is $\frac12$ at $\theta=45^\circ$ for every $r$. **False.**

**Answer: (A), (B), (D)** *Check:* walk along $y=x$: $f=\frac{x^2}{\sqrt2|x|}=\frac{|x|}{\sqrt2}$, which has a corner at 0. So $f$ can't be differentiable ✓. *Common mistake:* adding (C) because $f$ is continuous and the partials exist. Compare Q.23: with $x^2+y^2$ below, even continuity fails. One power of $r$ makes the difference.

**61.** *Type:* long sum that turns into an integral. The signs: $n\to\infty$, a sum with $n$ terms on top, and a power of $n$ below. *Method, and why:* no simple formula exists for $\sqrt1+\dots+\sqrt n$. But after taking out $\frac1n$, everything is written with $\frac kn$, so it is an area.

1. The bottom is $n\cdot\sqrt n$. Give $\sqrt n$ to each term: $\frac{\sqrt k}{\sqrt n}=\sqrt{\frac kn}$.
2. The expression is $\frac1n\sum_{k=1}^n\sqrt{\frac kn}$.
3. Replace $\frac kn$ by $x$ and $\frac1n$ by $dx$, with $x$ from 0 to 1: $\int_0^1\sqrt x\thinspace dx$.
4. $\int_0^1x^{1/2}\thinspace dx=\left[\frac23x^{3/2}\right]_0^1=\frac23$.
5. $\frac23=0.67$.

**Answer: $0.67$** *Check:* for $n=100$ the real value is $0.671$ ✓. Also, each $\sqrt{\frac kn}$ is at most 1, so the average must be below 1. *Common mistake:* looking only at the last term $\frac{\sqrt n}{n\sqrt n}=\frac1n$ and answering 0. There are $n$ terms.

**62.** *Type:* a rule for all $x,y$ in place of a formula. The signs: an inequality with $|f(x)-f(y)|$ and a **square** on the right. *Method, and why:* $\frac{f(x)-f(y)}{x-y}$ is a slope. So divide by $|x-y|$ and see what the slope can be. The square leaves one factor $|x-y|$, and that goes to 0.

1. For $x\ne y$ divide by $|x-y|$: $\left|\frac{f(x)-f(y)}{x-y}\right|\le|x-y|$. (Because $(x-y)^2=|x-y|^2$.)
2. Let $x\to y$. The right side goes to 0, so by squeeze the slope goes to 0.
3. So $f'(y)=0$, and this is true for every $y$.
4. A function with slope 0 everywhere is constant.
5. $f(0)=3$, so $f(5)=3$.

**Answer: (B) $3$** *Check without derivatives:* go from 0 to 5 in $n$ equal steps. Each step changes $f$ by at most $\left(\frac5n\right)^2$, so the total change is at most $n\cdot\frac{25}{n^2}=\frac{25}n$. With $n$ as large as we like, the change is 0 ✓. *Common mistake:* using the rule once with $x=5,y=0$ gives $|f(5)-3|\le25$, and then choosing $3+25=28$, option (C). That is only a limit on the size, not the value.

**63.** *Type:* a rational/irrational function. The signs: the two words "rational" and "irrational". *Method, and why:* near every point there are both kinds of numbers. So the limit exists only where the two rules give the **same** number. Set the rules equal first.

1. $x^2=2x-1$ gives $x^2-2x+1=0$, so $(x-1)^2=0$ and $x=1$. Only one point.
2. **(A)** Near 0, rational points give $x^2\to0$, but irrational points give $2x-1\to-1$. Different. **False.**
3. **(B)** Near 1, both rules go to 1. And $f(1)=1^2=1$, because 1 is rational. **True.**
4. **(D)** At any other $a$ the two rules go to $a^2$ and $2a-1$, which differ by step 1. So there is no limit. **True.**
5. **(C)** Use the definition with $x=1+h$. Rational $x$: $\frac{(1+h)^2-1}h=\frac{2h+h^2}h=2+h\to2$. Irrational $x$: $\frac{2(1+h)-1-1}h=\frac{2h}h=2$. Both go to 2. So $f'(1)=2$. **True.**

**Answer: (B), (C), (D)** *Check:* sketch. $y=2x-1$ is the tangent line to $y=x^2$ at $x=1$. The two graphs touch there with the same height and the same slope 2, and they never meet again ✓. *Common mistake:* "$f$ is broken almost everywhere, so it can't have a derivative" loses (C). One point is enough if both rules agree in value and in slope.

**64.** *Type:* limit with an integral on top. The signs: $\int_0^{x^2}$, and at $x=0$ the form is $\frac00$. *Method, and why:* first ask whether the integral is easy. Here it is: $e^t$ integrates to itself. So do it, and no Leibniz rule is needed.

1. $\int_0^{x^2}e^t\thinspace dt=\left[e^t\right]_0^{x^2}=e^{x^2}-1$.
2. For small $u$, $e^u-1\approx u$. With $u=x^2$ the top is $\approx x^2$.
3. Bottom: $1-\cos x\approx\frac{x^2}2$.
4. The ratio is $\frac{x^2}{x^2/2}=2$.

**Answer: $2$** *Check:* L'Hospital with Leibniz: the top's derivative is $e^{x^2}\cdot2x$ and the bottom's is $\sin x$. $\frac{2xe^{x^2}}{\sin x}\to2$ ✓. At $x=0.1$ the value is $2.01$ ✓. *Common mistake:* forgetting the factor $2x$ (the derivative of the upper limit $x^2$). Then $\frac{e^{x^2}}{\sin x}$ blows up. If a limit that should be finite blows up, look for this slip.

**65.** *Type:* four limits at infinity, true or false. The signs: roots with $\infty-\infty$ in (A) and (B), $[x]$ in (C), $\cos x$ in (D). *Method, and why:* each option has its own tool: conjugate for the roots, squeeze for $[x]$ and $\cos x$. For $x\to-\infty$ put $x=-t$ first, because a root with negative $x$ causes most sign mistakes.

1. **(A)** Conjugate: $\frac{(x^2+x)-x^2}{\sqrt{x^2+x}+x}=\frac x{\sqrt{x^2+x}+x}$. Divide by $x>0$: $\frac1{\sqrt{1+\frac1x}+1}\to\frac12$. **True.**
2. **(B)** Put $x=-t$ with $t\to+\infty$: $\sqrt{t^2-t}-t$. Conjugate: $\frac{(t^2-t)-t^2}{\sqrt{t^2-t}+t}=\frac{-t}{\sqrt{t^2-t}+t}$. Divide by $t$: $\frac{-1}{\sqrt{1-\frac1t}+1}\to-\frac12$. **True.**
3. **(C)** Always $x-1<[x]\le x$. Divide by $x>0$: $1-\frac1x<\frac{[x]}x\le1$. Both ends go to 1, so the limit **exists** and is 1. The statement says it does not exist. **False.**
4. **(D)** $\frac{3x+\cos x}x=3+\frac{\cos x}x$. Since $|\cos x|\le1$, $\left|\frac{\cos x}x\right|\le\frac1{|x|}\to0$. The limit is 3. **True.**

**Answer: (A), (B), (D)** *Check:* at $x=100$, (A) gives $0.499$. At $x=-100$, (B) gives $\sqrt{9900}-100=-0.501$ ✓. For (C), $\frac{[100.7]}{100.7}=0.993$, near 1 ✓. *Common mistake:* in (B), writing $\sqrt{x^2}=x$ for negative $x$. It is $-x$. Choosing (C) because $[x]$ jumps is also wrong: the jumps have size 1, and 1 divided by a huge $x$ is nothing.
