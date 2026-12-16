# Engineering Mathematics - Lecture 6 : Continuity of a Function (definition, types of discontinuity, properties, IVT) - Short notes

> PDF-only lecture: every source is a page number `[slide N]`. Items marked **(added)** are not on the slides.

## Key concepts
- In maths, continuity means continuity in **amplitude** (vertical axis). This is not the Signals & Systems idea of a CT signal, which is about a continuous t-axis [slide 2].
- Intuitive test: you can draw the graph through x = a without lifting the pen [slide 3].
- Continuous at a ⇔ LHL ($l$) = RHL ($m$) = f(a) ($n$), and all three are **finite** (not $\pm\infty$, not oscillatory) [slide 4].

![Slide 3: four graphs: continuous at a; jump; hole with misplaced point; vertical asymptote](slides/p03.jpg)

- If the limit exists, the function is still only *possibly* continuous. Existence of the limit is **necessary but not sufficient** for continuity [slides 5, 6].
- Finding a limit by direct substitution quietly assumes continuity [slide 7].
- End point of the domain: at the left end of $[a,b]$ check only the RHL; at the right end of $[b,a]$ check only the LHL [slide 13].
- Types of discontinuity: **Type-I removable** ($l=m\neq n$, all finite), **Type-I non-removable / jump** ($l\neq m$, both finite), **Type-II** (any of $l, m, n$ is $\pm\infty$ or oscillatory) [slides 14, 15, 17, 19].

![Slide 14: classification tree of discontinuities (Type-I removable / non-removable, Type-II)](slides/p14.jpg)

- To remove a removable discontinuity, redefine f(a) as the limit. Example: $\frac{\sin x}{x}$ with f(0) = 1 [slides 15, 16].
- Piecewise continuous = **finite** number of jumps. sgn(x) is piecewise continuous; $[x]$, $\{x\}$, $\lceil x\rceil$ are not (they have infinitely many jumps) [slide 17].
- Constants, polynomials, sinusoids and exponentials are continuous for all $x\in\mathbb R$ [slides 20, 28].
- Rational function $f/g$: cancel common factors, then solve g(x) = 0. Real roots are points of discontinuity; complex roots mean it is continuous everywhere [slides 28, 29].

![Slide 29: roots of the denominator g(x): complex → continuous everywhere; real → discontinuous at the roots](slides/p29.jpg)

- Composite $f(g(x))$ is discontinuous where g is discontinuous **and** where g(x) = C, for each discontinuity C of f [slide 34].
- IVT: if f is continuous on the closed interval $[a,b]$, it takes every value between f(a) and f(b) [slide 36].

![Slide 36: IVT: continuous curve between f(a) and f(b) takes the value y0 at some c](slides/p36.jpg)

## Formula sheet
- Continuity: $\lim_{x\to a^-}f=\lim_{x\to a^+}f=f(a)$, i.e. $\lim_{x\to a}f(x)=f(a)$, all finite [slide 4].
- One-sided limits: LHL $=\lim_{h\to0}f(a-h)$, RHL $=\lim_{h\to0}f(a+h)$ with $h>0$ small [slides 8, 18, 21, 22].
- Left end (domain $[a,b]$): $f(a)=\lim_{x\to a^+}f(x)$. Right end (domain $[b,a]$): $f(a)=\lim_{x\to a^-}f(x)$ [slide 13].
- Removable: LHL = RHL ≠ f(a). Jump: LHL ≠ RHL. Both need finite values [slides 15, 17].
- Jump $=|\text{RHL}-\text{LHL}|$ (the non-negative difference) [slide 17].
- $\operatorname{sgn}(x)=\frac{|x|}{x}$ ($=1$ for $x>0$, $-1$ for $x<0$, $0$ at $x=0$). $\lim_{0^-}=-1$, $\lim_{0^+}=1$ [slides 9, 17].
- $\lim_{x\to0}\frac{\sin x}{x}=1=\lim_{x\to0}\frac{x}{\sin x}$, with x in radians [slides 12, 15].
- $1-\cos4x=2\sin^2 2x$ [slide 23].
- $e^{-\infty}=0$, $e^{\infty}=\infty$ [slides 18, 22].
- As $n\to\infty$: $x^{2n}\to0$ if $|x|<1$ and $x^{2n}\to\infty$ if $|x|>1$ [slide 26].
- If f and g are continuous at a, then $kf$, $f\pm g$ and $fg$ are continuous at a, and $f/g$ is too if $g\neq0$ [slide 33].
- Discontinuities of $f\circ g$ = {discontinuities of g} ∪ {x : g(x) = C, where C is a discontinuity of f} [slide 34].
- IVT: f continuous on $[a,b]$ and $y_0$ between f(a), f(b) ⇒ $f(c)=y_0$ for some $c\in[a,b]$ [slide 36].
- Denominator test: $D=b^2-4ac<0$ ⇒ complex roots ⇒ no discontinuity [slide 30].

## Traps to remember
- If the limit exists but f(a) differs from it (e.g. Example 4: LHL = RHL = 3, f(0) = 0), the function is **discontinuous** [slides 6, 10].
- A limit of $\pm\infty$ never gives continuity, even if $l=m=n=\infty$ [slides 4, 5].
- Do not compute the LHL at a left end point of the domain. For $\sqrt x+1$ at 0, $x=0^-$ is outside the domain [slides 8, 13].
- Rational functions: cancel common factors first. $\frac{(x-1)^2}{(x-1)(x-2)}$ is reported as discontinuous only at x = 2. **(added)** The uncancelled form is undefined at x = 1 (a removable discontinuity), so read the question's wording [slide 30].
- Composite functions: also include the inner function's own discontinuity (x = 1 in Example 16) [slides 34, 35].
- $e^{1/x}$ near 0 behaves differently on each side: it goes to 0 from the left and to ∞ from the right [slides 18, 22].
- With $x^{2n}$ (even power), x = −1 breaks in the same way as x = 1 [slides 26, 27].
- Example 12's printed denominator $b^{5/2}$ leads to b = 0, and then the x > 0 branch is undefined. The slide answers −3 (option c). The standard version ($b\,x^{5/2}$) gives $a+b=-\tfrac32$ (option d) **(added)** [slides 24, 25].

## Exam pointers
- The slides use objective formats: MCQ (Examples 12, 13) and multiple-correct (Example 17) **(added: this matches the GATE MSQ format)** [slides 24, 26, 37].
- **Question types:**
  - discuss continuity at a point;
  - find k/a/b for continuity;
  - list all points of discontinuity (rational, piecewise, composite);
  - classify the discontinuity;
  - IVT reasoning [slides 8–37].
- **Find-the-constant method:** set the unknown = LHL = RHL. Get each side using L'Hôpital, a standard limit or rationalisation. Example 5 gives k = 1; Example 11 gives a = 8 [slides 11, 12, 23].
- **Limit-defined functions with $x^{2n}$:** split into |x| < 1 and |x| > 1 (divide by $x^{2n}$). Only x = ±1 can break. Example 13: $\log(3+x)$ inside, $-\sin x$ outside, so the answer is (b) R ∼ {−1, 1} [slides 26, 27].
- **IVT trick:** two continuous functions on [0, 1] with the same maximum must intersect, so f(c) = g(c). Every option that holds when f(c) = g(c) is correct; in Example 17 these are (a) and (d) [slide 37].
- **Standard results to memorise:**
  - $\sin(1/x)$ at 0 is oscillatory (Type-II) [slide 21];
  - $\frac{e^{1/x}-1}{e^{1/x}+1}$ at 0 has LHL −1, RHL 1 (jump) [slide 18];
  - $e^{1/x}\sin(1/x)$ at 0 has LHL 0, RHL ∞ (Type-II) [slide 22].

## Quick self-test
1. $f(x)=\frac{\sin x}{x}$ for $x\neq0$, $f(0)=0$. Is f continuous at 0? What type of discontinuity is it?
   **Answer:** No. LHL = RHL = 1 ≠ f(0), so it is Type-I removable; redefine f(0) = 1 [slides 15, 16].
2. Classify the discontinuity of $\frac{e^{1/x}-1}{e^{1/x}+1}$ (with f(0) = 0) at x = 0.
   **Answer:** LHL = −1 and RHL = 1, so it is Type-I non-removable (a jump, of size 2 **(added)**) [slide 18].
3. Find the points of discontinuity of $\frac{x^2+x-1}{x^2+x+1}$.
   **Answer:** None. $D=1-4<0$, so the denominator has complex roots and f is continuous for all x [slide 30].
4. $y=\frac{1}{u^2+u-2}$, $u=\frac1{x-1}$. Find the points of discontinuity of y.
   **Answer:** x = 1 (u is discontinuous there). Also u = −2 gives x = 1/2, and u = 1 gives x = 2. So the points are x = 1/2, 1, 2 [slide 35].
5. Find a so that f is continuous at 0, where $f=\frac{1-\cos4x}{x^2}$ for $x<0$, $f(0)=a$, and $f=\frac{\sqrt x}{\sqrt{16+\sqrt x}-4}$ for $x>0$.
   **Answer:** LHL $=\lim 8\left(\frac{\sin2x}{2x}\right)^2=8$. RHL (by L'Hôpital) $=\lim 2\sqrt{16+\sqrt x}=8$. So a = 8 [slide 23].
