# GATE practice problems: Integration (100 questions)

Easy to hard. Answers with a one-line method are at the end: **try first, then check**.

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
