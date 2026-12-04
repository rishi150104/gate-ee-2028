# Electric Circuits - Lecture 12 : Average and RMS Values (with Orthogonality of Signals)

## 1. Lecture overview

**Agenda (in order)**

1. Average and RMS are defined for **periodic waveforms**; why they are needed for AC but not for DC. [P1 00:14] [P1 00:59] [slide 1] [slide 2]
2. Periodic function, period vs **fundamental period** (clock hour-hand analogy). [P1 01:54] [P1 02:47] [slide 3]
3. Why sine waves are used in AC analysis: five advantages, including Fourier's idea and sinusoids as **eigenfunctions of LTI systems**. [P1 03:26] [P2 00:12] [slide 4]
4. **RMS (effective) value**: derived by matching AC heating to DC heating; physical meaning. [P2 00:39] [slides 5-7]
5. **Shortcut 4-step method** for RMS using the energy of standard shapes (rectangle, sawtooth/triangle, sine lobe). [P2 04:21] [slide 8]
6. Solved RMS questions Q1-Q8: sine, full-wave rectified, half-wave rectified, shifted sine, square wave, pulse train, sawtooth, triangle. [P2 06:22] [P2 14:34] [slides 9-18]
7. **Average value**: derived by matching AC charge to DC charge; area/period shortcut; area of one sine lobe = $2V_m$. [P2 14:34] [P2 17:27] [slides 18-20]
8. Solved average-value questions Q9-Q15. [P2 18:14] [P2 23:40] [slides 20-27]
9. **Orthogonality** of signals: inner product, non-overlapping pieces, harmonically related sinusoids, the Fourier series RMS formula. [P2 24:08] [P2 30:31] [slides 28-29]
10. Orthogonality questions Q16 (sum of sinusoids) and Q17 (triangle + rectangle). [P2 30:46] [P2 33:08] [slides 30-31]
11. GATE mention (clipper question), common period = LCM, doubt on areas, end of Unit 1, preview of the next units. [P2 33:52] [P2 35:22]

**Prerequisites assumed**
- Basic integration: $\sin^2$ identity, integral of sin/cos. [P2 06:55]
- DC circuit relations $I = V/R$, $P = I^2R$, $E = I^2Rt$, and $Q = It$. [P2 00:53] [P2 14:34]
- Areas of a triangle and a rectangle. [P2 34:30]
- Meaning of "sinusoid" (covered in an earlier lecture: sine or cosine). [P1 03:41]
- Linearity (homogeneity + superposition), from earlier lectures. [P1 05:03]

## 2. Concepts and intuition

### 2.1 Why average and RMS values are needed
- Average and RMS are **defined for periodic waveforms**, i.e. waveforms that repeat. [P1 00:14] [slide 1]
- They are very important and used in many subjects: networks, signals, analog electronics, power electronics. [P1 00:31]
- They are not really a "network topic". They are a **mathematical concept defined for any waveform**. The teacher promised to explain the **physical significance** as well as the method: "sirph yah nahin ki average aur rms nikaalte kaise hain. Yah bhi samajhaoonga ki kyon nikaal rahe hain." [P1 00:44]
- **DC**: voltage and current are constant, so you just state the value (e.g. 10 V). You don't need average or RMS. [P1 00:59] [slide 2]
- **AC / time-varying**: e.g. $10\sin\omega t$ has a different value at every instant. There is no logical reason to pick the value at one particular time, so we describe it by its **peak (maximum)**, **average (mean)** or **RMS (effective)** value. [P1 01:14] [P1 01:29] [slide 2]
- "Jahaan kahin aapka function time ke saath vary karega, all these quantities will become important." [P1 01:39]

### 2.2 Periodic functions and fundamental period
- A periodic function repeats after a certain interval. You can build the whole graph by copy-pasting one basic shape again and again. [P1 01:54] [P1 02:07] [slide 3]
- Example on the slide: the "unit" made of a triangle plus a rectangle repeats. The duration of that unit is the period. [P1 02:19] [P1 02:33] [slide 3]
- If a graph repeats after $T$, it also repeats after $2T, 3T, 4T, \dots$, so any of these is "a period". The **fundamental period** is the **minimum** time after which it repeats. [P1 02:33] [P1 02:47]
- **Analogy: the hour hand of a clock.** It repeats every 12 hours (AM to PM), so it also repeats every 24, 36 and 48 hours. Its fundamental period is 12 hours. [P1 03:02] [P1 03:13]

![Slide 3: periodic triangle wave (period T) and a triangle+rectangle unit whose repetition length is the fundamental period](slides/p03.jpg)

### 2.3 Why the sine wave is used in AC analysis (five advantages)
1. **Easy to handle mathematically.** The derivative and integral of a sinusoid are again sinusoids: $\frac{d}{dt}\sin\omega t \propto \cos\omega t = \sin(\omega t + 90^\circ)$, and $\frac{d}{dt}\cos\omega t \propto -\sin\omega t = \cos(\omega t+90^\circ)$. [P1 03:26] [P1 03:41] [P1 03:54] [slide 4]
2. **Represents physical phenomena.** The position of a simple pendulum is sinusoidal, and the output of an undamped system is sinusoidal. [P1 03:54] [slide 4]
3. **Fourier's idea.** Any periodic function can be written in terms of **harmonically related sinusoids**. "Yah mahaan baat kisne kahi thi? Ek scientist nahin, mathematician ne jinka naam tha Joseph Fourier." [P1 04:09] [P1 04:21] [slide 4]
   - *Harmonically related* means the frequencies are integer multiples of one particular frequency: $\omega_0, 2\omega_0, 3\omega_0, 4\omega_0, \dots$ [P1 04:36]
4. **Easy to generate in the laboratory.** [P1 04:49] [slide 4]
5. **Sinusoids are eigenfunctions of LTI systems.** If the input is $A\sin\omega t$, the output is $B\sin(\omega t+\phi)$. Amplitude and phase may change, but **the frequency stays the same**. [P1 04:49] [P1 05:29] [P2 00:00] [slide 4]
- Recap of all five points: [P2 00:12] [P2 00:25]

![Slide 4: advantages of the sine wave; LTI block with input A sin ωt and output B sin(ωt+φ), same ω](slides/p04.jpg)

### 2.4 LTI systems and eigenfunctions (brief introduction)
- **LTI = Linear Time-Invariant.** *Linear* means homogeneity plus superposition. *Time-invariant* means that if the input is shifted (delayed) by some time, the output shifts by the same time. Delay the input by 2 s and the output is delayed by 2 s; delay it by 10 s and the output is delayed by 10 s. [P1 05:03] [P1 05:17]
- LTI systems are very important in Signals & Systems. Their special property is "sinusoidal ka output sinusoidal hi aata hai": a sinusoidal input gives a sinusoidal output with possibly different amplitude and phase but the same $\omega$. [P1 05:29] [P1 05:42]
- An **eigen signal / eigenfunction** is a signal that, applied as input to a system, produces an output of the same type. This will be covered in detail in Signals & Systems. [P1 05:42] [P2 00:00]

### 2.5 RMS (effective) value: physical meaning
- In a DC circuit: $I = V/R$, $P = I^2R$, $E = I^2Rt$. [P2 00:53] [slide 5]
- In AC, current and voltage vary with time, so power is not constant. The instantaneous power is $p(t) = i^2(t)R$ and the energy is $\int i^2(t)R\,dt$. [P2 01:11] [P2 01:29] [slide 5]
- Energy over one period: $E = \int_0^T i^2(t)R\,dt$. [P2 01:29] [P2 01:49] [slide 5]
- We want a DC-like formula for AC: $P = I_{rms}^2 R$, so that $E = I_{rms}^2 R T$. Comparing the two gives the RMS formula (see Section 5). [P2 02:03] [P2 02:20] [slide 5] [slide 6]
- **RMS = Root of the Mean of the Square.** First square, then take the mean (average), then take the root. [P2 02:52] [slide 6]
- **Significance:** the RMS value of an AC quantity is equivalent to DC in terms of power dissipated (heat produced). [P2 02:52] [P2 03:18] [P2 04:21] [slide 6] [slide 7]
- "AC ka RMS lene se you can treat AC just like DC", meaning in terms of power. Power in DC is $I^2R$ and power in AC is $I_{rms}^2R$. [P2 03:37] [P2 03:53] [P2 04:09] [slide 6]

![Slide 5: AC source (V_rms, i_rms) and DC source driving the same R; energy over one period compared with DC](slides/p05.jpg)

### 2.6 Signal energy and signal power (used for RMS)
- The "energy" and "power" used in the RMS shortcut are the **energy and power of the signal (waveform)**, not of a network. [P2 04:36] [P2 04:51] [P2 05:27] [P2 06:09]
- **Energy of a waveform** = the energy that would be dissipated if the waveform were applied across a **1 Ω resistor**. In signals we always take $R = 1\ \Omega$. [P2 04:51]
- **Signal power** = energy over one period ÷ period. This is the **mean square value (MSV)**. Its square root is the **RMS**. [P2 05:27] [P2 05:41] [slide 8]
- "Energy aur power se yah mat samajhana ki circuit ki energy ya circuit ki power aa gai." It is only a step in finding the RMS of a waveform. [P2 05:50]
- In Signals & Systems the RMS itself matters less, but signal energy and power matter more. The same steps are taught again there, so learning them now will make that feel like revision. [P2 05:58] [P2 06:09]

### 2.7 Effect of shifting
- A **time-shifted (phase-shifted) sine wave** has the same RMS as the unshifted one. **Shifting changes neither the RMS nor the average value.** [P2 11:00] [P2 11:18] [slide 13]

### 2.8 Average value: physical meaning
- DC network: $I$ is constant, so the charge is $Q = It$. [P2 14:34] [P2 14:53] [slide 18]
- AC network: $i$ varies with time, so the charge over one period is $\int_0^T i(t)\,dt$, because the integral of current is charge. [P2 14:53] [P2 15:16] [slide 18]
- Comparing with DC, $Q = I_{avg}T$, which gives $I_{avg} = \frac{1}{T}\int_0^T i\,dt$ = **area over one period ÷ period**. [P2 15:16] [P2 15:30] [P2 15:52] [slide 18]
- **Significance:** the average value is the **DC equivalent of an AC waveform in terms of charge (stored/transferred)**. If the AC average current equals the DC current, both circuits deliver the same charge. [P2 15:52] [P2 16:03] [slide 19]
- The teacher's view: "average nikaalna RMS se aasaan hai", meaning the average is easier to find than the RMS. [P2 19:34] [P2 35:09]

![Slide 18: average value as DC equivalent in terms of charge; I_avg = (1/T)∫i dt = area over one period / period](slides/p18.jpg)

### 2.9 Rectified waveforms (named in class)
- **Half-wave rectified sine**: the negative half is removed (set to zero). Its period stays $2\pi$. [P2 09:24] [P2 09:51] [P2 18:39] [P2 22:07]
- **Full-wave rectified sine**: the negative half is made positive (modulus taken). Its period becomes $\pi$. [P2 20:15] [P2 20:30] [P2 22:07]
- A unipolar pulse train (on for $T/2$, zero for $T/2$) is "a square wave that has been half-wave rectified". [P2 22:07]
- Rectifiers are studied in power electronics and analog electronics. [P2 09:24]

### 2.10 Sawtooth and triangular waveforms
- **Sawtooth**: the name comes from the teeth of a wood-cutting saw ("aari"). "Saw" is the saw and "tooth" is its teeth; the waveform has that shape. [P2 14:01]
- **Triangular waveform**: it rises and then falls linearly. [P2 23:40] [slide 17] [slide 27]
- For the RMS, a sawtooth and a triangle of the same height and duration have the same energy, $A^2T/3$. [P2 04:36] [slide 8]

### 2.11 Orthogonality of signals
- **Purpose:** orthogonality is "useful in determining rms value", because it lets you add the energies/powers of the separate parts of a complicated waveform. [slide 28]
- In general usage, orthogonal means perpendicular. Two vectors are orthogonal when they are perpendicular, and the test is that their **dot product is zero**. [P2 24:08] [slide 28]
- Signals and vectors have many similarities. Much that is defined for vectors is also defined for signals; this comes again in Signals & Systems. [P2 26:37]
- The dot product is also called the **inner product**. Two signals are orthogonal when their **inner product is zero**. [P2 26:50] [slide 28]
- For real-valued signals $x_1(t), x_2(t)$ with common period $T$, the inner product is the integral of their product over one period: $\langle x_1, x_2\rangle = \int_{\langle T\rangle} x_1(t)x_2(t)\,dt$. [P2 26:50] [P2 27:02] [slide 28]
- $\int_{\langle T\rangle}$ means **integration over any one period**: $0$ to $T$, $-T/2$ to $T/2$, $-T/4$ to $3T/4$, $T$ to $2T$, and so on. "Shuroo kahin se bhi ho aur khatm kahin par bhi ho", as long as the interval is exactly one period. [P2 27:14] [P2 27:21]
- On the slide: $x_1(t)$ and $x_2(t)$ are two real-valued signals with common period $T$; if their inner product is 0 they are orthogonal, and then for $x(t) = x_1(t) + x_2(t)$, $E_x = E_{x1}+E_{x2}$ and $P_x = P_{x1}+P_{x2}$. [slide 28]
- **Consequence:** for orthogonal signals, the energies add, the powers add, and the RMS values add "under root $a^2+b^2$": $\text{rms} = \sqrt{\text{rms}_1^2 + \text{rms}_2^2}$. (Power = RMS².) [P2 27:33] [P2 27:49] [P2 27:57] [slide 28]
- **Why non-overlapping pieces are orthogonal.** Break a complicated waveform into pieces that never overlap in time, for example one on 0-1 s, the next on 1-2 s, the next on 2-3 s. At any instant at most one piece is non-zero, so the product of any two is zero everywhere. The integral of the product is then zero, so they are orthogonal. [P2 28:05] [P2 28:18] [P2 28:26] [P2 28:37] [slide 29]
- Teacher's example: a graph containing a triangle, a rectangle and a sinusoid. Separate them into non-overlapping pieces ("koi bhi do signal same time par present hi na ho") and add their energies directly. [P2 28:50] [P2 28:56] [P2 29:09] [P2 29:23]
- **Sinusoids of different but harmonically related frequencies** ($\omega_1 = m\omega_0$, $\omega_2 = n\omega_0$, $m\ne n$) are **always orthogonal**, whatever their phase difference. [P2 29:23] [P2 29:38] [P2 29:51] [P2 30:04] [slide 29]
- **Sinusoids of the same frequency** ($m=n$) are orthogonal **only if the phase difference is an odd multiple of $\pi/2$**: $\Delta\phi = (2k+1)\pi/2$, i.e. $\pi/2, 3\pi/2, 5\pi/2, \dots$ [P2 29:51] [P2 30:04] [P2 33:24] [slide 29]
- **Fourier series:** $x(t) = X_0 + X_1\sin(\omega t+\phi_1) + X_2\sin(2\omega t+\phi_2) + \dots$ The DC term and all harmonic terms are mutually orthogonal, so their energies (and powers) add. [P2 30:17] [P2 30:31] [slide 29]
- The teacher called orthogonality "ek bahut fantastic concept". [P2 12:15]

![Slide 28: orthogonality via inner product; for orthogonal signals E and P add, rms = √(rms₁² + rms₂²)](slides/p28.jpg)

![Slide 29: non-overlapping pieces are orthogonal; conditions for sinusoids (m≠n any Δφ; m=n needs Δφ=(2k+1)π/2); Fourier series energy, power and RMS](slides/p29.jpg)

### 2.12 Period of a sum of signals
- When signals with different periods are added, the overall period is the **LCM** of their periods. In the RMS calculation, $T$ cancels anyway, so it was left as a symbol in Q16. [P2 34:03] [P2 34:18]

## 3. Definitions

- **Periodic function:** a function or graph where a pattern keeps repeating itself after regular intervals of time. [slide 3] [P1 01:54]
- **Period:** any interval after which the function repeats ($T, 2T, 3T, \dots$). [P1 02:33] [P1 02:47]
- **Fundamental (time) period:** the minimum time interval at which the function repeats. [slide 3] [P1 02:19]
- **Peak (maximum) value:** the largest instantaneous value of the waveform. [slide 2] [P1 01:29]
- **Average (mean) value:** $\frac{1}{T}\int_0^T x(t)\,dt$, i.e. area over one period ÷ period. It is the DC equivalent of the AC waveform in terms of charge. [slide 18] [slide 19] [P2 15:30]
- **RMS (effective) value:** $\left[\frac{1}{T}\int_0^T x^2(t)\,dt\right]^{1/2}$, the root of the mean of the square. It is the DC equivalent in terms of power dissipated / heat produced. [slide 6] [slide 7] [P2 02:52]
- **Mean square value (MSV):** $\frac{1}{T}\int_0^T x^2\,dt$, which equals signal power $P$ (RMS without the root). [slide 8] [P2 05:41]
- **Energy of a waveform (signal energy):** the energy that would be dissipated if the waveform were applied across a 1 Ω resistor, i.e. $\int x^2\,dt$ over the interval. [P2 04:51]
- **Signal power:** energy in one period ÷ period. [P2 05:27] [slide 8]
- **Harmonically related sinusoids:** sinusoids whose frequencies are integer multiples of one frequency $\omega_0$ ($\omega_0, 2\omega_0, 3\omega_0, \dots$). [P1 04:36]
- **LTI system:** a system that is both linear (homogeneity + superposition) and time-invariant. [P1 05:03]
- **Time-invariant system:** one where a shift (delay) of the input by $t_0$ produces the same shift $t_0$ in the output. [P1 05:17]
- **Eigenfunction / eigen signal (of a system):** a signal that produces an output of the same type when applied as input. For LTI systems sinusoids are eigenfunctions (same frequency, amplitude and phase may change). [P1 05:42] [P2 00:00] [slide 4]
- **Inner product (of real signals with common period T):** $\langle x_1(t),x_2(t)\rangle = \int_{\langle T\rangle}x_1(t)x_2(t)\,dt$. [slide 28] [P2 27:02]
- **Orthogonal signals:** signals whose inner product is zero, by analogy with vectors whose dot product is zero. [slide 28] [P2 26:50]
- **Half-wave rectified waveform:** the negative portion of the waveform is removed (made zero). [P2 22:07]
- **Full-wave rectified waveform:** the negative portion is made positive (modulus). [P2 20:15] [P2 22:07]
- **Sawtooth waveform:** a linear ramp up to a peak followed by a sudden drop, repeated, like saw teeth. [P2 14:01] [slide 16]
- **Square wave (bipolar):** $+V_m$ for half a period and $-V_m$ for the other half. [P2 11:18] [slide 14]

## 4. Formulas

| Formula | Meaning of symbols | Conditions / when valid | Source |
|---|---|---|---|
| $I = V/R,\ P = I^2R,\ E = I^2Rt$ | DC current, power, energy in a resistor | DC (constant) quantities | [slide 5] [P2 00:53] |
| $p(t) = i^2(t)R$ | instantaneous power | time-varying current | [slide 5] [P2 01:11] |
| $E = \int_0^T i^2(t)R\,dt$ | energy over one period $T$ | periodic current | [slide 5] [P2 01:29] |
| $P_{ac} = I_{rms}^2R,\ E = I_{rms}^2RT$ | AC power written like DC | definition of RMS | [slide 5] [slide 6] [P2 02:03] |
| $I_{rms}^2T = \int_0^T i^2(t)\,dt$ | comparison step | — | [slide 6] [P2 02:36] |
| $I_{rms} = \left[\frac{1}{T}\int_0^T i^2(t)\,dt\right]^{1/2}$ | root of mean of square | periodic waveform, $T$ = period | [slide 6] [P2 02:52] |
| $E_{rect} = A^2T$ | energy of a rectangle of height $A$, width $T$ | constant level $A$ for duration $T$ | [slide 8] [P2 04:36] |
| $E_{saw} = E_{tri} = A^2T/3$ | energy of a sawtooth/triangle of peak $A$, base $T$ | linear ramp(s) from 0 to $A$ | [slide 8] [P2 04:36] |
| $E_{lobe} = A^2T/2$ | energy of one sine/cosine lobe of peak $A$, duration $T$ | one half-cycle (or whole cycles) of a sinusoid | [slide 8] [P2 04:36] [P2 07:55] |
| $P = E/T$ | signal power = mean square value (MSV) | $T$ = period of the signal | [slide 8] [P2 05:27] |
| $\text{rms} = \sqrt{P}$ | RMS from signal power | — | [slide 8] [P2 05:27] |
| $\sin^2\omega t = \frac{1-\cos2\omega t}{2}$ | trig identity | used in the sine RMS integral | [slide 9] [P2 06:55] |
| $Q = It$ | DC charge | constant current | [slide 18] [P2 14:53] |
| $Q = \int_0^T i(t)\,dt$ | charge over one period | time-varying current | [slide 18] [P2 15:16] |
| $I_{avg} = \frac{1}{T}\int_0^T i(t)\,dt = \frac{\text{area over 1 period}}{\text{period}}$ | average value | periodic waveform; area is signed | [slide 18] [P2 15:30] |
| Area of one sine lobe $= 2V_m$ | $\int_0^{\pi}V_m\sin\theta\,d\theta$ | **x-axis in angle ($\theta$ or $\omega t$)** | [slide 19] [P2 17:27] [P2 34:45] |
| Area of triangle $= \frac12 \times \text{base}\times\text{height}$; rectangle $=$ height × width | areas for the average | — | [slide 19] [P2 17:45] [P2 34:30] |
| $\langle x_1,x_2\rangle = \int_{\langle T\rangle}x_1x_2\,dt = 0$ | orthogonality condition | real signals, common period $T$ | [slide 28] [P2 27:02] |
| $E_x = E_{x1}+E_{x2}+\dots,\ P_x = P_{x1}+P_{x2}+\dots$ | energies/powers add | components mutually orthogonal | [slide 28] [slide 29] [P2 27:33] |
| $\text{rms} = \sqrt{P_{x1}+P_{x2}} = \sqrt{\text{rms}_1^2+\text{rms}_2^2}$ | RMS of a sum | orthogonal components | [slide 28] [P2 27:49] |
| $m\ne n$: orthogonal for any $\Delta\phi$; $m=n$: orthogonal iff $\Delta\phi = (2k+1)\pi/2$ | $x_1 = A_1\sin(m\omega_0t+\phi_1)$, $x_2 = A_2\sin(n\omega_0t+\phi_2)$ | harmonically related sinusoids | [slide 29] [P2 29:51] [P2 33:24] |
| $E_x = X_0^2T + X_1^2\frac{T}{2} + X_2^2\frac{T}{2}+\dots$ | Fourier series energy over a period | $x = X_0 + \sum X_k\sin(k\omega t+\phi_k)$ | [slide 29] [P2 30:17] |
| $P = X_0^2 + \frac{X_1^2}{2}+\frac{X_2^2}{2}+\dots$ | Fourier series power | same | [slide 29] [P2 30:31] |
| $\text{rms} = \left[X_0^2 + \frac12(X_1^2+X_2^2+\dots)\right]^{1/2}$ | Fourier series RMS | same | [slide 29] [P2 30:31] |
| $T_{overall} = \text{LCM}(T_1, T_2, \dots)$ | common period of a sum | sum of periodic signals | [P2 34:03] |

**Standard results (from the solved questions)**

| Waveform | Period | Average | RMS | Source |
|---|---|---|---|---|
| Sine $V_m\sin\omega t$ (full cycle) | $2\pi$ | $0$ | $V_m/\sqrt2$ | [slide 9] [slide 21] |
| Full-wave rectified sine | $\pi$ | $2V_m/\pi$ | $V_m/\sqrt2$ | [slide 11] [slide 22] |
| Half-wave rectified sine | $2\pi$ | $V_m/\pi$ | $V_m/2$ | [slide 12] [slide 20] [slide 23] |
| Shifted sine | $2\pi$ | unchanged (0) | $V_m/\sqrt2$ | [slide 13] |
| Bipolar square wave $\pm V_m$ | $T$ | $0$ | $V_m$ (RMS = peak) | [slide 14] [slide 24] |
| Unipolar pulse, 50% duty ($V_m$ for $T/2$, 0 for $T/2$) | $T$ | $V_m/2$ | $V_m/\sqrt2$ | [slide 15] [slide 25] |
| Sawtooth $0\to V_m$ | $T$ | $V_m/2$ | $V_m/\sqrt3$ | [slide 16] [slide 26] |
| Triangle $0\to V_m\to 0$ | $T$ | $V_m/2$ | $V_m/\sqrt3$ | [slide 17] [slide 27] |

![Slide 8: 4-step RMS method and standard waveform energies (rectangle A²T, sawtooth and triangle A²T/3, sine lobe A²T/2)](slides/p08.jpg)

## 5. Derivations

### 5.1 General expression for the RMS value [P2 00:53] - [P2 02:52] [slide 5] [slide 6]
1. DC circuit: $P = I^2R$, so energy in time $T$ is $E = I^2RT$.
2. AC circuit: $p(t) = i^2(t)R$, so energy over one period is $E = \int_0^T i^2(t)R\,dt$.
3. We want AC power in the DC form $P = I_{rms}^2R$, so $E = I_{rms}^2RT$.
4. Equate the energies and cancel $R$: $I_{rms}^2T = \int_0^T i^2(t)\,dt$.
5. $I_{rms}^2 = \frac{1}{T}\int_0^T i^2(t)\,dt$, so
$$I_{rms} = \left[\frac{1}{T}\int_0^T i^2(t)\,dt\right]^{1/2}$$
6. Reading the formula: square, then mean, then root, hence "root mean square".

### 5.2 General expression for the average value [P2 14:34] - [P2 15:52] [slide 18]
1. DC: $I$ is constant, so $Q = IT$.
2. AC: charge over one period is $Q = \int_0^T i(t)\,dt$.
3. Compare with DC, $Q = I_{avg}T$: $I_{avg}T = \int_0^T i(t)\,dt$.
4. $$I_{avg} = \frac1T\int_0^T i(t)\,dt = \frac{\text{area over 1 period}}{\text{period}}$$

### 5.3 RMS of $V_m\sin\omega t$: conventional method [P2 06:22] - [P2 07:35] [slide 9]
1. Period $= 2\pi$ (in $\omega t$).
2. $V_{rms} = \left[\frac{1}{2\pi}\int_0^{2\pi}V_m^2\sin^2\omega t\,d(\omega t)\right]^{1/2}$
3. Take $V_m$ out and use $\sin^2\omega t = \frac{1-\cos2\omega t}{2}$. The "2" in the denominator combines with $2\pi$ to give $4\pi$:
$V_{rms} = V_m\left[\frac{1}{4\pi}\int_0^{2\pi}(1-\cos2\omega t)\,d(\omega t)\right]^{1/2}$
4. $\int_0^{2\pi}1\,d(\omega t) = 2\pi$; $\int\cos2\omega t = \frac{\sin2\omega t}{2}$, which is 0 at both 0 and $2\pi$.
5. $V_{rms} = V_m\sqrt{\frac{2\pi}{4\pi}} = \frac{V_m}{\sqrt2}$.

### 5.4 RMS of $V_m\sin\omega t$: direct (energy) method [P2 07:35] - [P2 08:12] [slide 10]
1. One period contains two sine lobes (one positive, one negative), each of duration $\pi$. Squaring makes both positive.
2. Energy of one lobe = height² × duration / 2, so $E = \frac{V_m^2\pi}{2} + \frac{V_m^2\pi}{2} = V_m^2\pi$.
3. $P = E/\text{period} = V_m^2\pi/2\pi = V_m^2/2$.
4. $\text{rms} = \sqrt{P} = V_m/\sqrt2$.

### 5.5 Area of one sine lobe [P2 17:27] [slide 19]
- Plotted against $\theta$ or $\omega t$: $\int_0^{\pi}V_m\sin\theta\,d\theta = V_m[-\cos\theta]_0^{\pi} = 2V_m$ ("2 times the maximum value"). This shortcut avoids integration ("Yahaan se integration bach jaata hai"). [P2 17:45]

### 5.6 Why energies add for orthogonal signals [P2 27:33] - [P2 29:23] [slide 28] [slide 29]
- In class the teacher stated the result and justified the non-overlapping case: the product of any two pieces is zero at every instant, so the integral (inner product) is zero and the energies add.
- *Supplementary step (not written in class):* $\int(x_1+x_2)^2dt = \int x_1^2dt + \int x_2^2dt + 2\int x_1x_2\,dt$. The last term is twice the inner product, which is zero for orthogonal signals, so $E_x = E_{x1}+E_{x2}$.

## 6. Worked examples and solved questions

### Q1. RMS of $V_m\sin\omega t$ [slide 9] [slide 10] [P2 06:22] - [P2 08:30]
- Method 1 (conventional integration) and Method 2 (direct energy) are shown in Sections 5.3 and 5.4.
- **Answer: $V_m/\sqrt2$.** [slide 32]
- Key idea: both methods give the same answer. "Basic formula se bhi ja sakte ho ya phir aap direct method se bhi." [P2 08:30]

![Slide 9: sine wave with the conventional-method integration giving Vm/√2](slides/p09.jpg)

### Q2. RMS of a full-wave rectified sine [slide 11] [P2 08:30] - [P2 09:24]
- Period $= \pi$ ("pi ke baad repeat kar raha hai").
- Energy in one period (one lobe) $= V_m^2\pi/2$.
- $P = \frac{V_m^2\pi/2}{\pi} = V_m^2/2$.
- **RMS $= V_m/\sqrt2$.**
- Karan answered $V_m/\sqrt2$ correctly in chat ("Bahut badhiya karan"). [P2 09:24]
- Key idea: full-wave rectification does not change the RMS, because squaring removes the sign anyway.

![Slide 11: full-wave rectified sine, period π; energy Vm²π/2, P = Vm²/2, rms = Vm/√2](slides/p11.jpg)

### Q3. RMS of a half-wave rectified sine [slide 12] [P2 09:24] - [P2 10:46]
- Period $= 2\pi$. Half the period has the sine lobe and the other half ($\pi$ to $2\pi$) is zero, so there is no energy there.
- Energy $= V_m^2\pi/2$. $P = \frac{V_m^2\pi/2}{2\pi} = V_m^2/4$.
- **RMS $= V_m/2$.**
- Key idea: identify the period correctly. The empty half contributes no energy but still counts in the period.

![Slide 12: half-wave rectified sine, period 2π, energy Vm²π/2, P = Vm²/4, rms = Vm/2](slides/p12.jpg)

### Q4. RMS of a shifted sine wave [slide 13] [P2 11:00] - [P2 11:18]
- The wave is $V_m\sin$ shifted by $\phi$.
- Shifting does not affect the RMS (or the average). **RMS $= V_m/\sqrt2$.**

![Slide 13: sine wave shifted by φ; shifting does not affect RMS or average](slides/p13.jpg)

### Q5. RMS of a square wave ($+V_m$ on 0 to $T/2$, $-V_m$ on $T/2$ to $T$) [slide 14] [P2 11:18] - [P2 11:35]
- Energy $= V_m^2\cdot\frac T2 + (-V_m)^2\cdot\frac T2 = V_m^2T$.
- $P = V_m^2$, so **RMS $= V_m$**.
- Key result: **RMS = peak value for a square wave.**

![Slide 14: bipolar square wave ±Vm; energy Vm²T, rms = Vm = peak](slides/p14.jpg)

### Q6. RMS of a unipolar pulse train ($V_m$ on 0 to $T/2$, 0 on $T/2$ to $T$) [slide 15] [P2 12:15] - [P2 13:13]
- Energy over one period $= V_m^2\cdot T/2$. $P = V_m^2/2$.
- **RMS $= V_m/\sqrt2$.**
- The teacher asked students to solve it quickly: "speed pakdiye".

### Q7. RMS of a sawtooth ($0\to V_m$ over $T$) [slide 16] [P2 13:13] - [P2 14:34]
- Period $= T$. Energy $= V_m^2T/3$. $P = V_m^2/3$.
- **RMS $= V_m/\sqrt3$.**

![Slide 16: sawtooth wave of period T; energy Vm²T/3, rms = Vm/√3](slides/p16.jpg)

### Q8. RMS of a triangular wave (peak $V_m$ at $T/2$, period $T$) [slide 17] [P2 14:01] - [P2 14:34]
- Energy $= V_m^2T/3$. $P = V_m^2/3$.
- **RMS $= V_m/\sqrt3$.**

![Slide 17: triangular wave with peak Vm at T/2; same energy as sawtooth, rms = Vm/√3](slides/p17.jpg)

### Example: average of a sawtooth + negative rectangle (on the "General Expression for Average" slide) [slide 19] [P2 17:45] - [P2 18:14]
- Waveform: a ramp from 0 to $V_m$ over $0$ to $\pi$, then $-V_m$ over $\pi$ to $2\pi$. Period $2\pi$.
- Triangle area $= \frac12V_m\pi$; rectangle area $= -V_m\pi$.
- Average $= \frac{\frac12V_m\pi - V_m\pi}{2\pi} = -\frac{V_m}{4}$.
- **Answer: $-V_m/4$.** Key idea: areas below the axis are negative.

![Slide 19: area of one sine lobe = 2Vm (shaded); example ramp + negative rectangle with average -Vm/4](slides/p19.jpg)

### Average of a half sine wave (half-wave rectified) [slide 20] [P2 18:14] - [P2 19:34]
- Period $= 2\pi$. Area over one period = one lobe $= 2V_m$.
- Average $= 2V_m/2\pi$. **Answer: $V_m/\pi$.**
- A student (Karan) answered correctly; another (Bhoopendra) gave a numerical value by substituting $\pi$. [P2 18:56] [P2 19:34]

![Slide 20: half-wave rectified sine; area over one period 2Vm, average = Vm/π](slides/p20.jpg)

### Q9. Average of a full sine wave [slide 21] [P2 19:34] - [P2 20:15]
- Positive lobe area $= 2V_m$; negative lobe area $= -2V_m$; total $= 0$.
- **Average $= 0$.**

### Q10. Average of a full-wave rectified sine [slide 22] [P2 20:15] - [P2 21:02]
- Period $= \pi$. Area in one period $= 2V_m$.
- **Average $= 2V_m/\pi$.**
- Alternative: if you take the period as $2\pi$, the area is $4V_m$ (two lobes), and $4V_m/2\pi = 2V_m/\pi$ again. [P2 34:56]

![Slide 22: full-wave rectified sine with period π; area 2Vm, average 2Vm/π](slides/p22.jpg)

### Q11. Average of a half-wave rectified sine [slide 23] [P2 21:02]
- Already discussed: **$V_m/\pi$.**
- Note: the answer-key slide lists Q11 as $2V_m/\pi$, which conflicts with this. See Section 15.

### Q12. Average of a bipolar square wave [slide 24] [P2 21:21] - [P2 22:07]
- Area $V_m\cdot T/2$ and $-V_m\cdot T/2$; total area $= 0$. **Average $= 0$.**

### Q13. Average of a unipolar pulse ($V_m$ for $T/2$, period $T$) [slide 25] [P2 22:07] - [P2 22:32]
- Area $= V_m\cdot T/2$. **Average $= V_m/2$.**
- Described as a square wave that has been half-wave rectified.

### Q14. Average of a sawtooth [slide 26] [P2 22:32] - [P2 23:40]
- Area $= \frac12V_mT$. **Average $= V_m/2$.**

### Q15. Average of a triangular wave [slide 27] [P2 23:40] - [P2 24:08]
- Area $= \frac12V_mT$. **Average $= V_m/2$.**

### Q16. RMS of $x(t) = 2\sin(3\pi t+30^\circ) - 4\sin(7\pi t+40^\circ)$ [slide 30] [P2 30:46] - [P2 31:34]
- Options: A. 4.424, B. 3.424, C. 2.524, D. 5.524.
- $\omega_1 = 3\pi$ and $\omega_2 = 7\pi$ are different frequencies but harmonically related (3rd and 7th multiples of $\pi$), so the terms are orthogonal. Phase is irrelevant because $m\ne n$. [P2 33:24]
- $E = 2^2\cdot\frac T2 + (-4)^2\cdot\frac T2$.
- $P = \frac{2^2}{2}+\frac{4^2}{2} = 2+8 = 10$.
- RMS $= \sqrt{10} = 3.162$.
- "Closest to yahi hai b": the slide ticks **B (3.424)**, and the answer key says B. Note that $\sqrt{10}=3.162$ does not exactly match any option; B is just the closest.
- $T$ was left as a symbol because it cancels. The true common period is the LCM of the two periods. [P2 34:03] [P2 34:18]

![Slide 30: sum of two harmonically related sinusoids; energies add, P = 10, rms = 3.162 (option B closest)](slides/p30.jpg)

### Q17. RMS of the triangle + rectangle waveform [slide 31] [P2 31:34] - [P2 33:08]
- Waveform: a ramp from (0,0) to (5,10), then $-5$ V from 5 to 10 s. Period $= 10$ s.
- Options: A. 5.40, B. 3.40, C. 4.52, D. 7.20.
- Split into $x_1$ (ramp on 0-5) and $x_2$ ($-5$ on 5-10). They do not overlap, so $\int_{\langle T\rangle}x_1x_2\,dt = 0$ and they are orthogonal.
- $E_1 = 10^2\times5/3 = 500/3$; $E_2 = (-5)^2\times5 = 125$.
- $E = 500/3 + 125 = 875/3$. $P = E/10 = 87.5/3 \approx 29.17$.
- RMS $= \sqrt{29.17} \approx 5.40$. **Answer: A.**
- The teacher had solved this question earlier by adding energies directly, before orthogonality was taught. "Actually na yah question orthogonality se banta hai." [P2 31:34] [P2 31:49] [P2 32:54]

![Slide 31: waveform split into non-overlapping x1 (ramp 0-5) and x2 (-5 on 5-10); E = 875/3, rms = 5.4](slides/p31.jpg)

**Answer key for Q1-Q17 (slide 32):** 1. $V_m/\sqrt2$; 2. $V_m/\sqrt2$; 3. $V_m/2$; 4. $V_m/\sqrt2$; 5. $V_m$; 6. $V_m/\sqrt2$; 7. $V_m/\sqrt3$; 8. $V_m/\sqrt3$; 9. 0; 10. $2V_m/\pi$; 11. $2V_m/\pi$ (should be $V_m/\pi$, see Section 15); 12. 0; 13. $V_m/2$; 14. $V_m/2$; 15. $V_m/2$; 16. B; 17. A. [slide 32]

## 7. Traps and common mistakes

- **Do not confuse signal energy/power with circuit energy/power.** In the RMS steps, "energy" means the waveform's energy in a 1 Ω resistor. "Yah network ka power nahin hai... yah signal ka power hai." [P2 04:51] [P2 05:27] [P2 05:50] [P2 06:09]
- **Find the period first and find it correctly.** The full-wave rectified sine has period $\pi$; the half-wave rectified sine has period $2\pi$. Dividing by the wrong period gives the wrong answer. [P2 08:30] [P2 09:51] [P2 10:06] [P2 20:30]
- **Empty (zero) parts of a period still count in the period.** For the half-wave rectified sine, the energy comes only from 0 to $\pi$, but you still divide by $2\pi$. [P2 10:46]
- **Area under the axis is negative for averages.** For RMS, the square makes it positive. This is why a full sine or a bipolar square wave has average 0 but non-zero RMS. [P2 07:55] [P2 19:49] [P2 21:21]
- **"Area of a sine lobe = $2V_m$" holds only when the x-axis is an angle ($\theta$ or $\omega t$).** "Sine ka area jab niche angle likha hota hai." [P2 17:27] [P2 34:45] [slide 19]
- **Same-frequency sinusoids are NOT automatically orthogonal.** They are orthogonal only when the phase difference is an odd multiple of $\pi/2$. You may add their energies directly only then. Different, harmonically related frequencies are always orthogonal. [P2 30:04] [P2 33:24] [P2 33:39]
- **Don't add RMS values directly, even for orthogonal parts.** Add powers (RMS²) and then take the root: $\sqrt{a^2+b^2}$. [P2 27:57]
- **For orthogonality by splitting, the pieces must be non-overlapping.** If two pieces are non-zero at the same time, their product need not integrate to zero. [P2 28:18] [P2 29:09]
- **The integration interval for the inner product must be exactly one period**, though it can start anywhere. [P2 27:21]
- **Average and RMS are not "network-only" ideas.** They are a mathematical concept for any periodic waveform. [P1 00:44]
- **Period vs fundamental period:** $2T, 3T, \dots$ are also periods. When asked for the fundamental period, give the minimum one. [P1 02:47] [P1 03:13]

## 8. Shortcuts and tricks

- **4-step RMS method (memorise):** (1) take one period; (2) find the energy in that period using the standard shapes; (3) $P = E/T$ (the MSV); (4) $\text{rms} = \sqrt P$. [P2 04:21] [P2 05:58] [slide 8]
- **Memorise three standard energies** ("ye tin waveform ki energy yaad rahni chaahie"): rectangle $A^2T$; sawtooth/triangle $A^2T/3$; sine lobe $A^2T/2$, where $T$ is that piece's own duration. [P2 04:36] [P2 05:58] [slide 8]
- **Average = area ÷ period.** Use geometry instead of integration: triangle $\frac12bh$, rectangle $h\times w$, sine lobe $2V_m$. [P2 15:30] [P2 17:45] [P2 34:30] [P2 35:09]
- **Shifting does not change RMS or average.** Recognise a shifted standard wave and write the answer directly. [P2 11:18] [slide 13]
- **RMS = peak for a (bipolar) square wave.** [P2 11:35] [slide 14]
- **Standard results table** (Section 4): sine $V_m/\sqrt2$; full-wave rectified $V_m/\sqrt2$ (avg $2V_m/\pi$); half-wave rectified $V_m/2$ (avg $V_m/\pi$); sawtooth/triangle $V_m/\sqrt3$ (avg $V_m/2$); 50% pulse $V_m/\sqrt2$ (avg $V_m/2$).
- **Complicated waveform → split into non-overlapping pieces** (triangle, rectangle, sine lobes), add the energies, divide by the period, take the root. [P2 28:50] [P2 29:23] [slide 31]
- **Sum of sinusoids / Fourier series:** $\text{rms} = \sqrt{X_0^2 + \frac{X_1^2}{2} + \frac{X_2^2}{2}+\dots}$, valid when the terms are orthogonal. The phases don't matter for different harmonic frequencies. [P2 30:31] [slide 29]
- **$T$ cancels.** In sum-of-sinusoids problems keep $T$ symbolic; you don't need to compute the LCM period. [P2 34:03]
- **MCQ check:** if the computed value doesn't match exactly, choose the closest option, as in Q16. [P2 31:34]

## 9. Exam guidance

- Average and RMS are used in networks, signals, analog electronics and power electronics. "Ab yah har subject mein carry karna." [P1 00:31] [P2 33:39]
- You should know **both the basic formula and the shortcut** for any given graph. [P2 33:39]
- **GATE PYQ mention:** about 1-2 years ago GATE asked about a sinusoid passed through a **clipper**. The clipped waveform was shown, and you had to find the ratio of the clipped waveform's RMS to the original sine's RMS ($V_m/\sqrt2$). [P2 33:52] [P2 34:03]
- Question types seen: numerical RMS/average of standard and composite graphs, MCQs with close options (Q16, Q17), and sums of sinusoids using orthogonality. [slides 30-31] [slides 33-44]
- **"\*\*SN" (short-note) marks on the slides:** the teacher starred these slides as must-revise short-note material: slide 6 (RMS formula $I_{rms} = [\frac1T\int_0^T i^2dt]^{1/2}$, RMS = DC equivalent in power; power in DC $= I^2R$, in AC $= I_{rms}^2R$), slide 8 (4-step RMS method and standard energies), slide 19 (average = DC equivalent in terms of charge; sine-lobe area $2V_m$), slide 28 (orthogonality, $\text{rms} = \sqrt{\text{rms}_1^2+\text{rms}_2^2}$) and slide 29 (sinusoid orthogonality conditions, Fourier-series RMS). [slide 6] [slide 8] [slide 19] [slide 28] [slide 29]
- **Network weightage:** the maximum weightage of Networks in GATE comes from the third and fourth units (transients and AC analysis, by the teacher's order of units). Get serious from the second unit (theorems) onwards. [P2 35:44] [P2 35:57]

## 10. Teacher tips and study advice

- Learn the three standard energies and the three or four RMS steps. They come back in Signals & Systems, where this will feel like revision. [P2 05:58] [P2 06:09]
- Practise for speed: "thoda kam time mein answer do, speed pakdiye." [P2 12:15]
- **Distraction / time management (answer to a student):** while studying, keep your mobile internet off so no messages come. Keep calling on so anyone with urgent work can still call. The teacher added a joke: if you are lost in thoughts of someone, that is a bigger problem. [P2 10:46] [P2 11:00]
- "Doctor ke paas bimaari ka ilaaj lene jaoge to bimaari to bataoge": when asking for guidance, describe your problem fully. [P2 10:06]
- The next unit (theorems) needs more practice than this one, since it goes a step beyond class 12 concepts. Strong basics will make theorems easier. [P2 35:22]
- The difficulty will rise through theorems, then transients, then AC (the most important unit), and then get easier again. Be more serious, disciplined and hard-working in the next three units. [P2 35:44]

## 11. Motivation

- "Agar mehnat karoge to dikkat nahin aaegi, usko kar le jaoge cross." [P2 35:22]
- "Agar uska phobia banaoge to bilkul darte rah jaoge. To darna mat." Theorems need a little more effort than this topic, but don't fear them. [P2 35:36]
- This topic was "ekdam basic... fundamental", so you should know it well. The level will rise gradually from here. [P2 35:36]

## 12. Student doubts and Q&A

- **Soory dip (chat): "Time management nahin ho pa raha, distraction hota hai."** The teacher asked what kind of distraction it was, comparing it to telling a doctor your illness. Advice: switch off mobile internet while studying and keep calling on. [P2 09:51] [P2 10:06] [P2 10:46] [P2 11:00]
- **Anjali: confusion about finding areas for the average.** Answer: triangle $= \frac12\times$ base $\times$ height; rectangle/square $=$ height $\times$ width (e.g. $V_m\times T/2$); one sine lobe (x-axis in angle) $= 2V_m$, and two lobes give $4V_m$. For the full-wave rectified sine, period $\pi$ gives $2V_m/\pi$, and taking $2\pi$ with area $4V_m$ gives the same. No other shapes were needed. [P2 34:30] [P2 34:45] [P2 34:56] [P2 35:09]
- **Implicit question on Q16: what time period was used?** Answer: $T$ was left symbolic because it cancels when finding power. The real overall period is the LCM of the individual periods. [P2 34:03] [P2 34:18]
- **Students answering in chat:** Karan correctly gave $V_m/\sqrt2$ (Q2) and $V_m/\pi$ (half-wave average); Bhoopendra gave a numerical value by substituting $\pi$. [P2 09:24] [P2 18:56] [P2 19:34]
- **Nitish asked for guidance** in a partial message. The teacher asked students to type the full message at once, or raise a hand and say so in chat so the teacher can take them on audio. [P2 35:57] [P2 36:16]
- **Stream delay / low-delay setting** (implied student request): see Section 16. [P2 36:50]

## 13. Links to other topics and subjects

- **Signals & Systems:** signal energy and power, the RMS steps, LTI systems, eigenfunctions, the inner product, orthogonality and the Fourier series will all be covered in detail there. [P1 05:29] [P1 05:42] [P2 05:58] [P2 26:37]
- **Power electronics / analog electronics:** half-wave and full-wave rectifiers, clippers (GATE question), and the RMS/average of their outputs. [P2 09:24] [P2 33:52]
- **AC analysis (later chapter of Networks):** why sinusoids are used, and RMS as the "effective value" used in AC power ($P = I_{rms}^2R$). [P1 03:26] [P2 03:37]
- **Fourier series / Fourier analysis:** any periodic waveform as a sum of harmonically related sinusoids; RMS from the harmonic amplitudes. [P1 04:21] [P2 29:38] [slide 29]
- **Vector algebra:** dot product = 0 means perpendicular, the analogue of the signal inner product = 0. [P2 24:08] [P2 26:50]
- **Builds on:** DC circuit power and energy ($I^2R$, $I^2Rt$), charge $Q = It$, the meaning of "sinusoid" from an earlier lecture, and linearity (homogeneity + superposition). [P2 00:53] [P2 14:53] [P1 03:41] [P1 05:03]
- **Measurement (instruments/energy meter):** assignment Q8 (immersion heater, energy meter) applies RMS-power equivalence. [slide 40]

## 14. Assignments and next lecture

**Student's Assignment (slides 33-44); answer key on slide 45.** These were not solved in class and will be discussed tomorrow. [P2 34:18] [P2 35:57] The hints below are my own working, not the teacher's.

*Basic*

1. $i_1 = 10\cos\omega t - 7\cos3\omega t - 3\sin5\omega t$, $i_2 = 10\sin\omega t + 3\cos3\omega t + 7\sin5\omega t$: compare the RMS values. Key: **(A) nonzero and equal**. Hint: the amplitude sets {10, 7, 3} and {10, 3, 7} give the same $\sum X^2/2$. [slide 33] [slide 45]

2. Power dissipation for a 10 A pulse current (on 0-2, off 2-4, period 4). Key: **(B) $P_{avg} = P_{peak}/2$**. Hint: 50% duty, so $I_{rms}^2 = I_m^2/2$. [slide 34] [slide 45]
3. RMS of a current that ramps from 0 to 10 A on 0-2, is $-10$ A on 2-4, period 4. Key: **(C) 8.165 A**. Hint: $E = 100\cdot2/3 + 100\cdot2$, $P = 66.67$. [slide 35] [slide 45]
4. Average and RMS of a sine conducting from $\pi/4$ to $\pi$, period $2\pi$. Key: **(D) $0.476V_m$** (this is the RMS). Hint: average $= V_m(1+\cos45^\circ)/2\pi \approx 0.272V_m$. [slide 36] [slide 45]

*Conceptual*

5. RMS of a stepped waveform (40, 60, 80, 100, 80, 60, 40 V on 1-8 s). Key: **(B) 64.42 V**. Hint: rectangles are non-overlapping, so $\sum V^2\cdot1/8 = 33200/8$. (This takes the period as 8 s, with 0 V on 0-1 s; the slide shows only one cycle and does not state the period.) [slide 37] [slide 45]
6. RMS of DC 10 A + sinusoid of peak 20 A. Key: **(B) 17.3 A**. Hint: $\sqrt{10^2 + 20^2/2}$. [slide 38] [slide 45]
7. RMS of a waveform that ramps 0 to $-6$ on $0$ to $T/2$, then is $+6$ on $T/2$ to $T$. Key: **(A) $2\sqrt6$ A**. Hint: $E = 36\cdot\frac{T}{2}\cdot\frac13 + 36\cdot\frac T2 = 24T$. [slide 39] [slide 45]
8. Immersion heater: 2.3 kWh in 1 h on 230 V AC, then run from a 400 V peak-to-peak square wave at 150 Hz. Find the power. Key: **(B) 1.739 kW**. Hint: $R = 230^2/2300 = 23\ \Omega$; square-wave RMS $= 200$ V; $P = 200^2/23$. The frequency is irrelevant for a resistor. [slide 40] [slide 45]
9. RMS of $3 + \sin t + \sin3t + \cos t$. Key: **(A) $\sqrt{21/2}$ V**. Hint: $\sin t$ and $\cos t$ are the same frequency but $90^\circ$ apart, so they are orthogonal. $P = 9 + \frac12+\frac12+\frac12$. [slide 41] [slide 45]
10. RMS of $3 + \sin(10t+30^\circ) - 5\cos(10t+45^\circ) + \sin(20t+60^\circ)$. Key: **(B) 4.9**. Hint: the two 10 rad/s terms are **not** $90^\circ$ apart, so they are not orthogonal. Combine them as phasors first: $|1\angle30^\circ - 5\angle135^\circ|^2 \approx 28.6$. Then $P \approx 9 + 14.3 + 0.5$. [slide 42] [slide 45]

*Brain teaser*

11. Ramp from 0 to 2 on 0-2 s, then a negative constant on 2-4 s, period 4 s, average zero. Find the RMS. Key: **1.11**. Hint: zero average forces the negative level to $-1$. My own calculation gives $\sqrt{(8/3+2)/4} \approx 1.08$, which slightly differs from the key (see Section 15). [slide 43] [slide 45]

![Slide 43: brain-teaser Q11, ramp 0→2 on 0-2 s then a negative level on 2-4 s, period 4 s, zero average](slides/p43.jpg)
12. $V(t)$ is a full-wave rectified sine of peak 20 V, period 1 s, in series with 4 Ω and a 10 V source. Find the power absorbed by the 4 Ω and by the 10 V source. Key: **11.34 W** (for the 4 Ω). Hint: $i = (v-10)/4$, so $P_{4\Omega} = \frac14\left[V_{rms}^2 - 20V_{avg} + 100\right]$ with $V_{rms}^2 = 200$ and $V_{avg} = 40/\pi$. My working for the 10 V source gives $10\cdot I_{avg} = 10(40/\pi - 10)/4 \approx 6.83$ W; the key does not list this value. [slide 44] [slide 45]

![Slide 44: brain-teaser Q12, full-wave rectified V(t) driving 4 Ω in series with a 10 V source](slides/p44.jpg)

**Next lecture:** Unit 1 of Networks ends here. "Kal ke pahle session mein theorem start karenge, doosre mein assignment discuss karoonga", meaning network theorems in the first session tomorrow and discussion of this assignment (up to Lecture 12) in the second. [P2 35:22] [P2 35:57] [P2 37:05]

## 15. Unclear or possibly mistranscribed parts

- **[P1 05:29]** "ek hi jagah bhi ho sakta hai ... yahaan par omega thik hai addition mein kuchh nahin tha, yahaan addition mein aa gaya". Best guess: the amplitude may change (or stay the same), the phase may change ($+\phi$ appears at the output where the input had none), but $\omega$ stays the same.
- **[P1 05:56] / [P2 00:00]** Part 1 ends mid-sentence ("Aapko sinusoidal mila vah bhi") and Part 2 resumes with "Function of a LTI system". Best guess: "...vah bhi same frequency ka. That is why sinusoids are the eigenfunction of an LTI system."
- **[P2 02:36]** "1 1 by t 0 to t yaani IRMS" is garbled. It is the step $I_{rms}^2 = \frac1T\int_0^T i^2dt$ (resolved from slide 6).
- **[P2 06:22]** "Arvind bhai jaldi morning ho gai" is an aside to a student (possibly "Good morning" or a remark that the student joined early/late). It is not academic.
- **[P2 16:25]** "Pahli baat DCE period, graph ka area le lo a period mein" is garbled. Best guess: "pahli baat dekho, ek period..." (take the area over one period ÷ period), or a reference to "DC equivalent".
- **[P2 24:08] → [P2 26:37]** There is a gap of about 2.5 minutes with no transcript, during the start of orthogonality. The vector dot-product analogy and the "useful in determining RMS value" point are on slide 28. Anything else said there is lost.
- **[P2 34:03]** "16 mein time period kahaan liya mainne?" refers to Question 16 (why $T$ was left symbolic).
- **[P2 35:44]** "Mein thoda level badhega" (start cut off). Best guess: "Theorem mein thoda level badhega", which fits the sequence theorems → transients → AC.
- **Slide 32 answer key, Q11:** it lists $2V_m/\pi$, but slide 23 (handwritten "already discussed $V_m/\pi$") and the teacher [P2 21:02] give $V_m/\pi$ for the half-wave rectified sine. The key's entry looks like a copy of Q10. **Correct value: $V_m/\pi$.**
- **Q16 (slide 30):** the computed RMS $\sqrt{10} = 3.162$ does not match any option exactly. Option B (3.424) is ticked as "closest". The options may have been designed for a slightly different expression.
- **Assignment Q11 (slide 43/45):** the key says 1.11. My reading of the graph (ramp 0→2 over 2 s, then $-1$ for 2 s, period 4 s) gives ≈1.08. Re-check when it is discussed in class.
- **[P2 36:50]** The low-delay setting discussion begins without the student's request being transcribed. Presumably a student complained about stream delay.

## 16. Class admin and logistics

- **Asking doubts:** type the complete message at once rather than in fragments, because audio lag means the reply comes late. Or raise a hand and mention it in chat so the teacher can take you on audio. [P2 36:16]
- **Streaming setting:** a "low delay" setting exists, but it uses much more internet. When it was used last year, students on mobile data complained their data ran out ("har ek ke paas broadband nahin hota"), so it is not used by default. [P2 36:50]
- **Schedule:** the next class is tomorrow. First session: start network theorems. Second session: discuss the assignment up to Lecture 12. [P2 35:57] [P2 37:05]
- Sign-off: "Chalo phir abhi aap logon se vida lete hain, ab ham kal milenge, kal naya topic start karenge." [P2 37:05]

## Audit log
- I checked the transcript (P1 00:14 to 05:56, P2 00:00 to 37:05, skipping `(replay)` lines) against the draft. Every passage's substance was already in the notes. No concepts, examples, doubts, tips or admin items were missing, and none were misplaced.
- I re-checked the worked answers against the slides: Q1-Q17 (slides 9-31, key on slide 32) and the assignment hints (slides 33-45). All the formulas and numbers are correct. That includes Assignment Q4 RMS 0.476Vm, Q7 2√6, Q10 ≈4.9, and Q12 11.34 W / 6.83 W. The existing flags stay as they are: the slide 32 Q11 key, Q16's "closest" option, and the brain-teaser Q11 key of 1.11 against a computed ≈1.08.
- Added to 2.11: orthogonality is "useful in determining rms value", plus the slide statement that for x = x₁ + x₂, E and P add. [slide 28]
- Added to Section 9: the teacher's "\*\*SN" (short-note) star marks on slides 6, 8, 19, 28 and 29.
- Added to Q2: Karan's correct chat answer for the full-wave RMS. [P2 09:24]
- Added to Assignment Q5: the assumption that the period is 8 s, with 0 V on 0-1 s. [slide 37]
- Embedded 2 more diagram slides: slides/p11.jpg (Q2, full-wave rectified RMS) and slides/p43.jpg (brain-teaser Q11 waveform). All the existing image lines were kept.
