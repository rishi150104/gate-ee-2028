# Limits: GATE PYQs, all branches (2007-2026)

Every limits question found in the EE, EC, IN, ME, CE and CH papers, with options as printed. The **answer key is at the end**, so you can try each one first. Methods are in Chapter 12 of `Limits_Continuity_Differentiability_From_Zero.md`. `GATE_Practice_Problems_for_Limits.md` uses 50 of these 53.

**Count:** EE 4, EC 7, IN 7, ME 14, CE 14, CH 7. Total 53.

**How they were found:** keyword search of the paper text, then every question was read from the PDF page. ME and CH papers that are scanned images were read page by page on their maths pages. The list was cross-checked against the Examside chapter lists (Examside has no CH list, so CH has only the direct reading).

**Left out:** questions that only mention a limit (CH 2020 Q.19 on activity coefficients, EC 2014 circuit steady state, EC 2019 Q.31 settling time), and pure continuity questions (see `Continuity_Questions.md`). CS papers are not in the repo.

This file includes everything in the older `EC_Limits_Questions.md`.


---

## EE

### A. Calculus limits

**EE 2010, Q.26** (2 marks)  
At $t = 0$, the function $f(t) = \dfrac{\sin t}{t}$ has

(A) a minimum &emsp; (B) a discontinuity &emsp; (C) a point of inflection &emsp; (D) a maximum

**EE 2017 Set 1, Q.2** (1 mark)  
For a complex number $z$, $\displaystyle\lim_{z \to i} \frac{z^2+1}{z^3 + 2z - i(z^2+2)}$ is

(A) $-2i$ &emsp; (B) $-i$ &emsp; (C) $i$ &emsp; (D) $2i$

### B. Limits inside other subjects

**EE 2018, Q.33** (2 marks)  
Consider a system governed by $\dfrac{dx_1(t)}{dt} = x_2(t) - x_1(t)$ and $\dfrac{dx_2(t)}{dt} = x_1(t) - x_2(t)$. The initial conditions are such that $x_1(0) < x_2(0) < \infty$. Let $x_{1f} = \lim_{t\to\infty} x_1(t)$ and $x_{2f} = \lim_{t\to\infty} x_2(t)$. Which one of the following is true?

(A) $x_{1f} < x_{2f} < \infty$ &emsp; (B) $x_{2f} < x_{1f} < \infty$ &emsp; (C) $x_{1f} = x_{2f} < \infty$ &emsp; (D) $x_{1f} = x_{2f} = \infty$

**EE 2020, Q.2** (1 mark)  
Which of the following is true for all possible non-zero choices of integers $m, n;\ m \ne n$, or all possible non-zero choices of real numbers $p, q;\ p \ne q$, as applicable?

- (A) $\frac{1}{\pi}\int_0^{\pi} \sin m\theta \sin n\theta\thinspace  d\theta = 0$
- (B) $\frac{1}{2\pi}\int_{-\pi/2}^{\pi/2} \sin p\theta \sin q\theta\thinspace  d\theta = 0$
- (C) $\frac{1}{2\pi}\int_{-\pi}^{\pi} \sin p\theta \cos q\theta\thinspace  d\theta = 0$
- (D) $\lim_{\alpha\to\infty} \frac{1}{2\alpha}\int_{-\alpha}^{\alpha} \sin p\theta \sin q\theta\thinspace  d\theta = 0$


---

## EC

### A. Calculus limits

**EC 2007, Q.4** (1 mark)  
$\displaystyle\lim_{\theta \to 0} \frac{\sin(\theta/2)}{\theta}$ is

(A) $0.5$ &emsp; (B) $1$ &emsp; (C) $2$ &emsp; (D) not defined

**EC 2014 Set 2, Q.4** (1 mark)  
The value of $\displaystyle\lim_{x\to\infty}\left(1+\frac1x\right)^x$ is

(A) $\ln 2$ &emsp; (B) $1.0$ &emsp; (C) $e$ &emsp; (D) $\infty$

### B. Limits inside other subjects

**EC 2010, Q.31** (2 marks)  
Given $f(t) = \mathcal{L}^{-1}\left[\dfrac{3s+1}{s^3+4s^2+(K-3)s}\right]$. If $\lim_{t\to\infty} f(t) = 1$, then the value of $K$ is

(A) $1$ &emsp; (B) $2$ &emsp; (C) $3$ &emsp; (D) $4$

**EC 2017 Set 2, Q.19** (1 mark, numerical)  
Consider the state space realization $\begin{bmatrix}\dot x_1\cr \dot x_2\end{bmatrix} = \begin{bmatrix}0&0\cr 0&-9\end{bmatrix}\begin{bmatrix}x_1\cr x_2\end{bmatrix} + \begin{bmatrix}0\cr 45\end{bmatrix}u(t)$ with $x_1(0)=x_2(0)=0$, where $u(t)$ is the unit step. The value of $\lim_{t\to\infty}\left|\sqrt{x_1^2(t)+x_2^2(t)}\right|$ is ______.

**EC 2017 Set 2, Q.34** (2 marks, numerical)  
The transfer function of a causal LTI system is $H(s) = 1/s$. If the input is $x(t) = [\sin(t)/\pi t]\thinspace u(t)$, where $u(t)$ is the unit step, the system output $y(t)$ as $t\to\infty$ is ______.

**EC 2022, Q.33** (2 marks, numerical)  
Let $x_1(t) = e^{-t}u(t)$ and $x_2(t) = u(t) - u(t-2)$, where $u(\cdot)$ is the unit step. If $y(t)$ is the convolution of $x_1(t)$ and $x_2(t)$, then $\lim_{t\to\infty} y(t)$ = ______ (rounded off to one decimal place).

**EC 2024, Q.13** (1 mark)  
In a unity negative feedback control system, $G(s) = \dfrac{6}{s(s+1)(s+2)}$. $R(s), Y(s), E(s)$ are the Laplace transforms of $r(t), y(t), e(t)$. If the input $r(t)$ is a unit step function, then

- (A) $\lim_{t\to\infty} e(t) = 0$
- (B) $\lim_{t\to\infty} e(t) = \frac13$
- (C) $\lim_{t\to\infty} e(t) = \frac14$
- (D) $\lim_{t\to\infty} e(t)$ does not exist, $e(t)$ is oscillatory


---

## IN

### A. Calculus limits

**IN 2008, Q.2** (1 mark)  
$\displaystyle\lim_{x\to0}\frac{\sin x}{x}$ is

(A) indeterminate &emsp; (B) $0$ &emsp; (C) $1$ &emsp; (D) $\infty$

**IN 2016, Q.2** (1 mark, numerical)  
$\displaystyle\lim_{n\to\infty}\left(\sqrt{n^2+n}-\sqrt{n^2+1}\right)$ is ______.

**IN 2021, Q.2** (1 mark)  
Consider the sequence $x_n = 0.5x_{n-1}+1,\ n = 1, 2, \dots$ with $x_0 = 0$. Then $\lim_{n\to\infty} x_n$ is

(A) $0$ &emsp; (B) $1$ &emsp; (C) $2$ &emsp; (D) $\infty$

**IN 2023, Q.23** (1 mark)  
What is $\lim_{x\to0} f(x)$, where $f(x) = x\sin\dfrac1x$?

(A) $0$ &emsp; (B) $1$ &emsp; (C) $\infty$ &emsp; (D) Limit does not exist

### B. Limits inside other subjects

**IN 2007, Q.41** (2 marks)  
A thermometer with time constant $\tau$, initially at the ambient temperature, is used to measure the temperature of a liquid in a bath. The excess temperatures of the thermometer and the liquid over the ambient are $\theta(t)$ and $\theta_l(t)$. If $\theta_l(t) = kt$, where $k$ is a constant, the steady state error $\lim_{t\to\infty}[\theta(t)-\theta_l(t)]$ is

(A) $\infty$ &emsp; (B) $0$ &emsp; (C) $-k$ &emsp; (D) $-k \tau$

**IN 2021, Q.46** (2 marks, numerical)  
Consider a system with transfer function $G(s) = \dfrac{2}{s+1}$. A unit step function $\mu(t)$ is applied to the system, which results in an output $y(t)$. If $e(t) = y(t)-\mu(t)$, then $\lim_{t\to\infty} e(t)$ is ______.

**IN 2024, Q.44** (2 marks)  
In a feedback control system, the forward path is $\dfrac{1}{s(s+1)}$ and the negative feedback path has gain $K$. The steady-state error $e_{ss} = \lim_{t\to\infty}(r(t)-y(t))$ due to a unit step reference $r(t)$ is

(A) $\frac{K - 1}{K}$ &emsp; (B) $\frac{1}{2}$ &emsp; (C) $0$ &emsp; (D) $\frac{1 - K}{K}$


---

## ME

### A. Calculus limits

**ME 2007, Q.27** (2 marks)  
$\displaystyle\lim_{x \to 0}\frac{e^x-\left(1+x+\frac{x^2}{2}\right)}{x^3} =$

(A) $0$ &emsp; (B) $\frac{1}{6}$ &emsp; (C) $\frac{1}{3}$ &emsp; (D) $1$

**ME 2008, Q.3** (1 mark)  
The value of $\displaystyle\lim_{x\to8}\frac{x^{1/3}-2}{x-8}$ is

(A) $\frac{1}{16}$ &emsp; (B) $\frac{1}{12}$ &emsp; (C) $\frac{1}{8}$ &emsp; (D) $\frac{1}{4}$

**ME 2011, Q.13** (1 mark)  
What is $\displaystyle\lim_{\theta\to0}\frac{\sin\theta}{\theta}$ equal to?

(A) $\theta$ &emsp; (B) $\sin\theta$ &emsp; (C) $0$ &emsp; (D) $1$

**ME 2012, Q.14** (1 mark)  
$\displaystyle\lim_{x \to 0}\left(\frac{1-\cos x}{x^2}\right)$ is

(A) $\frac{1}{4}$ &emsp; (B) $\frac{1}{2}$ &emsp; (C) $1$ &emsp; (D) $2$

**ME 2014 Set 1, Q.2** (1 mark)  
$\displaystyle\lim_{x \to 0}\frac{x-\sin x}{1-\cos x}$ is

(A) $0$ &emsp; (B) $1$ &emsp; (C) $3$ &emsp; (D) not defined

**ME 2014 Set 2, Q.2** (1 mark)  
$\displaystyle\lim_{x \to 0}\left(\frac{e^{2x}-1}{\sin(4x)}\right)$ is equal to

(A) $0$ &emsp; (B) $0.5$ &emsp; (C) $1$ &emsp; (D) $2$

**ME 2015 Set 1, Q.14** (1 mark)  
The value of $\displaystyle\lim_{x \to 0}\frac{1-\cos(x^2)}{2x^4}$ is

(A) $0$ &emsp; (B) $\frac{1}{2}$ &emsp; (C) $\frac{1}{4}$ &emsp; (D) undefined

**ME 2015 Set 3, Q.26** (1 mark, numerical)  
The value of $\displaystyle\lim_{x \to 0}\left(\frac{-\sin x}{2\sin x+x\cos x}\right)$ is ______.

**ME 2016 Set 3, Q.2** (1 mark)  
$\displaystyle\lim_{x \to 0}\frac{\log_e(1+4x)}{e^{3x}-1}$ is equal to

(A) $0$ &emsp; (B) $\frac{1}{12}$ &emsp; (C) $\frac{4}{3}$ &emsp; (D) $1$

**ME 2016 Set 3, Q.28** (2 marks)  
$\displaystyle\lim_{x \to \infty}\sqrt{x^2+x-1}-x$ is

(A) $0$ &emsp; (B) $\infty$ &emsp; (C) $\frac{1}{2}$ &emsp; (D) $-\infty$

**ME 2017 Set 1, Q.2** (1 mark)  
The value of $\displaystyle\lim_{x \to 0}\frac{x^3-\sin(x)}{x}$ is

(A) $0$ &emsp; (B) $3$ &emsp; (C) $1$ &emsp; (D) $-1$

**ME 2020 Set 1, Q.2** (1 mark)  
The value of $\displaystyle\lim_{x\to1}\left(\frac{1-e^{-c(1-x)}}{1-x\thinspace e^{-c(1-x)}}\right)$ is

(A) $c$ &emsp; (B) $c + 1$ &emsp; (C) $\frac{c}{c + 1}$ &emsp; (D) $\frac{c + 1}{c}$

**ME 2021 Set 1, Q.2** (1 mark)  
The value of $\displaystyle\lim_{x \to 0}\left(\frac{1-\cos x}{x^2}\right)$ is

(A) $\frac{1}{4}$ &emsp; (B) $\frac{1}{3}$ &emsp; (C) $\frac{1}{2}$ &emsp; (D) $1$

**ME 2022 Set 1, Q.11** (1 mark)  
The limit $p = \displaystyle\lim_{x\to\pi}\left(\frac{x^2+\alpha x+2\pi^2}{x-\pi+2\sin x}\right)$ has a finite value for a real $\alpha$. The value of $\alpha$ and the corresponding limit $p$ are

(A) $\alpha=-3\pi$, and $p=\pi$ &emsp; (B) $\alpha=-2\pi$, and $p=2\pi$ &emsp; (C) $\alpha=\pi$, and $p=\pi$ &emsp; (D) $\alpha=2\pi$, and $p=3\pi$


---

## CE

### A. Calculus limits

**CE 2010, Q.1** (1 mark)  
The $\displaystyle\lim_{x\to0}\frac{\sin\left[\frac23x\right]}{x}$ is

(A) $\frac{2}{3}$ &emsp; (B) $1$ &emsp; (C) $\frac{3}{2}$ &emsp; (D) $\infty$

**CE 2014 Set 1, Q.1** (1 mark)  
$\displaystyle\lim_{x \to \infty}\left(\frac{x+\sin x}{x}\right)$ equals to

(A) $-\infty$ &emsp; (B) $0$ &emsp; (C) $1$ &emsp; (D) $\infty$

**CE 2014 Set 2, Q.26** (2 marks)  
The expression $\displaystyle\lim_{\alpha\to0}\frac{x^\alpha-1}{\alpha}$ is equal to

(A) $\ln x$ &emsp; (B) $0$ &emsp; (C) $x \ln x$ &emsp; (D) $\infty$

**CE 2015 Set 2, Q.14** (1 mark)  
$\displaystyle\lim_{x \to \infty}\left(1+\frac1x\right)^{2x}$ is equal to

(A) $e^{-2}$ &emsp; (B) $e$ &emsp; (C) $1$ &emsp; (D) $e^2$

**CE 2016 Set 2, Q.5** (1 mark)  
What is the value of $\displaystyle\lim_{x\to0,\ y\to0}\frac{xy}{x^2+y^2}$?

(A) $1$ &emsp; (B) $-1$ &emsp; (C) $0$ &emsp; (D) Limit does not exist

**CE 2017 Set 1, Q.21** (1 mark, numerical)  
$\displaystyle\lim_{x \to 0}\left(\frac{\tan x}{x^2-x}\right)$ is equal to ______.

**CE 2019 Set 1, Q.1** (1 mark)  
Which one of the following is correct?

- (A) $\lim_{x\to0}\left(\frac{\sin4x}{\sin2x}\right)=2$ and $\lim_{x\to0}\left(\frac{\tan x}{x}\right)=1$
- (B) $\lim_{x\to0}\left(\frac{\sin4x}{\sin2x}\right)=1$ and $\lim_{x\to0}\left(\frac{\tan x}{x}\right)=1$
- (C) $\lim_{x\to0}\left(\frac{\sin4x}{\sin2x}\right)=\infty$ and $\lim_{x\to0}\left(\frac{\tan x}{x}\right)=1$
- (D) $\lim_{x\to0}\left(\frac{\sin4x}{\sin2x}\right)=2$ and $\lim_{x\to0}\left(\frac{\tan x}{x}\right)=\infty$

**CE 2019 Set 2 (PDF header: Set No 3), Q.3** (1 mark)  
The following inequality is true for all $x$ close to 0: $\ 2-\dfrac{x^2}{3} < \dfrac{x\sin x}{1-\cos x} < 2$. What is the value of $\displaystyle\lim_{x\to0}\frac{x\sin x}{1-\cos x}$?

(A) $0$ &emsp; (B) $\frac{1}{2}$ &emsp; (C) $1$ &emsp; (D) $2$

**CE 2020 Set 1, Q.2** (1 mark)  
The value of $\displaystyle\lim_{x \to \infty}\frac{x^2-5x+4}{4x^2+2x}$ is

(A) $0$ &emsp; (B) $\frac{1}{4}$ &emsp; (C) $\frac{1}{2}$ &emsp; (D) $1$

**CE 2020 Set 2, Q.2** (1 mark)  
The value of $\displaystyle\lim_{x \to \infty}\frac{\sqrt{9x^2+2020}}{x+7}$ is

(A) $\frac{7}{9}$ &emsp; (B) $1$ &emsp; (C) $3$ &emsp; (D) indeterminable

**CE 2021 Set 1, Q.18** (1 mark, numerical)  
Consider the limit: $\displaystyle\lim_{x\to1}\left(\frac{1}{\ln x}-\frac{1}{x-1}\right)$. The limit (correct up to one decimal place) is ______.

**CE 2021 Set 2, Q.1** (1 mark)  
The value of $\displaystyle\lim_{x \to \infty}\frac{x\ln(x)}{1+x^2}$ is

(A) $0$ &emsp; (B) $1.0$ &emsp; (C) $0.5$ &emsp; (D) $\infty$

**CE 2025 Set 1, Q.36** (2 marks)  
The value of $\displaystyle\lim_{x \to \infty}\left(x-\sqrt{x^2+x}\right)$ is equal to

(A) $-1$ &emsp; (B) $-0.5$ &emsp; (C) $-2$ &emsp; (D) $0$

### B. Limits inside other subjects

**CE 2024 Set 2, Q.47** (2 marks, numerical)  
The expression for computing the effective interest rate $(i_{eff})$ using continuous compounding for a nominal interest rate of 5% is $\ i_{eff} = \displaystyle\lim_{m\to\infty}\left(1+\frac{0.05}{m}\right)^m-1$. The effective interest rate (in percentage) is ______ (rounded off to 2 decimal places).


---

## CH

### A. Calculus limits

**CH 2008, Q.3** (1 mark)  
The limit of $\dfrac{\sin x}{x}$ as $x\to\infty$ is

(A) $-1$ &emsp; (B) $0$ &emsp; (C) $1$ &emsp; (D) $\infty$

**CH 2009, Q.21** (2 marks)  
The value of the limit $\displaystyle\lim_{x\to\pi/2}\frac{\cos x}{(x-\pi/2)^3}$ is

(A) $-\infty$ &emsp; (B) $0$ &emsp; (C) $1$ &emsp; (D) $\infty$

**CH 2010, Q.30** (2 marks)  
For a function $g(x)$, if $g(0)=0$ and $g'(0)=2$, then $\displaystyle\lim_{x\to0}\int_0^{g(x)}\frac{2t}{x}\thinspace dt$ is equal to

(A) $\infty$ &emsp; (B) $2$ &emsp; (C) $0$ &emsp; (D) $-\infty$

**CH 2018, Q.46** (2 marks, numerical)  
If $y = e^{-x^2}$, then the value of $\displaystyle\lim_{x\to\infty}\frac1x\frac{dy}{dx}$ is ______.

**CH 2019, Q.2** (1 mark)  
The value of the expression $\displaystyle\lim_{x\to\pi/2}\left|\frac{\tan x}{x}\right|$ is

(A) $\infty$ &emsp; (B) $0$ &emsp; (C) $1$ &emsp; (D) $-1$

**CH 2023, Q.11** (1 mark)  
Which one of the following is the CORRECT value of $y = \displaystyle\lim_{x\to0}\frac{2x}{e^x-1}$?

(A) $1$ &emsp; (B) $2$ &emsp; (C) $0$ &emsp; (D) $\infty$

**CH 2026, Q.22** (1 mark)  
Which one of the following is the value of $\displaystyle\lim_{x \to 0}\frac{e^x-x-1}{\cos x-1}$?

(A) $-1$ &emsp; (B) $0$ &emsp; (C) $1$ &emsp; (D) $\infty$


---

# Answer key

✓ = matches the **official GATE key** printed in the paper PDF. No tick = the repo has no official key for that paper; the answer was solved and checked separately.

| Question | Answer | Official |
|---|---|---|
| EE 2010, Q.26 | **(D)** a maximum |  |
| EE 2017 Set 1, Q.2 | **(D)** $2i$ | ✓ (D) |
| EE 2018, Q.33 | **(C)** $x_{1f} = x_{2f} < \infty$ | ✓ (C) |
| EE 2020, Q.2 | **(C)** $\frac{1}{2\pi}\int_{-\pi}^{\pi} \sin p\theta \cos q\theta\thinspace  d\theta = 0$ | ✓ (C) |
| EC 2007, Q.4 | **(A)** $0.5$ |  |
| EC 2010, Q.31 | **(D)** $4$ |  |
| EC 2014 Set 2, Q.4 | **(C)** $e$ | ✓ (C) |
| EC 2017 Set 2, Q.19 | **$5$** | ✓ (4.99 to 5.01) |
| EC 2017 Set 2, Q.34 | **$0.5$** | ✓ (0.45 to 0.55) |
| EC 2022, Q.33 | **$0$** |  |
| EC 2024, Q.13 | **(D)** $\lim_{t\to\infty} e(t)$ does not exist, $e(t)$ is oscillatory |  |
| IN 2007, Q.41 | **(D)** $-k \tau$ |  |
| IN 2008, Q.2 | **(C)** $1$ |  |
| IN 2016, Q.2 | **$0.5$** | ✓ (0.5 to 0.5) |
| IN 2021, Q.2 | **(C)** $2$ | ✓ (C) |
| IN 2021, Q.46 | **$1$** | ✓ (1 to 1) |
| IN 2023, Q.23 | **(A)** $0$ |  |
| IN 2024, Q.44 | **(A)** $\frac{K - 1}{K}$ |  |
| ME 2007, Q.27 | **(B)** $\frac{1}{6}$ |  |
| ME 2008, Q.3 | **(B)** $\frac{1}{12}$ |  |
| ME 2011, Q.13 | **(D)** $1$ |  |
| ME 2012, Q.14 | **(B)** $\frac{1}{2}$ | ✓ (B) |
| ME 2014 Set 1, Q.2 | **(A)** $0$ | ✓ (A) |
| ME 2014 Set 2, Q.2 | **(B)** $0.5$ | ✓ (B) |
| ME 2015 Set 1, Q.14 | **(C)** $\frac{1}{4}$ | ✓ (C) |
| ME 2015 Set 3, Q.26 | **$-\frac{1}{3}$** | ✓ (-0.35 to -0.30) |
| ME 2016 Set 3, Q.2 | **(C)** $\frac{4}{3}$ | ✓ (C) |
| ME 2016 Set 3, Q.28 | **(C)** $\frac{1}{2}$ | ✓ (C) |
| ME 2017 Set 1, Q.2 | **(D)** $-1$ | ✓ (D) |
| ME 2020 Set 1, Q.2 | **(C)** $\frac{c}{c + 1}$ | ✓ (C) |
| ME 2021 Set 1, Q.2 | **(C)** $\frac{1}{2}$ | ✓ (C) |
| ME 2022 Set 1, Q.11 | **(A)** $\alpha=-3\pi$, and $p=\pi$ |  |
| CE 2010, Q.1 | **(A)** $\frac{2}{3}$ |  |
| CE 2014 Set 1, Q.1 | **(C)** $1$ | ✓ (C) |
| CE 2014 Set 2, Q.26 | **(A)** $\ln x$ | ✓ (A) |
| CE 2015 Set 2, Q.14 | **(D)** $e^2$ | ✓ (D) |
| CE 2016 Set 2, Q.5 | **(D)** Limit does not exist | ✓ (D) |
| CE 2017 Set 1, Q.21 | **$-1$** | ✓ (-1.1 to -0.9) |
| CE 2019 Set 1, Q.1 | **(A)** $\lim_{x\to0}\left(\frac{\sin4x}{\sin2x}\right)=2$ and $\lim_{x\to0}\left(\frac{\tan x}{x}\right)=1$ | ✓ (A) |
| CE 2019 Set 2 (PDF header: Set No 3), Q.3 | **(D)** $2$ | ✓ (D) |
| CE 2020 Set 1, Q.2 | **(B)** $\frac{1}{4}$ | ✓ (B) |
| CE 2020 Set 2, Q.2 | **(C)** $3$ | ✓ (C) |
| CE 2021 Set 1, Q.18 | **$0.5$** | ✓ (0.5 to 0.5) |
| CE 2021 Set 2, Q.1 | **(A)** $0$ | ✓ (A) |
| CE 2024 Set 2, Q.47 | **5.13** |  |
| CE 2025 Set 1, Q.36 | **(B)** $-0.5$ |  |
| CH 2008, Q.3 | **(B)** $0$ |  |
| CH 2009, Q.21 | **(A)** $-\infty$ |  |
| CH 2010, Q.30 | **(C)** $0$ |  |
| CH 2018, Q.46 | **$0$** | ✓ (0 to 0) |
| CH 2019, Q.2 | **(A)** $\infty$ | ✓ (A) |
| CH 2023, Q.11 | **(B)** $2$ |  |
| CH 2026, Q.22 | **(A)** $-1$ |  |
