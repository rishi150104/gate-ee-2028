# Engineering Mathematics - Lecture 8 : Differentiability with modulus functions, and techniques of differentiation

## 1. Lecture overview

This lecture has no recording: these notes come only from the teacher's 52 slide/notes pages. The agenda below follows the order of the pages, so there are no timestamps.

- Title slide: **"Concept of Differentiation"** [slide 1]
- **Part A: Differentiability of functions with modulus and exponentials.** This continues the previous lecture, which is why the examples are numbered from 15.
  - Practice question: $f(x)=\dfrac{\sin|x^2-5x+6|}{x^2-5x+6}$. Where is $f$ differentiable? [slides 2-4]
  - Example 15: $f(x)=xe^{-(1/x+1/|x|)}$. Find the value of $a$ that makes $f$ differentiable at 0. [slides 5-6]
  - Example 16: $f(x)=(x^2-1)|x^2-3x+2|+\cos|x|$. Where is it not differentiable? [slides 7-8]
- **Part B: Techniques of differentiation**
  - Derivatives of standard functions (marked "**SN" = put in short notes) [slide 9]
  - Algebra of derivatives: constant multiple, sum, difference, product rule, quotient rule [slide 10]
  - Examples 1-3: basic derivatives and horizontal tangents [slides 11-13]
  - Composite functions and the chain rule, including the generalised chain rule [slides 14-15]; Examples 4-5 [slides 16-17]
  - Logarithmic differentiation [slide 18]; Examples 6-7 [slides 19-20]
  - Parametric differentiation [slide 21]; Example 8 [slide 22]
  - Differentiation by substitution (trigonometric substitutions) [slide 23]; Example 9 [slide 24]
  - Differentiating one function with respect to another [slide 25]; Example 10 [slide 26]
  - Implicit differentiation [slide 27]; Examples 11-12 (including the tangent and normal) [slides 28-29]
  - Example 13: parametric form with inverse trig functions [slide 30]
  - Example 14: functional equation, finding $f'(2)$ [slide 31]
- **Part C: Assignment questions 1-20** (not solved on the slides) [slides 32-52]
- **Prerequisites assumed:** limits (LHL/RHL), $\lim_{\theta\to0}\frac{\sin\theta}{\theta}=1$, continuity, LHD/RHD differentiability tests, the modulus function, inverse trig identities, and trig identities such as $1+\tan^2t=\sec^2t$ and $\cos 2t=2\cos^2t-1$ [slides 2-8, 23-24]

## 2. Concepts and intuition

### 2.1 Opening up a modulus before testing continuity or differentiability
- Definition of modulus, written on the slide: $|x|=x$ for $x\ge0$ and $|x|=-x$ for $x<0$. In general, $|f(x)|=f(x)$ when $f(x)>0$ and $|f(x)|=-f(x)$ when $f(x)<0$ [slide 2]
- Method: factor the expression inside the modulus, sketch its sign graph, and write the function piecewise on each interval. Then test the "joining points" (the zeros of the expression inside the modulus) with LHL/RHL for continuity and LHD/RHD for differentiability [slides 3, 7]
- For $x^2-5x+6=(x-2)(x-3)$, the parabola opens upwards with roots 2 and 3. It is **negative on (2, 3)** (the shaded region) and positive on $(-\infty,2)\cup(3,\infty)$. So $|f(x)|=-f(x)$ on (2, 3) [slide 3]

![Slide 3: sign graph of x²-5x+6 (negative between 2 and 3) and the LHL at x = 2](slides/p03.png)

- If a function is **not continuous** at a point, it is **not differentiable** there either. In the practice question, $f$ is discontinuous at 2 and 3, so those points are removed from the set where $f$ is differentiable [slides 2, 4]

### 2.2 Exponential decay beats algebraic growth
- Handwritten note: **"exponential decay is faster than algebraic"**. As $x\to0^+$, $\frac{2e^{-2/x}}{x}\to0$, because $e^{-2/x}$ goes to 0 faster than $\frac1x$ blows up [slide 6]

### 2.3 A modulus with no effect
- $\cos x=\cos(-x)$, so in $\cos|x|$ the modulus has **no effect**: $\cos|x|=\cos x$ everywhere, and it is differentiable everywhere [slide 7]

### 2.4 A product can "repair" a corner
- In Example 16, $|x^2-3x+2|$ has corners at $x=1$ and $x=2$. At $x=1$ the factor $(x^2-1)$ in front is also zero, so the left and right derivatives come out equal and $f$ **is differentiable at x = 1**. At $x=2$ the factor $(x^2-1)=3\neq0$, so the corner survives and $f$ is **not differentiable at x = 2** [slides 7-8]
- (added) General idea: $h(x)\,|g(x)|$ at a simple root $c$ of $g$ is differentiable exactly when $h(c)=0$

### 2.5 Composite functions
- A **composite function** is formed by composing more than one function [slide 14]
  - $\sin x^2$ is a composition of $\sin x$ and $x^2$: $y=\sin u$ with $u=x^2$ [slide 14]
  - $y=\sqrt{x^2+3x+1}$ is $y=\sqrt u$ with $u=x^2+3x+1$ [slide 14]
  - $y=\sqrt{\sin(x^2+1)}$ is a composition of three functions: $\sqrt u$ with $u=\sin v$ and $v=x^2+1$ [slide 14]
- The chain rule differentiates from the outermost function inwards, multiplying the derivative of each layer [slides 15-17]

### 2.6 Logarithmic differentiation
- Use it **when a function appears as the exponent of another function**, i.e. $y=[f(x)]^{g(x)}$. Taking $\ln$ brings the exponent down, so the product rule can be used [slide 18]
- Why $\frac{d}{dx}(\ln y)=\frac1y\frac{dy}{dx}$: let $u=\ln y$, where $y$ is a function of $x$. Then $\frac{du}{dx}=\frac{du}{dy}\cdot\frac{dy}{dx}$, which is the chain rule [slide 18]

### 2.7 Parametric form
- When both $x$ and $y$ are given as functions of a third variable (the parameter $t$), the curve is in **parametric form**, e.g. $x=r\cos t$, $y=r\sin t$ (a circle). Then $\frac{dy}{dx}=\frac{dy/dt}{dx/dt}$ [slide 21] (marked **SN**)

### 2.8 Differentiating one function with respect to another
- To differentiate $y=f(x)$ with respect to $z=g(x)$, compute $\frac{dy}{dz}=\frac{dy/dx}{dz/dx}$. Handwritten note: **"same as parametric form"**, with $x$ playing the role of the parameter [slide 25]

### 2.9 Differentiation by substitution
- When an expression has the form $a^2-x^2$, $a^2+x^2$, $x^2-a^2$, $\sqrt{\frac{a\mp x}{a\pm x}}$ or $a\cos x\pm b\sin x$, a trig substitution turns it into a single trig term using Pythagorean identities. An inverse-trig function of it then simplifies to something linear in $t$ (marked **SN**) [slide 23]
  - $a^2-a^2\sin^2t=a^2\cos^2t$ [slide 23]
  - $a^2+a^2\tan^2t=a^2\sec^2t$ [slide 23]
  - $a^2\sec^2t-a^2=a^2\tan^2t$ [slide 23]

### 2.10 Implicit functions
- An **implicit function** is a relation $F(x,y)=0$ in which $x$ and $y$ cannot be separated, i.e. $y$ cannot be written explicitly in terms of $x$. Examples: $x^2+y^2-25=0$, $x^y=y^x$, $x^2y+y^2x+xy=25$ [slide 27]
- Method: differentiate both sides with respect to $x$, treating $y$ as a function of $x$ (so $\frac{d}{dx}y^2=2y\frac{dy}{dx}$), then solve for $\frac{dy}{dx}$. The answer is in terms of **both** $x$ and $y$ [slide 27]
  - For $x^2+y^2-25=0$: $2x+2y\frac{dy}{dx}-0=0\Rightarrow\frac{dy}{dx}=-\frac xy$ [slide 27]

### 2.11 Geometric meaning of the derivative: tangents and normals
- $\frac{dy}{dx}$ at a point is the **slope of the tangent** there. A **horizontal tangent** has slope 0, i.e. $\frac{dy}{dx}=0$ [slide 13]
- Slope of the normal $=-\dfrac{1}{\text{slope of tangent}}$ [slide 29]
- Equation of a line through $(x_1,y_1)$ with slope $m$: $y-y_1=m(x-x_1)$ [slide 29]

### 2.12 Functional equations
- If a functional equation, after differentiation, gives $f'(x/2)=f'(x)$ for all $x$, then the derivative is the same everywhere. Handwritten note: **"derivative doesn't contain any term of x"**, so $f'(x)=c=f'(0)$ [slide 31]

## 3. Definitions

- **Modulus function:** $|x|=\begin{cases}x,&x\ge0\\-x,&x<0\end{cases}$; and $|f(x)|=\begin{cases}f(x),&f(x)>0\\-f(x),&f(x)<0\end{cases}$ [slide 2]
- **Derivable function:** a function whose derivative exists, i.e. a differentiable function [slide 10]
- **Composite function:** a function formed by composing more than one function [slide 14]
- **Parametric form:** $x$ and $y$ are both given as functions of a parameter $t$, e.g. $x=r\cos t,\ y=r\sin t$ [slide 21]
- **Implicit function:** a function of the form $F(x,y)=0$ in which $x$ and $y$ cannot be separated, i.e. $y$ cannot be written in terms of $x$ [slide 27]
- **Horizontal tangent:** a tangent with slope 0, i.e. $\frac{dy}{dx}=0$ [slide 13]
- **Normal:** the line perpendicular to the tangent at the point of contact. Its slope is $-1/(\text{slope of tangent})$ [slide 29]
- **LHL / RHL:** left-hand and right-hand limits. **LHD / RHD:** left-hand and right-hand derivatives [slides 3-8]

## 4. Formulas

| Formula | Meaning of symbols | Conditions / when valid | Source |
|---|---|---|---|
| $\frac{d}{dx}(c)=0$ | $c$ constant | always | [slide 9] |
| $\frac{d}{dx}(x^n)=nx^{n-1}$ | $n$ real | where defined | [slide 9] |
| $\frac{d}{dx}(a^x)=a^x\log_e a$ | $a>0$ constant | — | [slide 9] |
| $\frac{d}{dx}(\log_a x)=\frac{1}{x\log_e a}$ | $a>0,\ a\ne1$ | $x>0$ | [slide 9] |
| $\frac{d}{dx}(e^x)=e^x$ | special case of $a^x$ | — | [slide 9] |
| $\frac{d}{dx}(\log_e x)=\frac{d}{dx}(\ln x)=\frac1x$ | natural log | $x>0$ | [slide 9] |
| $\frac{d}{dx}\sin x=\cos x$ | — | — | [slide 9] |
| $\frac{d}{dx}\cos x=-\sin x$ | — | — | [slide 9] |
| $\frac{d}{dx}\tan x=\sec^2x$ | — | $x\ne(2n+1)\frac\pi2$ | [slide 9] |
| $\frac{d}{dx}\cot x=-\csc^2x$ | — | $x\ne n\pi$ | [slide 9] |
| $\frac{d}{dx}\sec x=+\sec x\tan x$ | the "+" sign is a handwritten correction on the slide | — | [slide 9] |
| $\frac{d}{dx}\csc x=-\csc x\cot x$ | — | — | [slide 9] |
| $\frac{d}{dx}\sin^{-1}x=\frac{1}{\sqrt{1-x^2}}$ | ticked on the slide | $\lvert x\rvert<1$ | [slide 9] |
| $\frac{d}{dx}\cos^{-1}x=-\frac{1}{\sqrt{1-x^2}}$ | — | $\lvert x\rvert<1$ | [slide 9] |
| $\frac{d}{dx}\tan^{-1}x=\frac{1}{1+x^2}$ | ticked | all real $x$ | [slide 9] |
| $\frac{d}{dx}\cot^{-1}x=-\frac{1}{1+x^2}$ | — | all real $x$ | [slide 9] |
| $\frac{d}{dx}\sec^{-1}x=\frac{1}{\lvert x\rvert\sqrt{x^2-1}}$ | ticked | $\lvert x\rvert>1$ | [slide 9] |
| $\frac{d}{dx}\csc^{-1}x=-\frac{1}{\lvert x\rvert\sqrt{x^2-1}}$ | — | $\lvert x\rvert>1$ | [slide 9] |
| $\frac{d}{dx}\{cf(x)\}=cf'(x)$ | $c$ constant | $f$ derivable | [slide 10] |
| $\frac{d}{dx}(f\pm g)=f'\pm g'$ | — | $f,g$ derivable | [slide 10] |
| $\frac{d}{dx}(fg)=fg'+f'g$ | **product rule** | $f,g$ derivable | [slide 10] |
| $\frac{d}{dx}\left(\frac fg\right)=\frac{f'g-fg'}{g^2}$ | **quotient rule** | $g\ne0$ | [slide 10] |
| $\frac{dy}{dx}=\frac{dy}{du}\cdot\frac{du}{dx}$ | **chain rule**: $y=f(u)$, $u=g(x)$ | both differentiable | [slide 15] |
| $\frac{dy}{dx}=\frac{dy}{du}\cdot\frac{du}{dv}\cdot\frac{dv}{dw}\cdots\frac{dt}{dx}$ | **generalised chain rule**: $y\to u\to v\to\cdots\to t\to x$ | each link differentiable | [slide 15] |
| $y=[f(x)]^{g(x)}\Rightarrow\frac{dy}{dx}=y\left[g'(x)\ln f(x)+\frac{g(x)}{f(x)}f'(x)\right]$ | logarithmic differentiation | $f(x)>0$ | [slide 18] |
| $\frac{d}{dx}\ln y=\frac1y\frac{dy}{dx}$ | from $u=\ln y$ and the chain rule | $y>0$ | [slide 18] |
| $\frac{dy}{dx}=\frac{f'(t)}{g'(t)}=\frac{dy/dt}{dx/dt}$ | parametric form: $y=f(t)$, $x=g(t)$ | $g'(t)\ne0$ | [slide 21] |
| $\frac{dy}{dz}=\frac{dy/dx}{dz/dx}$ | derivative of $y=f(x)$ with respect to $z=g(x)$ | $dz/dx\ne0$ | [slide 25] |
| $a^2-x^2$: put $x=a\sin t$ or $a\cos t$ | gives $a^2\cos^2t$ (or $a^2\sin^2t$) | — | [slide 23] |
| $a^2+x^2$: put $x=a\tan t$ or $a\cot t$ | gives $a^2\sec^2t$ (or $a^2\csc^2t$) | — | [slide 23] |
| $x^2-a^2$: put $x=a\sec t$ or $a\csc t$ | gives $a^2\tan^2t$ (or $a^2\cot^2t$) | — | [slide 23] |
| $\sqrt{\frac{a-x}{a+x}}$ or $\sqrt{\frac{a+x}{a-x}}$: put $x=a\cos t$ | (added) gives $\tan\frac t2$ or $\cot\frac t2$ | — | [slide 23] |
| $a\cos x\pm b\sin x$: put $a=r\cos\theta,\ b=r\sin\theta$ | (added) $=r\cos(x\mp\theta)$, $r=\sqrt{a^2+b^2}$ | $r>0$ | [slide 23] |
| $\sin^{-1}(-x)=-\sin^{-1}x$ | odd function | $\lvert x\rvert\le1$ | [slide 24] |
| $\cos^{-1}(-x)=\pi-\cos^{-1}x$ | — | $\lvert x\rvert\le1$ | [slide 24] |
| $m_{\text{normal}}=-\dfrac{1}{m_{\text{tangent}}}$ | slopes of the normal and tangent | $m_{\text{tangent}}\ne0$ | [slide 29] |
| $y-y_1=m(x-x_1)$ | line through $(x_1,y_1)$ with slope $m$ | — | [slide 29] |
| $\lim_{\theta\to0}\frac{\sin\theta}{\theta}=1$ | used with $\theta=f(x)\to0$ | — | [slides 3-4] |

## 5. Derivations

### 5.1 Logarithmic differentiation formula [slide 18]
1. $y=[f(x)]^{g(x)}$
2. Take natural log: $\ln y=g(x)\ln f(x)$
3. Differentiate both sides with respect to $x$ (product rule on the right; chain rule on the left using $u=\ln y$, $\frac{du}{dx}=\frac{du}{dy}\cdot\frac{dy}{dx}$):
$$\frac1y\frac{dy}{dx}=g'(x)\ln f(x)+\frac{g(x)}{f(x)}f'(x)$$
4. Multiply by $y$:
$$\frac{dy}{dx}=y\left[g'(x)\ln f(x)+\frac{g(x)}{f(x)}f'(x)\right]$$

### 5.2 Parametric derivative [slide 21]
- If $y=f(t)$ and $x=g(t)$, then $\dfrac{dy}{dx}=\dfrac{f'(t)}{g'(t)}=\dfrac{df(t)/dt}{dg(t)/dt}=\dfrac{dy/dt}{dx/dt}$
- (added) This follows from the chain rule, $\frac{dy}{dt}=\frac{dy}{dx}\cdot\frac{dx}{dt}$

### 5.3 Substitution identities [slide 23]
- $x=a\sin t$: $a^2-x^2=a^2-a^2\sin^2t=a^2\cos^2t$
- $x=a\tan t$: $a^2+x^2=a^2+a^2\tan^2t=a^2\sec^2t$
- $x=a\sec t$: $x^2-a^2=a^2\sec^2t-a^2=a^2\tan^2t$

## 6. Worked examples and solved questions

### Practice Question: differentiability of $\frac{\sin|x^2-5x+6|}{x^2-5x+6}$ [slides 2-4]
**Question:** Let $f(x)=\begin{cases}\dfrac{\sin|x^2-5x+6|}{x^2-5x+6}, & x\ne2,3\\ 1, & x=2\text{ or }3\end{cases}$. The set of all points where $f$ is differentiable is
(a) $(-\infty,\infty)$ (b) $(-\infty,\infty)\sim\{2\}$ (c) $(-\infty,\infty)\sim\{3\}$ (d) $(-\infty,\infty)\sim\{2,3\}$ [slide 2]

![Slide 2: the practice question with modulus definitions; option (d) marked](slides/p02.jpg)

**Solution:**
1. Let $f(x)=x^2-5x+6=(x-2)(x-3)$ and $g(x)=\dfrac{\sin|f(x)|}{f(x)}$. Here the slide reuses the letter $f$ for the quadratic. $f>0$ on $(-\infty,2)\cup(3,\infty)$ and $f<0$ on $(2,3)$ [slide 3]
2. **At x = 2**, $f(x)\to0$ as $x\to2$:
   - LHL ($x\to2^-$, $f>0$): $\lim\frac{\sin f(x)}{f(x)}=1$ [slide 3]
   - RHL ($x\to2^+$, $f<0$, so $|f|=-f$): $\lim\frac{\sin(-f(x))}{f(x)}=\lim_{f\to0}-\frac{\sin f(x)}{f(x)}=-1$ [slide 4]
   - LHL ≠ RHL, so $f$ is **not continuous at x = 2** [slide 4]
3. **At x = 3:**
   - LHL ($x\to3^-$, $f<0$): $\lim\frac{\sin(-f(x))}{f(x)}=-1$ [slide 4]
   - RHL ($x\to3^+$, $f>0$): $\lim\frac{\sin f(x)}{f(x)}=1$ [slide 4]
   - LHL ≠ RHL, so $f$ is **discontinuous at x = 3** [slide 4]
4. Not continuous means not differentiable. Everywhere else the function is $\pm1$ locally (constant), so it is differentiable there (added).

**Answer: (d) $(-\infty,\infty)\sim\{2,3\}$** [slide 2]
**Key idea:** open the modulus using the sign graph, then use $\frac{\sin\theta}{\theta}\to1$. The sign flips across each root.

![Slide 4: RHL at 2 is -1; LHL at 3 is -1 and RHL at 3 is 1, so discontinuous at 2 and 3](slides/p04.png)

### Example 15: $xe^{-(1/x+1/|x|)}$ [slides 5-6]
**Question:** $f(x)=\begin{cases}xe^{-\left(\frac1x+\frac1{|x|}\right)}, & x\ne0\\ a, & x=0\end{cases}$. The value of $a$ for which $f$ is differentiable at $x=0$ is (a) 1 (b) −1 (c) 0 (d) None of these [slide 5]

**Solution:**
1. Open the modulus. Here the slide writes $|x|=x$ for $x>0$ and $|x|=-x$ for $x<0$ (strict inequalities, because $x=0$ is handled separately) [slide 5]:
   - $x>0$: $f(x)=xe^{-(1/x+1/x)}=xe^{-2/x}$
   - $x<0$: $f(x)=xe^{-(1/x-1/x)}=x$
   - $x=0$: $f(x)=a$ [slide 5]
2. Continuity: RHL $=\lim_{x\to0}xe^{-2/x}=0$ and LHL $=\lim_{x\to0}x=0$. RHL = LHL = $f(0)$ gives $a=0$. The handwritten note says "also continuous": differentiability needs continuity too, so $a$ must be 0 [slide 5]
3. Derivative: $f'(x)=e^{-2/x}+xe^{-2/x}\cdot\frac{2}{x^2}=e^{-2/x}+\frac{2e^{-2/x}}{x}$ for $x>0$, and $f'(x)=1$ for $x<0$. The slide writes a minus sign between the two terms of the $x>0$ branch, $e^{-2/x}-x\,e^{-2/x}\cdot\frac{2}{x^2}$; the correct sign is +, and see section 15 [slide 6]
4. RHD: the slide writes $\lim_{x\to0}\left(e^{-2/x}-\frac{2e^{-2/x}}{x}\right)=0-0=0$. With the corrected + sign it is $0+0=0$, so the RHD is 0 either way, because exponential decay is faster than algebraic growth [slide 6]
5. LHD = 1 [slide 6]
6. RHD ≠ LHD, so $f$ is **not differentiable at x = 0** for any value of $a$ [slide 6]

**Answer: (d) None of these** [slide 5]
**Key idea:** continuity fixes $a=0$, but the left and right slopes (1 and 0) still differ.

![Slide 5: Example 15, opening |x| to get xe^(-2/x) for x > 0 and x for x < 0; RHL = LHL = f(0) gives a = 0 ("also continuous")](slides/p05.jpg)

![Slide 6: f'(x) piecewise, RHD → 0 (exponential decay beats algebraic), LHD = 1, so not differentiable](slides/p06.png)

### Example 16: $(x^2-1)|x^2-3x+2|+\cos|x|$ [slides 7-8]
**Question:** The function $f(x)=(x^2-1)|x^2-3x+2|+\cos(|x|)$ is not differentiable at (a) −1 (b) 0 (c) 1 (d) 2 [slide 7]

**Solution:**
1. $\cos|x|=\cos x$ (no effect of the modulus, since $\cos x=\cos(-x)$) [slide 7]
2. $g(x)=x^2-3x+2=(x-1)(x-2)$ is negative on (1, 2) [slide 7]
3. Piecewise, first written unexpanded on the slide as $(x^2-1)(x^2-3x+2)+\cos x$ for $x<1$, $-(x^2-1)(x^2-3x+2)+\cos x$ for $1<x<2$, and $(x^2-1)(x^2-3x+2)+\cos x$ for $x>2$. Then it is expanded [slide 7]:
$$f(x)=\begin{cases}(x^4-3x^3+x^2+3x-2)+\cos x, & x<1\\ -(x^4-3x^3+x^2+3x-2)+\cos x, & 1<x<2\\ (x^4-3x^3+x^2+3x-2)+\cos x, & x>2\end{cases}$$
   (added) using $(x^2-1)(x^2-3x+2)=x^4-3x^3+x^2+3x-2$
4. Derivative [slide 8]:
$$f'(x)=\begin{cases}(4x^3-9x^2+2x+3)-\sin x, & x<1\\ -(4x^3-9x^2+2x+3)-\sin x, & 1<x<2\\ (4x^3-9x^2+2x+3)-\sin x, & x>2\end{cases}$$
5. At $x=1$: LHD $=4-9+2+3-\sin1=-\sin1$ and RHD $=-(4-9+2+3)-\sin1=-\sin1$. They are equal, so **differentiable at x = 1** [slide 8]
6. At $x=2$: LHD $=-(32-36+4+3)-\sin2=-3-\sin2$ and RHD $=(32-36+4+3)-\sin2=3-\sin2$. They differ, so **not differentiable at x = 2** [slide 8]
7. (added) $x=-1$ and $x=0$ are not roots of the modulus argument, and $\cos|x|$ is smooth, so $f$ is differentiable there.

**Answer: (d) 2** [slide 7]
**Key idea:** the polynomial part of $f'$ vanishes at $x=1$ (the factor $x^2-1=0$ there), so the corner disappears.

![Slide 7: sign graph of g(x) = x²-3x+2 (negative between 1 and 2) and the piecewise expansion of f(x)](slides/p07.jpg)

![Slide 8: LHD = RHD = -sin 1 at x = 1 (differentiable); LHD = -3 - sin 2 and RHD = 3 - sin 2 at x = 2 (not differentiable)](slides/p08.png)

### Example 1: basic derivatives [slide 11]
- (i) $3x^3\to3\cdot3x^{3-1}=9x^2$
- (ii) $6\sqrt x=6x^{1/2}\to6\cdot\frac12x^{1/2-1}=3x^{-1/2}=\frac{3}{\sqrt x}$
- (iii) $3^x\to3^x\log_e3$
- **Key idea:** the power rule and the $a^x$ rule [slide 11]

### Example 2: find $dy/dx$ [slide 12]
- (i) $y=x^3-x^2+6$: $\frac{dy}{dx}=3x^2-2x$
- (ii) $y=\frac1{\sqrt x}+x^2(1-x)+\sin^{-1}x=x^{-1/2}+x^2-x^3+\sin^{-1}x$, so
$$\frac{dy}{dx}=-\frac12x^{-3/2}+2x-3x^2+\frac1{\sqrt{1-x^2}}$$
- (iii) $y=\csc x-\sec^{-1}x\cdot\cot x$ (product rule on the second term):
$$\frac{dy}{dx}=-\csc x\cot x-\frac{1}{|x|\sqrt{x^2-1}}\cot x+\sec^{-1}x\cdot\csc^2x$$
- **Key idea:** rewrite in power form before differentiating; use the product rule for products [slide 12]

### Example 3: horizontal tangents of $y=x^4-2x^2+2$ [slide 13]
**Question:** Does the curve $y=x^4-2x^2+2$ have any horizontal tangent lines? If so, where?
1. A horizontal tangent has slope 0, so set $\frac{dy}{dx}=0$
2. $\frac{dy}{dx}=4x^3-4x=4x(x^2-1)=0$
3. $x=0$ or $x=\pm1$

**Answer:** the tangent is horizontal at $x\in\{-1,0,1\}$. (added) The points are $(-1,1)$, $(0,2)$ and $(1,1)$ [slide 13]

![Slide 13: horizontal tangent means dy/dx = 0, giving x = -1, 0, 1](slides/p13.jpg)

### Example 4: chain rule [slide 16]
- (i) $y=(x^2+2x-1)^2$. Let $y=u^2$ with $u=x^2+2x-1$. Then $\frac{dy}{du}=2u$ and $\frac{du}{dx}=2x+2$, so
$$\frac{dy}{dx}=2u(2x+2)=4(x^2+2x-1)(x+1)$$
- (ii) $y=\cot^3x$. Let $y=u^3$ with $u=\cot x$. Then $\frac{dy}{du}=3u^2$ and $\frac{du}{dx}=-\csc^2x$, so
$$\frac{dy}{dx}=3\cot^2x(-\csc^2x)=-3\cot^2x\csc^2x$$

### Example 5: differentiate with respect to x [slide 17]
- (i) $\sqrt{\cot^{-1}\sqrt x}$:
$$\frac{1}{2\sqrt{\cot^{-1}\sqrt x}}\cdot\frac{-1}{1+(\sqrt x)^2}\cdot\frac1{2\sqrt x}$$
  (added) simplified: $-\dfrac{1}{4\sqrt x(1+x)\sqrt{\cot^{-1}\sqrt x}}$
- (ii) $\frac1{f(x)}$: $-\dfrac{1}{f^2(x)}\cdot f'(x)$
- (iii) $\frac1{f(ax+b)}$: $-\dfrac{1}{f^2(ax+b)}\cdot f'(ax+b)\cdot a$
- (iv) $\tan^{-1}(\sec x+\tan x)$:
$$\frac{1}{(\sec x+\tan x)^2+1}\cdot(\sec x\tan x+\sec^2x)$$
  (added) Since $\sec x+\tan x=\tan\left(\frac\pi4+\frac x2\right)$, this simplifies to $\frac12$
- (v) $\cos^{-1}\left(\frac{\cos x+\sin x}{\sqrt2}\right)$:
$$\frac{-1}{\sqrt{1-\left(\frac{\cos x+\sin x}{\sqrt2}\right)^2}}\cdot\frac{-\sin x+\cos x}{\sqrt2}$$
  (added) $\frac{\cos x+\sin x}{\sqrt2}=\cos\left(x-\frac\pi4\right)$, so $y=x-\frac\pi4$ and $\frac{dy}{dx}=1$ on $\left(\frac\pi4,\frac{5\pi}4\right)$
- **Key idea:** peel the layers from the outside in [slide 17]

### Example 6: $(\sin x)^{\tan x}$ [slide 19]
1. $y=(\sin x)^{\tan x}$, so $\ln y=\tan x\ln\sin x$
2. $\frac1y\frac{dy}{dx}=\sec^2x\cdot\ln\sin x+\frac{\tan x}{\sin x}\cdot\cos x$
3. $\frac{\tan x}{\sin x}\cos x=1$, so $\frac{dy}{dx}=y(\sec^2x\ln\sin x+1)$

**Answer:** $\dfrac{dy}{dx}=(\sin x)^{\tan x}(\sec^2x\cdot\ln\sin x+1)$ [slide 19]

### Example 7: $(\log x)^{\tan x}$ [slide 20]
1. $\ln y=\tan x\log(\log x)$
2. $\frac1y\frac{dy}{dx}=\sec^2x\cdot\log(\log x)+\frac{\tan x}{\log x}\cdot\frac1x$

**Answer:** $\dfrac{dy}{dx}=(\log x)^{\tan x}\left(\sec^2x\cdot\log(\log x)+\dfrac{\tan x}{x\log x}\right)$ [slide 20]

### Example 8: parametric, $x=a(\cos t+t\sin t)$ and $y=a(\sin t-t\cos t)$ [slide 22]
1. $\frac{dy}{dt}=a(\cos t-\cos t+t\sin t)=at\sin t$
2. $\frac{dx}{dt}=a(-\sin t+\sin t+t\cos t)=at\cos t$
3. $\frac{dy}{dx}=\frac{dy/dt}{dx/dt}=\tan t$

**Answer:** $\tan t$ [slide 22]

![Slide 22: Example 8, the parametric derivative with the cancelling terms struck out, giving tan t](slides/p22.jpg)

### Example 9: substitution [slide 24]
**(a)** Differentiate $\cos^{-1}\left(\dfrac{x-x^{-1}}{x+x^{-1}}\right)$
1. Multiply the top and bottom by $x$: $\cos^{-1}\left(\frac{x^2-1}{x^2+1}\right)=\cos^{-1}\left(1-\frac{2}{x^2+1}\right)$
2. Put $x=\tan t$: $\cos^{-1}\left(1-\frac{2}{\sec^2t}\right)=\cos^{-1}(1-2\cos^2t)=\cos^{-1}(-\cos2t)=\pi-2t$, using $\cos^{-1}(-x)=\pi-\cos^{-1}x$
3. $\frac{dy}{dx}=\frac{dy}{dt}\cdot\frac{dt}{dx}=-2\cdot\frac{1}{dx/dt}=\frac{-2}{\sec^2t}=\frac{-2}{1+x^2}$

**Answer:** $-\dfrac{2}{1+x^2}$ [slide 24]
- (added) Domain caution: $\cos^{-1}(-\cos2t)=\pi-2t$ needs $2t\in[0,\pi]$, i.e. $x=\tan t\ge0$. For $x<0$ (so $t<0$), $\cos^{-1}(-\cos2t)=\pi+2t$ and the derivative is $+\frac{2}{1+x^2}$. The slide's answer is for $x>0$.

**(b) DIY:** $\tan^{-1}\left(\sqrt{1+x^2}+x\right)$, with the hint "$x=\tan\theta$" [slide 24]
- (added) $\sqrt{1+x^2}+x=\sec\theta+\tan\theta=\tan\left(\frac\pi4+\frac\theta2\right)$, so $y=\frac\pi4+\frac12\tan^{-1}x$ and $\frac{dy}{dx}=\frac{1}{2(1+x^2)}$

![Slide 24: Example 9, substituting x = tan t to get π - 2t and dy/dx = -2/(1+x²); also the DIY problem and the inverse-trig identities](slides/p24.jpg)

### Example 10: derivative of $e^{2\log x}$ with respect to $2x^2$ [slide 26]
1. $y=e^{2\log x}=e^{\log x^2}=x^2$ and $z=2x^2$
2. $\frac{dy}{dx}=2x$ and $\frac{dz}{dx}=4x$
3. $\frac{dy}{dz}=\frac{dy/dx}{dz/dx}=\frac12$

**Answer:** $\frac12$ [slide 26]

### Example 11: implicit, $x^3+y^3-3xy=0$ [slide 28]
1. $3x^2+3y^2\frac{dy}{dx}-3y-3x\frac{dy}{dx}=0$ (product rule on $xy$)
2. $\frac{dy}{dx}(3y^2-3x)=3y-3x^2$

**Answer:** $\dfrac{dy}{dx}=\dfrac{3y-3x^2}{3y^2-3x}$, i.e. $\dfrac{y-x^2}{y^2-x}$ [slide 28]

### Example 12: tangent and normal to $x^3+y^3-9xy=0$ at (2, 4) [slide 29]
1. Check the point: $2^3+4^3-9\cdot2\cdot4=8+64-72=0$, so (2, 4) satisfies the curve
2. Tangent slope: $3x^2+3y^2\frac{dy}{dx}-9y-9x\frac{dy}{dx}=0$ gives $\frac{dy}{dx}=\frac{9y-3x^2}{3y^2-9x}$
3. At (2, 4): $\frac{dy}{dx}=\frac{36-12}{48-18}=\frac{24}{30}=0.8$
4. Tangent: $y-4=0.8(x-2)$, so $y=0.8x+2.4$
5. Normal slope $=-\frac{1}{0.8}=-1.25$. Normal: $y-4=-\frac1{0.8}(x-2)$, so $y=-1.25x+6.5$

**Answer:** tangent $y=0.8x+2.4$; normal $y=-1.25x+6.5$ [slide 29]

![Slide 29: Example 12, checking the point, implicit slope 0.8, and the tangent and normal equations](slides/p29.jpg)

### Example 13: $x=\cos^{-1}\frac{t}{\sqrt{1+t^2}}$, $y=\sin^{-1}\frac{t}{\sqrt{1+t^2}}$ [slide 30]
- **Long method on the slide:** differentiate $y$ with respect to $t$ using the chain and quotient rules. The slide arrives at $\frac{dy}{dt}=\frac{1-t^2}{2(1+t^2)}$, which contains an algebra slip; see section 15. (added) The correct value is $\frac{dy}{dt}=\frac{1}{1+t^2}$, since $y=\tan^{-1}t$.
- **Shortcut (red, on the slide):** $\cos^{-1}u=\frac\pi2-\sin^{-1}u$, so $x=\frac\pi2-\sin^{-1}\frac{t}{\sqrt{1+t^2}}=\frac\pi2-y$. Therefore $\frac{dx}{dt}=-\frac{dy}{dt}$ and $\frac{dy}{dx}=\frac{dy/dt}{dx/dt}=-1$

**Answer:** $\dfrac{dy}{dx}=-1$ [slide 30]
**Key idea:** look for an identity linking $x$ and $y$ before differentiating.

![Slide 30: Example 13, the long computation of dy/dt and the shortcut x = π/2 - y giving dy/dx = -1](slides/p30.jpg)

### Example 14: functional equation [slide 31]
**Question:** $f\left(\frac{x+y}{2}\right)=\frac{f(x)+f(y)}{2}$ for all real $x,y$, with $f'(0)=-1$ and $f(0)=1$. Then $f'(2)=$ (A) −1 (B) non-existent (C) 1/2 (D) 12
1. Put $y=0$: $f\left(\frac x2\right)=\frac{f(x)+f(0)}{2}$
2. Differentiate: $\frac12f'\left(\frac x2\right)=\frac{f'(x)}{2}$, so $f'\left(\frac x2\right)=f'(x)$
3. The derivative does not contain any term in $x$, so $f'(x)=c=f'(0)=-1$
4. (side work on the slide) $x=2,y=0$: $f(1)=\frac{f(2)+f(0)}2$, i.e. $2f(1)=f(2)+1$

**Answer: (A) −1** [slide 31]
**Key idea:** substitute a convenient value (y = 0), differentiate, and conclude that $f'$ is constant.

![Slide 31: Example 14, the functional equation giving f'(x/2) = f'(x), so f' is constant = -1](slides/p31.jpg)

## 7. Traps and common mistakes

- **$\cos|x|$:** do not treat it as a corner. $\cos x=\cos(-x)$, so the modulus has no effect [slide 7]
- **A corner may not survive:** in $(x^2-1)|x^2-3x+2|$, $x=1$ looks like a corner but the factor $(x^2-1)$ makes the function differentiable there. Always compute LHD and RHD at each root rather than assuming [slide 8]
- **Continuity is not enough:** in Example 15, choosing $a=0$ makes $f$ continuous, but LHD (1) ≠ RHD (0), so the answer is "None of these", not 0 [slides 5-6]
- **Sign of $|f(x)|$:** inside an interval where $f<0$, $|f|=-f$. Getting the shaded region wrong flips the limits [slides 3-4]
- **$\frac{d}{dx}\sec x$ is $+\sec x\tan x$:** the teacher wrote a "+" over the sign on the slide [slide 9]
- **Signs of the co-functions:** the derivatives of $\cos^{-1}$, $\cot^{-1}$ and $\csc^{-1}$ are the negatives of those of $\sin^{-1}$, $\tan^{-1}$ and $\sec^{-1}$. Only the three ticked ones need memorising [slide 9]
- **$\sec^{-1}$ needs $|x|$:** $\frac{1}{|x|\sqrt{x^2-1}}$, not $\frac1{x\sqrt{x^2-1}}$ [slide 9]
- **Quotient-rule order:** $\frac{f'g-fg'}{g^2}$, with the numerator's derivative first [slide 10]
- **Generalised chain rule:** each factor is the derivative of one variable with respect to the next ($\frac{du}{dv}$, not $\frac{du}{dx}$). The teacher corrected the printed $\frac{du}{dx}$ to $\frac{du}{dv}$ [slide 15]
- **$\cos^{-1}(-\theta)=\pi-\cos^{-1}\theta$, not $-\cos^{-1}\theta$** (unlike $\sin^{-1}$) [slide 24]
- **Implicit differentiation:** every term containing $y$ needs a $\frac{dy}{dx}$ factor, and $xy$ needs the product rule ($-3y-3x\frac{dy}{dx}$) [slides 27-29]
- **Chain-rule factor $a$:** in $\frac{1}{f(ax+b)}$, do not forget the inner derivative $a$ [slide 17]
- (added) **Principal-range check after substitution:** simplifications such as $\cos^{-1}(-\cos2t)=\pi-2t$ hold only when the angle lies in the principal range. In Example 9 the result $-\frac{2}{1+x^2}$ is for $x>0$; for $x<0$ the sign flips [slide 24]

## 8. Shortcuts and tricks

- **Mod-function differentiability:** factor the expression inside the modulus, draw the sign graph, mark the region where it is negative, write the function piecewise, and test only the roots [slides 3, 7]
- **$\frac{\sin|f|}{f}$ near a root of f:** the value is $\pm1$ depending on the sign of $f$. So any simple root where $f$ changes sign is a jump discontinuity [slides 3-4]
- **Exponential beats polynomial:** $\frac{e^{-1/x}}{x^n}\to0$ as $x\to0^+$ [slide 6]
- **Memorise only the ticked inverse-trig derivatives** ($\sin^{-1}$, $\tan^{-1}$, $\sec^{-1}$); the co-functions are their negatives [slide 9]
- **Substitution before differentiation:** inverse-trig expressions often collapse to linear functions of $t$ (Example 9 gives $\pi-2t$), so the derivative becomes trivial [slides 23-24]
- **Look for complementary pairs:** $\sin^{-1}u+\cos^{-1}u=\frac\pi2$ gives $\frac{dy}{dx}=-1$ instantly in Example 13 [slide 30]
- **Simplify first:** $e^{2\log x}=x^2$ (Example 10); $\frac{\tan x}{\sin x}\cos x=1$ (Example 6) [slides 19, 26]
- **Function with respect to function = parametric form:** divide the two $x$-derivatives [slide 25]
- **Functional equations:** put $y=0$ (or another convenient value), differentiate, and show that $f'$ is constant [slide 31]
- **MCQ elimination:** in Example 16, check only the roots of the modulus argument; $-1$ and $0$ are not candidates [slide 7]
- (added) **Q17-type graph questions:** the derivative of an even (symmetric) function is odd [slide 49]

## 9. Exam guidance

- The slide headers marked **"\*\*SN"** (short notes) indicate must-revise material: the standard derivatives table [slide 9], the chain rule and generalised chain rule [slide 15], parametric differentiation [slide 21] and differentiation by substitution [slide 23]
- The practice question and Examples 15-16 are GATE-style MCQs on differentiability of functions with modulus and exponentials [slides 2, 5, 7]
- Example 14 is a standard MCQ on functional equations [slide 31]
- No specific PYQ years or weightage are written on the pages.

## 10. Teacher tips and study advice

- Mark key formula slides as "**SN**" (short notes) to keep for revision: slides 9, 15, 21, 23 [slides 9, 15, 21, 23]
- "DIY" (do it yourself) problem left for practice: $\tan^{-1}(\sqrt{1+x^2}+x)$ with $x=\tan\theta$ [slide 24]
- No other spoken advice is available (no recording).

## 11. Motivation

None in this lecture.

## 12. Student doubts and Q&A

None in this lecture.

## 13. Links to other topics and subjects

- **Builds on:** limits, continuity, and LHD/RHD differentiability tests from the previous lectures (the example numbering continues to 15 and 16) [slides 2-8]
- **Leads to:** applications of derivatives (tangents and normals, horizontal tangents, maxima/minima where $\frac{dy}{dx}=0$) [slides 13, 29]
- **Signals and Systems:** the derivative of an even pulse is an odd function (Question 17) [slide 49]
- **Electrical circuits and machines:** parametric and implicit derivatives appear in slopes of characteristic curves. Logarithmic differentiation is useful for exponential/power expressions (general link, added)
- **Integration (later):** the same trig substitutions ($x=a\sin t$, $a\tan t$, $a\sec t$) are used in integration [slide 23]

## 14. Assignments and next lecture

**Assignment questions** [slides 32-52]. These are unsolved on the slides; the answers in italics are (added) for self-checking.

1. Find the slope of the tangent to $y=x^2$ at $x=-\frac12$. [slide 33] *Answer: −1*
2. Find the derivative of $\sin x$ with respect to $\cos x$. [slide 34] *Answer: $-\cot x$*
3. Find the derivative of $\cos x$ with respect to $\log_e x$. [slide 35] *Answer: $-x\sin x$*
4. Find $\frac{dy}{dx}$ if $x=at^2$, $y=2at$. [slide 36] *Answer: $1/t$*
5. Differentiate $y=x^{\sin^{-1}x}$ with respect to $x$. [slide 37] *Answer: $x^{\sin^{-1}x}\left(\frac{\sin^{-1}x}{x}+\frac{\ln x}{\sqrt{1-x^2}}\right)$*
6. Differentiate $\tan^{-1}\sqrt{\frac1x-1}$ with respect to $x$. [slide 38] *Answer: with $x=\cos^2\theta$, $y=\cos^{-1}\sqrt x$, so $\frac{dy}{dx}=-\frac{1}{2\sqrt{x(1-x)}}$*
7. Differentiate $\tan^{-1}\left(\frac{\cos x-\sin x}{\cos x+\sin x}\right)$ with respect to $x$. [slide 39] *Answer: $=\frac\pi4-x$, so −1*
8. If $y=10^{\log\sin x}$, find $\frac{dy}{dx}$. [slide 40] *Answer: if log is base 10, $y=\sin x$ and $\frac{dy}{dx}=\cos x$. If log is natural, $\frac{dy}{dx}=10^{\ln\sin x}\ln10\cdot\cot x$*
9. If $y=\tan^{-1}\sqrt{\frac{1+\sin x}{1-\sin x}}$, find $\frac{dy}{dx}$. [slide 41] *Answer: $y=\frac\pi4+\frac x2$, so $\frac12$ (in the principal range)*
10. Find the derivatives of (i) $\frac{3x^2+2x+5}{\sqrt x}$ and (ii) $\frac{a^x-b^x}{x}$. [slide 42] *Answers: (i) $\frac92x^{1/2}+x^{-1/2}-\frac52x^{-3/2}$; (ii) $\frac{x(a^x\ln a-b^x\ln b)-(a^x-b^x)}{x^2}$*
11. Find the slope of the tangent to $y=\ln x$ at $x=\frac12$. [slide 43] *Answer: 2*
12. Find $f'(\sqrt3)$ if $f(x)=x\tan^{-1}x$. [slide 44] *Answer: $\frac\pi3+\frac{\sqrt3}{4}$*
13. If $y=\sin5x\cdot\cos7x$, find $\frac{dy}{dx}$. [slide 45] *Answer: $5\cos5x\cos7x-7\sin5x\sin7x$*
14. Find $\frac{dy}{dx}$ if $x=at^2$ and $y=2bt$. [slide 46] *Answer: $\frac{b}{at}$*
15. Find the derivative of $\tan x$ with respect to $\cot x$. [slide 47] *Answer: $-\tan^2x$*
16. Let $f(x)$ be a polynomial and $g(x)=f'(x)$. If the degree of $f(x)+f(-x)$ is 10, then the degree of $g(x)-g(-x)$ is ____. [slide 48] *Answer: 9 (the odd part of $f'$ is the derivative of the even part of $f$)*
17. The derivative of the symmetric (bell-shaped) function shown will look like (a)/(b)/(c)/(d). [slide 49] *Answer: (c). The curve is positive for x < 0 and negative for x > 0, an odd function crossing zero at the peak*

![Slide 49: Question 17, a symmetric bell curve and four candidate derivative graphs](slides/p49.jpg)

18. The derivative of $\sin^{-1}(2x\sqrt{1-x^2})$ with respect to $\sin^{-1}(3x-4x^3)$ is (a) 2/3 (b) 3/2 (c) 1/2 (d) 1. [slide 50] *Answer: with $x=\sin\theta$, the ratio is $2\theta/3\theta$, so (a) 2/3*
19. The derivative of $f(\tan x)$ with respect to $g(\sec x)$ at $x=\pi/4$, where $f'(1)=2$ and $g'(\sqrt2)=4$, is (a) $1/\sqrt2$ (b) $\sqrt2$ (c) 1 (d) None. [slide 51] *Answer: $\frac{f'(1)\sec^2(\pi/4)}{g'(\sqrt2)\sec(\pi/4)\tan(\pi/4)}=\frac{2\cdot2}{4\sqrt2}=\frac1{\sqrt2}$, so (a)*
20. If $y=(1+x)(1+x^2)(1+x^4)\cdots(1+x^{2^n})$, then $\frac{dy}{dx}$ at $x=0$ is ____. [slide 52] *Answer: 1 (only the $(1+x)$ factor contributes at x = 0)*

- **Next lecture:** not stated on the pages.

## 15. Unclear or possibly mistranscribed parts

- **Slide 6 (Example 15), sign of the second term:** the slide writes $f'(x)=e^{-2/x}-x\,e^{-2/x}\cdot\frac{2}{x^2}$. The correct derivative is $e^{-2/x}+\frac{2}{x}e^{-2/x}$, since $\frac{d}{dx}(-2/x)=+2/x^2$. The limit is 0 either way, so the conclusion (RHD = 0 ≠ LHD = 1) is unaffected. The same page also has "$xe^{-2x}$" in one line where $e^{-2/x}$ is meant. The RHD lines carry the same minus sign: $e^{-2/x}-\frac{xe^{-2x}}{x^2}\cdot2=e^{-2/x}-\frac{2e^{-2/x}}{x}$, and the limit is written as $0-0=0$.
- **Slide 30 (Example 13), the $dy/dt$ computation:** the slide writes the derivative of $\frac{t}{\sqrt{1+t^2}}$ with "$\frac{t}{2\sqrt{1+t^2}}\times2t$" and ends with $\frac{dy}{dt}=\frac{1-t^2}{2(1+t^2)}$. Correct working: $\frac{d}{dt}\frac{t}{\sqrt{1+t^2}}=\frac{1}{(1+t^2)^{3/2}}$, and multiplying by $\sqrt{1+t^2}$ gives $\frac{dy}{dt}=\frac{1}{1+t^2}$ (indeed $y=\tan^{-1}t$). The final answer $\frac{dy}{dx}=-1$ is still correct because it uses $x=\frac\pi2-y$.
- **Slide 3:** "f(x) x²−5x+6" is read as "f(x) = x²−5x+6". The slide uses $f$ for the quadratic and $g$ for the whole function, which differs from the question's notation.
- **Slide 9:** the handwritten "+" before $\sec x\tan x$ may be a correction of a printed "−" or just an emphasis. In either case the correct result is $+\sec x\tan x$.
- **Slide 15:** in the generalised chain rule the handwriting changes $\frac{du}{dx}$ to $\frac{du}{dv}$ and inserts $\frac{dv}{dw}$. Best reading: $\frac{dy}{du}\cdot\frac{du}{dv}\cdot\frac{dv}{dw}\cdots\frac{dt}{dx}$.
- **Slide 24:** the DIY hint is read as "$x=\tan\theta$". The circled label is read as "DIY".
- **Slide 40 (Q8):** the base of "log" in $10^{\log\sin x}$ is not stated. Base 10 is the likely intent, which gives $y=\sin x$.
- **Slide 52 (Q20):** the last factor is printed as "$(1+x^{2+})$". It is probably $(1+x^{2^n})$. The answer at $x=0$ is 1 regardless.
- **"\*\*SN" annotation** (slides 9, 15, 21, 23): read as "Short Notes", i.e. important for the short-notes copy.

## 16. Class admin and logistics

None in this lecture.

## Audit log

All 52 pages were checked against the draft: the title, the practice question, Examples 15-16, the standard-derivative table, algebra of derivatives, Examples 1-14 and assignment Questions 1-20. Every formula and worked answer was re-checked. The draft was already complete. Only these changes were made:

- **Fixed (Example 15, step 3):** the note about the slide's minus sign was attached to the wrong branch (the $x<0$ branch, $f'=1$). It now says the minus sign is between the two terms of the $x>0$ branch. Step 4 now shows the slide's $0-0=0$ next to the corrected $0+0=0$ [slide 6]
- **Added (Example 15, step 1):** the slide's own modulus definition uses strict inequalities ($x>0$, $x<0$) [slide 5]
- **Added image:** embedded slide 5 (opening the modulus and the continuity condition $a=0$) [slide 5]
- **Added (Example 16, step 3):** the unexpanded piecewise form $\pm(x^2-1)(x^2-3x+2)+\cos x$ that the slide writes before expanding [slide 7]
- **Added (Example 9):** a domain caution, marked (added). The answer $-\frac{2}{1+x^2}$ holds for $x>0$, and the sign flips for $x<0$. There is a matching entry in section 7 (Traps) [slide 24]
- **Extended (section 15, slide 6):** the minus-sign slip also appears in the RHD lines [slide 6]
- Spot-checked the following with no errors found: Example 16 LHD/RHD values ($-\sin1$; $-3-\sin2$ and $3-\sin2$), Example 12 tangent and normal, Example 13 shortcut, Example 14, and the (added) answers to assignment questions 1-20.
