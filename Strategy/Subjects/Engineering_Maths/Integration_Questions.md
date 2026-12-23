# GATE integration questions: all branches (195 questions)

Every question on single-variable integration found in the EE, EC, IN, CE and CH papers from 2007 to 2026. The wording follows the papers. There are **no answers here**, so you can try each one first. The answers, the key steps and the methods are in `GATE_Integration_Complete_Guide.md` (Part 11 lists every question below).

- **In scope:** indefinite integrals and their techniques, definite integrals and their properties, improper integrals and convergence, Beta and Gamma functions, differentiation under the integral sign, area, arc length, volume and surface of revolution, mean and RMS values, and single-variable integrals inside other subjects (waveform average and RMS, signal energy, Fourier coefficients, convolution, probability densities).
- **Two lists for each branch.** List A is mathematics and aptitude. List B is "integration inside core subjects": it holds only questions where the whole job is one integral of a function or waveform that the question gives you. Questions that first need circuit analysis, communication theory, random processes, thermodynamics or other core theory were left out, so list B is a selection and not a census.
- **Counting:** a question printed in several papers is listed once for each paper (for example the 2016 aptitude questions in EC and IN, and the 2012 and 2013 signals questions shared by EE and IN).
- **How they were found:** keyword search (integral, integrate, area, volume, length of the curve, revolved, average, mean value, RMS, energy, Fourier, convolution, density, converge, gamma, beta, `dx`, `dt` and others) over the text of every paper; each hit was then read on the rendered PDF page. For EC every page of every paper was viewed, and IN had a second full pass. EE, CE and CH had no completed second pass, so a missed question is more likely there. Scanned papers were converted to text by OCR first, and old papers lose formulas in OCR, so a badly printed question could still have been missed, mostly in 2007 to 2011.
- **Not included:** double and triple integrals, change of order, line, surface and volume integrals and the vector theorems, numerical integration, contour integration, and Laplace or Fourier transform evaluation. These are listed by paper and question number in the last section, "Out of scope, for later topics". **ME papers have not been searched yet**, and CS papers aren't in the repo.

| Branch | A. Mathematics | B. Inside core subjects | Total |
|---|---|---|---|
| EE | 9 | 47 | 56 |
| EC | 14 | 27 | 41 |
| IN | 7 | 34 | 41 |
| CE | 20 | 15 | 35 |
| CH | 7 | 15 | 22 |
| **All** | **57** | **138** | **195** |

---

## EE (Electrical)

### A. Integration (mathematics and aptitude)

### EE 2007, Q.52 (2 marks, MCQ)
The integral $\dfrac{1}{2\pi}\int_0^{2\pi}\sin(t-\tau)\cos\tau\thinspace d\tau$ equals
- (A) $\sin t\cos t$
- (B) $0$
- (C) $\dfrac12\cos t$
- (D) $\dfrac12\sin t$

### EE 2010, Q.1 (1 mark, MCQ)
The value of the quantity $P$, where $P=\int_0^1 xe^x\thinspace dx$, is equal to
- (A) $0$
- (B) $1$
- (C) $e$
- (D) $1/e$

### EE 2014 Set 3, Q.2 (1 mark, NAT)
A particle, starting from origin at $t=0$ s, is traveling along the x-axis with velocity $v=\dfrac{\pi}{2}\cos\left(\dfrac{\pi}{2}t\right)$ m/s. At $t=3$ s, the difference between the distance covered by the particle and the magnitude of displacement from the origin is ______

### EE 2016 Set 2, Q.29 (2 marks, MCQ)
The value of the integral $2\int_{-\infty}^{\infty}\left(\dfrac{\sin 2\pi t}{\pi t}\right)dt$ is equal to
- (A) $0$
- (B) $0.5$
- (C) $1$
- (D) $2$

### EE 2018, Q.18 (1 mark, NAT)
Let $f$ be a real-valued function of a real variable defined as $f(x)=x-[x]$, where $[x]$ denotes the largest integer less than or equal to $x$. The value of $\int_{0.25}^{1.25}f(x)\thinspace dx$ is ______ (up to 2 decimal places).

### EE 2020, Q.2 (1 mark, MCQ)
Which of the following is true for all possible non-zero choices of integers $m, n$; $m\neq n$, or all possible non-zero choices of real numbers $p, q$; $p\neq q$, as applicable?
- (A) $\dfrac{1}{\pi}\int_0^{\pi}\sin m\theta\thinspace \sin n\theta\thinspace d\theta=0$
- (B) $\dfrac{1}{2\pi}\int_{-\pi/2}^{\pi/2}\sin p\theta\thinspace \sin q\theta\thinspace d\theta=0$
- (C) $\dfrac{1}{2\pi}\int_{-\pi}^{\pi}\sin p\theta\thinspace \cos q\theta\thinspace d\theta=0$
- (D) $\lim_{\alpha\to\infty}\dfrac{1}{2\alpha}\int_{-\alpha}^{\alpha}\sin p\theta\thinspace \sin q\theta\thinspace d\theta=0$

### EE 2022, Q.41 (2 marks, MCQ)
Let $f(x)=\int_0^x e^t(t-1)(t-2)\thinspace dt$. Then $f(x)$ decreases in the interval
- (A) $x\in(1,2)$
- (B) $x\in(2,3)$
- (C) $x\in(0,1)$
- (D) $x\in(0.5,1)$

### EE 2023, Q.42 (2 marks, MSQ)
Consider the following equation in a 2-D real-space: $\vert x_1\vert^p+\vert x_2\vert^p=1$ for $p>0$. Which of the following statement(s) is/are true?
- (A) When $p=2$, the area enclosed by the curve is $\pi$.
- (B) When $p$ tends to $\infty$, the area enclosed by the curve tends to $4$.
- (C) When $p$ tends to $0$, the area enclosed by the curve is $1$.
- (D) When $p=1$, the area enclosed by the curve is $2$.

### EE 2026, Q.65 (2 marks, NAT)
The integral $\dfrac{1}{\pi}\int_0^{\infty}\dfrac{x^{2026}}{(1+x^{2026})(1+x^2)}\thinspace dx$ evaluates to ______ (Round off to two decimal places)

### B. Integration inside core subjects

### EE 2007, Q.51 (2 marks, MCQ) **(reconstructed)**
If $u(t)$, $r(t)$ denote the unit step and unit ramp functions respectively and $u(t)*r(t)$ their convolution, then the function $u(t+1)*r(t-2)$ is given by
- (A) $\dfrac12(t-1)(t-2)$
- (B) $\dfrac12(t-1)(t-2)$
- (C) $\dfrac12(t-1)^2u(t-1)$
- (D) none of the above

*Options (A) and (B) print identically in the scanned paper, even at high zoom; one of them probably had different signs originally.*

### EE 2008, Q.4 (1 mark, MCQ)
$X$ is a uniformly distributed random variable that takes values between 0 and 1. The value of $E\lbrace X^3\rbrace $ will be
- (A) $0$
- (B) $1/8$
- (C) $1/4$
- (D) $1/2$

### EE 2009, Q.49 (2 marks, MCQ)
An average-reading digital multimeter reads 10 V when fed with a triangular wave, symmetric about the time-axis. For the same input an rms-reading meter will read
- (A) $\dfrac{20}{\sqrt3}$
- (B) $\dfrac{10}{\sqrt3}$
- (C) $20\sqrt3$
- (D) $10\sqrt3$

### EE 2010, Q.6 (1 mark, MCQ)
The second harmonic component of the periodic waveform given in the figure has an amplitude of

*Figure: square wave of period $T$: value $+1$ for $0<t<T/2$ and $-1$ for $T/2<t<T$, repeating.*
- (A) $0$
- (B) $1$
- (C) $2/\pi$
- (D) $\sqrt5$

### EE 2010, Q.31 (2 marks, MCQ)
$x(t)$ is a positive rectangular pulse from $t=-1$ to $t=+1$ with unit height as shown in the figure. The value of $\int_{-\infty}^{\infty}\vert X(\omega)\vert^2d\omega$, where $X(\omega)$ is the Fourier transform of $x(t)$, is

*Figure: rectangular pulse of height 1 from $t=-1$ to $t=+1$, zero elsewhere.*
- (A) $2$
- (B) $2\pi$
- (C) $4$
- (D) $4\pi$

### EE 2011, Q.17 (1 mark, MCQ)
Given two continuous time signals $x(t)=e^{-t}$ and $y(t)=e^{-2t}$ which exist for $t>0$, the convolution $z(t)=x(t)*y(t)$ is
- (A) $e^{-t}-e^{-2t}$
- (B) $e^{-3t}$
- (C) $e^{+t}$
- (D) $e^{-t}+e^{-2t}$

### EE 2011, Q.30 (2 marks, MCQ)
A zero mean random signal is uniformly distributed between limits $-a$ and $+a$ and its mean square value is equal to its variance. Then the r.m.s. value of the signal is
- (A) $\dfrac{a}{\sqrt3}$
- (B) $\dfrac{a}{\sqrt2}$
- (C) $a\sqrt2$
- (D) $a\sqrt3$

### EE 2011, Q.41 (2 marks, MCQ)
The response $h(t)$ of a linear time invariant system to an impulse $\delta(t)$, under initially relaxed condition, is $h(t)=e^{-t}+e^{-2t}$. The response of this system for a unit step input $u(t)$ is
- (A) $u(t)+e^{-t}+e^{-2t}$
- (B) $\left(e^{-t}+e^{-2t}\right)u(t)$
- (C) $\left(1.5-e^{-t}-0.5e^{-2t}\right)u(t)$
- (D) $e^{-t}\delta(t)+e^{-2t}u(t)$

### EE 2012, Q.12 (1 mark, MCQ)
A periodic voltage waveform observed on an oscilloscope across a load is shown. A permanent magnet moving coil (PMMC) meter connected across the same load reads

*Figure: one period of $v(t)$, 20 ms long: straight ramp from 0 V at $t=0$ to 10 V at $t=10$ ms; then $-5$ V from 10 ms to 12 ms; then $+5$ V from 12 ms to 20 ms.*
- (A) 4 V
- (B) 5 V
- (C) 8 V
- (D) 10 V

### EE 2012, Q.25 (1 mark, MCQ) **(reconstructed)**
For the circuit shown in the figure, the voltage and current expressions are $v(t)=E_1\sin(\omega t)+E_3\sin(3\omega t)$ and $i(t)=I_1\sin(\omega t-\phi_1)+I_3\sin(3\omega t-\phi_3)+I_5\sin(5\omega t)$. The average power measured by the wattmeter is

*Figure: source $v(t)$ feeding a load through a wattmeter; the wattmeter current coil carries $i(t)$ and its pressure coil is across $v(t)$.*
- (A) $\dfrac12E_1I_1\cos\phi_1$
- (B) $\dfrac12\left[E_1I_1\cos\phi_1+E_1I_3\cos\phi_3+E_1I_5\right]$
- (C) $\dfrac12\left[E_1I_1\cos\phi_1+E_3I_3\cos\phi_3\right]$
- (D) $\dfrac12\left[E_1I_1\cos\phi_1+E_3I_1\cos\phi_1\right]$

*The PDF font prints $\omega$, $\phi$, $+$ and $-$ as wrong glyphs; symbols restored from context.*

### EE 2012, Q.42 (2 marks, MCQ) **(reconstructed)**
The Fourier transform of a signal $h(t)$ is $H(j\omega)=\dfrac{(2\cos\omega)(\sin 2\omega)}{\omega}$. The value of $h(0)$ is
- (A) $1/4$
- (B) $1/2$
- (C) $1$
- (D) $2$

*The PDF font prints $\omega$ as a wrong glyph; symbol restored from context.*

### EE 2013, Q.4 (1 mark, MCQ)
The impulse response of a system is $h(t)=t\thinspace u(t)$. For an input $u(t-1)$, the output is
- (A) $\dfrac{t^2}{2}u(t)$
- (B) $\dfrac{t(t-1)}{2}u(t-1)$
- (C) $\dfrac{(t-1)^2}{2}u(t-1)$
- (D) $\dfrac{t^2-1}{2}u(t-1)$

### EE 2013, Q.11 (1 mark, MCQ)
A continuous random variable $X$ has a probability density function $f(x)=e^{-x}$, $0<x<\infty$. Then $P\lbrace X>1\rbrace $ is
- (A) $0.368$
- (B) $0.5$
- (C) $0.632$
- (D) $1.0$

### EE 2013, Q.41 (2 marks, MCQ)
The impulse response of a continuous time system is given by $h(t)=\delta(t-1)+\delta(t-3)$. The value of the step response at $t=2$ is
- (A) $0$
- (B) $1$
- (C) $2$
- (D) $3$

### EE 2014 Set 1, Q.26 (2 marks, NAT)
Let $g:[0,\infty)\to[0,\infty)$ be a function defined by $g(x)=x-[x]$, where $[x]$ represents the integer part of $x$. (That is, it is the largest integer which is less than or equal to $x$.) The value of the constant term in the Fourier series expansion of $g(x)$ is ______

### EE 2014 Set 2, Q.19 (1 mark, NAT)
The saw-tooth voltage waveform shown in the figure is fed to a moving iron voltmeter. Its reading would be close to ______

*Figure: saw-tooth rising linearly from 0 V to 100 V in each 20 ms period (0 to 20 ms, 20 to 40 ms, ...), dropping instantly to 0 at the end of each period.*

### EE 2014 Set 2, Q.27 (2 marks, NAT)
Let $X$ be a random variable with probability density function $f(x)=0.2$ for $\vert x\vert\le1$; $f(x)=0.1$ for $1<\vert x\vert\le4$; $f(x)=0$ otherwise. The probability $P(0.5<X<5)$ is ______

### EE 2014 Set 3, Q.4 (1 mark, NAT)
Lifetime of an electric bulb is a random variable with density $f(x)=kx^2$, where $x$ is measured in years. If the minimum and maximum lifetimes of bulb are 1 and 2 years respectively, then the value of $k$ is ______

### EE 2014 Set 3, Q.47 (2 marks, MCQ)
A periodic waveform observed across a load is represented by $V(t)=1+\sin\omega t$ for $0\le\omega t<6\pi$ and $V(t)=-1+\sin\omega t$ for $6\pi\le\omega t<12\pi$. The measured value, using moving iron voltmeter connected across the load, is
- (A) $\sqrt{\dfrac32}$
- (B) $\sqrt{\dfrac23}$
- (C) $\dfrac32$
- (D) $\dfrac23$

### EE 2015 Set 1, Q.11 (1 mark, NAT)
A random variable $X$ has probability density function $f(x)$ as given below: $f(x)=a+bx$ for $0<x<1$, and $f(x)=0$ otherwise. If the expected value $E[X]=2/3$, then $\Pr[X<0.5]$ is ______

### EE 2015 Set 1, Q.20 (1 mark, MCQ)
The impulse response $g(t)$ of a system, $G$, is as shown in Figure (a). What is the maximum value attained by the impulse response of two cascaded blocks of $G$ as shown in Figure (b)?

*Figure (a): $g(t)$ is a rectangle of height 1 from $t=0$ to $t=1$, zero elsewhere. Figure (b): two blocks $G$ connected in cascade.*
- (A) $\dfrac23$
- (B) $\dfrac34$
- (C) $\dfrac45$
- (D) $1$

### EE 2015 Set 2, Q.34 (1 mark, NAT)
An open loop control system results in a response of $e^{-2t}(\sin 5t+\cos 5t)$ for a unit impulse input. The DC gain of the control system is ______

### EE 2016 Set 1, Q.9 (1 mark, MCQ)
The value of $\int_{-\infty}^{+\infty}e^{-t}\thinspace \delta(2t-2)\thinspace dt$, where $\delta(t)$ is the Dirac delta function, is
- (A) $\dfrac{1}{2e}$
- (B) $\dfrac{2}{e}$
- (C) $\dfrac{1}{e^2}$
- (D) $\dfrac{1}{2e^2}$

### EE 2016 Set 1, Q.45 (2 marks, NAT)
The voltage ($v_s$) across and the current ($i_s$) through a semiconductor switch during a turn-ON transition are shown in figure. The energy dissipated during the turn-ON transition, in mJ, is ______

*Figure: during the first interval $T_1=1\ \mu$s, $v_s$ stays at 600 V while $i_s$ rises linearly from 0 to 150 A (100 A plus a 50 A overshoot); at the end of $T_1$ the current steps down to 100 A; during the second interval $T_2=1\ \mu$s, $i_s$ stays at 100 A while $v_s$ falls linearly from 600 V to 0.*

### EE 2016 Set 1, Q.53 (2 marks, NAT)
A dc voltage with ripple is given by $v(t)=[100+10\sin(\omega t)-5\sin(3\omega t)]$ volts. Measurements of this voltage $v(t)$, made by moving-coil and moving-iron voltmeters, show readings of $V_1$ and $V_2$ respectively. The value of $V_2-V_1$, in volts, is ______

### EE 2016 Set 2, Q.12 (1 mark, NAT)
The voltage (V) and current (A) across a load are as follows: $v(t)=100\sin(\omega t)$, $i(t)=10\sin(\omega t-60^\circ)+2\sin(3\omega t)+5\sin(5\omega t)$. The average power consumed by the load, in W, is ______

### EE 2016 Set 2, Q.33 (2 marks, MCQ)
Let the probability density function of a random variable, $X$, be given as $f_X(x)=\dfrac32e^{-3x}u(x)+ae^{4x}u(-x)$, where $u(x)$ is the unit step function. Then the value of $a$ and $\text{Prob}\lbrace X\le0\rbrace $, respectively, are
- (A) $2,\ \dfrac12$
- (B) $4,\ \dfrac12$
- (C) $2,\ \dfrac14$
- (D) $4,\ \dfrac14$

### EE 2017 Set 2, Q.17 (1 mark, NAT)
Assume that in a traffic junction, the cycle of the traffic signal lights is 2 minutes of green (vehicle does not stop) and 3 minutes of red (vehicle stops). Consider that the arrival time of vehicles at the junction is uniformly distributed over the 5 minute cycle. The expected waiting time (in minutes) for the vehicle at the junction is ______

### EE 2017 Set 2, Q.23 (1 mark, NAT)
The mean square value of the given periodic waveform $f(t)$ is ______

*Figure: periodic waveform of period 4: $f(t)=4$ for $-0.3<t<0.7$, $f(t)=-2$ for $0.7<t<2.7$, $f(t)=0$ for $2.7<t<3.7$, then $4$ again for $3.7<t<4.7$ (and to the left: $-2$ on $-3.3<t<-1.3$, $0$ on $-1.3<t<-0.3$).*

### EE 2018, Q.39 (2 marks, MCQ)
The signal energy of the continuous-time signal $x(t)=[(t-1)u(t-1)]-[(t-2)u(t-2)]-[(t-3)u(t-3)]+[(t-4)u(t-4)]$ is
- (A) $11/3$
- (B) $7/3$
- (C) $1/3$
- (D) $5/3$

### EE 2018, Q.48 (2 marks, NAT)
The voltage across the circuit in the figure, and the current through it, are given by the following expressions: $v(t)=5-10\cos(\omega t+60^\circ)$ V, $i(t)=5+X\cos(\omega t)$ A, where $\omega=100\pi$ radian/s. If the average power delivered to the circuit is zero, then the value of $X$ (in Ampere) is ______ (up to 2 decimal places).

*Figure: a box labelled "Electrical Circuit" with terminal voltage $v(t)$ and current $i(t)$ entering the positive terminal.*

### EE 2019, Q.28 (2 marks, MCQ)
A periodic function $f(t)$, with a period of $2\pi$, is represented as its Fourier series, $f(t)=a_0+\sum_{n=1}^{\infty}a_n\cos nt+\sum_{n=1}^{\infty}b_n\sin nt$. If $f(t)=A\sin t$ for $0\le t\le\pi$ and $f(t)=0$ for $\pi<t<2\pi$, the Fourier series coefficients $a_1$ and $b_1$ of $f(t)$ are
- (A) $a_1=\dfrac{A}{\pi};\ b_1=0$
- (B) $a_1=\dfrac{A}{2};\ b_1=0$
- (C) $a_1=0;\ b_1=\dfrac{A}{\pi}$
- (D) $a_1=0;\ b_1=\dfrac{A}{2}$

### EE 2019, Q.43 (2 marks, NAT)
The voltage across and the current through a load are expressed as follows: $v(t)=-170\sin\left(377t-\dfrac{\pi}{6}\right)$ V, $i(t)=8\cos\left(377t+\dfrac{\pi}{6}\right)$ A. The average power in watts (round off to one decimal place) consumed by the load is ______

### EE 2020, Q.6 (1 mark, MCQ)
$x_R$ and $x_A$ are, respectively, the rms and average values of $x(t)=x(t-T)$, and similarly, $y_R$ and $y_A$ are, respectively, the rms and average values of $y(t)=kx(t)$. $k$, $T$ are independent of $t$. Which of the following is true?
- (A) $y_A=kx_A;\ y_R=kx_R$
- (B) $y_A=kx_A;\ y_R\neq kx_R$
- (C) $y_A\neq kx_A;\ y_R=kx_R$
- (D) $y_A\neq kx_A;\ y_R\neq kx_R$

### EE 2021, Q.43 (2 marks, NAT)
Consider a continuous-time signal $x(t)$ defined by $x(t)=0$ for $\vert t\vert>1$, and $x(t)=1-\vert t\vert$ for $\vert t\vert\le1$. Let the Fourier transform of $x(t)$ be defined as $X(\omega)=\int_{-\infty}^{\infty}x(t)e^{-j\omega t}dt$. The maximum magnitude of $X(\omega)$ is ______

### EE 2021, Q.48 (2 marks, NAT)
The waveform shown in solid line is obtained by clipping a full-wave rectified sinusoid (shown dashed). The ratio of the RMS value of the full-wave rectified waveform to the RMS value of the clipped waveform is ______ (Round off to 2 decimal places.)

*Figure: full-wave rectified sinusoid of peak $V_m$ (dashed) against $\omega t$; the solid waveform follows it but is clipped flat at $0.707V_m$ between $\pi/4$ and $3\pi/4$ in every half-cycle (half-cycles end at $\pi$, $2\pi$, ...).*

### EE 2022, Q.54 (2 marks, NAT)
Let the probability density function of a random variable $x$ be given as $f(x)=ae^{-2\vert x\vert}$. The value of $a$ is ______

### EE 2023, Q.31 (1 mark, NAT)
For the signals $x(t)$ and $y(t)$ shown in the figure, $z(t)=x(t)*y(t)$ is maximum at $t=T_1$. Then $T_1$ in seconds is ______ (Round off to the nearest integer)

*Figure: $x(t)$ is a rectangle of height 1 from $t=-1$ to $t=1$. $y(t)$ is a straight line from $-2$ at $t=1$ to $+2$ at $t=5$ (crossing zero at $t=3$), and zero outside $1\le t\le5$.*

### EE 2024, Q.33 (1 mark, NAT)
Let $X(\omega)$ be the Fourier transform of the signal $x(t)=e^{-t^4}\cos t$, $-\infty<t<\infty$. The value of the derivative of $X(\omega)$ at $\omega=0$ is ______ (rounded off to 1 decimal place).

### EE 2024, Q.53 (2 marks, NAT)
If the energy of a continuous-time signal $x(t)$ is $E$ and the energy of the signal $2x(2t-1)$ is $cE$, then $c$ is ______ (rounded off to 1 decimal place).

### EE 2025, Q.21 (1 mark, MCQ)
Let continuous-time signal $x(t)=-t^2\lbrace u(t+4)-u(t-4)\rbrace $, where $u(t)$ is the unit step input. Let $\delta(t)$ be the unit impulse. The value of $\int_{-\infty}^{\infty}x(t)\thinspace \delta(t+3)\thinspace dt$ is
- (A) $-9$
- (B) $9$
- (C) $3$
- (D) $-3$

### EE 2025, Q.30 (1 mark, NAT)
A continuous time periodic signal $x(t)$ is $x(t)=1+2\cos2\pi t+2\cos4\pi t+2\cos6\pi t$. If $T$ is the period of $x(t)$, then $\dfrac1T\int_0^T\vert x(t)\vert^2dt=$ ______ (round off to the nearest integer).

### EE 2025, Q.40 (2 marks, MCQ)
Let continuous-time signals $x_1(t)$ and $x_2(t)$ be: $x_1(t)=1$ for $t\in[0,1]$, $2-t$ for $t\in[1,2]$, $0$ otherwise; and $x_2(t)=t$ for $t\in[0,1]$, $2-t$ for $t\in[1,2]$, $0$ otherwise. Consider the convolution $y(t)=x_1(t)*x_2(t)$. Then $\int_{-\infty}^{\infty}y(t)\thinspace dt$ is
- (A) $1.5$
- (B) $2.5$
- (C) $3.5$
- (D) $4$

### EE 2025, Q.61 (2 marks, NAT)
An ideal low pass filter has frequency response $H(j\omega)=1$ for $\vert\omega\vert\le200\pi$ and $H(j\omega)=0$ otherwise. Let $h(t)$ be its time domain representation. Then $h(0)=$ ______ (round off to the nearest integer).

### EE 2026, Q.36 (2 marks, MCQ)
A time-limited waveform $g(x)$ is specified as follows: $g(x)=-k$ for $-\pi<x\le0$; $g(x)=+k$ for $0<x\le\pi$; $g(x)=0$ otherwise. A new waveform $f(x)$ is constructed from $g(x)$ as follows: $f(x)=\sum_{m=-\infty}^{\infty}g(x+2\pi m)$. If the sum of the third harmonic sine and cosine Fourier coefficients of $f(x)$ is $\dfrac{2}{3\pi}$, then the value of $k$ is
- (A) $1$
- (B) $\dfrac12$
- (C) $\dfrac13$
- (D) $\dfrac14$

### EE 2026, Q.42 (2 marks, MCQ)
An electrical component has voltage drop $v=V_m\sin(\omega t)$, when the current through it is $i=I_m\sin(\omega t-\theta)$. What is the average power dissipated over a half cycle?
- (A) $0$
- (B) $V_mI_m\cos\theta$
- (C) $\dfrac{V_mI_m}{2}\cos\theta$
- (D) $\dfrac{V_mI_m}{4}\cos\theta$

### EE 2026, Q.47 (2 marks, MCQ)
Consider the single-phase voltage source inverter circuit feeding an inductive load (L). Assume that the power MOSFET switches are ideal. S1 and S2 are switched on during the first 10 µs, and S3 and S4 are switched on during the next 10 µs, and this pattern repeats. The load current $i_L$ is as shown. The rms value of the current through S1 is

*Figure: full-bridge inverter (S1 to S4) on a DC source with inductive load L; the load current $i_L$ is triangular: $-5$ A at $t=0$, rising linearly to $+5$ A at $t=10\ \mu$s, falling linearly back to $-5$ A at $t=20\ \mu$s, repeating.*
- (A) 2.88 A
- (B) 2.04 A
- (C) 3.54 A
- (D) 2.50 A

## EC (Electronics)

### A. Integration (mathematics and aptitude)

### EC 2007, Q.2 (1 mark, MCQ)
The following plot shows a function $y$ which varies linearly with $x$. The value of the integral $I = \int_{1}^{2} y\thinspace dx$ is

*Figure: straight line in the $x$-$y$ plane passing through $(-1, 0)$ and $(0, 1)$, i.e. slope 1 and $y$-intercept 1 (it passes through $(1,2)$ and $(2,3)$); axes marked 1, 2, 3.*
- (A) 1.0
- (B) 2.5
- (C) 4.0
- (D) 5.0

### EC 2014 Set 2, Q.45 (2 marks, NAT)
The value of the integral $\int_{-\infty}^{\infty} \mathrm{sinc}^2(5t)\thinspace dt$ is ______

### EC 2015 Set 2, Q.37 (2 marks, NAT)
The value of the integral $\int_{-\infty}^{\infty} 12\cos(2\pi t)\thinspace \dfrac{\sin(4\pi t)}{4\pi t}\thinspace dt$ is ______

### EC 2015 Set 3, Q.14 (1 mark, NAT)
Consider the function $g(t) = e^{-t}\sin(2\pi t)\thinspace u(t)$ where $u(t)$ is the unit step function. The area under $g(t)$ is ______

### EC 2016 Set 1, Q.5 (1 mark, MCQ)
Consider the plot of $f(x)$ versus $x$ as shown below. Suppose $F(x) = \int_{-5}^{x} f(y)\thinspace dy$. Which one of the following is a graph of $F(x)$?
*Figure: f(x) = 0 for x < −5; from x = −5 it falls linearly to −2, stays flat at −2, then rises linearly through 0 at x = 0 up to +2, stays flat at +2, then falls linearly to 0 at x = +5; f(x) = 0 for x > +5 (odd-symmetric trapezoids, negative on (−5,0), positive on (0,5)).*
- (A) *smooth curve: 0 at x = −5, dips negative, returns to 0 at x = 0, positive hump on (0,5), back to 0 at x = +5*
- (B) *piecewise-linear curve: 0 at −5, V-shaped negative dip, crosses 0 at x = 0, triangular positive peak, 0 at +5*
- (C) *smooth curve negative throughout (−5,5): 0 at x = −5, decreasing to a minimum at x = 0, rising back to 0 at x = +5*
- (D) *piecewise-constant steps: negative block near −5, positive block around 0, negative block near +5*

### EC 2016 Set 3, GA Q.6 (2 marks, MCQ)
The velocity V of a vehicle along a straight line is measured in m/s and plotted as shown with respect to time in seconds. At the end of the 7 seconds, how much will the odometer reading increase by (in m)?
*Figure: piecewise-linear V(t) through the points (0,0), (1,1), (2,1), (3,2), (4,0), (5,0), (6,−1), (7,0).*
- (A) 0
- (B) 3
- (C) 4
- (D) 5

### EC 2016 Set 3, GA Q.9 (2 marks, MCQ)
Find the area bounded by the lines 3x+2y=14, 2x-3y=5 in the first quadrant.
- (A) 14.95
- (B) 15.25
- (C) 15.70
- (D) 20.35

### EC 2016 Set 3, Q.4 (1 mark, NAT)
The integral $\int_{0}^{1} \dfrac{dx}{\sqrt{(1-x)}}$ is equal to ______

### EC 2017 Set 1, Q.27 (2 marks, NAT)
A three dimensional region $R$ of finite volume is described by $x^2 + y^2 \le z^3;\ 0 \le z \le 1$, where $x, y, z$ are real. The volume of $R$ (up to two decimal places) is ______

### EC 2018, Q.24 (1 mark, NAT)
Taylor series expansion of $f(x) = \int_0^x e^{-\left(\frac{t^2}{2}\right)}\thinspace dt$ around $x = 0$ has the form $f(x) = a_0 + a_1 x + a_2 x^2 + \cdots$. The coefficient $a_2$ (correct to two decimal places) is equal to ______

### EC 2021, GA Q.8 (2 marks, MCQ)
Consider a square sheet of side 1 unit. In the first step, it is cut along the main diagonal to get two triangles. In the next step, one of the cut triangles is revolved about its short edge to form a solid cone. The volume of the resulting cone, in cubic units, is ______
- (A) $\dfrac{\pi}{3}$
- (B) $\dfrac{2\pi}{3}$
- (C) $\dfrac{3\pi}{2}$
- (D) $3\pi$

### EC 2024, Q.36 (2 marks, MCQ)
Consider the Earth to be a perfect sphere of radius $R$. Then the surface area of the region, enclosed by the 60°N latitude circle, that contains the north pole in its interior is ________.
- (A) $(2-\sqrt{3})\pi R^2$
- (B) $\dfrac{(\sqrt{2}-1)\pi R^2}{2}$
- (C) $\dfrac{2\pi R^2}{3}$
- (D) $\dfrac{(2+\sqrt{3})\pi R^2}{8\sqrt{2}}$

### EC 2025, Q.18 (1 mark, MCQ)
Consider a continuous-time, real-valued signal $f(t)$ whose Fourier transform $F(\omega)=\int_{-\infty}^{\infty} f(t)\exp(-j\omega t)\thinspace dt$ exists. Which one of the following statements is always TRUE?
- (A) $\vert F(\omega)\vert \le \int_{-\infty}^{\infty} \vert f(t)\vert\thinspace dt$
- (B) $\vert F(\omega)\vert > \int_{-\infty}^{\infty} \vert f(t)\vert\thinspace dt$
- (C) $\vert F(\omega)\vert \le \int_{-\infty}^{\infty} f(t)\thinspace dt$
- (D) $\vert F(\omega)\vert \ge \int_{-\infty}^{\infty} f(t)\thinspace dt$

### EC 2025, Q.51 (2 marks, MSQ)
Consider a non-negative function $f(x)$ which is continuous and bounded over the interval $[2, 8]$. Let $M$ and $m$ denote, respectively, the maximum and the minimum values of $f(x)$ over the interval. Among the combinations of $\alpha$ and $\beta$ given below, choose the one(s) for which the inequality $\beta \le \int_{2}^{8} f(x)\thinspace dx \le \alpha$ is guaranteed to hold.
- (A) $\beta = 5m,\ \alpha = 7M$
- (B) $\beta = 6m,\ \alpha = 5M$
- (C) $\beta = 7m,\ \alpha = 6M$
- (D) $\beta = 7m,\ \alpha = 5M$

### B. Integration inside core subjects

### EC 2007, Q.26 (2 marks, MCQ)
Three functions $f_1(t)$, $f_2(t)$ and $f_3(t)$, which are zero outside the interval $[0, T]$, are shown in the figure. Which of the following statements is correct?

*Figure: three piecewise-constant waveforms on $[0,T]$ with breakpoints at $T/3$ and $2T/3$. $f_1(t)$: $+2$ on $[0,T/3]$, $0$ on $[T/3,2T/3]$, $-2$ on $[2T/3,T]$. $f_2(t)$: $+1$ on $[0,T/3]$, $-1$ on $[T/3,2T/3]$, $+2$ on $[2T/3,T]$. $f_3(t)$: $+1$ on $[0,T/3]$, $-3$ on $[T/3,2T/3]$, $+1$ on $[2T/3,T]$.*
- (A) $f_1(t)$ and $f_2(t)$ are orthogonal
- (B) $f_1(t)$ and $f_3(t)$ are orthogonal
- (C) $f_2(t)$ and $f_3(t)$ are orthogonal
- (D) $f_1(t)$ and $f_2(t)$ are orthonormal

### EC 2008, Q.24 (2 marks, MCQ)
The probability density function (PDF) of a random variable X is as shown below.

*Figure: triangular PDF, zero at $x=-1$, rising linearly to peak value 1 at $x=0$, falling linearly to zero at $x=1$.*

The corresponding cumulative distribution function (CDF) has the form
- (A) *smooth S-shaped curve: 0 at $x=-1$, convex (parabolic) up to the value $1/2$ at $x=0$, then concave, reaching 1 at $x=1$ and staying at 1*
- (B) *straight line rising from 0 at $x=-1$ to 1 at $x=1$ (passing through $1/2$ at $x=0$), flat at 1 afterwards*
- (C) *curve from 0 at $x=-1$ that is concave up to $x=0$ and then convex, rising towards 1 near $x=1$ (inverse-S shape)*
- (D) *rectangular step shape: jumps to $+1$ at $x=-1$, stays at $+1$ until $x=0$, drops to $-1$ and stays at $-1$ until $x=1$*

### EC 2008, Q.29 (2 marks, MCQ)
$P_X(x) = M\exp(-2\vert x\vert) + N\exp(-3\vert x\vert)$ is the probability density function for the real random variable $X$, over the entire $x$ axis. $M$ and $N$ are both positive real numbers. The equation relating $M$ and $N$ is
- (A) $M + \dfrac{2}{3}N = 1$
- (B) $2M + \dfrac{1}{3}N = 1$
- (C) $M + N = 1$
- (D) $M + N = 3$

### EC 2009, Q.4 (1 mark, MCQ)
A fully charged mobile phone with a 12 V battery is good for a 10 minute talk-time. Assume that, during the talk-time, the battery delivers a constant current of 2 A and its voltage drops linearly from 12 V to 10 V as shown in the figure. How much energy does the battery deliver during this talk-time?

*Figure: $v(t)$ versus $t$, a straight line falling from 12 V at $t=0$ to 10 V at $t=10$ min.*
- (A) 220 J
- (B) 12 kJ
- (C) 13.2 kJ
- (D) 14.4 kJ

### EC 2010, Q.2 (1 mark, MCQ)
The trigonometric Fourier series for the waveform $f(t)$ shown below contains

*Figure: periodic rectangular waveform of period $T$, even about $t=0$: $f(t)=A$ for $\vert t\vert < T/4$ and $f(t)=-2A$ for $T/4 < \vert t\vert < 3T/4$, repeating (so $+A$ again for $3T/4 < \vert t\vert < 5T/4$); time axis marked $-T, -3T/4, -T/2, -T/4, 0, T/4, T/2, 3T/4, T$.*
- (A) only cosine terms and zero value for the dc component
- (B) only cosine terms and a positive value for the dc component
- (C) only cosine terms and a negative value for the dc component
- (D) only sine terms and a negative value for the dc component

### EC 2011, Q.43 (2 marks, MCQ)
An input $x(t) = \exp(-2t)u(t) + \delta(t-6)$ is applied to an LTI system with impulse response $h(t) = u(t)$. The output is
- (A) $[1 - \exp(-2t)]\thinspace u(t) + u(t+6)$
- (B) $[1 - \exp(-2t)]\thinspace u(t) + u(t-6)$
- (C) $0.5[1 - \exp(-2t)]\thinspace u(t) + u(t+6)$
- (D) $0.5[1 - \exp(-2t)]\thinspace u(t) + u(t-6)$

### EC 2013, Q.8 (1 mark, MCQ)
The impulse response of a system is $h(t) = t\thinspace u(t)$. For an input $u(t-1)$, the output is
- (A) $\dfrac{t^2}{2}u(t)$
- (B) $\dfrac{t(t-1)}{2}u(t-1)$
- (C) $\dfrac{(t-1)^2}{2}u(t-1)$
- (D) $\dfrac{t^2-1}{2}u(t-1)$

### EC 2013, Q.33 (2 marks, MCQ)
The impulse response of a continuous time system is given by $h(t) = \delta(t-1) + \delta(t-3)$. The value of the step response at $t = 2$ is
- (A) 0
- (B) 1
- (C) 2
- (D) 3

### EC 2014 Set 1, Q.19 (1 mark, NAT)
A continuous, linear time-invariant filter has an impulse response $h(t)$ described by $h(t) = 3$ for $0 \le t \le 3$, and $h(t) = 0$ otherwise. When a constant input of value 5 is applied to this filter, the steady state output is ______

### EC 2014 Set 1, Q.32 (2 marks, NAT)
A periodic variable x is shown in the figure as a function of time. The root-mean-square (rms) value of x is ______
*Figure: periodic waveform of period T; in each period x rises linearly from 0 to 1 over the first T/2 (ramp), drops instantly to 0 and stays 0 for the remaining T/2.*

### EC 2014 Set 2, Q.49 (2 marks, NAT)
The input to a 1-bit quantizer is a random variable $X$ with pdf $f_X(x) = 2e^{-2x}$ for $x \ge 0$ and $f_X(x) = 0$ for $x < 0$. For outputs to be of equal probability, the quantizer threshold should be ______

### EC 2014 Set 4, Q.3 (1 mark, NAT)
Let $X$ be a zero mean unit variance Gaussian random variable. $E[\vert X\vert]$ is equal to ______

### EC 2014 Set 4, Q.53 (2 marks, NAT)
The electric field (assumed to be one-dimensional) between two points A and B is shown. Let $\psi_A$ and $\psi_B$ be the electrostatic potentials at A and B, respectively. The value of $\psi_B - \psi_A$ in Volts is ______
*Figure: field versus position from A (left) to B (right): 0 kV/cm at A, jumps to 20 kV/cm, rises linearly from 20 kV/cm to 40 kV/cm over a width of 5 μm, then drops back to 0 kV/cm up to B.*

### EC 2015 Set 1, Q.28 (1 mark, NAT)
The waveform of a periodic signal $x(t)$ is shown in the figure. A signal $g(t)$ is defined by $g(t) = x\left(\dfrac{t-1}{2}\right)$. The average power of $g(t)$ is ______

*Figure: $x(t)$ is periodic with period 3; in one period it is a straight line falling from $+3$ at $t=-1$ through $0$ at $t=0$ to $-3$ at $t=1$ (that is $x(t)=-3t$ for $-1<t<1$), then $x(t)=0$ for $1<t<2$; the same ramp repeats from $+3$ at $t=2$ to $-3$ at $t=4$ and from $+3$ at $t=-4$ to $-3$ at $t=-2$.*

### EC 2015 Set 3, Q.60 (2 marks, NAT)
The variance of the random variable $X$ with probability density function $f(x) = \dfrac{1}{2}\vert x\vert e^{-\vert x\vert}$ is ______

### EC 2016 Set 2, Q.10 (1 mark, NAT)
The energy of the signal $x(t) = \dfrac{\sin(4\pi t)}{4\pi t}$ is ______

### EC 2017 Set 1, Q.50 (2 marks, MCQ)
In binary frequency shift keying (FSK), the given signal waveforms are $u_0(t) = 5\cos(20000\pi t);\ 0 \le t \le T$, and $u_1(t) = 5\cos(22000\pi t);\ 0 \le t \le T$, where $T$ is the bit-duration interval and $t$ is in seconds. Both $u_0(t)$ and $u_1(t)$ are zero outside the interval $0 \le t \le T$. With a matched filter (correlator) based receiver, the smallest positive value of $T$ (in milliseconds) required to have $u_0(t)$ and $u_1(t)$ uncorrelated is
- (A) 0.25 ms
- (B) 0.5 ms
- (C) 0.75 ms
- (D) 1.0 ms

### EC 2017 Set 2, Q.12 (1 mark, NAT)
The output $V_0$ of the diode circuit shown in the figure is connected to an averaging DC voltmeter. The reading on the DC voltmeter in Volts, neglecting the voltage drop across the diode, is ______

*Figure: a source $10\sin\omega t$, $f = 50$ Hz, feeds a series diode (anode at the source) and then a $1\ \text{k}\Omega$ resistor to ground; $V_0$ is taken across the resistor (half-wave rectifier).*

### EC 2017 Set 2, Q.34 (2 marks, NAT)
The transfer function of a causal LTI system is $H(s) = 1/s$. If the input to the system is $x(t) = [\sin(t)/\pi t]\thinspace u(t)$, where $u(t)$ is a unit step function, the system output $y(t)$ as $t \to \infty$ is ______

### EC 2017 Set 2, Q.35 (2 marks, NAT)
Consider the parallel combination of two LTI systems shown in the figure. The impulse responses of the systems are $h_1(t) = 2\delta(t+2) - 3\delta(t+1)$ and $h_2(t) = \delta(t-2)$. If the input $x(t)$ is a unit step signal, then the energy of $y(t)$ is ______

*Figure: $x(t)$ feeds two branches $h_1(t)$ and $h_2(t)$ in parallel; their outputs are added to give $y(t)$.*

### EC 2020, Q.52 (2 marks, NAT)
$X(\omega)$ is the Fourier transform of $x(t)$ shown below. The value of $\int_{-\infty}^{\infty} \vert X(\omega)\vert^2\thinspace  d\omega$ (rounded off to two decimal places) is ______

*Figure: $x(t)$ is piecewise linear through the points $(-1,0)$, $(0,1)$, $(1,3)$, $(2,1)$, $(3,0)$ and is zero for $t<-1$ and $t>3$.*

### EC 2022, Q.33 (1 mark, NAT)
Let $x_1(t) = e^{-t}u(t)$ and $x_2(t) = u(t) - u(t-2)$, where $u(\cdot)$ denotes the unit step function. If $y(t)$ denotes the convolution of $x_1(t)$ and $x_2(t)$, then $\lim_{t\to\infty} y(t) =$ ______ (rounded off to one decimal place).

### EC 2023, Q.58 (2 marks, NAT)
Let $x_1(t) = u(t+1.5) - u(t-1.5)$ and $x_2(t)$ is shown in the figure below. For $y(t) = x_1(t) * x_2(t)$, the $\int_{-\infty}^{\infty} y(t)\thinspace dt$ is ______ (rounded off to the nearest integer).

*Figure: $x_2(t)$ consists of an impulse of strength 1 at $t=-3$, a rectangular pulse of height 1 from $t=-1$ to $t=1$, and an impulse of strength 2 at $t=2$.*

### EC 2023, Q.59 (2 marks, NAT)
Let $X(t)$ be a white Gaussian noise with power spectral density $\dfrac{1}{2}$ W/Hz. If $X(t)$ is input to an LTI system with impulse response $e^{-t}u(t)$. The average power of the system output is ______ W (rounded off to two decimal places).

### EC 2026, Q.37 (2 marks, MCQ)
The continuous time signal $x(t)$ is real, periodic with period $T$ and satisfies the Dirichlet conditions. The Fourier series representation of $x(t)=\sum_{-\infty}^{\infty} a_n e^{j\left(\frac{2\pi n t}{T}\right)}$ and $x(t)$ satisfies the following: $x\left(t-\dfrac{T}{2}\right) = -x(t)$. For any integer $m$, which of the following options is correct?
- (A) $a_{2m} = 0$
- (B) $a_{2m} = 1$
- (C) $a_{2m} = a_{2m+1}$
- (D) $a_{2m} = -1$

### EC 2026, Q.43 (2 marks, MCQ)
Consider a real signal $x(t)$, $-\infty < t < \infty$, such that $x(t) = 0$ for $t < 0$, $x(t) = 2$ for $0 \le t < 1$ and $x(t) = 0$ for $t \ge 1$. Let $E[x(t)] = \int_{-\infty}^{\infty} [x(t)]^2\thinspace dt$. Which of the following options correctly represents the ratio, $E[x(t)]/E[3\thinspace x(-3t+5)]$?
- (A) 3
- (B) 1
- (C) 1/3
- (D) 1/9

### EC 2026, Q.58 (2 marks, MSQ)
Let $x_1(t) = \cos(2\pi n t)$ and $x_2(t) = 2\sin(4\pi n t)$ represent two sinusoids for a positive integer $n$ and $-\infty < t < \infty$. Which of the following statements about $x_1(t)$ and $x_2(t)$ is/are valid?
- (A) $x_1(t)$ and $x_2(t)$ are orthogonal to each other over $0 \le t < 1/n$.
- (B) $x_1(t)$ and $x_2(t)$ are orthonormal to each other over $0 \le t < 1/n$.
- (C) $x_2(t)$ is a harmonic of $x_1(t)$.
- (D) $x_1(t)$ and $x_2(t)$ are non-orthogonal to each other over $0 \le t < 1/(2n)$.

## IN (Instrumentation)

### A. Integration (mathematics and aptitude)

### IN 2014, Q.3 (1 mark, MCQ)
The figure shows the plot of $y$ as a function of $x$

*Figure: one smooth curve through the origin (marked 0,0) on axes $x$ from $-4$ to 4 and $y$ from $-5$ to 5; the right branch ($x>0$) is labelled $y=\dfrac{x^{2}}{2}$ and the left branch ($x<0$) is labelled $y=-\dfrac{x^{2}}{2}$.*

The function shown is the solution of the differential equation (assuming all initial conditions to be zero) is :
- (A) $\dfrac{d^{2}y}{dx^{2}}=1$
- (B) $\dfrac{dy}{dx}=x$
- (C) $\dfrac{dy}{dx}=-x$
- (D) $\dfrac{dy}{dx}=\vert x\vert$

### IN 2016, GA Q.6 (2 marks, MCQ)
The velocity V of a vehicle along a straight line is measured in m/s and plotted as shown with respect to time in seconds. At the end of the 7 seconds, how much will the odometer reading increase by (in m)?

*Figure: V (m/s) against Time (s), straight segments joining the points $(0,0)$, $(1,1)$, $(2,1)$, $(3,2)$, $(4,0)$, $(5,0)$, $(6,-1)$, $(7,0)$.*
- (A) 0
- (B) 3
- (C) 4
- (D) 5

*Note: the same aptitude question is in EC 2016 Set 3.*

### IN 2016, GA Q.9 (2 marks, MCQ)
Find the area bounded by the lines $3x+2y=14$, $2x-3y=5$ in the first quadrant.
- (A) 14.95
- (B) 15.25
- (C) 15.70
- (D) 20.35

*Note: the same aptitude question is in EC 2016 Set 3.*

### IN 2018, Q.29 (2 marks, MCQ)
Consider the following equations

$\dfrac{\partial V(x,y)}{\partial x}=px^{2}+y^{2}+2xy$

$\dfrac{\partial V(x,y)}{\partial y}=x^{2}+qy^{2}+2xy$

where $p$ and $q$ are constants. $V(x,y)$ that satisfies the above equations is
- (A) $p\dfrac{x^{3}}{3}+q\dfrac{y^{3}}{3}+2xy+6$
- (B) $p\dfrac{x^{3}}{3}+q\dfrac{y^{3}}{3}+5$
- (C) $p\dfrac{x^{3}}{3}+q\dfrac{y^{3}}{3}+x^{2}y+xy^{2}+xy$
- (D) $p\dfrac{x^{3}}{3}+q\dfrac{y^{3}}{3}+x^{2}y+xy^{2}$

### IN 2020, GA Q.5 (1 mark, MCQ)
Define $[x]$ as the greatest integer less than or equal to $x$, for each $x\in(-\infty,\infty)$. If $y=[x]$, then area under $y$ for $x\in[1,4]$ is ______.
- (A) 1
- (B) 3
- (C) 4
- (D) 6

### IN 2025, Q.38 (2 marks, MCQ)
The value of the integral $\displaystyle\int_{-\pi}^{\pi}\left(\cos^{6}x+\cos^{4}x\right)dx$ is
- (A) $\dfrac{\pi}{2}$
- (B) $\dfrac{5\pi}{8}$
- (C) $\dfrac{11\pi}{8}$
- (D) $\dfrac{9\pi}{8}$

### IN 2026, Q.57 (2 marks, NAT)
Let $f(t)=\begin{cases}1, & t\in[0,2]\\ -t+3, & t\in[2,3]\\ 0, & \text{otherwise}\end{cases}$

Then $\displaystyle\int_{-\infty}^{\infty} f(\tau)\thinspace d\tau=$ ______. (rounded off to one decimal place)

### B. Integration inside core subjects

### IN 2007, Q.27 (2 marks, MCQ)
Assume that the duration in minutes of a telephone conversation follows the exponential distribution $f(x)=\dfrac{1}{5}e^{-x/5},\ x\ge 0$. The probability that the conversation will exceed five minutes is
- (A) $\dfrac{1}{e}$
- (B) $1-\dfrac{1}{e}$
- (C) $\dfrac{1}{e^{2}}$
- (D) $1-\dfrac{1}{e^{2}}$

### IN 2007, Q.57 (2 marks, MCQ)
The signals $x(t)$ and $h(t)$ shown in the figures are convolved to yield $y(t)$.

*Figure: $x(t)$ is two impulses, $+1$ at $t=-1$ and $-1$ at $t=1$, i.e. $x(t)=\delta(t+1)-\delta(t-1)$. $h(t)$ is a triangle that is 0 at $t=0$, rises linearly to 1 at $t=2$ and falls linearly to 0 at $t=4$.*

Which one of the following figures represents the output $y(t)$?
- (A) *piecewise-linear: 0 at $t=-1$, up to $+1$ at $t=1$, straight down through 0 at $t=3$ to $-1$ at $t=5$, back to 0 at $t=7$*
- (B) *piecewise-linear: 0 at $t=0$, up to $+1$ at $t=2$, straight down to $-1$ at $t=4$, back to 0 at $t=6$*
- (C) *trapezoid: 0 at $t=-1$, up to $+1$ at $t=1$, flat at $+1$ until $t=3$, down to 0 at $t=5$*
- (D) *piecewise-linear: 0 at $t=-1$, up to $+1$ at $t=1$, straight down to $-1$ at $t=3$, back to 0 at $t=5$*

### IN 2008, Q.15 (1 mark, MCQ)
If a current of $\left[-6\sqrt{2}\sin(100\pi t)+6\sqrt{2}\cos\left(300\pi t+\dfrac{\pi}{4}\right)+6\sqrt{2}\right]$ A is passed through a true RMS ammeter, the meter reading will be
- (A) $6\sqrt{2}$ A
- (B) $\sqrt{126}$ A
- (C) 12 A
- (D) $\sqrt{216}$ A

### IN 2008, Q.25 (2 marks, MCQ)
Consider a Gaussian distributed random variable with zero mean and standard deviation $\sigma$. The value of its cumulative distribution function at the origin will be
- (A) 0
- (B) 0.5
- (C) 1
- (D) $10\sigma$

### IN 2008, Q.26 (2 marks, MCQ)
A random variable is uniformly distributed over the interval 2 to 10. Its variance will be
- (A) $\dfrac{16}{3}$
- (B) 6
- (C) $\dfrac{256}{9}$
- (D) 36

### IN 2008, Q.27 (2 marks, MCQ)
The Fourier transform of $x(t)=e^{-at}u(-t)$, where $u(t)$ is the unit step function,
- (A) exists for any real value of $a$
- (B) does not exist for any real value of $a$
- (C) exists if the real value of $a$ is strictly negative
- (D) exists if the real value of $a$ is strictly positive

### IN 2009, Q.40 (2 marks, MCQ)
The root mean squared value of $x(t)=3+2\sin(t)\cos(2t)$ is
- (A) $\sqrt{3}$
- (B) $\sqrt{8}$
- (C) $\sqrt{10}$
- (D) $\sqrt{11}$

### IN 2010, Q.10 (1 mark, MCQ)
$f(x)$, shown in the adjoining figure, is represented by $f(x)=a_{0}+\displaystyle\sum_{n=1}^{\infty}\lbrace a_{n}\cos(nx)+b_{n}\sin(nx)\rbrace $. The value of $a_{0}$ is

*Figure: $f(x)$ has period $2\pi$. On $0<x<\pi$ it rises linearly from 1.0 to 1.5; on $\pi<x<2\pi$ it falls linearly from $-1.0$ to $-1.5$; the same pattern repeats on every interval of length $2\pi$.*
- (A) 0
- (B) $\pi/2$
- (C) $\pi$
- (D) $2\pi$

### IN 2010, Q.21 (1 mark, MCQ)
The integral $\displaystyle\int_{-\infty}^{\infty} \delta(t-\pi/6)\thinspace 6\sin(t)\thinspace dt$ evaluates to
- (A) 6
- (B) 3
- (C) 1.5
- (D) 0

### IN 2010, Q.22 (1 mark, MCQ)
The deflection angle of the pointer of an ideal moving iron ammeter is 20° for 1.0 ampere dc current. If a current of $3\sin(314t)$ amperes is passed through the ammeter then the deflection angle is
- (A) 0°
- (B) 42°
- (C) 60°
- (D) 90°

### IN 2011, Q.6 (1 mark, MCQ)
The integral $\dfrac{1}{\sqrt{2\pi}}\displaystyle\int_{-\infty}^{\infty} t^{2}e^{-t^{2}/2}\thinspace \delta(1-2t)\thinspace dt$ is equal to
- (A) $\dfrac{1}{8\sqrt{2\pi}}e^{-1/8}$
- (B) $\dfrac{1}{4\sqrt{2\pi}}e^{-1/8}$
- (C) $\dfrac{1}{\sqrt{2\pi}}e^{-1/2}$
- (D) 1

### IN 2012, Q.23 (1 mark, MCQ)
A periodic voltage waveform observed on an oscilloscope across a load is shown. A permanent magnet moving coil (PMMC) meter connected across the same load reads

*Figure: one period is 20 ms. $v(t)$ rises linearly from 0 V at $t=0$ to 10 V at $t=10$ ms, is $-5$ V from 10 ms to 12 ms, and is $+5$ V from 12 ms to 20 ms.*
- (A) 4 V
- (B) 5 V
- (C) 8 V
- (D) 10 V

### IN 2012, Q.24 (1 mark, MCQ) **(reconstructed)**
For the circuit shown in the figure, the voltage and current expressions are
$v(t)=E_{1}\sin(\omega t)+E_{3}\sin(3\omega t)$ and $i(t)=I_{1}\sin(\omega t-\phi_{1})+I_{3}\sin(3\omega t-\phi_{3})+I_{5}\sin(5\omega t)$.
The average power measured by the Wattmeter is

*Figure: source $v(t)$ feeds a load carrying current $i(t)$; the wattmeter current coil is in series with the load and its potential coil is across the source, so it reads the average of $v(t)\thinspace i(t)$.*
- (A) $\dfrac{1}{2}E_{1}I_{1}\cos\phi_{1}$
- (B) $\dfrac{1}{2}\left[E_{1}I_{1}\cos\phi_{1}+E_{1}I_{3}\cos\phi_{3}+E_{1}I_{5}\right]$
- (C) $\dfrac{1}{2}\left[E_{1}I_{1}\cos\phi_{1}+E_{3}I_{3}\cos\phi_{3}\right]$
- (D) $\dfrac{1}{2}\left[E_{1}I_{1}\cos\phi_{1}+E_{3}I_{1}\cos\phi_{1}\right]$

### IN 2013, Q.11 (1 mark, MCQ)
Assuming zero initial condition, the response $y(t)$ of the system given below to a unit step input $u(t)$ is

*Figure: a single block with transfer function $\dfrac{1}{s}$ between $U(s)$ and $Y(s)$ (a pure integrator).*
- (A) $u(t)$
- (B) $t\thinspace u(t)$
- (C) $\dfrac{t^{2}}{2}u(t)$
- (D) $e^{-t}u(t)$

### IN 2013, Q.16 (1 mark, MCQ)
A continuous random variable $X$ has a probability density function $f(x)=e^{-x},\ 0<x<\infty$. Then $P\lbrace X>1\rbrace $ is
- (A) 0.368
- (B) 0.5
- (C) 0.632
- (D) 1.0

### IN 2013, Q.20 (1 mark, MCQ)
The impulse response of a system is $h(t)=t\thinspace u(t)$. For an input $u(t-1)$, the output is
- (A) $\dfrac{t^{2}}{2}u(t)$
- (B) $\dfrac{t(t-1)}{2}u(t-1)$
- (C) $\dfrac{(t-1)^{2}}{2}u(t-1)$
- (D) $\dfrac{t^{2}-1}{2}u(t-1)$

### IN 2013, Q.34 (2 marks, MCQ)
The impulse response of a continuous time system is given by $h(t)=\delta(t-1)+\delta(t-3)$. The value of the step response at $t=2$ is
- (A) 0
- (B) 1
- (C) 2
- (D) 3

### IN 2014, Q.2 (1 mark, NAT)
Given that $x$ is a random variable in the range $[0,\infty]$ with a probability density function $\dfrac{e^{-x/2}}{K}$, the value of the constant $K$ is ______

### IN 2015, Q.37 (2 marks, NAT)
The probability density function of a random variable $X$ is $p_{X}(x)=e^{-x}$ for $x\ge 0$ and 0 otherwise. The expected value of the function $g_{X}(x)=e^{3x/4}$ is ______

### IN 2016, Q.8 (1 mark, NAT)
A current $i(t)$ shown in the figure below is passed through a 1 F capacitor that had zero initial charge. The voltage across the capacitor for $t>2$ s in **volt** is ______

*Figure: $i(t)$ is a rectangular pulse of 8 A from $t=1$ s to $t=2$ s and zero at all other times.*

### IN 2016, Q.36 (2 marks, MCQ)
For the periodic signal $x(t)$ shown below with period $T=8$ s, the power in the $10^{\text{th}}$ harmonic is

*Figure: square wave, $x(t)=+1$ for $0<t<4$ and $x(t)=-1$ for $4<t<8$ (also $-1$ for $-4<t<0$), repeating every 8 s.*
- (A) 0
- (B) $\dfrac{1}{2}\left(\dfrac{2}{10\pi}\right)^{2}$
- (C) $\dfrac{1}{2}\left(\dfrac{4}{10\pi}\right)^{2}$
- (D) $\dfrac{1}{2}\left(\dfrac{4}{5\pi}\right)^{2}$

### IN 2017, Q.21 (1 mark, MCQ)
A current waveform, $i(t)$, shown in the figure, is passed through a Permanent Magnet Moving Coil (PMMC) type ammeter. The reading of the ammeter up to two decimal places is

*Figure: period 2 ms. $i(t)$ rises linearly from 0 A at $t=0$ to 1 A at $t=1$ ms, then is $-1$ A from 1 ms to 2 ms; this repeats.*
- (A) $-0.25$ A
- (B) $-0.12$ A
- (C) 0.37 A
- (D) 0.5 A

### IN 2018, Q.10 (1 mark, MCQ)
Consider signal $x(t)=\begin{cases}1, & \vert t\vert\le 2\\ 0, & \vert t\vert>2\end{cases}$. Let $\delta(t)$ denote the unit impulse (Dirac-delta) function. The value of the integral $\displaystyle\int_{0}^{5} 2x(t-3)\thinspace \delta(t-4)\thinspace dt$ is
- (A) 2
- (B) 1
- (C) 0
- (D) 3

### IN 2019, Q.27 (2 marks, MCQ)
The function $p(x)$ is given by $p(x)=A/x^{\mu}$ where $A$ and $\mu$ are constants with $\mu>1$ and $1\le x<\infty$ and $p(x)=0$ for $-\infty<x<1$. For $p(x)$ to be a probability density function, the value of $A$ should be equal to
- (A) $\mu-1$
- (B) $\mu+1$
- (C) $1/(\mu-1)$
- (D) $1/(\mu+1)$

### IN 2019, Q.41 (2 marks, MCQ)
A pulsed laser emits rectangular pulses of width 1 nanosecond at a repetition rate of 1 kHz. If the average power output is 1 mW, the average power over a single pulse duration, in watts, is
- (A) 1
- (B) 10
- (C) 100
- (D) 1000

### IN 2020, Q.19 (1 mark, NAT)
Consider the signal $x(t)=e^{-\vert t\vert}$. Let $X(j\omega)=\displaystyle\int_{-\infty}^{\infty}x(t)\thinspace e^{-j\omega t}\thinspace dt$ be the Fourier transform of $x(t)$. The value of $X(j0)$ is ______

### IN 2021, Q.43 (2 marks, NAT)
Given $y(t)=e^{-3t}u(t)*u(t+3)$, where $*$ denotes convolution operation. The value of $y(t)$ as $t\to\infty$ is ______ (rounded off to two decimal places).

### IN 2021, Q.50 (2 marks, NAT)
A 3½ digit, rectifier type digital meter is set to read in its 2000 V range. A symmetrical square wave of frequency 50 Hz and amplitude ±100 V is measured using the meter. The meter will read ______

### IN 2022, Q.13 (1 mark, MCQ)
A periodic function $f(x)$, with period 2, is defined as
$f(x)=\begin{cases}-1-x, & -1\le x<0\\ 1-x, & 0<x\le 1\end{cases}$

The Fourier series of this function contains ______
- (A) Both $\cos(n\pi x)$ and $\sin(n\pi x)$ where $n=1,2,3,\ldots$
- (B) Only $\sin(n\pi x)$ where $n=1,2,3,\ldots$
- (C) Only $\cos(n\pi x)$ where $n=1,2,3,\ldots$
- (D) Only $\cos(2n\pi x)$ where $n=1,2,3,\ldots$

### IN 2024, Q.30 (1 mark, NAT)
The voltage applied and the current drawn by a circuit are
$v(t)=95+200\cos(120\pi t)+90\cos(360\pi t-60^{\circ})$ V
$i(t)=4\cos(120\pi t-60^{\circ})+1.5\cos(240\pi t-75^{\circ})$ A
The average power absorbed by the circuit is ______ W (rounded off to nearest integer).

### IN 2024, Q.31 (1 mark, NAT)
The current $i(t)$ drawn by a circuit is given as
$i(t)=4+30\cos(t)-20\sin(t)+15\cos(3t)-10\sin(3t)$ A
The root-mean-square value of $i(t)$ is ______ A (rounded off to one decimal place).

### IN 2024, Q.36 (2 marks, MCQ)
A wire of circular cross section with radius $a$ is shown in the figure. The current density is given by $\mathbf{J}=ks^{2}$, where $k$ is a constant, $s$ is the radial distance from the axis and $0\le s\le a$. The total current $I$ in the wire is

*Figure: a straight cylindrical wire of radius $a$; the current $I$ flows along the axis.*
- (A) $\dfrac{\pi k a^{4}}{2}$
- (B) $\dfrac{2\pi k a^{3}}{3}$
- (C) $\dfrac{\pi k a^{3}}{2}$
- (D) $\dfrac{\pi k a^{4}}{4}$

### IN 2024, Q.59 (2 marks, NAT)
In the circuit shown, assume the opamp is ideal and the initial charge on the capacitor is zero. The output voltage at time $t=2$ ms is ______ V (rounded off to one decimal place).

*Figure: $V_{in}$ is a train of 5 V rectangular pulses, 5 V for $0<t<1$ ms, 0 for $1<t<2$ ms, 5 V for $2<t<3$ ms. $V_{in}$ is connected through 1 kΩ to the inverting input of the op-amp; a 2 µF capacitor is connected from the inverting input to the output $V_{out}$; the non-inverting input is grounded; supplies are $V_{CC}$ and $-V_{EE}$.*

### IN 2024, Q.65 (2 marks, NAT)
A random variable $X$ has a probability density function
$f_{X}(x)=\begin{cases}e^{-x}, & x\ge 0\\ 0, & \text{otherwise}\end{cases}$

The probability of $X>2$ is ______ (rounded off to three decimal places).

## CE (Civil)

### A. Integration (mathematics and aptitude)

### CE 2007, Q.25 (2 marks, MCQ)
Evaluate $\int_0^{\infty}\dfrac{\sin t}{t}\thinspace dt$

- (A) $\pi$
- (B) $\dfrac{\pi}{2}$
- (C) $\dfrac{\pi}{4}$
- (D) $\dfrac{\pi}{8}$

### CE 2010, Q.30 (2 marks, MCQ)
A parabolic cable is held between two supports at the same level. The horizontal span between the supports is $L$. The sag at the mid-span is $h$. The equation of the parabola is $y=4h\dfrac{x^2}{L^2}$, where $x$ is the horizontal coordinate and $y$ is the vertical coordinate with the origin at the centre of the cable. The expression for the total length of the cable is

- (A) $\int_0^{L}\sqrt{1+64\dfrac{h^2x^2}{L^4}}\thinspace dx$
- (B) $2\int_0^{L/2}\sqrt{1+64\dfrac{h^3x^2}{L^4}}\thinspace dx$
- (C) $\int_0^{L/2}\sqrt{1+64\dfrac{h^2x^2}{L^4}}\thinspace dx$
- (D) $2\int_0^{L/2}\sqrt{1+64\dfrac{h^2x^2}{L^4}}\thinspace dx$

### CE 2011, Q.28 (2 marks, MCQ)
What is the value of the definite integral, $\int_0^{a}\dfrac{\sqrt{x}}{\sqrt{x}+\sqrt{a-x}}\thinspace dx$ ?

- (A) $0$
- (B) $\dfrac{a}{2}$
- (C) $a$
- (D) $2a$

### CE 2013, Q.28 (2 marks, MCQ)
The solution for $\int_0^{\pi/6}\cos^4 3\theta\thinspace \sin^3 6\theta\thinspace d\theta$ is:

- (A) $0$
- (B) $\dfrac{1}{15}$
- (C) $1$
- (D) $\dfrac{8}{3}$

### CE 2014 Set 2, Q.5 (1 mark, MCQ)
If $\lbrace x\rbrace $ is a continuous, real valued random variable defined over the interval $(-\infty,+\infty)$ and its occurrence is defined by the density function given as: $f(x)=\dfrac{1}{\sqrt{2\pi}\thinspace b}\thinspace e^{-\frac{1}{2}\left(\frac{x-a}{b}\right)^2}$ where $a$ and $b$ are the statistical attributes of the random variable $\lbrace x\rbrace $. The value of the integral $\int_{-\infty}^{a}\dfrac{1}{\sqrt{2\pi}\thinspace b}\thinspace e^{-\frac{1}{2}\left(\frac{x-a}{b}\right)^2}dx$ is

- (A) $1$
- (B) $0.5$
- (C) $\pi$
- (D) $\dfrac{\pi}{2}$

### CE 2015 Session 2, Q.13 (1 mark, MCQ)
Given, $i=\sqrt{-1}$, the value of the definite integral, $I=\int_0^{\pi/2}\dfrac{\cos x+i\sin x}{\cos x-i\sin x}\thinspace dx$ is:

- (A) $1$
- (B) $-1$
- (C) $i$
- (D) $-i$

### CE 2016 Set 1, Q.27 (2 marks, MCQ)
The value of $\int_0^{\infty}\dfrac{1}{1+x^2}\thinspace dx+\int_0^{\infty}\dfrac{\sin x}{x}\thinspace dx$ is

- (A) $\dfrac{\pi}{2}$
- (B) $\pi$
- (C) $\dfrac{3\pi}{2}$
- (D) $1$

### CE 2016 Set 1, Q.28 (2 marks, MCQ)
The area of the region bounded by the parabola $y=x^2+1$ and the straight line $x+y=3$ is

- (A) $\dfrac{59}{6}$
- (B) $\dfrac{9}{2}$
- (C) $\dfrac{10}{3}$
- (D) $\dfrac{7}{6}$

### CE 2016 Set 2, Q.29 (2 marks, NAT)
The area between the parabola $x^2=8y$ and the straight line $y=8$ is ______

### CE 2017 Set 1, Q.3 (1 mark, MCQ)
Let $x$ be a continuous variable defined over the interval $(-\infty,\infty)$, and $f(x)=e^{-x-e^{-x}}$. The integral $g(x)=\int f(x)\thinspace dx$ is equal to

- (A) $e^{e^{-x}}$
- (B) $e^{-e^{-x}}$
- (C) $e^{-e^{x}}$
- (D) $e^{-x}$

### CE 2017 Set 2, Q.27 (2 marks, MCQ)
Consider the following definite integral: $I=\int_0^1\dfrac{(\sin^{-1}x)^2}{\sqrt{1-x^2}}\thinspace dx$. The value of the integral is

- (A) $\dfrac{\pi^3}{24}$
- (B) $\dfrac{\pi^3}{12}$
- (C) $\dfrac{\pi^3}{48}$
- (D) $\dfrac{\pi^3}{64}$

### CE 2018 Set 1, Q.26 (2 marks, MCQ)
The value of the integral $\int_0^{\pi}x\cos^2x\thinspace dx$ is

- (A) $\dfrac{\pi^2}{8}$
- (B) $\dfrac{\pi^2}{4}$
- (C) $\dfrac{\pi^2}{2}$
- (D) $\pi^2$

### CE 2019 Set 2, Q.27 (2 marks, MCQ)
Consider the hemi-spherical tank of radius 13 m as shown in the figure (not drawn to scale). What is the volume of water (in m³) when the depth of water at the centre of the tank is 6 m?

*Figure: a hemispherical bowl (open at the top, flat rim uppermost) of radius 13 m, partly filled with water; the water depth measured at the centre, from the lowest point of the bowl up to the water surface, is 6 m.*

- (A) $78\pi$
- (B) $156\pi$
- (C) $396\pi$
- (D) $468\pi$

### CE 2020 Set 1, Q.4 (1 mark, MCQ)
The area of an ellipse represented by an equation $\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}=1$ is

- (A) $\dfrac{\pi ab}{4}$
- (B) $\dfrac{\pi ab}{2}$
- (C) $\pi ab$
- (D) $\dfrac{4\pi ab}{3}$

### CE 2021 Set 2, Q.18 (1 mark, NAT)
The value (round off to one decimal place) of $\int_{-1}^{1}x\thinspace e^{\vert x\vert}\thinspace dx$ is ______

### CE 2022 Set 1, Q.2 (1 mark, MCQ)
Two straight lines pass through the origin $(x_0,y_0)=(0,0)$. One of them passes through the point $(x_1,y_1)=(1,3)$ and the other passes through the point $(x_2,y_2)=(1,2)$. What is the area enclosed between the straight lines in the interval $[0,1]$ on the $x$-axis?

- (A) $0.5$
- (B) $1.0$
- (C) $1.5$
- (D) $2.0$

### CE 2022 Set 2, Q.12 (1 mark, MCQ)
$\int\left(x-\dfrac{x^2}{2}+\dfrac{x^3}{3}-\dfrac{x^4}{4}+\cdots\right)dx$ is equal to

- (A) $\dfrac{1}{1+x}$ + Constant
- (B) $\dfrac{1}{1+x^2}$ + Constant
- (C) $-\dfrac{1}{1-x}$ + Constant
- (D) $-\dfrac{1}{1-x^2}$ + Constant

### CE 2023 Set 1, Q.11 (1 mark, MCQ)
For the integral $I=\int_{-1}^{1}\dfrac{1}{x^2}\thinspace dx$ which of the following statements is TRUE?

- (A) $I=0$
- (B) $I=2$
- (C) $I=-2$
- (D) The integral does not converge

### CE 2025 Set 2, Q.12 (1 mark, MCQ)
Integration of $\ln(x)$ with $x$ i.e., $\int\ln(x)\thinspace dx=$ ______.

- (A) $x\cdot\ln(x)-x$ + Constant
- (B) $x-\ln(x)$ + Constant
- (C) $x\cdot\ln(x)+x$ + Constant
- (D) $\ln(x)-x$ + Constant

### CE 2026 Set 1, Q.36 (2 marks, MCQ)
Let $f(x)$ be a continuous function defined in $[0,2]\to\mathbb{R}$ and satisfying the equation $\int_0^2 f(x)\thinspace [x-f(x)]\thinspace dx=\dfrac{2}{3}$. The value of $f(1)$ is

- (A) $1$
- (B) $2$
- (C) $\dfrac{1}{2}$
- (D) $0$

### B. Integration inside core subjects

### CE 2008, Q.25 (2 marks, MCQ)
If probability density function of a random variable $X$ is $f(x)=x^2$ for $-1\le x\le 1$, and $=0$ for any other value of $x$, then the percentage probability $P\left(-\dfrac{1}{3}\le x\le\dfrac{1}{3}\right)$ is

- (A) $0.247$
- (B) $2.47$
- (C) $24.7$
- (D) $247$

### CE 2013, Q.29 (2 marks, NAT)
Find the value of $\lambda$ such that the function $f(x)$ is a valid probability density function, where $f(x)=\lambda(x-1)(2-x)$ for $1\le x\le 2$, and $=0$ otherwise. ______

### CE 2014 Set 1, Q.3 (1 mark, NAT)
The probability density function of evaporation $E$ on any day during a year in a watershed is given by $f(E)=\dfrac{1}{5}$ for $0\le E\le 5$ mm/day, and $0$ otherwise. The probability that $E$ lies in between 2 and 4 mm/day in a day in the watershed is (in decimal) ______

### CE 2015 Session 2, Q.36 (2 marks, NAT)
The probability density function of a random variable, $x$ is $f(x)=\dfrac{x}{4}(4-x^2)$ for $0\le x\le 2$, and $=0$ otherwise. The mean, $\mu_x$ of the random variable is ______

### CE 2016 Set 1, Q.26 (2 marks, MCQ)
Probability density function of a random variable $X$ is given below: $f(x)=0.25$ if $1\le x\le 5$, and $0$ otherwise. $P(X\le 4)$ is

- (A) $\dfrac{3}{4}$
- (B) $\dfrac{1}{2}$
- (C) $\dfrac{1}{4}$
- (D) $\dfrac{1}{8}$

### CE 2016 Set 2, Q.27 (2 marks, MCQ)
If $f(x)$ and $g(x)$ are two probability density functions, $f(x)=\dfrac{x}{a}+1$ for $-a\le x<0$; $=-\dfrac{x}{a}+1$ for $0\le x\le a$; $=0$ otherwise, and $g(x)=-\dfrac{x}{a}$ for $-a\le x<0$; $=\dfrac{x}{a}$ for $0\le x\le a$; $=0$ otherwise. Which one of the following statements is true?

- (A) Mean of $f(x)$ and $g(x)$ are same; Variance of $f(x)$ and $g(x)$ are same
- (B) Mean of $f(x)$ and $g(x)$ are same; Variance of $f(x)$ and $g(x)$ are different
- (C) Mean of $f(x)$ and $g(x)$ are different; Variance of $f(x)$ and $g(x)$ are same
- (D) Mean of $f(x)$ and $g(x)$ are different; Variance of $f(x)$ and $g(x)$ are different

### CE 2017 Set 1, Q.26 (2 marks, MCQ)
For the function $f(x)=a+bx$, $0\le x\le 1$, to be a valid probability density function, which one of the following statements is correct?

- (A) $a=1,\ b=4$
- (B) $a=0.5,\ b=1$
- (C) $a=0,\ b=1$
- (D) $a=1,\ b=-1$

### CE 2018 Set 2, Q.2 (1 mark, MCQ)
The graph of a function $f(x)$ is shown in the figure. For $f(x)$ to be a valid probability density function, the value of $h$ is

*Figure: $f(x)$ against $x$ is three straight ramps, each starting from zero: from $(0,0)$ up to $(1,h)$, from $(1,0)$ up to $(2,2h)$, and from $(2,0)$ up to $(3,3h)$; $f(x)=0$ outside $0\le x\le 3$.*

- (A) $\dfrac{1}{3}$
- (B) $\dfrac{2}{3}$
- (C) $1$
- (D) $3$

### CE 2019 Set 2, Q.26 (2 marks, MCQ)
The probability density function of a continuous random variable distributed uniformly between $x$ and $y$ (for $y>x$) is

- (A) $\dfrac{1}{x-y}$
- (B) $\dfrac{1}{y-x}$
- (C) $x-y$
- (D) $y-x$

### CE 2020 Set 2, Q.39 (2 marks, NAT)
The Fourier series to represent $x-x^2$ for $-\pi\le x\le\pi$ is given by $x-x^2=\dfrac{a_0}{2}+\sum_{n=1}^{\infty}a_n\cos nx+\sum_{n=1}^{\infty}b_n\sin nx$. The value of $a_0$ (round off to two decimal places), is ______

### CE 2022 Set 1, Q.30 (1 mark, NAT)
The Fourier cosine series of a function is given by: $f(x)=\sum_{n=0}^{\infty}f_n\cos nx$. For $f(x)=\cos^4x$, the numerical value of $(f_4+f_5)$ is ______ (round off to three decimal places)

### CE 2023 Set 1, Q.25 (1 mark, MSQ)
The following function is defined over the interval $[-L,L]$: $f(x)=px^4+qx^5$. If it is expressed as a Fourier series, $f(x)=a_0+\sum_{n=1}^{\infty}\left\lbrace a_n\sin\left(\dfrac{\pi x}{L}\right)+b_n\cos\left(\dfrac{\pi x}{L}\right)\right\rbrace $, which options amongst the following are true?

- (A) $a_n,\ n=1,2,\ldots,\infty$ depend on $p$
- (B) $a_n,\ n=1,2,\ldots,\infty$ depend on $q$
- (C) $b_n,\ n=1,2,\ldots,\infty$ depend on $p$
- (D) $b_n,\ n=1,2,\ldots,\infty$ depend on $q$

### CE 2025 Set 1, Q.13 (1 mark, MCQ)
Which one of the following options is the correct Fourier series of the periodic function $f(x)$ described below: $f(x)=0$ if $-2<x<-1$; $=2k$ if $-1<x<1$; $=0$ if $1<x<2$; period $=4$

- (A) $\dfrac{k}{2}+\dfrac{2k}{\pi}\left(\cos\dfrac{\pi}{2}x-\dfrac{1}{3}\cos\dfrac{3\pi}{2}x+\dfrac{1}{5}\cos\dfrac{5\pi}{2}x-+\cdots\right)$
- (B) $\dfrac{k}{2}+\dfrac{2k}{\pi}\left(\sin\dfrac{\pi}{2}x-\dfrac{1}{3}\sin\dfrac{3\pi}{2}x+\dfrac{1}{5}\sin\dfrac{5\pi}{2}x-+\cdots\right)$
- (C) $k+\dfrac{4k}{\pi}\left(\cos\dfrac{\pi}{2}x-\dfrac{1}{3}\cos\dfrac{3\pi}{2}x+\dfrac{1}{5}\cos\dfrac{5\pi}{2}x-+\cdots\right)$
- (D) $k+\dfrac{4k}{\pi}\left(\sin\dfrac{\pi}{2}x-\dfrac{1}{3}\sin\dfrac{3\pi}{2}x+\dfrac{1}{5}\sin\dfrac{5\pi}{2}x-+\cdots\right)$

### CE 2025 Set 1, Q.63 (2 marks, NAT)
A one-way, single lane road has traffic that consists of 30% trucks and 70% cars. The speed of trucks (in km/h) is a uniform random variable on the interval (30, 60), and the speed of cars (in km/h) is a uniform random variable on the interval (40, 80). The speed limit on the road is 50 km/h. The percentage of vehicles that exceed the speed limit is ______ (rounded off to 1 decimal place).

Note: $X$ is a uniform random variable on the interval $(\alpha,\beta)$, if its probability density function is given by $f(x)=\dfrac{1}{\beta-\alpha}$ for $\alpha<x<\beta$, and $0$ otherwise.

### CE 2026 Set 2, Q.13 (1 mark, MCQ)
Periodic function $f(x)$ is given below: $f(x)=-1$ when $-\pi<x<0$; $=1$ when $0<x<\pi$; and $f(x+2\pi)=f(x)$. The CORRECT option representing the Fourier series expansion of $f(x)$ is:

- (A) $\dfrac{4}{\pi}\left[\sin x+\dfrac{\sin 3x}{3}+\dfrac{\sin 5x}{5}+\cdots\right]$
- (B) $-\dfrac{4}{\pi}\left[\sin x+\dfrac{\sin 3x}{3}+\dfrac{\sin 5x}{5}+\cdots\right]$
- (C) $1+\dfrac{4}{\pi}\left[\sin x+\dfrac{\sin 3x}{3}+\dfrac{\sin 5x}{5}+\cdots\right]$
- (D) $1-\dfrac{4}{\pi}\left[\sin x+\dfrac{\sin 3x}{3}+\dfrac{\sin 5x}{5}+\cdots\right]$

## CH (Chemical)

### A. Integration (mathematics and aptitude)

### CH 2010, Q.30 (2 marks, MCQ)
For a function $g(x)$, if $g(0) = 0$ and $g'(0) = 2$, then $\lim\limits_{x \to 0} \displaystyle\int_0^{g(x)} \dfrac{2t}{x}\thinspace dt$ is equal to
- (A) $\infty$
- (B) $2$
- (C) $0$
- (D) $-\infty$

### CH 2011, Q.28 (2 marks, MCQ)
The value of the improper integral $\displaystyle\int_{-\infty}^{\infty} \dfrac{dx}{(1+x^2)}$ is
- (A) $-2\pi$
- (B) $0$
- (C) $\pi$
- (D) $2\pi$

### CH 2012, Q.27 (2 marks, MCQ) **(reconstructed)**
If $a$ is a constant, then the value of the integral $a^2 \displaystyle\int_0^{\infty} x e^{-ax}\thinspace dx$ is
- (A) $1/a$
- (B) $a$
- (C) $1$
- (D) $0$

### CH 2013, Q.4 (1 mark, MCQ)
Evaluate $\displaystyle\int \dfrac{dx}{e^x - 1}$ (Note: $C$ is a constant of integration.)
- (A) $\dfrac{e^x}{e^x - 1} + C$
- (B) $\dfrac{\ln(e^x - 1)}{e^x} + C$
- (C) $\ln\left(\dfrac{e^x}{e^x - 1}\right) + C$
- (D) $\ln\left(1 - e^{-x}\right) + C$

### CH 2014, Q.3 (1 mark, MCQ)
If $f^*(x)$ is the complex conjugate of $f(x) = \cos(x) + i\thinspace \sin(x)$, then for real $a$ and $b$, $\displaystyle\int_a^b f^*(x) f(x)\thinspace dx$ is ALWAYS
- (A) positive
- (B) negative
- (C) real
- (D) imaginary

### CH 2024, Q.47 (2 marks, MCQ)
Let $r$ and $\theta$ be the polar coordinates defined by $x = r\cos\theta$ and $y = r\sin\theta$. The area of the cardioid $r = a(1-\cos\theta)$, $0 \le \theta \le 2\pi$, is

*Figure: cardioid with its cusp at the origin, opening to the left, crossing the $y$-axis at $a$ and $-a$; a tick at $-a$ is marked on the negative $x$-axis.*
- (A) $\dfrac{3\pi a^2}{2}$
- (B) $\dfrac{2\pi a^2}{3}$
- (C) $3\pi a^2$
- (D) $2\pi a^2$

### CH 2026, Q.41 (2 marks, MCQ)
Consider the following curve in polar coordinates.
$r = 2 - 2\sin\theta$
Which one of the following is the area enclosed by the curve for $0 \le \theta \le 2\pi$ ?
- (A) $3\pi$
- (B) $4\pi$
- (C) $5\pi$
- (D) $6\pi$

### B. Integration inside core subjects

### CH 2007, Q.28 (2 marks, MCQ)
The thickness of a conductive coating in micrometers has a probability density function of $600x^{-2}$ for $100\ \mu\text{m} < x < 120\ \mu\text{m}$. The mean and the variance of the coating thickness is
- (A) $1\ \mu\text{m}$, $108.39\ \mu\text{m}^2$
- (B) $33.83\ \mu\text{m}$, $1\ \mu\text{m}^2$
- (C) $105\ \mu\text{m}$, $11\ \mu\text{m}^2$
- (D) $109.39\ \mu\text{m}$, $33.83\ \mu\text{m}^2$

### CH 2008, Q.75 (2 marks, MCQ)
(Common data for Q.74 and Q.75) A liquid is flowing through a reactor at a constant flow rate. A step input of tracer at a molar flow rate of 1 mol/min is given to the reactor at time $t = 0$. The time variation of the concentration ($C$) of the tracer at the exit of the reactor is as shown in the figure:

*Figure: $C$ (mol/L) versus $t$ (min): $C = 0$ for $0 \le t \le 1$, rises linearly from $0$ at $t = 1$ to $1$ at $t = 5$, and stays at $1$ for $t > 5$.*

The mean residence time of the fluid in the reactor (in minutes) is
- (A) 1
- (B) 2
- (C) 3
- (D) 4

### CH 2009, Q.40 (2 marks, MCQ)
An isothermal pulse test is conducted on a reactor and the variation of the outlet tracer concentration with time is shown below:

*Figure: tracer concentration (mol/m$^3$) versus time (min) is a rectangular pulse: $0$ for $t < 5$, $10$ for $5 \le t \le 10$, $0$ for $t > 10$.*

The mean residence time of the fluid in the reactor (in minutes) is
- (A) 5.0
- (B) 7.5
- (C) 10.0
- (D) 15.0

### CH 2010, Q.13 (1 mark, MCQ)
The Maxwell-Boltzmann velocity distribution for the $x$-component of the velocity, at temperature $T$, is $f(v_x) = \sqrt{\dfrac{m}{2\pi kT}}\thinspace \exp\left(-\dfrac{m v_x^2}{2kT}\right)$. The standard deviation of the distribution is
- (A) $\sqrt{2kT/m}$
- (B) $kT/m$
- (C) $\sqrt{kT/m}$
- (D) $kT/2m$

### CH 2013, Q.35 (2 marks, NAT)
Calculate the heat required (in kJ, up to 1 digit after the decimal point) to raise the temperature of 1 mole of a solid material from 100 °C to 1000 °C. The specific heat ($C_p$) of the material (in J/mol-K) is expressed as $C_p = 20 + 0.005T$, where $T$ is in K. Assume no phase change. ______

### CH 2014, Q.29 (2 marks, MCQ)
Consider the following two normal distributions
$f_1(x) = \exp(-\pi x^2)$
$f_2(x) = \dfrac{1}{2\pi}\exp\left\lbrace -\dfrac{1}{4\pi}\left(x^2 + 2x + 1\right)\right\rbrace $
If $\mu$ and $\sigma$ denote the mean and standard deviation, respectively, then
- (A) $\mu_1 < \mu_2$ and $\sigma_1^2 < \sigma_2^2$
- (B) $\mu_1 < \mu_2$ and $\sigma_1^2 > \sigma_2^2$
- (C) $\mu_1 > \mu_2$ and $\sigma_1^2 < \sigma_2^2$
- (D) $\mu_1 > \mu_2$ and $\sigma_1^2 > \sigma_2^2$

### CH 2015, Q.36 (2 marks, NAT)
The diameters of sand particles in a sample range from 50 to 150 microns. The number of particles of diameter $x$ in the sample is proportional to $\dfrac{1}{50+x}$. The average diameter, in microns, (up to one decimal place) is ______

### CH 2015, Q.58 (2 marks, MCQ)
The impulse response to a tracer pulse experiment for a flow reactor is given below:

*Figure: $C$ (mol/l) versus $t$ (min) is a triangle: rises linearly from $(0, 0)$ to $(2, 5)$, falls linearly to $(4, 0)$, and is $0$ up to $t = 6$.*

In the above figure, $C$ is the exit tracer concentration. The corresponding $E$ or $E_\theta$ (normalized $E$) curve is correctly represented by which of the following choices? Here, $\theta$ is dimensionless time.
- (A) *$E_t$ (min$^{-1}$) versus $t$ (min): triangle from $(0, 0)$ to a peak of $0.25$ at $t = 2$, back to $0$ at $t = 4$*
- (B) *$E_\theta$ versus $\theta$: triangle from $(0, 0)$ to a peak of $2.00$ at $\theta = 1$, back to $0$ at $\theta = 2$*
- (C) *$E_t$ (min$^{-1}$) versus $t$ (min): triangle from $(0, 0)$ to a peak of $0.50$ at $t = 2$, back to $0$ at $t = 4$*
- (D) *$E_t$ (min$^{-1}$) versus $t$ (min): triangle from $(0, 0)$ to a peak of $5.00$ at $t = 2$, back to $0$ at $t = 4$*

### CH 2017, Q.46 (2 marks, NAT)
The C-curve measured during a pulse tracer experiment is shown below. In the figure, $C(t)$ is the concentration of the tracer measured at the reactor exit in mol/liter at time $t$ seconds.

*Figure: $C(t)$ versus $t$ is a triangle: it rises linearly from $(0, 0)$ to $(1, 1)$, falls linearly from $(1, 1)$ to $(2, 0)$, and is $0$ for $2 \le t \le 3$.*

The mean residence time in the reactor, rounded to 1 decimal place, is ______ s.

### CH 2018, Q.25 (1 mark, NAT)
The initial water level in a tank is 4 m. When the valve located at the bottom is opened, the rate of change of water level ($L$) with respect to time ($t$) is, $\dfrac{dL}{dt} = -k\sqrt{t}$, where $k = 0.6\ \text{m s}^{-3/2}$. The level of water (in m) in the tank at time 0.5 s after opening the valve is ______ (rounded off to second decimal place).

### CH 2021, Q.35 (2 marks, NAT)
The probability distribution function of a random variable $X$ is shown in the following figure.

*Figure: $f(x) = 0.5$ for $1 \le x \le 3$ and $f(x) = 0$ elsewhere (a rectangle of height 0.5 between $x = 1$ and $x = 3$).*

From this distribution, random samples with sample size $n = 68$ are taken. If $\bar{X}$ is the sample mean, the standard deviation of the probability distribution of $\bar{X}$, i.e. $\sigma_{\bar{X}}$ is ______ (round off to 3 decimal places).

### CH 2024, Q.12 (1 mark, MCQ)
Consider the normal probability distribution function
$f(x) = \dfrac{4}{\sqrt{2\pi}}\thinspace  e^{-8(x+3)^2}$
If $\mu$ and $\sigma$ are the mean and standard deviation of $f(x)$ respectively, then the ordered pair $(\mu, \sigma)$ is
- (A) $\left(3, \dfrac{1}{4}\right)$
- (B) $\left(-3, \dfrac{1}{4}\right)$
- (C) $(3, 4)$
- (D) $(-3, 4)$

### CH 2025, Q.35 (1 mark, NAT)
The residence-time distribution (RTD) function of a reactor (in $\text{min}^{-1}$) is
$E(t) = 1 - 2t$ for $t \le 0.5$ min, and $E(t) = 0$ for $t > 0.5$ min.
The mean residence time of the reactor is ______ min (rounded off to 2 decimal places).

### CH 2025, Q.37 (2 marks, MCQ)
A probability distribution function is given as
$p(x) = \dfrac{1}{a}$ for $x \in (0, a)$, and $p(x) = 0$ otherwise,
where $a$ is a positive constant. For a function $f(x) = x^2$, the expectation of $f(x)$ is
- (A) $\dfrac{a^2}{3}$
- (B) $\dfrac{a^3}{3}$
- (C) $\dfrac{2a^2}{3}$
- (D) $\dfrac{2a^3}{3}$

### CH 2026, Q.65 (2 marks, NAT)
The velocity profile for a fully developed laminar flow of an incompressible Newtonian fluid, at steady state, through a horizontal infinitely wide and long slit of gap 0.01 m is given by the following equation.
$u(y) = 7.5 - 3 \times 10^{5}\thinspace  y^2$
where $y$ is the vertical distance measured from the center of the slit. The average velocity of the fluid (in $\text{m s}^{-1}$) is ______ (rounded off to the nearest integer).

---

## Out of scope, for later topics

These 176 questions came up in the same search but belong to other topics. They are not solved in the integration guide.

| Paper, question | Kind | What it asks |
|---|---|---|
| EE 2007, Q.23 | numerical integration | Maximum Euler time step for a stable discretised differential equation |
| EE 2007, Q.40 | contour integration | $\oint\frac{dz}{1+z^2}$ around $\vert z-i/2\vert=1$ |
| EE 2008, Q.33 | contour integration | Residue of $X(z)z^{n-1}$ at a double pole $z=a$ |
| EE 2008, Q.37 | numerical integration | One step ($h=0.01$ s) of numerical integration of a first-order ODE with step input |
| EE 2008, Q.39 | transform | Fourier transform of $x(t)+x(-t)$ for a shifted rect pulse |
| EE 2009, Q.33 | double integral | Choose the correct limits for the volume under $f(x,y)$ over the region $x>y^2$, $y>x^2$ |
| EE 2009, Q.40 | line integral | Line integral of $F=(x^2+xy)a_x+(y^2+xy)a_y$ from (0,2) to (2,0) |
| EE 2012, Q.3 | contour integration | $\frac{1}{2\pi j}\oint f(z)dz$ for $f=\frac{1}{z+1}-\frac{2}{z+3}$ around $\vert z+1\vert=1$ |
| EE 2013, Q.24 | line integral | Line integral of a vector field along the x-axis from $x=1$ to $x=2$ |
| EE 2013, Q.36 | contour integration | $\oint\frac{z^2-4}{z^2+4}dz$ around $\vert z-i\vert=2$ |
| EE 2014 Set 1, Q.28 | line integral | Line integral of $F=yz\thinspace \hat i$ around the circle $x^2+y^2=1$ at $z=1$ |
| EE 2014 Set 2, Q.26 | double integral | Change of variables $u=(2x-y)/2$, $v=y/2$ in a double integral |
| EE 2014 Set 3, Q.26 | contour integration | $\oint\frac{z^2}{z^2-1}dz$ around $\vert z-1\vert=1$ |
| EE 2015 Set 2, Q.13 | surface-volume integral & theorems | Match Stokes, Gauss, Divergence and Cauchy theorems with their integral statements |
| EE 2015 Set 2, Q.36 | double integral | Volume under $f(x,y)=e^x$ over the triangle $x=y$, $x=0$, $y=1$ |
| EE 2015 Set 2, Q.62 | numerical integration | Stability of the discrete equations from numerically integrating a harmonic oscillator |
| EE 2016 Set 1, Q.5 | contour integration | $\oint\frac{2z+5}{(z-\frac12)(z^2-4z+5)}dz$ over $\vert z\vert=1$ |
| EE 2016 Set 2, Q.31 | line integral | Line integral of a vector field along the path $(t,t^2,t)$ |
| EE 2016 Set 2, Q.9 | line integral | $\int_C(2xy^2dx+2x^2y\thinspace dy+dz)$ from the origin to (1,1,1) |
| EE 2017 Set 1, Q.17 | double integral | $c\iint_Rxy^2\thinspace dx\thinspace dy$ over a region shown in a figure |
| EE 2017 Set 1, Q.28 | line integral | Complex line integral $\int_C(x^2+iy^2)dz$ along a straight line |
| EE 2017 Set 2, Q.27 | contour integration | $\oint\frac{z^3-2z+3}{z-2}dz$ along $\vert z\vert=3$ |
| EE 2018, Q.13 | contour integration | $\oint\frac{z+1}{z^2-4}dz$ around a unit circle centred at $z=-2$ |
| EE 2018, Q.35 | contour integration | $\oint f(z)dz$ for $f=\frac{z^2}{(z^2-3z+2)^2}$ on $\vert z\vert=4$ |
| EE 2018, Q.40 | transform | Inverse Fourier transform of a first-order $X(\omega)$, then $\ln x(t)$ at $t=1$ |
| EE 2018, Q.42 | line integral | $\int_C(y^2+2yx)dx+(2xy+x^2)dy$ along a circular arc from (3,0) to (0,3) |
| EE 2019, Q.18 | line integral | Line integral of $\nabla f$ along a three-segment path |
| EE 2019, Q.27 | contour integration | Closed-loop integral $\oint\frac{z^3+z^2+8}{z+2}dz$ on $\vert z\vert=5$ |
| EE 2020, Q.40 | surface-volume integral & theorems | Total electric flux of $D$ leaving a cylindrical volume (divergence theorem) |
| EE 2020, Q.44 | line integral | Line integral of $F=a_xy-a_yx$ along the parabola $y=x^2$ |
| EE 2020, Q.5 | contour integration | Complex integral around the unit circle (residue at the origin) |
| EE 2021, Q.28 | contour integration | Contour integral of a rational function around the rectangle with vertices $-1\mp j$, $3\mp j$ (integrand not re-read from the page) |
| EE 2022, Q.51 | line integral | Which expression ($\iint dx\thinspace dy$, $\oint x\thinspace dy$, ...) does not give the area of a region (Green's theorem) |
| EE 2022, Q.52 | surface-volume integral & theorems | $\iiint(\nabla\cdot E)\thinspace dV$ over the unit cube |
| EE 2023, Q.62 | line integral | Line integral of $F=-y\hat i+x\hat j$ around the cardioid $r=1+\cos\theta$ |
| EE 2025, Q.55 | contour integration | $\oint jz\thinspace dz$ around the clockwise unit circle |
| EE 2026, Q.32 | surface-volume integral & theorems | Closed surface integral of $F$ over the unit sphere |
| EE 2026, Q.62 | contour integration | $\left\vert\oint\frac{(z+1)^2}{(z-i)(z-2)}dz\right\vert$ over $\vert z-2-i\vert=3/2$ |
| EC 2007, Q.20 | surface-volume integral & theorems | integral form of Ampere-Maxwell law (Stokes): pick correct $\oint H\cdot dl = \iint (J + \partial D/\partial t)\cdot ds$ |
| EC 2007, Q.27 | contour integration | $\oint_D \dfrac{1}{s^2-1}\thinspace ds$ over semicircular contour of radius 2 |
| EC 2007, Q.50 | transform | $\int_{-\pi}^{\pi} X(e^{j\omega})\thinspace d\omega$ for a 5-point sequence (inverse DTFT property, $=2\pi x[0]$) |
| EC 2008, Q.30 | line integral | integral of $g(x,y)=4x^3+10y^4$ along the straight segment from $(0,0)$ to $(1,2)$ |
| EC 2008, Q.34 | line integral | $2\int_P^Q (x\thinspace dx + y\thinspace dy)$ along a semicircle with $PQ$ as diameter, $P=(1,0)$, $Q=(0,1)$ |
| EC 2009, Q.13 | contour integration | $\oint \dfrac{1+f(z)}{z}\thinspace dz$ on the unit circle, $f(z)=c_0+c_1z^{-1}$ |
| EC 2009, Q.23 | surface-volume integral & theorems | Stokes theorem statement for $\vec V=\nabla\times\vec A$ |
| EC 2009, Q.24 | transform | Laplace transform of $\int_0^t f(\tau)\thinspace d\tau$ in terms of $F(s)$ |
| EC 2010, Q.28 | line integral | $\oint_C \vec A\cdot d\vec l$, $\vec A = xy\thinspace \hat a_x + x^2\thinspace \hat a_y$, around a rectangle ($x$ from $1/\sqrt3$ to $2/\sqrt3$, $y$ from 1 to 3) |
| EC 2011, Q.12 | contour integration | $\oint_c \dfrac{-3z+4}{z^2+4z+5}\thinspace dz$, $c:\vert z\vert=1$ |
| EC 2011, Q.14 | surface-volume integral & theorems | closed-surface integral of Re(Poynting vector) vs radial distance (theory) |
| EC 2011, Q.24 | surface-volume integral & theorems | $\oiint_S 5\vec r\cdot\hat n\thinspace dS$ over closed surface enclosing volume $V$ (divergence theorem) |
| EC 2012, Q.23 | contour integration | $\dfrac{1}{2\pi j}\oint_C f(z)\thinspace dz$, $f(z)=\dfrac{1}{z+1}-\dfrac{2}{z+3}$, $C:\vert z+1\vert=1$ |
| EC 2012, Q.31 | transform | $h(0)$ from Fourier transform $H(j\omega)=(2\cos\omega)(\sin 2\omega)/\omega$ |
| EC 2013, Q.2 | surface-volume integral & theorems | closed-loop line integral $\oint\vec A\cdot d\vec l$ expressed by Stokes theorem |
| EC 2014 Set 1, Q.28 | double integral | volume under z = x+y above triangle 0≤y≤x, 0≤x≤12 (key 862 to 866) |
| EC 2014 Set 1, Q.3 | contour integration | closed integral of (z²−z+4j)/(z+2j) over \|z\|=3 (key C) |
| EC 2014 Set 1, Q.53 | surface-volume integral & theorems | average power of dipole far field through a hemispherical shell (key 55.4 to 55.6) |
| EC 2014 Set 3, Q.29 | double integral | P{X1+X2 ≤ X3} for three iid U[0,1] variables (multiple integral; key 0.15 to 0.18) |
| EC 2014 Set 3, Q.3 | numerical integration | match numerical integration with Simpson's 1/3 rule etc. (key B) |
| EC 2014 Set 4, Q.54 | surface-volume integral & theorems | surface integral of curl F over hemisphere (Stokes; key 3.13 to 3.15) |
| EC 2015 Set 1, Q.14 | contour integration | statements about contour integrals on the unit circle ($\oint z^2dz$, $\frac{1}{2\pi i}\oint \frac{1}{z}dz$, residue of $z/(z^2-1)$); key D |
| EC 2015 Set 2, Q.11 | transform | bilateral Laplace transform of $f(t)=1$ for $a\le t\le b$; key C |
| EC 2015 Set 2, Q.38 | contour integration | $\frac{1}{2\pi j}\oint_C \text{Re}\lbrace z\rbrace \thinspace dz$ on the unit circle; NAT |
| EC 2015 Set 3, Q.13 | contour integration | $\oint_C \frac{dz}{(z-z_0)^{n+1}}$, circle centre $z_0$; key B |
| EC 2015 Set 3, Q.39 | surface-volume integral & theorems | closed surface integral of $\mathbf{D}=2\rho^2\mathbf{a}_\rho+z\thinspace \mathbf{a}_z$ over a cylinder; key 78 to 79 |
| EC 2016 Set 1, Q.26 | double integral | (1/2π)∬(x+y+10)dxdy over disc x²+y²≤4 (key 18 : 22) |
| EC 2016 Set 1, Q.28 | contour integration | −(1/2π)∮ sin z/(z−2πj)³ dz (key −136 : −132) |
| EC 2016 Set 1, Q.29 | double integral | volume of a cylindrical-coordinate region (triple integral; key 4.66 : 4.76) |
| EC 2016 Set 1, Q.30 | transform | Laplace transform of causal periodic square wave (key MTA) |
| EC 2016 Set 1, Q.51 | surface-volume integral & theorems | total current of J through part of a spherical surface (key MTA) |
| EC 2016 Set 1, Q.55 | surface-volume integral & theorems | radiated power from power density C0 cos⁴θ / r² over upper hemisphere (key B) |
| EC 2016 Set 2, Q.27 | line integral | ∮(xy² dx + x²y dy) over unit circle (key −0.03 : 0.03) |
| EC 2016 Set 2, Q.28 | double integral | P(X+Y≤1) for joint pdf x+y on unit square (key 0.32 : 0.34) |
| EC 2016 Set 3, Q.28 | double integral | volume above triangle (2x=3y, y=0, x=3) under plane x+y+z=6 (key 10.0) |
| EC 2016 Set 3, Q.29 | contour integration | (1/2πj)∮ e^z/(z−2) dz with z0 inside / outside (key B) |
| EC 2017 Set 1, Q.28 | line integral | $\int_C(2z\thinspace dx+2y\thinspace dy+2x\thinspace dz)$ along a segment from (0,2,1) to (4,1,-1); key -11.1 to -10.9 |
| EC 2017 Set 2, Q.26 | double integral | the two iterated integrals of $\frac{x-y}{(x+y)^3}$ over the unit square in both orders; key C |
| EC 2017 Set 2, Q.27 | contour integration | $\oint_C \frac{z^2-1}{z^2+1}e^z dz$, $\vert z\vert=3$; key D |
| EC 2018, Q.51 | contour integration | $\frac{1}{\pi j}\oint_C\frac{dz}{z^2-1}$ over a figure-of-eight contour; key 2 to 2 |
| EC 2019, Q.11 | surface-volume integral & theorems | electric flux $\int \vec E\cdot d\hat a$ through a quarter cylinder (Gauss law); key B |
| EC 2019, Q.16 | contour integration | $\frac{1}{2\pi j}\oint (z+\frac{1}{z})^2dz$ on $\vert z\vert=1$; key -0.0001 to 0.0001 |
| EC 2019, Q.19 | change of order | $\int_0^\pi\int_y^\pi \frac{\sin x}{x}\thinspace dx\thinspace dy$; key 1.99 to 2.01 |
| EC 2019, Q.27 | line integral | $\oint_C(x\thinspace dy-y\thinspace dx)$ round a 2x3 rectangle plus semicircle of radius 1 (Green); key C |
| EC 2020, Q.51 | double integral (triple) | $\iiint_S x\thinspace dx\thinspace dy\thinspace dz$ over a prism-like solid shown in a figure (key 2.25) |
| EC 2021, Q.1 | line integral | $\int_C \mathbf{F}\cdot d\mathbf{r}$, $\mathbf{F}=-x\hat i+y\hat j$ over a 45° circular arc of radius 1 (key A) |
| EC 2021, Q.26 | contour integration | $\oint_C \frac{\sin x}{x^2(x^2+4)}dx$, $\vert x-i\vert=2$ (key MTA) |
| EC 2021, Q.37 | surface-volume integral & theorems | net flux of $\mathbf D$ out of cylinder $\rho=3$, $0\le z\le 2$ (key 56.50 to 56.60) |
| EC 2021, Q.41 | transform | $\frac{1}{2\pi}\int_0^{2\pi}X(e^{j\omega})Y(e^{-j\omega})d\omega$ for two given sequences; DTFT Parseval, a discrete sum (key 7.9 to 8.1) |
| EC 2022, Q.11 | line integral | closed path integral of $\mathbf F=x\hat i+y\hat j$ round a contour with two semicircular arcs |
| EC 2022, Q.15 | transform | Fourier transform of $x(t)=t/(1+t^2)^2$ |
| EC 2022, Q.32 | contour integration | $\oint_C \frac{2^z}{z^2-1}dz=-i\pi A$, find $A$ |
| EC 2022, Q.53 | double integral | $\iint_D 3(x^2+y^2)\thinspace dx\thinspace dy$ over triangle $(0,0),(4,4),(4,-4)$ |
| EC 2022, Q.65 | surface-volume integral & theorems | charge enclosed in a unit cube for $\mathbf D=(x^3,y^3,xy^2)$ (divergence theorem) |
| EC 2023, Q.14 | contour integration | $\oint_C \frac{z+2}{z^2+2z+2}dz$ on $\vert z+1-\tfrac32 j\vert=1$ |
| EC 2023, Q.28 | transform | Fourier transform of $e^{-t^2}$, with the note $\int_{-\infty}^{\infty}e^{-y^2}dy=\sqrt\pi$ given |
| EC 2023, Q.37 | line integral | $\int_P^Q (z^2dx+3y^2dy+2xz\thinspace dz)$ along a straight line, $P(1,1,2)$ to $Q(2,3,1)$ |
| EC 2023, Q.55 | double integral | $\iint_R xy\thinspace dx\thinspace dy$ over the square with vertices $(0,0),(1,1),(0,2),(-1,1)$ |
| EC 2024, Q.25 | surface-volume integral & theorems | continuity equation: which integral forms (volume integral of $\partial\rho/\partial t$ vs closed-surface flux of $\rho u$) are equivalent, via divergence theorem (MSQ) |
| EC 2024, Q.43 | contour integration | $\oint_C \dfrac{\sin(\pi z)}{z^2(z-2)}\thinspace dz$ over $\vert z\vert = 3$ |
| EC 2024, Q.44 | transform | Fourier transform of triangle $y(t)$ in terms of $X(f)$ of a scaled/shifted triangle |
| EC 2024, Q.54 | line integral | path-independent $\int_C (F_1dx+F_2dy+F_3dz)$: which statements follow (closed-path zero, potential, curl-free) (MSQ) |
| EC 2025, Q.49 | double integral | total charge on 4 m x 4 m sheet with $\rho_s = 4\vert y\vert$ |
| EC 2025, Q.52 | contour integration | which contour-integral statements on the unit circle are true ($e^z$, $z^n$, $\cos z$, $\sec z$) (MSQ) |
| EC 2026, Q.13 | transform | Laplace transform of $u(t-2) * (t\thinspace u(t))$ |
| EC 2026, Q.61 | double integral | $\iint_R (x^2+y^2-1)\thinspace dx\thinspace dy$ over the square (diamond) with vertices (0,0), (1,1), (2,0), (1,-1) |
| IN 2007, Q.25 | double integral | $\int_0^\infty\int_0^\infty e^{-x^2}e^{-y^2}dx\thinspace dy$ |
| IN 2009, Q.2 | contour integration | $\oint \frac{\sin z}{z}dz$ around a simple closed curve enclosing the origin |
| IN 2010, Q.14 | contour integration | contour integral over the circle $x^2+y^2=16$ of a function with a pole at $z=3j$ |
| IN 2010, Q.28 | double integral | total charge = density 1 C/m² integrated over the half disc $x^2+y^2\le1,\ y\le0$ |
| IN 2011, Q.2 | contour integration | $\oint_C e^{1/z}dz$ over the counter-clockwise unit circle |
| IN 2011, Q.3 | transform | $\frac{1}{2\pi}\int X(\omega)d\omega$ for $x(t)=e^{-t}u(t)$ (inverse Fourier transform at $t=0$) |
| IN 2012, Q.36 | transform | $h(0)$ from the given Fourier transform $H(j\omega)=2\cos\omega\thinspace \sin(2\omega)/\omega$ |
| IN 2012, Q.5 | contour integration | $\frac{1}{2\pi j}\oint_C f(z)dz$ for a two-pole rational $f(z)$ on $\vert z+1\vert=1$ |
| IN 2013, Q.38 | transform | Laplace transform of a triangular pulse |
| IN 2014, Q.4 | surface-volume integral & theorems | closed-surface integral of $\mathbf f=y\hat i+x\hat j+z\hat k$ over the unit cube |
| IN 2015, Q.12 | contour integration | $\oint \frac{1}{z^2}dz$ over the unit circle traversed clockwise |
| IN 2015, Q.13 | change of order | $\int_0^a\int_0^y f(x,y)\thinspace dx\thinspace dy$ rewritten with the order reversed |
| IN 2016, Q.30 | contour integration | $\frac{1}{2\pi j}\oint_C\frac{z^2+1}{z^2-1}dz$, $C$ the unit circle centred at $1+0j$ |
| IN 2018, Q.26 | line integral | line integral of a given vector field along the straight line from $(0,0,0)$ to $(1,1,1)$ |
| IN 2019, Q.5 | transform | Transfer function of $y(t)=\int_0^t x(\tau-2)\thinspace d\tau$ |
| IN 2020, Q.15 | contour integration | contour integral of a given $f(z)$ over a circle with centre $(-a,0)$ and radius $R$ |
| IN 2021, Q.24 | contour integration | $\oint \frac{1}{z^2+6z+9}dz$ over a given circle |
| IN 2021, Q.37 | double integral | $P(Y\le X)$ for two independent uniform variables (joint density) |
| IN 2021, Q.6 | transform | Bilateral Laplace transform of $e^{t}u(-t)$ |
| IN 2022, Q.40 | transform | Laplace transform of $(t-1)^2u(t-1)$ at $s=1$ |
| IN 2023, Q.37 | transform | Laplace transform of $e^{-3t}u(t-5)$ |
| IN 2024, Q.46 | line integral | $\oint_C(-e^{y}dx+e^{x}dy)$ around the rectangle $(0,0),(2,0),(2,1),(0,1)$ (Green's theorem) |
| IN 2025, Q.36 | surface-volume integral & theorems | surface integral $\iint(2x+z)dy\thinspace dz+(2x+z)dx\thinspace dz+(2z+y)dx\thinspace dy$ over a sphere |
| IN 2025, Q.49 | contour integration | true/false statements on Cauchy's theorem for $\oint_C f(z)dz$ |
| IN 2026, Q.13 | contour integration | $\oint f(z)dz$ for $f(z)=z^2+z+1$ over a simple closed contour |
| IN 2026, Q.43 | transform | Laplace transform $Z(s)$ of $[u(t-2)-u(t-3)]*e^{-4t}u(t)$ |
| CE 2008, Q.22 | double integral | Value of $\int_0^3\int_0^x(6-x-y)\thinspace dx\thinspace dy$ |
| CE 2009, Q.22 | contour integration | $\oint_C\dfrac{\cos(2\pi z)}{(2z-1)(z-3)}dz$ over the circle $\vert z\vert=1$ |
| CE 2009, Q.24 | transform | Laplace transform of $\cosh(ax)$ |
| CE 2010, Q.28 | numerical integration | Simpson's rule on a table of $F(x)$ from 0 to 1 |
| CE 2011, Q.50 | numerical integration | Area under a tabulated unit hydrograph by the trapezoidal rule (hydrology, common-data pair 50–51) |
| CE 2012, Q.1 | numerical integration | How much the three-point Simpson estimate of $\int_{0.5}^{1.5}\dfrac{dx}{x}$ exceeds the exact value |
| CE 2013, Q.27 | numerical integration | Error of Simpson's 1/3 rule for $\int_0^4(x^4+10)\thinspace dx$ with step 1 |
| CE 2015 Set 1, Q.12 | numerical integration | Trapezoidal estimate $J$ compared with exact $I$ for $\int_{x_1}^{x_2}x^2dx$ |
| CE 2015 Set 2, Q.39 | numerical integration | Simpson's 1/3 rule for $\int_0^{0.8}(0.2+25x-200x^2+675x^3-900x^4+400x^5)\thinspace dx$ |
| CE 2018 Set 2, Q.27 | transform | Laplace transform of $e^{at}$ |
| CE 2018 Set 2, Q.37 | line integral | $\int_C\vec F\cdot d\vec r$ along a given path |
| CE 2019 Set 2, Q.2 | transform | Laplace transform of $\sinh(at)$ |
| CE 2020 Set 1, Q.39 | line integral | Line integral along the straight segment from $(0,0,0)$ to $(1,1,1)$ |
| CE 2020 Set 2, Q.3 | numerical integration | Rectangular, trapezoidal and Simpson rules compared on the cubic $5x^3+4x^2+3x+2$ |
| CE 2021 Set 1, Q.19 | surface-volume integral & theorems | Triple integral $\iiint_V 8xyz\thinspace dV$ over the box $[2,3]\times[1,2]\times[0,1]$ |
| CE 2021 Set 1, Q.27 | numerical integration | Trapezoidal rule for $\int e^x dx$ with four sub-intervals |
| CE 2021 Set 1, Q.36 | numerical integration | Simpson's 1/3 rule for the area under a tabulated curve |
| CE 2021 Set 2, Q.46 | numerical integration | Trapezoidal rule for $f(x)=10x-20x^2$ from 0 to 0.5 with five subdivisions |
| CE 2023 Set 1, Q.36 | numerical integration | Whether the trapezoidal rule over- or under-estimates the integral of a convex function |
| CH 2007, Q.25 | line integral | $\oint(-xy^n\thinspace dx+x^n y\thinspace dy)$ counter-clockwise round the triangle $(0,0),(1,0),(1,1)$ (Green's theorem) |
| CH 2007, Q.27 | transform | Laplace transform of a given $f(t)$ (formula not read; text layer missing) |
| CH 2007, Q.4 | transform | Laplace transform of a periodic function built from a given single-period transform (period 2) |
| CH 2008, Q.22 | transform | Laplace transform of $f(t)=t\sin t$ |
| CH 2008, Q.23 | surface-volume integral & theorems | $\oint(x\hat i+y\hat j)\cdot\hat n\thinspace dA$ over the surface of a cube of side $a$ (divergence theorem) |
| CH 2008, Q.28 | numerical integration | Simpson's 1/3 rule, 4 intervals, for $\int_0^{\pi/4}\dfrac{\sin x}{\cos^3x}dx$ |
| CH 2009, Q.23 | contour integration | Residue theorem for a closed contour integral round the circle of radius 8 centred at $z=0$ |
| CH 2009, Q.24 | surface-volume integral & theorems | Flux of $(2x\hat i-2y\hat j+5z\hat k)$ through the sphere of radius 3 (Gauss divergence theorem) |
| CH 2009, Q.25 | numerical integration | Trapezoidal rule, 4 intervals, for an integral of $\sin\theta$ |
| CH 2010, Q.12 | transform | Laplace transform of a rectangular pulse of height $V$ between $t=a$ and $t=b$ |
| CH 2011, Q.10 | line integral | Green's theorem on an annular region: correct direction of integration along the two circles |
| CH 2012, Q.29 | contour integration | Cauchy residue theorem for a closed contour integral on $\vert z\vert=2$ (key B) |
| CH 2013, Q.29 | numerical integration | Simpson's rule, 4 subintervals, for $\int_{0.1}^{0.5}e^{-x^3}dx$ |
| CH 2014, Q.2 | transform | Laplace transform of $\int_0^t f(t)\thinspace dt$ for $f(t)=t^2$ (key D, $2/s^4$) |
| CH 2015, Q.37 | line integral | $\oint_C\mathbf u\cdot d\mathbf r$ with $\mathbf u=-2y\hat i+2x\hat j$ round the rectangle $(1,1),(3,1),(3,2),(1,2)$ (key 8) |
| CH 2015, Q.39 | contour integration | Contour integral along the clockwise circle $\vert z\vert=2$ (key 0.31 to 0.35) |
| CH 2016, Q.2 | transform | Laplace transform of $e^{at}\sin bt$ |
| CH 2016, Q.30 | numerical integration | Simpson's 1/3 rule with step 1 for $\int_0^4 f(x)\thinspace dx$ from a table of values |
| CH 2018, Q.2 | numerical integration | RK4 for $dy/dx=f(x,y)$ when $f$ depends only on $x$ reduces to Simpson's 1/3 rule (key D) |
| CH 2020, Q.4 | transform | Laplace transform of a unit step that switches on at $t=3$ (key A, $e^{-3s}/s$) |
| CH 2020, Q.55 | numerical integration | $\int_1^{25} f(x)\thinspace dx$ by Simpson's 1/3 rule from a table with unequal spacing (key 241.4 to 242.4) |
| CH 2022, Q.45 | surface-volume integral & theorems | Surface integral $\iint_S \left(\dfrac{2x\hat i+3y\hat j+4z\hat k}{4\pi}\right)\cdot\hat n\thinspace dA$ over the sphere of radius 4 centred at the origin (divergence theorem, 192) |
| CH 2022, Q.46 | numerical integration | Predictor-corrector for $\dfrac{dy}{dx}=xy^2+2y+x-4.5$, $y(0)=1$: implicit Euler predictor, trapezoidal-rule corrector, step 0.5 (listed only because it names the trapezoidal rule) |
| CH 2023, Q.36 | double integral | Probability that two visits overlap, arrival times independent and uniform on 3-4 PM (area of a region in the unit square) |
| CH 2023, Q.37 | numerical integration | Simpson's one-third rule estimate of $\int_{-1}^{1}\sqrt{1-x^2}\thinspace dx$ with interval length 0.5 |
| CH 2024, Q.51 | line integral | $\int_C \mathbf{F}\cdot d\mathbf{r}$ with $\mathbf{F}=x\hat i+y\hat j+z\hat k$ along the helix $\mathbf{r}(t)=\cos t\thinspace \hat i+\sin t\thinspace \hat j+t\thinspace \hat k$, $0\le t\le\pi$ (NAT, $\pi^2/2\approx4.93$) |
| CH 2026, Q.35 | numerical integration | Single-step trapezoidal rule for $\int_0^{0.5}(1+16x-20x^2)\thinspace dx$ (NAT, 1.25) |
