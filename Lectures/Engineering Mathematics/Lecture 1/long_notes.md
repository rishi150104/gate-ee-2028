# Engineering Mathematics - Lecture 1 : Introduction to Calculus (sets, relations, functions and graphs of standard functions)

> This lecture has no recording. These notes come only from the teacher's 64 pages of slides and handwritten notes, so every source tag is a slide number.

## 1. Lecture overview

**Agenda, in slide order**
1. Title: "Introduction to Calculus" [slide 1]
2. Roadmap of *Calculus of real variables*: differential calculus and integral calculus [slide 2]
3. What a variable is: real, vector and complex variables [slide 3]
4. Sets: definition, examples, elements, roster and set-builder forms, null set, subsets, number of subsets [slides 4-7]
5. Ordered pairs, Cartesian product, relations, important points about relations [slides 8-11]
6. Functions: meaning, dependent and independent variables, formal definition, domain, co-domain, range [slides 12-15]
7. Graph of a function and the vertical line test, with examples [slides 16-17]
8. Finding domain and range (worked examples), open and closed intervals [slides 18-19]
9. Classification of standard functions of a real variable (algebraic and transcendental) [slide 20]
10. Polynomial functions: definition and degree; straight lines (identity function, slope, intercept, three forms of a line); $ax^2$, $ax^4$; $ax^3$, $ax^5$ (odd functions); constant function [slides 21-27]
11. "Test yourself": sketching $y=x+1$ and $y=x(x-1)(x-2)$; sketching a polynomial from its roots and their orders (sign-change rule) [slides 28-31]
12. Rational functions: rectangular hyperbola $a/x$, $a/x^3$, and $a/x^2$, $a/x^4$ (even functions) [slides 32-34]
13. Irrational functions: square root, inverse of a function, restricting the domain, cube root [slides 35-37]
14. Piecewise functions: modulus, signum, equations and inequalities with modulus [slides 38-42]
15. Quadratic expression: quadratic formula, discriminant, the 6 graph cases [slides 43-44]
16. Greatest integer (floor), least integer (ceiling) and fractional part functions [slides 45-48]
17. Student's Assignment: Questions 01-16 [slides 49-64]

**Prerequisites assumed:** school algebra (solving linear and quadratic equations and inequalities), the number systems (natural numbers $N$, integers, reals $R$), basic coordinate geometry, $\tan$ of standard angles ($\tan 45^\circ = 1$, $\tan 135^\circ=-1$), and the meaning of $i$ / $j$ for $\sqrt{-1}$ [slides 3, 18, 22, 38, 58].

## 2. Concepts and intuition

### 2.1 Where this lecture sits: calculus of real variables
- *Calculus of real variables* has two branches [slide 2]:
  - **Differential calculus:** limits, continuity, differentiability; mean value theorem; Taylor series; applications of derivatives; partial derivatives [slide 2]
  - **Integral calculus:** single, double and triple integrals [slide 2]
- This lecture lays the groundwork for both branches: sets, relations, functions and the graphs of the standard functions [slides 1-48]

### 2.2 Variables
- A variable is a symbol for a mathematical object. It may stand for a number, a vector, a function, a set or an element of a set. Complex variables are also listed [slide 3]
- Three kinds, compared in the slide's table [slide 3]:
  - **Real variable** $x$: can take all real values, $-\infty<x<\infty$.
  - **Vector variable** $\vec r = x\hat i + y\hat j + z\hat k$, with each of $x,y,z$ in $(-\infty,\infty)$. $\vec r$ is a 3-D vector.
  - **Complex variable** $z = x+iy$, with $x$ and $y$ each in $(-\infty,\infty)$.
- This course part is the calculus of **real** variables, so the input $x$ is a real number [slides 2, 3]

### 2.3 Sets
- A set is a **well-defined** collection of **distinct** objects. Sets are usually named with capital letters $A, B, C, X, Y$ [slide 4]
- Examples: the set of all natural numbers; the set of vowels in the English alphabet; the set of all states in India [slide 4]
- "Well-defined" means that for any object you can decide without doubt whether it belongs to the collection. Assignment Q2 tests this ("most talented writers" and "handsome boys" are matters of opinion) [slides 4, 50]
- **Membership:** for $A=\{1,2,3,4,5\}$, 3 is an element of $A$, written $3\in A$. The symbol $\in$ is read "belongs to" (teacher's handwritten note). If $x$ is not an element, write $x\notin A$ [slide 5]
- **Roster form:** list the elements inside curly brackets, separated by commas [slide 6]
  - Order does not matter: $\{a,b,c\}$ and $\{b,c,a\}$ are the same set.
  - Each element is written only once: $\{1,1,2,3\}$ is the same set as $\{1,2,3\}$.
- **Set-builder form:** state the property that the elements satisfy: $A=\{x : P(x)\}$, read "A is the set of elements $x$ such that $x$ has property $P$" [slide 6]
  - Example: $A=\{x\in N;\ x\le 8\} = \{1,2,3,4,5,6,7,8\}$. The roster form was handwritten by the teacher [slide 6]
- **Null set:** a set with no elements, written $\phi$ or $\{\}$. Example: $\{x: x\in N,\ 4<x<5\}=\phi$, because no natural number lies strictly between 4 and 5 [slide 7]
- **Subset:** $A\subset B$ when every element of $A$ is also in $B$: $A\subset B \iff [x\in A \Rightarrow x\in B]$. Example: $\{2,3,4\}\subset\{1,2,3,4,5\}$ [slide 7]
- Handwritten notes: "a set is also a subset of itself" and "null set is also a subset" (of every set) [slide 7]
- The printed slide also states it directly: "Null set is subset of every set" [slide 7]
- A set with $n$ elements has $2^n$ subsets in total. The count includes $\phi$ and the set itself [slide 7]

### 2.4 Ordered pairs and the Cartesian product
- **Ordered pair** $(a,b)$ with $a,b\in A$: $a$ is the first coordinate and $b$ the second. $(a,b)$ and $(b,a)$ are different. Teacher's note: "ordering is important" [slide 8]
- **Cartesian product** $A\times B=\{(a,b): a\in A \text{ and } b\in B\}$ is the set of all ordered pairs whose first coordinate comes from $A$ and second from $B$ [slide 9]
- If $A$ has $p$ elements and $B$ has $q$, then $A\times B$ has $pq$ elements [slide 9]
- Example: $A=\{1,2,3\}$, $B=\{4,5\}$ gives $A\times B=\{(1,4),(1,5),(2,4),(2,5),(3,4),(3,5)\}$ [slide 9]
- $A\times B\neq B\times A$ in general [slide 9]

### 2.5 Relations
- A relation $R$ from a non-empty set $A$ to a non-empty set $B$ is any **subset** of $A\times B$: $R\subset A\times B$ [slide 10]
- Written out (subset symbols handwritten by the teacher): $R\subset\{(a,b): a\in A,\ b\in B\}$ [slide 10]
- If $(a,b)\in R$, write $aRb$. If $(a,b)\notin R$, write $a\not R b$ [slide 10]
- Example: $A=\{1,2\}$, $B=\{3\}$. Then $A\times B=\{(1,3),(2,3)\}$, and one possible relation is $R=\{(1,3)\}$ [slide 10]
- **Important points** [slide 11]:
  1. If $A$ has $m$ elements and $B$ has $n$, there are $2^{mn}$ different relations from $A$ to $B$. Handwritten reasoning: the Cartesian product has $mn$ ordered pairs, so it has $2^{mn}$ subsets, and every subset is a relation.
  2. If $R=A\times B$, then $\text{Dom }R=A$ and $\text{Range }R=B$.
  3. The domain and range of the empty relation are both $\phi$.
  4. If $A=\text{dom}R$ and $B=\text{ran}R$, we write $B=R[A]$.
- Handwritten examples, with $A=\{1,2,3\}$ and $B=\{4,5\}$ [slide 11]:
  - $R_1=\{(1,4),(2,5),(3,4)\}$: domain $\{1,2,3\}$, range $\{4,5\}$.
  - $R_2=\{(1,4),(2,4)\}$: domain $\{1,2\}$, range $\{4\}$.
  - So the domain is the set of first coordinates that actually appear, and the range is the set of second coordinates that actually appear.

### 2.6 Functions: the idea
- Functions describe the real world in mathematical terms. Examples: the boiling temperature of water depends on elevation above sea level; the distance an object travels depends on the time elapsed [slide 12]
- In each case the value of one variable $y$ depends on another variable $x$. We say "$y$ is a function of $x$" and write $y=f(x)$ [slide 12]
- $y$ is the **dependent variable** and $x$ the **independent variable** (handwritten labels). The symbol $f$ names the function. $x$ is the input of $f$, and $y$ is the output, the value of $f$ at $x$ [slides 12, 13]
- Block picture: $x$ (input) → [ $f$ ] → $y$ (output) [slide 13]

### 2.7 Functions: formal definition (starred "**SN" by the teacher)
- Let $D$ and $Y$ be non-empty sets. A function $f$ from $D$ to $Y$ is a rule that assigns to **each** $x$ in $D$ a **unique** value $f(x)$ in $Y$ [slide 14]
- Arrow-diagram comparison on the slide, with $A=\{1,2,3\}$ and $B=\{4,5\}$ [slide 14]:
  - **Cartesian product:** all 6 arrows, $A\times B=\{(1,4),(1,5),(2,4),(2,5),(3,4),(3,5)\}$.
  - **Relation:** $R=\{(1,4),(1,5),(2,5)\}$ from $\{1,2\}$ to $\{4,5\}$. Element 1 has two arrows, so this relation is **not** a function. In this arrow diagram the teacher labels the left oval "domain" and the right oval "range" [slide 14]
  - **Functions:** $f=\{(1,4),(2,5)\}$ (one-one) and $f=\{(1,5),(2,5)\}$ (two inputs go to the same output). Both are valid functions.
- In short: every function is a relation, but a relation is a function only if each input has exactly one output (added summary of slide 14).

![Slide 14: arrow diagrams contrasting the Cartesian product, a relation (1 maps to both 4 and 5, so not a function) and two valid functions](slides/p14.jpg)

### 2.8 Domain, co-domain and range (starred "**SN")
- **Domain:** the set $D$ of inputs [slide 15]
- **Co-domain:** the set $Y$ into which $f$ maps [slide 15]
- **Range** $R_f$: the set of all images of elements of $D$, $R_f=\{f(x): x\in D\}$. The range is always a subset of the co-domain [slide 15]
- Handwritten example: $f$ maps 1→5 and 2→5, with domain $D=\{1,2\}$, co-domain $\{4,5\}$ and range $\{5\}$. Element 4 of the co-domain is never hit, so range ≠ co-domain [slide 15]
- Working definition of the domain for real functions (handwritten on slide 18): the values of $x$ for which the function value $y$ is **finite** (that is, defined) [slide 18]

### 2.9 Graph of a function and the vertical line test
- The graph of $y=f(x)$ is the set of points $(x,y)$ that satisfy $y=f(x)$ [slide 16]
- A line drawn parallel to the y-axis never cuts the graph of a function at more than one point. This is the **vertical line test** [slide 16]
- A horizontal line *can* cut the graph at several points. In the slide's figure, the horizontal dashed line at height $y$ meets the curve at several $x$ values, while the vertical line at $x_1$ meets it only once. So many-one is allowed [slide 16]
![Slide 16: graph of y=f(x). The vertical dashed line at x₁ meets the curve once; the horizontal dashed line at height y meets it at several points](slides/p16.jpg)

- Examples on slide 17: only graph (b), which is checked, is a function. The C-shaped parabola (a), the S-curve (c) and the ellipse (d) are each cut twice by the orange vertical line [slide 17]

![Slide 17: vertical-line test on four curves. Only (b) passes; the orange dashed lines cut (a), (c) and (d) twice](slides/p17.jpg)

### 2.10 Open and closed intervals (starred "**SN")
- **Open interval:** the boundary values are *not* included. Written with round brackets [slide 19]
- **Closed interval:** the boundary values *are* included. Written with square brackets [slide 19]
- $x\in(a,b)$: $x$ lies between $a$ and $b$ but cannot equal $a$ or $b$ [slide 19]
- $x\in(a,b]$: $x\neq a$, but $x$ can equal $b$. The bracket is open at $a$ and closed at $b$ (half-open) [slide 19]
- $\pm\infty$ always takes a round bracket because infinity is not a number that can be included. Handwritten note: "open interval, $-\infty$ & $+\infty$ not included" [slide 18]

### 2.11 Classification of standard functions of a real variable
- **Algebraic** [slide 20]
  - Polynomial
  - Rational
  - Irrational
  - Piecewise, which includes modulus, signum, greatest integer, fractional part and least integer functions
- **Transcendental** [slide 20]
  - Trigonometric
  - Exponential
  - Logarithmic (the inverse of exponential)
  - Inverse trigonometric curves

### 2.12 Polynomial functions
- $y=f(x)=a_0x^n+a_1x^{n-1}+\dots+a_n$, where the $a_i$ are real constants and $n$ is a non-negative integer. The **degree** is $n$, the highest power of $x$ (handwritten note) [slide 21]
- Example: $x^3+4x^2+3x+2$ is a polynomial of degree 3 [slide 21]
- All polynomial functions are algebraic functions, but not every algebraic function is a polynomial [slide 21]

#### Straight lines (degree 1)
- $y=x$ is the **identity function**. It makes a $45^\circ$ angle with the x-axis, so its slope is $\tan45^\circ=1$ [slide 22]
- $y=mx$: $m$ is the slope, the tan of the angle the line makes with the x-axis. With $m=1$, it passes through the origin [slide 22]
- **Slope-intercept form** $y=mx+c$: $c$ is the y-intercept (the line passes through $(0,c)$). The point where the line meets the x-axis is the x-intercept [slide 22]
- Handwritten label: "y-intercept **or** intercept", i.e. when a question just says "intercept" it usually means the y-intercept $c$ [slide 22]
- **Negative slope:** when the angle with the x-axis is greater than $90^\circ$, $m=\tan\theta<0$. The slide's figure shows a line with negative slope and positive intercept $c$ [slide 22]
- **Positive slope:** when $\theta<90^\circ$, $m=\tan\theta>0$. The figure shows a line with positive slope and positive intercept $c$; the angle is marked $\tan^{-1}m$ [slide 24]

![Slide 22: identity line y=x at 45° (slope 1), and a line with negative slope m=tanθ, y-intercept c at (0,c), and the x-intercept marked](slides/p22.jpg)

- **Three forms of a straight line** [slide 23]:
  1. Slope-intercept: $y=mx+c$, where $m=\tan\theta$ and $c$ is the y-intercept.
  2. Slope-point: slope $m$, through $(x_0,y_0)$: $y-y_0=m(x-x_0)$.
  3. Two-point: through $(x_1,y_1)$ and $(x_2,y_2)$, slope $m=\dfrac{y_2-y_1}{x_2-x_1}$, so $y-y_1=\dfrac{y_2-y_1}{x_2-x_1}(x-x_1)$.

#### Even powers: $y=ax^2$ (same shape for $ax^4, ax^6,\dots$)
- For $a>0$ the curve opens upward with its vertex at the origin. For $a<0$ it opens downward [slide 24]
- A larger $a$ gives a narrower curve: with $a_2>a_1$, $y=a_2x^2$ lies inside $y=a_1x^2$ [slide 24]

![Slide 24: positive-slope line (θ<90°, m>0), and parabolas y=ax² showing a>0 opening up, a<0 opening down, and the larger coefficient a₂ giving the narrower curve](slides/p24.jpg)

- **$x^2$ versus $x^4$:** both pass through $(0,0)$ and $(\pm1,1)$. For $0<x<1$, $x^4<x^2$, so $x^4$ is flatter near the origin. For $x>1$, $x^4>x^2$, so $x^4$ rises more steeply. The same holds for negative $x$ by symmetry [slide 25]

![Slide 25: y=x² vs y=x⁴. They cross at x=±1; x⁴ lies below x² for 0<|x|<1 and above it for |x|>1](slides/p25.jpg)

#### Odd powers: $y=ax^3$ (same shape for $ax^5, ax^7,\dots$)
- The curve lies in the 1st and 3rd quadrants. Teacher's note: "symmetrical in 1st & 3rd quad", "symmetric about line y=x or y=−x" [slide 26]
- Such functions are **odd functions**: $f(-x)=-f(x)$ [slide 26]
- $x^5$ versus $x^3$: $x^5$ is flatter near the origin and steeper beyond $|x|=1$. This is the same pattern as $x^4$ versus $x^2$ [slide 26]

![Slide 26: y=x³ and y=x⁵ lie in the 1st and 3rd quadrants (odd functions, f(−x)=−f(x)); x⁵ is flatter near 0 and steeper beyond |x|=1](slides/p26.jpg)

#### Constant function
- $y=c$ is a horizontal line. It is a polynomial of degree 0 [slide 27]
- It is a **many-one function**: many inputs give the same output [slide 27]
- Key handwritten rule: "functions allow many-one mapping but not one-many mapping" [slide 27]

### 2.13 Sketching a polynomial from its roots
- Roots are the values where $y=0$. For a factored polynomial, read the roots straight from the factors [slide 28]
- Find the sign of $y$ in one region, for example $x<0$, by checking the sign of each factor. Then move across the roots [slides 28, 30, 31]
- **Order (multiplicity) rule** [slide 29]:
  - $(x-1)$: $x=1$ is a root of order 1. $(x-3)^2$: $x=3$ is a root of order 2.
  - At every root of **odd** order, the function **changes sign** (crosses the x-axis).
  - At a root of **even** order, the function **does not change sign** (it touches the x-axis and turns back).

![Slide 29: graph of y=x(x−1)(x−2) with roots 0,1,2, and the rule that odd-order roots cause a sign change while even-order roots do not](slides/p29.jpg)

- Worked sketches appear in section 6 [slides 28-31]

### 2.14 Rational functions: the rectangular hyperbola
- $y=a/x$, or $xy=a$, with the same shape for $a/x^3, a/x^5,\dots$ [slide 32]
- $y\propto 1/x$: as $x$ increases, $y$ decreases [slide 32]
- Since $xy=a$ with $a>0$: if $x>0$ then $y>0$ (1st quadrant), and if $x<0$ then $y<0$ (3rd quadrant) [slide 32]
- The curve passes through $(\sqrt a,\sqrt a)$ and $(-\sqrt a,-\sqrt a)$ [slide 32]
- Domain $=R-\{0\}$. Slide: range $(-\infty,\infty)$; see the trap in section 7 [slide 32]

![Slide 32: rectangular hyperbola xy=a in the 1st and 3rd quadrants through (±√a, ±√a); domain R−{0}](slides/p32.jpg)

- **$1/x$ versus $1/x^3$:** both pass through $(1,1)$ and $(-1,-1)$. For $|x|<1$, $1/x^3$ is larger in magnitude (closer to the y-axis). For $|x|>1$ it is smaller (closer to the x-axis) [slide 33]

![Slide 33: 1/x (black) and 1/x³ (pink) crossing at (1,1) and (−1,−1); 1/x³ hugs the axes more closely](slides/p33.jpg)

### 2.15 $y=a/x^2$ (same shape for $a/x^4, a/x^6,\dots$)
- $f(-x)=\dfrac{a}{(-x)^2}=\dfrac{a}{x^2}=f(x)$, so this is an **even function**, symmetric about the y-axis. Both branches lie above the x-axis (for $a>0$) [slide 34]
- $1/x^2$ versus $1/x^4$: they meet at $x=\pm1$ (value 1). Handwritten note: "as power ↑, value of function for $x<1$ ↑, value for $x>1$ ↓" (meaning $|x|<1$ and $|x|>1$) [slide 34]

![Slide 34: 1/x² (red) and 1/x⁴ (blue), even functions symmetric about the y-axis, crossing at x=±1](slides/p34.jpg)

### 2.16 Irrational functions: square root, cube root and inverses
- $y=ax^{1/2}$, with the same shape for $ax^{1/4}, ax^{1/6},\dots$ [slide 35]
- Handwritten note: the square root and other even roots ($1/4$, $1/6$, $1/8$ powers) are defined only for $x>0$ (strictly, $x\ge 0$; slide 36 writes the domain as $[0,\infty)$) [slides 35, 36]
- The square root is the inverse of the square function: $2^2=4 \Rightarrow \sqrt4=2$, and $5^2=25\Rightarrow\sqrt{25}=5$ [slide 35]
- $\sqrt x$ is the reflection of $x^2$ about the line $y=x$. All three curves $x^2$, $x$, $\sqrt x$ pass through $(1,1)$. For $0<x<1$, $\sqrt x > x > x^2$; for $x>1$ the order reverses [slide 35]
- The slide's handwritten wording is "square root or reciprocal of even power $\tfrac14,\tfrac16,\tfrac18$ are always defined for $x>0$; domain: $x>0$". "Reciprocal of even power" means exponents of the form $1/(\text{even number})$ [slide 35]

![Slide 35: y=x², y=x (dashed) and y=√x meeting at (1,1); √x is the reflection of x² about y=x](slides/p35.jpg)
- **Inverse of a function** [slide 36]:
  - Inverting a many-one map gives a one-many map, which is not a function. So a many-one function has no inverse.
  - To get an inverse, first **restrict the domain** of the original function so that it becomes one-to-one. Example: take $y=x^2$ only on $[0,\infty)$, i.e. $x\ge0$.
  - Graphically, rotate the graph of $x^2$ (for $x\ge 0$) anticlockwise by $90^\circ$ and then flip it about the y-axis. This gives $y=\sqrt x$.

![Slide 36: restricting y=x² to x≥0 so it becomes one-one, then rotate 90° ACW and flip about the y-axis to get y=√x; many-one has no inverse](slides/p36.jpg)

- **Cube root** $f(x)=x^{1/3}$: $x^3$ is already one-one, so its inverse (the cube root) exists for all real $x$ without any restriction. $x^3$, $x$ and $x^{1/3}$ all pass through $(-1,-1)$, $(0,0)$ and $(1,1)$ [slide 37]
- The right panel of slide 37 repeats $x^2$, $x$, $x^{1/2}$ for $x\ge0$ [slide 37]

![Slide 37: x³, x and x^(1/3) through (−1,−1), (0,0), (1,1) ("already one-one", inverse = cube root); right panel x², x, x^(1/2) for x≥0](slides/p37.jpg)

### 2.17 Piecewise functions
#### Modulus function
- $|x| = \begin{cases}-x, & x<0\\ 0, & x=0\\ x, & x>0\end{cases}$ [slide 38]
- Taking the modulus gives the positive value, the magnitude. Handwritten: $|-3|=3=-(-3)$, $|-6|=6=-(-6)$, $|3|=3$, $|6|=6$. So for $x<0$, $|x|=-x$, and for $x>0$, $|x|=x$ [slide 38]
- The graph is a V. For $x<0$ it is $y=-x$, with slope $\tan135^\circ=-1$. For $x>0$ it is $y=x$, with slope $\tan45^\circ=1$. It is **many-one** (a horizontal line cuts it twice) [slide 38]

![Slide 38: V-shaped graph of |x|: y=−x (slope −1) for x<0 and y=x (slope 1) for x>0; a horizontal line cuts it twice, so it is many-one](slides/p38.jpg)

#### Signum function
- $\text{sgn}(x)=\dfrac{|x|}{x}$ for $x\ne0$, and $0$ for $x=0$. That is, $\text{sgn}(x)=1$ for $x>0$, $-1$ for $x<0$, and $0$ at $x=0$ [slide 39]
- On the graph, the levels $+1$ and $-1$ have hollow circles at $x=0$ (handwritten: "x = 0 is **not** included"). The single filled dot is at the origin ($y=0$ at $x=0$) [slide 39]

![Slide 39: signum function: +1 for x>0, −1 for x<0, hollow circles at x=0, filled dot at the origin](slides/p39.jpg)

#### Modulus equations and inequalities
- Solved on slides 40-42; see section 6. The core idea is to split $|u|$ into the two cases $u$ and $-u$, or to read the answer from the V-graph [slides 40-42]

![Slide 42: graph of |x−1| with vertex at x=1; the band 1≤|x−1|≤3 picks out x∈[−2,0]∪[2,4]](slides/p42.png)

### 2.18 Quadratic expression (starred "**SN" on both slides)
- $f(x)=ax^2+bx+c$. Roots: $f(x)=0$, given by the **quadratic formula** $x=\dfrac{-b\pm\sqrt{b^2-4ac}}{2a}$ [slide 43]
- Discriminant (slide writes $D=\sqrt{b^2-4ac}$; the usual convention is $D=b^2-4ac$, and the sign tests are the same either way) [slide 43]:
  - $D>0$, i.e. $b^2>4ac$: real and distinct roots.
  - $D=0$, i.e. $b^2=4ac$: real and equal roots.
  - $D<0$, i.e. $b^2<4ac$: complex roots, no real roots.
- $a>0$: "concave upward" (opens up). $a<0$: "convex downwards" (opens down) [slide 43]
- **Six cases** [slide 44]:
  - $D>0$: cuts the x-axis at two points $\alpha,\beta$.
  - $D=0$: touches the x-axis at one point $\alpha$.
  - $D<0$: never cuts the x-axis, no real roots. The whole curve is above the axis if $a>0$ and below it if $a<0$.

![Slide 44: the six parabola cases. D>0 crosses at α, β; D=0 touches at α; D<0 never cuts the x-axis; each shown for a>0 and a<0](slides/p44.jpg)

### 2.19 Greatest integer (floor), least integer (ceiling) and fractional part
- **Greatest integer function (GIF), or floor** $\lfloor x\rfloor$: for non-integer $x$ it is the immediately previous integer, and for integer $x$ it is $x$ itself [slide 45]
  - $\lfloor 2.3\rfloor=2$, $\lfloor 2\rfloor=2$, $\lfloor -2.3\rfloor=-3$. Handwritten: also written $[2.3]=2$ [slide 45]
  - The graph is a **staircase**: each step includes its left end (filled) and excludes its right end (hollow circle) [slide 45]

![Slide 45: floor (greatest integer) function as a staircase, each step closed at the left and open (hollow circle) at the right](slides/p45.jpg)

- **Least integer function, or ceiling** $\lceil x\rceil$: the smallest integer not smaller than $x$ [slide 46]
  - $\lceil 9\rceil=9$, $\lceil1.006\rceil=2$, $\lceil\sqrt{19}\rceil=5$ (since $\sqrt{19}\approx4.36$) [slide 46]
  - $\lceil x\rceil$ is the unique integer with $\lceil x\rceil-1<x\le\lceil x\rceil$ [slide 46]
  - Link to the floor: $\lceil x\rceil=-\lfloor -x\rfloor$. Handwritten check: $\lceil3.5\rceil=-\lfloor-3.5\rfloor=-(-4)=4$ [slide 46]
  - The graph (labelled $y=[x]$ on the slide) is a staircase with each step open at the left end (hollow circle) and closed at the right. For example, $y=0$ on $(-1,0]$ and $y=1$ on $(0,1]$ [slide 47]

![Slide 47: ceiling (least integer) function as a staircase, each step open (hollow circle) at the left end and closed at the right; e.g. y=0 on (−1,0]](slides/p47.jpg)

- **Fractional part** $\{x\}=x-[x]$, where $[x]$ is the floor [slide 48]
  - Piecewise: $x+2$ on $-2\le x<-1$ (where $[x]=-2$); $x+1$ on $-1\le x<0$ ($[x]=-1$); $x$ on $0\le x<1$ ($[x]=0$); $x-1$ on $1\le x<2$ ($[x]=1$); and so on. The graph also shows the next piece, $y=x-2$ on $2\le x<3$ [slide 48]
  - At every integer, $\{x\}=0$. Range $=[0,1)$, and 1 is never reached (hollow circles at height 1). The graph is a **periodic** sawtooth (period 1, added) [slide 48]

![Slide 48: fractional part {x}=x−[x] as a periodic sawtooth of unit-slope segments y=x+2, x+1, x, x−1, …; value 0 at integers, 1 never reached](slides/p48.jpg)

## 3. Definitions

- **Variable:** a mathematical symbol that represents a mathematical object, such as a number, vector, function, set or element of a set [slide 3]
- **Real variable:** $x$ that can take all real values, $-\infty<x<\infty$ [slide 3]
- **Vector variable:** $\vec r=x\hat i+y\hat j+z\hat k$ with $x,y,z$ real, a 3-D vector [slide 3]
- **Complex variable:** $z=x+iy$ with $x,y$ real [slide 3]
- **Set:** a well-defined collection of distinct objects [slide 4]
- **Element / belongs to ($\in$):** $x\in A$ means $x$ is a member of $A$; $x\notin A$ means it is not [slide 5]
- **Roster form:** elements listed inside $\{\ \}$, separated by commas [slide 6]
- **Set-builder form:** $A=\{x: P(x)\}$, the set of all $x$ having property $P$ [slide 6]
- **Null (empty) set** $\phi$ or $\{\}$: the set with no element [slide 7]
- **Subset:** $A\subset B$ if every element of $A$ is in $B$ [slide 7]
- **Ordered pair** $(a,b)$: a pair in which order matters; $a$ is the first coordinate and $b$ the second [slide 8]
- **Cartesian product** $A\times B$: the set of all ordered pairs $(a,b)$ with $a\in A$, $b\in B$ [slide 9]
- **Relation** from $A$ to $B$: any subset of $A\times B$ [slide 10]
- **Domain / range of a relation:** the sets of first and second coordinates of its pairs [slide 11]
- **Function** $f: D\to Y$: a rule assigning to each $x\in D$ a unique $f(x)\in Y$ [slide 14]
- **Independent variable:** the input $x$ of $f$. **Dependent variable:** the output $y=f(x)$ [slides 12, 13]
- **Domain** of $f$: the set $D$, i.e. the values of $x$ for which $f(x)$ is finite (defined) [slides 15, 18]
- **Co-domain** of $f$: the set $Y$ [slide 15]
- **Range** $R_f$: $\{f(x): x\in D\}$, always a subset of the co-domain [slide 15]
- **Graph of $f$:** the set of points $(x,y)$ satisfying $y=f(x)$ [slide 16]
- **Open interval** $(a,b)$: endpoints excluded, round brackets [slide 19]
- **Closed interval** $[a,b]$: endpoints included, square brackets [slide 19]
- **Polynomial function of degree $n$:** $a_0x^n+a_1x^{n-1}+\dots+a_n$, with real $a_i$ and non-negative integer $n$. The degree is the highest power of $x$ [slide 21]
- **Identity function:** $y=x$ [slide 22]
- **Slope** $m$: the tan of the angle the line makes with the positive x-axis, $m=\tan\theta$ [slides 22, 23]
- **y-intercept** $c$: where the line cuts the y-axis, the point $(0,c)$. **x-intercept:** where it cuts the x-axis [slide 22]
- **Odd function:** $f(-x)=-f(x)$ [slide 26]
- **Even function:** $f(-x)=f(x)$, symmetric about the y-axis [slide 34]
- **Constant function:** $y=c$, a polynomial of degree 0 [slide 27]
- **Many-one function:** multiple inputs give the same output [slide 27]
- **One-one (one-to-one) function:** distinct inputs give distinct outputs. Required for an inverse to exist [slides 36, 37]
- **Root of order $k$:** a root coming from a factor $(x-r)^k$. Example: $(x-3)^2$ gives $x=3$ as a root of order 2 [slide 29]
- **Rectangular hyperbola:** $xy=a$, i.e. $y=a/x$ [slide 32]
- **Inverse function:** the function that undoes $f$ (e.g. $\sqrt x$ for $x^2$ on $x\ge0$, and $\sqrt[3]{x}$ for $x^3$). It exists only if $f$ is one-one [slides 35-37]
- **Modulus** $|x|$: $x$ for $x>0$, $0$ for $x=0$, $-x$ for $x<0$, i.e. the magnitude [slide 38]
- **Signum** $\text{sgn}(x)$: $1$, $0$, $-1$ for $x>0$, $x=0$, $x<0$; equals $|x|/x$ for $x\ne0$ [slide 39]
- **Discriminant:** the quantity $b^2-4ac$ (slide writes $D=\sqrt{b^2-4ac}$), which decides the nature of the roots of $ax^2+bx+c$ [slide 43]
- **Greatest integer / floor function** $\lfloor x\rfloor$ (also written $[x]$): the greatest integer $\le x$ [slide 45]
- **Least integer / ceiling function** $\lceil x\rceil$: the smallest integer not smaller than $x$ [slide 46]
- **Fractional part** $\{x\}$: $x-[x]$ [slide 48]
- **Algebraic functions:** polynomial, rational, irrational, piecewise. **Transcendental functions:** trigonometric, exponential, logarithmic, inverse trigonometric [slide 20]

## 4. Formulas

| Formula | Meaning of symbols | Conditions / when valid | Source |
|---|---|---|---|
| Number of subsets $=2^n$ | $n$ = number of elements of the set | Finite set; includes $\phi$ and the set itself | [slide 7] |
| $A\subset B\iff[x\in A\Rightarrow x\in B]$ | Subset criterion | Any sets | [slide 7] |
| $A\times B=\{(a,b): a\in A,\ b\in B\}$ | Cartesian product | $A\times B\ne B\times A$ in general | [slide 9] |
| $n(A\times B)=pq$ | $p=n(A)$, $q=n(B)$ | Finite sets | [slide 9] |
| $R\subset A\times B$ | Relation from $A$ to $B$ | $A,B$ non-empty | [slide 10] |
| Number of relations $A\to B$ $=2^{mn}$ | $m=n(A)$, $n=n(B)$ | Finite sets | [slide 11] |
| $R=A\times B\Rightarrow \text{Dom}R=A,\ \text{Range}R=B$ | | | [slide 11] |
| $B=R[A]$ | $A=\text{dom}R$, $B=\text{ran}R$ | Notation | [slide 11] |
| $y=f(x)$ | $y$ dependent, $x$ independent | | [slide 12] |
| $R_f=\{f(x):x\in D\}\subseteq Y$ | Range of $f: D\to Y$ | | [slide 15] |
| $y=a_0x^n+a_1x^{n-1}+\dots+a_n$ | Polynomial of degree $n$ | $a_i$ real, $n$ a non-negative integer | [slide 21] |
| $y=x$ | Identity function, slope $\tan45^\circ=1$ | | [slide 22] |
| $y=mx+c$, $m=\tan\theta$ | Slope-intercept form; $\theta$ = angle with x-axis; $c$ = y-intercept | $\theta<90^\circ\Rightarrow m>0$; $\theta>90^\circ\Rightarrow m<0$ | [slides 22-24] |
| $y-y_0=m(x-x_0)$ | Slope-point form | Line of slope $m$ through $(x_0,y_0)$ | [slide 23] |
| $m=\dfrac{y_2-y_1}{x_2-x_1}$, $\ y-y_1=\dfrac{y_2-y_1}{x_2-x_1}(x-x_1)$ | Two-point form | $x_1\ne x_2$ | [slide 23] |
| x-intercept of $y=mx+c$ is $-c/m$ (added) | Set $y=0$ | $m\ne0$ | [slide 22] (added) |
| $f(-x)=-f(x)$ | Odd function (e.g. $x^3, x^5$) | | [slide 26] |
| $f(-x)=f(x)$ | Even function (e.g. $a/x^2$, $x^2$) | | [slide 34] |
| $x^4<x^2$ for $0<x<1$; $x^4>x^2$ for $x>1$ | Comparing powers | Also for $|x|$ | [slide 25] |
| $xy=a$, i.e. $y=a/x$ | Rectangular hyperbola | Domain $R-\{0\}$; passes through $(\pm\sqrt a,\pm\sqrt a)$ for $a>0$ | [slide 32] |
| $|x|=\begin{cases}-x&x<0\\0&x=0\\x&x>0\end{cases}$ | Modulus | | [slides 38, 39] |
| $\text{sgn}(x)=\dfrac{|x|}{x}\ (x\ne0)$, $=0$ at $x=0$; i.e. $1,\ 0,\ -1$ | Signum | | [slide 39] |
| $|x|<a\iff -a<x<a$ | Modulus inequality | $a>0$ | [slides 40, 41] |
| $|x|=a\iff x=\pm a$; $|x|=-a$ has no solution | Modulus equation | $a>0$ | [slide 40] |
| $|x-1|\ge1\iff x\le0$ or $x\ge2$ | Example of $|u|\ge a\iff u\le -a$ or $u\ge a$ | $a>0$ | [slide 41] |
| $x=\dfrac{-b\pm\sqrt{b^2-4ac}}{2a}$ | Quadratic formula, roots of $ax^2+bx+c=0$ | $a\ne0$ | [slide 43] |
| $D=b^2-4ac$ (slide: $\sqrt{b^2-4ac}$); $D>0$ real distinct, $D=0$ real equal, $D<0$ complex | Discriminant | | [slide 43] |
| $a>0$: opens up; $a<0$: opens down | Shape of a parabola | | [slides 43, 44] |
| $\lfloor x\rfloor$ = previous integer ($x\notin\mathbb Z$), $=x$ ($x\in\mathbb Z$) | Floor / GIF | | [slide 45] |
| $\lceil x\rceil-1<x\le\lceil x\rceil$ | Ceiling characterisation | | [slide 46] |
| $\lceil x\rceil=-\lfloor -x\rfloor$ | Ceiling-floor relation | | [slide 46] |
| $\{x\}=x-[x]$, range $[0,1)$ | Fractional part | $\{x\}=0$ at integers; periodic | [slide 48] |
| $x\in(a,b)$: $a<x<b$; $x\in(a,b]$: $a<x\le b$; $x\in[a,b]$: $a\le x\le b$ | Interval notation | $\pm\infty$ always open | [slides 18, 19] |

## 5. Derivations

### 5.1 Number of relations from A to B is $2^{mn}$ [slide 11]
1. $A$ has $m$ elements and $B$ has $n$, so $A\times B$ has $mn$ ordered pairs [slides 9, 11]
2. A relation is any subset of $A\times B$ [slide 10]
3. A set with $mn$ elements has $2^{mn}$ subsets [slide 7]
4. So there are $2^{mn}$ relations. Handwritten: "cartesian product has mn ordered pairs; subset $=2^{mn}$" [slide 11]

### 5.2 $a/x^2$ is even [slide 34]
$$f(-x)=\frac{a}{(-x)^2}=\frac{a}{x^2}=f(x)\Rightarrow \text{even function, symmetric about the y-axis}$$

### 5.3 Ceiling from floor, example [slide 46]
$$\lceil3.5\rceil=-\lfloor-3.5\rfloor=-(-4)=4$$

### 5.4 Fractional-part pieces [slide 48]
- On $k\le x<k+1$ (integer $k$), $[x]=k$, so $\{x\}=x-k$ [slide 48]
- $k=-2$: $x+2$. $k=-1$: $x+1$. $k=0$: $x$. $k=1$: $x-1$. Each piece rises from 0 toward 1 without reaching it, so the range is $[0,1)$ [slide 48]

### 5.5 Inverse of $x^2$ [slides 35, 36]
1. $y=x^2$ is many-one on $R$ ($2^2=(-2)^2=4$). Its "inverse" would be one-many, which is not a function [slide 36]
2. Restrict the domain to $[0,\infty)$, where $x^2$ is one-one [slide 36]
3. Rotate the graph $90^\circ$ anticlockwise and flip it about the y-axis. Equivalently, reflect it about $y=x$. This gives $y=\sqrt x$ [slides 35, 36]
4. $x^3$ needs no restriction, since it is already one-one. Its inverse is $x^{1/3}$ [slide 37]

## 6. Worked examples and solved questions

### Ex 1. Set-builder to roster [slide 6]
- **Q:** $A=\{x\in N;\ x\le8\}$ in roster form.
- **Solution:** natural numbers up to 8: $A=\{1,2,3,4,5,6,7,8\}$.
- **Idea:** converting between the two representations of a set.

### Ex 2. Null set [slide 7]
- **Q:** $\{x: x\in N,\ 4<x<5\}$.
- **Answer:** $\phi$, since no natural number lies strictly between 4 and 5.

### Ex 3. Cartesian product [slide 9]
- **Q:** $A=\{1,2,3\}$, $B=\{4,5\}$; find $A\times B$.
- **Answer:** $\{(1,4),(1,5),(2,4),(2,5),(3,4),(3,5)\}$, which has $3\times2=6$ elements.

### Ex 4. Relation as a subset [slide 10]
- **Q:** $A=\{1,2\}$, $B=\{3\}$.
- **Solution:** $A\times B=\{(1,3),(2,3)\}$. One relation is $R=\{(1,3)\}$. By the $2^{mn}$ rule there are $2^{2}=4$ relations in total: $\phi$, $\{(1,3)\}$, $\{(2,3)\}$, $\{(1,3),(2,3)\}$ (count added).

### Ex 5. Domain and range of relations [slide 11]
- With $A=\{1,2,3\}$, $B=\{4,5\}$ and $A\times B$ as in Ex 3:
  - $R_1=\{(1,4),(2,5),(3,4)\}$: domain $\{1,2,3\}$, range $\{4,5\}$.
  - $R_2=\{(1,4),(2,4)\}$: domain $\{1,2\}$, range $\{4\}$.
- **Idea:** domain and range are the coordinates that actually occur, not the whole of $A$ and $B$.

### Ex 6. Relation or function? [slide 14]
- $R=\{(1,4),(1,5),(2,5)\}$ is not a function, because 1 has two images.
- $f=\{(1,4),(2,5)\}$ and $f=\{(1,5),(2,5)\}$ are functions; the second is many-one.

### Ex 7. Domain, co-domain, range [slide 15]
- $f:\{1,2\}\to\{4,5\}$ with $1\mapsto5$, $2\mapsto5$. Domain $\{1,2\}$, co-domain $\{4,5\}$, range $\{5\}$.

![Slide 15: domain {1,2}, co-domain {4,5}, range {5}. The range is only the images actually hit](slides/p15.jpg)

### Ex 8. Which graphs represent a function? [slide 17]
- **Answer:** only (b), which the teacher ticked. (a) a sideways parabola, (c) an S-curve and (d) an ellipse each have a vertical line that cuts them twice.
- **Idea:** the vertical line test.

### Ex 9. Domain and range of given functions [slide 18]
**(A) $f(x)=\dfrac{1}{x+3}-5$**
- The denominator must be non-zero: $x\ne-3$, so domain $=R-\{-3\}$ [slide 18]
- Slide writes range $=(-\infty,\infty)$, "open interval, $-\infty$ & $+\infty$ not included" [slide 18]
- (added correction) $\dfrac1{x+3}$ never equals 0, so $f(x)$ never equals $-5$. The true range is $R-\{-5\}$. See section 7.

**(B) $F(x)=\sqrt{5x+10}$**
- Need $5x+10\ge0 \Rightarrow 5x\ge-10\Rightarrow x\ge-2$. Domain $[-2,\infty)$ [slide 18]
- Range: $[0,\infty)$, "closed interval, '0' is included" [slide 18]

**(C) $g(x)=\sqrt{x^2-3x}$**
- Need $x^2-3x\ge0\Rightarrow x(x-3)\ge0$ [slide 18]
- Case 1: $x\ge0$ and $x\ge3$, i.e. $x\ge3$. Case 2: $x\le0$ and $x\le3$, i.e. $x\le0$ [slide 18]
- Domain $=(-\infty,0]\cup[3,\infty)=R-(0,3)$; range $=[0,\infty)$ [slide 18]
- **Idea:** under a square root the expression must be $\ge0$; in a denominator it must be $\ne0$.

![Slide 18: domain and range of 1/(x+3)−5, √(5x+10) and √(x²−3x), with the open/closed interval notes](slides/p18.jpg)

![Slide 28: "Test yourself!": y=x+1 (green) drawn parallel to y=x (dashed), cutting the y-axis at 1; start of the sign analysis for y=x(x−1)(x−2)](slides/p28.jpg)

### Ex 10. Sketch $y=x+1$ [slide 28]
- Compare with $y=mx+c$: $m=1$ (slope), so $\theta=45^\circ$; $c=1$ is the intercept.
- The line is parallel to $y=x$ (dashed), shifted up by 1, and cuts the y-axis at 1. Its x-intercept is $-1$ (added) [slide 28]

### Ex 11. Sketch $y=x(x-1)(x-2)$ [slides 28, 29]
1. Roots ($y=0$): $x=0,1,2$ [slide 28]
2. For $x<0$: $x<0$, $(x-1)<0$, $(x-2)<0$, so $y<0$ [slide 28]
3. All roots are of order 1 (odd), so the sign changes at each one: $y>0$ on $(0,1)$, $y<0$ on $(1,2)$, $y>0$ for $x>2$ (sign list added; matches the drawn curve) [slide 29]
4. The curve rises from $-\infty$, crosses at 0, has a hump between 0 and 1, crosses at 1, dips between 1 and 2, crosses at 2 and rises to $+\infty$ [slide 29]

### Ex 12. Sketch $y=x(x-1)^2(x-2)(x-3)$ [slide 30]
1. Roots: $0,1,2,3$. $x=1$ has order 2 (even); the others have order 1 [slide 30]
2. For $x<0$: $x<0$, $(x-1)^2>0$, $(x-2)<0$, $(x-3)<0$, so $y<0$ [slide 30]
3. The sign changes at 0 (now $+$), **not** at 1 (the curve touches the axis and goes back up), changes at 2 ($-$) and at 3 ($+$) [slide 30]
4. Shape: from below, cross at 0, hump, touch at 1, hump, cross at 2, dip, cross at 3, then rise steeply [slide 30]

![Slide 30: y=x(x−1)²(x−2)(x−3). The curve crosses at 0, 2, 3 and only touches at the double root x=1](slides/p30.png)

### Ex 13. Sketch $y=(x-3)^3(x+2)^5(x+1)^4$ [slide 31]
1. Roots: $-1$ (order 4, even), $-2$ (order 5, odd), $3$ (order 3, odd). Sign changes only at $-2$ and $3$ [slide 31]
2. For $x<-2$: $(x-3)^3<0$, $(x+2)^5<0$, $(x+1)^4>0$, so $y>0$ [slide 31]
3. Then: $y<0$ on $(-2,-1)$; it touches 0 at $-1$ without changing sign; $y<0$ on $(-1,3)$; $y>0$ for $x>3$ (added sign list, matching the drawn curve) [slide 31]

![Slide 31: y=(x−3)³(x+2)⁵(x+1)⁴. The curve crosses at −2 and 3 (odd order) and only touches at −1 (even order)](slides/p31.png)

### Ex 14. Modulus equations and inequalities [slide 40]
1. $|x|=5$: $x=5$ and $x=-5$.
2. $|x|=-5$: **no solution**, since a modulus is never negative.
3. $|x|<5$: the slide labels this the "mathematical" method (as opposed to reading the graph). Work it out by cases: $x<5$, and $-x<5$. Multiplying the second by $-1$ flips the sign, giving $x>-5$. Solution: $-5<x<5$, i.e. $x\in(-5,5)$. On the graph, the V lies below height 5 exactly for $-5<x<5$ (green shaded box).

![Slide 40: |x|=5, |x|=−5 (no solution) and |x|<5 solved algebraically and on the V-graph; the shaded box marks −5<x<5](slides/p40.jpg)

### Ex 15. $|x-3|<5$ [slide 41]
- Case $+$: $x-3<5\Rightarrow x<8$. Case $-$: $-(x-3)<5\Rightarrow x-3>-5\Rightarrow x>-2$.
- Answer: $-2<x<8$, i.e. $x\in(-2,8)$.

### Ex 16. $1\le|x-1|\le3$ [slides 41, 42]
1. Split into $|x-1|\ge1$ and $|x-1|\le3$ [slide 41]
2. $|x-1|\ge1$: $x-1\ge1\Rightarrow x\ge2$; or $-(x-1)\ge1\Rightarrow x-1\le-1\Rightarrow x\le0$. Gives $(-\infty,0]\cup[2,\infty)$ [slide 41]
3. $|x-1|\le3$: $x-1\le3\Rightarrow x\le4$; and $-(x-1)\le3\Rightarrow x-1\ge-3\Rightarrow x\ge-2$. Gives $[-2,4]$ [slide 41]
4. Common region (intersection): $[-2,0]\cup[2,4]$ [slide 41]
5. Graph check: the V of $|x-1|$ has its vertex at $x=1$. The horizontal lines at 1 and 3 cut it at $x=0,2$ and $x=-2,4$. The parts of the V between the two lines are $[-2,0]$ and $[2,4]$ [slide 42]

### Ex 17. Floor and ceiling values [slides 45, 46]
- $\lfloor2.3\rfloor=2$, $\lfloor2\rfloor=2$, $\lfloor-2.3\rfloor=-3$ [slide 45]
- $\lceil9\rceil=9$, $\lceil1.006\rceil=2$, $\lceil\sqrt{19}\rceil=5$, $\lceil3.5\rceil=4$ [slide 46]

## 7. Traps and common mistakes

- **Floor of a negative number:** $\lfloor-2.3\rfloor=-3$, **not** $-2$. Take the integer just below, which is more negative [slide 45]
- **Ordered pairs:** $(a,b)\ne(b,a)$, "ordering is important", and $A\times B\ne B\times A$ [slides 8, 9]
- **Roster form:** order does not matter, and repeated elements count only once. $\{1,1,2,3\}=\{1,2,3\}$ [slide 6]
- **Do not forget $\phi$ and the set itself** when counting subsets ($2^n$ includes both) [slide 7]
- **One-many is not a function:** one input with two outputs, as in $R=\{(1,4),(1,5),(2,5)\}$, fails. Many-one, as in $\{(1,5),(2,5)\}$, is fine [slides 14, 27]
- **Range ≠ co-domain:** the range contains only the values actually hit [slide 15]
- **Multiplying an inequality by a negative number flips it:** $-x<5\Rightarrow x>-5$ (handwritten: "multiply − on both sides") [slide 40]
- **$|x|=$ negative number has no solution** [slide 40]
- **Endpoints:** $\pm\infty$ always take round brackets. Use a square bracket only when the endpoint value is attained (e.g. 0 is attained by $\sqrt{\ }$, so $[0,\infty)$) [slides 18, 19]
- **Sign change at roots:** a root of even order does **not** change the sign. Do not draw the curve crossing there [slides 29-31]
- **Inverse needs one-one:** a many-one function (like $x^2$ on $R$) has no inverse until you restrict its domain [slide 36]
- **Signum at 0:** the value at 0 is 0. The ends of the $+1$ and $-1$ branches at $x=0$ are hollow [slide 39]
- **Fractional part never reaches 1:** range $[0,1)$ [slide 48]
- **Possible slips on the slides (check these, added):**
  - Slide 18 gives the range of $\frac1{x+3}-5$ as $(-\infty,\infty)$, but $-5$ is never attained. The correct range is $R-\{-5\}$ [slide 18]
  - Slide 32 gives the range of $y=a/x$ as $(-\infty,\infty)$, but $y=0$ is never attained. The correct range is $R-\{0\}$ [slide 32]
  - Slide 26 says $x^3$ is "symmetric about line $y=x$ or $y=-x$". The standard statement is that an odd function is symmetric about the **origin** (point symmetry: rotating $180^\circ$ maps the graph onto itself) [slide 26]
  - Slide 34 is headed "Irrational functions" but shows $a/x^2$, which is a **rational** function. The real irrational functions start on slide 35 [slides 34, 35]
  - Slide 35 writes the domain of even roots as $x>0$. Strictly it is $x\ge0$, since $\sqrt0=0$; slide 36 itself uses $[0,\infty)$ [slides 35, 36]
  - Slide 43 writes $D=\sqrt{b^2-4ac}$. The usual definition is $D=b^2-4ac$. The tests $D>0$, $=0$, $<0$ are meant in terms of $b^2-4ac$, as the slide's "i.e." shows [slide 43]
  - Terminology: slide 43 says "$a<0$ convex downwards". Most calculus books call an upward-opening curve ($a>0$) *convex* or *concave up*, and a downward-opening one ($a<0$) *concave down*. Go by the picture: $a>0$ opens up, $a<0$ opens down [slides 43, 44]
- **Notation clash for $[x]$:** slides 45 and 48 use $[x]$ for the **floor**, while the ceiling slide 47 labels its graph "$y=[x]$" and slide 46 uses $\lceil x\rceil$. In a question, check which function is meant from the definition given [slides 45-48]

## 8. Shortcuts and tricks

- **Count subsets / relations quickly:** subsets of an $n$-set $=2^n$; $|A\times B|=mn$; relations $A\to B=2^{mn}$ [slides 7, 9, 11]
- **Count functions** (added, needed for Assignment Q16): the number of functions from an $m$-set to an $n$-set is $n^m$, since each of the $m$ inputs picks any one of the $n$ outputs [slide 64] (added)
- **Vertical line test:** to decide whether a graph is a function, imagine sliding a vertical line across it [slides 16, 17]
- **Domain checklist:** denominator $\ne0$; expression under an even root $\ge0$ [slide 18]
- **Fast polynomial sketch** [slides 28-31]:
  1. Read the roots and their orders from the factors.
  2. Get the sign in the far-left (or far-right) region.
  3. Sweep across: flip the sign at odd-order roots, keep it at even-order roots.
- **Power comparison:** higher powers are flatter inside $|x|<1$ and steeper outside. All $x^n$ pass through $(1,1)$; even powers also pass through $(-1,1)$ and odd powers through $(-1,-1)$. For $1/x^n$ it is the reverse: higher powers are bigger inside $|x|<1$ and smaller outside [slides 25, 26, 33, 34]
- **Inverse graph:** reflect about $y=x$ (or rotate $90^\circ$ ACW, then flip about the y-axis) [slides 35, 36]
- **Modulus inequalities:** $|u|<a\iff -a<u<a$; $|u|>a\iff u<-a$ or $u>a$; for a band $a\le|u|\le b$, intersect the two results or read it off the V-graph [slides 40-42]
- **Ceiling from floor:** $\lceil x\rceil=-\lfloor-x\rfloor$ [slide 46]
- **Nature of roots at a glance:** sign of $b^2-4ac$; the parabola opens up if $a>0$ [slides 43, 44]
- **Odd or even test:** substitute $-x$. $f(-x)=f(x)$ means even (y-axis symmetry), $f(-x)=-f(x)$ means odd [slides 26, 34]

## 9. Exam guidance

- The teacher starred several topics as "**SN" (see section 15 for the reading): functions (definition) [slide 14], domain, co-domain and range [slide 15], open and closed intervals [slide 19], and the quadratic expression (formula, discriminant and graph cases) [slides 43, 44]. Treat these as must-know [slides 14, 15, 19, 43, 44]
- The Student's Assignment (Q01-Q16) gives GATE-style practice: MCQs on sets and empty sets, domain/range, straight-line equations, concavity of $y=x^4$, roots of a cubic, counting subsets and functions, and numerical-answer questions (Q14: "give the answer up to three decimal places") [slides 49-64]
- These basics (function graphs, domain/range, roots of polynomials) feed directly into the GATE calculus topics listed on slide 2: limits, continuity, differentiability, mean value theorem, Taylor series, maxima/minima, partial derivatives and integrals [slide 2]
- No weightage figures or PYQ years are written on the slides. None in this lecture beyond the above.

## 10. Teacher tips and study advice

- The "**SN" stars mark points the teacher wants specially noted and revised; see sections 9 and 15 [slides 14, 15, 19, 43, 44]
- "Test yourself!" on slide 28 shows the teacher expects students to practise sketching graphs themselves [slide 28]
- Otherwise none in this lecture (no spoken advice; PDF-only).

## 11. Motivation

None in this lecture.

## 12. Student doubts and Q&A

None in this lecture.

## 13. Links to other topics and subjects

- **Builds on:** school set theory, coordinate geometry of lines and parabolas, and quadratic equations [slides 4-11, 22-24, 43]
- **Leads to:** the whole calculus unit: limits, continuity and differentiability (the floor, signum, modulus and fractional part functions are the classic examples of discontinuity and non-differentiability at points such as $x=0$ or at integers); mean value theorem; Taylor series; applications of derivatives (concavity, as in Assignment Q9, and maxima/minima); partial derivatives; single, double and triple integrals [slides 2, 38, 39, 45-48, 57]
- **Complex variables:** $z=x+iy$ is introduced on slide 3, and complex roots appear for $D<0$ [slides 3, 43, 58]
- **Vector calculus:** the vector variable $\vec r=x\hat i+y\hat j+z\hat k$ [slide 3]
- **EE subjects (added context):**
  - Signals and Systems: the signum and step-like functions, odd/even symmetry of signals, the periodic sawtooth (like the fractional part).
  - Control Systems and Networks: polynomial roots and their multiplicity, as in characteristic equations.
  - Power Electronics: piecewise waveforms and the modulus, as in rectified signals.
  - Linear algebra / numerical methods: roots of non-linear equations (Assignment Q10).
  [slides 26, 34, 39, 48, 58] (added)

## 14. Assignments and next lecture

**Student's Assignment (slides 49-64).** The slides give no solutions. The short answers below are *added* for self-checking and are not from the teacher.

1. **Q01** [slide 49]: Let $x$ be real. Find the CORRECT statement:
   - (a) $S=\{x:x>3\}$ is the set of all real numbers greater than 3
   - (b) $S=\{x:x^2<0\}$ is the empty set
   - (c) $S=\{x: x\in A \text{ and } x\in B\}$ is the union of $A$ and $B$
   - (d) $S=\{x:a<x<b\}$ is the set of all reals between $a$ and $b$

   *(added)* (a), (b) and (d) are true. (c) is false: "and" gives the **intersection**.
2. **Q02** [slide 50]: Which collections are sets? (i) all most talented writers of India; (ii) all months of a year beginning with J; (iii) handsome boys of the world.
   *(added)* Only (ii) is a set, {January, June, July}. (i) and (iii) are not well-defined.
3. **Q03** [slide 51]: $A=\{x: x\in R,\ x^2=16 \text{ and } 2x=6\}$ in roster form.
   *(added)* $x^2=16$ gives $\pm4$, and $2x=6$ gives 3. No $x$ satisfies both, so $A=\phi=\{\}$.
4. **Q04** [slide 52]: Which is empty? (a) $x^2-1=0$; (b) $x^2+1=0$; (c) $x^2-9=0$; (d) $x^2=x+2$, all over real $x$.
   *(added)* (b), since $x^2=-1$ has no real solution.
5. **Q05** [slide 53]: Natural domain and graph of (A) $f(x)=5-2x$; (B) $f(x)=1-2x-x^2$.
   *(added)*
   - (A): domain $R$; a line with slope $-2$ and y-intercept 5.
   - (B): domain $R$; a downward parabola ($a=-1<0$) with vertex at $x=-1$, $f(-1)=2$, and roots $-1\pm\sqrt2$.
6. **Q06** [slide 54]: Domain and range of (A) $f(x)=\dfrac{x^2-3x-4}{x+1}$; (B) $G(t)=\dfrac{2}{t^2-16}$.
   *(added)*
   - (A): $x^2-3x-4=(x-4)(x+1)$, so $f(x)=x-4$ for $x\ne-1$. Domain $R-\{-1\}$, range $R-\{-5\}$.
   - (B): domain $R-\{-4,4\}$. Since $t^2-16\in[-16,0)\cup(0,\infty)$, the range is $(-\infty,-\tfrac18]\cup(0,\infty)$.
7. **Q07** [slide 55]: $y=mx+c$ passes through the origin and $(2,6)$; find $m$.
   *(added)* Through the origin means $c=0$, so $6=2m$ and $m=3$.
8. **Q08** [slide 56]: A line has x-intercept $-0.5$ and y-intercept 1. Options: (A) $y=x-0.5$; (b) $y=2x+1$; (C) $y=0.5x-1$; (d) $y=-0.5+1$.
   *(added)* (b) $y=2x+1$. The slope is $\frac{1-0}{0-(-0.5)}=2$ and $c=1$.
9. **Q09** [slide 57]: The curve $y=x^4$ is (A) concave upward for all $x$; (B) concave downward for all $x$; (C) concave up only for positive $x$; (D) concave up for negative $x$.
   *(added)* (A), since $y''=12x^2\ge0$; compare the $ax^4$ shape on slides 24-25.
10. **Q10** [slide 58]: Two roots of $x^3-6x^2+11x-6=0$ are 1 and 3. The third root is (A) $\hat j$; (B) $-j$; (C) 2; (D) 4.
    *(added)* (C) 2. The sum of the roots is $6$, so the third root is $6-1-3=2$. Check: $(x-1)(x-2)(x-3)$.
11. **Q11** [slide 59]: Finite sets $A$ and $B$ have $m$ and $n$ elements. $A$ has 56 more subsets than $B$. Find $m,n$. Options: (A) 7,6; (B) 6,3; (C) 5,1; (D) 8,7.
    *(added)* $2^m-2^n=56=64-8$, so (B) $m=6$, $n=3$.
12. **Q12** [slide 60]: The function $f(x)=x^2=x+x+\dots$ ($x$ times) is defined (A) at all real $x$; (B) only at positive integer $x$; (C) only at negative integer $x$; (D) only at rational $x$.
    *(added)* (B). "Adding $x$, $x$ times" makes sense only when $x$ is a positive integer.
13. **Q13** [slide 61]: For "$ax^3+bx^3+cx+d$" (very likely a misprint for $ax^3+bx^2+cx+d$) with real coefficients and $a\ne0$, which is true? (A) the coefficients can be chosen so that all roots are complex; (B) no choice can make all roots identical; (C) $c$ alone cannot ensure that all roots are real; (D) $d$ can be chosen so that $x=0$ is a root for any given $a,b,c$.
    *(added)* (D): put $d=0$. (A) is false, because a real cubic always has at least one real root. (B) is false, e.g. $(x-1)^3$. (C) is also false: for fixed $a,b,d$, choosing $c$ large with sign opposite to $a$ (e.g. $a>0$, $c\to-\infty$) gives three real roots.
14. **Q14** [slide 62]: $y^2-2y+1=x$ and $\sqrt x+y=5$. Find $x+\sqrt y$ (to three decimal places).
    *(added)* $(y-1)^2=x$, so $\sqrt x=|y-1|$. With $y\ge1$: $y-1+y=5$, so $y=3$ and $x=4$. With $y<1$: $1-y+y=1\ne5$, so no solution there. Answer: $x+\sqrt y=4+\sqrt3\approx5.732$.
15. **Q15** [slide 63]: Integers $x,y$ with $2x^2+y^2=34$ and $x+2y=11$. Find $x+y$.
    *(added)* Substitute $x=11-2y$: $9y^2-88y+208=0$, so $y=4$ (the other root, $104/18$, is not an integer) and $x=3$. $x+y=7$.
16. **Q16** [slide 64]: $A$ has 10 distinct elements. The number of distinct functions from $A$ to $A$ is (A) $10!$; (B) $10^{10}$; (C) $2^{10}$; (D) $2^{10}-1$.
    *(added)* (B) $10^{10}$, since each of the 10 inputs has 10 choices.

**Next lecture:** not stated on the slides. By the roadmap on slide 2, the next topic in differential calculus is likely limits, continuity and differentiability [slide 2]

## 15. Unclear or possibly mistranscribed parts

- **"**SN" stars** on slides 14, 15, 19, 43, 44. The meaning of "SN" is not written. Best guess: "Short Note" or "Special Note", i.e. an important point to write in your short notes for revision [slides 14, 15, 19, 43, 44]
- **Slide 6:** "we write staging properties which its elements satisfy". "staging" is almost certainly a typo for "**stating**" [slide 6]
- **Slide 6:** "$A=\{x\ P(x)\}$" (the second form) is missing a separator. It should be $\{x \mid P(x)\}$, the vertical-bar form of $\{x: P(x)\}$ [slide 6]
- **Slide 16:** "(x, y) satisfy (x, y) satisfy y = f(x)" repeats a phrase (slide typo) [slide 16]
- **Slide 41:** the number-line sketch is labelled "2, 0, 2, 4". The first "2" should be **−2**, since the shaded regions are $[-2,0]$ and $[2,4]$ [slide 41]
- **Slide 47:** the handwritten height labels next to the steps read 1, 2, "8" and 4. The "8" is the step at height 3, written unclearly [slide 47]
- **Slide 47:** the ceiling-function graph is labelled "$y=[x]$" with plain square brackets, the same notation used for the floor on slides 45 and 48. From the slide title and the open-left/closed-right steps, it means $\lceil x\rceil$ [slides 45, 47, 48]
- **Slide 36:** "rotate ACW by 90° then flip about y-axis". This is the teacher's hands-on way of reflecting the graph about $y=x$, and it gives the same result [slide 36]
- **Slide 34:** "as power ↑ value of function for x<1 ↑, value for x>1 ↓". Read $x$ here as $|x|$ (it holds on both sides, by symmetry) [slide 34]
- **Slide 61 (Q13):** "$ax^3+bx^3+cx+d$". The second term is almost surely $bx^2$, and "rots" is a typo for "roots" [slide 61]
- **Slide 56 (Q08), option (d):** "$y=-0.5+1$" has no $x$. It probably means $y=-0.5x+1$ [slide 56]
- **Slide 58 (Q10), option (A):** printed as "$\hat j$" (j with a hat). It is meant to be $j$ ($=\sqrt{-1}$), paired with option (B) $-j$ [slide 58]
- **Slide 3:** "complex variable" appears on its own line under the definition, apparently a leftover heading [slide 3]
- **Slide 3:** in "x can take all real values" the teacher has hand-corrected a letter in "real" (a typo fix only; no change in meaning) [slide 3]
- **Slide 47:** besides the red steps, the printed figure has leftover marks: a hollow circle on the x-axis at $x=1$, a hollow circle at $(0,-1)$ and a filled dot at the origin. Read the function from the red steps and the blue hollow circles (step at height $k$ on $(k-1,k]$) [slide 47]
- **Slide 49 (Q01), option (c):** printed "$x\in A$ and $\times\in B$"; the "$\times$" is a misprint for $x$. Also "greater then" means "greater than" [slide 49]
- **Slide 35:** "reciprocal of even power $\tfrac14,\tfrac16,\tfrac18$" is the teacher's phrase for powers $1/(\text{even})$, i.e. even roots, not for $1/x^{2k}$ [slide 35]
- **Slides 18, 26, 32, 35, 43:** possible content slips are listed in section 7 [slides 18, 26, 32, 35, 43]

## 16. Class admin and logistics

None in this lecture.

## Audit log
- Checked all 64 pages against the notes. Every formula and worked answer matched the slides: domains and ranges (slide 18), sign analyses of the three polynomial sketches (slides 28-31), the modulus inequalities (slides 40-42), floor/ceiling/fractional part values (slides 45-48). The existing corrections in sections 7 and 15 still apply. The added assignment answers (Q01-Q16) were re-derived and are correct (e.g. Q06(B) range, Q14 = 5.732, Q15 = 7).
- Added: printed statement "Null set is subset of every set" [slide 7].
- Added: the written-out relation form $R\subset\{(a,b): a\in A, b\in B\}$ [slide 10].
- Added: the "domain"/"range" labels on the relation arrow diagram [slide 14].
- Added: the handwritten label "y-intercept or intercept" [slide 22].
- Added: the exact handwritten wording on even roots ("reciprocal of even power 1/4, 1/6, 1/8 … defined for x>0") [slide 35], with a note in section 15.
- Added: the "mathematical" (algebraic, not graphical) label on the $|x|<5$ solution [slide 40].
- Added: the $y=x-2$ piece on $[2,3)$ shown on the fractional-part graph [slide 48].
- Added to Q13: why option (C) is also false (added reasoning) [slide 61].
- Added to section 15: hand-corrected "real" [slide 3]; leftover printed marks on the ceiling graph [slide 47]; the "×∈B" misprint and "then"→"than" in Q01(c) [slide 49].
- Embedded diagram slides that were missing: slide 16 (vertical-line figure), slide 28 (Test yourself sketch), slide 33 (1/x vs 1/x³), slide 35 (√x vs x²), slide 37 (cube root / inverse), slide 47 (ceiling staircase). All earlier image embeds were kept.
- Nothing was removed or shortened. No items were misplaced.
