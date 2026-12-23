# GATE practice problems: Integration (100 questions)

Easy to hard. Answers with a one-line method are at the end: **try first, then check**.

**Full worked solutions to all 100 questions are at the very end of this file, under "Full solutions". Read a solution only after you have tried the question yourself.**

This set covers: techniques of integration, properties of definite integrals, improper integrals, Gamma and Beta, derivatives of integrals, limits of sums, area, arc length, volume, mean and RMS, and integrals inside EE subjects.

| Level | Questions | GATE PYQs | New |
|---|---|---|---|
| Level 1: Basic | 1-15 | 7 | 8 |
| Level 2: Easy to medium | 16-40 | 14 | 11 |
| Level 3: GATE level | 41-80 | 19 | 21 |
| Level 4: Mixed test | 81-100 | 10 | 10 |
| **Total** | 100 | **50** | **50** |

**About the past questions:** the 50 here were chosen from the 195 in `Integration_Questions.md`; the rest are there for extra practice. Most of them are solved in the guide, so do them without looking. None of the 50 new questions repeats the 25 in the guide.

**The most important habit:** before you write anything, say **which type it is, which method you will use, and roughly how big the answer should be.** Changing the integrand is only one of the steps. Each method below starts with the section of `GATE_Integration_Complete_Guide.md` to reread when you are stuck.

**How to use it**
1. Do about 10 a day, in order, with written working.
2. Wrong or stuck for 5 minutes? Mark it, read the method, and redo it the next day without looking.
3. Take Level 4 in one sitting. **17 out of 20 or more** means the topic is done. Repeat your wrong ones after 3 weeks.

MCQ = one correct option. MSQ = one or more correct. NAT = type a number.
Calculated answers were checked by computer, exactly and numerically. For theory questions the key counter-examples were tested.

---

## Level 1: Basic

15 questions. Aim: under 1 minute each, all correct.

**1.** *(EE 2017 Set 2, Q.23; 1 mark, NAT)* The mean square value of the given periodic waveform $f(t)$ is ______

*Figure: periodic waveform of period 4: $f(t)=4$ for $-0.3<t<0.7$, $f(t)=-2$ for $0.7<t<2.7$, $f(t)=0$ for $2.7<t<3.7$, then $4$ again for $3.7<t<4.7$ (and to the left: $-2$ on $-3.3<t<-1.3$, $0$ on $-1.3<t<-0.3$).*

**2.** The area under the line $y=2x+1$ from $x=0$ to $x=3$ is ______. *(New; 1 mark, NAT)*

**3.** $\displaystyle\int_{-1}^1(x^3+6x^2)\thinspace dx=$ ______. *(New; 1 mark, NAT)*

**4.** *(CE 2025 Set 2, Q.12; 1 mark, MCQ)* Integration of $\ln(x)$ with $x$ i.e., $\int\ln(x)\thinspace dx=$ ______.

- (A) $x\cdot\ln(x)-x$ + Constant
- (B) $x-\ln(x)$ + Constant
- (C) $x\cdot\ln(x)+x$ + Constant
- (D) $\ln(x)-x$ + Constant

**5.** $\displaystyle\int_0^{2\pi}\cos^2x\thinspace dx=$ ______ (two decimals). *(New; 1 mark, NAT)*

**6.** *(CH 2011, Q.28; 2 marks, MCQ)* The value of the improper integral $\displaystyle\int_{-\infty}^{\infty} \dfrac{dx}{(1+x^2)}$ is
- (A) $-2\pi$
- (B) $0$
- (C) $\pi$
- (D) $2\pi$

**7.** $\displaystyle\int_0^1e^{-2x}\thinspace dx$ equals *(New; 1 mark, MCQ)*

(A) $1-e^{-2}$ &emsp; (B) $\frac{1-e^{-2}}2$ &emsp; (C) $\frac{e^{-2}-1}2$ &emsp; (D) $2(1-e^{-2})$

**8.** *(IN 2020, GA Q.5; 1 mark, MCQ)* Define $[x]$ as the greatest integer less than or equal to $x$, for each $x\in(-\infty,\infty)$. If $y=[x]$, then area under $y$ for $x\in[1,4]$ is ______.
- (A) 1
- (B) 3
- (C) 4
- (D) 6

**9.** $\displaystyle\int\frac{dx}{x^2+25}$ equals (plus a constant) *(New; 1 mark, MCQ)*

(A) $\tan^{-1}\frac x5$ &emsp; (B) $\frac15\tan^{-1}\frac x5$ &emsp; (C) $\frac1{25}\tan^{-1}\frac x{25}$ &emsp; (D) $\ln(x^2+25)$

**10.** *(EE 2010, Q.1; 1 mark, MCQ)* The value of the quantity $P$, where $P=\int_0^1 xe^x\thinspace dx$, is equal to
- (A) $0$
- (B) $1$
- (C) $e$
- (D) $1/e$

**11.** $\displaystyle\int_2^6\frac{dx}x$ equals *(New; 1 mark, MCQ)*

(A) $\ln4$ &emsp; (B) $\ln3$ &emsp; (C) $\ln12$ &emsp; (D) $\frac13$

**12.** *(CE 2021 Set 2, Q.18; 1 mark, NAT)* The value (round off to one decimal place) of $\int_{-1}^{1}x\thinspace e^{\vert x\vert}\thinspace dx$ is ______

**13.** $\displaystyle\int_1^4\sqrt x\thinspace dx=$ ______ (two decimals). *(New; 1 mark, NAT)*

**14.** *(EE 2008, Q.4; 1 mark, MCQ)* $X$ is a uniformly distributed random variable that takes values between 0 and 1. The value of $E\lbrace X^3\rbrace $ will be
- (A) $0$
- (B) $1/8$
- (C) $1/4$
- (D) $1/2$

**15.** $\displaystyle\int\cos(3x+1)\thinspace dx$ equals (plus a constant) *(New; 1 mark, MCQ)*

(A) $3\sin(3x+1)$ &emsp; (B) $\sin(3x+1)$ &emsp; (C) $-\frac13\sin(3x+1)$ &emsp; (D) $\frac13\sin(3x+1)$


## Level 2: Easy to medium

25 questions. Aim: 1 to 2 minutes each.

**16.** *(EE 2014 Set 2, Q.19; 1 mark, NAT)* The saw-tooth voltage waveform shown in the figure is fed to a moving iron voltmeter. Its reading would be close to ______

*Figure: saw-tooth rising linearly from 0 V to 100 V in each 20 ms period (0 to 20 ms, 20 to 40 ms, ...), dropping instantly to 0 at the end of each period.*

**17.** $\displaystyle\int_0^1x^2(1-x)^2\thinspace dx=$ ______ (three decimals). *(New; 1 mark, NAT)*

**18.** *(CE 2017 Set 2, Q.27; 2 marks, MCQ)* Consider the following definite integral: $I=\int_0^1\dfrac{(\sin^{-1}x)^2}{\sqrt{1-x^2}}\thinspace dx$. The value of the integral is

- (A) $\dfrac{\pi^3}{24}$
- (B) $\dfrac{\pi^3}{12}$
- (C) $\dfrac{\pi^3}{48}$
- (D) $\dfrac{\pi^3}{64}$

**19.** $\displaystyle\int_0^1x(1+x^2)^3\thinspace dx=$ ______ (three decimals). *(New; 1 mark, NAT)*

**20.** *(IN 2026, Q.57; 2 marks, NAT)* Let $f(t)=\begin{cases}1, & t\in[0,2]\\ -t+3, & t\in[2,3]\\ 0, & \text{otherwise}\end{cases}$

Then $\displaystyle\int_{-\infty}^{\infty} f(\tau)\thinspace d\tau=$ ______. (rounded off to one decimal place)

**21.** $F(x)=\displaystyle\int_x^{2x}e^{t^2}\thinspace dt$. Then $F'(0)$ equals *(New; 2 marks, MCQ)*

(A) 0 &emsp; (B) 1 &emsp; (C) 2 &emsp; (D) $e$

**22.** *(EE 2014 Set 3, Q.4; 1 mark, NAT)* Lifetime of an electric bulb is a random variable with density $f(x)=kx^2$, where $x$ is measured in years. If the minimum and maximum lifetimes of bulb are 1 and 2 years respectively, then the value of $k$ is ______

**23.** *(CE 2014 Set 2, Q.5; 1 mark, MCQ)* If $\lbrace x\rbrace $ is a continuous, real valued random variable defined over the interval $(-\infty,+\infty)$ and its occurrence is defined by the density function given as: $f(x)=\dfrac{1}{\sqrt{2\pi}\thinspace b}\thinspace e^{-\frac{1}{2}\left(\frac{x-a}{b}\right)^2}$ where $a$ and $b$ are the statistical attributes of the random variable $\lbrace x\rbrace $. The value of the integral $\int_{-\infty}^{a}\dfrac{1}{\sqrt{2\pi}\thinspace b}\thinspace e^{-\frac{1}{2}\left(\frac{x-a}{b}\right)^2}dx$ is

- (A) $1$
- (B) $0.5$
- (C) $\pi$
- (D) $\dfrac{\pi}{2}$

**24.** $\displaystyle\int_0^4\lvert x-3\rvert\thinspace dx$ equals *(New; 1 mark, MCQ)*

(A) 4 &emsp; (B) 5 &emsp; (C) 4.5 &emsp; (D) −4

**25.** *(CE 2011, Q.28; 2 marks, MCQ)* What is the value of the definite integral, $\int_0^{a}\dfrac{\sqrt{x}}{\sqrt{x}+\sqrt{a-x}}\thinspace dx$ ?

- (A) $0$
- (B) $\dfrac{a}{2}$
- (C) $a$
- (D) $2a$

**26.** $\displaystyle\int_0^{\pi/2}\sin^4x\cos^2x\thinspace dx=$ ______ (three decimals). *(New; 2 marks, NAT)*

**27.** *(CE 2007, Q.25; 2 marks, MCQ)* Evaluate $\int_0^{\infty}\dfrac{\sin t}{t}\thinspace dt$

- (A) $\pi$
- (B) $\dfrac{\pi}{2}$
- (C) $\dfrac{\pi}{4}$
- (D) $\dfrac{\pi}{8}$

**28.** The area between $y=4-x^2$ and the $x$-axis is ______ (two decimals). *(New; 1 mark, NAT)*

**29.** *(EE 2011, Q.17; 1 mark, MCQ)* Given two continuous time signals $x(t)=e^{-t}$ and $y(t)=e^{-2t}$ which exist for $t>0$, the convolution $z(t)=x(t)*y(t)$ is
- (A) $e^{-t}-e^{-2t}$
- (B) $e^{-3t}$
- (C) $e^{+t}$
- (D) $e^{-t}+e^{-2t}$

**30.** $\displaystyle\int\frac{x+2}{x+1}\thinspace dx$ equals (plus a constant) *(New; 1 mark, MCQ)*

(A) $\ln\lvert x+1\rvert$ &emsp; (B) $x+2\ln\lvert x+1\rvert$ &emsp; (C) $x-\ln\lvert x+1\rvert$ &emsp; (D) $x+\ln\lvert x+1\rvert$

**31.** *(EE 2018, Q.18; 1 mark, NAT)* Let $f$ be a real-valued function of a real variable defined as $f(x)=x-[x]$, where $[x]$ denotes the largest integer less than or equal to $x$. The value of $\int_{0.25}^{1.25}f(x)\thinspace dx$ is ______ (up to 2 decimal places).

**32.** *(EE 2014 Set 3, Q.2; 1 mark, NAT)* A particle, starting from origin at $t=0$ s, is traveling along the x-axis with velocity $v=\dfrac{\pi}{2}\cos\left(\dfrac{\pi}{2}t\right)$ m/s. At $t=3$ s, the difference between the distance covered by the particle and the magnitude of displacement from the origin is ______

**33.** $\displaystyle\int x\cos2x\thinspace dx$ equals (plus a constant) *(New; 1 mark, MCQ)*

(A) $\frac x2\sin2x-\frac14\cos2x$ &emsp; (B) $x\sin2x+\cos2x$ &emsp; (C) $\frac x2\sin2x+\frac14\cos2x$ &emsp; (D) $\frac{x^2}2\sin2x$

**34.** *(EC 2016 Set 3, Q.4; 1 mark, NAT)* The integral $\int_{0}^{1} \dfrac{dx}{\sqrt{(1-x)}}$ is equal to ______

**35.** $\displaystyle\int_0^\infty x^2e^{-3x}\thinspace dx=$ ______ (three decimals). *(New; 1 mark, NAT)*

**36.** *(IN 2010, Q.21; 1 mark, MCQ)* The integral $\displaystyle\int_{-\infty}^{\infty} \delta(t-\pi/6)\thinspace 6\sin(t)\thinspace dt$ evaluates to
- (A) 6
- (B) 3
- (C) 1.5
- (D) 0

**37.** The mean value of $e^x$ over $[0,\ln4]$ is ______ (two decimals). *(New; 1 mark, NAT)*

**38.** *(EE 2022, Q.41; 2 marks, MCQ)* Let $f(x)=\int_0^x e^t(t-1)(t-2)\thinspace dt$. Then $f(x)$ decreases in the interval
- (A) $x\in(1,2)$
- (B) $x\in(2,3)$
- (C) $x\in(0,1)$
- (D) $x\in(0.5,1)$

**39.** $\displaystyle\int\frac{dx}{x^2-4x+13}$ equals (plus a constant) *(New; 1 mark, MCQ)*

(A) $\frac13\tan^{-1}\frac{x-2}3$ &emsp; (B) $\tan^{-1}\frac{x-2}3$ &emsp; (C) $\frac13\tan^{-1}\frac{x+2}3$ &emsp; (D) $\ln(x^2-4x+13)$

**40.** *(EC 2018, Q.24; 1 mark, NAT)* Taylor series expansion of $f(x) = \int_0^x e^{-\left(\frac{t^2}{2}\right)}\thinspace dt$ around $x = 0$ has the form $f(x) = a_0 + a_1 x + a_2 x^2 + \cdots$. The coefficient $a_2$ (correct to two decimal places) is equal to ______


## Level 3: GATE level

40 questions. Aim: 2 to 3 minutes each.

**41.** *(EE 2020, Q.2; 1 mark, MCQ)* Which of the following is true for all possible non-zero choices of integers $m, n$; $m\neq n$, or all possible non-zero choices of real numbers $p, q$; $p\neq q$, as applicable?
- (A) $\dfrac{1}{\pi}\int_0^{\pi}\sin m\theta\thinspace \sin n\theta\thinspace d\theta=0$
- (B) $\dfrac{1}{2\pi}\int_{-\pi/2}^{\pi/2}\sin p\theta\thinspace \sin q\theta\thinspace d\theta=0$
- (C) $\dfrac{1}{2\pi}\int_{-\pi}^{\pi}\sin p\theta\thinspace \cos q\theta\thinspace d\theta=0$
- (D) $\lim_{\alpha\to\infty}\dfrac{1}{2\alpha}\int_{-\alpha}^{\alpha}\sin p\theta\thinspace \sin q\theta\thinspace d\theta=0$

**42.** $x(t)=u(t)-u(t-2)$ and $h(t)=e^{-t}u(t)$. The value of $x(t)*h(t)$ at $t=1$ is *(New; 2 marks, MCQ)*

(A) $e^{-1}$ &emsp; (B) $1-e^{-1}$ &emsp; (C) $1-e^{-2}$ &emsp; (D) $1$

**43.** $\displaystyle\int_0^1\frac{dx}{1+\sqrt x}=$ ______ (three decimals). *(New; 2 marks, NAT)*

**44.** *(CH 2010, Q.30; 2 marks, MCQ)* For a function $g(x)$, if $g(0) = 0$ and $g'(0) = 2$, then $\lim\limits_{x \to 0} \displaystyle\int_0^{g(x)} \dfrac{2t}{x}\thinspace dt$ is equal to
- (A) $\infty$
- (B) $2$
- (C) $0$
- (D) $-\infty$

**45.** $\displaystyle\int_0^\infty e^{-x}\sin^2x\thinspace dx=$ ______. *(New; 2 marks, NAT)*

**46.** *(EE 2018, Q.39; 2 marks, MCQ)* The signal energy of the continuous-time signal $x(t)=[(t-1)u(t-1)]-[(t-2)u(t-2)]-[(t-3)u(t-3)]+[(t-4)u(t-4)]$ is
- (A) $11/3$
- (B) $7/3$
- (C) $1/3$
- (D) $5/3$

**47.** $f(x)=x$ on $(-\pi,\pi)$, repeated with period $2\pi$. In its Fourier series the coefficient of $\sin2x$ is ______. *(New; 2 marks, NAT)*

**48.** *(CE 2018 Set 1, Q.26; 2 marks, MCQ)* The value of the integral $\int_0^{\pi}x\cos^2x\thinspace dx$ is

- (A) $\dfrac{\pi^2}{8}$
- (B) $\dfrac{\pi^2}{4}$
- (C) $\dfrac{\pi^2}{2}$
- (D) $\pi^2$

**49.** $\displaystyle\int_0^\pi\sqrt{1-\sin^2x}\thinspace dx=$ ______. *(New; 2 marks, NAT)*

**50.** *(EE 2019, Q.28; 2 marks, MCQ)* A periodic function $f(t)$, with a period of $2\pi$, is represented as its Fourier series, $f(t)=a_0+\sum_{n=1}^{\infty}a_n\cos nt+\sum_{n=1}^{\infty}b_n\sin nt$. If $f(t)=A\sin t$ for $0\le t\le\pi$ and $f(t)=0$ for $\pi<t<2\pi$, the Fourier series coefficients $a_1$ and $b_1$ of $f(t)$ are
- (A) $a_1=\dfrac{A}{\pi};\ b_1=0$
- (B) $a_1=\dfrac{A}{2};\ b_1=0$
- (C) $a_1=0;\ b_1=\dfrac{A}{\pi}$
- (D) $a_1=0;\ b_1=\dfrac{A}{2}$

**51.** $\displaystyle\lim_{n\to\infty}\sum_{k=1}^{2n}\frac1{n+k}$ equals *(New; 2 marks, MCQ)*

(A) $0$ &emsp; (B) $\ln2$ &emsp; (C) $\ln3$ &emsp; (D) $\infty$

**52.** *(EC 2015 Set 2, Q.37; 2 marks, NAT)* The value of the integral $\int_{-\infty}^{\infty} 12\cos(2\pi t)\thinspace \dfrac{\sin(4\pi t)}{4\pi t}\thinspace dt$ is ______

**53.** $f(x)=\dfrac k{1+x^2}$ is a density on $[0,1]$ (0 elsewhere). $P\left(X<\frac1{\sqrt3}\right)=$ ______ (two decimals). *(New; 2 marks, NAT)*

**54.** *(CE 2023 Set 1, Q.11; 1 mark, MCQ)* For the integral $I=\int_{-1}^{1}\dfrac{1}{x^2}\thinspace dx$ which of the following statements is TRUE?

- (A) $I=0$
- (B) $I=2$
- (C) $I=-2$
- (D) The integral does not converge

**55.** $f$ is continuous and $\displaystyle\int_0^xf(t)\thinspace dt=x^2\sin(\pi x)$. Then $f(1)=$ ______ (two decimals). *(New; 2 marks, NAT)*

**56.** *(CE 2016 Set 1, Q.28; 2 marks, MCQ)* The area of the region bounded by the parabola $y=x^2+1$ and the straight line $x+y=3$ is

- (A) $\dfrac{59}{6}$
- (B) $\dfrac{9}{2}$
- (C) $\dfrac{10}{3}$
- (D) $\dfrac{7}{6}$

**57.** The energy of the signal $x(t)=e^{-3\lvert t\rvert}$ is *(New; 1 mark, MCQ)*

(A) $\frac16$ &emsp; (B) $\frac13$ &emsp; (C) $\frac23$ &emsp; (D) $3$

**58.** *(EE 2016 Set 2, Q.29; 2 marks, MCQ)* The value of the integral $2\int_{-\infty}^{\infty}\left(\dfrac{\sin 2\pi t}{\pi t}\right)dt$ is equal to
- (A) $0$
- (B) $0.5$
- (C) $1$
- (D) $2$

**59.** A periodic voltage is 10 V for 20% of the period, −5 V for the next 40%, and 0 for the rest. Its RMS value is ______ V (two decimals). *(New; 2 marks, NAT)*

**60.** *(EE 2023, Q.42; 2 marks, MSQ)* Consider the following equation in a 2-D real-space: $\vert x_1\vert^p+\vert x_2\vert^p=1$ for $p>0$. Which of the following statement(s) is/are true?
- (A) When $p=2$, the area enclosed by the curve is $\pi$.
- (B) When $p$ tends to $\infty$, the area enclosed by the curve tends to $4$.
- (C) When $p$ tends to $0$, the area enclosed by the curve is $1$.
- (D) When $p=1$, the area enclosed by the curve is $2$.

**61.** $\displaystyle\int_0^5(t^2+1)\thinspace\delta(2t-4)\thinspace dt=$ ______. *(New; 1 mark, NAT)*

**62.** $[x]$ is the greatest integer not above $x$. $\displaystyle\int_0^3x\thinspace[x]\thinspace dx=$ ______. *(New; 2 marks, NAT)*

**63.** *(CE 2013, Q.28; 2 marks, MCQ)* The solution for $\int_0^{\pi/6}\cos^4 3\theta\thinspace \sin^3 6\theta\thinspace d\theta$ is:

- (A) $0$
- (B) $\dfrac{1}{15}$
- (C) $1$
- (D) $\dfrac{8}{3}$

**64.** The length of $y=\ln(\sec x)$ from $x=0$ to $x=\frac\pi4$ is *(New; 2 marks, MCQ)*

(A) $\ln\sqrt2$ &emsp; (B) $\ln(1+\sqrt2)$ &emsp; (C) $1$ &emsp; (D) $\sqrt2-1$

**65.** *(CE 2019 Set 2, Q.27; 2 marks, MCQ)* Consider the hemi-spherical tank of radius 13 m as shown in the figure (not drawn to scale). What is the volume of water (in m³) when the depth of water at the centre of the tank is 6 m?

*Figure: a hemispherical bowl (open at the top, flat rim uppermost) of radius 13 m, partly filled with water; the water depth measured at the centre, from the lowest point of the bowl up to the water surface, is 6 m.*

- (A) $78\pi$
- (B) $156\pi$
- (C) $396\pi$
- (D) $468\pi$

**66.** The area enclosed by $y^2=x$ and $y=x-2$ is ______. *(New; 2 marks, NAT)*

**67.** *(EE 2016 Set 2, Q.33; 2 marks, MCQ)* Let the probability density function of a random variable, $X$, be given as $f_X(x)=\dfrac32e^{-3x}u(x)+ae^{4x}u(-x)$, where $u(x)$ is the unit step function. Then the value of $a$ and $\text{Prob}\lbrace X\le0\rbrace $, respectively, are
- (A) $2,\ \dfrac12$
- (B) $4,\ \dfrac12$
- (C) $2,\ \dfrac14$
- (D) $4,\ \dfrac14$

**68.** $\displaystyle\int_0^1\tan^{-1}x\thinspace dx=$ ______ (three decimals). *(New; 2 marks, NAT)*

**69.** *(EE 2021, Q.48; 2 marks, NAT)* The waveform shown in solid line is obtained by clipping a full-wave rectified sinusoid (shown dashed). The ratio of the RMS value of the full-wave rectified waveform to the RMS value of the clipped waveform is ______ (Round off to 2 decimal places.)

*Figure: full-wave rectified sinusoid of peak $V_m$ (dashed) against $\omega t$; the solid waveform follows it but is clipped flat at $0.707V_m$ between $\pi/4$ and $3\pi/4$ in every half-cycle (half-cycles end at $\pi$, $2\pi$, ...).*

**70.** $\displaystyle\int e^x\left(\frac1x-\frac1{x^2}\right)dx$ equals (plus a constant) *(New; 2 marks, MCQ)*

(A) $\frac{e^x}{x^2}$ &emsp; (B) $e^x\ln x$ &emsp; (C) $\frac{e^x}x$ &emsp; (D) $-\frac{e^x}x$

**71.** *(IN 2025, Q.38; 2 marks, MCQ)* The value of the integral $\displaystyle\int_{-\pi}^{\pi}\left(\cos^{6}x+\cos^{4}x\right)dx$ is
- (A) $\dfrac{\pi}{2}$
- (B) $\dfrac{5\pi}{8}$
- (C) $\dfrac{11\pi}{8}$
- (D) $\dfrac{9\pi}{8}$

**72.** $\displaystyle\int_2^5\frac{\sqrt x}{\sqrt x+\sqrt{7-x}}\thinspace dx$ equals *(New; 2 marks, MCQ)*

(A) $\frac12$ &emsp; (B) $\frac32$ &emsp; (C) $3$ &emsp; (D) $\frac72$

**73.** *(EC 2014 Set 4, Q.3; 1 mark, NAT)* Let $X$ be a zero mean unit variance Gaussian random variable. $E[\vert X\vert]$ is equal to ______

**74.** $f(x)=\displaystyle\int_0^x(t^2-4t+3)\thinspace dt$. The local maximum value of $f$ is ______ (two decimals). *(New; 2 marks, NAT)*

**75.** *(EE 2015 Set 1, Q.11; 1 mark, NAT)* A random variable $X$ has probability density function $f(x)$ as given below: $f(x)=a+bx$ for $0<x<1$, and $f(x)=0$ otherwise. If the expected value $E[X]=2/3$, then $\Pr[X<0.5]$ is ______

**76.** The region bounded by $y=x^2$, the $x$-axis and $x=1$ is revolved about the **$y$-axis**. The volume is ______ (two decimals). *(New; 2 marks, NAT)*

**77.** *(EC 2015 Set 3, Q.60; 2 marks, NAT)* The variance of the random variable $X$ with probability density function $f(x) = \dfrac{1}{2}\vert x\vert e^{-\vert x\vert}$ is ______

**78.** Which integrals converge? *(New; 2 marks, MSQ)*

(A) $\int_0^1\ln x\thinspace dx$ &emsp; (B) $\int_0^1\frac{dx}{\sqrt{1-x^2}}$ &emsp; (C) $\int_0^\infty\frac{x}{1+x^2}\thinspace dx$ &emsp; (D) $\int_1^\infty\frac{\sin^2x}{x^2}\thinspace dx$

**79.** *(EC 2024, Q.36; 2 marks, MCQ)* Consider the Earth to be a perfect sphere of radius $R$. Then the surface area of the region, enclosed by the 60°N latitude circle, that contains the north pole in its interior is ________.
- (A) $(2-\sqrt{3})\pi R^2$
- (B) $\dfrac{(\sqrt{2}-1)\pi R^2}{2}$
- (C) $\dfrac{2\pi R^2}{3}$
- (D) $\dfrac{(2+\sqrt{3})\pi R^2}{8\sqrt{2}}$

**80.** $\displaystyle\int_{-\pi/2}^{\pi/2}(x^3+x\cos x+\sin^5x+1)\thinspace dx$ equals *(New; 2 marks, MCQ)*

(A) $0$ &emsp; (B) $2$ &emsp; (C) $\pi$ &emsp; (D) $2\pi$


## Level 4: Mixed test

20 questions. 20 questions, 45 minutes, one sitting.

**81.** *(CE 2026 Set 1, Q.36; 2 marks, MCQ)* Let $f(x)$ be a continuous function defined in $[0,2]\to\mathbb{R}$ and satisfying the equation $\int_0^2 f(x)\thinspace [x-f(x)]\thinspace dx=\dfrac{2}{3}$. The value of $f(1)$ is

- (A) $1$
- (B) $2$
- (C) $\dfrac{1}{2}$
- (D) $0$

**82.** $\displaystyle\int_0^{10\pi}\lvert\cos x\rvert\thinspace dx=$ ______. *(New; 1 mark, NAT)*

**83.** *(EE 2026, Q.65; 2 marks, NAT)* The integral $\dfrac{1}{\pi}\int_0^{\infty}\dfrac{x^{2026}}{(1+x^{2026})(1+x^2)}\thinspace dx$ evaluates to ______ (Round off to two decimal places)

**84.** $\displaystyle\int_0^2\frac{dx}{(x-1)^2}$ *(New; 1 mark, MCQ)*

(A) equals −2 &emsp; (B) equals 0 &emsp; (C) equals 2 &emsp; (D) does not converge

**85.** *(EC 2025, Q.51; 2 marks, MSQ)* Consider a non-negative function $f(x)$ which is continuous and bounded over the interval $[2, 8]$. Let $M$ and $m$ denote, respectively, the maximum and the minimum values of $f(x)$ over the interval. Among the combinations of $\alpha$ and $\beta$ given below, choose the one(s) for which the inequality $\beta \le \int_{2}^{8} f(x)\thinspace dx \le \alpha$ is guaranteed to hold.
- (A) $\beta = 5m,\ \alpha = 7M$
- (B) $\beta = 6m,\ \alpha = 5M$
- (C) $\beta = 7m,\ \alpha = 6M$
- (D) $\beta = 7m,\ \alpha = 5M$

**86.** $f$ is even and $g$ is odd, both continuous on $[-a,a]$. Which are always true? *(New; 2 marks, MSQ)*

(A) $\int_{-a}^afg\thinspace dx=0$ &emsp; (B) $\int_{-a}^ag^2dx=2\int_0^ag^2dx$ &emsp; (C) $\int_{-a}^afg^2dx=0$ &emsp; (D) $\int_{-a}^a(f+g)\thinspace dx=2\int_0^af\thinspace dx$

**87.** *(EE 2025, Q.30; 1 mark, NAT)* A continuous time periodic signal $x(t)$ is $x(t)=1+2\cos2\pi t+2\cos4\pi t+2\cos6\pi t$. If $T$ is the period of $x(t)$, then $\dfrac1T\int_0^T\vert x(t)\vert^2dt=$ ______ (round off to the nearest integer).

**88.** A current $i(t)=2t$ A flows into an uncharged 0.5 F capacitor from $t=0$. The voltage at $t=3$ s is ______ V. *(New; 1 mark, NAT)*

**89.** *(IN 2024, Q.31; 1 mark, NAT)* The current $i(t)$ drawn by a circuit is given as
$i(t)=4+30\cos(t)-20\sin(t)+15\cos(3t)-10\sin(3t)$ A
The root-mean-square value of $i(t)$ is ______ A (rounded off to one decimal place).

**90.** $\displaystyle\int_1^\infty\frac{dx}{x(x+1)}=$ ______ (three decimals). *(New; 2 marks, NAT)*

**91.** *(EE 2023, Q.31; 1 mark, NAT)* For the signals $x(t)$ and $y(t)$ shown in the figure, $z(t)=x(t)*y(t)$ is maximum at $t=T_1$. Then $T_1$ in seconds is ______ (Round off to the nearest integer)

*Figure: $x(t)$ is a rectangle of height 1 from $t=-1$ to $t=1$. $y(t)$ is a straight line from $-2$ at $t=1$ to $+2$ at $t=5$ (crossing zero at $t=3$), and zero outside $1\le t\le5$.*

**92.** The region between $y=x$ and $y=x^2$ is revolved about the $x$-axis. The volume is ______ (two decimals). *(New; 2 marks, NAT)*

**93.** *(CE 2016 Set 2, Q.29; 2 marks, NAT)* The area between the parabola $x^2=8y$ and the straight line $y=8$ is ______

**94.** The RMS value of $2\sin t+2\cos t$ over one period is ______. *(New; 1 mark, NAT)*

**95.** *(EE 2024, Q.33; 1 mark, NAT)* Let $X(\omega)$ be the Fourier transform of the signal $x(t)=e^{-t^4}\cos t$, $-\infty<t<\infty$. The value of the derivative of $X(\omega)$ at $\omega=0$ is ______ (rounded off to 1 decimal place).

**96.** $\displaystyle\int_0^{\pi/2}\frac{dx}{1+\tan^3x}$ equals *(New; 2 marks, MCQ)*

(A) $\frac\pi2$ &emsp; (B) $\frac\pi3$ &emsp; (C) $\frac\pi4$ &emsp; (D) $\frac\pi6$

**97.** *(CH 2024, Q.47; 2 marks, MCQ)* Let $r$ and $\theta$ be the polar coordinates defined by $x = r\cos\theta$ and $y = r\sin\theta$. The area of the cardioid $r = a(1-\cos\theta)$, $0 \le \theta \le 2\pi$, is

*Figure: cardioid with its cusp at the origin, opening to the left, crossing the $y$-axis at $a$ and $-a$; a tick at $-a$ is marked on the negative $x$-axis.*
- (A) $\dfrac{3\pi a^2}{2}$
- (B) $\dfrac{2\pi a^2}{3}$
- (C) $3\pi a^2$
- (D) $2\pi a^2$

**98.** $\displaystyle\int_0^1x^3e^{x^2}\thinspace dx=$ ______. *(New; 2 marks, NAT)*

**99.** *(EE 2026, Q.36; 2 marks, MCQ)* A time-limited waveform $g(x)$ is specified as follows: $g(x)=-k$ for $-\pi<x\le0$; $g(x)=+k$ for $0<x\le\pi$; $g(x)=0$ otherwise. A new waveform $f(x)$ is constructed from $g(x)$ as follows: $f(x)=\sum_{m=-\infty}^{\infty}g(x+2\pi m)$. If the sum of the third harmonic sine and cosine Fourier coefficients of $f(x)$ is $\dfrac{2}{3\pi}$, then the value of $k$ is
- (A) $1$
- (B) $\dfrac12$
- (C) $\dfrac13$
- (D) $\dfrac14$

**100.** $\displaystyle\int_{-\infty}^\infty e^{-(x^2+2x)}\thinspace dx$ equals *(New; 2 marks, MCQ)*

(A) $\sqrt\pi$ &emsp; (B) $\frac{\sqrt\pi}e$ &emsp; (C) $e\sqrt\pi$ &emsp; (D) $\frac{e\sqrt\pi}2$

---

# Quick answer key

| | | | | |
|---|---|---|---|---|
| 1: **6** | 2: **12** | 3: **4** | 4: **A** | 5: **3.14** |
| 6: **C** | 7: **B** | 8: **D** | 9: **B** | 10: **B** |
| 11: **B** | 12: **0.0** | 13: **4.67** | 14: **C** | 15: **D** |
| 16: **57.7** | 17: **0.033** | 18: **A** | 19: **1.875** | 20: **2.5** |
| 21: **B** | 22: **$3/7\approx0.43$** | 23: **B** | 24: **B** | 25: **B** |
| 26: **0.098** | 27: **B** | 28: **10.67** | 29: **A** | 30: **D** |
| 31: **0.5** | 32: **2** | 33: **C** | 34: **2** | 35: **0.074** |
| 36: **B** | 37: **2.16** | 38: **A** | 39: **A** | 40: **0** |
| 41: **C** | 42: **B** | 43: **0.614** | 44: **C** | 45: **0.4** |
| 46: **D** | 47: **−1** | 48: **B** | 49: **2** | 50: **D** |
| 51: **C** | 52: **3** | 53: **0.67** | 54: **D** | 55: **−3.14** |
| 56: **B** | 57: **B** | 58: **D** | 59: **5.48** | 60: **A, B, D** |
| 61: **2.5** | 62: **6.5** | 63: **B** | 64: **B** | 65: **C** |
| 66: **4.5** | 67: **A** | 68: **0.439** | 69: **1.21** | 70: **C** |
| 71: **C** | 72: **B** | 73: **0.798** | 74: **1.33** | 75: **0.25** |
| 76: **1.57** | 77: **6** | 78: **A, B, D** | 79: **A** | 80: **C** |
| 81: **C** | 82: **20** | 83: **0.25** | 84: **D** | 85: **A** |
| 86: **A, B, D** | 87: **7** | 88: **18** | 89: **28.8** | 90: **0.693** |
| 91: **4** | 92: **0.42** | 93: **$256/3\approx 85.33$** | 94: **2** | 95: **0** |
| 96: **C** | 97: **A** | 98: **0.5** | 99: **B** | 100: **C** |

# Answers and methods

The number in bold is the section of the guide. ✓ = agrees with the official key printed in the paper.

## Level 1: Basic

| Q | Answer | Method | Source |
|---|---|---|---|
| 1 | **6** | **7.1.** Over one period of 4: $\frac{4^2(1)+(-2)^2(2)+0}{4}$. Trap: taking the square root (rms 2.45) when mean square is asked. | EE 2017 Set 2, Q.23 ✓ |
| 2 | **12** | **5.7.** a trapezium: $\frac{1+7}2\times3$. No integration needed. | New |
| 3 | **4** | **5.5.** $x^3$ is odd: 0. $6x^2$ is even: $2\int_0^16x^2dx=4$. | New |
| 4 | **(A)** $x\ln x-x+C$ | **5.2.** Take $u=\ln x$, $dv=dx$: $x\ln x-\int x\cdot\frac1x dx$. Check by differentiating. Trap (C) has $+x$. | CE 2025 Set 2, Q.12 |
| 5 | **3.14** | **5.4.** average $\frac12$ × width $2\pi$. | New |
| 6 | **(C)** $\pi$ | **5.9.** $\left[\tan^{-1}x\right]_{-\infty}^{\infty}=\dfrac{\pi}{2}-\left(-\dfrac{\pi}{2}\right)$; even integrand, so (B) 0 is the odd-function trap. | CH 2011, Q.28 |
| 7 | **(B)** $\frac{1-e^{-2}}2$ | **2.1.** $\left[-\frac12e^{-2x}\right]_0^1$. **Trap:** (C) is negative, impossible for a positive integrand. | New |
| 8 | **(D)** 6 | **5.7.** Split at the integers: $[x]=1,2,3$ on $[1,2),[2,3),[3,4)$, area $1+2+3=6$. Trap (B) 3 counts only steps, trap (C) 4 uses the end value. | IN 2020, GA Q.5 ✓ |
| 9 | **(B)** $\frac15\tan^{-1}\frac x5$ | **5.3.** standard form with $a=5$. **Trap:** (A) forgets the $\frac1a$. | New |
| 10 | **(B)** 1 | **5.2.** $\int xe^x=(x-1)e^x$, so $[(x-1)e^x]_0^1=0-(-1)=1$. Trap (C) $e$: forgetting the lower limit. | EE 2010, Q.1 |
| 11 | **(B)** $\ln3$ | **6.6.** $\ln6-\ln2=\ln\frac62$. **Trap:** (A) subtracts inside the $\ln$. | New |
| 12 | **0.0** | **5.5.** $x$ is odd and $e^{\vert x\vert}$ is even, so the integrand is odd on $[-1,1]$: integral is 0. Trap: computing $2\int_0^1xe^xdx=2$. | CE 2021 Set 2, Q.18 ✓ |
| 13 | **4.67** | **2.1.** $\frac23\big[x^{3/2}\big]_1^4=\frac23(8-1)$. | New |
| 14 | **(C)** $1/4$ | **7.5.** $E\lbrace X^3\rbrace =\int_0^1x^3\thinspace dx=\frac14$. Trap (B) $1/8$: cubing the mean $\frac12$. | EE 2008, Q.4 |
| 15 | **(D)** $\frac13\sin(3x+1)$ | **2.1.** linear rule, divide by 3. **Trap:** (A) multiplies, which is differentiation. | New |

## Level 2: Easy to medium

| Q | Answer | Method | Source |
|---|---|---|---|
| 16 | **57.7** V | **7.1.** Moving iron reads rms: $\sqrt{\int_0^1(100\tau)^2d\tau}=100/\sqrt3$. Trap: 50 V is the average (PMMC reading). | EE 2014 Set 2, Q.19 ✓ |
| 17 | **0.033** | **2.4.** Beta, $\frac{2!\thinspace2!}{5!}=\frac1{30}$. | New |
| 18 | **(A)** $\pi^3/24$ | **5.1.** Put $u=\sin^{-1}x$, $du=dx/\sqrt{1-x^2}$: $\int_0^{\pi/2}u^2du=\frac{(\pi/2)^3}{3}$. Trap (B) $\pi^3/12$ from cubing wrongly. | CE 2017 Set 2, Q.27 ✓ |
| 19 | **1.875** | **5.1.** $u=1+x^2$, limits 1 to 2: $\frac12\int_1^2u^3du=\frac{15}8$. **Trap:** old limits. | New |
| 20 | **2.5** | **5.7.** Area = rectangle $2\times1$ plus triangle $\frac12\cdot1\cdot1$. | IN 2026, Q.57 |
| 21 | **(B)** 1 | **5.11.** $2e^{4x^2}-e^{x^2}$ at 0: $2-1$. **Trap:** (C) forgets the bottom limit; (A) forgets the 2. | New |
| 22 | **$3/7\approx0.43$** | **7.5.** $\int_1^2kx^2dx=\frac{7k}{3}=1$. | EE 2014 Set 3, Q.4 ✓ |
| 23 | **(B)** 0.5 | **5.9.** The integrand is the normal density with mean $a$; it is symmetric about $x=a$ and total area is 1, so area up to $a$ is half. Trap (A) 1 is the whole area. | CE 2014 Set 2, Q.5 ✓ |
| 24 | **(B)** 5 | **5.7.** two triangles: $\frac12\cdot3\cdot3+\frac12\cdot1\cdot1$. **Trap:** (D) ignores the modulus. | New |
| 25 | **(B)** $a/2$ | **5.6.** Replace $x\to a-x$ and add: $2I=\int_0^a 1\thinspace dx=a$. Trap (C) $a$ forgets to halve. | CE 2011, Q.28 |
| 26 | **0.098** | **5.4.** Wallis, both even: $\frac{(3\cdot1)(1)}{6\cdot4\cdot2}\cdot\frac\pi2=\frac\pi{32}$. | New |
| 27 | **(B)** $\pi/2$ | **5.9.** Standard Dirichlet integral $\int_0^\infty \frac{\sin t}{t}dt=\frac{\pi}{2}$ (recall, or Laplace: $\int_0^\infty\frac{ds}{1+s^2}$). Trap (A) $\pi$ is the value over $(-\infty,\infty)$. | CE 2007, Q.25 |
| 28 | **10.67** | **5.13.** crossings $\pm2$. $\frac23$ of the box $4\times4$ $=\frac{32}3$. | New |
| 29 | **(A)** $e^{-t}-e^{-2t}$ | **7.4.** $z(t)=\int_0^te^{-\tau}e^{-2(t-\tau)}d\tau=e^{-2t}(e^{t}-1)$. Trap (B): multiplying the signals instead of convolving. | EE 2011, Q.17 |
| 30 | **(D)** $x+\ln\lvert x+1\rvert$ | **5.3, Move 2.** $\frac{(x+1)+1}{x+1}=1+\frac1{x+1}$. | New |
| 31 | **0.5** | **5.7.** Split at $x=1$: $\int_{0.25}^{1}x\thinspace dx+\int_{1}^{1.25}(x-1)dx$. Quicker: $x-[x]$ has period 1, so any interval of length 1 gives $\int_0^1x\thinspace dx=\frac12$. | EE 2018, Q.18 ✓ |
| 32 | **2** | **5.7.** Distance is $\int_0^3\vert v\vert dt=1+2=3$ (velocity changes sign at $t=1$); displacement is $\sin(3\pi/2)=-1$, magnitude 1. Difference $=2$. | EE 2014 Set 3, Q.2 ✓ |
| 33 | **(C)** $\frac x2\sin2x+\frac14\cos2x$ | **5.2.** $u=x$, $v=\frac12\sin2x$: $\frac x2\sin2x-\frac12\int\sin2x$. **Trap:** (A) loses one minus sign. | New |
| 34 | **2** | **5.9.** Put $u=1-x$: $\int_0^1u^{-1/2}du=2$. The integrand blows up at $x=1$ but the power $\frac12<1$, so it converges. | EC 2016 Set 3, Q.4 ✓ |
| 35 | **0.074** | **5.9.** $\frac{2!}{3^3}=\frac2{27}$. **Trap:** using $3^2$ gives 0.222. | New |
| 36 | **(B)** 3 | **7.6.** The delta picks the integrand at $t=\pi/6$: $6\sin(\pi/6)=3$. Trap (A) 6 forgets the sine value. | IN 2010, Q.21 |
| 37 | **2.16** | **5.16.** $\frac{4-1}{\ln4}$. **Trap:** 3 is the integral, not the mean. | New |
| 38 | **(A)** $x\in(1,2)$ | **5.11.** $f'(x)=e^x(x-1)(x-2)$ by the fundamental theorem; it is negative only between the roots 1 and 2. No integration needed. | EE 2022, Q.41 |
| 39 | **(A)** $\frac13\tan^{-1}\frac{x-2}3$ | **5.3.** $16-52<0$, no real factors. Complete the square: $(x-2)^2+3^2$. | New |
| 40 | **0** | **5.11.** $f'(x)=e^{-x^2/2}$, $f''(x)=-xe^{-x^2/2}$, so $a_2=f''(0)/2=0$ (the integral of an even function is odd, so no even powers). Trap: 0.5 from using $f'(0)/2$. | EC 2018, Q.24 ✓ |

## Level 3: GATE level

| Q | Answer | Method | Source |
|---|---|---|---|
| 41 | **(C)** | **5.5.** $\sin p\theta\cos q\theta$ is odd, so its integral over $(-\pi,\pi)$ is 0 for every $p,q$. Traps (A),(D): they fail when $m=-n$ or $p=-q$ (value $-\frac12$); (B) fails for general real $p,q$. | EE 2020, Q.2 ✓ |
| 42 | **(B)** $1-e^{-1}$ | **7.4.** at $t=1$ the pulse has not ended, so it acts as a step: $\int_0^1e^{-\tau}d\tau$. | New |
| 43 | **0.614** | **5.1.** $x=u^2$, $dx=2u\thinspace du$: $\int_0^1\frac{2u}{1+u}du=2\int_0^1\left(1-\frac1{1+u}\right)du=2-2\ln2$. | New |
| 44 | **(C)** $0$ | **5.11.** $x$ is a constant inside the integral, so it equals $\dfrac{g(x)^2}{x}$; then $\dfrac{g(x)}{x}\to g'(0)=2$ and $g(x)\to 0$, product $\to 0$. Trap (B) 2: stopping at $g(x)/x$. | CH 2010, Q.30 |
| 45 | **0.4** | **5.9, Move 5.** $\frac12\int_0^\infty e^{-x}(1-\cos2x)dx=\frac12\left(1-\frac1{1+4}\right)$. | New |
| 46 | **(D)** $5/3$ | **7.2.** The signal is a trapezoid: ramp up on (1,2), flat 1 on (2,3), ramp down on (3,4): $\frac13+1+\frac13$. Trap (C)/(B): missing a piece. | EE 2018, Q.39 ✓ |
| 47 | **−1** | **7.3.** odd, so $b_2=\frac2\pi\int_0^\pi x\sin2x\thinspace dx=\frac2\pi\left(-\frac\pi2\right)$. | New |
| 48 | **(B)** $\pi^2/4$ | **5.6.** $x\to\pi-x$ leaves $\cos^2x$ unchanged: $2I=\pi\int_0^\pi\cos^2x\thinspace dx=\pi\cdot\frac{\pi}{2}$. Trap (C) $\pi^2/2$ forgets to halve. | CE 2018 Set 1, Q.26 ✓ |
| 49 | **2** | **5.7, Move 5.** the root is $\lvert\cos x\rvert$. Cut at $\frac\pi2$: $1+1$. **Trap:** writing $\cos x$ gives 0. | New |
| 50 | **(D)** $a_1=0;\ b_1=A/2$ | **7.3.** $b_1=\frac1\pi\int_0^\pi A\sin^2t\thinspace dt=\frac A2$; $a_1=\frac1\pi\int_0^\pi A\sin t\cos t\thinspace dt=0$. Trap (C) $A/\pi$ is $a_0$, the average. | EE 2019, Q.28 ✓ |
| 51 | **(C)** $\ln3$ | **5.12.** the sum runs to $2n$, so the top limit is 2: $\int_0^2\frac{dx}{1+x}$. **Trap:** (B) uses the limit 1. | New |
| 52 | **3** | **5.9.** Product to sum: $\sin4\pi t\cos2\pi t=\frac12(\sin6\pi t+\sin2\pi t)$, then each $\int_{-\infty}^{\infty}\frac{\sin at}{t}dt=\pi$. Gives $\frac{12}{4\pi}\cdot\frac12\cdot2\pi$. | EC 2015 Set 2, Q.37 ✓ |
| 53 | **0.67** | **7.5.** a ratio of areas, $k$ is not needed: $\frac{\tan^{-1}(1/\sqrt3)}{\tan^{-1}1}=\frac{\pi/6}{\pi/4}$. | New |
| 54 | **(D)** does not converge | **5.10.** $1/x^2$ blows up at $x=0$ inside the interval; $\int_\epsilon^1 x^{-2}dx=\frac1\epsilon-1\to\infty$. Trap (C) $-2$ comes from applying $[-1/x]_{-1}^{1}$ blindly, an impossible negative value for a positive integrand. | CE 2023 Set 1, Q.11 |
| 55 | **−3.14** | **5.11.** differentiate both sides: $f(x)=2x\sin\pi x+\pi x^2\cos\pi x$. At 1: $0-\pi$. | New |
| 56 | **(B)** $9/2$ | **5.13.** Intersections from $x^2+x-2=0$: $x=-2,1$; area $=\int_{-2}^{1}(2-x-x^2)dx=\frac{(1-(-2))^3}{6}$. Trap (D) 7/6 uses only $0$ to $1$. | CE 2016 Set 1, Q.28 ✓ |
| 57 | **(B)** $\frac13$ | **7.2.** $2\int_0^\infty e^{-6t}dt=\frac26$. **Trap:** (A) counts one side; (C) forgets to square. | New |
| 58 | **(D)** 2 | **5.9.** Dirichlet integral: $\int_{-\infty}^{\infty}\frac{\sin at}{\pi t}dt=1$ for any $a>0$, so the answer is $2\times1$. Trap (C): forgetting the outside factor 2; trap: thinking the $2\pi$ inside changes the value. | EE 2016 Set 2, Q.29 ✓ |
| 59 | **5.48** | **7.1.** mean square $=100(0.2)+25(0.4)=30$. **Trap:** the average is 0; the RMS is not. | New |
| 60 | **(A), (B), (D)** | **5.13.** Area $=4\int_0^1(1-x^p)^{1/p}dx=\dfrac{4\thinspace \Gamma(1+1/p)^2}{\Gamma(1+2/p)}$: circle ($\pi$) at $p=2$, diamond (2) at $p=1$, square (4) as $p\to\infty$. Trap (C): as $p\to0$ the curve collapses onto the axes, area $\to0$, not 1. | EE 2023, Q.42 |
| 61 | **2.5** | **7.6.** $\delta(2t-4)=\frac12\delta(t-2)$, and 2 is inside the limits: $\frac12(4+1)$. **Trap:** 5 forgets the $\frac12$. | New |
| 62 | **6.5** | **5.7.** $0+1\cdot\int_1^2x\thinspace dx+2\int_2^3x\thinspace dx=1.5+5$. | New |
| 63 | **(B)** $1/15$ | **5.4.** Write $\sin 6\theta=2\sin3\theta\cos3\theta$, giving $8\cos^7 3\theta\sin^3 3\theta$; put $u=\cos3\theta$: $\frac{8}{3}\int_0^1 u^7(1-u^2)du=\frac83\cdot\frac1{40}$. Trap (D) $8/3$ is only the front constant. | CE 2013, Q.28 |
| 64 | **(B)** $\ln(1+\sqrt2)$ | **5.14.** $y'=\tan x$ and $1+\tan^2=\sec^2$. $\int_0^{\pi/4}\sec x\thinspace dx$. **Trap:** (A) is the height reached, not the length. | New |
| 65 | **(C)** $396\pi$ | **5.15.** Slice into discs at height $y$ from the bottom: radius$^2=13^2-(13-y)^2=26y-y^2$; $V=\pi\int_0^6(26y-y^2)dy=\pi(468-72)$. Trap (D) $468\pi$ drops the $-y^2$ term. PDF prints this set as "Set No 3". | CE 2019 Set 2, Q.27 ✓ |
| 66 | **4.5** | **5.13.** horizontal strips. Crossings $y=-1,2$: $\int_{-1}^2(y+2-y^2)dy=\frac{3^3}6$. Vertical strips would need two pieces. | New |
| 67 | **(A)** $2,\ \frac12$ | **7.5.** $\int_0^\infty\frac32e^{-3x}dx=\frac12$, so $\int_{-\infty}^0ae^{4x}dx=\frac a4=\frac12$, $a=2$, and that left half is $P\lbrace X\le0\rbrace $. | EE 2016 Set 2, Q.33 ✓ |
| 68 | **0.439** | **5.2, Move 9 (hidden 1).** $\big[x\tan^{-1}x\big]_0^1-\int_0^1\frac{x}{1+x^2}dx=\frac\pi4-\frac12\ln2$. | New |
| 69 | **1.21** | **7.1.** Mean squares over a half-cycle: full $=\frac12V_m^2$; clipped $=V_m^2\left(\frac12-\frac{1}{2\pi}\right)$. Ratio $=1/\sqrt{1-1/\pi}$. | EE 2021, Q.48 ✓ |
| 70 | **(C)** $\frac{e^x}x$ | **2.1.** $e^x(f+f')$ with $f=\frac1x$ gives $e^xf$. Or differentiate the options. | New |
| 71 | **(C)** $11\pi/8$ | **5.4.** Even powers over a full period: $\int_{-\pi}^{\pi}\cos^{2m}x\thinspace dx=2\pi\cdot\frac{(2m-1)!!}{(2m)!!}$, giving $2\pi(\frac{5}{16}+\frac{3}{8})$. Trap (B) $5\pi/8$ is the $\cos^6$ part alone. | IN 2025, Q.38 |
| 72 | **(B)** $\frac32$ | **5.6.** $a+b-x=7-x$, so it is $\frac f{f+f(\text{flipped})}$. Half the width. | New |
| 73 | **0.798** | **5.9.** Even integrand: $2\int_0^\infty\dfrac{x}{\sqrt{2\pi}}e^{-x^2/2}dx$, substitution $u=x^2/2$ gives $\sqrt{2/\pi}$. | EC 2014 Set 4, Q.3 ✓ |
| 74 | **1.33** | **5.11.** $f'=(x-1)(x-3)$ changes from + to − at $x=1$. $f(1)=\frac13-2+3$. **Trap:** $f(3)=0$ is the local minimum. | New |
| 75 | **0.25** | **7.5.** $\int f=1$ and $\int xf=\frac23$ give $a=0$, $b=2$; then $\int_0^{0.5}2x\thinspace dx=0.25$. | EE 2015 Set 1, Q.11 ✓ |
| 76 | **1.57** | **5.15.** shells, $2\pi\int_0^1x\cdot x^2dx=\frac\pi2$. **Trap:** discs about the $x$-axis give $\frac\pi5$. | New |
| 77 | **6** | **5.9.** Mean is 0 by symmetry; variance $=2\int_0^\infty x^2\cdot\frac12xe^{-x}dx=\Gamma(4)=3!$. | EC 2015 Set 3, Q.60 ✓ |
| 78 | **(A, B, D)** | **5.10.** (A) $=-1$. (B) behaves like $p=\frac12$ at 1; value $\frac\pi2$. (C) behaves like $\frac1x$: diverges. (D) is below $\frac1{x^2}$. | New |
| 79 | **(A)** $(2-\sqrt3)\pi R^2$ | **5.15.** Zone on a sphere: $\int_{60^\circ}^{90^\circ}2\pi R^2\cos\phi\thinspace d\phi=2\pi R^2(1-\sin60^\circ)$, i.e. $2\pi Rh$ with $h=R(1-\frac{\sqrt3}{2})$. Trap: using the flat disc $\pi(R\cos60^\circ)^2$. | EC 2024, Q.36 |
| 80 | **(C)** $\pi$ | **5.5.** the first three terms are odd. Only the 1 survives: the width $\pi$. | New |

## Level 4: Mixed test

| Q | Answer | Method | Source |
|---|---|---|---|
| 81 | **(C)** $1/2$ | **5.17.** Complete the square: $\int_0^2\left(f-\frac{x}{2}\right)^2dx=\int_0^2\frac{x^2}{4}dx-\frac23=0$, and a continuous non-negative integrand with zero integral is zero, so $f(x)=x/2$. Trap (A) 1 from guessing $f(x)=x$ (which gives 0, not 2/3). | CE 2026 Set 1, Q.36 |
| 82 | **20** | **5.8.** period $\pi$, area 2 per period, 10 periods. | New |
| 83 | **0.25** | **5.6.** Put $x\to1/x$: $I=\int_0^\infty\frac{dx}{(1+x^{n})(1+x^2)}$; add the two forms: $2I=\int_0^\infty\frac{dx}{1+x^2}=\frac\pi2$, so $I=\frac\pi4$ and the answer is $\frac14$. The power 2026 is a decoy. | EE 2026, Q.65 |
| 84 | **(D)** does not converge | **5.10.** the integrand blows up at $x=1$, inside the range, with $p=2$. **Trap:** (A) is what the formula gives. | New |
| 85 | **(A)** | **5.17.** Interval length is 6, so $6m\le\int\le6M$; since $m,M\ge0$ only $5m\le6m$ and $6M\le7M$ are safe. Trap: (C) uses the upper limit 8 minus 1 instead of the length. | EC 2025, Q.51 |
| 86 | **(A, B, D)** | **5.5.** $fg$ is odd; $g^2$ is even; $fg^2$ is even, so (C) fails for $f=1$, $g=x$. | New |
| 87 | **7** | **7.2.** Parseval for a periodic signal: $1^2+3\times\frac{2^2}{2}$ (cross terms average to zero). Trap: 13 from $1+4+4+4$. | EE 2025, Q.30 |
| 88 | **18** | **7.7.** $\frac1C\int_0^32t\thinspace dt=\frac9{0.5}$. | New |
| 89 | **28.8** | **7.1.** Mean squares add: $16+\frac{30^2+20^2}{2}+\frac{15^2+10^2}{2}=828.5$. | IN 2024, Q.31 |
| 90 | **0.693** | **5.3 and 6.6.** $\left[\ln\frac x{x+1}\right]_1^\infty=0-\ln\frac12$. **Trap:** splitting into two logs gives $\infty-\infty$. | New |
| 91 | **4** | **7.4.** $z(t)=\int_{t-1}^{t+1}y(\tau)d\tau$, a sliding window of width 2; it is largest when the window sits on the most positive part of $y$, i.e. (3,5), so $T_1=4$. | EE 2023, Q.31 |
| 92 | **0.42** | **5.15.** washers, $\pi\int_0^1(x^2-x^4)dx=\frac{2\pi}{15}$. **Trap:** $\pi\int(x-x^2)^2$ gives $\frac\pi{30}=0.10$. | New |
| 93 | **$256/3\approx 85.33$** | **5.13.** Line meets parabola at $x=\pm8$; area $=\int_{-8}^{8}\left(8-\frac{x^2}{8}\right)dx=128-\frac{128}{3}$. Trap: taking only one half (42.67) or the area under the parabola (42.67). | CE 2016 Set 2, Q.29 ✓ |
| 94 | **2** | **5.16.** same frequency, combine first: amplitude $2\sqrt2$, RMS $\frac{2\sqrt2}{\sqrt2}$. | New |
| 95 | **0** | **5.5.** $X'(0)=-j\int t\thinspace x(t)\thinspace dt$ and $t\thinspace e^{-t^4}\cos t$ is odd. | EE 2024, Q.33 |
| 96 | **(C)** $\frac\pi4$ | **5.6.** write it as $\frac{\cos^3x}{\cos^3x+\sin^3x}$ and flip. The power does not matter. | New |
| 97 | **(A)** $3\pi a^2/2$ | **5.13.** Polar area $\dfrac12\int_0^{2\pi}r^2d\theta=\dfrac{a^2}{2}\int_0^{2\pi}(1-2\cos\theta+\cos^2\theta)d\theta=\dfrac{a^2}{2}(2\pi+\pi)$. Trap (C) forgets the $\dfrac12$. | CH 2024, Q.47 |
| 98 | **0.5** | **5.1 then 5.2.** $u=x^2$ leaves $\frac12\int_0^1ue^udu=\frac12\big[(u-1)e^u\big]_0^1$. | New |
| 99 | **(B)** $\frac12$ | **7.3.** Odd square wave: $a_3=0$, $b_3=\frac{4k}{3\pi}$; set equal to $\frac{2}{3\pi}$. | EE 2026, Q.36 |
| 100 | **(C)** $e\sqrt\pi$ | **Move 12.** $x^2+2x=(x+1)^2-1$, so a factor $e^{+1}$ comes out. **Trap:** (B) has the sign of the exponent wrong. | New |

---

# Full solutions

Read a solution only after you have tried the question with written working. For each one, first compare the *Type* and *Method* lines with your own choice. If your method was wrong, that is the thing to fix. If your method was right and the answer was wrong, find the exact step where you slipped.

**The three-point estimate** used in many checks is $\int_a^bf\thinspace dx\approx\frac{b-a}6\left[f(a)+4f(m)+f(b)\right]$, where $m$ is the midpoint. It needs only three calculator values. It is exact when $f$ is a polynomial of degree 3 or less, and only rough otherwise (guide, section 9.3).

## Level 1: Basic

**1.** *Type:* mean square of a waveform made of flat pieces. *Method, and why:* mean square means "square first, then average over one period". On a flat piece the square is constant, so its integral is height$^2$ × width. No real integration is needed.

1. Pick one full period of 4, from $-0.3$ to $3.7$. The pieces are: $4$ for a width of $1$, $-2$ for a width of $2$, $0$ for a width of $1$. The widths add to 4, so nothing is missing.
2. Square each height and multiply by its width: $16\times1+4\times2+0\times1=24$.
3. Divide by the period: $\frac{24}4=6$.

**Answer: 6.** *Check:* the squared wave takes the values 16, 4 and 0, so its average must lie between 0 and 16. ✓ *Common mistake:* taking the square root. That gives the RMS value 2.45, but the question asks for the mean square.

**2.** *Type:* area under a straight line. *Method, and why:* the region is a trapezium, so school geometry gives the area faster than integration.

1. The parallel sides are the heights at the two ends: $y(0)=1$ and $y(3)=2(3)+1=7$. The width is 3.
2. Area $=\frac{1+7}2\times3=12$.

**Answer: 12.** *Check:* by integration, $\left[x^2+x\right]_0^3=9+3=12$. ✓

**3.** *Type:* limits $-a$ to $a$. *Method, and why:* when the limits are symmetric, test each term for odd or even first. An odd term has equal positive and negative areas, so it gives 0 with no work.

1. $x^3$ is odd, because $(-x)^3=-x^3$. Its integral over $[-1,1]$ is $0$.
2. $6x^2$ is even, because $(-x)^2=x^2$. So we may double the right half: $2\int_0^16x^2\thinspace dx=2\left[2x^3\right]_0^1=4$.

**Answer: 4.** *Check:* three points: $f(-1)=5$, $f(0)=0$, $f(1)=7$, so $\frac26(5+0+7)=4$. This is exact because the degree is 3. ✓

**4.** *Type:* integral of $\ln x$ alone. *Method, and why:* by parts with a hidden 1. We do not know an antiderivative of $\ln x$ yet, but we do know its derivative $\frac1x$. So we make $\ln x$ the part that is differentiated and write the integrand as $\ln x\times1$.

1. Take $u=\ln x$ and $dv=1\thinspace dx$. Then $du=\frac1x\thinspace dx$ and $v=x$.
2. By parts: $uv-\int v\thinspace du=x\ln x-\int x\cdot\frac1x\thinspace dx=x\ln x-\int1\thinspace dx$.
3. This is $x\ln x-x+C$.

**Answer: (A).** *Check:* differentiate (A): $\left(\ln x+x\cdot\frac1x\right)-1=\ln x$. ✓ *Common mistake:* losing the minus sign of the formula gives (C). Its derivative is $\ln x+2$, so it fails.

**5.** *Type:* $\cos^2$ over a full period. *Method, and why:* a square of sine or cosine has no direct rule, so lower the power with $\cos^2x=\frac{1+\cos2x}2$. Now each term has a rule.

1. $\int_0^{2\pi}\cos^2x\thinspace dx=\int_0^{2\pi}\frac12\thinspace dx+\frac12\int_0^{2\pi}\cos2x\thinspace dx$.
2. The first part is $\frac12\times2\pi=\pi$.
3. The second part is $\frac12\left[\frac{\sin2x}2\right]_0^{2\pi}=0$. A cosine over whole periods always gives 0.

So the total is $\pi=3.14$.

**Answer: 3.14.** *Check:* $\cos^2x$ swings between 0 and 1 with average $\frac12$. Average × width $=\frac12\times2\pi=\pi$. ✓ Remember this shortcut: it saves time in every RMS question. *Common mistake:* saying "cosine over a period is 0". That is true for $\cos x$, not for $\cos^2x$, which is never negative.

**6.** *Type:* integral with infinite limits. *Method, and why:* $\frac1{1+x^2}$ is a standard form with antiderivative $\tan^{-1}x$. Infinity is not a number we can put in, so we use the limiting values of $\tan^{-1}x$.

1. As $x\to\infty$, $\tan^{-1}x\to\frac\pi2$. As $x\to-\infty$, $\tan^{-1}x\to-\frac\pi2$.
2. Top minus bottom: $\frac\pi2-\left(-\frac\pi2\right)=\pi$.

**Answer: (C) $\pi$.** *Check:* the integrand is positive everywhere, so (A), which is negative, and (B), which is zero, are impossible. The part from $-1$ to $1$ is $\frac\pi4+\frac\pi4=\frac\pi2$, and the two tails together give another $\frac\pi2$. ✓ *Common mistake:* (B) comes from treating the integrand as odd. It is even.

**7.** *Type:* exponential of a linear expression. *Method, and why:* the linear rule: integrate $e^{(\cdot)}$ as usual, then divide by the coefficient of $x$, here $-2$.

1. $\int e^{-2x}\thinspace dx=-\frac12e^{-2x}$.
2. Put in the limits: $\left(-\frac12e^{-2}\right)-\left(-\frac12e^0\right)=-\frac12e^{-2}+\frac12$.
3. This is $\frac{1-e^{-2}}2\approx0.432$.

**Answer: (B).** *Check:* three points: $f(0)=1$, $f(0.5)=0.368$, $f(1)=0.135$, so $\frac16(1+1.472+0.135)=0.434$. ✓ *Common mistake:* swapping the limits gives (C). It is negative, but $e^{-2x}$ is positive, so (C) is impossible. (A) forgets to divide by 2.

**8.** *Type:* step function. *Method, and why:* $[x]$ is constant between whole numbers. Cut the range at the integers and add rectangles. There is no single antiderivative rule for $[x]$.

1. On $[1,2)$ the height is 1. On $[2,3)$ it is 2. On $[3,4)$ it is 3. Each width is 1.
2. The value at the single point $x=4$ is 4, but one point has no width, so it adds no area.
3. Area $=1+2+3=6$.

**Answer: (D) 6.** *Check:* $[x]$ is never above $x$, and $\int_1^4x\thinspace dx=7.5$. It is also more than $x-1$, whose integral is $4.5$. So the area is between 4.5 and 7.5, which leaves only 6. ✓ *Common mistake:* (B) 3 counts the number of steps and forgets their heights.

**9.** *Type:* $\frac1{x^2+a^2}$. *Method, and why:* a sum of squares at the bottom has no real factors, so partial fractions cannot work. The standard form is $\int\frac{dx}{x^2+a^2}=\frac1a\tan^{-1}\frac xa$.

1. Match the forms: $25=5^2$, so $a=5$ (not 25).
2. The integral is $\frac15\tan^{-1}\frac x5+C$.

**Answer: (B).** *Check:* test the slope at $x=0$. The integrand there is $\frac1{25}$. The slope of (B) is $\frac15\cdot\frac15=\frac1{25}$. ✓ The slope of (A) is $\frac15$, of (C) is $\frac1{625}$, and of (D) is $0$. *Common mistake:* (A) forgets the $\frac1a$ in front. (C) uses $a^2$ in place of $a$.

**10.** *Type:* polynomial × exponential. *Method, and why:* by parts. Take $u=x$, because differentiating it turns it into 1 and the integral becomes simpler. Taking $u=e^x$ would raise the power to $x^2$.

1. $u=x$, $dv=e^x\thinspace dx$. Then $du=dx$ and $v=e^x$.
2. $P=\left[xe^x\right]_0^1-\int_0^1e^x\thinspace dx$.
3. The first part is $1\cdot e-0=e$. The second is $\left[e^x\right]_0^1=e-1$.
4. $P=e-(e-1)=1$.

**Answer: (B) 1.** *Check:* three points: $f(0)=0$, $f(0.5)=0.824$, $f(1)=2.718$, so $\frac16(0+3.297+2.718)=1.003$. ✓ *Common mistake:* writing $\left[(x-1)e^x\right]$ and assuming the lower limit gives 0. At $x=0$ it is $-1$, and subtracting it is what gives the answer.

**11.** *Type:* $\frac1x$ with limits. *Method, and why:* the power rule fails for $x^{-1}$ (it would divide by 0), so use $\ln x$. Then combine the two logs into the log of a ratio.

1. $\left[\ln x\right]_2^6=\ln6-\ln2$.
2. $\ln6-\ln2=\ln\frac62=\ln3\approx1.099$.

**Answer: (B) $\ln3$.** *Check:* three points: $\frac46\left(\frac12+4\cdot\frac14+\frac16\right)=1.11$. $\ln3=1.10$ fits. ✓ *Common mistake:* (A) $\ln4$ comes from subtracting inside the log, $\ln(6-2)$. No such rule exists.

**12.** *Type:* limits $-a$ to $a$ with a modulus. *Method, and why:* test for odd or even before anything else. A yes to "odd" finishes the question.

1. Replace $x$ by $-x$: $(-x)e^{\vert-x\vert}=-x\thinspace e^{\vert x\vert}$, since $\vert-x\vert=\vert x\vert$.
2. The integrand changes sign, so it is odd (odd × even = odd).
3. The left area cancels the right area, so the integral is 0.

**Answer: 0.0.** *Check:* the right half is $\int_0^1xe^x\thinspace dx=1$ (question 10) and the left half is $-1$. The sum is 0. ✓ *Common mistake:* seeing $\vert x\vert$ and doubling the right half gives 2. Doubling is allowed only when the *whole* integrand is even.

**13.** *Type:* power of $x$. *Method, and why:* write the root as a power, because the power rule then applies directly: $\sqrt x=x^{1/2}$.

1. Add 1 to the power and divide by the new power: $\int x^{1/2}\thinspace dx=\frac{x^{3/2}}{3/2}=\frac23x^{3/2}$.
2. $4^{3/2}=(\sqrt4)^3=8$ and $1^{3/2}=1$.
3. The integral is $\frac23(8-1)=\frac{14}3=4.67$.

**Answer: 4.67.** *Check:* three points: $\frac36\left(1+4\sqrt{2.5}+2\right)=\frac12(1+6.325+2)=4.66$. ✓ *Common mistake:* dividing by $\frac32$ means multiplying by $\frac23$, not by $\frac32$. The wrong one gives 10.5, which is more than the box $3\times2=6$ that holds the area.

**14.** *Type:* expected value. *Method, and why:* *the idea:* $E[g(X)]$ is the average of $g$, weighted by the density: $\int g(x)f(x)\thinspace dx$. "Uniform between 0 and 1" means $f(x)=1$ on $[0,1]$.

1. $E[X^3]=\int_0^1x^3\cdot1\thinspace dx$.
2. This is $\left[\frac{x^4}4\right]_0^1=\frac14$.

**Answer: (C) $1/4$.** *Check:* $X^3$ lies between 0 and 1, so its average must too. That removes (A), since $X^3$ is not always 0. For most values of $X$ the cube is small, so an answer below $\frac12$ makes sense. ✓ *Common mistake:* (B) $\frac18$ cubes the mean, $\left(\frac12\right)^3$. The average of a cube is not the cube of the average.

**15.** *Type:* cosine of a linear expression. *Method, and why:* the linear rule: integrate the outside, then divide by the coefficient of $x$. This is the substitution $u=3x+1$ done in one step, and it is allowed because $du=3\thinspace dx$ has only a constant in it.

1. $u=3x+1$, so $dx=\frac{du}3$.
2. $\int\cos u\cdot\frac{du}3=\frac13\sin u=\frac13\sin(3x+1)+C$.

**Answer: (D).** *Check:* differentiate (D): $\frac13\cos(3x+1)\cdot3=\cos(3x+1)$. ✓ *Common mistake:* (A) multiplies by 3. That is what differentiation does. (C) has the sign of $\int\sin$, not of $\int\cos$.

## Level 2: Easy to medium

**16.** *Type:* RMS of a ramp, hidden in an instrument question. *Method, and why:* *the idea:* the force in a moving iron meter depends on current squared, so it reads the RMS value. (A PMMC meter reads the average.) RMS = square, average over one period, then root.

1. Let $\tau$ be the fraction of the period, from 0 to 1. The voltage is $100\tau$. Using a fraction is allowed because an average does not depend on the time scale, so the 20 ms never matters.
2. Mean square $=\int_0^1(100\tau)^2\thinspace d\tau=10000\left[\frac{\tau^3}3\right]_0^1=\frac{10000}3$.
3. RMS $=\frac{100}{\sqrt3}=57.7$ V.

**Answer: 57.7.** *Check:* RMS is never below the average, and the average of the ramp is 50. It is also below the peak 100. ✓ *Common mistake:* answering 50 V, which is what a PMMC meter would show.

**17.** *Type:* $x^m(1-x)^n$ from 0 to 1. *Method, and why:* this is the Beta integral: $\int_0^1x^m(1-x)^n\thinspace dx=\frac{m!\thinspace n!}{(m+n+1)!}$ for whole numbers $m,n$. It saves the expansion.

1. Here $m=2$ and $n=2$, so $m+n+1=5$.
2. The value is $\frac{2!\thinspace2!}{5!}=\frac4{120}=\frac1{30}=0.033$.

**Answer: 0.033.** *Check:* expand: $x^2(1-2x+x^2)=x^2-2x^3+x^4$, which gives $\frac13-\frac12+\frac15=\frac1{30}$. ✓ *Common mistake:* using $(m+n)!=24$ at the bottom gives 0.167. The integrand is never above $\left(\frac14\right)^2=0.0625$, so 0.167 is impossible.

**18.** *Type:* substitution. *Method, and why:* look for a function together with its own derivative. The derivative of $\sin^{-1}x$ is $\frac1{\sqrt{1-x^2}}$, and it is sitting there as a factor. So put $u=\sin^{-1}x$.

1. $u=\sin^{-1}x$ gives $du=\frac{dx}{\sqrt{1-x^2}}$. This replaces the root and the $dx$ together.
2. Change the limits: $x=0$ gives $u=0$, and $x=1$ gives $u=\frac\pi2$.
3. $I=\int_0^{\pi/2}u^2\thinspace du=\left[\frac{u^3}3\right]_0^{\pi/2}=\frac13\cdot\frac{\pi^3}8=\frac{\pi^3}{24}$.

**Answer: (A).** *Check:* $\frac{\pi^3}{24}\approx1.29$. The new integrand rises from 0 to $2.47$ over a width of $1.57$. A parabola from 0 takes one third of its box: $\frac13\times2.47\times1.57=1.29$. ✓ *Common mistake:* cubing $\frac\pi2$ as $\frac{\pi^3}4$ gives (B). The 2 must be cubed as well, to 8.

**19.** *Type:* substitution. *Method, and why:* the outside $x$ is half of the derivative of the inside, $1+x^2$. So $u=1+x^2$ removes every $x$. Expanding the cube also works, but it takes four terms.

1. $u=1+x^2$ gives $du=2x\thinspace dx$, so $x\thinspace dx=\frac12du$.
2. Limits: $x=0\to u=1$, and $x=1\to u=2$.
3. $\frac12\int_1^2u^3\thinspace du=\frac12\left[\frac{u^4}4\right]_1^2=\frac18(16-1)=\frac{15}8=1.875$.

**Answer: 1.875.** *Check:* three points: $f(0)=0$, $f(0.5)=0.977$, $f(1)=8$, so $\frac16(0+3.906+8)=1.98$. Close enough for a curve this steep. ✓ *Common mistake:* keeping the old limits 0 and 1 with $u^3$ gives $0.125$.

**20.** *Type:* function given in pieces. *Method, and why:* the infinite limits are harmless, because $f$ is 0 outside $[0,3]$. The two pieces are a rectangle and a triangle, so use their areas.

1. On $[0,2]$ the height is 1: area $2\times1=2$.
2. On $[2,3]$ the line $3-t$ falls from $1$ to $0$: triangle area $\frac12\times1\times1=0.5$.
3. Total $=2.5$.

**Answer: 2.5.** *Check:* the shape fits inside a $3\times1$ box (area 3) and holds the $2\times1$ box (area 2). ✓

**21.** *Type:* derivative of an integral with moving limits. *Method, and why:* $e^{t^2}$ has no simple antiderivative, so integrating first is impossible. Leibniz's rule avoids it: (integrand at the top) × (derivative of the top) − (integrand at the bottom) × (derivative of the bottom).

1. Top $2x$: integrand $e^{(2x)^2}=e^{4x^2}$, times the derivative 2.
2. Bottom $x$: integrand $e^{x^2}$, times the derivative 1.
3. $F'(x)=2e^{4x^2}-e^{x^2}$, so $F'(0)=2-1=1$.

**Answer: (B) 1.** *Check:* near 0 the integrand is about 1, so $F(x)\approx2x-x=x$. The slope of $x$ is 1. ✓ *Common mistake:* (C) 2 forgets the bottom limit. (A) 0 forgets the factor 2 from the top limit.

**22.** *Type:* find the constant of a density. *Method, and why:* *the idea:* total probability is always 1, so the density integrates to 1 over its range. The range is $1\le x\le2$, because those are the minimum and maximum lifetimes.

1. $\int_1^2kx^2\thinspace dx=k\left[\frac{x^3}3\right]_1^2=k\cdot\frac{8-1}3=\frac{7k}3$.
2. Set $\frac{7k}3=1$, so $k=\frac37\approx0.43$.

**Answer: $3/7\approx0.43$.** *Check:* the density then goes from $0.43$ at $x=1$ to $1.71$ at $x=2$. Its average over a width of 1 must be 1, and 1 is between these. ✓ *Common mistake:* integrating from 0 to 2 gives $\frac38$. The bulb never fails before 1 year.

**23.** *Type:* half of a normal (Gaussian) density. *Method, and why:* this integral has no simple antiderivative, so use symmetry. Two facts are enough: the total area of any density is 1, and this curve is symmetric about its mean $x=a$.

1. The exponent has $(x-a)^2$, so points at equal distances left and right of $a$ have the same height.
2. The areas to the left and right of $a$ are therefore equal.
3. They add up to 1, so each one is $0.5$. The upper limit is exactly $a$, so we want the left one.

**Answer: (B) 0.5.** *Check:* part of a probability cannot be more than 1, so (C) and (D) are impossible. (A) 1 is the area under the whole curve, up to $+\infty$. ✓

**24.** *Type:* modulus. *Method, and why:* $\lvert x-3\rvert$ changes its formula at $x=3$, so cut there. Each piece is a triangle, so no integration is needed.

1. From 0 to 3 the height falls from 3 to 0: area $\frac12\times3\times3=4.5$.
2. From 3 to 4 the height rises from 0 to 1: area $\frac12\times1\times1=0.5$.
3. Total $=5$.

**Answer: (B) 5.** *Check:* a modulus is never negative, so (D) is impossible. ✓ *Common mistake:* dropping the modulus gives $\int_0^4(x-3)\thinspace dx=8-12=-4$, option (D). Stopping at $x=3$ gives (C) 4.5.

**25.** *Type:* King's rule. *Method, and why:* the bottom has $x$ and $a-x$ together. Replacing $x$ by $a-x$ (allowed for any integral from 0 to $a$: it is the same area read from right to left) only swaps the two roots. A direct antiderivative would be long.

1. $I=\int_0^a\frac{\sqrt x}{\sqrt x+\sqrt{a-x}}\thinspace dx$.
2. Flip: $x\to a-x$ gives $I=\int_0^a\frac{\sqrt{a-x}}{\sqrt{a-x}+\sqrt x}\thinspace dx$.
3. Add the two. The bottoms are the same and the tops add up to the bottom: $2I=\int_0^a1\thinspace dx=a$.
4. $I=\frac a2$.

**Answer: (B) $a/2$.** *Check:* the integrand is 0 at $x=0$, $\frac12$ in the middle and 1 at $x=a$. Its average is $\frac12$, and average × width $=\frac a2$. ✓ *Common mistake:* (C) $a$ is $2I$. Do not forget the last division by 2.

**26.** *Type:* powers of sine and cosine from 0 to $\frac\pi2$. *Method, and why:* the limits are exactly 0 and $\frac\pi2$, so Wallis' formula works. Both powers are even, so there is no odd factor for a substitution. Lowering the powers by identities would take many lines.

1. Top: for power 4 write $3\cdot1$. For power 2 write $1$.
2. Bottom: start from the sum of the powers, $4+2=6$, and go down in twos: $6\cdot4\cdot2=48$.
3. Both powers are even, so multiply by $\frac\pi2$: $\frac{3\cdot1\cdot1}{48}\cdot\frac\pi2=\frac\pi{32}=0.098$.

**Answer: 0.098.** *Check:* write $\cos^2x=1-\sin^2x$. The integral is $\int\sin^4x-\int\sin^6x=\frac{3\pi}{16}-\frac{5\pi}{32}=\frac\pi{32}$. ✓ *Common mistake:* forgetting the $\frac\pi2$ gives $0.0625$. The $\frac\pi2$ is present only when both powers are even.

**27.** *Type:* standard infinite integral. *Method, and why:* $\frac{\sin t}t$ has no simple antiderivative. In the exam, recall the value $\frac\pi2$. To see where it comes from, use a Laplace transform.

1. For $t>0$ we can write $\frac1t=\int_0^\infty e^{-st}\thinspace ds$.
2. Put this in and do the $t$ integral first. The Laplace transform of $\sin t$ is $\int_0^\infty e^{-st}\sin t\thinspace dt=\frac1{s^2+1}$.
3. What is left is $\int_0^\infty\frac{ds}{1+s^2}=\left[\tan^{-1}s\right]_0^\infty=\frac\pi2$.

**Answer: (B) $\pi/2$.** *Check:* the first hump (0 to $\pi$) has area about 1.85. The next one is negative, about $-0.43$, and later humps keep getting smaller and change sign. So the total lies between $1.42$ and $1.85$. Only $\frac\pi2=1.57$ fits. ✓ *Common mistake:* (A) $\pi$ is the value over the whole line, $-\infty$ to $\infty$.

**28.** *Type:* area between a curve and the $x$-axis. *Method, and why:* no limits are given, so find where the curve meets the axis. Between those points the curve is above the axis, so the area is the plain integral.

1. $4-x^2=0$ gives $x=\pm2$.
2. The function is even: area $=2\int_0^2(4-x^2)\thinspace dx=2\left[4x-\frac{x^3}3\right]_0^2$.
3. $=2\left(8-\frac83\right)=\frac{32}3=10.67$.

**Answer: 10.67.** *Check:* a parabola cap fills $\frac23$ of its box. The box is 4 wide and 4 high: $\frac23\times16=10.67$. ✓ *Common mistake:* using only 0 to 2 gives 5.33, half of the area.

**29.** *Type:* convolution. *Method, and why:* *the idea:* convolution slides one signal over the other: $z(t)=\int x(\tau)\thinspace y(t-\tau)\thinspace d\tau$. Both signals are 0 for negative time, so $\tau\ge0$ and $t-\tau\ge0$. The limits become 0 to $t$.

1. $z(t)=\int_0^te^{-\tau}e^{-2(t-\tau)}\thinspace d\tau$.
2. Here $t$ is a constant, so take $e^{-2t}$ out. The powers of $\tau$ combine: $-\tau+2\tau=\tau$. So $z=e^{-2t}\int_0^te^\tau\thinspace d\tau$.
3. $z=e^{-2t}(e^t-1)=e^{-t}-e^{-2t}$.

**Answer: (A).** *Check:* at $t=0$ the overlap has zero width, so $z(0)=0$. Option (A) gives $1-1=0$. ✓ (B) and (C) give 1 and (D) gives 2, so they all fail. *Common mistake:* (B) $e^{-3t}$ just multiplies the two signals.

**30.** *Type:* fraction with equal degrees on top and bottom. *Method, and why:* first make the top look like the bottom, then split. Partial fractions need the top to have a lower degree, and here it does not.

1. $x+2=(x+1)+1$.
2. $\frac{x+2}{x+1}=1+\frac1{x+1}$.
3. Integrate: $x+\ln\lvert x+1\rvert+C$.

**Answer: (D).** *Check:* test slopes at $x=0$, where the integrand is 2. The slopes are (A) 1, (B) $1+2=3$, (C) $1-1=0$, (D) $1+1=2$. ✓ Only (D) fits.

**31.** *Type:* fractional part $x-[x]$, which is periodic. *Method, and why:* $x-[x]$ is a saw-tooth with period 1. The interval $0.25$ to $1.25$ has length exactly 1. Over one full period the integral is the same wherever you start, so slide the interval to $[0,1]$.

1. On $[0,1)$, $[x]=0$, so $f(x)=x$.
2. $\int_{0.25}^{1.25}f\thinspace dx=\int_0^1x\thinspace dx=\frac12$.

**Answer: 0.5.** *Check:* cut at $x=1$ instead: $\int_{0.25}^1x\thinspace dx=\frac{1-0.0625}2=0.46875$, and $\int_1^{1.25}(x-1)\thinspace dx=\frac{0.0625}2=0.03125$. The sum is $0.5$. ✓ *Common mistake:* using $f(x)=x$ on the whole interval. After $x=1$ the formula is $x-1$.

**32.** *Type:* distance versus displacement. *Method, and why:* displacement is $\int v\thinspace dt$, where backward motion subtracts. Distance is $\int\vert v\vert\thinspace dt$, where every movement adds. So find where $v$ changes sign.

1. Position: $x(t)=\int_0^t\frac\pi2\cos\left(\frac\pi2s\right)ds=\sin\left(\frac\pi2t\right)$.
2. $v=0$ when $\frac\pi2t=\frac\pi2$, so at $t=1$. The next zero is $t=3$, the end.
3. Positions: $x(0)=0$, $x(1)=1$, $x(3)=\sin\frac{3\pi}2=-1$.
4. Distance: $0\to1$ is 1 m, and $1\to-1$ is 2 m, so 3 m in all. The magnitude of the displacement is $\vert-1\vert=1$ m.
5. Difference $=3-1=2$.

**Answer: 2.** *Check:* distance can never be less than the size of the displacement, so the difference cannot be negative. ✓ *Common mistake:* using $x(3)=-1$ with its sign gives $3-(-1)=4$. The question asks for the magnitude.

**33.** *Type:* polynomial × cosine. *Method, and why:* by parts with $u=x$, because its derivative is 1 and the $x$ disappears after one round.

1. $u=x$, $dv=\cos2x\thinspace dx$. Then $du=dx$ and $v=\frac12\sin2x$ (divide by 2).
2. $\int x\cos2x\thinspace dx=\frac x2\sin2x-\frac12\int\sin2x\thinspace dx$.
3. $\int\sin2x\thinspace dx=-\frac12\cos2x$. The two minus signs make a plus: $\frac x2\sin2x+\frac14\cos2x+C$.

**Answer: (C).** *Check:* differentiate (C): $\frac12\sin2x+x\cos2x-\frac12\sin2x=x\cos2x$. ✓ *Common mistake:* (A) loses one of the two minus signs. (B) forgets to divide by 2 each time.

**34.** *Type:* improper integral, blow-up at an end. *Method, and why:* the integrand becomes infinite at $x=1$. First ask if it converges: near the bad point it behaves like $\frac1{(1-x)^p}$ with $p=\frac12<1$, so it does. Then substitute.

1. $u=1-x$ gives $dx=-du$. The limits are $x=0\to u=1$ and $x=1\to u=0$.
2. $\int_1^0u^{-1/2}(-du)=\int_0^1u^{-1/2}\thinspace du$. The minus sign turns the limits round.
3. $=\left[2\sqrt u\right]_0^1=2$.

**Answer: 2.** *Check:* the integrand starts at 1 and only grows, so the value must be more than 1. ✓ (The three-point estimate cannot be used here, because $f(1)$ is infinite.) *Common mistake:* forgetting the minus sign from $dx=-du$ gives $-2$, impossible for a positive integrand.

**35.** *Type:* polynomial × decaying exponential, 0 to $\infty$. *Method, and why:* use the standard result $\int_0^\infty x^ne^{-ax}\thinspace dx=\frac{n!}{a^{n+1}}$. It replaces two rounds of by parts.

1. Where the power comes from: put $u=3x$, so $x=\frac u3$ and $dx=\frac{du}3$. Then $x^2\thinspace dx=\frac{u^2}{27}\thinspace du$. The $x^2$ gives two 3s and the $dx$ gives the third.
2. The limits stay 0 and $\infty$. The integral is $\frac1{27}\int_0^\infty u^2e^{-u}\thinspace du=\frac{2!}{27}$.
3. $\frac2{27}=0.074$.

**Answer: 0.074.** *Check:* the integrand is largest at $x=\frac23$, where it is $\frac49e^{-2}=0.060$. A height of 0.06 and a useful width between 1 and 2 give an area near 0.07. ✓ *Common mistake:* using $3^2$ at the bottom gives 0.222. That forgets the 3 from $dx$.

**36.** *Type:* impulse under an integral. *Method, and why:* *the idea:* $\delta(t-t_0)$ is zero everywhere except at $t_0$ and has area 1. So the integral just picks the value of the other factor at $t_0$.

1. $t_0=\frac\pi6$, which lies inside the limits, so the impulse is counted.
2. The value is $6\sin\frac\pi6=6\times\frac12=3$.

**Answer: (B) 3.** *Check:* $6\sin t$ is never above 6, and it equals 6 only at $\frac\pi2$. So 3 is a sensible size. ✓ *Common mistake:* (A) 6 forgets the sine. If your calculator is in degree mode, $\sin(0.5236)$ comes out nearly 0.

**37.** *Type:* mean value of a function. *Method, and why:* mean $=\frac{\text{integral}}{\text{width}}$. It is the height of the rectangle that has the same area.

1. Integral: $\left[e^x\right]_0^{\ln4}=e^{\ln4}-e^0=4-1=3$.
2. Width: $\ln4-0=1.3863$.
3. Mean $=\frac3{1.3863}=2.16$.

**Answer: 2.16.** *Check:* the function goes from 1 to 4, so the mean must be between them. The middle value is $e^{\ln2}=2$, and three points give a mean of $\frac{1+4(2)+4}6=2.17$. ✓ *Common mistake:* answering 3, which is the integral, not the mean.

**38.** *Type:* increasing or decreasing for an integral function. *Method, and why:* "decreases" means $f'(x)<0$. The fundamental theorem gives $f'$ at once: it is the integrand with $t$ replaced by $x$. Integrating first would waste time.

1. $f'(x)=e^x(x-1)(x-2)$.
2. $e^x$ is always positive, so the sign comes only from $(x-1)(x-2)$.
3. For $x<1$: $(-)(-)=+$. For $1<x<2$: $(+)(-)=-$. For $x>2$: $(+)(+)=+$.
4. So $f$ decreases only on $(1,2)$.

**Answer: (A).** *Check:* test one number from each option. At $x=1.5$: $(0.5)(-0.5)=-0.25<0$. ✓ At $2.5$, $0.5$ and $0.75$ the product is positive, so (B), (C) and (D) are out. *Common mistake:* finding where $f$ is negative. The question is about the slope of $f$, not its value.

**39.** *Type:* quadratic at the bottom. *Method, and why:* first look at $b^2-4ac=16-52=-36<0$. There are no real factors, so partial fractions fail. Complete the square and use the $\tan^{-1}$ form.

1. $x^2-4x+13=(x-2)^2-4+13=(x-2)^2+9=(x-2)^2+3^2$.
2. Put $u=x-2$, $du=dx$: $\int\frac{du}{u^2+3^2}=\frac13\tan^{-1}\frac u3$.
3. The answer is $\frac13\tan^{-1}\frac{x-2}3+C$.

**Answer: (A).** *Check:* slope at $x=2$: the integrand is $\frac1{4-8+13}=\frac19$. The slope of (A) is $\frac13\cdot\frac13=\frac19$. ✓ For (B) it is $\frac13$, and for (D) it is $\frac{2(2)-4}9=0$. (C) has its steepest point at $x=-2$, but the bottom is smallest at $x=2$. *Common mistake:* (C) copies the sign wrongly when completing the square.

**40.** *Type:* Taylor coefficient of an integral function. *Method, and why:* expand the integrand first and then integrate term by term. This is allowed because the series of $e^x$ is valid everywhere. The function itself has no simple formula.

1. $e^{-t^2/2}=1-\frac{t^2}2+\cdots$. Only even powers of $t$ appear.
2. Integrate from 0 to $x$: $f(x)=x-\frac{x^3}6+\cdots$.
3. There is no $x^2$ term, so $a_2=0$.

**Answer: 0.** *Check:* use $a_2=\frac{f''(0)}2$. Here $f'(x)=e^{-x^2/2}$ and $f''(x)=-xe^{-x^2/2}$, which is 0 at $x=0$. ✓ *Common mistake:* using $\frac{f'(0)}2=0.5$. The coefficient $a_2$ needs the *second* derivative.

## Level 3: GATE level

**41.** *Type:* orthogonality statements, "true for all". *Method, and why:* a statement about *all* choices dies with one counter-example. So test each option with easy numbers. Note the wording: $m\neq n$ still allows $m=-n$, and $p,q$ need not be whole numbers.

1. (A) **False.** Take $m=1$, $n=-1$. The integrand is $-\sin^2\theta$, and $\frac1\pi\int_0^\pi(-\sin^2\theta)\thinspace d\theta=-\frac12$. (It would be true for positive $m\neq n$.)
2. (B) **False.** Take $p=1$, $q=2$. The integrand is $\sin\theta\sin2\theta=2\sin^2\theta\cos\theta$. Its integral from $-\frac\pi2$ to $\frac\pi2$ is $\left[\frac23\sin^3\theta\right]_{-\pi/2}^{\pi/2}=\frac43$, not 0.
3. (C) **True.** $\sin p\theta$ is odd and $\cos q\theta$ is even, so the product is odd. The limits $-\pi$ to $\pi$ are symmetric, so the integral is 0 for every $p$ and $q$.
4. (D) **False.** Take $q=-p$. The integrand is $-\sin^2p\theta$, whose long-time average is $-\frac12$.

**Answer: (C).** *Check:* the proof of (C) used only odd × even, never the values of $p$ and $q$. That is why it holds for all of them. ✓ *Common mistake:* choosing (A) or (D) from memory of "sines are orthogonal". That fact needs $m\neq\pm n$.

**42.** *Type:* convolution at one instant. *Method, and why:* *the idea:* $y(t)=\int x(\tau)h(t-\tau)\thinspace d\tau$. Only the value at $t=1$ is asked, so find the limits for $t=1$ and skip the general formula.

1. $x(\tau)=1$ for $0<\tau<2$.
2. $h(1-\tau)=e^{-(1-\tau)}$ only when $1-\tau>0$, so $\tau<1$. The overlap is $0<\tau<1$.
3. $y(1)=\int_0^1e^{-(1-\tau)}\thinspace d\tau$. Put $s=1-\tau$, $ds=-d\tau$. The limits 0, 1 become 1, 0, and the minus sign turns them back: $\int_0^1e^{-s}\thinspace ds$.
4. $=\left[-e^{-s}\right]_0^1=1-e^{-1}\approx0.632$.

**Answer: (B).** *Check:* up to $t=1$ the pulse looks exactly like a step, because it ends only at $t=2$. The step response of $e^{-t}u(t)$ is $1-e^{-t}$, which gives the same value. ✓ *Common mistake:* (C) $1-e^{-2}$ integrates over the full pulse width 2. At $t=1$ only 1 second of it has arrived.

**43.** *Type:* substitution to remove a root. *Method, and why:* the trouble is $\sqrt x$, so make the root itself the new letter. Then only a simple fraction is left.

1. $x=u^2$, so $\sqrt x=u$ and $dx=2u\thinspace du$. Limits: $0\to0$ and $1\to1$.
2. The integral becomes $\int_0^1\frac{2u}{1+u}\thinspace du$.
3. Top and bottom have equal degree, so rewrite: $\frac u{1+u}=\frac{(1+u)-1}{1+u}=1-\frac1{1+u}$.
4. $2\int_0^1\left(1-\frac1{1+u}\right)du=2\left[u-\ln(1+u)\right]_0^1=2(1-\ln2)$.
5. $2-2(0.6931)=0.614$.

**Answer: 0.614.** *Check:* the integrand falls from 1 to 0.5, so the value must be between these. Three points: $\frac16\left(1+4(0.586)+0.5\right)=0.64$, a little high because the root is steep near 0. ✓ *Common mistake:* writing $dx=du$. That gives $\ln2=0.693$.

**44.** *Type:* limit of an integral with a moving limit. *Method, and why:* the integration letter is $t$, so $x$ is only a constant inside. Take $\frac1x$ out and do the easy integral. No Leibniz rule is needed.

1. $\int_0^{g(x)}\frac{2t}x\thinspace dt=\frac1x\left[t^2\right]_0^{g(x)}=\frac{g(x)^2}x$.
2. Split it: $\frac{g(x)^2}x=\frac{g(x)}x\cdot g(x)$.
3. Since $g(0)=0$, $\frac{g(x)}x=\frac{g(x)-g(0)}{x-0}\to g'(0)=2$. This is the definition of the derivative.
4. $g$ has a derivative at 0, so it is continuous there and $g(x)\to g(0)=0$.
5. The limit is $2\times0=0$.

**Answer: (C) 0.** *Check:* take the simplest example $g(x)=2x$: $\frac{4x^2}x=4x\to0$. ✓ *Common mistake:* (B) 2 comes from stopping at $\frac{g(x)}x$ and forgetting the second factor $g(x)$.

**45.** *Type:* exponential × trig, 0 to $\infty$. *Method, and why:* no standard result has $\sin^2x$, but one has $\cos bx$: $\int_0^\infty e^{-ax}\cos bx\thinspace dx=\frac a{a^2+b^2}$. So lower the power first. This avoids by parts done twice.

1. $\sin^2x=\frac{1-\cos2x}2$.
2. The integral is $\frac12\int_0^\infty e^{-x}\thinspace dx-\frac12\int_0^\infty e^{-x}\cos2x\thinspace dx$.
3. The first integral is 1. The second, with $a=1$ and $b=2$, is $\frac1{1+4}=\frac15$.
4. $\frac12\left(1-\frac15\right)=\frac25=0.4$.

**Answer: 0.4.** *Check:* $\int_0^\infty e^{-x}\thinspace dx=1$ and $\sin^2x$ is between 0 and 1, so the answer is between 0 and 1. The average of $\sin^2$ is 0.5. It starts from 0 where $e^{-x}$ is largest, so a little under 0.5 is right. ✓

**46.** *Type:* signal energy. *Method, and why:* *the idea:* energy is $\int x^2(t)\thinspace dt$. Each term $(t-a)u(t-a)$ is a ramp that starts at $t=a$. Draw the signal first by adding slopes. Squaring the formula directly would give ten terms.

1. Slopes: $+1$ from $t=1$. At $t=2$ add $-1$, so slope 0. At $t=3$ add $-1$, so slope $-1$. At $t=4$ add $+1$, so slope 0.
2. The shape is a trapezium: up from 0 to 1 on $(1,2)$, flat at 1 on $(2,3)$, down to 0 on $(3,4)$, and 0 after that.
3. Energy of the rising part: $\int_1^2(t-1)^2\thinspace dt=\frac13$.
4. Flat part: $1^2\times1=1$. Falling part: a mirror image of the rising part, so $\frac13$.
5. Total $=\frac13+1+\frac13=\frac53$.

**Answer: (D) $5/3$.** *Check:* the signal is never above 1 and lasts 3 seconds, so the energy is below 3, which removes (A). It is above 1 because of the flat part, which removes (C). The area is $\frac12+1+\frac12=2$, and squaring values below 1 makes them smaller, so the energy is below 2. That removes (B). ✓

**47.** *Type:* Fourier coefficient. *Method, and why:* *the idea:* the coefficient of $\sin nx$ is $b_n=\frac1\pi\int_{-\pi}^\pi f(x)\sin nx\thinspace dx$. Here $x$ is odd and $\sin2x$ is odd, so the product is even and we double the right half.

1. $b_2=\frac2\pi\int_0^\pi x\sin2x\thinspace dx$.
2. By parts with $u=x$, $v=-\frac12\cos2x$: $\int x\sin2x\thinspace dx=-\frac x2\cos2x+\frac12\int\cos2x\thinspace dx=-\frac x2\cos2x+\frac14\sin2x$.
3. At $\pi$: $-\frac\pi2\cos2\pi+\frac14\sin2\pi=-\frac\pi2$. At 0 the value is 0.
4. $b_2=\frac2\pi\left(-\frac\pi2\right)=-1$.

**Answer: −1.** *Check:* the known series is $x=2\left(\sin x-\frac{\sin2x}2+\frac{\sin3x}3-\cdots\right)$. The coefficient of $\sin2x$ is $-1$. ✓ *Common mistake:* losing the minus sign from $\int\sin2x=-\frac12\cos2x$ gives $+1$.

**48.** *Type:* King's rule that removes an extra $x$. *Method, and why:* $\cos^2x$ does not change when $x\to\pi-x$, because $\cos(\pi-x)=-\cos x$ and the square removes the minus. So the flip removes the factor $x$. By parts also works, but it is longer.

1. $I=\int_0^\pi x\cos^2x\thinspace dx$.
2. Flip: $I=\int_0^\pi(\pi-x)\cos^2x\thinspace dx$.
3. Add: $2I=\int_0^\pi\pi\cos^2x\thinspace dx$. The $x$ terms cancel.
4. $\int_0^\pi\cos^2x\thinspace dx=\frac12\times\pi=\frac\pi2$ (average × width).
5. $2I=\frac{\pi^2}2$, so $I=\frac{\pi^2}4$.

**Answer: (B).** *Check:* the average of $x$ is $\frac\pi2$ and the average of $\cos^2x$ is $\frac12$. Here $\cos^2x$ is symmetric about the middle, so the averages can be multiplied: $\frac\pi2\cdot\frac12\cdot\pi=\frac{\pi^2}4$. ✓ *Common mistake:* (C) is $2I$, the division by 2 forgotten.

**49.** *Type:* hidden modulus. *Method, and why:* $\sqrt{1-\sin^2x}=\sqrt{\cos^2x}$, and the root of a square is the *modulus*: $\lvert\cos x\rvert$. The cosine changes sign at $\frac\pi2$, inside the range, so cut there.

1. On $[0,\frac\pi2]$: $\lvert\cos x\rvert=\cos x$, and $\left[\sin x\right]_0^{\pi/2}=1$.
2. On $[\frac\pi2,\pi]$: $\cos x$ is negative, so $\lvert\cos x\rvert=-\cos x$, and $\left[-\sin x\right]_{\pi/2}^\pi=0+1=1$.
3. Total $=2$.

**Answer: 2.** *Check:* a square root is never negative, and here it is not zero all the time, so the integral must be positive. ✓ *Common mistake:* writing $\sqrt{\cos^2x}=\cos x$ gives 0.

**50.** *Type:* Fourier coefficients of a half-wave rectified sine. *Method, and why:* *the idea:* $a_1$ measures how much $\cos t$ is in the signal, and $b_1$ how much $\sin t$. The signal is 0 on $(\pi,2\pi)$, so integrate only from 0 to $\pi$.

1. $a_1=\frac1\pi\int_0^\pi A\sin t\cos t\thinspace dt=\frac A{2\pi}\int_0^\pi\sin2t\thinspace dt$.
2. $\int_0^\pi\sin2t\thinspace dt$ covers one full period of $\sin2t$, so it is 0. Hence $a_1=0$.
3. $b_1=\frac1\pi\int_0^\pi A\sin t\cdot\sin t\thinspace dt=\frac A\pi\int_0^\pi\sin^2t\thinspace dt=\frac A\pi\cdot\frac\pi2=\frac A2$.

**Answer: (D).** *Check:* write the signal as $\frac A2\sin t+\frac A2\lvert\sin t\rvert$. The second part has period $\pi$, so it holds only even harmonics. The first harmonic is just $\frac A2\sin t$. ✓ *Common mistake:* (C) $\frac A\pi$ is the average value $a_0$, not $b_1$.

**51.** *Type:* limit of a sum that is really an integral. *Method, and why:* each term goes to 0, but the number of terms grows, so we cannot say "0". Take out $\frac1n$ and the sum becomes thin rectangles of width $\frac1n$.

1. Divide top and bottom by $n$: $\frac1{n+k}=\frac1n\cdot\frac1{1+\frac kn}$.
2. Put $x=\frac kn$ and $dx=\frac1n$. The function is $\frac1{1+x}$.
3. Limits: $k=1$ gives $x=\frac1n\to0$. The last $k=2n$ gives $x=2$.
4. The limit is $\int_0^2\frac{dx}{1+x}=\left[\ln(1+x)\right]_0^2=\ln3$.

**Answer: (C) $\ln3$.** *Check:* for $n=1$ the sum is $\frac12+\frac13=0.83$. For $n=2$ it is $\frac13+\frac14+\frac15+\frac16=0.95$. It is climbing towards $\ln3=1.10$ and is already above $\ln2=0.69$. ✓ *Common mistake:* (B) takes the top limit as 1. That is right only when the sum stops at $k=n$.

**52.** *Type:* $\frac{\sin at}t$ over the whole line. *Method, and why:* the known result is $\int_{-\infty}^\infty\frac{\sin at}t\thinspace dt=\pi$ for every $a>0$. Our integrand has an extra cosine, so change the product into a sum of sines first.

1. $\sin A\cos B=\frac12\left[\sin(A+B)+\sin(A-B)\right]$ with $A=4\pi t$, $B=2\pi t$ gives $\frac12\left[\sin6\pi t+\sin2\pi t\right]$.
2. Collect the constants: $\frac{12}{4\pi}\cdot\frac12=\frac3{2\pi}$.
3. The integral is $\frac3{2\pi}\int_{-\infty}^\infty\left(\frac{\sin6\pi t}t+\frac{\sin2\pi t}t\right)dt$.
4. Each part is $\pi$: $\frac3{2\pi}(\pi+\pi)=3$.

**Answer: 3.** *Check:* by Fourier transform. $\frac{\sin4\pi t}{4\pi t}$ has the transform $\frac14$ for $\vert f\vert<2$ and 0 outside. Multiplying by $\cos2\pi t$ and integrating reads this at $f=1$, which is inside. So the value is $12\times\frac14=3$. ✓ *Common mistake:* thinking the value depends on $a$ and writing $6\pi$ or $2\pi$ into the answer. For $a>0$ it is always $\pi$.

**53.** *Type:* probability from a density with an unknown constant. *Method, and why:* a probability is (area wanted) ÷ (total area). The constant $k$ is in both, so it cancels and there is no need to find it.

1. $\int\frac{dx}{1+x^2}=\tan^{-1}x$.
2. Total area without $k$: $\tan^{-1}1-\tan^{-1}0=\frac\pi4$.
3. Area up to $\frac1{\sqrt3}$: $\tan^{-1}\frac1{\sqrt3}=\frac\pi6$.
4. $P=\frac{\pi/6}{\pi/4}=\frac46=0.67$.

**Answer: 0.67.** *Check:* $\frac1{\sqrt3}=0.577$ is 57.7% of the range. The density is higher at the left, so the probability must be a bit more than 0.577. ✓ *Common mistake:* answering $\frac\pi6=0.52$, which forgets to divide by the total area.

**54.** *Type:* hidden blow-up inside the limits. *Method, and why:* before using any formula, ask where the integrand is infinite. $\frac1{x^2}$ is infinite at $x=0$, which is inside $[-1,1]$. So the integral must be cut at 0, and each half must exist by itself.

1. Right half, with a small gap $\epsilon$: $\int_\epsilon^1x^{-2}\thinspace dx=\left[-\frac1x\right]_\epsilon^1=-1+\frac1\epsilon$.
2. As $\epsilon\to0$, $\frac1\epsilon\to\infty$. So the right half has no finite value.
3. One bad half is enough. The whole integral does not converge.

**Answer: (D).** *Check:* the $p$-test at a finite point: $\frac1{x^p}$ converges only for $p<1$. Here $p=2$. ✓ *Common mistake:* putting the limits in blindly gives $\left[-\frac1x\right]_{-1}^1=-1-1=-2$, option (C). A positive integrand cannot give a negative area, and that warns you.

**55.** *Type:* find a function from its integral. *Method, and why:* differentiating undoes the integral: $\frac d{dx}\int_0^xf(t)\thinspace dt=f(x)$. This is allowed because $f$ is continuous.

1. Differentiate the right side with the product rule: $f(x)=2x\sin(\pi x)+x^2\cdot\pi\cos(\pi x)$. The $\pi$ comes from the chain rule.
2. At $x=1$: $\sin\pi=0$ and $\cos\pi=-1$.
3. $f(1)=0+\pi(-1)=-3.14$.

**Answer: −3.14.** *Check:* with $F(x)=x^2\sin\pi x$, $\frac{F(1.01)-F(0.99)}{0.02}=\frac{-0.03204-0.03079}{0.02}=-3.14$. ✓ *Common mistake:* putting $x=1$ before differentiating. That gives 0, which is the integral up to 1, not $f(1)$. Forgetting the $\pi$ of the chain rule gives $-1$.

**56.** *Type:* area between two curves. *Method, and why:* find the crossings, decide which curve is on top, and integrate top minus bottom. The line is $y=3-x$.

1. Crossings: $x^2+1=3-x$ gives $x^2+x-2=0$, so $(x+2)(x-1)=0$ and $x=-2,1$.
2. Which is on top? At $x=0$ the line is at 3 and the parabola at 1. The line is on top.
3. Area $=\int_{-2}^1\left[(3-x)-(x^2+1)\right]dx=\int_{-2}^1(2-x-x^2)\thinspace dx$.
4. $\left[2x-\frac{x^2}2-\frac{x^3}3\right]_{-2}^1$: at $1$ it is $2-\frac12-\frac13=\frac76$. At $-2$ it is $-4-2+\frac83=-\frac{10}3$.
5. Area $=\frac76+\frac{10}3=\frac{27}6=\frac92$.

**Answer: (B) $9/2$.** *Check:* three points on the gap $2-x-x^2$: ends 0 and 0, middle ($x=-0.5$) $2.25$. $\frac36(4\times2.25)=4.5$, exact for a quadratic. ✓ *Common mistake:* (D) $\frac76$ is the area from 0 to 1 only. The region also goes left to $-2$.

**57.** *Type:* energy of a two-sided exponential. *Method, and why:* *the idea:* energy $=\int_{-\infty}^\infty\vert x(t)\vert^2\thinspace dt$. The signal is even, so double the right side, where $\vert t\vert=t$ and the modulus disappears.

1. Square: $\left(e^{-3\vert t\vert}\right)^2=e^{-6\vert t\vert}$. Squaring doubles the exponent.
2. Energy $=2\int_0^\infty e^{-6t}\thinspace dt=2\times\frac16=\frac13$.

**Answer: (B) $\frac13$.** *Check:* the plain area of the signal is $2\times\frac13=\frac23$. The signal is never above 1, so squaring makes it smaller. The energy must be below $\frac23$. ✓ *Common mistake:* (C) $\frac23$ forgets to square. (A) $\frac16$ counts only one side.

**58.** *Type:* $\frac{\sin at}t$ over the whole line. *Method, and why:* use $\int_{-\infty}^\infty\frac{\sin u}u\thinspace du=\pi$. A substitution shows that the $2\pi$ inside the sine does not matter.

1. Put $u=2\pi t$, so $du=2\pi\thinspace dt$ and $\frac{dt}t=\frac{du}u$. The $2\pi$ cancels. The limits stay $\pm\infty$.
2. $\int_{-\infty}^\infty\frac{\sin2\pi t}{\pi t}\thinspace dt=\frac1\pi\int_{-\infty}^\infty\frac{\sin u}u\thinspace du=\frac1\pi\cdot\pi=1$.
3. Multiply by the 2 outside: $2$.

**Answer: (D) 2.** *Check:* the Fourier transform of $\frac{\sin2\pi t}{\pi t}$ is 1 for $\vert f\vert<1$. The area under a signal is its transform at $f=0$, which is 1. Times 2 is 2. ✓ *Common mistake:* (C) 1 forgets the factor 2 in front.

**59.** *Type:* RMS of a pulse wave. *Method, and why:* square, average, root. The pieces are flat, so each one gives height$^2$ × (fraction of the period).

1. $10^2\times0.2=20$.
2. $(-5)^2\times0.4=10$. The sign disappears in the square.
3. The remaining 40% has 0 volts and gives 0.
4. Mean square $=30$. RMS $=\sqrt{30}=5.48$ V.

**Answer: 5.48.** *Check:* the RMS must be between 0 and the largest size, 10. ✓ *Common mistake:* averaging first. The average is $10(0.2)-5(0.4)=0$, but the wave still heats a resistor, so its RMS is not 0. Also, do not leave out the zero part from the period. Dividing by 0.6 would give 7.07.

**60.** *Type:* area of a family of curves, MSQ. *Method, and why:* the curve is the same in all four quadrants, because only $\vert x_1\vert$ and $\vert x_2\vert$ appear. For $p=1$, $2$ and $\infty$ it is a known shape, so geometry is enough. The general area is $4\int_0^1(1-x^p)^{1/p}\thinspace dx$.

1. (A) **True.** $p=2$: $x_1^2+x_2^2=1$ is a circle of radius 1, area $\pi$.
2. (B) **True.** For very large $p$ and $\vert x_1\vert<1$, $\vert x_1\vert^p$ is almost 0. So $\vert x_2\vert$ must be almost 1. The curve becomes the square with sides $x_1=\pm1$, $x_2=\pm1$. Its area is $2\times2=4$.
3. (C) **False.** Take $p=\frac12$: the area is $4\int_0^1(1-\sqrt x)^2\thinspace dx=4\left(1-\frac43+\frac12\right)=\frac23$, already less than 1. For smaller $p$ the curve hugs the axes more, and the area goes to 0.
4. (D) **True.** $p=1$: $\vert x_1\vert+\vert x_2\vert=1$ is a diamond with corners $(\pm1,0)$ and $(0,\pm1)$. It is four triangles of area $\frac12$, total 2.

**Answer: (A), (B), (D).** *Check:* the area grows with $p$: $0\to\frac23\to2\to\pi\to4$ for $p\to0,\frac12,1,2,\infty$. The value 1 in (C) breaks this pattern, since $\frac23$ at $p=\frac12$ is already smaller. ✓

**61.** *Type:* scaled impulse. *Method, and why:* *the idea:* $\delta$ picks a value, but only when its argument is exactly "$t-t_0$". With $2t$ inside, substitute so that the 2 is handled correctly: $\delta(at)=\frac1{\vert a\vert}\delta(t)$.

1. Put $u=2t-4$, so $dt=\frac{du}2$ and $t=\frac{u+4}2$. Limits: $t=0\to u=-4$ and $t=5\to u=6$.
2. The integral is $\frac12\int_{-4}^6\left(t^2+1\right)\delta(u)\thinspace du$. The impulse is at $u=0$, which is inside.
3. At $u=0$, $t=2$, so $t^2+1=5$.
4. The value is $\frac12\times5=2.5$.

**Answer: 2.5.** *Check:* a pulse squeezed to half its width has half its area. So the impulse $\delta(2t-4)$ has strength $\frac12$. ✓ *Common mistake:* answering 5, which forgets the $\frac12$. Also always check that the impulse point lies inside the limits. If not, the answer is 0.

**62.** *Type:* step function inside an integral. *Method, and why:* $[x]$ is constant between integers, so cut at 1 and 2. On each piece the step is a plain number and comes out.

1. $[0,1)$: $[x]=0$, so the piece is 0.
2. $[1,2)$: $[x]=1$, so $\int_1^2x\thinspace dx=\frac{4-1}2=1.5$.
3. $[2,3)$: $[x]=2$, so $2\int_2^3x\thinspace dx=2\cdot\frac{9-4}2=5$.
4. Total $=6.5$.

**Answer: 6.5.** *Check:* $x-1<[x]\le x$, so the answer lies between $\int_0^3x(x-1)\thinspace dx=4.5$ and $\int_0^3x^2\thinspace dx=9$. ✓ *Common mistake:* using the right-end values 1, 2, 3 for the steps gives $0.5+3+7.5=11$, above the upper bound 9.

**63.** *Type:* powers of sine and cosine with different angles. *Method, and why:* the angles are $3\theta$ and $6\theta$. First bring them to one angle with $\sin6\theta=2\sin3\theta\cos3\theta$. Then the sine has an odd power, so peel one sine off for the substitution $u=\cos3\theta$.

1. $\sin^36\theta=8\sin^33\theta\cos^33\theta$. The integrand becomes $8\cos^73\theta\sin^33\theta$.
2. $u=\cos3\theta$ gives $du=-3\sin3\theta\thinspace d\theta$, so $\sin3\theta\thinspace d\theta=-\frac{du}3$.
3. The other two sines: $\sin^23\theta=1-u^2$.
4. Limits: $\theta=0\to u=1$, and $\theta=\frac\pi6\to u=\cos\frac\pi2=0$.
5. The integral is $-\frac83\int_1^0u^7(1-u^2)\thinspace du=\frac83\int_0^1(u^7-u^9)\thinspace du$.
6. $\frac83\left(\frac18-\frac1{10}\right)=\frac83\cdot\frac1{40}=\frac1{15}$.

**Answer: (B) $1/15$.** *Check:* the integrand is between 0 and 1 and the width is $\frac\pi6=0.52$. So the value is positive and below 0.52, which leaves only $\frac1{15}$. ✓ This size test alone solves the MCQ in ten seconds. *Common mistake:* (D) $\frac83$ is only the constant in front.

**64.** *Type:* arc length. *Method, and why:* length $=\int\sqrt{1+(y')^2}\thinspace dx$. GATE chooses curves for which $1+(y')^2$ is a perfect square, so find $y'$ and look for it.

1. $y=\ln(\sec x)$ gives $y'=\frac{\sec x\tan x}{\sec x}=\tan x$.
2. $1+\tan^2x=\sec^2x$. The root is $\sec x$, which is positive on $[0,\frac\pi4]$.
3. Length $=\int_0^{\pi/4}\sec x\thinspace dx=\left[\ln(\sec x+\tan x)\right]_0^{\pi/4}$.
4. At $\frac\pi4$: $\ln(\sqrt2+1)$. At 0: $\ln(1+0)=0$.

**Answer: (B) $\ln(1+\sqrt2)\approx0.881$.** *Check:* the straight line from $(0,0)$ to $\left(\frac\pi4,\ln\sqrt2\right)$ has length $\sqrt{0.785^2+0.347^2}=0.858$. A curve must be a little longer. ✓ (A) $0.35$ and (D) $0.41$ are too short, and (C) 1 is too long for such a gentle curve. *Common mistake:* (A) is the height reached by the curve, not its length.

**65.** *Type:* volume by slicing. *Method, and why:* cut the water into thin horizontal discs. Each disc has volume $\pi r^2\thinspace dy$, so we need $r^2$ in terms of the height $y$ from the bottom. The whole-sphere formula cannot be used, because the bowl is only partly filled.

1. The centre of the sphere is 13 m above the lowest point. A disc at height $y$ is $13-y$ below the centre.
2. Pythagoras: $r^2=13^2-(13-y)^2=169-(169-26y+y^2)=26y-y^2$.
3. $V=\pi\int_0^6(26y-y^2)\thinspace dy=\pi\left[13y^2-\frac{y^3}3\right]_0^6$.
4. $=\pi(468-72)=396\pi$ m³.

**Answer: (C) $396\pi$.** *Check:* the cap formula $\frac{\pi h^2(3R-h)}3=\frac{\pi\cdot36\cdot33}3=396\pi$. ✓ *Common mistake:* (D) $468\pi$ drops the $-y^2$ term.

**66.** *Type:* area, choose the strips. *Method, and why:* $y^2=x$ opens to the right. Vertical strips would need two pieces, because the bottom curve changes at $x=1$. Horizontal strips always run from the parabola to the line, so integrate with respect to $y$, right minus left.

1. Write both as $x$ in terms of $y$: $x=y^2$ and $x=y+2$.
2. Crossings: $y^2=y+2$ gives $(y-2)(y+1)=0$, so $y=-1$ and $y=2$.
3. Which is on the right? At $y=0$ the line is at $x=2$ and the parabola at $x=0$. The line is on the right.
4. Area $=\int_{-1}^2(y+2-y^2)\thinspace dy=\left[\frac{y^2}2+2y-\frac{y^3}3\right]_{-1}^2$.
5. At 2: $2+4-\frac83=\frac{10}3$. At $-1$: $\frac12-2+\frac13=-\frac76$. The difference is $\frac{10}3+\frac76=4.5$.

**Answer: 4.5.** *Check:* three points on the gap $y+2-y^2$: ends 0 and 0, middle ($y=0.5$) $2.25$. $\frac36(9)=4.5$. ✓ *Common mistake:* integrating $\sqrt x-(x-2)$ from $x=1$ to $4$ only. That misses the part of the region left of $x=1$.

**67.** *Type:* density with two sides. *Method, and why:* *the idea:* total area under a density is 1. The step functions split the line: the first term lives on $x>0$ and the second on $x<0$. Find the right area first, and what is left belongs to the left side.

1. Right area: $\int_0^\infty\frac32e^{-3x}\thinspace dx=\frac32\cdot\frac13=\frac12$.
2. Left area: $\int_{-\infty}^0ae^{4x}\thinspace dx=a\left[\frac{e^{4x}}4\right]_{-\infty}^0=\frac a4$. At $-\infty$, $e^{4x}\to0$.
3. $\frac12+\frac a4=1$ gives $a=2$.
4. $\text{Prob}\lbrace X\le0\rbrace$ is the left area: $\frac24=\frac12$.

**Answer: (A) $2,\ \frac12$.** *Check:* for the other options, $a=4$ gives a left area of 1 and a total of 1.5, impossible. (C) has $a=2$ but a probability of $\frac14$, while the left area is $\frac12$. ✓

**68.** *Type:* integral of an inverse function. *Method, and why:* by parts with the hidden 1. We know the derivative of $\tan^{-1}x$, not its integral, so it must be $u$.

1. $u=\tan^{-1}x$, $dv=dx$. Then $du=\frac{dx}{1+x^2}$ and $v=x$.
2. $\left[x\tan^{-1}x\right]_0^1-\int_0^1\frac x{1+x^2}\thinspace dx$.
3. The first part is $1\cdot\frac\pi4-0=0.7854$.
4. In the second part the top is half the derivative of the bottom: $\frac12\left[\ln(1+x^2)\right]_0^1=\frac12\ln2=0.3466$.
5. $0.7854-0.3466=0.439$.

**Answer: 0.439.** *Check:* three points in radian mode: $\tan^{-1}0.5=0.4636$, so $\frac16(0+1.8546+0.7854)=0.440$. ✓ *Common mistake:* working in degrees gives $45-0.35$. The integral formulas are true only in radians.

**69.** *Type:* RMS of a clipped sine. *Method, and why:* RMS uses the square, and one half-cycle ($0$ to $\pi$) is a full period of the rectified wave. The clipped wave has three pieces, so integrate its square piece by piece. By symmetry the two sine pieces are equal.

1. Full wave: the average of $\sin^2$ is $\frac12$, so its mean square is $\frac{V_m^2}2$.
2. Clipped, sine piece from 0 to $\frac\pi4$: $\int_0^{\pi/4}\sin^2\theta\thinspace d\theta=\left[\frac\theta2-\frac{\sin2\theta}4\right]_0^{\pi/4}=\frac\pi8-\frac14$. Two of them give $\frac\pi4-\frac12$.
3. Flat piece from $\frac\pi4$ to $\frac{3\pi}4$: height$^2=0.707^2=\frac12$, width $\frac\pi2$, giving $\frac\pi4$.
4. Sum $=\frac\pi2-\frac12$. Divide by the period $\pi$: mean square $=V_m^2\left(\frac12-\frac1{2\pi}\right)=0.3408V_m^2$.
5. Ratio of RMS values $=\sqrt{\frac{0.5}{0.3408}}=1.21$.

**Answer: 1.21.** *Check:* clipping removes the top, so the clipped RMS is smaller and the ratio must be above 1. The clipped RMS is $0.584V_m$, below its flat top $0.707V_m$. ✓ *Common mistake:* giving the ratio of mean squares, 1.47. Take the root at the end.

**70.** *Type:* $e^x\left(f+f'\right)$. *Method, and why:* each half alone ($\frac{e^x}x$) has no simple antiderivative, so do not split them. Look for a function and its own derivative: if $f=\frac1x$ then $f'=-\frac1{x^2}$. The rule is $\int e^x(f+f')\thinspace dx=e^xf$, because the product rule gives $(e^xf)'=e^xf+e^xf'$.

1. Match: $f(x)=\frac1x$, $f'(x)=-\frac1{x^2}$. The bracket is exactly $f+f'$.
2. The integral is $e^x\cdot\frac1x+C$.

**Answer: (C).** *Check:* quotient rule: $\left(\frac{e^x}x\right)'=\frac{xe^x-e^x}{x^2}=e^x\left(\frac1x-\frac1{x^2}\right)$. ✓ At $x=1$ the integrand is 0. The slope of (A), $\frac{e^x(x-2)}{x^3}$, is $-e$ there, and the slope of (B), $e^x\left(\ln x+\frac1x\right)$, is $e$, so both fail. (D) has the wrong sign.

**71.** *Type:* even powers of cosine over a full period. *Method, and why:* for even powers, the four quarters of the full circle all have the same area. So take $4\int_0^{\pi/2}$ and use Wallis. Expanding $\cos^6x$ by identities is much longer.

1. $\int_0^{\pi/2}\cos^6x\thinspace dx=\frac{5\cdot3\cdot1}{6\cdot4\cdot2}\cdot\frac\pi2=\frac5{16}\cdot\frac\pi2=\frac{5\pi}{32}$. Times 4: $\frac{5\pi}8$.
2. $\int_0^{\pi/2}\cos^4x\thinspace dx=\frac{3\cdot1}{4\cdot2}\cdot\frac\pi2=\frac{3\pi}{16}$. Times 4: $\frac{3\pi}4$.
3. Sum: $\frac{5\pi}8+\frac{6\pi}8=\frac{11\pi}8$.

**Answer: (C).** *Check:* the averages must go down with the power: $\cos^2$ has $\frac12$, $\cos^4$ has $\frac38$, $\cos^6$ has $\frac5{16}$. Average × width: $\left(\frac38+\frac5{16}\right)2\pi=\frac{11\pi}8$. ✓ *Common mistake:* (B) $\frac{5\pi}8$ is only the $\cos^6$ part.

**72.** *Type:* King's rule with limits $a$ to $b$. *Method, and why:* the flip for limits $a$ to $b$ is $x\to a+b-x$. Here $a+b=7$, and $7-x$ is already in the integrand. That is the sign to use this rule.

1. $I=\int_2^5\frac{\sqrt x}{\sqrt x+\sqrt{7-x}}\thinspace dx$.
2. Flip $x\to7-x$: $I=\int_2^5\frac{\sqrt{7-x}}{\sqrt{7-x}+\sqrt x}\thinspace dx$. The limits stay the same.
3. Add: $2I=\int_2^51\thinspace dx=3$.
4. $I=\frac32$.

**Answer: (B) $\frac32$.** *Check:* at the middle, $x=3.5$, the two roots are equal and the integrand is $\frac12$. Average $\frac12$ × width $3=1.5$. ✓ *Common mistake:* (C) 3 forgets to halve. (D) $\frac72$ uses $a+b$ in place of the width $b-a$.

**73.** *Type:* mean of $\vert X\vert$ for a Gaussian. *Method, and why:* *the idea:* $E[\vert X\vert]=\int\vert x\vert f(x)\thinspace dx$ with $f(x)=\frac1{\sqrt{2\pi}}e^{-x^2/2}$. The integrand is even, so double the right half. The factor $x$ then makes a substitution work.

1. $E[\vert X\vert]=\frac2{\sqrt{2\pi}}\int_0^\infty xe^{-x^2/2}\thinspace dx$.
2. $u=\frac{x^2}2$ gives $du=x\thinspace dx$. The limits stay 0 and $\infty$. So $\int_0^\infty e^{-u}\thinspace du=1$.
3. $E[\vert X\vert]=\frac2{\sqrt{2\pi}}=\sqrt{\frac2\pi}=0.798$.

**Answer: 0.798.** *Check:* $E[X^2]=1$, and the mean size is never above the RMS size, so the answer must be at most 1. ✓ *Common mistake:* answering 0, which is $E[X]$. The modulus stops the two sides from cancelling.

**74.** *Type:* maximum of an integral function. *Method, and why:* a maximum needs $f'=0$ with a sign change from + to −. The fundamental theorem gives $f'$ without integrating. We integrate only at the end, to get the value.

1. $f'(x)=x^2-4x+3=(x-1)(x-3)$. It is zero at $x=1$ and $x=3$.
2. Signs: $x<1$ is $+$, between 1 and 3 is $-$, $x>3$ is $+$. So $x=1$ is the maximum and $x=3$ the minimum.
3. $f(1)=\int_0^1(t^2-4t+3)\thinspace dt=\frac13-2+3=\frac43=1.33$.

**Answer: 1.33.** *Check:* second derivative $f''(x)=2x-4$. At $x=1$ it is $-2<0$, so this is a maximum. ✓ *Common mistake:* answering $x=1$ (the place, not the value), or using $x=3$, where $f(3)=9-18+9=0$ is the local minimum.

**75.** *Type:* density with two unknowns. *Method, and why:* two unknowns need two equations. One is always there: total area is 1. The other is the given mean, $\int xf(x)\thinspace dx=\frac23$.

1. Total area: $\int_0^1(a+bx)\thinspace dx=a+\frac b2=1$.
2. Mean: $\int_0^1(ax+bx^2)\thinspace dx=\frac a2+\frac b3=\frac23$.
3. From the first, $a=1-\frac b2$. Put it in the second: $\frac12-\frac b4+\frac b3=\frac23$, so $\frac b{12}=\frac16$ and $b=2$, $a=0$.
4. $f(x)=2x$. $\Pr[X<0.5]=\int_0^{0.5}2x\thinspace dx=\left[x^2\right]_0^{0.5}=0.25$.

**Answer: 0.25.** *Check:* the mean $\frac23$ is above the middle 0.5, so most of the probability is on the right. The left half must have less than 0.5. ✓ *Common mistake:* forgetting the extra $x$ in the mean integral.

**76.** *Type:* volume about the $y$-axis. *Method, and why:* the region is described with $x$ and $dx$, but it turns about the $y$-axis. Shells fit this: a thin vertical strip makes a tube of radius $x$, height $y$ and thickness $dx$. Unrolled, its volume is $2\pi x\cdot y\cdot dx$. No need to solve for $x$.

1. Radius $x$, height $x^2$, $x$ from 0 to 1.
2. $V=2\pi\int_0^1x\cdot x^2\thinspace dx=2\pi\left[\frac{x^4}4\right]_0^1=\frac\pi2=1.57$.

**Answer: 1.57.** *Check:* with washers: at height $y$, the outer radius is 1 and the inner radius is $\sqrt y$. $\pi\int_0^1(1-y)\thinspace dy=\frac\pi2$. ✓ *Common mistake:* using discs $\pi\int_0^1y^2\thinspace dx=\frac\pi5=0.63$. That is the volume about the $x$-axis.

**77.** *Type:* variance from a density. *Method, and why:* *the idea:* variance $=E[X^2]-(E[X])^2$. The density is even, so the mean is 0 and only $E[X^2]$ is left. On the right half the modulus disappears, and $\int_0^\infty x^ne^{-x}\thinspace dx=n!$ finishes it.

1. $E[X]=\int x\cdot\frac12\vert x\vert e^{-\vert x\vert}\thinspace dx$ has an odd integrand, so it is 0.
2. $E[X^2]=2\int_0^\infty x^2\cdot\frac12xe^{-x}\thinspace dx=\int_0^\infty x^3e^{-x}\thinspace dx$.
3. $=3!=6$, so the variance is $6-0=6$.

**Answer: 6.** *Check:* the total area is $2\int_0^\infty\frac12xe^{-x}\thinspace dx=1!=1$, so this is a proper density. ✓ *Common mistake:* using $4!=24$. $\Gamma(4)$ is $3!$, not $4!$. Forgetting the $\vert x\vert$ in the density gives $\int x^2e^{-x}\thinspace dx=2$.

**78.** *Type:* convergence, MSQ. *Method, and why:* only two things can go wrong: the integrand blows up, or the range is infinite. At a finite point compare with $\frac1{(\text{distance})^p}$, which converges for $p<1$. At infinity compare with $\frac1{x^p}$, which converges for $p>1$.

1. (A) **Converges.** $\ln x\to-\infty$ at 0, but slowly. $\left[x\ln x-x\right]_0^1=(0-1)-0=-1$, because $x\ln x\to0$ as $x\to0$.
2. (B) **Converges.** The trouble is at $x=1$. $\sqrt{1-x^2}=\sqrt{1-x}\sqrt{1+x}$, so near 1 the integrand behaves like $\frac1{\sqrt{1-x}}$ with $p=\frac12<1$. The value is $\sin^{-1}1=\frac\pi2$.
3. (C) **Diverges.** For large $x$, $\frac x{1+x^2}\approx\frac1x$, so $p=1$, which is not more than 1. Exactly: $\frac12\ln(1+x^2)\to\infty$.
4. (D) **Converges.** $0\le\sin^2x\le1$, so the integrand is between 0 and $\frac1{x^2}$, and $\int_1^\infty\frac{dx}{x^2}=1$. A positive integrand under a convergent one also converges.

**Answer: (A), (B), (D).** *Check:* for (C), "the integrand goes to 0" is not enough. $\frac1x$ also goes to 0, and its area is infinite. ✓ *Common mistake:* rejecting (A) and (B) only because the integrand is infinite at an end. How fast it blows up is what matters.

**79.** *Type:* area on a sphere. *Method, and why:* cut the cap into thin rings, one for each latitude $\phi$. A ring has radius $R\cos\phi$ and width $R\thinspace d\phi$ (arc length along the surface). A flat-disc formula cannot be used, because the cap is curved.

1. Ring area $=2\pi(R\cos\phi)\cdot R\thinspace d\phi=2\pi R^2\cos\phi\thinspace d\phi$.
2. The cap goes from $\phi=60^\circ$ to the pole at $\phi=90^\circ$, that is $\frac\pi3$ to $\frac\pi2$.
3. Area $=2\pi R^2\left[\sin\phi\right]_{\pi/3}^{\pi/2}=2\pi R^2\left(1-\frac{\sqrt3}2\right)$.
4. $=(2-\sqrt3)\pi R^2$.

**Answer: (A).** *Check:* the value is $0.842R^2$. The flat disc inside the $60^\circ$ circle has radius $\frac R2$ and area $\frac{\pi R^2}4=0.785R^2$. The curved cap must be slightly bigger. ✓ (B) $0.65R^2$ and (D) $1.04R^2$, (C) $2.09R^2$ do not fit. *Common mistake:* measuring the angle from the pole and using $60^\circ$. The cap covers only $30^\circ$ from the pole.

**80.** *Type:* limits $-a$ to $a$, several terms. *Method, and why:* do not integrate anything yet. Test each term for odd or even. Odd terms vanish.

1. $x^3$ is odd. $x\cos x$ is odd × even = odd. $\sin^5x$ is an odd power of an odd function, so it is odd. All three give 0.
2. Only the 1 is left: $\int_{-\pi/2}^{\pi/2}1\thinspace dx=\frac\pi2-\left(-\frac\pi2\right)=\pi$.

**Answer: (C) $\pi$.** *Check:* the average of the integrand over $x$ and $-x$ is exactly 1, and the width is $\pi$. ✓ *Common mistake:* (A) 0 comes from calling the whole integrand odd. The constant 1 is even.

## Level 4: Mixed test

**81.** *Type:* find an unknown function from one integral. *Method, and why:* one equation normally cannot fix a whole function. So something special must happen: the integral must turn into "a square has integral 0". Complete the square in $f$ to see it.

1. $f(x-f)=xf-f^2=\frac{x^2}4-\left(f-\frac x2\right)^2$. (Expand the right side to confirm: $\frac{x^2}4-f^2+xf-\frac{x^2}4$.)
2. Integrate from 0 to 2: $\int_0^2\frac{x^2}4\thinspace dx=\frac14\cdot\frac83=\frac23$.
3. The given equation becomes $\frac23-\int_0^2\left(f-\frac x2\right)^2dx=\frac23$, so $\int_0^2\left(f-\frac x2\right)^2dx=0$.
4. A square is never negative, and $f$ is continuous. If the square were positive at any point, it would be positive nearby too, and the integral would be positive. So it is 0 everywhere, and $f(x)=\frac x2$.
5. $f(1)=\frac12$.

**Answer: (C) $1/2$.** *Check:* put $f=\frac x2$ back: $\int_0^2\frac x2\cdot\frac x2\thinspace dx=\frac23$. ✓ *Common mistake:* guessing $f(x)=x$, option (A). Then $x-f=0$ and the integral is 0, not $\frac23$.

**82.** *Type:* periodic integrand over many periods. *Method, and why:* the modulus folds the negative half up, so $\lvert\cos x\rvert$ has period $\pi$, not $2\pi$. Find the area of one period and multiply by the number of periods.

1. One period: $\int_0^\pi\lvert\cos x\rvert\thinspace dx=2$ (as in question 49: $1+1$).
2. Number of periods: $\frac{10\pi}\pi=10$.
3. Total $=10\times2=20$.

**Answer: 20.** *Check:* the average of $\lvert\cos x\rvert$ is $\frac2\pi=0.637$. Times the width $10\pi=31.4$ gives 20. ✓ *Common mistake:* counting only 5 periods of $2\pi$ with area 2 each gives 10. One period of $2\pi$ has area 4. Dropping the modulus gives 0.

**83.** *Type:* 0 to $\infty$ with a strange power. *Method, and why:* a power like 2026 cannot be integrated directly, so it must cancel. For limits 0 to $\infty$ the matching flip is $x\to\frac1x$: it swaps the ends 0 and $\infty$. Then add the two forms, as in King's rule.

1. Let $I=\int_0^\infty\frac{x^n}{(1+x^n)(1+x^2)}\thinspace dx$ with $n=2026$.
2. Put $x=\frac1t$, $dx=-\frac{dt}{t^2}$. The limits $0,\infty$ become $\infty,0$, and the minus sign turns them back.
3. Change each part: $\frac{x^n}{1+x^n}=\frac{1/t^n}{1+1/t^n}=\frac1{t^n+1}$, and $\frac1{1+x^2}\cdot\frac1{t^2}=\frac1{t^2+1}$.
4. So $I=\int_0^\infty\frac{dt}{(1+t^n)(1+t^2)}$. The letter does not matter, so call it $x$ again.
5. Add the two forms: the tops give $x^n+1$, which cancels. $2I=\int_0^\infty\frac{dx}{1+x^2}=\frac\pi2$, so $I=\frac\pi4$.
6. With the $\frac1\pi$ in front: $\frac14=0.25$.

**Answer: 0.25.** *Check:* for a huge power, $\frac{x^n}{1+x^n}$ is almost 0 for $x<1$ and almost 1 for $x>1$. So $I\approx\int_1^\infty\frac{dx}{1+x^2}=\frac\pi2-\frac\pi4=\frac\pi4$. ✓ *Common mistake:* entering $\frac\pi4=0.79$ and forgetting the $\frac1\pi$.

**84.** *Type:* hidden blow-up. *Method, and why:* first look for a point where the bottom is zero. $(x-1)^2=0$ at $x=1$, inside $[0,2]$. So use the $p$-test before any formula.

1. Near $x=1$ the integrand is $\frac1{(\text{distance})^2}$, so $p=2$. At a finite point we need $p<1$. It fails.
2. To see it: $\int_{1+\epsilon}^2\frac{dx}{(x-1)^2}=\left[-\frac1{x-1}\right]_{1+\epsilon}^2=-1+\frac1\epsilon\to\infty$.

**Answer: (D).** *Check:* the integrand is positive, so $-2$ and $0$ are impossible in any case. ✓ *Common mistake:* (A) $-2$ comes from putting the limits in without looking: $-\frac11+\frac1{-1}=-2$.

**85.** *Type:* bounds of an integral, MSQ. *Method, and why:* if $m\le f\le M$ on an interval of length $L$, then $mL\le\int f\le ML$: the area lies between a short box and a tall box. Here $L=8-2=6$. To kill an option, one example is enough. Use the constant $f=1$, where $m=M=1$ and the integral is 6.

1. The sure fact: $6m\le\int_2^8f\thinspace dx\le6M$. Since $f\ge0$, both $m\ge0$ and $M\ge0$.
2. (A) **Guaranteed.** $5m\le6m$ because $m\ge0$, and $6M\le7M$ because $M\ge0$. So $5m\le\int\le7M$ always holds.
3. (B) **Not guaranteed.** With $f=1$ the upper bound says $6\le5$, false.
4. (C) **Not guaranteed.** With $f=1$ the lower bound says $7\le6$, false.
5. (D) **Not guaranteed.** With $f=1$ it says $7\le6\le5$, false on both sides.

**Answer: (A).** *Check:* $f=1$ in (A): $5\le6\le7$. ✓ *Common mistake:* taking the length as 7 (counting the integers 2 to 8) makes (C) look half right. Length is end minus start. Note also that (A) would fail for negative $f$. The words "non-negative" are needed.

**86.** *Type:* even and odd statements, MSQ. *Method, and why:* find the parity of each integrand with the sign rule: replace $x$ by $-x$, use $f(-x)=f(x)$ and $g(-x)=-g(x)$. Odd gives 0, and even gives twice the right half.

1. (A) **True.** $f(-x)g(-x)=-f(x)g(x)$. The product is odd, so the integral is 0.
2. (B) **True.** $g(-x)^2=(-g(x))^2=g(x)^2$. The square is even, so doubling the right half is correct.
3. (C) **False.** $fg^2$ is even × even = even, so nothing forces it to be 0. Counter-example: $f=1$, $g=x$ gives $\int_{-a}^ax^2\thinspace dx=\frac{2a^3}3\ne0$.
4. (D) **True.** Split it: $\int_{-a}^af=2\int_0^af$ because $f$ is even, and $\int_{-a}^ag=0$ because $g$ is odd.

**Answer: (A), (B), (D).** *Check:* test all four with $f=1$, $g=x$, $a=1$: (A) $0=0$ ✓, (B) $\frac23=2\cdot\frac13$ ✓, (C) $\frac23\neq0$, (D) $2=2$ ✓. *Common mistake:* thinking that $fg^2$ is odd because $g$ is odd. The square makes it even.

**87.** *Type:* power of a periodic signal. *Method, and why:* *the idea:* the average of $\vert x\vert^2$ is the power. By Parseval, cosines of different frequencies do not mix: their products average to 0. So add the powers separately: a constant $A$ gives $A^2$, a cosine of peak $B$ gives $\frac{B^2}2$.

1. Constant: $1^2=1$.
2. Each cosine has peak 2: $\frac{2^2}2=2$. There are three of them: 6.
3. Total: $1+6=7$.

**Answer: 7.** *Check:* write each $2\cos\theta$ as $e^{j\theta}+e^{-j\theta}$. The signal is seven exponentials, each with size 1. The power is seven times $1^2$, which is 7. ✓ *Common mistake:* 13, from $1+4+4+4$, forgets that $\cos^2$ averages to $\frac12$.

**88.** *Type:* capacitor voltage. *Method, and why:* *the idea:* current is the rate of charge flow, so charge is $q=\int i\thinspace dt$, and $v=\frac qC$. "Uncharged" means the starting voltage is 0, so no constant is added.

1. $q=\int_0^32t\thinspace dt=\left[t^2\right]_0^3=9$ C.
2. $v=\frac qC=\frac9{0.5}=18$ V.

**Answer: 18.** *Check:* the current rises from 0 to 6 A, so its average is 3 A. For 3 s that is 9 C. ✓ *Common mistake:* multiplying by 0.5 in place of dividing gives 4.5. Using $v=\frac{it}C$ with the final current 6 A gives 36, but the current is not constant.

**89.** *Type:* RMS of a sum with several frequencies. *Method, and why:* terms of *different* frequency do not mix, so their mean squares add. A sine and a cosine of the *same* frequency are 90° apart, and their product also averages to 0. So every term here can be squared alone: a constant gives $A^2$, a sinusoid gives $\frac{\text{peak}^2}2$.

1. DC: $4^2=16$.
2. Frequency 1: $\frac{30^2+20^2}2=\frac{1300}2=650$.
3. Frequency 3: $\frac{15^2+10^2}2=\frac{325}2=162.5$.
4. Mean square $=16+650+162.5=828.5$.
5. RMS $=\sqrt{828.5}=28.8$ A.

**Answer: 28.8.** *Check:* the fundamental alone has peak $\sqrt{1300}=36.1$ and RMS 25.5. Adding more terms must raise it a little. ✓ *Common mistake:* halving the DC term as well gives $\sqrt{820.5}=28.6$. A constant has no $\frac12$. Adding the RMS values directly is also wrong: only the squares add.

**90.** *Type:* improper integral with partial fractions. *Method, and why:* the bottom is already factored, so split the fraction. Does it converge? For large $x$ it behaves like $\frac1{x^2}$, $p=2>1$, so yes. Keep the two logs together, because each one alone goes to infinity.

1. $\frac1{x(x+1)}=\frac{(x+1)-x}{x(x+1)}=\frac1x-\frac1{x+1}$.
2. $\int=\ln x-\ln(x+1)=\ln\frac x{x+1}$.
3. As $x\to\infty$, $\frac x{x+1}\to1$, so the log goes to $\ln1=0$.
4. At $x=1$: $\ln\frac12$. The value is $0-\ln\frac12=\ln2=0.693$.

**Answer: 0.693.** *Check:* $\frac1{x(x+1)}<\frac1{x^2}$, and $\int_1^\infty\frac{dx}{x^2}=1$. So the answer must be positive and below 1. ✓ *Common mistake:* putting infinity into the two logs separately gives $\infty-\infty$, which has no meaning. Combine first, then take the limit.

**91.** *Type:* convolution by picture. *Method, and why:* *the idea:* $z(t)=\int x(t-\tau)y(\tau)\thinspace d\tau$. The rectangle $x(t-\tau)$ is 1 only for $t-1<\tau<t+1$. So $z(t)$ is the area of $y$ inside a window of width 2 centred at $t$. We only need the position with the most area, not a formula for $z$.

1. $y(\tau)=\tau-3$ for $1\le\tau\le5$. It is negative before 3 and positive from 3 to 5. After 5 it is 0.
2. The positive part lies on $(3,5)$, which has width 2, the same as the window.
3. The window covers it exactly when $t-1=3$ and $t+1=5$, so $t=4$.
4. A window placed earlier would include negative area and lose some of the largest part. A window placed later would lose some positive area and gain only zeros. So $t=4$ is the best, and $T_1=4$.

**Answer: 4.** *Check:* $z(4)=\int_3^5(\tau-3)\thinspace d\tau=2$. Compare $z(3.5)=\int_{2.5}^{4.5}(\tau-3)\thinspace d\tau=1$ and $z(4.5)=\int_{3.5}^5(\tau-3)\thinspace d\tau=1.875$. Both are smaller. ✓ *Common mistake:* answering 5, where $y$ is largest. At $t=5$ half of the window is already past the end of $y$, and $z(5)=1.5$.

**92.** *Type:* volume of a region with a hole (washers). *Method, and why:* the region does not touch the $x$-axis along its length, so each slice is a ring: a big disc minus a small disc. The area of a ring is $\pi(R^2-r^2)$, not $\pi(R-r)^2$.

1. The curves meet where $x=x^2$: $x=0$ and $x=1$.
2. Between 0 and 1, $x>x^2$ (at 0.5: $0.5>0.25$). So the outer radius is $R=x$ and the inner radius is $r=x^2$.
3. $V=\pi\int_0^1(x^2-x^4)\thinspace dx=\pi\left(\frac13-\frac15\right)=\frac{2\pi}{15}=0.42$.

**Answer: 0.42.** *Check:* the line alone makes a cone of volume $\frac\pi3=1.05$, and the parabola removes $\frac\pi5=0.63$. $1.05-0.63=0.42$. ✓ *Common mistake:* squaring the difference, $\pi\int_0^1(x-x^2)^2\thinspace dx=\frac\pi{30}=0.10$.

**93.** *Type:* area between a parabola and a line. *Method, and why:* write the parabola as $y=\frac{x^2}8$. The line $y=8$ is above it. Integrate top minus bottom between the crossings.

1. Crossings: $\frac{x^2}8=8$ gives $x^2=64$, so $x=\pm8$.
2. Area $=\int_{-8}^8\left(8-\frac{x^2}8\right)dx=2\left[8x-\frac{x^3}{24}\right]_0^8$ (even integrand).
3. $=2\left(64-\frac{512}{24}\right)=2\left(64-\frac{64}3\right)=\frac{256}3=85.33$.

**Answer: $256/3\approx85.33$.** *Check:* a parabola cap fills $\frac23$ of its box. The box is $16\times8=128$, and $\frac23\times128=85.33$. ✓ *Common mistake:* 42.67. You get it by using only $x>0$, and also by taking the area *under* the parabola. So the wrong number can appear in two ways.

**94.** *Type:* RMS of two terms of the same frequency. *Method, and why:* a sine and a cosine of the same frequency make one sinusoid. Combine them as sides of a right triangle, because they are 90° apart. Then RMS is peak ÷ $\sqrt2$.

1. Peak $=\sqrt{2^2+2^2}=2\sqrt2$.
2. RMS $=\frac{2\sqrt2}{\sqrt2}=2$.

**Answer: 2.** *Check:* square directly: $4\sin^2t+4\cos^2t+8\sin t\cos t=4+4\sin2t$. The average of $\sin2t$ is 0, so the mean square is 4 and the RMS is 2. ✓ *Common mistake:* adding the two RMS values, $\sqrt2+\sqrt2=2.83$. This works only if the two waves are in phase.

**95.** *Type:* derivative of a Fourier transform at 0. *Method, and why:* $X(\omega)$ itself cannot be found in simple form. *The idea:* differentiate under the integral with respect to $\omega$, put $\omega=0$, and then use odd-even.

1. $X(\omega)=\int_{-\infty}^\infty x(t)e^{-j\omega t}\thinspace dt$.
2. Differentiate with respect to $\omega$: a factor $-jt$ comes down. $X'(\omega)=\int_{-\infty}^\infty(-jt)\thinspace x(t)e^{-j\omega t}\thinspace dt$. This is allowed because $e^{-t^4}$ dies very fast.
3. At $\omega=0$: $X'(0)=-j\int_{-\infty}^\infty t\thinspace e^{-t^4}\cos t\thinspace dt$.
4. $t$ is odd, while $e^{-t^4}$ and $\cos t$ are even. The product is odd, so the integral is 0.

**Answer: 0.** *Check:* a real and even signal has an even transform $X(\omega)$. A smooth even function is flat at 0, so its slope there is 0. ✓ *Common mistake:* trying to compute $X(0)$. The question asks for the slope, not the value.

**96.** *Type:* King's rule with trig. *Method, and why:* $\tan^3x$ over 0 to $\frac\pi2$ suggests the flip $x\to\frac\pi2-x$, which swaps sine and cosine. First write it with $\sin$ and $\cos$ so that the swap can be seen.

1. $\frac1{1+\tan^3x}=\frac1{1+\frac{\sin^3x}{\cos^3x}}=\frac{\cos^3x}{\cos^3x+\sin^3x}$.
2. Flip: $I=\int_0^{\pi/2}\frac{\sin^3x}{\sin^3x+\cos^3x}\thinspace dx$.
3. Add: $2I=\int_0^{\pi/2}1\thinspace dx=\frac\pi2$.
4. $I=\frac\pi4$.

**Answer: (C) $\frac\pi4$.** *Check:* the integrand is 1 at 0, $\frac12$ at $\frac\pi4$ and 0 at $\frac\pi2$. Average $\frac12$ × width $\frac\pi2=\frac\pi4$. ✓ The power 3 plays no part: any power gives the same answer. *Common mistake:* (A) $\frac\pi2$ is $2I$.

**97.** *Type:* area in polar coordinates. *Method, and why:* the curve is given as $r(\theta)$, so use thin sectors from the origin, not vertical strips. A thin sector is almost a triangle with sides $r$ and $r\thinspace d\theta$, so its area is $\frac12r^2\thinspace d\theta$.

1. Area $=\frac12\int_0^{2\pi}a^2(1-\cos\theta)^2\thinspace d\theta$.
2. Expand: $(1-\cos\theta)^2=1-2\cos\theta+\cos^2\theta$.
3. Over a full turn: $\int1=2\pi$, $\int2\cos\theta=0$, $\int\cos^2\theta=\frac12\cdot2\pi=\pi$. The sum is $3\pi$.
4. Area $=\frac{a^2}2\cdot3\pi=\frac{3\pi a^2}2$.

**Answer: (A).** *Check:* draw a box around the curve. It goes from $x=-2a$ to $x=\frac a4$ and from $y=-1.3a$ to $y=1.3a$, so the box area is about $5.85a^2$. (C) $9.4a^2$ and (D) $6.3a^2$ do not fit inside. (A) is $4.7a^2$, which does. ✓ *Common mistake:* (C) forgets the $\frac12$ in $\frac12r^2$.

**98.** *Type:* substitution, then by parts. *Method, and why:* the exponent is $x^2$, and its derivative needs an $x$. Take one $x$ from $x^3$ for $du$ and leave $x^2=u$. By parts directly on $e^{x^2}$ fails, because $e^{x^2}$ has no simple antiderivative.

1. $u=x^2$, $du=2x\thinspace dx$. Write $x^3\thinspace dx=x^2\cdot x\thinspace dx=u\cdot\frac{du}2$.
2. Limits: $0\to0$ and $1\to1$. The integral is $\frac12\int_0^1ue^u\thinspace du$.
3. By parts, $\int ue^u\thinspace du=ue^u-\int e^u\thinspace du=(u-1)e^u$.
4. $\left[(u-1)e^u\right]_0^1=0-(-1)=1$. So the answer is $\frac12$.

**Answer: 0.5.** *Check:* cut at 0.5 and use three points on each half: $0.019+0.487=0.506$. ✓ (One section over the whole range gives 0.56, because the curve is very steep near 1.) *Common mistake:* losing the $\frac12$ from $du=2x\thinspace dx$ gives 1.

**99.** *Type:* Fourier coefficients of a square wave. *Method, and why:* *the idea:* the sum just repeats $g$ every $2\pi$, so $f$ is a square wave of height $\pm k$. It is odd, so all cosine coefficients are 0. Only $b_3$ is left.

1. $a_3=0$, because odd × $\cos3x$ is odd.
2. $b_3=\frac1\pi\int_{-\pi}^\pi f(x)\sin3x\thinspace dx=\frac{2k}\pi\int_0^\pi\sin3x\thinspace dx$ (odd × odd = even, so double).
3. $\int_0^\pi\sin3x\thinspace dx=\left[-\frac{\cos3x}3\right]_0^\pi=\frac{1-\cos3\pi}3=\frac{1+1}3=\frac23$.
4. $b_3=\frac{4k}{3\pi}$. Set the sum $a_3+b_3=\frac{4k}{3\pi}=\frac2{3\pi}$.
5. $4k=2$, so $k=\frac12$.

**Answer: (B) $\frac12$.** *Check:* a square wave of height $k$ has sine peaks $\frac{4k}{n\pi}$ for odd $n$. With $n=3$ and $k=\frac12$: $\frac2{3\pi}$. ✓ *Common mistake:* forgetting to double (integrating only 0 to $\pi$ with $\frac1\pi$) gives $k=1$, option (A).

**100.** *Type:* Gaussian integral with an extra linear term. *Method, and why:* the known result is $\int_{-\infty}^\infty e^{-u^2}\thinspace du=\sqrt\pi$. Complete the square in the exponent so that it becomes $-u^2$ plus a constant. The constant comes out as a factor.

1. $x^2+2x=(x+1)^2-1$.
2. So $e^{-(x^2+2x)}=e^{-(x+1)^2+1}=e\cdot e^{-(x+1)^2}$. The minus outside the bracket turns $-1$ into $+1$.
3. Put $u=x+1$, $du=dx$. The limits stay $\pm\infty$, because a shift does not change infinity.
4. The value is $e\int_{-\infty}^\infty e^{-u^2}\thinspace du=e\sqrt\pi\approx4.82$.

**Answer: (C) $e\sqrt\pi$.** *Check:* the integrand is highest at $x=-1$, where it is $e^{-(1-2)}=e$. The plain $e^{-x^2}$ has peak 1 and area $\sqrt\pi$. Ours has the same shape but is $e$ times taller. ✓ *Common mistake:* (B) $\frac{\sqrt\pi}e$ has the sign of the constant wrong. (A) forgets the constant.
