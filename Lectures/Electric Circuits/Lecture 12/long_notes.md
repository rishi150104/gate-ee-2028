# Electric Circuits - Lecture 12 : Average and RMS Values (with Orthogonality of Signals)

## 1. Lecture overview

**Agenda (in order)**
1. Average and RMS are defined only for periodic waveforms; why they matter across subjects. [P1 00:14] [slide 1]
2. Why DC needs no such measure but AC does; peak, average and RMS values. [P1 00:59] [slide 2]
3. Periodic function, period and fundamental time period (clock hour-hand example). [P1 01:54] [slide 3]
4. Why sine waves are used in AC analysis (5 advantages; Fourier; eigenfunctions of LTI systems). [P1 03:26] - [P2 00:39] [slide 4]
5. Effective (RMS) value: derivation by comparing AC and DC heating; physical meaning. [P2 00:39] - [P2 04:21] [slides 5, 6, 7]
6. Four-step "energy -> power -> root" method for RMS, and standard energies of rectangle, sawtooth/triangle and sine lobe. [P2 04:21] - [P2 06:09] [slide 8]
7. RMS questions 1-8 (sine, full-wave, half-wave, shifted sine, square, pulse, sawtooth, triangle). [P2 06:09] - [P2 14:34] [slides 9-17]
8. Average value: derivation from charge; "area over one period / period"; area of one sine lobe = $2V_m$. [P2 14:34] - [P2 18:14] [slides 18, 19]
9. Average questions (half sine, 9-15). [P2 18:14] - [P2 23:40] [slides 20-27]
10. Orthogonality of signals: inner product, energy/power/RMS addition, non-overlapping pieces, harmonically related sinusoids, Fourier series. [P2 24:08] - [P2 30:31] [slides 28, 29]
11. Applying orthogonality: Questions 16 and 17. [P2 30:31] - [P2 33:39] [slides 30, 31]
12. A GATE clipper question; LCM of periods; student doubts; end of Unit 1; next unit is Theorems. [P2 33:39] - [P2 37:05] [slides 32-45]

**Prerequisites assumed**
- Basic DC circuit relations $I = V/R$, $P = I^2R$, $E = I^2Rt$, $Q = It$. [P2 00:53] [P2 14:34]
- Integration of $\sin^2$, and the identity $\sin^2\theta = (1-\cos 2\theta)/2$. [P2 06:55]
- Areas of triangle and rectangle. [P2 34:30]
- Linearity (homogeneity + superposition) from earlier lectures. [P1 05:03]
- Idea of a vector dot product (for orthogonality). [P2 24:08]

## 2. Concepts and intuition

### 2.1 Why we need average and RMS values
- Average and RMS values are **defined for periodic waveforms**, meaning waveforms that repeat. [P1 00:14] [slide 1]
- They are "very very important quantities" and are used in many subjects: Networks, Signals, Analog, Power Electronics and most others. [P1 00:31]
- They are not really a "network topic". They are a **mathematical concept defined for any waveform**. The teacher said he would explain both how to find them and **why** we find them (physical meaning). [P1 00:44]
- In DC, voltage and current are constant, so you just state the value (e.g. "10 V"). No average or RMS is needed. [P1 00:59] [slide 2]
- In AC (or any time-varying quantity, e.g. $10\sin\omega t$), the value is different at every instant, so you cannot quote "the" value. There is no logic in picking one instant. So you quote the **peak (maximum)**, the **average (mean)** or the **RMS (effective)** value. [P1 01:14] [P1 01:29] [slide 2]
- "Jahaan kahin aapka function time ke saath vary karega, all these quantities will become important." [P1 01:39]

### 2.2 Periodic functions and fundamental period
- A periodic function repeats after a certain interval. If you copy-paste one basic shape again and again, you get the whole graph. [P1 01:54] [P1 02:07] [slide 3]
- Example on the slide: a triangular wave with period $T$, and a waveform whose repeating unit is "triangle + rectangle" (a positive ramp followed by a negative rectangle). The duration of that repeating unit is the period. [P1 02:19] [P1 02:33] [slide 3]
- If a graph repeats after $T$, it also repeats after $2T, 3T, 4T, \dots$. So "period" can be any of these, but the **fundamental period is the minimum** time after which it repeats. [P1 02:33] [P1 02:47]
- **Analogy (clock hour hand):** the hour hand repeats every 12 hours (AM to PM). It also repeats at 24, 36 and 48 hours, but the fundamental period is 12 hours. [P1 03:02] [P1 03:13]
- Average and RMS are discussed only for such repetitive waveforms. [P1 03:13]

### 2.3 Why sine waves are used in AC analysis (Advantages of sine wave)
AC analysis is a later chapter; the teacher explained in advance why sinusoids are used. [P1 03:26] [slide 4]
1. **Easy to handle mathematically.** The derivative and integral of sine/cosine are again sine/cosine: $\frac{d}{dt}\sin\omega t \propto \cos\omega t = \sin(\omega t + 90^\circ)$, and $\frac{d}{dt}\cos\omega t \propto -\sin\omega t = \cos(\omega t + 90^\circ)$. (A sinusoid means a sine or cosine.) [P1 03:26] [P1 03:41] [P1 03:54] [slide 4]
2. **Represents natural phenomena:** position of a simple pendulum; response of an undamped system is sinusoidal. [P1 03:54] [slide 4]
3. **Fourier:** any periodic function can be written in terms of **harmonically related sinusoids**. The teacher said even the two waveforms on slide 3 can be written in terms of sines. Joseph Fourier (a mathematician) taught us this. [P1 04:09] [P1 04:21] [slide 4]
4. **Easy to generate in the laboratory.** [P1 04:49] [slide 4]
5. **Sinusoids are eigenfunctions of LTI systems** (the most important point): a sinusoidal input $A\sin\omega t$ to an LTI system gives a sinusoidal output $B\sin(\omega t + \phi)$ of the **same frequency**; only amplitude and phase can change. [P1 04:49] [P1 05:29] [P2 00:00] [slide 4]
- Summary repeated by the teacher: easy maths, physical phenomena, Fourier representation, easy lab generation, eigenfunction of LTI systems. [P2 00:12] [P2 00:25]

### 2.4 LTI systems and eigen signals (brief introduction)
- LTI = Linear Time Invariant: a system that is both linear and time invariant. [P1 05:03]
- Linear = homogeneity + superposition (already known). [P1 05:03]
- Time invariant: if the input is shifted (delayed) by some time, the output shifts by the same time. E.g. delay the input by 2 s, the output is delayed by 2 s; delay it by 10 s, the output is delayed by 10 s. [P1 05:03] [P1 05:17]
- LTI systems are very important in Signals and Systems. [P1 05:29]
- Eigen signal / eigen function: a signal that, when applied as input, produces an output **of the same type**. Sinusoid in gives sinusoid out; amplitude and phase may change but $\omega$ stays the same. Details will come in Signals and Systems. [P1 05:29] [P1 05:42] [P2 00:00]
- The amplitude *may* change, but it can also stay the same ("ek hi bhi ho sakta hai"); only $\omega$ is guaranteed unchanged. [P1 05:29]

### 2.5 RMS (effective) value: physical meaning
- DC circuit: $I = V/R$, $P = I^2R$, energy $= I^2Rt$. [P2 00:53] [slide 5]
- AC circuit: current and voltage vary with time, so the power is not constant. Instantaneous power $p(t) = i^2(t)R$ and energy $=\int i^2(t)R\,dt$. Energy over one period $T$ is $\int_0^T i^2(t)R\,dt$. [P2 01:11] [P2 01:29] [P2 01:49] [slide 5]
- We want an AC formula that looks like DC: $P = I_{rms}^2R$, so $E = I_{rms}^2RT$. Comparing the two gives $I_{rms}$. [P2 02:03] [P2 02:20] [slide 5] [slide 6]
- RMS = **Root of Mean of Square**: first square, then take the mean (average), then take the root. [P2 02:52] [slide 6]
- **Significance:** "RMS value of an AC quantity is equivalent to DC in terms of power dissipated." Power in DC $= I^2R$; power in AC $= I_{rms}^2R$. [P2 03:18] [P2 03:37] [slide 6]
- "Agar AC ko bhi DC ki tarah treat karna hai to RMS lena padega AC ka... AC ka RMS lene se you can treat AC just like DC" (in terms of power). [P2 03:53] [P2 04:09]
- "RMS value of AC current is equivalent to DC current in terms of power or the heat produced." [P2 04:21] [slide 7]

### 2.6 Signal energy and signal power (used to compute RMS)
- In the RMS method, "energy" and "power" mean **signal** energy and **signal** power, not network/circuit energy and power. [P2 04:51] [P2 05:27] [P2 05:50]
- Signal energy: take the resistance as **1 Ω**. The energy of a waveform is the energy that would be dissipated if that waveform were applied across a 1 Ω resistor. [P2 04:51]
- Signal power $=$ energy in one period / period. This is the **mean square value (MSV)**. Its square root is the RMS. [P2 05:27] [P2 05:41] [slide 8]
- In Signals, RMS itself is not important; energy and power are. The teacher will teach these steps again there, and "abhi sikh loge to aage revision jaisa lagega". [P2 05:58] [P2 06:09]

### 2.7 Effect of shifting
- A time-shifted (phase-shifted) sine wave has the same RMS, $V_m/\sqrt2$. "Shifting does not impact RMS value" - and it does not change the average either. [P2 11:00] [P2 11:18] [slide 13]

### 2.8 Average value: physical meaning
- DC network: $I$ is constant, so charge $Q = It$. [P2 14:34] [P2 14:53] [slide 18]
- AC network: $i$ varies with time, so charge over one period $=\int_0^T i(t)\,dt$ (the integral of current is charge). [P2 14:53] [P2 15:16] [slide 18]
- Compare with DC: $Q = I_{avg}T$, so $I_{avg} = \frac1T\int_0^T i(t)\,dt$ = **area over one period / period**. [P2 15:16] [P2 15:30] [P2 15:52] [slide 18]
- **Significance:** "Average is the DC equivalent of AC waveform in terms of charge (stored)." If the DC current equals the AC average current, both circuits deliver the same charge. [P2 15:52] [P2 16:03] [P2 16:47] [P2 17:02] [slide 19]
- The teacher found average easier than RMS: "Hai na average nikaalna RMS se aasaan hai." "Mujhe to balki lagta hai average nikaalna zyaada aasaan hai RMS se." [P2 19:34] [P2 35:09]

### 2.9 Rectified waveforms
- **Half-wave rectified** sine: the negative half is removed (made zero). Studied in Power Electronics and Analog Electronics. [P2 09:24] [P2 09:51] [P2 22:07]
- **Full-wave rectified** sine: the negative half is made positive (modulus taken). Its period is $\pi$ (in $\omega t$). [P2 20:15] [P2 20:30] [P2 22:07]
- A square wave with the negative half removed is a "half-wave rectified square wave" (Question 13). [P2 22:07]

### 2.10 Sawtooth waveform (name)
- "Saw" = a wood-cutting saw (aari), "tooth" = its teeth. A sawtooth waveform has the shape of those teeth. [P2 14:01]

### 2.11 Orthogonality of signals
- In general, "orthogonal" means perpendicular. Two vectors are orthogonal when their **dot product is 0**. [P2 24:08] [slide 28]
- Signals and vectors have many similarities; many things defined for vectors are also defined for signals (more in Signals). [P2 26:37]
- The dot product is also called the **inner product**. Two signals are orthogonal when their inner product is 0. [P2 26:50] [slide 28]
- For two real-valued signals $x_1(t), x_2(t)$ (real value at every $t$) with common period $T$: $\langle x_1, x_2\rangle = \int_{\langle T\rangle} x_1(t)x_2(t)\,dt$. [P2 26:50] [P2 27:02] [slide 28]
- $\int_{\langle T\rangle}$ means integration over **any one period**: $0$ to $T$, $-T/2$ to $T/2$, $-T/4$ to $3T/4$, $T$ to $2T$, etc. It can start and end anywhere, but the interval must be one period long. [P2 27:14] [P2 27:21]
- If signals are orthogonal and $x = x_1 + x_2$, then energies add, powers add, and $\text{rms} = \sqrt{P_{x1}+P_{x2}} = \sqrt{\text{rms}_1^2 + \text{rms}_2^2}$. (Power = RMS squared.) [P2 27:33] [P2 27:49] [P2 27:57] [slide 28]
- Orthogonality is "useful in determining rms value". [slide 28]
- **Breaking a complicated waveform:** split it into pieces that are **non-overlapping** in time (e.g. one non-zero in 0-1 s, the next in 1-2 s, the next in 2-3 s). At any instant at most one piece is non-zero, so every product is 0, its integral is 0, and the pieces are orthogonal. Their energies can then be added directly. [P2 28:05] [P2 28:18] [P2 28:26] [P2 28:37] [P2 28:50] [P2 28:56] [P2 29:09] [slide 29]
- Example: a graph with a triangle, a rectangle and a sinusoid can be split into separate triangle, square and sinusoid pieces that never overlap. [P2 28:50] [P2 28:56]
- **Harmonically related sinusoids** $x_1 = A_1\sin(\omega_1 t+\phi_1)$, $x_2 = A_2\sin(\omega_2 t+\phi_2)$ with $\omega_1 = m\omega_0$, $\omega_2 = n\omega_0$:
  - $m \neq n$ (different frequencies): always orthogonal, for any phase difference $\Delta\phi$. [P2 29:23] [P2 29:51] [P2 30:04] [P2 33:24] [slide 29]
  - $m = n$ (same frequency): orthogonal only when $\Delta\phi = (2k+1)\pi/2$, i.e. an odd multiple of $\pi/2$ ($\pi/2, 3\pi/2, 5\pi/2, \dots$). [P2 29:51] [P2 30:04] [P2 33:24] [slide 29]
  - "Phase vaali condition tab check karte hain jab m aur n baraabar hote hain." [P2 33:24]
- **Fourier series:** $x(t) = X_0 + X_1\sin(\omega t+\phi_1) + X_2\sin(2\omega t+\phi_2)+\dots$. DC term, $\omega$ term, $2\omega$ term... all terms are orthogonal, so energies add: DC energy = height$^2\times$period, each sine energy = height$^2\times$period/2. [P2 29:38] [P2 30:17] [P2 30:31] [slide 29]

### 2.12 Period of a sum of signals
- When combining signals, the overall period is the **LCM** of the individual periods. In RMS problems you can just call it $T$, because $T$ cancels when you compute power $= E/T$. [P2 34:03] [P2 34:18]

## 3. Definitions

- **Periodic function:** a function or graph in which a pattern keeps repeating itself after regular intervals of time. [slide 3] [P1 01:54]
- **Period:** any time interval after which the function repeats ($T, 2T, 3T, \dots$). [P1 02:47]
- **Fundamental time period:** the minimum time interval after which the function repeats. [slide 3] [P1 02:19]
- **Sinusoid:** a sine or cosine function. [P1 03:41]
- **Harmonically related sinusoids:** sinusoids whose frequencies are integer multiples of one particular frequency ($\omega_0, 2\omega_0, 3\omega_0, \dots$). [P1 04:36] [P2 29:23]
- **LTI system:** a system that is both linear (homogeneity + superposition) and time invariant. [P1 05:03]
- **Time-invariant system:** a system in which shifting the input by some time shifts the output by the same time. [P1 05:03] [P1 05:17]
- **Eigen function / eigen signal (of an LTI system):** a signal that produces an output of the same type when applied as input. Sinusoids are eigenfunctions: same frequency out, only amplitude and phase change. [P1 05:42] [P2 00:00] [slide 4]
- **RMS (effective) value:** $I_{rms} = \left[\frac1T\int_0^T i^2(t)\,dt\right]^{1/2}$, the root of the mean of the square. It is the DC value that dissipates the same power (heat) in a resistor. [slide 6] [slide 7] [P2 02:52]
- **Mean square value (MSV):** $P = \frac1T\int_0^T x^2(t)\,dt$, the signal power (the RMS before taking the root). [P2 05:41] [slide 8]
- **Energy of a waveform (signal energy):** the energy dissipated if the waveform is applied across a 1 Ω resistor; over one period, $\int_0^T x^2(t)\,dt$. [P2 04:51]
- **Power of a waveform (signal power):** energy in one period / period. [P2 05:27]
- **Average (mean) value:** $I_{avg} = \frac1T\int_0^T i(t)\,dt$ = area over one period / period. It is the DC equivalent of the AC waveform in terms of charge. [slide 18] [slide 19]
- **Peak (maximum) value:** the maximum value of the waveform. [slide 2] [P1 01:29]
- **Inner product (of real signals with common period $T$):** $\langle x_1, x_2\rangle = \int_{\langle T\rangle} x_1(t)x_2(t)\,dt$. [slide 28]
- **Orthogonal signals:** signals whose inner product is 0 (like vectors with zero dot product). [slide 28] [P2 26:50]
- **Non-overlapping signals:** signals that are never non-zero at the same time; they are always orthogonal. [P2 28:18] [slide 29]
- **Half-wave rectified waveform:** the negative portion is removed (set to zero). [P2 22:07]
- **Full-wave rectified waveform:** the negative portion is made positive (modulus). [P2 20:15] [P2 22:07]
- **Sawtooth waveform:** a linear ramp up to the peak followed by a sudden drop, like the teeth of a saw. [P2 14:01]

## 4. Formulas

| Formula | Meaning of symbols | Conditions / when valid | Source |
|---|---|---|---|
| $I = V/R,\; P = I^2R,\; E = I^2Rt$ | DC current, power, energy in resistor $R$ over time $t$ | DC (constant) quantities | [slide 5] [P2 00:53] |
| $p(t) = i^2(t)R$ | Instantaneous power | Time-varying current in resistor | [slide 5] [P2 01:11] |
| $E = \int_0^T i^2(t)R\,dt$ | Energy over one period $T$ | Periodic current | [slide 5] [P2 01:29] |
| $P_{ac} = I_{rms}^2R,\; E = I_{rms}^2RT$ | AC power written like DC | Resistive load | [slide 5] [slide 6] [P2 02:03] |
| $I_{rms}^2T = \int_0^T i^2(t)\,dt$ | Comparison step | - | [slide 6] [P2 02:36] |
| $I_{rms} = \left[\frac1T\int_0^T i^2(t)\,dt\right]^{1/2}$ | Root of mean of square | Periodic waveform, $T$ = period | [slide 6] [P2 02:52] |
| Step 1: one period; Step 2: $E$ in one period; Step 3: $P = E/T$; Step 4: $\text{rms} = \sqrt P$ | $P$ = mean square value (MSV) | Signal energy/power (1 Ω) | [slide 8] [P2 04:21] |
| Rectangle (height $A$, width $T$): $E = A^2T$ | $A$ = height, $T$ = duration | One rectangular pulse | [slide 8] [P2 04:36] |
| Sawtooth or triangle (peak $A$, base $T$): $E = A^2T/3$ | $A$ = peak, $T$ = base duration | Linear ramp(s) starting/ending at 0 | [slide 8] [P2 04:36] |
| Sine/cosine lobe (peak $A$, duration $T$): $E = A^2T/2$ | $T$ = duration of the lobe | Any full half-cycle lobe | [slide 8] [P2 04:36] |
| $\sin^2\omega t = \frac{1-\cos 2\omega t}{2}$ | Trig identity | Used in conventional RMS of sine | [slide 9] [P2 06:55] |
| Sine $V_m\sin\omega t$: $V_{rms} = V_m/\sqrt2$, $V_{avg} = 0$ | $V_m$ = peak | Full cycle | [slide 9] [slide 21] [P2 07:35] [P2 20:15] |
| Full-wave rectified sine: $V_{rms} = V_m/\sqrt2$, $V_{avg} = 2V_m/\pi$ | Period $\pi$ | - | [slide 11] [slide 22] [P2 09:24] [P2 21:02] |
| Half-wave rectified sine: $V_{rms} = V_m/2$, $V_{avg} = V_m/\pi$ | Period $2\pi$ | - | [slide 12] [slide 20] [P2 10:25] [P2 19:34] |
| Shifted sine: $V_{rms} = V_m/\sqrt2$ | Shift $\phi$ | Shifting does not change RMS or average | [slide 13] [P2 11:18] |
| Square wave ($\pm V_m$, 50% duty): $V_{rms} = V_m$, $V_{avg} = 0$ | RMS = peak | Symmetric square wave | [slide 14] [slide 24] [P2 11:35] [P2 21:21] |
| Unipolar pulse ($V_m$ for $T/2$, 0 for $T/2$): $V_{rms} = V_m/\sqrt2$, $V_{avg} = V_m/2$ | Half-wave rectified square | 50% duty | [slide 15] [slide 25] [P2 13:13] [P2 22:32] |
| Sawtooth (0 to $V_m$): $V_{rms} = V_m/\sqrt3$, $V_{avg} = V_m/2$ | - | - | [slide 16] [slide 26] [P2 13:13] [P2 22:48] |
| Triangular (0 to $V_m$ to 0): $V_{rms} = V_m/\sqrt3$, $V_{avg} = V_m/2$ | - | - | [slide 17] [slide 27] [P2 14:34] [P2 23:40] |
| $Q = It$ | DC charge | Constant current | [slide 18] [P2 14:53] |
| $Q = \int_0^T i(t)\,dt$ | Charge over one period | Time-varying current | [slide 18] [P2 15:16] |
| $I_{avg} = \frac1T\int_0^T i(t)\,dt = \dfrac{\text{area over 1 period}}{\text{period}}$ | Average value | Periodic waveform; area is signed | [slide 18] [P2 15:30] |
| Area of one sine lobe $= 2V_m$ | $V_m$ = peak | When plotted against $\theta$ or $\omega t$ (lobe width $\pi$) | [slide 19] [P2 17:27] |
| Triangle area $=\frac12\times$base$\times$height; rectangle area = height $\times$ width | - | - | [slide 19] [P2 17:45] [P2 34:30] |
| $\langle x_1,x_2\rangle = \int_{\langle T\rangle}x_1(t)x_2(t)\,dt = 0 \Rightarrow$ orthogonal | Real signals, common period $T$ | Integrate over any one period | [slide 28] [P2 27:02] |
| $E_x = E_{x1}+E_{x2},\; P_x = P_{x1}+P_{x2}$ | $x = x_1 + x_2$ | Only if $x_1, x_2$ orthogonal | [slide 28] [P2 27:33] |
| $\text{rms} = \sqrt{P_{x1}+P_{x2}} = \sqrt{\text{rms}_1^2+\text{rms}_2^2}$ | - | Only if orthogonal | [slide 28] [P2 27:49] |
| $\omega_1 = m\omega_0,\ \omega_2 = n\omega_0$: $m\ne n \Rightarrow$ orthogonal (any $\Delta\phi$); $m = n \Rightarrow$ orthogonal iff $\Delta\phi = (2k+1)\pi/2$ | $x_i = A_i\sin(\omega_i t+\phi_i)$ | Harmonically related sinusoids | [slide 29] [P2 29:51] |
| $x(t) = X_0 + X_1\sin(\omega t+\phi_1)+X_2\sin(2\omega t+\phi_2)+\dots$ | Fourier series | All terms orthogonal | [slide 29] [P2 30:17] |
| $E_x = X_0^2T + X_1^2\frac T2 + X_2^2\frac T2+\dots$ | Energy over one period | Fourier series | [slide 29] [P2 30:31] |
| $P = X_0^2 + \frac{X_1^2}{2}+\frac{X_2^2}{2}+\dots$ | Power (MSV) | Fourier series | [slide 29] [P2 30:31] |
| $\text{rms} = \left[X_0^2 + \tfrac12(X_1^2+X_2^2+\dots)\right]^{1/2}$ | RMS of DC + harmonics | Fourier series | [slide 29] [P2 30:31] |
| Overall period of a sum = LCM of the periods | - | Sum of periodic signals | [P2 34:03] [P2 34:18] |

## 5. Derivations

### 5.1 RMS value from power equivalence [P2 00:53] - [P2 03:18] [slides 5, 6]
1. DC: $I = V/R$, $P = I^2R$, $E = I^2Rt$. [P2 00:53]
2. AC: $i = i(t)$, so $p(t) = i^2(t)R$ (instantaneous) and $E = \int i^2(t)R\,dt$. [P2 01:11] [P2 01:29]
3. Energy over one period: $E = \int_0^T i^2(t)R\,dt$. [P2 01:49]
4. Demand a DC-like form: $P = I_{rms}^2R \Rightarrow E = I_{rms}^2RT$. [P2 02:03]
5. Compare the terms multiplying $R$: $I_{rms}^2T = \int_0^T i^2(t)\,dt$. [P2 02:20] [P2 02:36]
6. $I_{rms}^2 = \frac1T\int_0^T i^2(t)\,dt \Rightarrow I_{rms} = \left[\frac1T\int_0^T i^2(t)dt\right]^{1/2}$: square, then mean, then root. [P2 02:52] [slide 6]
7. Conclusion: the RMS value of an AC quantity equals the DC value giving the same power dissipation. [P2 03:18]

### 5.2 Average value from charge equivalence [P2 14:34] - [P2 15:52] [slide 18]
1. DC: $I$ constant, $Q = It$. [P2 14:53]
2. AC: $Q$ over one period $= \int_0^T i(t)\,dt$. [P2 15:16]
3. DC-like form: $Q = I_{avg}T$. [P2 15:16]
4. Compare: $I_{avg}T = \int_0^T i(t)dt \Rightarrow I_{avg} = \frac1T\int_0^T i(t)\,dt$ = area over one period / period. [P2 15:30] [P2 15:52]

### 5.3 RMS of $V_m\sin\omega t$ - conventional method (M-1) [P2 06:22] - [P2 07:35] [slide 9]
$$V_{rms} = \left[\frac{1}{2\pi}\int_0^{2\pi}V_m^2\sin^2\omega t\,d(\omega t)\right]^{1/2} = V_m\left[\frac{1}{4\pi}\int_0^{2\pi}(1-\cos2\omega t)\,d(\omega t)\right]^{1/2}$$
- The 2 in $\sin^2 = (1-\cos2\omega t)/2$ is combined with $2\pi$ to give $4\pi$. [P2 06:55] [P2 07:19]
$$= V_m\left(\frac{1}{4\pi}\left\{2\pi - \left[\frac{\sin2\omega t}{2}\right]_0^{2\pi}\right\}\right)^{1/2} = V_m\sqrt{\frac{2\pi}{4\pi}} = \frac{V_m}{\sqrt2}$$
- The integral of 1 is $2\pi$; the sine term is 0 at both $0$ and $2\pi$. [P2 07:19] [P2 07:35]

### 5.4 RMS of $V_m\sin\omega t$ - direct method (M-2) [P2 07:35] - [P2 08:12] [slide 10]
- One period has two lobes (one positive, one negative), each of duration $\pi$. Each lobe's energy $=$ height$^2\times$duration$/2$; squaring makes the negative lobe positive too. [P2 07:55]
- $E = \frac{V_m^2\pi}{2} + \frac{V_m^2\pi}{2} = V_m^2\pi$; $P = E/2\pi = V_m^2/2$; $\text{rms} = \sqrt P = V_m/\sqrt2$. [P2 08:12] [slide 10]

### 5.5 Energy addition for orthogonal signals (idea) [P2 27:33] - [P2 29:23] [slides 28, 29]
- If $x = x_1 + x_2$, then $x^2 = x_1^2 + x_2^2 + 2x_1x_2$. Integrating over one period, the cross term is $2\langle x_1,x_2\rangle = 0$ for orthogonal signals, so $E_x = E_{x1}+E_{x2}$. Dividing by $T$ gives $P_x = P_{x1}+P_{x2}$, and taking the root gives the RMS. (The teacher stated the result; the cross-term step is the standard reasoning behind "product 0 -> integration 0 -> orthogonal -> energies add".) [P2 28:37] [P2 29:09] [slide 28]

## 6. Worked examples and solved questions

All solved with the 4-step method (one period -> energy -> power $= E/T$ -> rms $=\sqrt P$) for RMS, and "area / period" for average.

**Q1 (RMS) - sine wave** $v = V_m\sin\omega t$, period $2\pi$. [slide 9] [slide 10] [P2 06:22] - [P2 08:30]
- Method 1 (conventional integration) and Method 2 (direct energy) are both shown in Section 5. Answer: $V_m/\sqrt2$.
- Key idea: both the basic formula and the direct method give the same answer. "Basic formula se bhi ja sakte ho ya phir aap direct method se bhi." [P2 08:30]

**Q2 (RMS) - full-wave rectified sine** (lobes 0-$\pi$, $\pi$-$2\pi$). [slide 11] [P2 08:30] - [P2 09:24]
- Period $= \pi$ (it repeats after $\pi$). Energy of one period $= V_m^2\pi/2$. $P = (V_m^2\pi/2)/\pi = V_m^2/2$. RMS $= V_m/\sqrt2$.
- Key idea: identify the period correctly; RMS is the same as for the full sine because squaring removes the sign.

**Q3 (RMS) - half-wave rectified sine** (lobe 0-$\pi$, zero $\pi$-$2\pi$). [slide 12] [P2 09:51] - [P2 10:46]
- Period $= 2\pi$. Half the period is empty; energy comes only from the 0-$\pi$ lobe: $E = V_m^2\pi/2$. $P = (V_m^2\pi/2)/2\pi = V_m^2/4$. RMS $= V_m/2$.
- "Ek period mein aadha to khaali hai." Taking $\pi$ to $2\pi$ adds no energy. [P2 10:06] [P2 10:46]

**Q4 (RMS) - shifted sine wave** (starts at $\phi$). [slide 13] [P2 11:00] - [P2 11:18]
- Shifting does not affect RMS or average, so RMS $= V_m/\sqrt2$.

**Q5 (RMS) - square wave** $+V_m$ for $0$-$T/2$, $-V_m$ for $T/2$-$T$. [slide 14] [P2 11:35]
- $E = V_m^2\cdot T/2 + (-V_m)^2\cdot T/2 = V_m^2T$; $P = V_m^2$; RMS $= V_m$.
- Result: "RMS is equal to peak value for a square wave."

**Q6 (RMS) - unipolar pulse train** $V_m$ for $0$-$T/2$, 0 for $T/2$-$T$ (period $T$). [slide 15] [P2 12:15] - [P2 13:13]
- $E = V_m^2\cdot T/2$; $P = V_m^2/2$; RMS $= V_m/\sqrt2$.

**Q7 (RMS) - sawtooth** 0 to $V_m$ over $T$, period $T$. [slide 16] [P2 13:13] - [P2 14:01]
- $E = V_m^2T/3$; $P = V_m^2/3$; RMS $= V_m/\sqrt3$.

**Q8 (RMS) - triangular wave** 0 -> $V_m$ at $T/2$ -> 0 at $T$. [slide 17] [P2 14:01] - [P2 14:34]
- $E = V_m^2T/3$; $P = E/T = V_m^2/3$; RMS $= V_m/\sqrt3$.

**Example (average) - sawtooth + negative rectangle** (slide 19): ramp 0 to $V_m$ over 0-$\pi$, then $-V_m$ over $\pi$-$2\pi$. [slide 19] [P2 17:45] - [P2 18:14]
- Area $= \frac12V_m\pi - V_m\pi$; period $2\pi$. Average $= \dfrac{\frac12V_m\pi - V_m\pi}{2\pi} = -\dfrac{V_m}{4}$.
- Key idea: area is signed; the area under the axis is negative. The area of a sine lobe ($2V_m$) means "integration bach jaata hai" (no integration needed). [P2 17:45]

**Half sine (half-wave rectified) average.** [slide 20] [P2 18:14] - [P2 19:34]
- Period $2\pi$; area over one period = one lobe $= 2V_m$. Average $= 2V_m/2\pi = V_m/\pi$.

**Q9 (average) - full sine wave.** [slide 21] [P2 19:34] - [P2 20:15]
- Areas $+2V_m$ and $-2V_m$; total area $= 0$, so average $= 0$.

**Q10 (average) - full-wave rectified sine.** [slide 22] [P2 20:15] - [P2 21:02]
- Period $\pi$, area $2V_m$, so average $= 2V_m/\pi$.
- Alternative (from doubt at [P2 34:56]): if you take the period as $2\pi$, the area is $4V_m$, and $4V_m/2\pi = 2V_m/\pi$, the same answer.

**Q11 (average) - half-wave rectified sine.** [slide 23] [P2 21:02]
- "Already discussed": $V_m/\pi$.

**Q12 (average) - square wave $\pm V_m$.** [slide 24] [P2 21:21] - [P2 22:07]
- Areas $V_mT/2$ and $-V_mT/2$; total 0, so average $= 0$.

**Q13 (average) - unipolar pulse** ($V_m$ for $T/2$, 0 for $T/2$; a "half-wave rectified square wave"). [slide 25] [P2 22:07] - [P2 22:32]
- Area $= V_mT/2$; average $= V_m/2$.

**Q14 (average) - sawtooth.** [slide 26] [P2 22:32] - [P2 22:48]
- Area $= \frac12V_mT$; average $= V_m/2$.

**Q15 (average) - triangular.** [slide 27] [P2 23:40]
- Area $= \frac12V_mT$; average $= V_m/2$.

**Q16 (RMS, MCQ):** $x(t) = 2\sin(3\pi t+30^\circ) - 4\sin(7\pi t+40^\circ)$. Options: A 4.424, B 3.424, C 2.524, D 5.524. [slide 30] [P2 30:46] - [P2 31:34]
- $\omega_1 = 3\pi$ and $\omega_2 = 7\pi$ are different frequencies but harmonically related (multiples of $\pi$), so the terms are orthogonal and energies add.
- $E = 2^2\cdot T/2 + (-4)^2\cdot T/2$; $P = E/T = 2^2/2 + 4^2/2 = 2 + 8 = 10$; RMS $= \sqrt{10} = 3.162$.
- The teacher marked **B (3.424)** as "closest" (answer key also says B). Note: the exact value 3.162 does not match any option exactly; see Section 15.
- The phases (30°, 40°) do not matter because the frequencies are different. [P2 33:24]

**Q17 (RMS, MCQ):** ramp from (0,0) to (5,10), then $-5$ from $t = 5$ to $10$; period 10. Options: A 5.40, B 3.40, C 4.52, D 7.20. [slide 31] [P2 31:34] - [P2 33:08]
- This question was done in an earlier class, before orthogonality was taught ("tab mainne aapko orthogonality nahin batai thi, direct kara diya tha"), but "actually yah question orthogonality se banta hai". [P2 31:34] [P2 31:49]
- Split into $x_1$ (ramp, non-zero 0-5) and $x_2$ (rectangle $-5$, non-zero 5-10). They do not overlap, so $\int_{\langle T\rangle}x_1x_2\,dt = 0$ and they are orthogonal. [P2 32:11] [P2 32:33]
- $E_1 = 10^2\times5/3 = 500/3$; $E_2 = (-5)^2\times5 = 125$; $E = 875/3$. [P2 32:54]
- $P = E/10 = 87.5/3 \approx 29.17$; RMS $= \sqrt P \approx 5.40$. **Answer A.** [P2 33:08]

## 7. Traps and common mistakes

- **Signal energy/power is not circuit energy/power.** In the RMS steps, "energy" and "power" are those of the waveform (1 Ω), not of the network. "Energy aur power se yah mat samajhana ki circuit ki energy ya circuit ki power aa gai." [P2 04:51] [P2 05:50] [P2 06:09]
- **Find the period first.** Full-wave rectified sine has period $\pi$; half-wave rectified has period $2\pi$. "Pahle period figure out karo." [P2 09:51] [P2 10:06] [P2 20:30]
- **Do not forget the empty part of the period.** For a half-wave rectified wave, half the period is zero, but you still divide by the full period ($2\pi$). [P2 10:06] [P2 10:25]
- **Squaring makes negative parts positive** in RMS/energy (the negative sine lobe and $(-V_m)^2$ still add energy). [P2 07:55] [slide 14]
- **Area is signed for average.** Negative regions subtract (sine: $2V_m - 2V_m = 0$; slide-19 example gives $-V_m/4$). [P2 17:59] [P2 19:49]
- **Area of a sine lobe $= 2V_m$ only when plotted against $\theta$ or $\omega t$** (lobe width $\pi$). [P2 17:27] [slide 19]
- **Phase condition only for equal frequencies.** Different (harmonically related) frequencies are orthogonal for any phase. Same frequency needs a phase difference that is an odd multiple of $\pi/2$; otherwise you cannot add powers directly. [P2 33:24] [P2 33:39]
- **Orthogonality requires non-overlap when splitting a waveform.** Pieces must not be non-zero at the same time. [P2 28:18] [P2 28:56]
- **Integration for inner product must span exactly one period** (start anywhere). [P2 27:21]
- **Shifting does not change RMS or average** - do not recompute for a shifted wave. [P2 11:00] [slide 13]
- **Do not call average/RMS a "network topic"** - it is a mathematical concept defined for any periodic waveform. [P1 00:44]

## 8. Shortcuts and tricks

- **4-step direct method for RMS** (memorise): one period -> energy in one period -> $P = E/T$ -> $\text{rms} = \sqrt P$. [P2 04:21] [P2 05:58] [slide 8]
- **Memorise three energies** (peak $A$, duration $T$): rectangle $A^2T$; sawtooth/triangle $A^2T/3$; sine lobe $A^2T/2$. "Aapko ye tin waveform ki energy yaad rahni chaahie aur ye tin step yaad hone chaahie." [P2 04:36] [P2 05:58] [slide 8]
- **Average = area / period** with three areas: triangle $\frac12bh$, rectangle $h\times w$, sine lobe $2V_m$. No integration needed. [P2 17:45] [P2 35:09]
- **Standard results table** (peak $V_m$):

| Waveform | RMS | Average |
|---|---|---|
| Sine (full cycle) | $V_m/\sqrt2$ | 0 |
| Full-wave rectified sine | $V_m/\sqrt2$ | $2V_m/\pi$ |
| Half-wave rectified sine | $V_m/2$ | $V_m/\pi$ |
| Shifted sine | $V_m/\sqrt2$ | 0 |
| Square wave $\pm V_m$ | $V_m$ | 0 |
| Unipolar 50% pulse | $V_m/\sqrt2$ | $V_m/2$ |
| Sawtooth | $V_m/\sqrt3$ | $V_m/2$ |
| Triangular | $V_m/\sqrt3$ | $V_m/2$ |

[slide 32] [P2 07:35] - [P2 23:40]
- **Orthogonal split trick:** break a complicated waveform into non-overlapping standard shapes, add their energies, divide by the period, take the root. [P2 28:05] [P2 31:49]
- **DC + harmonics RMS:** $\sqrt{X_0^2 + \frac12\sum X_n^2}$ for orthogonal terms. [slide 29] [P2 30:31]
- **Period of a sum:** just call it $T$ - it cancels in $E/T$ (actual period = LCM). [P2 34:03] [P2 34:18]
- **MCQ choice:** when the computed value is between options, pick the closest (as done in Q16). [P2 31:34]

## 9. Exam guidance

- Average and RMS are used in almost every subject (Networks, Signals, Analog, Power Electronics). "Ab yah har subject mein carry karna." You must know **both the basic formula and the shortcut** for any given graph. [P1 00:31] [P2 33:39]
- **GATE PYQ (about 1-2 years ago):** a sinusoid was passed through a **clipper**; the clipped waveform was shown and the question asked for the ratio of the RMS of the clipped waveform to the RMS of the original sine. Sine RMS ($V_m/\sqrt2$) is known; you had to compute the RMS of the new waveform. [P2 33:52] [P2 34:03]
- **Weightage:** in Networks, the maximum weightage in the exam comes from **Units 3 and 4** (Transients and AC, per the teacher's sequence). So become serious from Unit 2 itself. [P2 35:57]
- Difficulty sequence of Network units: Unit 1 (basics, just finished) is easy; Theorems a bit higher; Transients higher; AC (the most important unit) one step higher; then the level falls again. [P2 35:36] [P2 35:44]
- Questions in this topic are typically MCQs giving a waveform or a sum of sinusoids, asking RMS/average/power (see slides 30-44). [slides 30-44]
- **Slides the teacher starred for short notes ("\*\* SN")**: RMS formula and "RMS = DC equivalent in power" box [slide 6]; 4-step RMS method with the three standard energies [slide 8]; average formula "area over 1 period / period" [slide 18]; "average = DC equivalent in terms of charge stored" and sine-lobe area $2V_m$ [slide 19]; orthogonality, inner product and power/RMS addition [slide 28]; non-overlapping split, harmonically related sinusoids and the Fourier-series RMS formula [slide 29]. Question 4 (shifted sine; "shifting does not impact RMS or average") is also marked "\*\*". [slides 6, 8, 13, 18, 19, 28, 29]

## 10. Teacher tips and study advice

- Learn the energy/power steps now; when they come again in Signals, "revision jaisa lagega". [P2 06:09]
- Build speed: "Thoda kam time mein answer do, speed pakdiye." [P2 12:15]
  - The reason given: there was still average to teach, plus "ek bahut fantastic concept" (orthogonality), so the class had to move faster. [P2 12:15]
- Theorems will make sense **if your basics are solid** ("agar basic pakke hain to theorem samajh mein aaega"). [P2 35:22]
- **On distraction (to a student who said time management fails due to distraction):** first describe the nature of the distraction - "Doctor ke paas bimaari ka ilaaj lene jaoge to bimaari to bataoge." [P2 09:51] [P2 10:06]
- While studying, switch off mobile internet so no messages come; keep calling on so anyone with urgent work can call. [P2 10:46]
- Theorems need more practice because they are not a Class 12 concept; students usually find them harder. Work hard and you will get through. [P2 35:22]
- Be more serious, disciplined and hard-working for the next three units (up to AC). [P2 35:44] [P2 35:57]
- This topic is basic and fundamental: "Yah aapko achchhe se aana chaahie." [P2 35:36]

## 11. Motivation

- "Agar mehnat karoge to dikkat nahin aaegi, usko kar le jaoge cross." [P2 35:22]
- "Agar uska phobia banaoge to bilkul darte rah jaoge. To darna mat." - do not fear Theorems; it just needs a bit more effort. [P2 35:36]
- Light humour: "Vah alag baat hai tum kisi ke khyaalon mein khoe rahte ho to badi dikkat vaali baat hai." [P2 11:00]

## 12. Student doubts and Q&A

- **Student (Surdeep?) - "time management nahin ho pa raha, distraction hota hai."** Teacher asked what kind of distraction (like telling a doctor the illness), then advised turning off mobile internet while studying and keeping calls on. [P2 09:51] [P2 10:06] [P2 10:46] [P2 11:00]
- **Doubt on Q16 - where did you take the time period?** Teacher: just call it $T$; it cancels when computing power. Strictly, the overall period of a sum is the LCM of the individual periods. [P2 34:03] [P2 34:18]
- **Anjali - confusion in finding area for average.** Teacher: triangle $= \frac12\times$base$\times$height; rectangle $=$ height $\times$ width (e.g. height $V_m$, width $T/2$); one sine lobe $= 2V_m$ (two lobes = $4V_m$). For full-wave rectified, period $\pi$ with area $2V_m$, or period $2\pi$ with area $4V_m$, both give $2V_m/\pi$. No other shapes were used. [P2 34:30] [P2 34:45] [P2 34:56] [P2 35:09]
- **Nitish - asked for guidance (partial chat message).** Teacher asked students to write the full message at once, or raise a hand and say so in chat so he can take them on audio. [P2 36:16]
- **Stream delay** (implied question): see Section 16. [P2 36:50]
- Students answering in chat: Karan ("bahut badhiya Karan", $V_m/\sqrt2$, $V_m/\pi$) [P2 09:24] [P2 18:56]; Bhoopendra gave the numeric value with $\pi$ substituted [P2 19:34]; Arvind joined early ("jaldi morning ho gai") [P2 06:22].

## 13. Links to other topics and subjects

- **Signals and Systems:** LTI systems, eigenfunctions, signal energy and power, orthogonality, inner product, Fourier series will all be studied in depth there. [P1 05:29] [P1 05:42] [P2 05:58] [P2 26:37]
- **AC analysis (later chapter of Networks):** why sinusoids are used; RMS as the effective value for power. [P1 03:26]
- **Power Electronics and Analog Electronics:** half-wave and full-wave rectification; clipper circuits (GATE question). [P2 09:24] [P2 33:52]
- **Fourier analysis:** any periodic waveform = sum of harmonically related sinusoids. [P1 04:21] [slide 29]
- **Vectors / linear algebra:** dot product = inner product; orthogonality. [P2 24:08] [P2 26:50]
- **Physics:** simple pendulum and undamped systems are sinusoidal. [P1 03:54]
- **Builds on:** DC power ($I^2R$) and charge ($It$), earlier linearity concepts (homogeneity, superposition). [P2 00:53] [P1 05:03]
- **Earlier lecture:** Q17's waveform was solved before without orthogonality. [P2 31:34]
- **Earlier lecture:** the meaning of "sinusoid" (sine or cosine) was taught before ("mainne sinusoid ka meaning bataaya tha na"). [P1 03:41]
- **Signals and Systems will be taught by the same teacher** ("main hi bataoonga"); signals and vectors share many ideas there. [P2 26:37]

## 14. Assignments and next lecture

- **This lecture ends Unit 1 of Networks.** The next unit, **Theorems**, starts tomorrow. In the first session tomorrow Theorems begin; in the second session the teacher will discuss the assignment covering lectures up to 12. [P2 35:22] [P2 35:57]
- **Student's Assignment** (slides 33-44) with answer key (slide 45). These were not solved in class. Short checks are added here for self-study (not from the lecture):

| Q | Question (from slides) | Key [slide 45] | Quick check (own working) |
|---|---|---|---|
| 1 (Basic) | $i_1 = 10\cos\omega t - 7\cos3\omega t - 3\sin5\omega t$, $i_2 = 10\sin\omega t + 3\cos3\omega t + 7\sin5\omega t$: compare RMS [slide 33] | A (equal, non-zero) | Both: $\sqrt{(100+49+9)/2} = \sqrt{79}$ |
| 2 | 10 A pulse on 0-2, off 2-4: power in resistor [slide 34] | B ($P_{avg} = P_{peak}/2$) | $I_{rms}^2 = 50$ vs peak $100$ |
| 3 | Ramp 0 to 10 A (0-2), $-10$ A (2-4): RMS [slide 35] | C (8.165 A) | $E = 100\cdot2/3 + 100\cdot2$; $P = 66.7$ |
| 4 | Sine conducting from $\pi/4$ to $\pi$, period $2\pi$: average and RMS [slide 36] | D ($0.476V_m$) | RMS $= V_m\sqrt{(3\pi/8+1/4)/2\pi} \approx 0.476V_m$ (average $\approx 0.272V_m$, not in options) |
| 5 (Conceptual) | Staircase 40, 60, 80, 100, 80, 60, 40 V over $t$ = 1-8: RMS [slide 37] | B (64.42 V) | $\sqrt{33200/8}$ (period 8) |
| 6 | DC 10 A + sine peak 20 A in a wire: RMS [slide 38] | B (17.3 A) | $\sqrt{100 + 400/2}$ |
| 7 | Ramp 0 to $-6$ over $0$-$T/2$, $+6$ over $T/2$-$T$: RMS [slide 39] | A ($2\sqrt6$ A) | $P = 36/3\cdot\frac12 + 36\cdot\frac12 = 24$ |
| 8 | Heater: 2.3 kWh in 1 h at 230 V; then 400 V p-p square wave at 150 Hz: power [slide 40] | B (1.739 kW) | $R = 23\,\Omega$; square-wave RMS 200 V; $200^2/23$ |
| 9 | $V = 3 + \sin t + \sin3t + \cos t$: RMS [slide 41] | A ($\sqrt{21/2}$ V) | $9 + \frac12+\frac12+\frac12$ ($\sin t$, $\cos t$ differ by 90°) |
| 10 | $F = 3 + \sin(10t+30^\circ) - 5\cos(10t+45^\circ) + \sin(20t+60^\circ)$: RMS [slide 42] | B (4.9) | Same-frequency terms are NOT 90° apart; combine as phasors first ($\approx\sqrt{9 + 28.6/2 + 0.5}$) |
| 11 (Brain teaser) | Ramp 0 to 2 (0-2 s), negative rectangle (2-4 s), average zero: RMS [slide 43] | 1.11 | See Section 15 |
| 12 | Full-wave rectified $V(t)$, peak 20, period 1 s, in series with 4 Ω and a 10 V source: power absorbed by 4 Ω and by 10 V source [slide 44] | 11.34 W | $P_{4\Omega} = \frac14[\overline{v^2} - 20\bar v + 100]$ with $\overline{v^2} = 200$, $\bar v = 40/\pi$ |

## 15. Unclear or possibly mistranscribed parts

- **Q16 answer mismatch:** working gives $\sqrt{10} = 3.162$, but the options are 4.424, 3.424, 2.524, 5.524; the teacher said "closest to yahi hai b" and the key says B. The option values may be misprinted (each ends in .424/.524). [P2 31:18] [P2 31:34] [slide 30] [slide 32]
- **Answer key Q11 (slide 32) shows $2V_m/\pi$**, but Q11 is the half-wave rectified sine, which the teacher wrote as $V_m/\pi$ ("already discussed") on slide 23. The key entry is likely a copy error; correct answer $V_m/\pi$. [slide 23] [slide 32] [P2 21:02]
- **Assignment Q11 key = 1.11:** from the figure (ramp 0 to 2 over 0-2 s, rectangle of height $-1$ over 2-4 s for zero average), $P = (8/3 + 2)/4 = 7/6$, giving RMS $\approx 1.08$, not 1.11. Check the figure dimensions again when the assignment is discussed. [slide 43] [slide 45]
- **Assignment Q12:** the key gives only 11.34 W (for the 4 Ω). Power absorbed by the 10 V source works out to about $10\times(40/\pi - 10)/4 \approx 6.8$ W (own working, polarity as drawn). [slide 44] [slide 45]
- **Gap in transcript** from [P2 24:08] to [P2 26:37] (about 2.5 minutes missing) during the orthogonality introduction; slide 28 covers the content. [P2 24:08] [P2 26:37]
- **Part 1 ends mid-sentence** ("Aapko sinosuidal mila vah bhi") and Part 2 continues with "Function of a LTI system" - the joined sentence is "...you get a sinusoid of the same frequency; this is why it is an eigen function of an LTI system." [P1 05:56] [P2 00:00]
- "yahaan par omega thik hai addition mein kuchh nahin tha, yahaan addition mein aa gaya" - best guess: input $A\sin\omega t$ had no added phase; output $B\sin(\omega t+\phi)$ has an added phase $\phi$, but $\omega$ is the same. [P1 05:29]
- "Soory dip" - probably a student's name (Surdeep / Sudeep). [P2 09:51]
- "VMI root 2", "GMI root 3", "VM Wi Fi" - mistranscriptions of $V_m/\sqrt2$, $V_m/\sqrt3$, $V_m/\pi$. [P2 13:13] [P2 18:56]
- The sawtooth "saw/tooth" explanation at [P2 14:01] comes right after "triangular wave aa gai"; the sawtooth was Q7 and triangle Q8. Best guess: the teacher was naming the previous (sawtooth) waveform while moving to the triangle. [P2 14:01] [slides 16, 17]
- "Stored, thik hai?" at [P2 16:25] and the repeated passage [P2 16:47]-[P2 17:02] look like a duplicated segment of the transcript; the meaning is "average is the DC equivalent in terms of charge stored". [P2 16:25] [P2 17:02]
- "aur to personality ka funda" - mistranscription of "orthogonality ka funda". [P2 33:08]
- "Delta 5 aapka kuchh bhi ho" = "$\Delta\phi$ can be anything". [P2 33:24]
- "16 mein time period kahaan liya mainne?" - a student doubt read out about Question 16. [P2 34:03]
- "Yah signal ka basic nahin hai" [P2 34:03] - probably "yah signal ka basic hai" (taking the LCM of the periods is a Signals basic); the meaning is unclear in the audio.
- "\*\* SN" written beside several boxes [slides 6, 8, 18, 19, 28, 29] - most likely means "important, put it in your Short Notes". The teacher did not explain it in the transcript.
- Slide 7 says "RNS value"; this is a typo for RMS. The teacher also said "tin step" at [P2 05:58], but the slide lists 4 steps. [slide 7] [slide 8]
- Weightage claim "third aur fourth unit" - the unit numbering is inferred from the teacher's sequence (Basics, Theorems, Transients, AC). [P2 35:44] [P2 35:57]

## 16. Class admin and logistics

- Live class with chat; students answer in chat and the teacher reads names. [P2 09:24] [P2 18:56]
- Teacher asked students to write complete messages at once rather than in pieces, because of the stream delay, or to raise a hand and mention it in chat to be taken on audio. [P2 36:16]
- A low-delay stream setting exists, but it uses more internet. Last year, when classes ran on low delay, many students watching on mobile data complained that their data ran out, so the normal setting is used. [P2 36:50]
- Schedule: tomorrow, session 1 starts Theorems, session 2 discusses the assignment for lectures up to 12. [P2 35:57]
- Class ended: "Kal milenge, kal naya topic start karenge." [P2 37:05]

## Audit log
- Checked the whole transcript (P1 00:14-05:56, P2 00:00-37:05) in about 2-minute steps and all 45 slides against the draft. The draft already covered almost everything. Every formula and worked answer was re-checked against the slides (Q1-Q17, the slide-19 example, the Fourier-series RMS formula) and against own working for assignment Q1-Q12; **no numerical errors found**.
- Added (Section 2.4): the amplitude may change but can also stay the same; only $\omega$ is fixed. [P1 05:29]
- Added (Section 9): a list of the slides the teacher marked "\*\* SN" / "\*\*" as short-note material. [slides 6, 8, 13, 18, 19, 28, 29]
- Added (Section 10): why the teacher asked for speed (average plus the "fantastic concept", orthogonality, still to cover) [P2 12:15]; "agar basic pakke hain to theorem samajh mein aaega". [P2 35:22]
- Added (Section 13): "sinusoid" was defined in an earlier lecture [P1 03:41]; the same teacher will teach Signals and Systems [P2 26:37].
- Added (Section 15): the unclear "yah signal ka basic nahin hai" [P2 34:03]; the likely meaning of "SN" [slides 6-29]; the "RNS" typo on slide 7, and "tin step" spoken vs 4 steps on the slide. [P2 05:58] [slides 7, 8]
- Fixed (Section 6, Q17): replaced the vague "(Lecture context)" with the teacher's actual statement that the question was solved earlier, before orthogonality was taught. [P2 31:34]
- Confirmed issues the draft already flagged: the slide-32 key for Q11 ($2V_m/\pi$; should be $V_m/\pi$); Q16 has no option matching 3.162; the assignment Q11 key (1.11) does not match the 1.08 worked out from the figure.
