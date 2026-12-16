# Engineering Mathematics - Lecture 7 : Concept of Differentiability - Short notes

## Key concepts
- The derivative $f'(x)=\frac{dy}{dx}$ is the instantaneous rate of change of $y$ with respect to $x$. It exists only where its limit exists. [slide 2]
- $f$ is differentiable at $c$ only if LHD and RHD are **both finite and equal**. [slide 3]
- Algebraically, the derivative starts as the slope of a secant, $\tan\theta$. Geometrically, it is the slope of the tangent, with $\theta$ measured from the horizontal towards the right. [slides 4, 5]
- The tangent is the limit of the secant as $h\to0$. The left secant gives the LHD and the right secant gives the RHD. One tangent exists only if the two agree. [slides 6, 7]

![Slide 6: left/right secants at a−h, a, a+h tend to the LHD/RHD; circle shows chord, secant and tangent](slides/p06.jpg)

- Differentiable ⊂ continuous ⊂ limit exists. Continuity is **necessary but not sufficient** for differentiability. [slides 8, 9, 18]

![Slide 8: nested circles: differentiable ⊂ continuous ⊂ limit exists](slides/p08.jpg)

- On an open interval $(a,b)$, $f$ must be differentiable at every point. On a closed interval $[a,b]$, $f$ must also have $Rf'(a)$ and $Lf'(b)$. [slides 9, 22]
- Non-differentiable points on a graph are **corners, cusps, vertical tangents and jumps**. [slides 23–26]

![Slide 23: corner: lines of slope m2 = −1 and m1 = 1 meet at x = 0; the slope suddenly changes, so it is not differentiable](slides/p23.jpg)

- Polynomials, sinusoids and exponentials are differentiable on all of $\mathbb{R}$. [slide 27]
- $[x]$ and $\{x\}$ jump at every integer, so they are non-differentiable there. Everywhere else they are differentiable, with slope 0 for $[x]$ and slope 1 for $\{x\}$. [slides 10–13]
- $|x|$, $x\sin(1/x)$ and $x\tan^{-1}(1/x)$ are continuous at 0 but **not** differentiable there. [slides 14, 19, 20, 28]
- For a piecewise function, check only the joint $x=b$. You need $g(b)=h(b)$ (continuity) **and** $g'(b)=h'(b)$ (LHD = RHD). [slide 34]
- For modulus functions, corners can occur only at the critical points, where the expression inside the modulus is 0. [slide 29]
- $f(|x|)$ mirrors the $x\ge0$ part, which can create a peak at 0. $|f(x)|$ flips the negative parts, which creates corners at the zero-crossings. A max/min switches curve at the intersections, which creates corners. [slides 32, 38]

## Formula sheet
- $f'(x)=\lim_{h\to0}\frac{f(x+h)-f(x)}{h}$. Valid wherever the limit exists. [slide 2]
- $Lf'(c)=\lim_{h\to0^-}\frac{f(c+h)-f(c)}{h}$ and $Rf'(c)=\lim_{h\to0^+}\frac{f(c+h)-f(c)}{h}$. [slide 3]
- With $h>0$ very small: LHD $=\lim_{h\to0}\frac{f(a)-f(a-h)}{h}=\ell$ and RHD $=\lim_{h\to0}\frac{f(a+h)-f(a)}{h}=m$. If $\ell=m$ and both are finite, $f$ is differentiable at $a$. [slide 7]
- When $f'$ is known: $f(a^-)=f(a^+)=f(a)$ and $f'(a^-)=f'(a^+)$ (finite) ⇒ differentiable. [slide 8]
- Secant slope: $\frac{f(x_2)-f(x_1)}{x_2-x_1}=\tan\theta$. Tangent slope: $\tan\theta=f'(x)$. [slides 4, 5]
- Continuity: $\lim_{x\to c^-}f=\lim_{x\to c^+}f=f(c)$, with all three finite. [slide 21]
- Piecewise joint $b$: $g(b)=h(b)$ and $g'(b)=h'(b)$, where $g'(b)$ is the LHD and $h'(b)$ the RHD. [slide 34]
- A vertical line has slope → ∞ and a horizontal line has slope → 0. $\tan90°=\infty$, so a vertical tangent means non-differentiable. [slides 24, 25]
- $\sin(1/x)=0$ at $x=\frac{1}{m\pi}$, where $m$ is an integer. [slide 14]
- At an integer $I$: $[x]\to I-1$ from the left and $I$ from the right. $\{x\}\to1$ from the left and $0$ from the right. [slides 10, 12]
- $\frac{d}{dx}|x|=+1$ for $x>0$ and $-1$ for $x<0$. It is undefined at 0. [slide 20]
- $|x-1|+|x+1|=-2x$ for $x<-1$, $2$ for $-1<x<1$, and $2x$ for $x>1$. [slide 29]
- $\tan^{-1}(\pm\infty)=\pm\pi/2$. [slide 28]
- Derivatives used in the examples: $\frac{d}{dx}\sqrt{x+1}=\frac{1}{2\sqrt{x+1}}$, $\frac{d}{dx}(-\cos x)=\sin x$, $\frac{d}{dx}\ln x=\frac1x$, $\frac{d}{dx}3^x=3^x\ln3$ (added). [slides 33, 35, 36]
- $\lim_{x\to a}\frac{x^2f(a)-a^2f(x)}{x-a}=2af(a)-a^2f'(a)$ (by L'Hôpital, $f$ differentiable at $a$). [slide 30]

## Traps to remember
- Continuity alone is not enough. Examples 3, 4, 6, 7, 8 and 11 are continuous but not differentiable. [slides 9, 14, 16, 19, 28, 29, 33]
- If $f$ is discontinuous at a point, stop: it cannot be differentiable there. [slides 10, 12, 26]
- For a piecewise function, check **both** $g(b)=h(b)$ and $g'(b)=h'(b)$. Matching slopes alone is not enough. [slides 34, 35]
- LHD and RHD must be **finite**. A cusp or vertical tangent ($\infty=\infty$) is still non-differentiable. [slides 3, 24, 25]
- $\lim h\sin(1/h)=0$ (bounded × 0), but $\lim\sin(1/h)$ does not exist. [slide 14]
- Watch the signs: $\tan^{-1}(1/h)\to+\pi/2$ but $\tan^{-1}(-1/h)\to-\pi/2$. [slide 28]
- Substitute boundary points with the right sign. The slide's Example 13 uses $+\pi/2$; the correct value is $f(-\pi/2)=0$, so $f$ is actually continuous **and** differentiable there. Also check which piece a point is in: $-3/2>-\pi/2\approx-1.571$. [slide 36]
- $f(|x|)$ can create a new corner at $x=0$. $|f(x)|$ also inherits every jump of $f$. [slide 32]
- For max/min functions, check every intersection, and also the point where the definition switches (here $x=0$). [slide 38]

## Exam pointers
- Slides marked "✱✱ SN" are high priority: condition for differentiability, both methods, open/closed interval conditions, graph cases, summary, and the piecewise rule. [slides 3, 7–9, 23–27, 34]
- **Is $f$ differentiable at $a$?** First check continuity, then compare $f'$ on each side. [slides 16, 17, 33]
- **Count the non-differentiable points** (MCQ/NAT): sketch the graph and count jumps, corners, zero-crossings of $|\cdot|$ and max/min intersections. [slides 37, 46, 57–59]
- **Find the constants:** write one equation from continuity and one from LHD = RHD. [slide 35]
- **Statement MCQs:** test each point separately and recheck the arithmetic. [slide 36]
- Other question types: "once/twice/thrice differentiable" (e.g. $|x|^3$ is twice but not thrice differentiable); limits using $f'(a)$; and MVT bounds $|f(x)-f(a)|\le k|x-a|$ when $|f'|\le k$ (added). [slides 30, 50, 52, 53]

![Slide 38: h(x) in red: max of |x|+1 and x²+1 for x ≤ 0, min for x > 0; corners at −1, 0, 1](slides/p38.jpg)

## Quick self-test
1. $f=1+x$ for $x<2$ and $5-x$ for $x\ge2$. Is $f$ differentiable at 2? [slide 16]
   **Answer:** No. It is continuous ($f=3$), but LHD $=1$ and RHD $=-1$.
2. Find $k, m$ so that $f=k\sqrt{x+1}$ (on $0<x\le3$) and $mx+2$ (on $3<x<5$) is differentiable at 3. [slide 35]
   **Answer:** Derivatives: $k/4=m$. Continuity: $2k=3m+2$. So $m=0.4$ and $k=1.6$.
3. Is $x\tan^{-1}(1/x)$ (with $f(0)=0$) differentiable at 0? [slide 28]
   **Answer:** No. It is continuous, but RHD $=\pi/2$ and LHD $=-\pi/2$.
4. Where is $|x-1|+|x+1|$ non-differentiable? [slide 29]
   **Answer:** At $x=\pm1$. It is continuous everywhere.
5. $h=\max\{|x|+1,\,x^2+1\}$ for $x\le0$ and $\min\{|x|+1,\,x^2+1\}$ for $x>0$. At how many points is $h$ non-differentiable? [slides 37, 38]
   **Answer:** 3 points, at $x=-1, 0, 1$.
