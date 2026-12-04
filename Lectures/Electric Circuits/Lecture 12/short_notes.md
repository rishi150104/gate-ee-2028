# Electric Circuits - Lecture 12 : Average and RMS Values (with Orthogonality of Signals) - Short notes

## Key concepts
- Average and RMS are defined for **periodic waveforms** (any waveform, not just networks). DC needs neither; AC is described by its peak, average or RMS value. [P1 00:14] [P1 01:14] [slide 2]
- **Fundamental period** = the *minimum* time after which a waveform repeats ($2T, 3T, \dots$ are also periods). [P1 02:47] [slide 3]
- Sinusoids are used in AC: their derivatives and integrals are sinusoids, they model physical systems, Fourier's idea (any periodic function = sum of harmonically related sinusoids), they are easy to generate, and they are **eigenfunctions of LTI systems** (same $\omega$ out, amplitude and phase may change). [P1 03:26] [P1 04:49] [slide 4]
- **RMS** = root of the mean of the square = the **DC equivalent in terms of power / heat**: $P_{ac} = I_{rms}^2R$. [P2 02:52] [slide 6]
- **Average** = area over one period ÷ period = the **DC equivalent in terms of charge**. [P2 15:52] [slide 18] [slide 19]
- **Signal energy** = energy dissipated in a **1 Ω** resistor; **signal power** = energy per period = mean square value (MSV); RMS $= \sqrt{P}$. This is the waveform's power, not the circuit's. [P2 04:51] [P2 05:27] [slide 8]
- **Shifting** a waveform changes neither its RMS nor its average. [P2 11:00] [slide 13]
- **Orthogonal signals** have zero inner product $\int_{\langle T\rangle}x_1x_2\,dt = 0$. For them, energies and powers add. [P2 26:50] [P2 27:33] [slide 28]
- **Non-overlapping pieces** are always orthogonal (their product is zero at every instant). [P2 28:05] [slide 29]
- **Harmonically related sinusoids**, $m\ne n$: always orthogonal, whatever the phase. Same frequency ($m=n$): orthogonal only if $\Delta\phi = (2k+1)\pi/2$. [P2 29:23] [P2 29:51] [slide 29]
- Period of a sum of periodic signals = **LCM** of the individual periods. [P2 34:03]

## Formula sheet
- RMS: $I_{rms} = \left[\frac1T\int_0^T i^2(t)\,dt\right]^{1/2}$, from $I_{rms}^2RT = \int_0^T i^2R\,dt$. Needs a periodic waveform, $T$ = period. [P2 02:52] [slide 6]
- Average: $I_{avg} = \frac1T\int_0^T i\,dt = \dfrac{\text{area over 1 period}}{\text{period}}$, from $Q = I_{avg}T$. Area is **signed**. [P2 15:30] [slide 18]
- **4-step RMS method:** (1) take one period; (2) energy $E$ in it; (3) $P = E/T$ (MSV); (4) $\text{rms} = \sqrt P$. [P2 04:21] [slide 8]
- Standard energies (height $A$, piece duration $T$): rectangle $A^2T$; sawtooth/triangle $A^2T/3$; one sine lobe $A^2T/2$. [P2 04:36] [slide 8]
- Areas: one sine lobe $= 2V_m$ (**x-axis in angle, $\theta$ or $\omega t$**); triangle $\frac12bh$; rectangle $h\times w$. [P2 17:27] [P2 34:30] [slide 19]
- $\sin^2\omega t = \frac{1-\cos2\omega t}{2}$ (conventional sine RMS integral). [P2 06:55] [slide 9]
- Orthogonal components: $E_x = E_{x1}+E_{x2}$, $P_x = P_{x1}+P_{x2}$, $\text{rms} = \sqrt{\text{rms}_1^2+\text{rms}_2^2}$. [P2 27:49] [slide 28]
- Fourier series $x = X_0 + \sum X_k\sin(k\omega t+\phi_k)$: $P = X_0^2 + \frac{X_1^2}{2}+\frac{X_2^2}{2}+\dots$, $\text{rms} = \left[X_0^2 + \tfrac12(X_1^2+X_2^2+\dots)\right]^{1/2}$. [P2 30:31] [slide 29]
- $T_{overall} = \text{LCM}(T_1, T_2,\dots)$; in RMS sums $T$ cancels. [P2 34:03]

![Slide 8: 4-step RMS method and standard waveform energies (rectangle A²T, sawtooth and triangle A²T/3, sine lobe A²T/2)](slides/p08.jpg)

**Standard results** [slides 9-27] [slide 32]

| Waveform | Period | Average | RMS |
|---|---|---|---|
| Sine $V_m\sin\omega t$ | $2\pi$ | $0$ | $V_m/\sqrt2$ |
| Full-wave rectified sine | $\pi$ | $2V_m/\pi$ | $V_m/\sqrt2$ |
| Half-wave rectified sine | $2\pi$ | $V_m/\pi$ | $V_m/2$ |
| Shifted sine | $2\pi$ | $0$ | $V_m/\sqrt2$ |
| Bipolar square $\pm V_m$ | $T$ | $0$ | $V_m$ (= peak) |
| Unipolar pulse, 50% duty | $T$ | $V_m/2$ | $V_m/\sqrt2$ |
| Sawtooth / triangle, peak $V_m$ | $T$ | $V_m/2$ | $V_m/\sqrt3$ |

![Slide 19: area of one sine lobe = 2Vm (shaded); example ramp + negative rectangle with average -Vm/4](slides/p19.jpg)

## Traps to remember
- **Find the period correctly first**: full-wave rectified = $\pi$, half-wave rectified = $2\pi$. [P2 08:30] [P2 20:30]
- **Zero parts still count in the period**: half-wave rectified energy comes only from $0$ to $\pi$, but divide by $2\pi$. [P2 10:46]
- **Area below the axis is negative** for the average, but squared (positive) for RMS. So a sine or bipolar square has average 0 and non-zero RMS. [P2 19:49] [P2 21:21]
- Sine-lobe area $2V_m$ is valid **only when the x-axis is an angle**. [P2 34:45] [slide 19]
- **Never add RMS values directly**: add powers (RMS²), then take the root. [P2 27:57]
- **Same-frequency sinusoids are not automatically orthogonal**; they need $\Delta\phi = (2k+1)\pi/2$. Otherwise combine them first. [P2 33:24] [slide 29]
- Splitting works only for **non-overlapping** pieces. The inner-product integral must cover exactly one period (it can start anywhere). [P2 28:18] [P2 27:21]
- "Energy/power" in the RMS steps is **signal** energy/power (1 Ω), not circuit power. [P2 05:50]
- Slide 32 key lists Q11 (half-wave average) as $2V_m/\pi$; the correct value is $V_m/\pi$. [P2 21:02] [slide 23]

## Exam pointers
- Know **both** the basic integral formula and the shortcut for any graph. [P2 33:39]
- Composite graph → split into non-overlapping triangles, rectangles and sine lobes → add energies → $\div T$ → $\sqrt{\ }$. [P2 28:50] [slide 31]
- Sum of sinusoids / DC + harmonics → check orthogonality, then $\sqrt{X_0^2 + \sum X_k^2/2}$. Phases don't matter for different harmonic frequencies. [P2 30:31] [slide 30]
- GATE PYQ (1-2 years ago): a sine through a **clipper**; find the ratio of the clipped waveform's RMS to $V_m/\sqrt2$. [P2 33:52]
- MCQs may have close options: choose the closest (Q16). [P2 31:34]
- Teacher's "**SN**" must-revise slides: 6, 8, 19, 28, 29. [slide 6] [slide 8] [slide 19] [slide 28] [slide 29]

![Slide 29: non-overlapping pieces are orthogonal; conditions for sinusoids (m≠n any Δφ; m=n needs Δφ=(2k+1)π/2); Fourier series energy, power and RMS](slides/p29.jpg)

## Quick self-test
1. RMS and average of a half-wave rectified sine of peak $V_m$? [slide 12] [slide 20]
   **Answer:** Energy $V_m^2\pi/2$ over period $2\pi$ gives $P = V_m^2/4$, so RMS $= V_m/2$. Area $2V_m/2\pi$ gives average $= V_m/\pi$.
2. RMS of $x(t) = 2\sin(3\pi t+30^\circ) - 4\sin(7\pi t+40^\circ)$? [slide 30] [P2 30:46]
   **Answer:** Different harmonic frequencies, so orthogonal: $P = 4/2 + 16/2 = 10$, RMS $= \sqrt{10} = 3.162$ (option B, 3.424, ticked as closest).
3. Ramp 0→10 V on 0-5 s, then $-5$ V on 5-10 s (period 10 s). RMS? [slide 31] [P2 31:34]
   **Answer:** $E = 10^2\cdot5/3 + 25\cdot5 = 875/3$; $P = 87.5/3 \approx 29.17$; RMS $\approx 5.40$ (A).
4. Average of a ramp 0→$V_m$ on $0$-$\pi$, then $-V_m$ on $\pi$-$2\pi$? [slide 19] [P2 17:45]
   **Answer:** $\left(\frac12V_m\pi - V_m\pi\right)/2\pi = -V_m/4$.
5. Are $\sin\omega t$ and $\cos\omega t$ orthogonal? Are $\sin\omega t$ and $\sin(3\omega t + 40^\circ)$? [slide 29] [P2 29:51]
   **Answer:** Yes: same frequency with $\Delta\phi = 90^\circ$ (odd multiple of $\pi/2$). Yes: different harmonically related frequencies are always orthogonal, whatever the phase.

![Slide 31: waveform split into non-overlapping x1 (ramp 0-5) and x2 (-5 on 5-10); E = 875/3, rms = 5.4](slides/p31.jpg)
