# GATE practice problems: Limits (100 questions)

Easy to hard. 50 real GATE questions and 50 new ones written for this set. Answers with a one-line method are at the end: **try first, then check**.

| Level | Questions | GATE PYQs | New |
|---|---|---|---|
| Level 1: Basic | 1-15 | 5 | 10 |
| Level 2: Easy to medium | 16-40 | 13 | 12 |
| Level 3: GATE level | 41-80 | 22 | 18 |
| Level 4: Mixed test | 81-100 | 10 | 10 |

**The most important habit:** before you write anything, say **which type it is, which method you will use, why it is allowed, and roughly how big the answer should be.** Rewriting the question is only one of the steps. After solving, check your answer before you look at the key.

**How to use it**
1. Do about 10 a day, in order. Write the working; don't solve in your head.
2. Wrong or stuck for 5 minutes? Mark it, read the method, and redo it the next day without looking.
3. Stuck on a type? Go to that section of `GATE_Limits_Complete_Guide.md` (to choose a method: §0 and §12.2).
4. Take Level 4 in one sitting. **17 out of 20 or more** means the topic is done. Repeat your wrong ones after 3 weeks.

MCQ = one correct option. MSQ = one or more correct. NAT = type a number. "New" = not from a GATE paper.
Every answer was checked by computer: the limits numerically to high precision, and the few conceptual ones with a direct check. All 300 questions in the three sets were then solved a second time by separate solvers who could not see this key; every answer agreed.


---

## Level 1: Basic

15 questions. Aim: under 1 minute each, all correct.

**1.** Find $\displaystyle\lim_{x\to 2}(x^2+3x-1)$. *(New; 1 mark, NAT)*

**2.** Find $\displaystyle\lim_{x\to 3}\frac{x^2-9}{x-3}$. *(New; 1 mark, NAT)*

**3.** Find $\displaystyle\lim_{x\to 1}\frac{x^2-3x+2}{x^2-1}$. *(New; 1 mark, MCQ)*

(A) $\frac{1}{2}$ &emsp; (B) $-\frac{1}{2}$ &emsp; (C) $0$ &emsp; (D) does not exist

**4.** What is $\displaystyle\lim_{\theta\to0}\frac{\sin\theta}{\theta}$ equal to? *(ME 2011, Q.13; 1 mark, MCQ)*

(A) $\theta$ &emsp; (B) $\sin\theta$ &emsp; (C) $0$ &emsp; (D) $1$

**5.** Find $\displaystyle\lim_{x\to 0}\frac{\sin5x}{x}$. *(New; 1 mark, NAT)*

**6.** $\displaystyle\lim_{\theta \to 0} \frac{\sin(\theta/2)}{\theta}$ is *(EC 2007, Q.4; 1 mark, MCQ)*

(A) $0.5$ &emsp; (B) $1$ &emsp; (C) $2$ &emsp; (D) not defined

**7.** The $\displaystyle\lim_{x\to0}\frac{\sin\left[\frac23x\right]}{x}$ is (Note: these are ordinary brackets, not the greatest integer function.) *(CE 2010, Q.1; 1 mark, MCQ)*

(A) $\frac{2}{3}$ &emsp; (B) $1$ &emsp; (C) $\frac{3}{2}$ &emsp; (D) $\infty$

**8.** Find $\displaystyle\lim_{x\to 0}\frac{\tan3x}{\sin7x}$. *(New; 1 mark, MCQ)*

(A) $\frac{3}{7}$ &emsp; (B) $\frac{7}{3}$ &emsp; (C) $1$ &emsp; (D) $0$

**9.** Which one of the following is correct? *(CE 2019 Set 1, Q.1; 1 mark, MCQ)*

- (A) $\lim_{x\to0}\left(\frac{\sin4x}{\sin2x}\right)=2$ and $\lim_{x\to0}\left(\frac{\tan x}{x}\right)=1$
- (B) $\lim_{x\to0}\left(\frac{\sin4x}{\sin2x}\right)=1$ and $\lim_{x\to0}\left(\frac{\tan x}{x}\right)=1$
- (C) $\lim_{x\to0}\left(\frac{\sin4x}{\sin2x}\right)=\infty$ and $\lim_{x\to0}\left(\frac{\tan x}{x}\right)=1$
- (D) $\lim_{x\to0}\left(\frac{\sin4x}{\sin2x}\right)=2$ and $\lim_{x\to0}\left(\frac{\tan x}{x}\right)=\infty$

**10.** Find $\displaystyle\lim_{x\to 0}\frac{e^{5x}-1}{x}$. *(New; 1 mark, NAT)*

**11.** Find $\displaystyle\lim_{x\to 0}\frac{\ln(1+3x)}{x}$. *(New; 1 mark, MCQ)*

(A) $0$ &emsp; (B) $1$ &emsp; (C) $3$ &emsp; (D) $\frac{1}{3}$

**12.** The value of $\displaystyle\lim_{x \to \infty}\frac{x^2-5x+4}{4x^2+2x}$ is *(CE 2020 Set 1, Q.2; 1 mark, MCQ)*

(A) $0$ &emsp; (B) $\frac{1}{4}$ &emsp; (C) $\frac{1}{2}$ &emsp; (D) $1$

**13.** Find $\displaystyle\lim_{x\to \infty}\frac{3x+5}{2x^2+1}$. *(New; 1 mark, MCQ)*

(A) $0$ &emsp; (B) $\frac{3}{2}$ &emsp; (C) $5$ &emsp; (D) $\infty$

**14.** Find $\displaystyle\lim_{x\to 4}\frac{\sqrt x-2}{x-4}$. *(New; 1 mark, NAT)*

**15.** Find $\displaystyle\lim_{x\to 0^-}\frac{|x|}{x}$. *(New; 1 mark, MCQ)*

(A) $1$ &emsp; (B) $-1$ &emsp; (C) $0$ &emsp; (D) does not exist


---

## Level 2: Easy to medium

25 questions, one trick each. Aim: under 2 minutes each.

**16.** Which one of the following is the CORRECT value of $y = \displaystyle\lim_{x\to0}\frac{2x}{e^x-1}$? *(CH 2023, Q.11; 1 mark, MCQ)*

(A) $1$ &emsp; (B) $2$ &emsp; (C) $0$ &emsp; (D) $\infty$

**17.** $\displaystyle\lim_{x \to 0}\left(\frac{e^{2x}-1}{\sin(4x)}\right)$ is equal to *(ME 2014 Set 2, Q.2; 1 mark, MCQ)*

(A) $0$ &emsp; (B) $0.5$ &emsp; (C) $1$ &emsp; (D) $2$

**18.** $\displaystyle\lim_{x \to 0}\frac{\log_e(1+4x)}{e^{3x}-1}$ is equal to *(ME 2016 Set 3, Q.2; 1 mark, MCQ)*

(A) $0$ &emsp; (B) $\frac{1}{12}$ &emsp; (C) $\frac{4}{3}$ &emsp; (D) $1$

**19.** The value of $\displaystyle\lim_{x \to 0}\left(\frac{1-\cos x}{x^2}\right)$ is *(ME 2021 Set 1, Q.2; 1 mark, MCQ)*

(A) $\frac{1}{4}$ &emsp; (B) $\frac{1}{3}$ &emsp; (C) $\frac{1}{2}$ &emsp; (D) $1$

**20.** Find $\displaystyle\lim_{x\to 0}\frac{1-\cos4x}{x\sin x}$. *(New; 1 mark, MCQ)*

(A) $2$ &emsp; (B) $4$ &emsp; (C) $8$ &emsp; (D) $16$

**21.** Find $\displaystyle\lim_{x\to 0}\frac{\cos3x-\cos5x}{x^2}$. *(New; 1 mark, NAT)*

**22.** The value of $\displaystyle\lim_{x \to 0}\frac{x^3-\sin(x)}{x}$ is *(ME 2017 Set 1, Q.2; 1 mark, MCQ)*

(A) $0$ &emsp; (B) $3$ &emsp; (C) $1$ &emsp; (D) $-1$

**23.** $\displaystyle\lim_{x \to 0}\left(\frac{\tan x}{x^2-x}\right)$ is equal to ______. *(CE 2017 Set 1, Q.21; 1 mark, NAT)*

**24.** The value of $\displaystyle\lim_{x\to8}\frac{x^{1/3}-2}{x-8}$ is *(ME 2008, Q.3; 1 mark, MCQ)*

(A) $\frac{1}{16}$ &emsp; (B) $\frac{1}{12}$ &emsp; (C) $\frac{1}{8}$ &emsp; (D) $\frac{1}{4}$

**25.** Find $\displaystyle\lim_{x\to 1}\frac{x^{10}-1}{x^4-1}$. *(New; 1 mark, NAT)*

**26.** Find $\displaystyle\lim_{x\to 0}\frac{\sqrt{1+x}-\sqrt{1-x}}{x}$. *(New; 1 mark, NAT)*

**27.** Find $\displaystyle\lim_{x\to 0}\frac{3^x-2^x}{x}$. *(New; 1 mark, MCQ)*

(A) $0$ &emsp; (B) $1$ &emsp; (C) $\frac{\ln 3}{\ln 2}$ &emsp; (D) $\ln{\left(\frac{3}{2} \right)}$

**28.** Find $\displaystyle\lim_{x\to \pi/2}\frac{\cos x}{x-\frac\pi2}$. *(New; 1 mark, MCQ)*

(A) $1$ &emsp; (B) $-1$ &emsp; (C) $0$ &emsp; (D) does not exist

**29.** The limit of $\dfrac{\sin x}{x}$ as $x\to\infty$ is *(CH 2008, Q.3; 1 mark, MCQ)*

(A) $-1$ &emsp; (B) $0$ &emsp; (C) $1$ &emsp; (D) $\infty$

**30.** $\displaystyle\lim_{x \to \infty}\left(\frac{x+\sin x}{x}\right)$ equals to *(CE 2014 Set 1, Q.1; 1 mark, MCQ)*

(A) $-\infty$ &emsp; (B) $0$ &emsp; (C) $1$ &emsp; (D) $\infty$

**31.** The value of $\displaystyle\lim_{x \to \infty}\frac{\sqrt{9x^2+2020}}{x+7}$ is *(CE 2020 Set 2, Q.2; 1 mark, MCQ)*

(A) $\frac{7}{9}$ &emsp; (B) $1$ &emsp; (C) $3$ &emsp; (D) indeterminable

**32.** Find $\displaystyle\lim_{x\to -\infty}\frac{\sqrt{4x^2+1}}{x+3}$. *(New; 1 mark, MCQ)*

(A) $2$ &emsp; (B) $-2$ &emsp; (C) $4$ &emsp; (D) $-\infty$

**33.** What is $\lim_{x\to0} f(x)$, where $f(x) = x\sin\dfrac1x$? *(IN 2023, Q.23; 1 mark, MCQ)*

(A) $0$ &emsp; (B) $1$ &emsp; (C) $\infty$ &emsp; (D) Limit does not exist

**34.** Find $\displaystyle\lim_{x\to 0}\frac{x^2\sin(1/x)}{\sin x}$. *(New; 1 mark, MCQ)*

(A) $0$ &emsp; (B) $1$ &emsp; (C) $\infty$ &emsp; (D) does not exist

**35.** Find $\displaystyle\lim_{x\to \infty}\frac{\ln x}{\sqrt x}$. *(New; 1 mark, NAT)*

**36.** $[x]$ is the greatest integer less than or equal to $x$. Find $\displaystyle\lim_{x\to 2^-}(x+[x])$. *(New; 1 mark, NAT)*

**37.** The value of $\displaystyle\lim_{x\to\infty}\left(1+\frac1x\right)^x$ is *(EC 2014 Set 2, Q.4; 1 mark, MCQ)*

(A) $\ln 2$ &emsp; (B) $1.0$ &emsp; (C) $e$ &emsp; (D) $\infty$

**38.** $\displaystyle\lim_{x \to \infty}\left(1+\frac1x\right)^{2x}$ is equal to *(CE 2015 Set 2, Q.14; 1 mark, MCQ)*

(A) $e^{-2}$ &emsp; (B) $e$ &emsp; (C) $1$ &emsp; (D) $e^2$

**39.** Find $\displaystyle\lim_{x\to \infty}\left(1-\frac3x\right)^x$. *(New; 1 mark, MCQ)*

(A) $1$ &emsp; (B) $0$ &emsp; (C) $e^{3}$ &emsp; (D) $e^{-3}$

**40.** Find $\displaystyle\lim_{x\to 0}(1+2x)^{3/x}$. *(New; 1 mark, MCQ)*

(A) $e^{2}$ &emsp; (B) $e^{3}$ &emsp; (C) $e^{6}$ &emsp; (D) $1$


---

## Level 3: GATE level

40 questions. Aim: 2 to 3 minutes for 1 mark, 4 to 5 for 2 marks.

**41.** The value of $\displaystyle\lim_{x \to 0}\frac{1-\cos(x^2)}{2x^4}$ is *(ME 2015 Set 1, Q.14; 1 mark, MCQ)*

(A) $0$ &emsp; (B) $\frac{1}{2}$ &emsp; (C) $\frac{1}{4}$ &emsp; (D) undefined

**42.** The value of $\displaystyle\lim_{x \to 0}\left(\frac{-\sin x}{2\sin x+x\cos x}\right)$ is ______. *(ME 2015 Set 3, Q.26; 1 mark, NAT)*

**43.** The following inequality is true for all $x$ close to 0: $\ 2-\dfrac{x^2}{3} < \dfrac{x\sin x}{1-\cos x} < 2$. What is the value of $\displaystyle\lim_{x\to0}\frac{x\sin x}{1-\cos x}$? *(CE 2019 Set 2 (PDF header: Set No 3), Q.3; 1 mark, MCQ)*

(A) $0$ &emsp; (B) $\frac{1}{2}$ &emsp; (C) $1$ &emsp; (D) $2$

**44.** At $t = 0$, the function $f(t) = \dfrac{\sin t}{t}$ has (Note: take $f(0)=1$, its limiting value.) *(EE 2010, Q.26; 2 marks, MCQ)*

(A) a minimum &emsp; (B) a discontinuity &emsp; (C) a point of inflection &emsp; (D) a maximum

**45.** Find $\displaystyle\lim_{x\to 0}\frac{e^{x^2}-\cos x}{x^2}$. *(New; 1 mark, MCQ)*

(A) $\frac{1}{2}$ &emsp; (B) $1$ &emsp; (C) $\frac{3}{2}$ &emsp; (D) $2$

**46.** Find $\displaystyle\lim_{x\to 0}\frac{1-\cos x\cos2x}{x^2}$. *(New; 1 mark, NAT)*

**47.** Find $\displaystyle\lim_{x\to 0}\frac{\tan x-\sin x}{x^3}$. *(New; 1 mark, NAT)*

**48.** $\displaystyle\lim_{x \to 0}\frac{e^x-\left(1+x+\frac{x^2}{2}\right)}{x^3} =$ *(ME 2007, Q.27; 2 marks, MCQ)*

(A) $0$ &emsp; (B) $\frac{1}{6}$ &emsp; (C) $\frac{1}{3}$ &emsp; (D) $1$

**49.** $\displaystyle\lim_{n\to\infty}\left(\sqrt{n^2+n}-\sqrt{n^2+1}\right)$ is ______. *(IN 2016, Q.2; 1 mark, NAT)*

**50.** $\displaystyle\lim_{x \to \infty}\sqrt{x^2+x-1}-x$ is *(ME 2016 Set 3, Q.28; 2 marks, MCQ)*

(A) $0$ &emsp; (B) $\infty$ &emsp; (C) $\frac{1}{2}$ &emsp; (D) $-\infty$

**51.** The value of the expression $\displaystyle\lim_{x\to\pi/2}\left|\frac{\tan x}{x}\right|$ is *(CH 2019, Q.2; 1 mark, MCQ)*

(A) $\infty$ &emsp; (B) $0$ &emsp; (C) $1$ &emsp; (D) $-1$

**52.** The value of the limit $\displaystyle\lim_{x\to\pi/2}\frac{\cos x}{(x-\pi/2)^3}$ is *(CH 2009, Q.21; 2 marks, MCQ)*

(A) $-\infty$ &emsp; (B) $0$ &emsp; (C) $1$ &emsp; (D) $\infty$

**53.** Find $\displaystyle\lim_{x\to \infty}\frac{3x-\cos x}{2x+\sin x}$. *(New; 1 mark, MCQ)*

(A) $0$ &emsp; (B) $1$ &emsp; (C) $\frac{3}{2}$ &emsp; (D) does not exist

**54.** If $y = e^{-x^2}$, then the value of $\displaystyle\lim_{x\to\infty}\frac1x\frac{dy}{dx}$ is ______. *(CH 2018, Q.46; 2 marks, NAT)*

**55.** Find $\displaystyle\lim_{x\to \infty}\left(\frac{2x+3}{2x-1}\right)^x$. *(New; 1 mark, MCQ)*

(A) $1$ &emsp; (B) $e^2$ &emsp; (C) $e^4$ &emsp; (D) $e^{3/2}$

**56.** Find $\displaystyle\lim_{x\to 0}(\cos x)^{1/x^2}$. *(New; 1 mark, MCQ)*

(A) $1$ &emsp; (B) $e^{-1}$ &emsp; (C) $e^{-1/2}$ &emsp; (D) $e^{1/2}$

**57.** The expression for computing the effective interest rate $(i_{eff})$ using continuous compounding for a nominal interest rate of 5% is $\ i_{eff} = \displaystyle\lim_{m\to\infty}\left(1+\frac{0.05}{m}\right)^m-1$. The effective interest rate (in percentage) is ______ (rounded off to 2 decimal places). *(CE 2024 Set 2, Q.47; 2 marks, NAT)*

**58.** Find $\displaystyle\lim_{x\to 0^+}x^x$. *(New; 1 mark, MCQ)*

(A) $0$ &emsp; (B) $1$ &emsp; (C) $e$ &emsp; (D) does not exist

**59.** Find $\displaystyle\lim_{x\to \infty}(3^x+7^x)^{1/x}$. *(New; 1 mark, MCQ)*

(A) $3$ &emsp; (B) $7$ &emsp; (C) $10$ &emsp; (D) $e^7$

**60.** Find $\displaystyle\lim_{x\to 0}\left(\frac{2^x+8^x}{2}\right)^{1/x}$. *(New; 2 marks, NAT)*

**61.** Consider the limit: $\displaystyle\lim_{x\to1}\left(\frac{1}{\ln x}-\frac{1}{x-1}\right)$. The limit (correct up to one decimal place) is ______. *(CE 2021 Set 1, Q.18; 1 mark, NAT)*

**62.** Find $\displaystyle\lim_{x\to 0}\left(\frac1x-\frac{1}{e^x-1}\right)$. *(New; 2 marks, NAT)*

**63.** Consider the sequence $x_n = 0.5x_{n-1}+1,\ n = 1, 2, \dots$ with $x_0 = 0$. Then $\lim_{n\to\infty} x_n$ is *(IN 2021, Q.2; 1 mark, MCQ)*

(A) $0$ &emsp; (B) $1$ &emsp; (C) $2$ &emsp; (D) $\infty$

**64.** Find $\displaystyle\lim_{x\to 0}\frac{e^{1/x}-1}{e^{1/x}+1}$. *(New; 1 mark, MCQ)*

(A) $1$ &emsp; (B) $-1$ &emsp; (C) $0$ &emsp; (D) limit does not exist

**65.** $[\thinspace \cdot\thinspace ]$ is the greatest integer function. Find $\displaystyle\lim_{x\to 0}\left[\frac{\sin x}{x}\right]$. *(New; 1 mark, MCQ)*

(A) $0$ &emsp; (B) $1$ &emsp; (C) $-1$ &emsp; (D) limit does not exist

**66.** What is the value of $\displaystyle\lim_{x\to0,\ y\to0}\frac{xy}{x^2+y^2}$? *(CE 2016 Set 2, Q.5; 1 mark, MCQ)*

(A) $1$ &emsp; (B) $-1$ &emsp; (C) $0$ &emsp; (D) Limit does not exist

**67.** Find $\displaystyle\lim_{(x,y)\to(0,0)}\frac{x^2y}{x^4+y^2}$. *(New; 2 marks, MCQ)*

(A) $0$ &emsp; (B) $\frac{1}{2}$ &emsp; (C) $1$ &emsp; (D) limit does not exist

**68.** Which of the following limits is/are equal to 1? *(New; 2 marks, MSQ)*

- (A) $\lim_{x\to\infty}x^{1/x}$
- (B) $\lim_{x\to\infty}x\sin\frac1x$
- (C) $\lim_{x\to\infty}\frac{\sin x}{x}$
- (D) $\lim_{x\to\infty}\left(1+\frac{1}{x^2}\right)^x$

**69.** For a complex number $z$, $\displaystyle\lim_{z \to i} \frac{z^2+1}{z^3 + 2z - i(z^2+2)}$ is *(EE 2017 Set 1, Q.2; 1 mark, MCQ)*

(A) $-2i$ &emsp; (B) $-i$ &emsp; (C) $i$ &emsp; (D) $2i$

**70.** Consider the state space realization $\begin{bmatrix}\dot x_1\cr \dot x_2\end{bmatrix} = \begin{bmatrix}0&0\cr 0&-9\end{bmatrix}\begin{bmatrix}x_1\cr x_2\end{bmatrix} + \begin{bmatrix}0\cr 45\end{bmatrix}u(t)$ with $x_1(0)=x_2(0)=0$, where $u(t)$ is the unit step. The value of $\lim_{t\to\infty}\left|\sqrt{x_1^2(t)+x_2^2(t)}\right|$ is ______. *(EC 2017 Set 2, Q.19; 1 mark, NAT)*

**71.** A thermometer with time constant $\tau$, initially at the ambient temperature, is used to measure the temperature of a liquid in a bath. The excess temperatures of the thermometer and the liquid over the ambient are $\theta(t)$ and $\theta_l(t)$. If $\theta_l(t) = kt$, where $k$ is a constant, the steady state error $\lim_{t\to\infty}[\theta(t)-\theta_l(t)]$ is *(IN 2007, Q.41; 2 marks, MCQ)*

(A) $\infty$ &emsp; (B) $0$ &emsp; (C) $-k$ &emsp; (D) $-k \tau$

**72.** In a feedback control system, the forward path is $\dfrac{1}{s(s+1)}$ and the negative feedback path has gain $K$. The steady-state error $e_{ss} = \lim_{t\to\infty}(r(t)-y(t))$ due to a unit step reference $r(t)$ is (Note: take $K>0$, so that the loop is stable.) *(IN 2024, Q.44; 2 marks, MCQ)*

(A) $\frac{K - 1}{K}$ &emsp; (B) $\frac{1}{2}$ &emsp; (C) $0$ &emsp; (D) $\frac{1 - K}{K}$

**73.** Given $f(t) = \mathcal{L}^{-1}\left[\dfrac{3s+1}{s^3+4s^2+(K-3)s}\right]$. If $\lim_{t\to\infty} f(t) = 1$, then the value of $K$ is *(EC 2010, Q.31; 2 marks, MCQ)*

(A) $1$ &emsp; (B) $2$ &emsp; (C) $3$ &emsp; (D) $4$

**74.** Consider a system governed by $\dfrac{dx_1(t)}{dt} = x_2(t) - x_1(t)$ and $\dfrac{dx_2(t)}{dt} = x_1(t) - x_2(t)$. The initial conditions are such that $x_1(0) < x_2(0) < \infty$. Let $x_{1f} = \lim_{t\to\infty} x_1(t)$ and $x_{2f} = \lim_{t\to\infty} x_2(t)$. Which one of the following is true? *(EE 2018, Q.33; 2 marks, MCQ)*

(A) $x_{1f} < x_{2f} < \infty$ &emsp; (B) $x_{2f} < x_{1f} < \infty$ &emsp; (C) $x_{1f} = x_{2f} < \infty$ &emsp; (D) $x_{1f} = x_{2f} = \infty$

**75.** The limit $p = \displaystyle\lim_{x\to\pi}\left(\frac{x^2+\alpha x+2\pi^2}{x-\pi+2\sin x}\right)$ has a finite value for a real $\alpha$. The value of $\alpha$ and the corresponding limit $p$ are *(ME 2022 Set 1, Q.11; 1 mark, MCQ)*

(A) $\alpha=-3\pi$, and $p=\pi$ &emsp; (B) $\alpha=-2\pi$, and $p=2\pi$ &emsp; (C) $\alpha=\pi$, and $p=\pi$ &emsp; (D) $\alpha=2\pi$, and $p=3\pi$

**76.** If $\displaystyle\lim_{x\to 0}\frac{\sin2x+a\sin x}{x^3}$ is finite, then $a$ and the limit are *(New; 2 marks, MCQ)*

(A) $a=-2$, limit $=-1$ &emsp; (B) $a=-2$, limit $=1$ &emsp; (C) $a=2$, limit $=-1$ &emsp; (D) $a=-1$, limit $=-2$

**77.** Find $\displaystyle\lim_{x\to0^+}\frac{1}{x^3}\int_0^{x^2}\sin\sqrt t\thinspace dt$. *(New; 2 marks, MCQ)*

(A) $0$ &emsp; (B) $\frac{1}{3}$ &emsp; (C) $\frac{2}{3}$ &emsp; (D) $1$

**78.** Find $\displaystyle\lim_{n\to\infty}\sum_{k=1}^{n}\frac{1}{n+k}$. *(New; 2 marks, MCQ)*

(A) $0$ &emsp; (B) $1$ &emsp; (C) $\ln 2$ &emsp; (D) $\infty$

**79.** Find $\displaystyle\lim_{n\to\infty}\sum_{k=1}^{n}\frac{n}{n^2+k^2}$. *(New; 2 marks, MCQ)*

(A) $\frac{\pi}{4}$ &emsp; (B) $\frac{\pi}{2}$ &emsp; (C) $1$ &emsp; (D) $\ln 2$

**80.** The transfer function of a causal LTI system is $H(s) = 1/s$. If the input is $x(t) = [\sin(t)/\pi t]\thinspace u(t)$, where $u(t)$ is the unit step, the system output $y(t)$ as $t\to\infty$ is ______. (Note: read the input as $\frac{\sin t}{\pi t}$.) *(EC 2017 Set 2, Q.34; 2 marks, NAT)*


---

## Level 4: Mixed test

20 questions, 45 minutes, no notes, GATE calculator only. Sources are hidden until the answer key.

**81.** The value of $\displaystyle\lim_{x \to \infty}\left(x-\sqrt{x^2+x}\right)$ is equal to *(2 marks, MCQ)*

(A) $-1$ &emsp; (B) $-0.5$ &emsp; (C) $-2$ &emsp; (D) $0$

**82.** Find $\displaystyle\lim_{x\to 1}x^{\frac{1}{1-x}}$. *(1 mark, MCQ)*

(A) $1$ &emsp; (B) $e$ &emsp; (C) $\frac1e$ &emsp; (D) does not exist

**83.** Which one of the following is the value of $\displaystyle\lim_{x \to 0}\frac{e^x-x-1}{\cos x-1}$? *(1 mark, MCQ)*

(A) $-1$ &emsp; (B) $0$ &emsp; (C) $1$ &emsp; (D) $\infty$

**84.** Consider a system with transfer function $G(s) = \dfrac{2}{s+1}$. A unit step function $\mu(t)$ is applied to the system, which results in an output $y(t)$. If $e(t) = y(t)-\mu(t)$, then $\lim_{t\to\infty} e(t)$ is ______. *(2 marks, NAT)*

**85.** $\displaystyle\lim_{x \to 0}\frac{x-\sin x}{1-\cos x}$ is *(1 mark, MCQ)*

(A) $0$ &emsp; (B) $1$ &emsp; (C) $3$ &emsp; (D) not defined

**86.** A sequence is defined by $x_{n+1}=\sqrt{6+x_n}$ with $x_0=0$. Find $\lim_{n\to\infty}x_n$. *(1 mark, NAT)*

**87.** The value of $\displaystyle\lim_{x \to \infty}\frac{x\ln(x)}{1+x^2}$ is *(1 mark, MCQ)*

(A) $0$ &emsp; (B) $1.0$ &emsp; (C) $0.5$ &emsp; (D) $\infty$

**88.** Find $\displaystyle\lim_{x\to \infty}\left(\sqrt[3]{x^3+3x^2}-x\right)$. *(2 marks, NAT)*

**89.** In a unity negative feedback control system, $G(s) = \dfrac{6}{s(s+1)(s+2)}$. $R(s), Y(s), E(s)$ are the Laplace transforms of $r(t), y(t), e(t)$. If the input $r(t)$ is a unit step function, then *(1 mark, MCQ)*

- (A) $\lim_{t\to\infty} e(t) = 0$
- (B) $\lim_{t\to\infty} e(t) = \frac13$
- (C) $\lim_{t\to\infty} e(t) = \frac14$
- (D) $\lim_{t\to\infty} e(t)$ does not exist, $e(t)$ is oscillatory

**90.** Find $\displaystyle\lim_{x\to \infty}x\left(\sqrt{x^2+4}-x\right)$. *(1 mark, MCQ)*

(A) $0$ &emsp; (B) $2$ &emsp; (C) $4$ &emsp; (D) $\infty$

**91.** The expression $\displaystyle\lim_{\alpha\to0}\frac{x^\alpha-1}{\alpha}$ is equal to (Note: $x>0$.) *(2 marks, MCQ)*

(A) $\ln x$ &emsp; (B) $0$ &emsp; (C) $x \ln x$ &emsp; (D) $\infty$

**92.** Find $\displaystyle\lim_{x\to 0}\frac{xe^x-\ln(1+x)}{x^2}$. *(2 marks, NAT)*

**93.** The value of $\displaystyle\lim_{x\to1}\left(\frac{1-e^{-c(1-x)}}{1-x\thinspace e^{-c(1-x)}}\right)$ is (Note: $c\ne0,-1$.) *(1 mark, MCQ)*

(A) $c$ &emsp; (B) $c + 1$ &emsp; (C) $\frac{c}{c + 1}$ &emsp; (D) $\frac{c + 1}{c}$

**94.** For which of the following does the limit as $x\to0$ exist? *(2 marks, MSQ)*

(A) $\frac{x|x|}{x}$ &emsp; (B) $\frac{\sin|x|}{x}$ &emsp; (C) $x\tan^{-1}\frac1x$ &emsp; (D) $\tan^{-1}\frac1x$

**95.** For a function $g(x)$, if $g(0)=0$ and $g'(0)=2$, then $\displaystyle\lim_{x\to0}\int_0^{g(x)}\frac{2t}{x}\thinspace dt$ is equal to *(2 marks, MCQ)*

(A) $\infty$ &emsp; (B) $2$ &emsp; (C) $0$ &emsp; (D) $-\infty$

**96.** If $F(s) = \dfrac{2s+6}{s(s^2+4s+3)}$ is the Laplace transform of $f(t)$, find $\lim_{t\to\infty}f(t)$. *(2 marks, NAT)*

**97.** Find $\displaystyle\lim_{x\to 0}\frac{1-\cos(1-\cos x)}{x^4}$. *(2 marks, MCQ)*

(A) $\frac{1}{2}$ &emsp; (B) $\frac{1}{4}$ &emsp; (C) $\frac{1}{8}$ &emsp; (D) $\frac{1}{16}$

**98.** Let $x_1(t) = e^{-t}u(t)$ and $x_2(t) = u(t) - u(t-2)$, where $u(\cdot)$ is the unit step. If $y(t)$ is the convolution of $x_1(t)$ and $x_2(t)$, then $\lim_{t\to\infty} y(t)$ = ______ (rounded off to one decimal place). *(2 marks, NAT)*

**99.** If $\displaystyle\lim_{x\to \infty}\left(\frac{x^2+3x+1}{x+1}-ax-b\right)=0$, then $(a,b)$ is *(2 marks, MCQ)*

(A) $(1,3)$ &emsp; (B) $(1,2)$ &emsp; (C) $(2,1)$ &emsp; (D) $(1,-2)$

**100.** Find $\displaystyle\lim_{n\to\infty}\frac{(n!)^{1/n}}{n}$. *(2 marks, MCQ)*

(A) $0$ &emsp; (B) $1$ &emsp; (C) $e$ &emsp; (D) $\frac1e$


---

# Quick answer key

For fast marking. The method for each question is in the next part.

| | | | | |
|---|---|---|---|---|
| 1: **9** | 2: **6** | 3: **B** | 4: **D** | 5: **5** |
| 6: **A** | 7: **A** | 8: **A** | 9: **A** | 10: **5** |
| 11: **C** | 12: **B** | 13: **A** | 14: **0.25** | 15: **B** |
| 16: **B** | 17: **B** | 18: **C** | 19: **C** | 20: **C** |
| 21: **8** | 22: **D** | 23: **-1** | 24: **B** | 25: **2.5** |
| 26: **1** | 27: **D** | 28: **B** | 29: **B** | 30: **C** |
| 31: **C** | 32: **B** | 33: **A** | 34: **A** | 35: **0** |
| 36: **3** | 37: **C** | 38: **D** | 39: **D** | 40: **C** |
| 41: **C** | 42: $-\frac{1}{3}$ ≈ **-0.333** | 43: **D** | 44: **D** | 45: **C** |
| 46: **2.5** | 47: **0.5** | 48: **B** | 49: **0.5** | 50: **C** |
| 51: **A** | 52: **A** | 53: **C** | 54: **0** | 55: **B** |
| 56: **C** | 57: **5.13** | 58: **B** | 59: **B** | 60: **4** |
| 61: **0.5** | 62: **0.5** | 63: **C** | 64: **D** | 65: **A** |
| 66: **D** | 67: **D** | 68: **A,B,D** | 69: **D** | 70: **5** |
| 71: **D** | 72: **A** | 73: **D** | 74: **C** | 75: **A** |
| 76: **A** | 77: **C** | 78: **C** | 79: **A** | 80: **0.5** |
| 81: **B** | 82: **C** | 83: **A** | 84: **1** | 85: **A** |
| 86: **3** | 87: **A** | 88: **1** | 89: **D** | 90: **B** |
| 91: **A** | 92: **1.5** | 93: **C** | 94: **A,C** | 95: **C** |
| 96: **2** | 97: **C** | 98: **0** | 99: **B** | 100: **D** |

---

# Answers and methods

✓ in the Source column means the answer matches the **official GATE key** printed in the paper PDF. The papers for 2007-2011, 2013 and 2022-2026 have no key in the repo, so those answers rest on two separate solutions that agree.


## Level 1: Basic

| Q | Answer | Method | Source |
|---|---|---|---|
| 1 | **$9$** | Not indeterminate: just substitute. | New |
| 2 | **$6$** | Factor: $x+3$. | New |
| 3 | **(B)** $-\frac{1}{2}$ | $\frac{(x-1)(x-2)}{(x-1)(x+1)} \to \frac{-1}{2}$. | New |
| 4 | **(D)** $1$ | Standard limit. | ME 2011, Q.13 |
| 5 | **$5$** | $\sin(ax)/x \to a$. | New |
| 6 | **(A)** $0.5$ | $\sin(\theta/2) \sim \theta/2$. | EC 2007, Q.4 |
| 7 | **(A)** $\frac{2}{3}$ | $\sin(ax)/x \to a$. (The square brackets are ordinary brackets here, not the greatest integer function.) | CE 2010, Q.1 |
| 8 | **(A)** $\frac{3}{7}$ | $\frac{3x}{7x}$. | New |
| 9 | **(A)** $\lim_{x\to0}\left(\frac{\sin4x}{\sin2x}\right)=2$ and $\lim_{x\to0}\left(\frac{\tan x}{x}\right)=1$ | $\frac{4x}{2x} = 2$ and $\frac{\tan x}{x} \to 1$. | CE 2019 Set 1, Q.1 ✓ |
| 10 | **$5$** | $e^{5x}-1 \sim 5x$. | New |
| 11 | **(C)** $3$ | $\ln(1+3x) \sim 3x$. | New |
| 12 | **(B)** $\frac{1}{4}$ | Same degree: ratio of leading coefficients. | CE 2020 Set 1, Q.2 ✓ |
| 13 | **(A)** $0$ | The denominator has the higher degree. | New |
| 14 | **$\frac{1}{4}$** | $x-4 = (\sqrt x-2)(\sqrt x+2)$, leaving $\frac14$. | New |
| 15 | **(B)** $-1$ | For $x<0$, $\vert x\vert =-x$. Only the left side is asked, so the limit exists. | New |

## Level 2: Easy to medium

| Q | Answer | Method | Source |
|---|---|---|---|
| 16 | **(B)** $2$ | $e^x-1 \sim x$. | CH 2023, Q.11 |
| 17 | **(B)** $0.5$ | $\frac{2x}{4x}$. | ME 2014 Set 2, Q.2 ✓ |
| 18 | **(C)** $\frac{4}{3}$ | $\frac{4x}{3x}$. | ME 2016 Set 3, Q.2 ✓ |
| 19 | **(C)** $\frac{1}{2}$ | Standard limit. | ME 2021 Set 1, Q.2 ✓ |
| 20 | **(C)** $8$ | $1-\cos4x \sim \frac{16x^2}{2} = 8x^2$. | New |
| 21 | **$8$** | $\cos ax-\cos bx \sim \frac{(b^2-a^2)x^2}{2} = \frac{16x^2}{2}$. | New |
| 22 | **(D)** $-1$ | $x^2-\frac{\sin x}{x} \to 0-1$. | ME 2017 Set 1, Q.2 ✓ |
| 23 | **$-1$** | $\frac{\tan x}{x}\cdot\frac{1}{x-1} \to 1\cdot(-1)$. | CE 2017 Set 1, Q.21 ✓ |
| 24 | **(B)** $\frac{1}{12}$ | Derivative of $x^{1/3}$ at 8: $\frac13\cdot 8^{-2/3} = \frac1{12}$. | ME 2008, Q.3 |
| 25 | **$\frac{5}{2}$** | Divide top and bottom by $x-1$: $\frac{10}{4}$. | New |
| 26 | **$1$** | Conjugate: $\frac{2x}{x(\sqrt{1+x}+\sqrt{1-x})}$. | New |
| 27 | **(D)** $\ln{\left(\frac{3}{2} \right)}$ | Add and subtract 1: $\ln3-\ln2$. | New |
| 28 | **(B)** $-1$ | Shift $x = \frac\pi2+h$: $\frac{-\sin h}{h}$. | New |
| 29 | **(B)** $0$ | Bounded over infinite. The value 1 is for $x\to0$. | CH 2008, Q.3 |
| 30 | **(C)** $1$ | Divide by $x$: $1+\frac{\sin x}{x} \to 1$. L'Hospital gives $1+\cos x$, which oscillates and proves nothing. | CE 2014 Set 1, Q.1 ✓ |
| 31 | **(C)** $3$ | Take $x$ out of the root: $\frac{x\sqrt{9+2020/x^2}}{x(1+7/x)} \to 3$. L'Hospital loops here. | CE 2020 Set 2, Q.2 ✓ |
| 32 | **(B)** $-2$ | $\sqrt{4x^2} = 2\vert x\vert  = -2x$ for negative $x$. Forgetting this gives $+2$. | New |
| 33 | **(A)** $0$ | Squeeze: $\vert x\sin(1/x)\vert  \le \vert x\vert  \to 0$. | IN 2023, Q.23 |
| 34 | **(A)** $0$ | $\frac{x}{\sin x}\cdot x\sin\frac1x \to 1\cdot0$. | New |
| 35 | **$0$** | Any power of $x$ beats $\ln x$. | New |
| 36 | **$3$** | Just below 2, $[x]=1$. So $2+1$. | New |
| 37 | **(C)** $e$ | The definition of $e$. | EC 2014 Set 2, Q.4 ✓ |
| 38 | **(D)** $e^2$ | $(e)^2$. | CE 2015 Set 2, Q.14 ✓ |
| 39 | **(D)** $e^{-3}$ | $1^\infty$: exponent $= x\cdot\left(-\frac3x\right) = -3$. | New |
| 40 | **(C)** $e^{6}$ | $1^\infty$: exponent $= \frac3x\cdot2x = 6$. | New |

## Level 3: GATE level

| Q | Answer | Method | Source |
|---|---|---|---|
| 41 | **(C)** $\frac{1}{4}$ | $1-\cos(x^2) \sim x^4/2$. | ME 2015 Set 1, Q.14 ✓ |
| 42 | **$-\frac{1}{3}$** | Divide by $x$: $\frac{-1}{2+1}$. Enter $-0.33$. | ME 2015 Set 3, Q.26 ✓ |
| 43 | **(D)** $2$ | Squeeze: both sides tend to 2. | CE 2019 Set 2 (PDF header: Set No 3), Q.3 ✓ |
| 44 | **(D)** a maximum | As $t \to 0$, $f \to 1$, and $\sin t/t = 1 - t^2/6 + \dots < 1$ on both sides, so it is a maximum (taking $f(0)=1$). | EE 2010, Q.26 |
| 45 | **(C)** $\frac{3}{2}$ | Add and subtract 1: $1+\frac12$. | New |
| 46 | **$\frac{5}{2}$** | $\cos x\cos2x \approx 1-\frac{x^2}{2}-2x^2$. | New |
| 47 | **$\frac{1}{2}$** | $\tan x(1-\cos x) \sim x\cdot\frac{x^2}{2}$. Replacing both terms by $x$ first gives 0, which is wrong. | New |
| 48 | **(B)** $\frac{1}{6}$ | The next term of the $e^x$ series is $x^3/6$. | ME 2007, Q.27 |
| 49 | **$0.5$** | Conjugate: $\frac{n-1}{\sqrt{n^2+n}+\sqrt{n^2+1}} \to \frac12$. | IN 2016, Q.2 ✓ |
| 50 | **(C)** $\frac{1}{2}$ | Conjugate: $\frac{x-1}{\sqrt{x^2+x-1}+x} \to \frac12$. | ME 2016 Set 3, Q.28 ✓ |
| 51 | **(A)** $\infty$ | $\vert \tan x\vert  \to \infty$ from both sides and $x \to \frac\pi2$. The modulus is what makes the two sides agree. | CH 2019, Q.2 ✓ |
| 52 | **(A)** $-\infty$ | Let $h = x-\frac\pi2$: $\frac{-\sin h}{h^3} \sim -\frac{1}{h^2} \to -\infty$ from both sides. | CH 2009, Q.21 |
| 53 | **(C)** $\frac{3}{2}$ | Divide by $x$. L'Hospital gives $\frac{3+\sin x}{2+\cos x}$, which oscillates: that means L'Hospital failed, not that the limit doesn't exist. | New |
| 54 | **$0$** | $\frac{dy}{dx} = -2xe^{-x^2}$, so the expression is $-2e^{-x^2} \to 0$. | CH 2018, Q.46 ✓ |
| 55 | **(B)** $e^2$ | $f-1 = \frac{4}{2x-1}$, so the exponent is $\frac{4x}{2x-1} \to 2$. | New |
| 56 | **(C)** $e^{-1/2}$ | $1^\infty$: exponent $= \frac{\cos x-1}{x^2} \to -\frac12$. | New |
| 57 | **5.13** | $e^{0.05}-1 = 0.05127$. | CE 2024 Set 2, Q.47 |
| 58 | **(B)** $1$ | $0^0$: $e^{x\ln x}$ and $x\ln x \to 0$. | New |
| 59 | **(B)** $7$ | Take out the dominant term: $7\left(1+(3/7)^x\right)^{1/x} \to 7$. | New |
| 60 | **$4$** | $1^\infty$: exponent $\to \frac{\ln2+\ln8}{2} = \ln4$. It is the geometric mean, $\sqrt{2\cdot8}$. | New |
| 61 | **$0.5$** | Let $t=x-1$: $\frac{t-\ln(1+t)}{t\ln(1+t)} \sim \frac{t^2/2}{t^2}$. | CE 2021 Set 1, Q.18 ✓ |
| 62 | **$\frac{1}{2}$** | $\frac{e^x-1-x}{x(e^x-1)} \sim \frac{x^2/2}{x^2}$. | New |
| 63 | **(C)** $2$ | At the limit, $x = 0.5x+1$, so $x=2$. It converges because $\vert 0.5\vert <1$. | IN 2021, Q.2 ✓ |
| 64 | **(D)** limit does not exist | From the right it tends to $1$, from the left to $-1$. | New |
| 65 | **(A)** $0$ | $\frac{\sin x}{x}$ is slightly **below** 1 on both sides, so its integer part is 0. | New |
| 66 | **(D)** Limit does not exist | Along $y=mx$ the value is $\frac{m}{1+m^2}$, which depends on $m$. | CE 2016 Set 2, Q.5 ✓ |
| 67 | **(D)** limit does not exist | Every straight line gives 0, but along $y=x^2$ it is $\frac12$. Match the degrees to find the bad path. | New |
| 68 | **(A, B, D)** | (A) $e^{\ln x/x} \to 1$. (B) put $t=\frac1x$. (C) is 0. (D) the exponent $x\cdot\frac{1}{x^2} \to 0$. | New |
| 69 | **(D)** $2i$ | The denominator is $(z^2+2)(z-i)$ and the numerator is $(z+i)(z-i)$. Cancel: $\frac{2i}{i^2+2} = 2i$. | EE 2017 Set 1, Q.2 ✓ |
| 70 | **$5$** | $x_1$ stays 0. $\dot x_2 = -9x_2+45$ settles at $45/9 = 5$. | EC 2017 Set 2, Q.19 ✓ |
| 71 | **(D)** $-k \tau$ | First-order lag: $\theta = k(t-\tau+\tau e^{-t/\tau})$, so the error tends to $-k\tau$. | IN 2007, Q.41 |
| 72 | **(A)** $\frac{K - 1}{K}$ | $\frac{Y}{R} = \frac{1}{s^2+s+K}$, so $y(\infty) = \frac1K$ and $e_{ss} = 1-\frac1K$. **Trap:** the error is $r-y$, not $r-Ky$ (which would give 0). | IN 2024, Q.44 |
| 73 | **(D)** $4$ | Final value: $\lim_{s\to0} sF(s) = \frac{1}{K-3} = 1$, so $K=4$. Poles of $s^2+4s+1$ are in the left half plane, so the theorem is valid. | EC 2010, Q.31 |
| 74 | **(C)** $x_{1f} = x_{2f} < \infty$ | Add the equations: $x_1+x_2$ is constant. Subtract them: $x_2-x_1$ decays as $e^{-2t}$. Both settle at the average of the initial values. | EE 2018, Q.33 ✓ |
| 75 | **(A)** $\alpha=-3\pi$, and $p=\pi$ | The denominator is 0 at $\pi$, so the numerator must be too: $3\pi^2+\alpha\pi=0$, $\alpha=-3\pi$. L'Hospital: $\frac{2\pi-3\pi}{1-2} = \pi$. | ME 2022 Set 1, Q.11 |
| 76 | **(A)** $a=-2$, limit $=-1$ | The $x$ term must vanish: $2+a=0$. Then the $x^3$ term is $-\frac86+\frac26 = -1$. | New |
| 77 | **(C)** $\frac{2}{3}$ | Leibniz rule: $\frac{\sin(x)\cdot2x}{3x^2} \to \frac23$. Do not integrate, and do not forget the $2x$. | New |
| 78 | **(C)** $\ln 2$ | Riemann sum: $\int_0^1\frac{dx}{1+x}$. The terms go to 0 but the sum doesn't. | New |
| 79 | **(A)** $\frac{\pi}{4}$ | Riemann sum: $\int_0^1\frac{dx}{1+x^2}$. | New |
| 80 | **$0.5$** | $1/s$ integrates: $\frac1\pi\int_0^\infty \frac{\sin t}{t}dt = \frac1\pi\cdot\frac\pi2$. | EC 2017 Set 2, Q.34 ✓ |

## Level 4: Mixed test

| Q | Answer | Method | Source |
|---|---|---|---|
| 81 | **(B)** $-0.5$ | Conjugate: $\frac{-x}{x+\sqrt{x^2+x}} \to -\frac12$. Watch the sign. | CE 2025 Set 1, Q.36 |
| 82 | **(C)** $\frac1e$ | $1^\infty$: exponent $= \frac{x-1}{1-x} = -1$. | New |
| 83 | **(A)** $-1$ | $\frac{x^2/2}{-x^2/2}$. | CH 2026, Q.22 |
| 84 | **$1$** | $y(\infty) = G(0) = 2$, so $e(\infty) = 2-1$. | IN 2021, Q.46 ✓ |
| 85 | **(A)** $0$ | $\frac{x^3/6}{x^2/2} = \frac x3 \to 0$. | ME 2014 Set 1, Q.2 ✓ |
| 86 | **$3$** | $x^2 = 6+x$ gives 3 or $-2$; the terms are positive. | New |
| 87 | **(A)** $0$ | Behaves like $\frac{\ln x}{x} \to 0$. | CE 2021 Set 2, Q.1 ✓ |
| 88 | **$1$** | $x\left[(1+\frac3x)^{1/3}-1\right] \to x\cdot\frac1x$. | New |
| 89 | **(D)** $\lim_{t\to\infty} e(t)$ does not exist, $e(t)$ is oscillatory | Characteristic equation: $s^3+3s^2+2s+6 = (s+3)(s^2+2)$. Poles at $\pm j\sqrt2$, so $e(t)$ keeps oscillating. The final value theorem would wrongly give 0, which is option A. | EC 2024, Q.13 |
| 90 | **(B)** $2$ | Conjugate: $\frac{4x}{\sqrt{x^2+4}+x} \to 2$. | New |
| 91 | **(A)** $\ln x$ | Standard form $\frac{a^t-1}{t} \to \ln a$. The variable is $\alpha$, not $x$. (The paper writes $\log x$ for $\ln x$.) | CE 2014 Set 2, Q.26 ✓ |
| 92 | **$\frac{3}{2}$** | $(x+x^2)-\left(x-\frac{x^2}{2}\right) = \frac{3x^2}{2}$. | New |
| 93 | **(C)** $\frac{c}{c + 1}$ | Let $t = 1-x$. Numerator $\sim ct$; denominator $= 1-(1-t)e^{-ct} \sim ct+t$. | ME 2020 Set 1, Q.2 ✓ |
| 94 | **(A, C)** | (A) equals $\vert x\vert  \to 0$. (B) $\to\pm1$. (C) bounded times 0. (D) $\to\pm\frac\pi2$. | New |
| 95 | **(C)** $0$ | The integral is $\frac{g(x)^2}{x} = g(x)\cdot\frac{g(x)}{x} \to 0\cdot2$. | CH 2010, Q.30 |
| 96 | **$2$** | The non-zero poles are $-1,-3$, so the theorem is valid: $sF(s)$ at $s=0$ is $\frac63$. | New |
| 97 | **(C)** $\frac{1}{8}$ | $1-\cos u \sim \frac{u^2}{2}$ with $u \sim \frac{x^2}{2}$: $\frac12\cdot\frac{x^4}{4}$. | New |
| 98 | **$0$** | For $t>2$, $y = \int_{t-2}^{t} e^{-\tau}d\tau = e^{-t}(e^2-1) \to 0$. | EC 2022, Q.33 |
| 99 | **(B)** $(1,2)$ | Long division: $x+2-\frac{1}{x+1}$. | New |
| 100 | **(D)** $\frac1e$ | Take ln: $\frac1n\sum\ln\frac kn \to \int_0^1\ln x\thinspace dx = -1$. | New |
