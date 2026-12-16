# Engineering Mathematics - Lecture 8 : Differentiability with modulus functions, and techniques of differentiation - Short notes

## Key concepts
- **Modulus first:** factor the expression inside $|\cdot|$, draw its sign graph, write $f$ piecewise ($|g|=-g$ where $g<0$), then test only the roots with LHL/RHL and LHD/RHD [slides 2-3, 7]
- **Not continuous ⇒ not differentiable.** $\frac{\sin|g|}{g}\to\pm1$ near a sign-changing root of $g$, so it jumps there [slides 3-4]

![Slide 3: sign graph of x²-5x+6 (negative between 2 and 3) and the LHL at x = 2](slides/p03.png)

- **Continuity is not enough:** in Example 15, $a=0$ gives continuity, but LHD = 1 ≠ RHD = 0 [slides 5-6]
- **Exponential decay beats algebraic growth:** $\frac{e^{-2/x}}{x}\to0$ as $x\to0^+$ [slide 6]

![Slide 6: f'(x) piecewise, RHD → 0 (exponential decay beats algebraic), LHD = 1, so not differentiable](slides/p06.png)

- **$\cos|x|=\cos x$:** the modulus has no effect, so it is differentiable everywhere [slide 7]
- **A factor can repair a corner:** in $(x^2-1)|x^2-3x+2|$, the corner at $x=1$ disappears because $x^2-1=0$ there, but the one at $x=2$ survives. (added) In general, $h(x)|g(x)|$ at a simple root $c$ of $g$ is differentiable exactly when $h(c)=0$ [slides 7-8]

![Slide 8: LHD = RHD = -sin 1 at x = 1 (differentiable); LHD = -3 - sin 2 and RHD = 3 - sin 2 at x = 2 (not differentiable)](slides/p08.png)

- **Chain rule:** differentiate from the outermost layer inwards and multiply [slides 14-17]
- **Logarithmic differentiation:** use it for $[f(x)]^{g(x)}$ (a function in the exponent) [slide 18]
- **Parametric / function w.r.t. function:** divide the two derivatives with respect to the common variable [slides 21, 25]
- **Substitution:** a trig substitution turns inverse-trig expressions into something linear in $t$ [slide 23]
- **Implicit:** differentiate both sides, attach $\frac{dy}{dx}$ to every $y$-term, and solve; the answer contains $x$ and $y$ [slide 27]
- **Geometry:** $\frac{dy}{dx}$ = slope of the tangent; horizontal tangent means $\frac{dy}{dx}=0$ [slides 13, 29]

## Formula sheet
**Standard derivatives (SN)** [slide 9]
- $(c)'=0$; $(x^n)'=nx^{n-1}$; $(a^x)'=a^x\ln a$; $(e^x)'=e^x$
- $(\log_a x)'=\frac{1}{x\ln a}$ and $(\ln x)'=\frac1x$, for $x>0$
- $(\sin x)'=\cos x$; $(\cos x)'=-\sin x$; $(\tan x)'=\sec^2x$; $(\cot x)'=-\csc^2x$; $(\sec x)'=+\sec x\tan x$; $(\csc x)'=-\csc x\cot x$
- $(\sin^{-1}x)'=\frac{1}{\sqrt{1-x^2}}$ ($|x|<1$); $(\tan^{-1}x)'=\frac{1}{1+x^2}$; $(\sec^{-1}x)'=\frac{1}{|x|\sqrt{x^2-1}}$ ($|x|>1$). The derivatives of $\cos^{-1}$, $\cot^{-1}$ and $\csc^{-1}$ are the negatives of these.

**Algebra of derivatives** ($f,g$ derivable) [slide 10]
- $(cf)'=cf'$; $(f\pm g)'=f'\pm g'$; $(fg)'=fg'+f'g$; $\left(\frac fg\right)'=\frac{f'g-fg'}{g^2}$ ($g\ne0$)

**Techniques**
- Chain rule: $\frac{dy}{dx}=\frac{dy}{du}\cdot\frac{du}{dx}$. Generalised: $\frac{dy}{du}\cdot\frac{du}{dv}\cdot\frac{dv}{dw}\cdots\frac{dt}{dx}$ (SN) [slide 15]
- $y=[f(x)]^{g(x)}$ ($f>0$): $\frac{dy}{dx}=y\left[g'(x)\ln f(x)+\frac{g(x)}{f(x)}f'(x)\right]$, using $\frac{d}{dx}\ln y=\frac1y\frac{dy}{dx}$ [slide 18]
- Parametric: $\frac{dy}{dx}=\frac{dy/dt}{dx/dt}$, for $\frac{dx}{dt}\ne0$ (SN) [slide 21]
- $y=f(x)$ with respect to $z=g(x)$: $\frac{dy}{dz}=\frac{dy/dx}{dz/dx}$, for $\frac{dz}{dx}\ne0$ [slide 25]

**Substitutions (SN)** [slide 23]
- $a^2-x^2$: $x=a\sin t$ (or $a\cos t$) gives $a^2\cos^2t$
- $a^2+x^2$: $x=a\tan t$ (or $a\cot t$) gives $a^2\sec^2t$
- $x^2-a^2$: $x=a\sec t$ (or $a\csc t$) gives $a^2\tan^2t$
- $\sqrt{\frac{a\mp x}{a\pm x}}$: $x=a\cos t$; $a\cos x\pm b\sin x$: $a=r\cos\theta,\ b=r\sin\theta$ (added: $=r\cos(x\mp\theta)$, $r=\sqrt{a^2+b^2}$)
- $\sin^{-1}(-x)=-\sin^{-1}x$; $\cos^{-1}(-x)=\pi-\cos^{-1}x$ [slide 24]

**Tangent / normal and limits**
- $m_{\text{normal}}=-\frac{1}{m_{\text{tangent}}}$ ($m_{\text{tangent}}\ne0$); line: $y-y_1=m(x-x_1)$ [slide 29]
- $\lim_{\theta\to0}\frac{\sin\theta}{\theta}=1$ [slides 3-4]

## Traps to remember
- Continuity at a point does not give differentiability: Example 15's answer is "None of these", not $a=0$ [slides 5-6]
- Do not assume every root of the modulus argument is a corner. Compute LHD and RHD (x = 1 in Example 16 is differentiable) [slide 8]
- $\cos|x|$ is not a corner [slide 7]
- Where $g<0$, $|g|=-g$. A wrong shaded region flips the signs of the limits [slides 3-4]
- $(\sec x)'=+\sec x\tan x$; $(\sec^{-1}x)'$ needs $|x|$ [slide 9]
- Quotient rule: $f'g-fg'$, with the numerator's derivative first [slide 10]
- Generalised chain rule: $\frac{du}{dv}$, not $\frac{du}{dx}$ [slide 15]
- Do not forget the inner factor: $\frac{d}{dx}\frac{1}{f(ax+b)}=-\frac{a\,f'(ax+b)}{f^2(ax+b)}$ [slide 17]
- $\cos^{-1}(-\theta)=\pi-\cos^{-1}\theta$, not $-\cos^{-1}\theta$ [slide 24]
- Implicit: every $y$-term gets $\frac{dy}{dx}$, and $xy$ needs the product rule [slides 27-29]
- (added) After a substitution, check the principal range: Example 9's $-\frac{2}{1+x^2}$ holds for $x>0$, and the sign flips for $x<0$ [slide 24]

## Exam pointers
- MCQs on differentiability with modulus and exponential functions (practice question, Examples 15-16): open the modulus, check continuity, then compare LHD and RHD only at the roots. Eliminate options that are not roots (−1 and 0 in Example 16) [slides 2-8]
- The SN slides are must-revise material: the derivative table, the chain rule, parametric form and substitution [slides 9, 15, 21, 23]
- Simplify before differentiating: $e^{2\log x}=x^2$ (Example 10) [slide 26]; $x=\tan t$ makes $\cos^{-1}\frac{x^2-1}{x^2+1}=\pi-2t$ (Example 9) [slide 24]; $\sin^{-1}u+\cos^{-1}u=\frac\pi2$ gives $\frac{dy}{dx}=-1$ at once (Example 13) [slide 30]
- Functional-equation MCQ: put $y=0$, differentiate, and show $f'$ is constant $=f'(0)$ [slide 31]

![Slide 31: Example 14, the functional equation giving f'(x/2) = f'(x), so f' is constant = -1](slides/p31.jpg)

- Tangent and normal at a point on an implicit curve: check the point, find the implicit slope, then use $y-y_1=m(x-x_1)$ (Example 12) [slide 29]
- Graph question: the derivative of a symmetric (even) bell curve is odd (Q17) [slide 49]

## Quick self-test
1. Where is $\frac{\sin|x^2-5x+6|}{x^2-5x+6}$ (with value 1 at x = 2 and x = 3) differentiable? [slides 2-4]
   **Answer:** $(-\infty,\infty)\sim\{2,3\}$. The limits jump between $+1$ and $-1$ at both roots, so $f$ is discontinuous there.
2. Where is $f(x)=(x^2-1)|x^2-3x+2|+\cos|x|$ not differentiable? [slides 7-8]
   **Answer:** only at $x=2$ (LHD $=-3-\sin2$, RHD $=3-\sin2$). At $x=1$, LHD = RHD $=-\sin1$.
3. Find $\frac{dy}{dx}$ for $y=(\sin x)^{\tan x}$. [slide 19]
   **Answer:** $(\sin x)^{\tan x}(\sec^2x\ln\sin x+1)$.
4. If $x=a(\cos t+t\sin t)$ and $y=a(\sin t-t\cos t)$, find $\frac{dy}{dx}$. [slide 22]
   **Answer:** $\frac{at\sin t}{at\cos t}=\tan t$.
5. If $f\left(\frac{x+y}{2}\right)=\frac{f(x)+f(y)}{2}$, $f(0)=1$ and $f'(0)=-1$, find $f'(2)$. [slide 31]
   **Answer:** $-1$. Putting $y=0$ and differentiating gives $f'(x/2)=f'(x)$, so $f'$ is constant.
