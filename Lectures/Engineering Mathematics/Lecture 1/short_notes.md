# Engineering Mathematics - Lecture 1 : Introduction to Calculus (sets, relations, functions and graphs of standard functions) - Short notes

> PDF-only lecture: every source is a slide (page) number.

## Key concepts
- **Set:** a well-defined collection of distinct objects. In roster form, order and repeats do not matter: $\{1,1,2,3\}=\{1,2,3\}$ [slides 4, 6]
- **Null set** $\phi$ is a subset of every set, and every set is a subset of itself [slide 7]
- **Ordered pair:** $(a,b)\ne(b,a)$, so $A\times B\ne B\times A$ in general [slides 8, 9]
- **Relation** from $A$ to $B$: any subset of $A\times B$. Its domain and range are the first and second coordinates that actually appear [slides 10, 11]
- **Function** $f:D\to Y$: assigns to **each** $x\in D$ a **unique** $f(x)\in Y$. Many-one is allowed; one-many is not [slides 14, 27]
- **Domain** = inputs (the $x$ for which $f(x)$ is finite); **co-domain** = $Y$; **range** = the images actually hit, always $\subseteq$ co-domain [slides 15, 18]
- **Vertical line test:** a graph is a function if no vertical line cuts it more than once [slides 16, 17]

![Slide 14: arrow diagrams contrasting the Cartesian product, a relation (1 maps to both 4 and 5, so not a function) and two valid functions](slides/p14.jpg)

- **Intervals:** round bracket = endpoint excluded, square = included; $\pm\infty$ always round [slides 18, 19]
- **Classification:** algebraic (polynomial, rational, irrational, piecewise) and transcendental (trig, exponential, log, inverse trig) [slide 20]
- **Powers:** $x^n$ with higher $n$ is flatter for $|x|<1$ and steeper for $|x|>1$; $1/x^n$ is the reverse. Even powers are even functions (y-axis symmetry), odd powers are odd functions (1st and 3rd quadrants) [slides 24-26, 33, 34]
- **Inverse** exists only for a one-one function. Restrict $x^2$ to $x\ge0$ to get $\sqrt x$ (reflection about $y=x$); $x^3$ is already one-one, so its inverse $x^{1/3}$ exists for all real $x$ [slides 35-37]
- **Polynomial sketch:** a root of odd order is a crossing (sign changes); a root of even order is a touch (no sign change) [slide 29]

![Slide 29: graph of y=x(x−1)(x−2) with roots 0,1,2, and the rule that odd-order roots cause a sign change while even-order roots do not](slides/p29.jpg)

## Formula sheet
- Subsets of an $n$-element set: $2^n$ (this count includes $\phi$ and the set itself) [slide 7]
- $n(A\times B)=pq$; number of relations $A\to B$ $=2^{mn}$ (finite sets) [slides 9, 11]
- Polynomial: $a_0x^n+a_1x^{n-1}+\dots+a_n$, with $a_i$ real and $n$ a non-negative integer; the degree is $n$ [slide 21]
- Line: $y=mx+c$, $m=\tan\theta$ ($\theta<90^\circ\Rightarrow m>0$, $\theta>90^\circ\Rightarrow m<0$), $c$ = y-intercept; the x-intercept is $-c/m$ (added) [slides 22-24]
- $y-y_0=m(x-x_0)$; $\ y-y_1=\dfrac{y_2-y_1}{x_2-x_1}(x-x_1)$, valid when $x_1\ne x_2$ [slide 23]
- Even function: $f(-x)=f(x)$; odd function: $f(-x)=-f(x)$ [slides 26, 34]
- Rectangular hyperbola $xy=a$: domain $R-\{0\}$; for $a>0$ it passes through $(\pm\sqrt a,\pm\sqrt a)$ [slide 32]
- $|x|=-x\ (x<0),\ 0\ (x=0),\ x\ (x>0)$; $\ \text{sgn}(x)=|x|/x$ for $x\ne0$, and $\text{sgn}(0)=0$ [slides 38, 39]
- $|u|=a\iff u=\pm a$; $|u|<a\iff -a<u<a$; $|u|\ge a\iff u\le-a$ or $u\ge a$ (all for $a>0$) [slides 40, 41]
- $x=\dfrac{-b\pm\sqrt{b^2-4ac}}{2a}$ ($a\ne0$). $D=b^2-4ac$: $>0$ real distinct, $=0$ real equal, $<0$ complex roots [slide 43]
- Parabola: $a>0$ opens up, $a<0$ opens down [slides 43, 44]

![Slide 44: the six parabola cases. D>0 crosses at α, β; D=0 touches at α; D<0 never cuts the x-axis; each shown for a>0 and a<0](slides/p44.jpg)

- Floor $\lfloor x\rfloor$ = greatest integer $\le x$; ceiling: $\lceil x\rceil-1<x\le\lceil x\rceil$, and $\lceil x\rceil=-\lfloor-x\rfloor$ [slides 45, 46]
- Fractional part $\{x\}=x-[x]$, range $[0,1)$, equal to 0 at every integer, periodic [slide 48]

![Slide 48: fractional part {x}=x−[x] as a periodic sawtooth of unit-slope segments y=x+2, x+1, x, x−1, …; value 0 at integers, 1 never reached](slides/p48.jpg)

## Traps to remember
- $\lfloor-2.3\rfloor=-3$, not $-2$ [slide 45]
- One input with two outputs is **not** a function, e.g. $\{(1,4),(1,5),(2,5)\}$ [slide 14]
- Range ≠ co-domain: for $1\mapsto5,\ 2\mapsto5$ into $\{4,5\}$, the range is $\{5\}$ [slide 15]
- Multiplying an inequality by a negative number flips it: $-x<5\Rightarrow x>-5$. Also, $|x|=-5$ has **no solution** [slide 40]
- Do not draw a crossing at an even-order root [slides 29-31]
- A many-one function (e.g. $x^2$ on $R$) has no inverse until you restrict its domain [slide 36]
- Slide slips (added): the range of $\frac1{x+3}-5$ is $R-\{-5\}$, not $(-\infty,\infty)$, and the range of $a/x$ is $R-\{0\}$. The domain of an even root is $x\ge0$, not $x>0$. The discriminant is $D=b^2-4ac$, not $\sqrt{b^2-4ac}$ [slides 18, 32, 35, 43]
- The notation $[x]$ means floor on slides 45 and 48 but labels the ceiling graph on slide 47, so check which definition a question gives [slides 45-48]

## Exam pointers
- Starred "**SN" topics are must-know: the function definition, domain/co-domain/range, open and closed intervals, and the quadratic (formula, discriminant, 6 graph cases) [slides 14, 15, 19, 43, 44]
- **Domain checklist:** denominator $\ne0$; expression under an even root $\ge0$. Then find the range from the values actually attained [slide 18]
- **Sketching:** read the roots and their orders, find the sign in the far-left region, then sweep across: flip the sign at odd-order roots, keep it at even-order roots [slides 28-31]
- **Modulus bands** such as $1\le|x-1|\le3$: solve each part, then intersect, giving $[-2,0]\cup[2,4]$. Check on the V-graph [slides 41, 42]
- The assignment gives GATE-style MCQs and NATs on empty sets, counting subsets and functions (number of functions from an $m$-set to an $n$-set $=n^m$, added), line equations, concavity of $x^4$ and roots of a cubic [slides 49-64]
- This lecture is the base for limits, continuity, differentiability, MVT, Taylor series, maxima/minima and integrals [slide 2]

## Quick self-test
1. Domain of $g(x)=\sqrt{x^2-3x}$? **Ans:** $x(x-3)\ge0\Rightarrow(-\infty,0]\cup[3,\infty)$; range $[0,\infty)$ [slide 18]
2. $A$ has 56 more subsets than $B$; find $m,n$. **Ans:** $2^m-2^n=64-8$, so $m=6$, $n=3$ (added answer) [slide 59]
3. Where does $y=(x-3)^3(x+2)^5(x+1)^4$ change sign? **Ans:** only at $-2$ and $3$ (odd orders); it touches at $-1$. $y>0$ for $x<-2$ [slide 31]
4. Solve $|x-3|<5$. **Ans:** $-2<x<8$ [slide 41]
5. Find $\lceil\sqrt{19}\rceil$ and $\lceil3.5\rceil$ via the floor. **Ans:** $5$; $-\lfloor-3.5\rfloor=-(-4)=4$ [slide 46]
