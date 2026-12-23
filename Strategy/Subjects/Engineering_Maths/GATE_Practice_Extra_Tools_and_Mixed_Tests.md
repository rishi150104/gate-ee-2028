# GATE practice: extra tools and two mixed tests (65 questions)

This file goes with **Chapter 13** of `Limits_Continuity_Differentiability_From_Zero.md`. Answers and methods are at the end: **try first, then check**.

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
