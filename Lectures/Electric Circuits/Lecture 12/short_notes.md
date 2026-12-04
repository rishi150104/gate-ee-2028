# Electric Circuits - Lecture 12 : Average and RMS Values (with Orthogonality of Signals) - Short notes

## Key concepts
- Average and RMS are defined only for **periodic** waveforms; they are a mathematical concept used in Networks, Signals, Analog and Power Electronics. [P1 00:14] [slide 1]
- DC needs only one value; for a time-varying quantity quote the **peak**, **average** or **RMS** value. [P1 00:59] [slide 2]
- **Fundamental period** = the minimum time after which the waveform repeats (clock hour hand: 12 h, not 24 h). [P1 02:33] [slide 3]
- Sinusoids are used in AC analysis: easy maths (derivative/integral stay sinusoidal), natural phenomena, Fourier, easy to generate, and **eigenfunctions of LTI systems** (same $\omega$ out; only amplitude and phase change). [P1 03:26] - [P2 00:39] [slide 4]
- **RMS** = root of mean of square = the DC value giving the **same power (heat)** in a resistor. [P2 03:18] [slides 6, 7]
- **Average** = area over one period / period = the DC value giving the **same charge**. [P2 15:52] [slides 18, 19]
- "Energy" and "power" in the RMS method are **signal** energy/power (waveform across 1 Ω); signal power = mean square value (MSV). [P2 04:51] [P2 05:27] [slide 8]
- **Shifting** a waveform changes neither RMS nor average. [P2 11:00] [slide 13]
- **Orthogonal signals:** inner product over one period is 0; then energies, powers and RMS$^2$ add. [P2 26:50] [P2 27:33] [slide 28]
- **Non-overlapping** pieces are always orthogonal, so a complicated waveform can be split into standard shapes. [P2 28:05] [slide 29]
- Harmonically related sinusoids: different frequencies are orthogonal for any phase; the same frequency only if $\Delta\phi$ is an odd multiple of $\pi/2$. [P2 29:51] [slide 29]
- Period of a sum = LCM of the periods; in RMS problems just call it $T$ (it cancels). [P2 34:03]

## Formula sheet
- RMS: $I_{rms} = \left[\frac1T\int_0^T i^2(t)\,dt\right]^{1/2}$; AC power $P = I_{rms}^2R$ (resistive load). [slide 6] [P2 02:52]
- MSV (signal power): $P = \frac1T\int_0^T x^2(t)\,dt$; $\text{rms} = \sqrt P$. [slide 8] [P2 05:41]
- **4-step RMS:** one period → $E$ in one period → $P = E/T$ → $\text{rms} = \sqrt P$. [slide 8] [P2 04:21]
- **Standard energies** (peak $A$, duration $T$): rectangle $A^2T$; sawtooth/triangle (ramp from/to 0) $A^2T/3$; sine lobe (full half-cycle) $A^2T/2$. [slide 8] [P2 04:36]
- Average: $I_{avg} = \frac1T\int_0^T i(t)\,dt = \dfrac{\text{signed area over 1 period}}{\text{period}}$. [slide 18] [P2 15:30]
- Areas: sine lobe $= 2V_m$ (against $\theta$ or $\omega t$, width $\pi$); triangle $\frac12bh$; rectangle $h\times w$. [slide 19] [P2 17:27] [P2 34:30]
- Charge: DC $Q = It$; AC $Q = \int_0^T i\,dt$. [slide 18]
- Identity: $\sin^2\omega t = \frac{1-\cos 2\omega t}{2}$. [slide 9] [P2 06:55]

| Waveform (peak $V_m$) | RMS | Average | Source |
|---|---|---|---|
| Sine / shifted sine | $V_m/\sqrt2$ | 0 | [slides 9, 13, 21] |
| Full-wave rectified sine (period $\pi$) | $V_m/\sqrt2$ | $2V_m/\pi$ | [slides 11, 22] |
| Half-wave rectified sine (period $2\pi$) | $V_m/2$ | $V_m/\pi$ | [slides 12, 20] |
| Square wave $\pm V_m$ | $V_m$ | 0 | [slides 14, 24] |
| Unipolar 50% pulse | $V_m/\sqrt2$ | $V_m/2$ | [slides 15, 25] |
| Sawtooth / triangular | $V_m/\sqrt3$ | $V_m/2$ | [slides 16, 17, 26, 27] |

- Inner product (real signals, common period $T$): $\langle x_1,x_2\rangle = \int_{\langle T\rangle}x_1x_2\,dt$; $=0 \Rightarrow$ orthogonal (integrate over any one period). [slide 28] [P2 27:02]
- If orthogonal and $x = x_1+x_2$: $E_x = E_{x1}+E_{x2}$, $P_x = P_{x1}+P_{x2}$, $\text{rms} = \sqrt{\text{rms}_1^2+\text{rms}_2^2}$. [slide 28] [P2 27:33]
- $\omega_1 = m\omega_0,\ \omega_2 = n\omega_0$: $m\ne n \Rightarrow$ orthogonal for any $\Delta\phi$; $m=n \Rightarrow$ orthogonal iff $\Delta\phi = (2k+1)\pi/2$. [slide 29] [P2 29:51]
- Fourier series $x = X_0 + X_1\sin(\omega t+\phi_1)+X_2\sin(2\omega t+\phi_2)+\dots$: $P = X_0^2 + \frac12(X_1^2+X_2^2+\dots)$, $\text{rms} = \sqrt{X_0^2 + \frac12\sum X_n^2}$. [slide 29] [P2 30:31]

## Traps to remember
- **Find the period first:** full-wave rectified sine has period $\pi$, half-wave rectified $2\pi$. [P2 09:51] [P2 20:30]
- **Divide by the full period**, including the empty (zero) part (half-wave: $V_m/2$, not $V_m/\sqrt2$). [P2 10:06]
- **Squaring makes negative parts positive** for RMS; for average, **area is signed** (sine average = 0). [P2 07:55] [P2 17:59]
- Sine-lobe area $2V_m$ is valid only on a $\theta$ / $\omega t$ axis. [P2 17:27]
- Check phase **only for equal frequencies**; same-frequency terms not $90^\circ$ apart cannot be power-added directly. [P2 33:24]
- Split pieces must be **non-overlapping** in time to be orthogonal. [P2 28:18]
- Signal energy/power (1 Ω) is not circuit energy/power. [P2 05:50]

## Exam pointers
- Typical MCQ: a waveform or a sum of sinusoids, asking RMS, average or power. Know both the basic integral formula and the shortcut. [P2 33:39] [slides 30-44]
- For RMS: split into standard shapes → add energies → divide by period → root. For average: signed area / period, no integration. [P2 31:49] [P2 35:09]
- For sums of sinusoids: check frequencies; different → add $X_n^2/2$ ignoring phases; DC term adds $X_0^2$. [P2 33:24] [slide 29]
- GATE PYQ: sine passed through a **clipper**; ratio of RMS of the clipped wave to RMS of the sine ($V_m/\sqrt2$). [P2 33:52]
- Network weightage is highest in Transients and AC; this unit is the base for them. [P2 35:57]

## Quick self-test
1. RMS and average of a half-wave rectified sine of peak $V_m$? [slides 12, 20]
   **Answer:** RMS $= V_m/2$, average $= V_m/\pi$ (period $2\pi$; $E = V_m^2\pi/2$, area $2V_m$).
2. Average of: ramp 0 to $V_m$ over $0$-$\pi$, then $-V_m$ over $\pi$-$2\pi$? [slide 19]
   **Answer:** $\left(\frac12V_m\pi - V_m\pi\right)/2\pi = -V_m/4$.
3. RMS of $x(t) = 2\sin(3\pi t+30^\circ) - 4\sin(7\pi t+40^\circ)$? [slide 30]
   **Answer:** Different frequencies → orthogonal; $P = 4/2 + 16/2 = 10$, RMS $= \sqrt{10} \approx 3.16$ (teacher picked closest option B).
4. RMS of: ramp 0 to 10 over 0-5, then $-5$ over 5-10, period 10? [slide 31]
   **Answer:** Non-overlapping pieces; $E = 10^2\cdot5/3 + 25\cdot5 = 875/3$, $P \approx 29.17$, RMS $\approx 5.40$.
5. When are $A_1\sin(\omega t+\phi_1)$ and $A_2\sin(\omega t+\phi_2)$ orthogonal? [slide 29]
   **Answer:** Only when $\phi_1-\phi_2$ is an odd multiple of $\pi/2$ (e.g. $\sin$ and $\cos$ of the same $\omega$).
