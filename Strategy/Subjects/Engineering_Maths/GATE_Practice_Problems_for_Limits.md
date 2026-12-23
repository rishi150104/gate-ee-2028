# GATE practice problems: Limits (100 questions)

Easy to hard. 50 real GATE questions and 50 new ones written for this set. Answers with a one-line method are at the end: **try first, then check**.

**Full step-by-step solutions** to all 100 questions are in the last part of this file, `# Full solutions`. Read a solution only after you have tried the question.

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
| 96 | **$2$** | $(s+3)$ cancels, so the only pole of $sF(s)$ is $-1$ and the theorem is valid: $sF(s)$ at $s=0$ is $\frac63$. | New |
| 97 | **(C)** $\frac{1}{8}$ | $1-\cos u \sim \frac{u^2}{2}$ with $u \sim \frac{x^2}{2}$: $\frac12\cdot\frac{x^4}{4}$. | New |
| 98 | **$0$** | For $t>2$, $y = \int_{t-2}^{t} e^{-\tau}d\tau = e^{-t}(e^2-1) \to 0$. | EC 2022, Q.33 |
| 99 | **(B)** $(1,2)$ | Long division: $x+2-\frac{1}{x+1}$. | New |
| 100 | **(D)** $\frac1e$ | Take ln: $\frac1n\sum\ln\frac kn \to \int_0^1\ln x\thinspace dx = -1$. | New |

---

# Full solutions

Try the question first. Then read its solution, even if you were right: the *Method, and why* line tells you how to choose the method next time.

Every entry has the same parts:
- **Type:** what you see when you put the number in.
- **Method, and why:** what to do, and why it is allowed or shorter.
- **Steps:** one change at a time.
- **Check:** a quick way to test the answer without the key.
- **Common mistake:** only where many people really slip.

The sign $\approx$ means "behaves like, near the point". It comes from the standard limits: as $u\to0$, $\sin u\approx u$, $\tan u\approx u$, $e^u-1\approx u$, $\ln(1+u)\approx u$, $1-\cos u\approx\frac{u^2}{2}$, $(1+u)^n-1\approx nu$. You may use it freely when parts are **multiplied or divided**. When parts are subtracted and the main terms cancel, you need more terms of the series.

## Level 1: Basic

**1.** *Type:* a polynomial, nothing goes wrong at $x=2$. *Method, and why:* substitute. A polynomial is continuous everywhere, so its limit is its value. No trick is needed.
1. Put $x=2$: $2^2+3\cdot2-1$.
2. This is $4+6-1=9$.

**Answer: $9$.** *Check:* at $x=2.01$ the value is $4.0401+6.03-1=9.0701$, close to 9 ✓.

**2.** *Type:* $\frac00$, because $3^2-9=0$ and $3-3=0$. *Method, and why:* factor and cancel. Both parts are 0 at $x=3$, so $(x-3)$ is hiding in both.
1. Use $a^2-b^2=(a-b)(a+b)$: $x^2-9=(x-3)(x+3)$.
2. Cancel $(x-3)$. This is allowed because in a limit $x$ is near 3 but never equal to 3, so $x-3\ne0$.
3. What is left is $x+3$. Put $x=3$: $3+3=6$.

**Answer: $6$.** *Check:* at $x=3.01$: $\frac{9.0601-9}{0.01}=6.01$ ✓.

**3.** *Type:* $\frac00$: top $1-3+2=0$, bottom $1-1=0$. *Method, and why:* factor and cancel $(x-1)$. Quadratics factor in one line, so this is as quick as L'Hospital.
1. Top: find two numbers with product 2 and sum $-3$. They are $-1$ and $-2$, so the top is $(x-1)(x-2)$.
2. Bottom: $x^2-1=(x-1)(x+1)$.
3. Cancel $(x-1)$: $\frac{x-2}{x+1}$.
4. Put $x=1$: $\frac{1-2}{1+1}=-\frac12$.

**Answer: (B) $-\frac12$.** *Check:* at $x=1.01$: $\frac{1.01-2}{1.01+1}=\frac{-0.99}{2.01}=-0.493$ ✓. *Common mistake:* reading $\frac00$ as "does not exist" gives (D). $\frac00$ only means "do more work". Losing the minus sign in $1-2$ gives (A).

**4.** *Type:* $\frac00$, the basic standard limit. *Method, and why:* recall it. It is worth knowing by heart, because most trig limits are built from it.
1. For a very small angle in **radians**, the arc and its height are almost the same length, so $\sin\theta\approx\theta$.
2. So $\frac{\sin\theta}{\theta}\to1$.

**Answer: (D) $1$.** *Check:* with the calculator in radians, $\frac{\sin0.1}{0.1}=0.9983$ ✓. Also, after $\theta\to0$ the answer must be a number, so (A) and (B), which still contain $\theta$, cannot be right. *Common mistake:* seeing $\sin0=0$ and stopping gives (C). The bottom is also going to 0.

**5.** *Type:* $\frac00$ with $5x$ inside the sine. *Method, and why:* build the standard limit $\frac{\sin u}{u}\to1$. It needs the **same** thing inside and below.
1. The inside is $5x$, so we want $5x$ below. Multiply top and bottom by 5: $\frac{\sin5x}{x}=5\cdot\frac{\sin5x}{5x}$.
2. As $x\to0$, $5x\to0$ too, so $\frac{\sin5x}{5x}\to1$.
3. The limit is $5\cdot1=5$.

**Answer: $5$.** *Check:* at $x=0.01$: $\frac{\sin0.05}{0.01}=4.998$ ✓. *Common mistake:* answering 1 because "sine over x is 1". The inside and the bottom do not match here.

**6.** *Type:* $\frac00$ with $\frac\theta2$ inside the sine. *Method, and why:* same as question 5: make the bottom match the inside.
1. We want $\frac\theta2$ below. Since $\theta=2\cdot\frac\theta2$, write $\frac{\sin(\theta/2)}{\theta}=\frac12\cdot\frac{\sin(\theta/2)}{\theta/2}$.
2. The second part tends to 1, so the limit is $\frac12$.

**Answer: (A) $0.5$.** *Check:* size. $\sin(\theta/2)$ is about half of $\theta$, so the ratio is about one half ✓. *Common mistake:* dividing the wrong way round gives $2$, option (C). Not adjusting at all gives (B).

**7.** *Type:* $\frac00$ with $\frac23x$ inside the sine. *Method, and why:* use the ready result from question 5: $\frac{\sin ax}{x}\to a$. It holds for any constant $a$.
1. Here $a=\frac23$. In full: $\frac{\sin(\frac23x)}{x}=\frac23\cdot\frac{\sin(\frac23x)}{\frac23x}$.
2. The second part tends to 1, so the limit is $\frac23$.

**Answer: (A) $\frac23$.** *Check:* for small $x$, $\sin(\frac23x)$ is a little less than $\frac23x$, so the ratio must be just under $\frac23$. That is below 1, so (B), (C) and (D) are out ✓. *Common mistake:* turning the fraction over gives $\frac32$, option (C).

**8.** *Type:* $\frac00$, tangent over sine. *Method, and why:* use the replacements $\tan u\approx u$ and $\sin u\approx u$. They are allowed because the two parts are divided, and nothing is subtracted.
1. Top: $\tan3x\approx3x$.
2. Bottom: $\sin7x\approx7x$.
3. $\frac{3x}{7x}=\frac37$.

In full it is $\frac{\tan3x}{3x}\cdot\frac{7x}{\sin7x}\cdot\frac{3x}{7x}\to1\cdot1\cdot\frac37$.

**Answer: (A) $\frac37$.** *Check:* at $x=0.01$: $\frac{\tan0.03}{\sin0.07}=0.4290$, and $\frac37=0.4286$ ✓. *Common mistake:* saying "both are like 1, so the ratio is 1" gives (C). $\tan3x$ goes to 0, not to 1; it is $\frac{\tan3x}{3x}$ that goes to 1.

**9.** *Type:* two limits, both $\frac00$. *Method, and why:* find each limit once, then match the pair with the options. This is quicker than testing four statements.
1. First limit: $\frac{\sin4x}{\sin2x}\approx\frac{4x}{2x}=2$.
2. Second limit: $\frac{\tan x}{x}\to1$ (standard).
3. We need the pair $(2,1)$.

- (A) says $(2,1)$: correct.
- (B) says the first is 1: wrong, it is 2.
- (C) says the first is $\infty$: wrong, both sines go to 0 at a similar speed.
- (D) says the second is $\infty$: wrong, it is 1.

**Answer: (A).** *Check:* another way for the first limit: $\sin4x=2\sin2x\cos2x$. So the ratio is exactly $2\cos2x\to2$ ✓.

**10.** *Type:* $\frac00$, because $e^0-1=0$. *Method, and why:* build the standard limit $\frac{e^u-1}{u}\to1$ with $u=5x$.
1. Put $5x$ below: $\frac{e^{5x}-1}{x}=5\cdot\frac{e^{5x}-1}{5x}$.
2. The second part tends to 1, so the limit is $5$.

**Answer: $5$.** *Check:* at $x=0.01$: $\frac{e^{0.05}-1}{0.01}=5.127$, and it gets closer to 5 for smaller $x$ ✓.

**11.** *Type:* $\frac00$, because $\ln1=0$. *Method, and why:* build the standard limit $\frac{\ln(1+u)}{u}\to1$ with $u=3x$.
1. Put $3x$ below: $\frac{\ln(1+3x)}{x}=3\cdot\frac{\ln(1+3x)}{3x}$.
2. The second part tends to 1, so the limit is $3$.

**Answer: (C) $3$.** *Check:* at $x=0.01$: $\frac{\ln1.03}{0.01}=2.956$ ✓. *Common mistake:* using the standard limit without the factor 3 gives (B). Putting the 3 below instead of above gives (D).

**12.** *Type:* $\frac\infty\infty$, polynomial over polynomial. *Method, and why:* divide by the biggest power, $x^2$. Then every small term becomes 0. This is safer than L'Hospital, which needs two rounds.
1. Divide each term by $x^2$: $\frac{1-\frac5x+\frac4{x^2}}{4+\frac2x}$.
2. As $x\to\infty$: $\frac5x\to0$, $\frac4{x^2}\to0$, $\frac2x\to0$.
3. What is left is $\frac14$.

**Answer: (B) $\frac14$.** *Check:* at $x=1000$ the value is $\frac{995004}{4002000}=0.2486$ ✓.

**13.** *Type:* $\frac\infty\infty$, polynomial over polynomial. *Method, and why:* compare the powers. The bottom has $x^2$ and the top only $x$, so the bottom wins.
1. Divide each term by $x^2$: $\frac{\frac3x+\frac5{x^2}}{2+\frac1{x^2}}$.
2. The top tends to $0$, the bottom to $2$.
3. $\frac02=0$.

**Answer: (A) $0$.** *Check:* at $x=1000$: $\frac{3005}{2000001}\approx0.0015$ ✓. *Common mistake:* taking the ratio of the leading numbers gives $\frac32$, option (B). That rule works only when the highest powers are **equal**.

**14.** *Type:* $\frac00$: $\sqrt4-2=0$ and $4-4=0$. *Method, and why:* see the bottom as a difference of squares. It is shorter than writing out a conjugate.
1. $x=(\sqrt x)^2$ and $4=2^2$, so $x-4=(\sqrt x-2)(\sqrt x+2)$.
2. Cancel $(\sqrt x-2)$: $\frac{1}{\sqrt x+2}$.
3. Put $x=4$: $\frac1{2+2}=\frac14=0.25$.

**Answer: $0.25$.** *Check:* take $x=4.41$, where $\sqrt x=2.1$: $\frac{0.1}{0.41}=0.244$ ✓. Also, this limit is the slope of $\sqrt x$ at 4, which is $\frac1{2\sqrt4}=\frac14$ ✓.

**15.** *Type:* modulus, one side only. *Method, and why:* remove the modulus using the side you are on. The sign $0^-$ means $x$ is slightly negative.
1. For $x<0$, $|x|=-x$. (Example: $|-3|=3=-(-3)$.)
2. So $\frac{|x|}{x}=\frac{-x}{x}=-1$ for every negative $x$.
3. The limit of a constant is that constant: $-1$.

**Answer: (B) $-1$.** *Check:* $x=-0.01$: $\frac{0.01}{-0.01}=-1$ ✓. *Common mistake:* remembering that "$\frac{|x|}{x}$ has no limit at 0" gives (D). That is about the two-sided limit. Here only the left side is asked.

## Level 2: Easy to medium

**16.** *Type:* $\frac00$, because $e^0-1=0$. *Method, and why:* use the standard limit $\frac{e^x-1}{x}\to1$. Here it is upside down, and $\frac11$ is still 1.
1. Take the 2 out: $\frac{2x}{e^x-1}=2\cdot\frac{x}{e^x-1}$.
2. $\frac{x}{e^x-1}=\frac{1}{(e^x-1)/x}\to\frac11=1$.
3. The limit is $2\cdot1=2$.

**Answer: (B) $2$.** *Check:* at $x=0.1$: $\frac{0.2}{0.10517}=1.90$, and it rises to 2 as $x$ gets smaller ✓. *Common mistake:* stopping at the top, $2\cdot0=0$, gives (C). The bottom is 0 as well.

**17.** *Type:* $\frac00$. *Method, and why:* use the replacements. One part is divided by the other and nothing cancels, so they are allowed.
1. Top: $e^{2x}-1\approx2x$.
2. Bottom: $\sin4x\approx4x$.
3. $\frac{2x}{4x}=\frac12$.

**Answer: (B) $0.5$.** *Check:* at $x=0.01$ the value is $0.505$ ✓. L'Hospital agrees: $\frac{2e^{2x}}{4\cos4x}\to\frac24$ ✓. *Common mistake:* turning the ratio over gives 2, option (D).

**18.** *Type:* $\frac00$: $\ln1=0$ and $e^0-1=0$. *Method, and why:* use the replacements again. The parts are divided, so it is allowed.
1. Top: $\ln(1+4x)\approx4x$.
2. Bottom: $e^{3x}-1\approx3x$.
3. $\frac{4x}{3x}=\frac43$.

**Answer: (C) $\frac43$.** *Check:* at $x=0.01$ the value is $1.288$, heading to $1.333$ ✓. *Common mistake:* answering 1 (option D) because "both standard limits are 1". Each needs its own number, 4 and 3, below it.

**19.** *Type:* $\frac00$, a standard limit. *Method, and why:* you should know it by heart. If you forget it, the half-angle formula gives it back in two lines, because it turns $1-\cos$ into a square of a sine.
1. $1-\cos x=2\sin^2\frac x2$.
2. For small $x$, $\sin\frac x2\approx\frac x2$, so $2\sin^2\frac x2\approx2\cdot\frac{x^2}4=\frac{x^2}2$.
3. Divide by $x^2$: $\frac12$.

**Answer: (C) $\frac12$.** *Check:* at $x=0.1$: $\frac{1-\cos0.1}{0.01}=0.4996$ ✓. *Common mistake:* forgetting to square the $\frac12$ in $\frac x2$ gives 1, option (D).

**20.** *Type:* $\frac00$. *Method, and why:* use the replacements. The top is one standard block, the bottom is a product, and nothing cancels.
1. Top: $1-\cos u\approx\frac{u^2}2$ with $u=4x$. So $1-\cos4x\approx\frac{(4x)^2}2=\frac{16x^2}2=8x^2$.
2. Bottom: $x\sin x\approx x\cdot x=x^2$.
3. $\frac{8x^2}{x^2}=8$.

**Answer: (C) $8$.** *Check:* at $x=0.1$ the value is $7.91$ ✓. *Common mistake:* squaring only the $x$ and writing $\frac{4x^2}2=2x^2$ gives (A). Forgetting the $\frac12$ gives 16, option (D).

**21.** *Type:* $\frac00$: $1-1=0$. *Method, and why:* add and subtract 1, so that each cosine gets its own "1". Then each piece is a standard limit.
1. $\cos3x-\cos5x=(1-\cos5x)-(1-\cos3x)$. Open it to test: $1-\cos5x-1+\cos3x$ ✓.
2. $\frac{1-\cos5x}{x^2}\to\frac{25}2$.
3. $\frac{1-\cos3x}{x^2}\to\frac92$.
4. Subtract: $\frac{25-9}2=\frac{16}2=8$.

**Answer: $8$.** *Check:* sign first: $5x$ is further from 0 than $3x$, so $\cos5x$ is smaller and the top is positive ✓. At $x=0.1$ the value is $7.78$ ✓. *Common mistake:* mixing up the order and getting $-8$.

**22.** *Type:* $\frac00$. *Method, and why:* split the fraction. The bottom is one single term, so each part of the top can be divided separately.
1. $\frac{x^3-\sin x}{x}=x^2-\frac{\sin x}{x}$.
2. $x^2\to0$ and $\frac{\sin x}{x}\to1$.
3. Both limits exist, so subtract: $0-1=-1$.

**Answer: (D) $-1$.** *Check:* at $x=0.1$: $0.01-0.998=-0.988$ ✓. *Common mistake:* dropping the minus sign gives 1, option (C). Calling the top "0" and stopping gives (A).

**23.** *Type:* $\frac00$. *Method, and why:* take $x$ out of the bottom. Then the standard part $\frac{\tan x}{x}$ appears and the other part is harmless.
1. Bottom: $x^2-x=x(x-1)$.
2. $\frac{\tan x}{x(x-1)}=\frac{\tan x}{x}\cdot\frac1{x-1}$.
3. First part $\to1$. Second part $\to\frac1{0-1}=-1$.
4. Multiply: $1\cdot(-1)=-1$.

**Answer: $-1$.** *Check:* near 0, $x^2$ is much smaller than $x$, so the bottom behaves like $-x$ and the ratio like $\frac{x}{-x}=-1$ ✓. At $x=0.01$ the value is $-1.010$ ✓.

**24.** *Type:* $\frac00$: $8^{1/3}=2$. *Method, and why:* use $\lim_{x\to a}\frac{x^n-a^n}{x-a}=na^{n-1}$. It is allowed because $2=8^{1/3}$, so the top really is $x^{1/3}-8^{1/3}$. In other words, the limit is the slope of $x^{1/3}$ at 8.
1. Here $n=\frac13$ and $a=8$, so the limit is $\frac13\cdot8^{\frac13-1}=\frac13\cdot8^{-2/3}$.
2. $8^{2/3}=(8^{1/3})^2=2^2=4$, so $8^{-2/3}=\frac14$.
3. $\frac13\cdot\frac14=\frac1{12}$.

**Answer: (B) $\frac1{12}$.** *Check:* put $x=t^3$, so $t\to2$. Then $\frac{t-2}{t^3-8}=\frac{1}{t^2+2t+4}\to\frac1{4+4+4}=\frac1{12}$ ✓. *Common mistake:* forgetting the $\frac13$ in front gives $\frac14$, option (D).

**25.** *Type:* $\frac00$, two powers of $x$. *Method, and why:* divide top and bottom by $(x-1)$. Then each part is $\frac{x^n-1}{x-1}\to n$. This avoids long division.
1. $\frac{x^{10}-1}{x^4-1}=\dfrac{\frac{x^{10}-1}{x-1}}{\frac{x^4-1}{x-1}}$. Dividing both by the same non-zero thing changes nothing.
2. Top $\to10\cdot1^9=10$. Bottom $\to4\cdot1^3=4$.
3. $\frac{10}4=2.5$.

**Answer: $2.5$.** *Check:* at $x=1.01$ the value is $2.577$, close to 2.5 ✓. L'Hospital agrees: $\frac{10x^9}{4x^3}=\frac{10}4$ at $x=1$ ✓.

**26.** *Type:* $\frac00$: $1-1=0$ on top. *Method, and why:* conjugate. Two square roots with a minus between them: multiply by the same roots with a plus, and the roots disappear.
1. Multiply top and bottom by $\sqrt{1+x}+\sqrt{1-x}$.
2. Top, by $(a-b)(a+b)=a^2-b^2$: $(1+x)-(1-x)=1+x-1+x=2x$.
3. The fraction is $\frac{2x}{x(\sqrt{1+x}+\sqrt{1-x})}$. Cancel $x$: $\frac{2}{\sqrt{1+x}+\sqrt{1-x}}$.
4. Put $x=0$: $\frac2{1+1}=1$.

**Answer: $1$.** *Check:* at $x=0.1$ the value is $1.0013$ ✓. *Common mistake:* writing $(1+x)-(1-x)=0$ by not changing the sign of the second $x$.

**27.** *Type:* $\frac00$: $3^0-2^0=0$. *Method, and why:* add and subtract 1. The standard limit $\frac{a^x-1}x\to\ln a$ needs a "$-1$" with each power.
1. $3^x-2^x=(3^x-1)-(2^x-1)$.
2. Divide each part by $x$: $\frac{3^x-1}x\to\ln3$ and $\frac{2^x-1}x\to\ln2$.
3. The limit is $\ln3-\ln2=\ln\frac32$.

**Answer: (D) $\ln\frac32$.** *Check:* $\ln1.5=0.405$, and at $x=0.01$ the value is $0.409$ ✓. *Common mistake:* $\ln3-\ln2$ is not $\frac{\ln3}{\ln2}$. That slip gives (C), which is $1.58$.

**28.** *Type:* $\frac00$ at a point that is not 0. *Method, and why:* shift to zero with $x=\frac\pi2+h$. All standard limits are about something going to 0, so we make that happen.
1. Bottom: $x-\frac\pi2=h$, and $h\to0$.
2. Top: $\cos\left(\frac\pi2+h\right)=\cos\frac\pi2\cos h-\sin\frac\pi2\sin h=0-\sin h=-\sin h$.
3. $\frac{-\sin h}h\to-1$.

**Answer: (B) $-1$.** *Check:* this limit is the slope of $\cos x$ at $\frac\pi2$, and the slope is $-\sin\frac\pi2=-1$ ✓. The cosine curve goes down there, so the sign must be minus. *Common mistake:* writing $\cos(\frac\pi2+h)=+\sin h$ gives 1, option (A).

**29.** *Type:* bounded over infinity, not $\frac00$. *Method, and why:* squeeze. $\sin x$ keeps swinging, so we cannot follow it. But we know it stays between $-1$ and $1$.
1. For $x>0$: $-\frac1x\le\frac{\sin x}x\le\frac1x$.
2. As $x\to\infty$, both ends go to 0.
3. The middle is trapped, so it goes to 0.

**Answer: (B) $0$.** *Check:* at $x=1000$ the size is at most $\frac1{1000}$ ✓. *Common mistake:* using $\frac{\sin x}x\to1$ gives (C). That is for $x\to0$. **Read where $x$ is going first.**

**30.** *Type:* $\frac\infty\infty$ with a sine added. *Method, and why:* divide by $x$. $\sin x$ stays between $-1$ and $1$, so it cannot compete with $x$. Do not use L'Hospital here (see below).
1. $\frac{x+\sin x}x=1+\frac{\sin x}x$.
2. $\frac{\sin x}x\to0$ (question 29).
3. The limit is $1+0=1$.

**Answer: (C) $1$.** *Check:* at $x=1000$ the value is between $0.999$ and $1.001$ ✓. *Common mistake:* L'Hospital gives $\frac{1+\cos x}1$, which swings between 0 and 2 for ever. That does **not** mean the limit fails. The rule works only if the new limit exists. When it does not, go back and use another method.

**31.** *Type:* $\frac\infty\infty$ with a root. *Method, and why:* take the biggest power out of the root and out of the bottom. L'Hospital goes in circles here, because the root keeps coming back.
1. Root: $\sqrt{9x^2+2020}=\sqrt{x^2\left(9+\frac{2020}{x^2}\right)}=x\sqrt{9+\frac{2020}{x^2}}$. Here $\sqrt{x^2}=x$ because $x\to+\infty$ is positive.
2. Bottom: $x+7=x\left(1+\frac7x\right)$.
3. Cancel $x$: $\dfrac{\sqrt{9+\frac{2020}{x^2}}}{1+\frac7x}$.
4. As $x\to\infty$: $\frac{\sqrt9}{1}=3$.

**Answer: (C) $3$.** *Check:* at $x=1000$ the value is $2.979$ ✓. *Common mistake:* seeing L'Hospital loop and choosing "indeterminable", option (D). $\frac\infty\infty$ is a form, not an answer.

**32.** *Type:* $\frac\infty\infty$ with a root, and $x\to-\infty$. *Method, and why:* put $x=-t$ with $t\to+\infty$. Then everything is positive and the sign trap goes away.
1. Top: $\sqrt{4(-t)^2+1}=\sqrt{4t^2+1}=t\sqrt{4+\frac1{t^2}}$.
2. Bottom: $-t+3=-t\left(1-\frac3t\right)$.
3. Cancel $t$: $\dfrac{\sqrt{4+\frac1{t^2}}}{-\left(1-\frac3t\right)}\to\frac{2}{-1}=-2$.

**Answer: (B) $-2$.** *Check:* sign: a root is positive and the bottom is negative, so the answer must be negative. This kills (A) and (C). At $x=-1000$ the value is $-2.006$ ✓. *Common mistake:* writing $\sqrt{4x^2}=2x$ gives $+2$, option (A). The truth is $\sqrt{4x^2}=2|x|$, which is $-2x$ for negative $x$.

**33.** *Type:* $0$ times something wild. *Method, and why:* squeeze. As $x\to0$, $\frac1x$ blows up and $\sin\frac1x$ swings without settling. But it stays between $-1$ and $1$.
1. $\left|\sin\frac1x\right|\le1$.
2. Multiply by $|x|$: $\left|x\sin\frac1x\right|\le|x|$. So $-|x|\le x\sin\frac1x\le|x|$.
3. Both ends go to 0, so the middle goes to 0.

**Answer: (A) $0$.** *Check:* at $x=0.001$ the size cannot be more than $0.001$ ✓. *Common mistake:* "$\sin\frac1x$ has no limit, so the whole thing has none" gives (D). A bounded factor times a factor going to 0 always goes to 0. Also, $x\sin\frac1x\to1$ is true only for $x\to\infty$; using it here gives (B).

**34.** *Type:* $\frac00$ with a wild sine. *Method, and why:* split it into a standard part and a squeezed part. Do not use L'Hospital: the derivative of the top contains $\cos\frac1x$, which has no limit.
1. $\frac{x^2\sin(1/x)}{\sin x}=\frac x{\sin x}\cdot x\sin\frac1x$.
2. $\frac x{\sin x}\to1$ (the standard limit upside down).
3. $x\sin\frac1x\to0$ (question 33).
4. Both limits exist, so multiply: $1\cdot0=0$.

**Answer: (A) $0$.** *Check:* the size is about $|x|$ or less near 0, so at $x=0.1$ it should be under about $0.1$; it is $-0.054$ ✓. *Common mistake:* L'Hospital gives $\frac{2x\sin\frac1x-\cos\frac1x}{\cos x}$, which swings. Reading that as "does not exist" gives (D).

**35.** *Type:* $\frac\infty\infty$. *Method, and why:* L'Hospital. The form is right, and both derivatives are easy.
1. Top: derivative of $\ln x$ is $\frac1x$.
2. Bottom: derivative of $\sqrt x$ is $\frac1{2\sqrt x}$.
3. $\dfrac{1/x}{1/(2\sqrt x)}=\frac{2\sqrt x}x=\frac2{\sqrt x}$.
4. As $x\to\infty$, $\frac2{\sqrt x}\to0$.

**Answer: $0$.** *Check:* at $x=10^6$: $\frac{13.8}{1000}=0.0138$ ✓. Remember the general fact: every positive power of $x$ beats $\ln x$ in the end.

**36.** *Type:* greatest integer, one side only. *Method, and why:* first find the value of $[x]$ just below 2. It is a fixed number there, so the rest is substitution.
1. Just below 2, for example $x=1.99$, the greatest integer not above $x$ is 1. So $[x]=1$.
2. The expression is $x+1$ for $1\le x<2$.
3. As $x\to2^-$: $2+1=3$.

**Answer: $3$.** *Check:* $1.99+[1.99]=1.99+1=2.99$ ✓. *Common mistake:* using $[2]=2$ and answering 4. That is the value **at** 2 (and the right-hand limit), not the left-hand limit.

**37.** *Type:* $1^\infty$. *Method, and why:* this is the definition of $e$, so just recognise it. The rule "power × (base − 1)" also gives it.
1. Base $1+\frac1x\to1$, power $x\to\infty$.
2. Power × (base − 1) $=x\cdot\frac1x=1$.
3. The limit is $e^1=e$.

**Answer: (C) $e$.** *Check:* $1.001^{1000}=2.7169$, and $e=2.7183$ ✓. *Common mistake:* "1 to any power is 1" gives (B). The base is never exactly 1; it is slightly more than 1, multiplied a huge number of times.

**38.** *Type:* $1^\infty$. *Method, and why:* use question 37 and a power rule. It is a one-line job.
1. $\left(1+\frac1x\right)^{2x}=\left[\left(1+\frac1x\right)^x\right]^2$, because $(a^m)^2=a^{2m}$.
2. The inside tends to $e$. Squaring is continuous, so the limit is $e^2$.

**Answer: (D) $e^2$.** *Check:* power × (base − 1) $=2x\cdot\frac1x=2$ ✓. At $x=1000$: $1.001^{2000}=7.38$, and $e^2=7.39$ ✓. *Common mistake:* missing the 2 in the power gives (B).

**39.** *Type:* $1^\infty$. *Method, and why:* use $\lim f^g=e^{\lim g(f-1)}$. It is allowed because the base goes to 1 and the power to $\infty$.
1. Base − 1 $=-\frac3x$.
2. Power × (base − 1) $=x\cdot\left(-\frac3x\right)=-3$.
3. The limit is $e^{-3}$.

**Answer: (D) $e^{-3}$.** *Check:* the base is **less** than 1, so the answer must be less than 1. This kills (C) and (A). At $x=1000$: $0.997^{1000}=0.0496$, and $e^{-3}=0.0498$ ✓. *Common mistake:* losing the minus sign gives $e^3$, option (C).

**40.** *Type:* $1^\infty$ at $x\to0$. *Method, and why:* same rule as question 39. The form is $1^\infty$ even though $x\to0$, because the power $\frac3x$ blows up.
1. Base − 1 $=2x$.
2. Power × (base − 1) $=\frac3x\cdot2x=6$.
3. The limit is $e^6$.

(From the left the power goes to $-\infty$. The product is still 6, so both sides agree.)

**Answer: (C) $e^6$.** *Check:* at $x=0.001$: $1.002^{3000}=401$, and $e^6=403$ ✓. *Common mistake:* using only the 2 gives (A), only the 3 gives (B). The two numbers multiply.

## Level 3: GATE level

**41.** *Type:* $\frac00$ with $x^2$ inside the cosine. *Method, and why:* the standard limit $\frac{1-\cos u}{u^2}\to\frac12$ with $u=x^2$. It fits exactly because $u^2=x^4$. L'Hospital would need several long rounds.
1. Take out the 2 below: $\frac{1-\cos(x^2)}{2x^4}=\frac12\cdot\frac{1-\cos(x^2)}{x^4}$.
2. Let $u=x^2$. As $x\to0$, $u\to0$. And $x^4=(x^2)^2=u^2$.
3. $\frac12\cdot\frac{1-\cos u}{u^2}\to\frac12\cdot\frac12=\frac14$.

**Answer: (C) $\frac14$.** *Check:* at $x=0.5$: $\frac{1-\cos0.25}{0.125}=0.2487$ ✓. *Common mistake:* forgetting the 2 that is already below gives $\frac12$, option (B). Also, do not test with a very small $x$: a calculator rounds $\cos(x^2)$ to 1 and shows 0, which would push you to (A).

**42.** *Type:* $\frac00$: every term goes to 0. *Method, and why:* divide **every** term by $x$. Then each piece has a normal limit and nothing cancels. It is shorter than L'Hospital, where $x\cos x$ needs the product rule.
1. Divide top and bottom by $x$: $\dfrac{-\frac{\sin x}x}{2\cdot\frac{\sin x}x+\cos x}$. Note that $\frac{x\cos x}x=\cos x$.
2. As $x\to0$: $\frac{\sin x}x\to1$ and $\cos x\to1$.
3. $\frac{-1}{2\cdot1+1}=-\frac13$.

**Answer: $-\frac13\approx-0.333$** (type $-0.33$). *Check:* at $x=0.1$ the value is $-0.3337$ ✓. *Common mistake:* treating $x\cos x$ as 0 because $x\to0$. That gives $\frac{-1}2$. It goes to 0 at the same speed as $\sin x$, so it counts.

**43.** *Type:* the question itself gives an inequality. *Method, and why:* squeeze. The unknown expression is trapped between two things that we can find easily, so no calculation with $\sin$ or $\cos$ is needed.
1. Left end: $2-\frac{x^2}3\to2-0=2$.
2. Right end: $2$ is constant, so it stays 2.
3. Both ends go to the **same** number, so the middle goes to 2.

**Answer: (D) $2$.** *Check:* direct: $\frac{x\sin x}{1-\cos x}\approx\frac{x\cdot x}{x^2/2}=2$ ✓. *Common mistake:* substituting $x=0$ gives $\frac00$, and guessing 0 or 1 from it gives (A) or (C). Note also that the middle is always **less** than 2, but its limit can still **equal** 2.

**44.** *Type:* shape of a function at a point. A limit plus a look at the neighbours. *Method, and why:* use the series of $\sin t$. It shows the value at 0 and what happens next to 0, both at once. Differentiating $\frac{\sin t}t$ twice is much longer.
1. $\sin t=t-\frac{t^3}6+\frac{t^5}{120}-\dots$, so $\frac{\sin t}t=1-\frac{t^2}6+\frac{t^4}{120}-\dots$.
2. As $t\to0$ this goes to 1, and $f(0)=1$.
3. For small $t\ne0$, on **both** sides, $t^2>0$, so $f(t)\approx1-\frac{t^2}6<1$.
4. The value at 0 is bigger than all its neighbours.

- (A) minimum: wrong, the neighbours are lower, not higher.
- (B) discontinuity: wrong, the limit 1 equals $f(0)=1$.
- (C) point of inflection: wrong, near 0 the curve is $1-\frac{t^2}6$, which bends downward on both sides.
- (D) maximum: correct.

**Answer: (D) a maximum.** *Check:* $f(0.1)=0.9983$ and $f(-0.1)=0.9983$, both below 1 ✓. *Common mistake:* saying "$\frac00$ at $t=0$, so a discontinuity" gives (B). The question fills the hole with $f(0)=1$.

**45.** *Type:* $\frac00$: $e^0-\cos0=1-1$. *Method, and why:* add and subtract 1. $e^{x^2}$ and $\cos x$ are different functions, and each standard limit needs its own 1.
1. $e^{x^2}-\cos x=(e^{x^2}-1)+(1-\cos x)$. Open it to test: the $-1$ and $+1$ cancel ✓.
2. $\frac{e^{x^2}-1}{x^2}\to1$ (standard, with $u=x^2$).
3. $\frac{1-\cos x}{x^2}\to\frac12$.
4. Add: $1+\frac12=\frac32$.

**Answer: (C) $\frac32$.** *Check:* at $x=0.1$ the value is $1.505$ ✓. *Common mistake:* a wrong sign in step 1, $(e^{x^2}-1)-(1-\cos x)$, gives $\frac12$, option (A). Replacing $\cos x$ by 1 at the start gives 1, option (B): it throws away an $x^2$ term, and the bottom is $x^2$.

**46.** *Type:* $\frac00$: $1-1\cdot1=0$. *Method, and why:* add a middle term. It breaks the product of cosines into two standard pieces. (The series is equally short; see the check.)
1. Subtract and add $\cos x$: $1-\cos x\cos2x=(1-\cos x)+(\cos x-\cos x\cos2x)$.
2. Take $\cos x$ common in the second bracket: $(1-\cos x)+\cos x\thinspace(1-\cos2x)$.
3. $\frac{1-\cos x}{x^2}\to\frac12$.
4. $\frac{1-\cos2x}{x^2}\approx\frac{(2x)^2/2}{x^2}=2$, and $\cos x\to1$. So the second part $\to1\cdot2=2$.
5. Add: $\frac12+2=\frac52$.

**Answer: $2.5$.** *Check:* series: $\cos x\cos2x\approx\left(1-\frac{x^2}2\right)(1-2x^2)\approx1-\frac{x^2}2-2x^2$, so the top is $\frac52x^2$ ✓. At $x=0.1$ the value is $2.483$ ✓. *Common mistake:* putting $\cos x=1$ at the start. Then only $1-\cos2x$ is left and you get 2.

**47.** *Type:* $\frac00$, a subtraction whose main parts cancel. *Method, and why:* use a trig formula first. Taking $\tan x$ common changes the subtraction into a product, and then replacement is allowed.
1. $\tan x=\frac{\sin x}{\cos x}$, so $\sin x=\tan x\cos x$.
2. Top: $\tan x-\tan x\cos x=\tan x\thinspace(1-\cos x)$.
3. Share out $x^3=x\cdot x^2$: $\frac{\tan x}x\cdot\frac{1-\cos x}{x^2}$.
4. $1\cdot\frac12=\frac12$.

**Answer: $0.5$.** *Check:* series: $\left(x+\frac{x^3}3\right)-\left(x-\frac{x^3}6\right)=\frac{x^3}3+\frac{x^3}6=\frac{x^3}2$ ✓. At $x=0.1$ the value is $0.501$ ✓. *Common mistake:* replacing both $\tan x$ and $\sin x$ by $x$ gives $x-x=0$, so the answer 0. The $x$ terms cancel, and the answer lives in the $x^3$ terms you threw away.

**48.** *Type:* $\frac00$. The bracket is the start of the series of $e^x$. *Method, and why:* use the series. The question has already removed the first three terms, so the next term is the answer. L'Hospital also works, but needs three rounds.
1. $e^x=1+x+\frac{x^2}2+\frac{x^3}6+\frac{x^4}{24}+\dots$ (the coefficients are $\frac1{n!}$).
2. Subtract $1+x+\frac{x^2}2$: what is left is $\frac{x^3}6+\frac{x^4}{24}+\dots$.
3. Divide by $x^3$: $\frac16+\frac x{24}+\dots$.
4. As $x\to0$: $\frac16$.

**Answer: (B) $\frac16$.** *Check:* L'Hospital three times: $\frac{e^x-1-x}{3x^2}$, then $\frac{e^x-1}{6x}$, then $\frac{e^x}6\to\frac16$ ✓. At $x=0.1$ the value is $0.171$ ✓. *Common mistake:* thinking "$e^x$ equals the bracket for small $x$, so the top is 0" gives (A). The leftover is small, but so is $x^3$.

**49.** *Type:* $\infty-\infty$ with two roots. *Method, and why:* conjugate. We cannot subtract two infinities, but multiplying by the sum of the roots makes them disappear.
1. Put it over 1 and multiply top and bottom by $\sqrt{n^2+n}+\sqrt{n^2+1}$.
2. Top: $(n^2+n)-(n^2+1)=n-1$.
3. Bottom: take $n$ out of each root: $n\sqrt{1+\frac1n}+n\sqrt{1+\frac1{n^2}}$.
4. Divide top and bottom by $n$: $\dfrac{1-\frac1n}{\sqrt{1+\frac1n}+\sqrt{1+\frac1{n^2}}}$.
5. As $n\to\infty$: $\frac1{1+1}=\frac12$.

**Answer: $0.5$.** *Check:* shortcut $\sqrt{n^2+bn+c}\approx n+\frac b2$. First root $\approx n+\frac12$, second root $\approx n+0$. Difference $\frac12$ ✓. At $n=100$ the value is $0.494$ ✓. *Common mistake:* saying "both roots are about $n$, so the answer is 0". When the big parts cancel, the small leftover is the answer.

**50.** *Type:* $\infty-\infty$ with one root. *Method, and why:* conjugate, for the same reason as question 49. (Only the root is under the root sign; the $-x$ is outside.)
1. Multiply top and bottom by $\sqrt{x^2+x-1}+x$.
2. Top: $(x^2+x-1)-x^2=x-1$.
3. The fraction is $\frac{x-1}{\sqrt{x^2+x-1}+x}$. Divide top and bottom by $x$: $\dfrac{1-\frac1x}{\sqrt{1+\frac1x-\frac1{x^2}}+1}$.
4. As $x\to\infty$: $\frac1{1+1}=\frac12$.

**Answer: (C) $\frac12$.** *Check:* complete the square: $x^2+x-1=\left(x+\frac12\right)^2-\frac54$. For large $x$ the root is about $x+\frac12$; take away $x$ and $\frac12$ is left ✓. At $x=100$ the value is $0.494$ ✓. *Common mistake:* "$\infty-\infty=0$" gives (A), and "the root is infinite" gives (B).

**51.** *Type:* a non-zero number over 0 (not indeterminate). *Method, and why:* look at each side of $\frac\pi2$. $\tan x$ has a vertical asymptote there, so only the size and the sign matter.
1. $\tan x=\frac{\sin x}{\cos x}$. At $\frac\pi2$, $\sin x\to1$ and $\cos x\to0$.
2. From the left, $\cos x$ is small and positive, so $\tan x\to+\infty$.
3. From the right, $\cos x$ is small and negative, so $\tan x\to-\infty$.
4. The modulus makes both sides positive: $|\tan x|\to\infty$ from both sides.
5. The other part is harmless: $|x|\to\frac\pi2$. A huge number divided by about $1.57$ is still huge.

**Answer: (A) $\infty$.** *Check:* at $x=1.57$ (just below $\frac\pi2=1.5708$): $\frac{\tan1.57}{1.57}\approx800$ ✓. A modulus can never be negative, so (D) is out at once. *Common mistake:* using $\frac{\tan x}x\to1$ gives (C). That is for $x\to0$.

**52.** *Type:* $\frac00$ at first look, but the bottom is much smaller. *Method, and why:* shift to zero with $h=x-\frac\pi2$, then compare the powers of $h$.
1. $x=\frac\pi2+h$, so $\cos x=\cos\left(\frac\pi2+h\right)=-\sin h$.
2. The expression is $\frac{-\sin h}{h^3}=-\frac{\sin h}h\cdot\frac1{h^2}$.
3. $\frac{\sin h}h\to1$.
4. $\frac1{h^2}\to+\infty$ on **both** sides, because $h^2$ is always positive.
5. So the limit is $-1\cdot\infty=-\infty$.

**Answer: (A) $-\infty$.** *Check:* at $h=0.1$: $\frac{-0.0998}{0.001}=-99.8$. At $h=-0.1$: $\frac{+0.0998}{-0.001}=-99.8$. Same sign on both sides ✓. *Common mistake:* losing the minus in $\cos(\frac\pi2+h)=-\sin h$ gives $+\infty$, option (D).

**53.** *Type:* $\frac\infty\infty$ with sine and cosine added. *Method, and why:* divide by $x$. The wave parts are bounded, so they vanish. L'Hospital is **not** useful: it gives something that swings.
1. Divide every term by $x$: $\dfrac{3-\frac{\cos x}x}{2+\frac{\sin x}x}$.
2. $\cos x$ and $\sin x$ stay between $-1$ and $1$, so $\frac{\cos x}x\to0$ and $\frac{\sin x}x\to0$.
3. The limit is $\frac{3-0}{2+0}=\frac32$.

**Answer: (C) $\frac32$.** *Check:* at $x=1000$ the value is $1.499$ ✓. *Common mistake:* L'Hospital gives $\frac{3+\sin x}{2+\cos x}$, which never settles. Concluding "does not exist" gives (D). It only means L'Hospital cannot help here.

**54.** *Type:* a derivative first, then a limit. *Method, and why:* do the inside job first. After the chain rule, the $\frac1x$ cancels, so no $0\cdot\infty$ form is left to fight with.
1. $y=e^{-x^2}$. Chain rule: $\frac{dy}{dx}=e^{-x^2}\cdot(-2x)$.
2. Multiply by $\frac1x$: $\frac1x\cdot(-2x)e^{-x^2}=-2e^{-x^2}$.
3. As $x\to\infty$, $-x^2\to-\infty$, so $e^{-x^2}\to0$.
4. The limit is $-2\cdot0=0$.

**Answer: $0$.** *Check:* already at $x=2$: $-2e^{-4}=-0.037$ ✓. *Common mistake:* answering $-2$. That is the limit for $x\to0$, where $e^{-x^2}\to1$.

**55.** *Type:* $1^\infty$: the base goes to $\frac22=1$ and the power to $\infty$. *Method, and why:* use $e^{\lim g(f-1)}$. First make sure the base goes to 1; it does.
1. Base − 1 $=\frac{2x+3}{2x-1}-1=\frac{(2x+3)-(2x-1)}{2x-1}=\frac4{2x-1}$. (Careful: $3-(-1)=4$.)
2. Power × (base − 1) $=x\cdot\frac4{2x-1}=\frac{4x}{2x-1}$.
3. Divide by $x$: $\frac4{2-\frac1x}\to\frac42=2$.
4. The limit is $e^2$.

**Answer: (B) $e^2$.** *Check:* at $x=100$: $\left(\frac{203}{199}\right)^{100}=7.32$, and $e^2=7.39$ ✓. *Common mistake:* "$1^\infty=1$" gives (A). Taking only the 4 and missing the 2 of $2x$ gives $e^4$, option (C).

**56.** *Type:* $1^\infty$: $\cos x\to1$ and $\frac1{x^2}\to\infty$. *Method, and why:* use $e^{\lim g(f-1)}$. The bracket $f-1=\cos x-1$ is a standard limit, so this is one line.
1. Base − 1 $=\cos x-1=-(1-\cos x)$.
2. Power × (base − 1) $=-\frac{1-\cos x}{x^2}\to-\frac12$.
3. The limit is $e^{-1/2}$.

**Answer: (C) $e^{-1/2}$.** *Check:* $\cos x<1$ near 0, so a big power makes it smaller than 1. This kills (A) and (D). At $x=0.1$: $(\cos0.1)^{100}=0.6060$, and $e^{-1/2}=0.6065$ ✓. *Common mistake:* losing the minus gives $e^{1/2}$, option (D); forgetting the $\frac12$ gives $e^{-1}$, option (B).

**57.** *Type:* $1^\infty$ inside a money formula. *Method, and why:* take away the story: it is $\lim(1+\frac am)^m=e^a$ with $a=0.05$. Then change the answer into a percentage.
1. Power × (base − 1) $=m\cdot\frac{0.05}m=0.05$.
2. So the limit of the power part is $e^{0.05}=1.05127$.
3. $i_{eff}=1.05127-1=0.05127$.
4. In percent: $0.05127\times100=5.127$, which rounds to $5.13$.

**Answer: $5.13$** (percent). *Check:* series: $e^{0.05}-1\approx0.05+\frac{0.05^2}2=0.05125$ ✓. It must be a little **more** than 5, because you earn interest on interest ✓. *Common mistake:* typing $0.05$. The question asks for a percentage with 2 decimals.

**58.** *Type:* $0^0$. *Method, and why:* bring the power down with $f^g=e^{g\ln f}$. The $e^{\lim g(f-1)}$ shortcut is **not** allowed here, because the base goes to 0, not to 1.
1. $x^x=e^{x\ln x}$. (Allowed because $x>0$ on this side.)
2. Find $\lim_{x\to0^+}x\ln x$. The form is $0\cdot(-\infty)$. Move $x$ down: $\frac{\ln x}{1/x}$, form $\frac{-\infty}\infty$.
3. L'Hospital: $\frac{1/x}{-1/x^2}=\frac1x\cdot(-x^2)=-x\to0$.
4. So $x^x\to e^0=1$.

**Answer: (B) $1$.** *Check:* $0.01^{0.01}=0.955$ and $0.001^{0.001}=0.993$, rising to 1 ✓. *Common mistake:* "0 to any power is 0" gives (A). The power is going to 0 at the same time, and it wins.

**59.** *Type:* $\infty^0$: the bracket blows up and $\frac1x\to0$. *Method, and why:* take out the biggest term. $7^x$ grows much faster than $3^x$, so $3^x$ hardly matters.
1. $3^x+7^x=7^x\left(1+\left(\frac37\right)^x\right)$.
2. Take the power $\frac1x$: $(7^x)^{1/x}\left(1+\left(\frac37\right)^x\right)^{1/x}=7\left(1+\left(\frac37\right)^x\right)^{1/x}$.
3. $\frac37<1$, so $\left(\frac37\right)^x\to0$ and the bracket goes to 1.
4. $\frac1x\to0$, so the second factor goes to $1^0=1$. (This is not indeterminate.)
5. The limit is $7\cdot1=7$.

**Answer: (B) $7$.** *Check:* squeeze: $7^x<3^x+7^x<2\cdot7^x$, so the value is between 7 and $7\cdot2^{1/x}\to7$ ✓. At $x=10$ it is $7.0001$ ✓. *Common mistake:* adding the bases gives 10, option (C). $(a^x+b^x)^{1/x}$ is not $a+b$; for example at $x=2$ it is $\sqrt{9+49}=7.6$.

**60.** *Type:* $1^\infty$: at $x=0$ the base is $\frac{1+1}2=1$, and $\frac1x$ blows up. *Method, and why:* use $e^{\lim g(f-1)}$. It is allowed because the base goes to 1. Then the standard limit $\frac{a^x-1}x\to\ln a$ finishes it.
1. Base − 1 $=\frac{2^x+8^x}2-1=\frac{2^x+8^x-2}2=\frac{(2^x-1)+(8^x-1)}2$.
2. Multiply by $\frac1x$: $\frac12\left(\frac{2^x-1}x+\frac{8^x-1}x\right)$.
3. As $x\to0$: $\frac12(\ln2+\ln8)=\frac12\ln16$.
4. $\frac12\ln16=\ln\sqrt{16}=\ln4$.
5. The limit is $e^{\ln4}=4$.

**Answer: $4$.** *Check:* it is the geometric mean $\sqrt{2\cdot8}=4$. It lies between 2 and 8, as a mean should ✓. At $x=0.01$ the value is $4.01$ ✓. *Common mistake:* answering 5, the ordinary average. That is the value at $x=1$, not the limit at 0.

**61.** *Type:* $\infty-\infty$, two fractions. *Method, and why:* join them into one fraction, so the form becomes $\frac00$. Then shift to zero, because $\ln$ is easy near 1.
1. Common denominator: $\frac1{\ln x}-\frac1{x-1}=\frac{(x-1)-\ln x}{(x-1)\ln x}$.
2. Put $x=1+t$ with $t\to0$: $\frac{t-\ln(1+t)}{t\ln(1+t)}$.
3. Top: the main terms cancel, so use two terms: $\ln(1+t)\approx t-\frac{t^2}2$. Then $t-\ln(1+t)\approx\frac{t^2}2$.
4. Bottom: it is a product, so one term is enough: $t\cdot\ln(1+t)\approx t\cdot t=t^2$.
5. $\frac{t^2/2}{t^2}=\frac12$.

**Answer: $0.5$.** *Check:* at $x=1.1$: $\frac1{0.09531}-10=0.492$ ✓. *Common mistake:* using $\ln(1+t)\approx t$ in the top too. That gives $t-t=0$ and the answer 0. In a subtraction where the main terms cancel, keep the next term.

**62.** *Type:* $\infty-\infty$, two fractions. *Method, and why:* join into one fraction, then use the series. It is the same plan as question 61.
1. $\frac1x-\frac1{e^x-1}=\frac{(e^x-1)-x}{x(e^x-1)}$.
2. Top: $e^x=1+x+\frac{x^2}2+\dots$, so $e^x-1-x\approx\frac{x^2}2$.
3. Bottom: $x(e^x-1)\approx x\cdot x=x^2$. (A product, so one term is enough.)
4. $\frac{x^2/2}{x^2}=\frac12$.

**Answer: $0.5$.** *Check:* at $x=0.1$: $10-9.508=0.492$ ✓. *Common mistake:* saying "$e^x-1\approx x$, so the two fractions cancel and the answer is 0". The leftover $\frac{x^2}2$ is the whole answer.

**63.** *Type:* a sequence given by a rule (recurrence). *Method, and why:* if the sequence settles at $L$, then $x_n$ and $x_{n-1}$ both become $L$, so we can solve for $L$. This is allowed only if it really settles, so we also check that.
1. Put $L$ on both sides: $L=0.5L+1$.
2. $0.5L=1$, so $L=2$.
3. Does it settle? Look at the distance from 2: $x_n-2=0.5x_{n-1}+1-2=0.5(x_{n-1}-2)$. The distance is halved each time, so it goes to 0 ✓.

**Answer: (C) $2$.** *Check:* write a few terms: $0,\ 1,\ 1.5,\ 1.75,\ 1.875,\dots$ heading to 2 ✓. *Common mistake:* stopping after one step, $x_1=1$, gives (B).

**64.** *Type:* $e^{1/x}$ at 0. *Method, and why:* check the left and right sides separately. $\frac1x$ goes to $+\infty$ on one side and $-\infty$ on the other, so $e^{1/x}$ behaves in two different ways. This is a warning sign to remember.
1. Left side, $x\to0^-$: $\frac1x\to-\infty$, so $e^{1/x}\to0$. The value goes to $\frac{0-1}{0+1}=-1$.
2. Right side, $x\to0^+$: $\frac1x\to+\infty$, so $e^{1/x}\to\infty$. Divide top and bottom by $e^{1/x}$: $\frac{1-e^{-1/x}}{1+e^{-1/x}}$.
3. Now $e^{-1/x}\to0$, so the right side goes to $\frac{1-0}{1+0}=1$.
4. $-1\ne1$, so there is no limit.

**Answer: (D) limit does not exist.** *Check:* at $x=0.1$ the value is almost $1$ ($e^{10}\approx22026$, so $\frac{22025}{22027}$); at $x=-0.1$ it is almost $-1$ ✓. *Common mistake:* checking only one side gives (A) or (B). Taking the average of the two sides gives 0, option (C).

**65.** *Type:* greatest integer of something that goes to 1. *Method, and why:* do **not** put the limit inside the bracket. The bracket jumps at whole numbers, so we must know whether $\frac{\sin x}x$ comes to 1 from below or from above.
1. For small $x\ne0$: $\frac{\sin x}x\approx1-\frac{x^2}6$, on both sides of 0.
2. So it is a little **less** than 1, but more than 0. Example: $0.998$.
3. The greatest integer of any number from 0 up to just below 1 is 0.
4. The expression is exactly 0 near $x=0$, so the limit is 0.

**Answer: (A) $0$.** *Check:* at $x=\pm0.1$: $[0.9983]=0$ ✓. *Common mistake:* saying "$\frac{\sin x}x\to1$ and $[1]=1$" gives (B).

**66.** *Type:* two variables, $\frac00$. *Method, and why:* try different paths. In two variables the limit must be the same along **every** path, so two different answers prove that it does not exist. Top and bottom both have degree 2, so straight lines should be enough.
1. Go along the line $y=mx$: $\frac{x\cdot mx}{x^2+m^2x^2}=\frac{mx^2}{x^2(1+m^2)}$.
2. Cancel $x^2$: $\frac m{1+m^2}$.
3. This depends on $m$. For $m=0$ it is 0. For $m=1$ it is $\frac12$.
4. Two paths give two values, so there is no limit.

**Answer: (D) Limit does not exist.** *Check:* point $(0.01,0)$ gives 0, point $(0.01,0.01)$ gives $\frac{0.0001}{0.0002}=0.5$ ✓. *Common mistake:* testing only the axes. Both give 0, which leads to (C).

**67.** *Type:* two variables, $\frac00$, with uneven powers. *Method, and why:* find a path that makes the two terms of the bottom the **same size**. Here $x^4$ and $y^2$ match when $y=x^2$. Straight lines are not enough.
1. Along a line $y=mx$: $\frac{x^2\cdot mx}{x^4+m^2x^2}=\frac{mx^3}{x^2(x^2+m^2)}=\frac{mx}{x^2+m^2}\to0$ for $m\ne0$. For $m=0$ the top is already 0.
2. So every straight line gives 0. This does **not** prove the limit is 0.
3. Along $y=x^2$: $\frac{x^2\cdot x^2}{x^4+x^4}=\frac{x^4}{2x^4}=\frac12$.
4. $0\ne\frac12$, so there is no limit.

**Answer: (D) limit does not exist.** *Check:* point $(0.1,0.01)$: $\frac{0.0001}{0.0001+0.0001}=0.5$, but point $(0.01,0.01)$ on the line $y=x$ gives about $0.01$ ✓. *Common mistake:* stopping after straight lines gives (A). Using only the curve gives $\frac12$, option (B).

**68.** *Type:* MSQ, four separate limits at infinity. *Method, and why:* name the form of each one and solve it alone. In an MSQ, never let one option decide another.
- (A) $x^{1/x}$ is $\infty^0$. Bring the power down: $x^{1/x}=e^{\frac{\ln x}x}$. $x$ beats $\ln x$, so $\frac{\ln x}x\to0$ and the limit is $e^0=1$. **True.**
- (B) $x\sin\frac1x$ is $\infty\cdot0$. Put $t=\frac1x\to0$: $\frac{\sin t}t\to1$. **True.**
- (C) $\frac{\sin x}x$ is bounded over infinity, so it goes to 0, not 1. **False.**
- (D) $\left(1+\frac1{x^2}\right)^x$ is $1^\infty$. Power × (base − 1) $=x\cdot\frac1{x^2}=\frac1x\to0$, so the limit is $e^0=1$. **True.**

**Answer: (A), (B), (D).** *Check:* at $x=1000$: (A) $1000^{0.001}=1.007$; (B) $1000\sin0.001=1.000$; (C) at most $0.001$ in size; (D) $\approx e^{0.001}=1.001$ ✓. *Common mistake:* ticking (C) from memory. The value 1 belongs to $x\to0$. Another slip is leaving out (D) because "$1^\infty$ gives $e$". It gives $e$ only when power × (base − 1) goes to 1.

**69.** *Type:* $\frac00$ with a complex number, $i^2=-1$. *Method, and why:* factor and cancel $(z-i)$. The bottom already shows the group $z^2+2$ twice, once we take $z$ out. Cancelling works for complex numbers exactly as for real ones.
1. Test: top $i^2+1=0$. Bottom: $i^3+2i-i(i^2+2)=-i+2i-i(1)=0$. So it is $\frac00$.
2. Top: $z^2+1=z^2-i^2=(z-i)(z+i)$.
3. Bottom: $z^3+2z=z(z^2+2)$. So the bottom is $z(z^2+2)-i(z^2+2)=(z-i)(z^2+2)$.
4. Cancel $(z-i)$: $\frac{z+i}{z^2+2}$.
5. Put $z=i$: $\frac{2i}{-1+2}=2i$.

**Answer: (D) $2i$.** *Check:* L'Hospital: $\frac{2z}{3z^2+2-2iz}$ at $z=i$. Bottom: $-3+2-2i^2=-3+2+2=1$. So $\frac{2i}1=2i$ ✓.

**70.** *Type:* EE system, final value. *Method, and why:* read the matrix as two separate equations. The matrix is diagonal, so $x_1$ and $x_2$ do not affect each other. Matrix exponentials are not needed.
1. First row: $\dot x_1=0\cdot x_1+0\cdot x_2+0\cdot u=0$. So $x_1$ never changes, and $x_1(0)=0$. Hence $x_1(t)=0$.
2. Second row: $\dot x_2=-9x_2+45$ for $t>0$, because $u=1$.
3. The coefficient $-9$ is negative, so $x_2$ settles. When it has settled, $\dot x_2=0$: $0=-9x_2+45$, so $x_2=5$.
4. $\sqrt{0^2+5^2}=5$.

**Answer: $5$.** *Check:* full solution: $x_2=5(1-e^{-9t})$. At $t=0$ it is 0 ✓, and it goes to 5 ✓. *Common mistake:* answering 45, the input number, without dividing by 9.

**71.** *Type:* EE, first-order lag with a ramp input. *Method, and why:* solve the first-order equation. The input $kt$ grows for ever, so the output never settles; only the **difference** settles. So we need the solution, not just a gain.
1. A thermometer with time constant $\tau$ obeys $\tau\frac{d\theta}{dt}+\theta=\theta_l=kt$.
2. After a long time, try a ramp: $\theta=At+B$. Then $\tau A+At+B=kt$.
3. Match the $t$ terms: $A=k$. Match the constants: $\tau k+B=0$, so $B=-k\tau$.
4. The full solution adds a dying part: $\theta=kt-k\tau+k\tau e^{-t/\tau}$. (At $t=0$ this gives 0 ✓.)
5. Error: $\theta-\theta_l=-k\tau+k\tau e^{-t/\tau}\to-k\tau$.

**Answer: (D) $-k\tau$.** *Check:* sign: the thermometer is late, so it reads **less** than a rising bath; the error is negative. Units: $k$ is degrees per second, so $k\tau$ is degrees. $-k$ alone has the wrong units, so (C) is out ✓. *Common mistake:* thinking "in steady state the error is 0" gives (B). That is true for a step input, not for a ramp.

**72.** *Type:* EE, closed loop, steady-state error. *Method, and why:* find $\frac YR$, then the final value of $y$, then $r-y$. The error is defined in the question as $r-y$, so the ready error-constant formulas for **unity** feedback do not fit here.
1. Forward $G=\frac1{s(s+1)}$, feedback $H=K$. $\frac YR=\frac G{1+GH}=\frac{\frac1{s(s+1)}}{1+\frac K{s(s+1)}}=\frac1{s^2+s+K}$.
2. Is it stable? For $K>0$ all coefficients of $s^2+s+K$ are positive, so both poles are in the left half plane. The final value theorem is allowed.
3. $R(s)=\frac1s$. $y(\infty)=\lim_{s\to0}s\cdot\frac1s\cdot\frac1{s^2+s+K}=\frac1K$.
4. $e_{ss}=1-\frac1K=\frac{K-1}K$.

**Answer: (A) $\frac{K-1}K$.** *Check:* put $K=1$ (unity feedback, type 1 system): the error must be 0, and (A) gives 0 ✓. Put $K=4$: $y\to0.25$ and the error is $0.75=\frac34$ ✓; there (B), (C) and (D) give $\frac12$, $0$ and $-\frac34$, all wrong. *Common mistake:* "type 1 system, so step error is 0" gives (C). That is the error $r-Ky$, not $r-y$. Writing $y-r$ gives (D).

**73.** *Type:* final value with an unknown $K$. *Method, and why:* final value theorem: $\lim_{t\to\infty}f(t)=\lim_{s\to0}sF(s)$. It is much shorter than finding $f(t)$. But it is allowed only if the poles of $sF(s)$ are in the left half plane, so we test that at the end.
1. Take $s$ out of the bottom: $F(s)=\frac{3s+1}{s\left(s^2+4s+K-3\right)}$.
2. $sF(s)=\frac{3s+1}{s^2+4s+K-3}$.
3. Put $s=0$: $\frac1{K-3}$.
4. This must be 1: $K-3=1$, so $K=4$.
5. Test the poles for $K=4$: $s^2+4s+1=0$ gives $s=-2\pm\sqrt3$, that is $-0.27$ and $-3.73$. Both negative, so the theorem was allowed ✓.

**Answer: (D) $4$.** *Check:* try the other options: $K=1$ gives $-\frac12$, $K=2$ gives $-1$, $K=3$ gives $\frac10$. None is 1 ✓. (Those cases are not even stable.) *Common mistake:* forgetting the $-3$ and setting $\frac1K=1$ gives (A).

**74.** *Type:* EE, two coupled equations, final values. *Method, and why:* add and subtract the equations. The two right sides are opposite, so adding makes everything cancel, and subtracting leaves one simple equation. No eigenvalues are needed.
1. Add: $\frac{d}{dt}(x_1+x_2)=(x_2-x_1)+(x_1-x_2)=0$. So $x_1+x_2$ is constant. Call it $S=x_1(0)+x_2(0)$.
2. Let $d=x_2-x_1$. Subtract: $\frac{dd}{dt}=(x_1-x_2)-(x_2-x_1)=-2(x_2-x_1)=-2d$.
3. So $d=d(0)e^{-2t}\to0$. The two become equal.
4. Equal and with sum $S$: each goes to $\frac S2=\frac{x_1(0)+x_2(0)}2$. This is finite.

**Answer: (C) $x_{1f}=x_{2f}<\infty$.** *Check:* take $x_1(0)=0,\ x_2(0)=2$. At the start $\frac{dx_1}{dt}=2$ (up) and $\frac{dx_2}{dt}=-2$ (down): they move towards each other and meet at 1 ✓. It is like two equal tanks joined by a pipe. *Common mistake:* thinking the starting order $x_1<x_2$ stays in the final values gives (A). The gap shrinks to 0.

**75.** *Type:* unknown constant from "the limit is finite". *Method, and why:* look at the bottom at $x=\pi$. If the bottom is 0 and the limit is finite, the top must also be 0. That gives an equation for $\alpha$. Then L'Hospital is allowed, because the form is $\frac00$.
1. Bottom at $\pi$: $\pi-\pi+2\sin\pi=0$.
2. Top at $\pi$ must be 0: $\pi^2+\alpha\pi+2\pi^2=0$. So $\alpha\pi=-3\pi^2$ and $\alpha=-3\pi$.
3. L'Hospital: top derivative $2x+\alpha=2x-3\pi$; bottom derivative $1+2\cos x$.
4. At $x=\pi$: top $2\pi-3\pi=-\pi$; bottom $1+2(-1)=-1$.
5. $p=\frac{-\pi}{-1}=\pi$.

**Answer: (A) $\alpha=-3\pi$, $p=\pi$.** *Check:* all four options have different $\alpha$, so in the exam you can stop after step 2 ✓. Numbers: at $x=\pi+0.1$ the value is $3.05$, close to $\pi=3.14$ ✓. *Common mistake:* a sign slip with $\cos\pi=-1$, which gives bottom $+3$.

**76.** *Type:* unknown constant from "the limit is finite". *Method, and why:* use the series, because the bottom is a plain power $x^3$. Any term on top smaller than $x^3$ (here the $x$ term) must vanish, or the limit would be infinite.
1. $\sin u=u-\frac{u^3}6+\dots$. With $u=2x$: $\sin2x=2x-\frac{(2x)^3}6=2x-\frac{8x^3}6$.
2. $a\sin x=ax-\frac{ax^3}6$.
3. Add: $(2+a)x+\left(-\frac86-\frac a6\right)x^3+\dots$.
4. The $x$ term gives $\frac{(2+a)x}{x^3}=\frac{2+a}{x^2}$, which blows up unless $2+a=0$. So $a=-2$.
5. The limit is the $x^3$ coefficient: $-\frac86+\frac26=-\frac66=-1$.

**Answer: (A) $a=-2$, limit $=-1$.** *Check:* exact way: $\sin2x-2\sin x=2\sin x\cos x-2\sin x=-2\sin x(1-\cos x)\approx-2x\cdot\frac{x^2}2=-x^3$ ✓. *Common mistake:* losing the sign in the last step gives (B). Also remember to cube the 2: $(2x)^3=8x^3$.

**77.** *Type:* $\frac00$ with an integral on top. *Method, and why:* L'Hospital with the Leibniz rule. As $x\to0$ the integral shrinks to 0, and so does $x^3$. We only differentiate the integral, so we never have to solve it.
1. Leibniz rule: $\frac d{dx}\int_0^{g(x)}f(t)\thinspace dt=f(g(x))\cdot g'(x)$.
2. Here $f(t)=\sin\sqrt t$ and $g(x)=x^2$. $f(x^2)=\sin\sqrt{x^2}=\sin x$, because $x>0$. And $g'(x)=2x$.
3. Derivative of the top: $\sin x\cdot2x$. Derivative of the bottom: $3x^2$.
4. $\frac{2x\sin x}{3x^2}=\frac23\cdot\frac{\sin x}x\to\frac23$.

**Answer: (C) $\frac23$.** *Check:* for small $t$, $\sin\sqrt t\approx\sqrt t$. $\int_0^{x^2}\sqrt t\thinspace dt=\frac23(x^2)^{3/2}=\frac23x^3$ ✓. *Common mistake:* using $g'(x)=x$ (losing the 2) gives $\frac13$, option (B).

**78.** *Type:* a long sum whose number of terms grows. *Method, and why:* turn the sum into an integral (Riemann sum). Each term goes to 0, but there are more and more of them, so we cannot take limits term by term. The recipe: take out $\frac1n$, write the rest with $\frac kn$, then $\frac kn\to x$ and $\frac1n\to dx$.
1. $\frac1{n+k}=\frac1n\cdot\frac1{1+\frac kn}$ (divide top and bottom by $n$).
2. The sum is $\frac1n\sum_{k=1}^n\frac1{1+\frac kn}$.
3. Limits: $k=1$ gives $\frac1n\to0$, and $k=n$ gives $1$. So it becomes $\int_0^1\frac{dx}{1+x}$.
4. $=\left[\ln(1+x)\right]_0^1=\ln2-\ln1=\ln2$.

**Answer: (C) $\ln2$.** *Check:* there are $n$ terms, each between $\frac1{2n}$ and $\frac1n$, so the sum is between $\frac12$ and 1. This kills (A) and (D). For $n=10$ the sum is $0.669$, close to $\ln2=0.693$ and not to 1 ✓. *Common mistake:* "every term goes to 0, so the sum is 0" gives (A).

**79.** *Type:* a long sum again. *Method, and why:* Riemann sum, with the same recipe as question 78. Top degree 1 and bottom degree 2 in $n,k$ is the signal that $\frac1n$ comes out cleanly.
1. Take $n^2$ out below: $\frac n{n^2+k^2}=\frac n{n^2\left(1+\frac{k^2}{n^2}\right)}=\frac1n\cdot\frac1{1+\left(\frac kn\right)^2}$.
2. The sum becomes $\int_0^1\frac{dx}{1+x^2}$.
3. $=\left[\tan^{-1}x\right]_0^1=\tan^{-1}1-\tan^{-1}0=\frac\pi4$.

**Answer: (A) $\frac\pi4$.** *Check:* each term is between $\frac1{2n}$ and $\frac1n$, so the sum is between $0.5$ and 1; this kills $\frac\pi2=1.57$. For $n=10$ the sum is $0.760$. That is already more than $\ln2=0.693$ and the sums rise towards $\frac\pi4=0.785$ ✓. *Common mistake:* copying $\ln2$ from question 78 gives (D). There the function was $\frac1{1+x}$; here it is $\frac1{1+x^2}$.

**80.** *Type:* EE, output of an integrator after a long time. *Method, and why:* $H(s)=\frac1s$ means "integrate the input". So the final output is the total area under the input. That area is a known integral.
1. $y(t)=\int_0^tx(\tau)\thinspace d\tau=\int_0^t\frac{\sin\tau}{\pi\tau}\thinspace d\tau$. The lower limit is 0 because of $u(t)$.
2. As $t\to\infty$: $y(\infty)=\frac1\pi\int_0^\infty\frac{\sin\tau}\tau\thinspace d\tau$.
3. Known integral: $\int_0^\infty\frac{\sin\tau}\tau\thinspace d\tau=\frac\pi2$.
4. $y(\infty)=\frac1\pi\cdot\frac\pi2=\frac12$.

**Answer: $0.5$.** *Check:* by Laplace: the transform of $\frac{\sin t}t$ is $\frac\pi2-\tan^{-1}s$. So $X(0)=\frac1\pi\cdot\frac\pi2=\frac12$, and $y(\infty)=\lim_{s\to0}s\cdot\frac1sX(s)=X(0)=\frac12$ ✓. *Common mistake:* using the area from $-\infty$ to $\infty$, which is $\pi$, and answering 1. The step $u(t)$ keeps only half of it.

## Level 4: Mixed test

**81.** *Type:* $\infty-\infty$ with a root. *Method, and why:* conjugate. Multiply by the same thing with a plus, and the root disappears from the top.
1. Multiply top and bottom by $x+\sqrt{x^2+x}$.
2. Top: $x^2-(x^2+x)=-x$. Keep the bracket, so that both terms change sign.
3. The fraction is $\frac{-x}{x+\sqrt{x^2+x}}$. Divide top and bottom by $x$: $\dfrac{-1}{1+\sqrt{1+\frac1x}}$.
4. As $x\to\infty$: $\frac{-1}{1+1}=-\frac12$.

**Answer: (B) $-0.5$.** *Check:* sign: $\sqrt{x^2+x}$ is bigger than $x$, so the answer must be negative or 0 ✓. At $x=100$: $100-100.4988=-0.499$ ✓. *Common mistake:* "for large $x$ the root is $x$, so the answer is 0" gives (D). The root is about $x+\frac12$, and that $\frac12$ is the answer.

**82.** *Type:* $1^\infty$: the base $x\to1$ and the power $\frac1{1-x}$ blows up. *Method, and why:* use $e^{\lim g(f-1)}$. The base goes to 1, so it is allowed, and here the product cancels completely.
1. Base − 1 $=x-1$.
2. Power × (base − 1) $=\frac{x-1}{1-x}$. The top is minus the bottom, so this is $-1$ for every $x\ne1$.
3. The limit is $e^{-1}=\frac1e$.

**Answer: (C) $\frac1e$.** *Check:* at $x=1.01$ the power is $\frac1{-0.01}=-100$, and $1.01^{-100}=0.370$; $\frac1e=0.368$ ✓. *Common mistake:* reading $\frac{x-1}{1-x}$ as $+1$ gives $e$, option (B). "1 to any power" gives (A). Do not choose (D) only because the power goes to $+\infty$ on one side and $-\infty$ on the other: the product is $-1$ on both.

**83.** *Type:* $\frac00$: $1-0-1=0$ and $1-1=0$. *Method, and why:* use the series. The top is a subtraction where the main terms cancel, so we need the $x^2$ term. L'Hospital twice is just as good (see the check).
1. Top: $e^x=1+x+\frac{x^2}2+\dots$, so $e^x-x-1\approx\frac{x^2}2$.
2. Bottom: $\cos x=1-\frac{x^2}2+\dots$, so $\cos x-1\approx-\frac{x^2}2$.
3. $\dfrac{x^2/2}{-x^2/2}=-1$.

**Answer: (A) $-1$.** *Check:* L'Hospital: $\frac{e^x-1}{-\sin x}$ (still $\frac00$), then $\frac{e^x}{-\cos x}\to\frac1{-1}=-1$ ✓. Sign: the top is positive and $\cos x-1$ is negative ✓. *Common mistake:* using $1-\cos x$ in place of $\cos x-1$ gives $+1$, option (C).

**84.** *Type:* EE, step response, final value. *Method, and why:* for a stable system with a unit step input, the output settles at the DC gain $G(0)$. The pole is at $-1$, so the system is stable and this is allowed.
1. Final value theorem: $y(\infty)=\lim_{s\to0}s\cdot\frac1s\cdot G(s)=G(0)=\frac2{0+1}=2$.
2. For large $t$, $\mu(t)=1$.
3. $e(\infty)=y(\infty)-\mu(\infty)=2-1=1$.

**Answer: $1$.** *Check:* full solution: $y=2(1-e^{-t})$, so $e=2-2e^{-t}-1=1-2e^{-t}\to1$ ✓. *Common mistake:* using the usual "input − output" and typing $-1$. Here the question defines $e=y-\mu$.

**85.** *Type:* $\frac00$. *Method, and why:* use the series and compare the powers. The top starts at $x^3$ and the bottom at $x^2$, so the top is smaller.
1. Top: $\sin x=x-\frac{x^3}6+\dots$, so $x-\sin x\approx\frac{x^3}6$.
2. Bottom: $1-\cos x\approx\frac{x^2}2$.
3. $\frac{x^3/6}{x^2/2}=\frac{x^3}6\cdot\frac2{x^2}=\frac x3$.
4. As $x\to0$: $0$.

**Answer: (A) $0$.** *Check:* at $x=0.1$ the value is $0.033$, which is $\frac{0.1}3$ ✓. L'Hospital: $\frac{1-\cos x}{\sin x}$, then $\frac{\sin x}{\cos x}\to\frac01=0$ ✓. *Common mistake:* using the rule once more after the form is $\frac01$. It is no longer $\frac00$, so stop and substitute. Also, "0 over 0 is not defined" gives (D), but that is only the form.

**86.** *Type:* a sequence given by a rule. *Method, and why:* at the limit, $x_{n+1}$ and $x_n$ are both $L$, so solve an equation. Then choose the root that fits, and check that the sequence really settles.
1. $L=\sqrt{6+L}$. Square: $L^2=6+L$, so $L^2-L-6=0$.
2. Factor: $(L-3)(L+2)=0$. So $L=3$ or $L=-2$.
3. Every term from $x_1$ on is a square root, so it is not negative. Reject $-2$. So $L=3$.
4. Does it settle? If $x_n<3$ then $x_{n+1}<\sqrt9=3$, so it stays below 3. And $x_{n+1}^2-x_n^2=6+x_n-x_n^2=(3-x_n)(2+x_n)>0$, so it always goes up. A sequence that goes up and stays below a number must settle ✓.

**Answer: $3$.** *Check:* terms: $0,\ 2.449,\ 2.907,\ 2.984,\dots$ heading to 3 ✓. *Common mistake:* keeping $-2$. Squaring adds a false root; $\sqrt{6-2}=2$, not $-2$.

**87.** *Type:* $\frac\infty\infty$. *Method, and why:* divide by the biggest power first, then use "$x$ beats $\ln x$". This is shorter than L'Hospital on $x\ln x$, which needs the product rule.
1. Divide top and bottom by $x^2$: $\dfrac{\frac{\ln x}x}{\frac1{x^2}+1}$.
2. $\frac{\ln x}x\to0$. (L'Hospital: $\frac{1/x}1\to0$.)
3. The bottom $\to0+1=1$.
4. $\frac01=0$.

**Answer: (A) $0$.** *Check:* at $x=1000$: $\frac{6907.8}{1000001}=0.0069$ ✓. *Common mistake:* seeing $x\ln x\to\infty$ on top and choosing (D). The bottom grows faster.

**88.** *Type:* $\infty-\infty$ with a cube root. *Method, and why:* take $x$ out of the cube root and use $(1+u)^n-1\approx nu$. The cube-root conjugate also works, but it is long.
1. $\sqrt[3]{x^3+3x^2}=\sqrt[3]{x^3\left(1+\frac3x\right)}=x\left(1+\frac3x\right)^{1/3}$.
2. Subtract $x$ and take $x$ common: $x\left[\left(1+\frac3x\right)^{1/3}-1\right]$. The form is $\infty\cdot0$.
3. Here $u=\frac3x\to0$ and $n=\frac13$, so the bracket $\approx\frac13\cdot\frac3x=\frac1x$.
4. $x\cdot\frac1x=1$.

**Answer: $1$.** *Check:* $(x+1)^3=x^3+3x^2+3x+1$. Its first two terms are exactly ours, so the cube root is about $x+1$; take away $x$ and 1 is left ✓. At $x=100$ the value is $0.990$ ✓. *Common mistake:* saying the root is about $x$ and answering 0.

**89.** *Type:* EE, steady-state error, with a stability trap. *Method, and why:* **check stability before anything else.** The final value theorem and the error-constant rules are allowed only if the closed loop is stable. So look at the closed-loop poles first.
1. Characteristic equation: $1+G=0$, so $s(s+1)(s+2)+6=0$.
2. Open it: $s(s^2+3s+2)+6=s^3+3s^2+2s+6=0$.
3. Factor by grouping: $s^2(s+3)+2(s+3)=(s+3)(s^2+2)=0$.
4. Poles: $s=-3$ and $s=\pm j\sqrt2$. Two poles sit on the imaginary axis.
5. $E=\frac1s\cdot\frac1{1+G}=\frac{(s+1)(s+2)}{(s+3)(s^2+2)}$. It keeps the poles $\pm j\sqrt2$. They give a sine wave of frequency $\sqrt2$ that never dies, so $e(t)$ has no limit.

- (A) 0: wrong. This is what the final value theorem gives if you use it without permission.
- (B) $\frac13$ and (C) $\frac14$: wrong. $e(t)$ does not settle at any number.
- (D) no limit, oscillating: correct.

**Answer: (D) the limit does not exist, $e(t)$ is oscillatory.** *Check:* Routh for $s^3+3s^2+2s+K$: stable only if $3\cdot2>K$, that is $K<6$. Here $K=6$, exactly on the border ✓. *Common mistake:* "type 1 system, step input, error 0" gives (A). That rule needs a stable loop.

**90.** *Type:* $\infty\cdot(\infty-\infty)$. *Method, and why:* conjugate on the bracket. It turns the difference into a fraction, and then the outside $x$ has something to cancel with.
1. $\sqrt{x^2+4}-x=\frac{(x^2+4)-x^2}{\sqrt{x^2+4}+x}=\frac4{\sqrt{x^2+4}+x}$.
2. Multiply by $x$: $\frac{4x}{\sqrt{x^2+4}+x}$.
3. Divide top and bottom by $x$: $\dfrac4{\sqrt{1+\frac4{x^2}}+1}$.
4. As $x\to\infty$: $\frac4{1+1}=2$.

**Answer: (B) $2$.** *Check:* at $x=100$: $100\times0.019998=1.9998$ ✓. *Common mistake:* the bracket alone goes to 0, and stopping there gives (A). $\infty\cdot0$ is indeterminate, so it must be worked out. Counting only one $x$ in the bottom gives 4, option (C).

**91.** *Type:* $\frac00$, and the moving letter is $\alpha$. *Method, and why:* first ask **which letter moves**. $\alpha\to0$, so $x$ is a fixed positive number, like 5. Then this is the standard limit $\frac{a^u-1}u\to\ln a$.
1. Write $x^\alpha=e^{\alpha\ln x}$.
2. $\frac{e^{\alpha\ln x}-1}\alpha=\ln x\cdot\frac{e^{\alpha\ln x}-1}{\alpha\ln x}$.
3. The second part is $\frac{e^u-1}u\to1$. So the limit is $\ln x$. (For $x=1$ the expression is 0, and $\ln1=0$ ✓.)

**Answer: (A) $\ln x$.** *Check:* take $x=5$, $\alpha=0.01$: the value is $1.622$, and $\ln5=1.609$ ✓. $x\ln x$ would be $8.05$, so (C) is out. *Common mistake:* differentiating with respect to $x$ in L'Hospital. You must differentiate with respect to $\alpha$: $\frac{x^\alpha\ln x}1\to\ln x$.

**92.** *Type:* $\frac00$, a subtraction whose main terms cancel. *Method, and why:* use the series up to $x^2$, because the bottom is $x^2$. Terms with $x^3$ or more will go to 0 anyway.
1. $xe^x=x(1+x+\dots)=x+x^2+\dots$.
2. $\ln(1+x)=x-\frac{x^2}2+\dots$.
3. Subtract: $x+x^2-x+\frac{x^2}2=\frac{3x^2}2$. (Minus a minus is plus.)
4. Divide by $x^2$: $\frac32$.

**Answer: $1.5$.** *Check:* L'Hospital: $\frac{e^x+xe^x-\frac1{1+x}}{2x}$, then $\frac{2e^x+xe^x+\frac1{(1+x)^2}}2\to\frac{2+0+1}2=\frac32$ ✓. At $x=0.1$ the value is $1.52$ ✓. *Common mistake:* the sign in step 3: $x^2-\frac{x^2}2$ gives $0.5$. Replacing both parts by $x$ gives 0.

**93.** *Type:* $\frac00$: at $x=1$ the exponential is 1, so top $1-1$ and bottom $1-1$. *Method, and why:* shift to zero with $t=1-x$. The group $1-x$ is repeated in the question, which is the hint. After that only standard pieces are left.
1. $t=1-x\to0$ and $x=1-t$. The expression is $\frac{1-e^{-ct}}{1-(1-t)e^{-ct}}$.
2. Open the bottom: $1-e^{-ct}+te^{-ct}$.
3. $1-e^{-ct}\approx ct$, because $e^u-1\approx u$ with $u=-ct$.
4. $te^{-ct}\approx t\cdot1=t$.
5. $\frac{ct}{ct+t}=\frac{ct}{t(c+1)}=\frac c{c+1}$. (The bottom terms add to $(c+1)t$. They do not cancel because $c\ne-1$, so the replacement is allowed.)

**Answer: (C) $\frac c{c+1}$.** *Check:* put $c=1$, $x=0.9$: the value is $0.513$. The options give $1$, $2$, $0.5$ and $2$, so only (C) fits ✓. *Common mistake:* putting $x=1$ only in front of the exponential below. Then top and bottom look equal and you get 1, which is no option. Turning the fraction over gives (D).

**94.** *Type:* MSQ, limits with a modulus or $\frac1x$ inside. *Method, and why:* check left and right sides for each option. A modulus or $\frac1x$ often makes the two sides different.
- (A) $\frac{x|x|}x$: cancel $x$ (it is not 0): $|x|\to0$ from both sides. **Exists**, value 0.
- (B) $\frac{\sin|x|}x$: for $x>0$ it is $\frac{\sin x}x\to1$. For $x<0$, $|x|=-x$, so it is $\frac{\sin(-x)}x=-\frac{\sin x}x\to-1$. **Does not exist.**
- (C) $x\tan^{-1}\frac1x$: $\tan^{-1}$ always stays between $-\frac\pi2$ and $\frac\pi2$. Bounded times something going to 0 gives 0. **Exists**, value 0.
- (D) $\tan^{-1}\frac1x$: from the right $\frac1x\to\infty$, so it goes to $\frac\pi2$. From the left $\frac1x\to-\infty$, so it goes to $-\frac\pi2$. **Does not exist.**

**Answer: (A), (C).** *Check:* put $x=\pm0.01$. (A) $0.01$ and $0.01$. (B) about $1$ and $-1$. (C) $0.0156$ and $0.0156$. (D) $1.56$ and $-1.56$ ✓. *Common mistake:* rejecting (C) because $\tan^{-1}\frac1x$ alone has no limit. The factor $x$ in front kills the jump.

**95.** *Type:* $\frac00$ with an integral. *Method, and why:* here the integral is easy, so just do it. The moving letter inside is $t$, so $\frac1x$ is a constant and comes out. Then build $\frac{g(x)}x$, which is linked to $g'(0)$.
1. $\int_0^{g(x)}\frac{2t}x\thinspace dt=\frac1x\left[t^2\right]_0^{g(x)}=\frac{g(x)^2}x$.
2. Split: $g(x)\cdot\frac{g(x)}x$.
3. By the definition of the derivative, $\frac{g(x)}x=\frac{g(x)-g(0)}{x-0}\to g'(0)=2$, because $g(0)=0$.
4. $g$ is differentiable at 0, so it is continuous there: $g(x)\to g(0)=0$.
5. The limit is $0\cdot2=0$.

**Answer: (C) $0$.** *Check:* take an example: $g(x)=2x$. Then the integral is $\frac{4x^2}x=4x\to0$ ✓. *Common mistake:* forgetting the square and stopping at $\frac{g(x)}x\to2$ gives (B).

**96.** *Type:* EE, final value from $F(s)$. *Method, and why:* final value theorem. Check the poles first: all poles of $sF(s)$ must be in the left half plane.
1. $s^2+4s+3=(s+1)(s+3)$. The poles of $sF(s)$ can only be at $-1$ and $-3$: both negative, so the theorem is allowed.
2. $sF(s)=\frac{2s+6}{s^2+4s+3}$.
3. Put $s=0$: $\frac63=2$.

**Answer: $2$.** *Check:* find $f(t)$: $2s+6=2(s+3)$ cancels $(s+3)$, so $F=\frac2{s(s+1)}=\frac2s-\frac2{s+1}$ and $f(t)=2-2e^{-t}\to2$ ✓. *Common mistake:* putting $s=0$ in $F(s)$ itself, without the extra $s$. That gives $\frac60$.

**97.** *Type:* $\frac00$, a cosine inside a cosine. *Method, and why:* use $1-\cos u\approx\frac{u^2}2$ twice, from the inside out. It is allowed because at each stage we have one single block and nothing cancels. L'Hospital would need four long rounds.
1. Inside: $u=1-\cos x\approx\frac{x^2}2$. This goes to 0, so the rule can be used again.
2. Outside: $1-\cos u\approx\frac{u^2}2$.
3. $u^2\approx\left(\frac{x^2}2\right)^2=\frac{x^4}4$, so $\frac{u^2}2\approx\frac{x^4}8$.
4. Divide by $x^4$: $\frac18$.

**Answer: (C) $\frac18$.** *Check:* at $x=0.5$ the value is $0.1197$, close to $0.125$ ✓. *Common mistake:* forgetting the outer $\frac12$ gives $\frac14$, option (B). Forgetting the inner $\frac12$ gives $\frac12$, option (A).

**98.** *Type:* EE, convolution after a long time. *Method, and why:* think of $x_1$ as the impulse response of an RC-type circuit and $x_2$ as a pulse that ends at $t=2$. After the pulse ends, the output can only decay. Then confirm with the integral.
1. $y(t)=\int_{-\infty}^\infty x_1(\tau)\thinspace x_2(t-\tau)\thinspace d\tau$.
2. $x_2(t-\tau)=1$ only when $0<t-\tau<2$, that is $t-2<\tau<t$.
3. For $t>2$ the whole window is at positive $\tau$, so $y(t)=\int_{t-2}^te^{-\tau}\thinspace d\tau$.
4. $=\left[-e^{-\tau}\right]_{t-2}^t=-e^{-t}+e^{-(t-2)}=e^{-t}(e^2-1)$.
5. $e^2-1$ is a fixed number and $e^{-t}\to0$, so $y\to0$.

**Answer: $0$** (type $0.0$). *Check:* at $t=5$: $e^{-5}\times6.389=0.043$, already small ✓. By Laplace: $Y=\frac1{s+1}\cdot\frac{1-e^{-2s}}s$, and $sY\to1\cdot(1-1)=0$ as $s\to0$ ✓. *Common mistake:* forgetting that the pulse switches off. A step that stays on would give 1.

**99.** *Type:* unknown constants at infinity. *Method, and why:* long division. The fraction behaves like a straight line plus something that goes to 0. For the limit to be 0, $ax+b$ must be exactly that line.
1. Divide $x^2+3x+1$ by $x+1$. First term: $x$. $x(x+1)=x^2+x$. Subtract: $2x+1$ is left.
2. Next term: $2$. $2(x+1)=2x+2$. Subtract: $-1$ is left.
3. So $\frac{x^2+3x+1}{x+1}=x+2-\frac1{x+1}$.
4. The expression is $(1-a)x+(2-b)-\frac1{x+1}$. The last part goes to 0.
5. For the limit to be 0 we need $1-a=0$ and $2-b=0$. So $a=1$, $b=2$.

**Answer: (B) $(1,2)$.** *Check:* at $x=100$: $\frac{10301}{101}=101.99$, and $x+2=102$ ✓. *Common mistake:* ignoring the $+1$ in the bottom and dividing by $x$: that gives $x+3$, option (A). The $+1$ takes away one from the constant.

**100.** *Type:* a factorial with an $n$-th root. *Method, and why:* take $\ln$. It changes the product $n!$ into a sum and brings the power $\frac1n$ down. Then the sum becomes an integral.
1. Put $n$ inside the root: $n=(n^n)^{1/n}$. So $\frac{(n!)^{1/n}}n=\left(\frac{n!}{n^n}\right)^{1/n}$.
2. $\frac{n!}{n^n}=\frac1n\cdot\frac2n\cdots\frac nn$: there are $n$ factors on top and $n$ below, so pair them.
3. Take $\ln$ of the whole thing, called $L_n$: $\ln L_n=\frac1n\sum_{k=1}^n\ln\frac kn$.
4. This is a Riemann sum with $\frac kn\to x$: it goes to $\int_0^1\ln x\thinspace dx$. ($\ln x$ is $-\infty$ at 0, but the area is finite and $\ln x$ only goes up, so the sum still works.)
5. $\int\ln x\thinspace dx=x\ln x-x$. At 1: $0-1=-1$. At 0: $x\ln x\to0$, so $0$. The integral is $-1$.
6. So $\ln L_n\to-1$ and $L_n\to e^{-1}=\frac1e$.

**Answer: (D) $\frac1e$.** *Check:* all factors $\frac kn$ are at most 1, so the answer is at most 1; this kills (C). Numbers: $n=10$ gives $0.453$, $n=100$ gives $0.380$, $n=1000$ gives $0.369$, and $\frac1e=0.368$ ✓. *Common mistake:* stopping at $-1$ or forgetting the minus when going back from $\ln$. $e^{+1}$ gives (C).
