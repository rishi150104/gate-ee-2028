# GATE Maxima and Minima: Complete Guide

**The idea is easy.** At the top of a hill or the bottom of a valley, the ground is flat. So: differentiate, set it to 0, compare. You can learn that in ten minutes.

**But the marks need five skills, not one:**

| Skill | The question to ask yourself | Where it is taught |
|---|---|---|
| 1. Concept | Local or global? Is this test **allowed** here? | Part 1, 1.5, 3.4 |
| 2. Recognise | Which type is it? | Part 0, Part 3 |
| 3. Choose | Which method is shortest for *this* question? | 1.6 |
| 4. Change | Would rewriting make it shorter? (Often it wouldn't.) | Part 2 |
| 5. Finish and check | Did I test the ends? Value or place? Any slip? | 1.7, 6.1, 6.2 |

The most common GATE type, a cubic on an interval (3.1), needs **no trick at all**: only careful working and both ends. The moves in Part 2 are for the questions where the direct way is long. Learn both.

Every GATE question on this topic from EE, EC, IN, ME, CE and CH (2007-2026) is solved here. The list is in Part 8. EE has asked at least one in most years since 2008.

## How to use it

| Day | Do |
|---|---|
| 1 | Part 1 (all of it, including 1.5 to 1.7), then Moves 1 to 4 |
| 2 | Moves 5 to 8 |
| 3 | Moves 9 to 12, then Part 3 |
| 4 | Parts 4, 5 and 6 |
| 5 | Part 9: the 25 practice questions, timed |
| Before the exam | Part 7 (one page) and Part 8 (cover the answers and solve) |

**Cover each solution and try for 2 minutes first.** Before you write anything, say **the type, the method, and roughly how big the answer should be.** Only then ask whether a change would make it shorter.

## Contents

- **0.** Find your question in 10 seconds
- **1.** The basics, when each test is allowed, which method to choose, and a full solution
- **2.** The 12 moves: when the direct way is long
- **3.** The question types
- **4.** Maxima and minima inside EE subjects
- **5.** Stuck? What to do next
- **6.** Traps and exam tactics
- **7.** One-page revision sheet
- **8.** Every GATE question, with its section
- **9.** Practice: 25 questions with answers

---

# 0. Find your question in 10 seconds

| You see | The obvious method stalls because | Do this | Go to |
|---|---|---|---|
| $ax^2+bx+c$ | it doesn't, but it's slow | $x=-\frac b{2a}$ | Move 1 |
| the same piece twice ($e^{-t}$ and $e^{-2t}$; $x+y$ twice) | long chain rule | rename the piece | Move 2 |
| a product, a power, $x^{1/x}$ | product rule gets long, or no rule fits | take $\ln$ | Move 3 |
| a square root, a fraction with 1 on top, a distance | ugly derivative | work with the simpler cousin | Move 4 |
| $ax+\frac bx$, or "product fixed" | slow | make the two parts equal | Move 5 |
| $\dfrac{x}{x^2+a}$, $\dfrac R{(R+r)^2}$ | quotient rule | divide top and bottom | Move 6 |
| $a\sin x+b\cos x$ | solving a trig equation | $\pm\sqrt{a^2+b^2}$ | Move 7 |
| two letters and one condition | too many letters | use the condition to remove one | Move 8 |
| ellipse, circle, $x^2+4y^2=1$ | square roots | stretch it into a circle | Move 9 |
| a modulus or $\max\lbrace\ ,\ \rbrace$ | no derivative at the corner | split at the crossing | Move 10 |
| a sum of squares, or $(\ )^{2/3}$ | the derivative may not exist | "never negative" | Move 11 |
| a cubic and an interval $[a,b]$ | the **ends** get forgotten | table of values | 3.1 |
| "which statement is true" with $f''>0$ | no formula given | draw a cup, test $e^x$ | 3.4 |
| $f(x,y)$ | | both partials 0, then $rt-s^2$ | 3.6 |

---

# 1. The basics

## 1.1 The words

- **Local maximum:** higher than everything *close by*. **Local minimum:** lower than everything close by.
- **Global (absolute) maximum:** the highest of *all* allowed points.
- **Extremum:** a maximum or a minimum.
- **Value** and **place** are different. For $x^2-4x+2$ the minimum is **at** $x=2$, and its **value** is $-2$. GATE puts both in the options.

*Picture:* the highest point of your street is a local maximum. Mount Everest is the global one.

"The maximum value in $[1,6]$" always means **global on that interval**.

## 1.2 Where can they be?

Only at three kinds of points. Together they are called **candidates**:

1. $f'(x)=0$ (flat).
2. $f'(x)$ doesn't exist (a corner or sharp point).
3. The **ends** of the interval.

> $f'=0$ makes a point a *candidate*, not a winner. $x^3$ has $f'(0)=0$ but keeps rising through 0 (**GATE, CE 2018**: neither maximum nor minimum).

## 1.3 Which kind is it?

**Test 1: the sign of $f'$ (always works).**

| $f'$ before → after | Path | Result |
|---|---|---|
| $+\to-$ | up, then down | maximum |
| $-\to+$ | down, then up | minimum |
| same sign | keeps going | neither |

**Test 2: the sign of $f''$ (often faster).** $f''$ tells how the curve bends.

- $f''>0$: bends up, like a cup ∪ → **minimum**.
- $f''<0$: bends down, like a cap ∩ → **maximum**.
- $f''=0$: **the test says nothing.** Use Test 1.

*Memory:* **p**ositive cup holds water, and its lowest point is a minimum.

**Test 3: when $f''=0$ too.** Keep differentiating until something isn't 0. If the first non-zero derivative has an **even** order: extremum (positive → min, negative → max). If **odd**: neither.
$x^4$: the fourth derivative is $24>0$, a minimum. $x^3$: the third is 6, neither.

## 1.4 Closed interval: the 4 steps

1. $f'=0$. Find the roots.
2. **Throw away the roots outside the interval.**
3. Compute $f$ at the remaining roots **and at both ends**.
4. Choose the largest or smallest.

No second derivative is needed. You only compare numbers.

**GATE, EE 2012 (also EC and IN 2012).** Maximum of $x^3-9x^2+24x+5$ on $[1,6]$.
$f'=3(x^2-6x+8)=3(x-2)(x-4)$.

| $x$ | 1 | 2 | 4 | 6 |
|---|---|---|---|---|
| $f$ | 21 | 25 | 21 | **41** |

Answer 41. Three different papers offered 25 as an option. It is the *local* maximum. **The end wins.**

**A fast way to compute $f$ (nesting).** $x^3-9x^2+24x+5=((x-9)x+24)x+5$. For $x=6$: $-3\to-18+24=6\to36+5=41$.

## 1.5 When is each tool allowed?

| Tool | Allowed only if | What goes wrong otherwise |
|---|---|---|
| $f'=0$ finds the extremum | $f'$ exists there and the point is **inside** | misses corners ($\lvert x\rvert$) and ends |
| $f''>0$ means minimum | $f'=0$ at that point **first** | $x^2$ at $x=1$: $f''=2>0$, but no minimum there |
| "A maximum and a minimum must exist" | $f$ continuous on a **closed** interval | $x$ on $(0,1)$ has neither |
| $x=-\frac b{2a}$ gives the answer | that $x$ is in the allowed range | take the end instead (Move 1) |
| Equal parts (Move 5) | parts positive, product (or sum) fixed, **and** equality possible | $x+\frac4x$ on $[3,5]$: not 4 but $\frac{13}3$ |
| Take $\ln$ (Move 3) | $f>0$ | loses negative values (IN 2022) |
| $rt-s^2$ | $f_x=0$ **and** $f_y=0$ at the point | it says nothing at other points |
| Lagrange | the condition is an **equation**, and its gradient isn't 0 | for $\le$, also look inside the region |

## 1.6 Which method? Decide before you write

| The question gives | First choice | Why | Change over when |
|---|---|---|---|
| a polynomial on $[a,b]$ | table of values (1.4) | only numbers to compare; no $f''$ | $f'$ has no easy roots: look at its sign |
| a quadratic | $-\frac b{2a}$ | one line | |
| "local maximum at $x=$" | $f'=0$, then the sign of $f'$ or $f''$ | the ends don't matter for *local* | $f''=0$: use the sign of $f'$ |
| "how many extrema" | factor $f'$, read the signs (Move 12) | the powers of the factors give the count | $f'$ doesn't factor: sketch it |
| no formula, only $f''>0$ | a picture and killer examples (3.4) | nothing to calculate | |
| a word problem | the 5 steps of 3.5 | the hard part is writing the function | |
| two letters **with** a condition | remove one letter | back to one variable | the condition is ugly: Lagrange (3.6) |
| two letters, no condition | $f_x=f_y=0$, then $rt-s^2$ | | you see squares: complete them |
| a product, power, root or fraction | a move from Part 2 | the direct derivative is long | |
| "maximum **rate of change**" | length of the gradient | it isn't a maximum of $f$ | |

**Direct way or a move?** If $f'$ is one line and factors easily, go direct. Look for a move only when the derivative is long or $f'=0$ is hard to solve.

## 1.7 A full solution, the usual slips

Maximum and minimum **values** of $f=x^3-6x^2+9x+2$ on $[0,5]$.

1. *Understand:* values, not places; global, on a closed interval, so both exist.
2. *Type and method:* polynomial on an interval: table of values. No trick needed.
3. *Derivative:* $f'=3x^2-12x+9=3(x-1)(x-3)$. Roots 1 and 3, both inside.
4. *Table, ends included:*

| $x$ | 0 | 1 | 3 | 5 |
|---|---|---|---|---|
| $f$ | 2 | 6 | 2 | **22** |

5. *Answer:* maximum **22** (at the end $x=5$), minimum **2** (at **two** places, $x=0$ and $x=3$).
6. *Check:* $a>0$, so the smaller root is the local maximum and the larger the local minimum: $6>2$ ✓. After 3 the curve rises, so the end 5 must be large ✓. **Trap:** 6 is only the local maximum.

| Usual slip | How to avoid it |
|---|---|
| sign error when factoring $f'$ | multiply the factors back once |
| a wrong power, e.g. $5^3$ | use nesting: $((5-6)\cdot5+9)\cdot5+2=22$ |
| forgetting an end | write the ends in the table **first** |
| putting $x$ into $f'$, not into $f$ | the last table always uses $f$ |
| giving the place when the value is asked | underline "value" or "at $x=$" in the question |

---

# 2. The 12 moves: when the direct way is long

This part trains one skill of the five. Decide the type and the method first (1.6). If the direct way is short, use it.

**If the direct way looks long, ask these four questions:**

1. Can I see the answer from a square, a sine, or "equal parts"? (Moves 1, 5, 7, 11)
2. Is something repeated? Rename it. (Move 2)
3. Is there a simpler function with its top at the **same place**? (Moves 3, 4, 6)
4. Are there too many letters? (Moves 8, 9)

## Move 1. Complete the square

**Signal:** a quadratic $ax^2+bx+c$, even a hidden one.
**Why:** a square is never negative, so you can *see* the smallest value.

> $ax^2+bx+c$ has its turning point at $x=-\dfrac b{2a}$, with value $c-\dfrac{b^2}{4a}$. $a>0$: minimum. $a<0$: maximum.

| Question | Change | Answer |
|---|---|---|
| **CE 2016:** $x^2-4x+2$ | $(x-2)^2-2$ | minimum $-2$ |
| **EE 2011:** $2x-x^2+3$ | $4-(x-1)^2$ | only a maximum, at 1 |
| **IN 2008:** $x^2-6x+9$ on $[2,5]$, max | $(x-3)^2$ | farthest from 3 is 5: value 4 |
| **IN 2021:** $-x^2+10x+100$ on $[5,10]$, min | $125-(x-5)^2$ | farthest from 5 is 10: value 100 |
| **CE 2012:** arch $y=2x-0.1x^2$ | $x=\frac2{0.2}=10$ | height 10 m |
| **CE 2012 (Aptitude):** cost $5q^2$, price 50 each, best profit | profit $50q-5q^2=125-5(q-5)^2$ | $q=5$. (10 is where the profit is 0.) |

**Shortcut for an interval.** A parabola is symmetric. The value depends only on the *distance from the turning point*. For the other extreme, go to the end that is **farthest** from it.

**It works with two letters too. GATE, CE 2010:** $4x^2+6y^2-8x-4y+8$. Do each letter separately: $x=\frac8{8}=1$, $y=\frac4{12}=\frac13$. Value $4+\frac23-8-\frac43+8=\frac{10}3$. Both squares are positive, so it's a **minimum**.

## Move 2. Rename the repeated piece

**Signal:** the same thing appears twice, or one part is the square of another.
**Steps:** (1) call it $u$. (2) **Write which values $u$ can take.** (3) Solve in $u$. (4) Go back if they ask for $x$.

**GATE, EC 2014.** $f(t)=e^{-t}-2e^{-2t}$, $t\ge0$. Where is the maximum?
1. $e^{-2t}=(e^{-t})^2$. Let $u=e^{-t}$. Since $t\ge0$, $0<u\le1$.
2. $u-2u^2$: turning point $u=\frac14$. It is allowed.
3. $e^{-t}=\frac14$, so $t=\ln4$.

**GATE, EE 2025.** Which points $(x,y)$ minimize $(x+y-1)^2+(x+y)^2$?
1. $x+y$ is repeated. Let $t=x+y$, any real number.
2. $(t-1)^2+t^2$ is least at $t=\frac12$.
3. **Go back:** $x+y=\frac12$ is a whole *line*. Infinitely many points. (The trap: "one minimum value, so one point".)

> **Step 2 is where marks are lost.** $\cos^2x-4\cos x+1$: with $u=\cos x$ the turning point of $u^2-4u+1$ is $u=2$. But $\cos x$ is never 2! $u$ lives in $[-1,1]$, so take the nearest end: $u=1$, minimum $-2$ (not $-3$).

**Other pieces worth renaming:** $x^2$ in $x^4-8x^2$; $\sin x$; $\ln x$; $\sqrt x$; $x+\frac1x$ (because $x^2+\frac1{x^2}=u^2-2$).

## Move 3. Take $\ln$

**Signal:** products, powers, $e$ of something, or $x$ in the power.
**Why it is allowed:** $\ln$ always rises. So $f$ and $\ln f$ have their tops and bottoms **at the same $x$** (for $f>0$). Products become sums and powers come down.

| Question | $\ln f$ | Derivative 0 | Answer |
|---|---|---|---|
| **EE 2014:** $xe^{-x}$ | $\ln x-x$ | $\frac1x=1$ | $x=1$, value $\frac1e$ |
| **CH 2022:** $x^ee^{-x}$ | $e\ln x-x$ | $\frac ex=1$ | $x=e$ |
| **EC 2010, CE 2019:** $x^{1/x}$ | $\frac{\ln x}x$ | $\frac{1-\ln x}{x^2}=0$ | maximum at $x=e$ |
| $x^x$ | $x\ln x$ | $\ln x=-1$ | **minimum** at $x=\frac1e$ |

**Patterns to remember**
- $x^ne^{-ax}$ has its maximum at $x=\dfrac na$.
- $x^{1/x}$ has its maximum at $e$. (So $e^\pi>\pi^e$.)

**GATE, IN 2022.** Where is the global minimum of $x^3e^{-\vert x\vert}$? You can't take $\ln$ of a negative number, so **change it first.** The function is negative only for $x<0$. Put $x=-t$ with $t>0$: it becomes $-t^3e^{-t}$. The minimum of this is the maximum of $t^3e^{-t}$. The pattern gives $t=\frac31$. So $x=-3$.

**$e^{\text{something}}$: just maximize the something.** **GATE, IN 2007:** $\dfrac{e^{\sin x}}{e^{\cos x}}=e^{\sin x-\cos x}$. The power is at most $\sqrt2$ (Move 7). Answer $e^{\sqrt2}$.

**Careful:** you found the *place* from $\ln f$. For the *value*, put it into $f$, not into $\ln f$.

## Move 4. Use the simpler cousin

**Signal:** a root, a reciprocal, or constants around the real function.

| You want | Work with | Direction |
|---|---|---|
| max of $\sqrt g$ | $g$ | same |
| min distance $D$ | $D^2$ | same |
| max area $A$ with a root in it | $A^2$ | same |
| max of $\frac1g$ ($g>0$) | $g$ | **flips:** min of $g$ |
| max of $5-3g$ | $g$ | **flips** |
| max of $7g+2$ | $g$ | same |

**Example.** Maximum of $\dfrac{12}{x^2-4x+7}$. The bottom is $(x-2)^2+3$, least value 3. Answer 4. No quotient rule.

**GATE, EC 2014.** A right triangle has (hypotenuse + one side) $=k$. For the maximum area, find the angle between them.
1. Side $x$, hypotenuse $k-x$. Other side: $\sqrt{(k-x)^2-x^2}=\sqrt{k^2-2kx}$.
2. Area has a root. Use $4A^2=x^2(k^2-2kx)$.
3. Drop the constant $k$: maximize $x^2(k-2x)$. Derivative $2kx-6x^2=0$, so $x=\frac k3$.
4. $\cos\theta=\dfrac{k/3}{2k/3}=\dfrac12$, $\theta=60^\circ$.

## Move 5. Make the parts equal

> **If the product of positive parts is fixed, their sum is least when they are equal.**
> **If the sum is fixed, their product is greatest when they are equal.**

**Signal:** $ax+\frac bx$. The product of the two parts is $ab$: fixed.

$$ax+\frac bx\ \ge\ 2\sqrt{ab}\quad(x>0),\qquad\text{equal when }x=\sqrt{\frac ba}$$

- **GATE, EC 2008:** $e^x+e^{-x}$. Product 1. Least sum $1+1=2$.
- **GATE, ME 2023:** rectangle of area 4, least perimeter. Equal sides: $2\times2$, perimeter 8.
- **GATE, EC 2014:** largest $ad$ when $a+d=14$: $7\times7=49$.
- **GATE, CE 2011 (Aptitude):** cost $4q+\frac{100}q$. Equal: $4q=\frac{100}q$, so $q=5$.
- **GATE, CH 2010:** a plant makes $P$ tonnes a day. Each tonne costs $45000+5P$, and there is a fixed Rs. 100000 a day. Least cost **per tonne**? *First tweak:* share the fixed cost over $P$ tonnes: $45000+5P+\frac{100000}P$. The constant doesn't matter. Equal: $5P=\frac{100000}P$, so $P=\sqrt{20000}=141$.

**Tweak it until the product is fixed.** $x^2+\frac{16}x$: the product is $16x$, not fixed. **Split** the second part: $x^2+\frac8x+\frac8x$. Now the product is 64. Equal parts: $x^2=\frac8x$, $x=2$. Minimum $4+4+4=12$.

**Tweak it until the sum is fixed.** Maximize $x^2(12-x)$: the sum isn't fixed. Write $4\cdot\frac x2\cdot\frac x2\cdot(12-x)$. Now the sum is 12. Equal: $\frac x2=12-x=4$, $x=8$.

> **Shortcut.** For $x^my^n$ with $x+y=S$: share $S$ in the ratio $m:n$. So $x=\dfrac{m}{m+n}S$. In the triangle question above, $x^2(k-2x)$: put $X=2x$; $X^2(k-X)$ gives $X=\frac23k$, $x=\frac k3$. Same answer in one line.

**Check that "equal" is possible.** $x+\frac4x$ on $[3,5]$: equal at $x=2$, which isn't allowed. Take the nearest end: $3+\frac43=\frac{13}3$.

## Move 6. Divide top and bottom

**Signal:** the variable is on top **and** below: $\dfrac x{x^2+a}$, $\dfrac R{(R+r)^2}$, $\dfrac{s}{R^2+s^2X^2}$.
**Do:** divide top and bottom by the top. Now the variable lives **only below**. Then Move 5.

**Example.** $\dfrac x{x^2+4}=\dfrac1{x+\frac4x}$. The bottom is at least 4. Maximum $\frac14$ at $x=2$.

**Maximum power transfer in two lines.** $P=\dfrac{V^2R}{(R+r)^2}=\dfrac{V^2}{R+2r+\frac{r^2}R}$. The bottom is least when $R=\frac{r^2}R$, so $R=r$ and $P=\dfrac{V^2}{4r}$.

You will meet this shape in circuits, machines and transformers (Part 4). It is the most useful move for EE.

## Move 7. $a\sin x+b\cos x$

> It always lies between $-\sqrt{a^2+b^2}$ and $+\sqrt{a^2+b^2}$.

*Why:* it is one single sine wave, shifted: $\sqrt{a^2+b^2}\thinspace \sin(x+\phi)$.

- **GATE, IN 2013:** $\ddot y+y=0$, $y(0)=1$, $\dot y(0)=1$. The solution is $\cos t+\sin t$. Maximum $\sqrt2$. (In general: $\sqrt{y(0)^2+\left(\frac{\dot y(0)}\omega\right)^2}$.)
- $3\sin x+4\cos x+5$ runs from 0 to 10.

**Tweak it into this form.**
- $\sin x\cos x=\frac12\sin2x$. $\sin^2x=\frac{1-\cos2x}2$.
- $\sin^4x+\cos^4x=1-2\sin^2x\cos^2x=1-\frac12\sin^22x$: from $\frac12$ to 1.

**It needs a full turn.** If $x$ is restricted, e.g. $[0,\frac\pi4]$, check that the peak is inside.

## Move 8. Use the condition to remove a letter

**Signal:** two letters and one equation between them.

**GATE, IN 2020.** Minimum of $x^2+y^2$ on $x+y=1$. $y=1-x$: $2x^2-2x+1$, turning point $x=\frac12$, value $\frac12$.
*Two faster ways:* (1) The question doesn't change if you swap $x$ and $y$, so try $x=y=\frac12$. (2) $x^2+y^2$ is the squared distance from the origin, and the line is $\frac1{\sqrt2}$ away.

> $x^2+y^2$ on $ax+by=c$: minimum $\dfrac{c^2}{a^2+b^2}$.

**GATE, EE 2015 and EC 2014 (matrices).** A symmetric $2\times2$ matrix $\begin{bmatrix}a&b\cr b&d\end{bmatrix}$ has determinant $ad-b^2$. The largest needs $b=0$ and $a=d$. Trace $-6$: $(-3)(-3)=9$. Trace 14: 49. *In general:* $\left(\frac{\text{trace}}2\right)^2$.

**GATE, EC and ME 2016 (wire).** 340 mm of wire makes a square (side $s$) and a rectangle with sides $x$ and $2x$. Find $s$ for the least total area.
1. Condition: $4s+6x=340$. Quantity: $A=s^2+2x^2$.
2. **Don't expand.** Differentiate both with respect to $x$: $s'=-\frac32$, and $A'=2ss'+4x=0$ gives $4x=3s$.
3. Put it in: $4s+4.5s=340$, $s=40$.
4. **Trap:** $x=30$ is also an option. Read what they ask.

**Always write down the range** that the condition gives (lengths are positive). If the turning point is outside it, take an end.

## Move 9. Stretch it, or use an angle

**Signal:** an ellipse or circle.

**GATE, EC 2015.** Largest rectangle inside $x^2+4y^2=1$.
1. A corner is $(x,y)$, so the area is $2x\cdot2y=4xy$.
2. Let $Y=2y$. Then $x^2+Y^2=1$ is a circle and the area is $2xY$.
3. The sum $x^2+Y^2$ is fixed, so (Move 5) $x^2=Y^2=\frac12$. Area $2\cdot\frac12=1$.

*In general:* the largest rectangle in $\frac{x^2}{a^2}+\frac{y^2}{b^2}=1$ is $2ab$. Here $2\cdot1\cdot\frac12=1$.

**Angle version:** $x=a\cos\theta$, $y=b\sin\theta$. Area $4ab\cos\theta\sin\theta=2ab\sin2\theta$. Maximum $2ab$.

**A line on a circle:** the maximum of $3x+4y$ on $x^2+y^2=1$ is $\sqrt{9+16}=5$. (It's Move 7 with $x=\cos\theta$, $y=\sin\theta$.)

## Move 10. Split at the corner or crossing

**Signal:** $|\ |$, $\max$, $\min$, or a piecewise rule. The lowest point is often **at the corner**, where $f'$ doesn't exist.

**GATE, IN 2023.** Minimum of $g(x)=\max\lbrace(x-2)^2,\ 7-2x\rbrace$.
1. Where do they cross? $x^2-4x+4=7-2x$, so $x^2-2x-3=0$: $x=-1,3$.
2. Between $-1$ and 3 the line is on top, and it falls until $x=3$. After 3 the parabola is on top, and it rises.
3. Lowest point: $x=3$, $g=1$.

*Picture:* the "max" of two curves is the roof you see from above. Its lowest point is usually a crossing.

**GATE, EE 2015.** $1-|x|$: $|x|$ is least at 0. Maximum 1 at $x=0$.

**GATE, ME 2015.** $|x|$ at $x=0$: a **minimum**. There is no derivative there, but the value 0 is still the smallest.

**GATE, CE 2022.** $\max\lbrace3-x,\ x-1\rbrace$. They cross at $x=2$. Before 2 the falling line is on top; after 2 the rising line is. So it is a V: $1+|x-2|$. Continuous, with a local minimum at 2, and not differentiable there.

**Sum of moduli:** $|x-1|+|x-3|+|x-6|$ is least at the **middle** number: $x=3$, value 5.

## Move 11. "Never negative"

**Signal:** a sum of squares, an even power, or something like $(\ )^{2/3}$.
If something is never negative and it *can* be 0, then 0 is the minimum. No derivative is needed.

- **GATE, EE 2008:** $(x^2-4)^2$. Zero at $x=\pm2$: **two** minima.
- **GATE, EE 2014:** $(x-1)^{2/3}=\left(\sqrt[3]{x-1}\right)^2$. Zero at $x=1$. Here $f'$ doesn't exist, so the student who only solves $f'=0$ finds nothing.
- **GATE, ME 2009:** the point of $z^2=1+xy$ nearest to the origin. $D^2=x^2+y^2+z^2=x^2+y^2+xy+1$. And $x^2+xy+y^2=\left(x+\frac y2\right)^2+\frac34y^2\ge0$. So $D^2\ge1$. Distance 1.
- **GATE, EE 2016:** $x(x-1)(x-2)$ on $[1,2]$. The signs are $(+)(+)(-)$, so it is never *positive*. It is 0 at the ends. Maximum 0.

## Move 12. Read $f'$ from its factors

**Signal:** "how many maxima?", "increases then decreases", statements about a cubic.
**Do:** factor $f'$, mark its roots on a line, and write the signs from the right.

**Example.** $f'=x(x-1)^2(x-2)^3$.
1. Far right: $+$.
2. Passing a root of **odd** power changes the sign. Passing an **even** power doesn't.
3. Signs: $+$ | 0 | $-$ | 1 | $-$ | 2 | $+$. So a maximum at 0, **nothing at 1**, a minimum at 2.

**Cubic shortcut.** For $ax^3+\dots$ with $a>0$ and $f'$ having two different roots: the **smaller root is the maximum, the larger is the minimum**. (The curve starts at $-\infty$, so it must go up first.) For $a<0$, the opposite.

- **GATE, CE 2025:** $x^3-\frac{15}2x^2+18x+20$. $f'=3(x-2)(x-3)$. Maximum at 2, minimum at 3. Five seconds.
- **GATE, EC 2025:** $2x^3-3x^2-12x+1$. $f'=6(x+1)(x-2)$. Local **max** at $-1$, local **min** at 2. And a cubic runs from $-\infty$ to $\infty$, so it has no global ones. Answer A, B.

**Does a cubic have any extremum at all?** $f'=3ax^2+2bx+c$ needs two different roots: $b^2>3ac$. If $b^2\le3ac$, it only rises or only falls.

---

# 3. The question types

## 3.1 Type A: the largest or smallest value on an interval

*This is the most common type: 21 questions.* Use the 4 steps of 1.4. The answer is at an **end** in most of them.

| Question | $f'$ | Values | Answer |
|---|---|---|---|
| **EE 2014:** min of $x^3-3x^2-24x+100$, $[-3,3]$ | $3(x-4)(x+2)$; 4 is outside | $-3$: 118, $-2$: 128, 3: 28 | **28** (end) |
| **EE 2018:** max of $3x^3-7x^2+5x+6$, $[0,2]$ | $(9x-5)(x-1)$ | 0: 6, $\frac59$: 7.1, 1: 7, 2: 12 | **12** (end) |
| **EE 2020:** max, min of $3x^2+3x+1$, $[-2,0]$ | bottom at $-\frac12$ | $-2$: 7, $-\frac12$: $\frac14$, 0: 1 | **7 and 1/4** |
| **EC 2007:** max of $x^2-x-2$, $[-4,4]$ | bottom at $\frac12$ | $-4$: 18, 4: 10 | **18** (end) |
| **EC 2014:** max of $2x^3-9x^2+12x-3$, $[0,3]$ | $6(x-1)(x-2)$ | $-3$, 2, 1, 6 | **6** (end) |
| **ME 2025:** min of $2x^3-9x^2+12x$, $[0,3]$ | $6(x-1)(x-2)$ | 0, 5, 4, 9 | **0** (end) |
| **ME 2016:** min of $2x^3-3x^2$, $[-1,2]$ | $6x(x-1)$ | $-5$, 0, $-1$, 4 | **−5** (end) |
| **ME 2007:** min of $x^2$, $[1,5]$ | 0 is outside | 1, 25 | **1** (end) |
| **IN 2016:** min of $2x^3-x^4-10$, $[-1,1]$ | $2x^2(3-2x)\ge0$: always rising | $-1$: $-13$ | **−13** (end) |
| **CE 2025:** max of $-x^3+2x^2$, $[-1,1.5]$ | $x(4-3x)$ | 3, 0, 1.19, 1.13 | **3** (end) |
| **CH 2020:** max of $-\frac53x^3+10x^2-15x+16$, $(0.5,3.5)$ | $-5(x-1)(x-3)$ | 10.8, 9.33, 16, 14.5 | **16** (inside) |

**GATE, EC 2017.** Minimum of $\frac13x(x^2-3)$ on $[-100,100]$ is at $x=$ ? The local minimum is at $x=1$, value $-\frac23$. But at $x=-100$ the cube is about $-333000$. Answer $-100$. **A wide interval means the ends dominate.**

**GATE, EC 2022.** Minimum of $8\ln x-x^2+3$ on $[1,e]$. $f'=\frac8x-2x=0$ at $x=2$, and it's option (A). But $f''<0$: that is a **maximum**. So the minimum is at an end: $f(1)=2$, $f(e)=3.6$. Answer $x=1$.

**GATE, EC 2025 (hidden inside a differential equation).** $t^2y''-2ty'+2y=0$, $y'(0)=1$, $y'(1)=-1$. Largest $y$ on $[0,1]$? Every term has the same total power of $t$, so **try $y=t^m$**: $m(m-1)-2m+2=(m-1)(m-2)=0$. So $y=At+Bt^2$ and $y'=A+2Bt$. Then $A=1$, $B=-1$: $y=t-t^2$. Now it's an ordinary question: maximum at $t=\frac12$, value **0.25**.

> **Two shortcuts.**
> 1. One turning point inside, and it's the *wrong kind*? The answer is an end. Only compare the ends.
> 2. $f'$ never changes sign inside? The answers are the two ends.

**Why the table method is complete.** A continuous function on a closed interval must have a highest and a lowest point. That point is either inside (then it is flat or a corner) or at an end. So if you compute $f$ at every flat point, corner and end, the winner **must** be in your table.

**Worked in full, GATE EE 2014.** Minimum of $x^3-3x^2-24x+100$ on $[-3,3]$.
1. $f'=3x^2-6x-24=3(x^2-2x-8)=3(x-4)(x+2)$. Roots 4 and $-2$.
2. 4 is outside $[-3,3]$: cross it out. $-2$ stays.
3. Nest: $f=((x-3)x-24)x+100$.
   - $x=-3$: $-6\to18-24=-6\to18+100=118$.
   - $x=-2$: $-5\to10-24=-14\to28+100=128$.
   - $x=3$: $0\to-24\to-72+100=28$.
4. Smallest: **28**, at the end $x=3$.
5. *Check:* between $-2$ and 4 the function only falls, so 3 must be lower than $-2$ ✓.

**Common wrong solution:** using $x=4$: $64-48-96+100=20$. It is smaller, but not allowed. If 20 is an option, it is there for this mistake.

**Worked in full, GATE EC 2022.** Minimum of $8\ln x-x^2+3$ on $[1,e]$: at which $x$?
1. $f'=\frac8x-2x=0$ gives $x^2=4$, so $x=2$ ($-2$ is outside; $\ln$ needs $x>0$ anyway).
2. $f(1)=0-1+3=2$. $f(2)=5.545-4+3=4.545$. $f(e)=8-7.389+3=3.611$.
3. Smallest is 2, at $x=1$. The flat point is the *maximum*.
4. *Lesson:* never answer with the flat point before you have seen the table.

## 3.2 Type B: is it a maximum, a minimum, or neither?

Factor $f'$ (Move 12), or use the sign of $f''$.

- **GATE, EE 2010:** $\frac{\sin t}t$ at 0. No need to differentiate: $\frac{\sin t}t\approx1-\frac{t^2}6$. A cap: **maximum**.
- **GATE, EC 2014:** $\ln(1+x)-x$. $f'=\frac1{1+x}-1=0$ only at $x=0$, and $f''=-1$ there: **maximum at 0**. (Series: $-\frac{x^2}2$, a cap.)
- **GATE, ME 2012:** $x^3+1$ at 0. $f'=3x^2$ doesn't change sign: not an extremum. $f''=6x$ does: **inflection**.
- **GATE, CE 2024:** $x^3-27x+4$ on $[1,6]$. $f'=3(x^2-9)=0$ at 3. $f''(3)=18>0$: **minimum**. (The inflection at 0 is outside.)

**The series trick.** Near a point, write $f\approx f(a)+c(x-a)^n$. Even $n$: extremum ($c>0$ min, $c<0$ max). Odd $n$: neither. For $\cos x-1+\frac{x^2}2\approx\frac{x^4}{24}$: minimum at 0, although $f''(0)=0$.

**Worked, easy.** Classify the flat points of $f=x^4-4x^3$.
1. $f'=4x^3-12x^2=4x^2(x-3)$. Flat at 0 and 3.
2. *Signs:* $x=-1$: $4(1)(-4)<0$. $x=1$: $4(1)(-2)<0$. $x=4$: $4(16)(1)>0$.
3. At 0: $-\to-$: **neither**. At 3: $-\to+$: **minimum**, value $81-108=-27$.
4. *With $f''=12x^2-24x$:* $f''(3)=36>0$, minimum ✓. $f''(0)=0$: no information. That is why the sign test is safer.

**Worked, medium.** Is $x=0$ an extremum of $x-\sin x$? $f'=1-\cos x$ is 0 at 0 and positive on both sides: $+\to+$, **neither**. The series agrees: $x-\sin x\approx\frac{x^3}6$, an odd power.

**Common wrong solution:** "$f'(0)=0$, so it is an extremum" or "$f''(0)=0$, so it is an inflection". Each needs a **change of sign**: of $f'$ for an extremum, of $f''$ for an inflection.

## 3.3 Type C: shape, rising and falling, inflection

- $f'>0$: rising. $f'<0$: falling.
- **Inflection point:** where the *bending* changes, so $f''$ changes **sign**. $f''=0$ alone isn't enough ($x^4$ at 0).

**GATE, EC 2016.** $x^3-3x^2+1$ from $-1$ to 3. $f'=3x(x-2)$: signs $+,-,+$ with roots 0 and 2. **Up, down, up.**

**GATE, EC 2015 (graph).** $e^{-x}(x^2+x+1)$. Two facts choose the graph: $f(0)=1$, and $f'=e^{-x}(x-x^2)=xe^{-x}(1-x)$. It rises until $x=1$, then falls. *Rule:* $\left(e^{-x}p\right)'=e^{-x}(p'-p)$.

**GATE, CE 2022.** $x^3-6x^2+11x-6$ on $[1,3]$. **Factor first:** $(x-1)(x-2)(x-3)$. It is 0 at 1, 2, 3; positive between 1 and 2; negative between 2 and 3. So one maximum and one minimum. $f''=6x-12$ is negative for $x<2$, so "$f''>0$ throughout" is false. Answer: I, II, IV.

**GATE, CH 2008.** Inflection points of the normal curve. **Rename** $z=\frac{x-\mu}\sigma$ and drop the constants: $e^{-z^2/2}$. Its second derivative is $(z^2-1)e^{-z^2/2}$, zero at $z=\pm1$. So $x=\mu\pm\sigma$. Remember this.

**GATE, CH 2018.** Where do $\sin x$ and $\cos x$ both fall? $\cos x<0$ and $-\sin x<0$: the second quarter, $\left(\frac\pi2,\pi\right)$.

**"Always rising" with an unknown.** $x^3+kx^2+12x+5$ always rises if $f'=3x^2+2kx+12\ge0$ for all $x$, i.e. $4k^2-144\le0$, $|k|\le6$.

**Counting solutions.** How many solutions has $e^x=3x$? Let $f=e^x-3x$. It has one minimum, at $x=\ln3$, with value $3-3\ln3=-0.3<0$. It goes to $+\infty$ on both sides. So **two**. *(Minimum below 0: two. Equal to 0: one. Above 0: none.)*

**GATE, EE 2015 (counting, hidden inside a matrix).** The largest $a$ for which $\begin{bmatrix}-3&0&-2\cr1&-1&0\cr0&a&-2\end{bmatrix}$ has three independent real eigenvectors.
1. The eigenvalues solve $(\lambda+1)(\lambda+2)(\lambda+3)+2a=0$. We want three real roots.
2. **Change it.** The middle factor is $\lambda+2$, so rename $u=\lambda+2$: $(u-1)u(u+1)=-2a$. **Send the unknown constant to one side:** $2a=u-u^3$.
3. Now read it as a picture: a horizontal line at height $2a$ cuts the curve $u-u^3$ three times only while it is lower than the local maximum.
4. Local maximum: $1-3u^2=0$, $u=\frac1{\sqrt3}$, value $\frac2{3\sqrt3}$. So $a=\frac1{3\sqrt3}$. *(Exactly at this height two roots join, so strictly $a$ must stay just below it. The official answer is this value.)*

**Worked, easy.** Describe $f=x^3-6x^2+9x$ completely.
1. $f'=3(x-1)(x-3)$: $+$ up to 1, $-$ from 1 to 3, $+$ after 3. So up, down, up.
2. Maximum at 1 (value 4), minimum at 3 (value 0).
3. $f''=6x-12$: negative before 2, positive after. **Inflection at 2**, value 2.
4. *Check for any cubic:* the inflection is midway between the two turning points: $\frac{1+3}2=2$ ✓.

**Worked, medium.** Inflection points of $x^4-6x^2$. $f''=12x^2-12=12(x-1)(x+1)$. The signs are $+,-,+$: it changes at both. **Two** inflection points, $x=\pm1$.

**Common wrong solution.** For $f=x^4$: $f''=12x^2=0$ at 0, "so inflection at 0". But $f''$ is positive on both sides. No change, no inflection.

## 3.4 Type D: theory statements

**Tool:** draw a cup. Then test three functions: $x^2-5$, $e^x$ and $x^4$. They kill almost every wrong option.

**GATE, EE 2021.** $f'(x_0)=0$ and $f''>0$ on $(0,1)$. $f''>0$ means $f'$ is always increasing, so it is 0 only once. **Exactly one local minimum.**

**GATE, EE 2024.** $f''>0$ for all $t$. What is *always* true?
- "At least one local minimum": **false.** $e^t$ never turns.
- "Cannot have two different local minima": **true.** Between two valleys there must be a hill, and a cup has no hill.
- "At least one local maximum": false.
- "The minimum can't be negative": false. $t^2-5$.

*Compare the two:* 2021 **gives** you a flat point. 2024 doesn't. One extra condition changes the answer.

**GATE, CE 2015.** Conditions for a minimum: $f'=0$ and $f''>0$. (This is the expected answer, though $x^4$ shows that $f''>0$ isn't strictly *necessary*.)

**GATE, CH 2014.** Taylor series about a minimum never has the **first** derivative term, because $f'=0$.

**GATE, EE 2009.** A real cubic: how many extrema and zeros? $f'$ is a quadratic, so **at most 2** extrema. The cubic itself has **at most 3** zeros, and at least 1, because its two ends go to $+\infty$ and $-\infty$. "Equal number of both" is killed by $x^3$: 1 zero, no extrema.

**GATE, ME 2024.** The same in two variables: slope part $\nabla f^T\mathbf p=0$, squared part $\mathbf p^T\nabla^2f\thinspace \mathbf p>0$.

| Statement | True? | Killer example |
|---|---|---|
| $f'(a)=0$ ⟹ extremum at $a$ | no | $x^3$ |
| extremum at $a$ ⟹ $f'(a)=0$ | no | $\lvert x\rvert$, or an end |
| extremum inside **and** differentiable ⟹ $f'(a)=0$ | **yes** | |
| $f''(a)=0$ ⟹ inflection | no | $x^4$ |
| local max is larger than local min | no | $x+\frac1x$: max $-2$, min 2 |
| continuous on closed $[a,b]$ ⟹ has a max and a min | **yes** | |
| the same on open $(a,b)$ | no | $x$ on $(0,1)$ |
| $f''>0$ everywhere ⟹ at most one minimum | **yes** | |

**How to attack a "which is true" question**
1. Underline what is **given** and what is **claimed**.
2. Try to *break* each claim with a simple function that obeys the given part.
3. If two or three honest tries fail, look for the reason it must be true.

**Worked.** $f$ is differentiable on $(a,b)$ and has a local maximum at $c$ inside. Which must be true? (P) $f'(c)=0$. (Q) $f''(c)<0$. (R) $f(c)$ is the largest value on $(a,b)$.
1. *P:* if the slope at $c$ were positive, points just to the right would be higher. If negative, points just to the left would be. So it is 0. **True.**
2. *Q:* try $-x^4$ at 0. It is a maximum, but $f''(0)=0$. **False.**
3. *R:* "local" compares only close neighbours. $x^3-3x$ on $(-3,3)$ has a local maximum 2 at $-1$, but $f(2.9)=15.7$. **False.**

## 3.5 Type E: word problems

**Steps:** (1) sketch and name the lengths. (2) Write the quantity to optimize. (3) Write the condition. (4) Remove a letter (Move 8), or use "equal parts" (Move 5). (5) Answer **what was asked**.

**Results worth knowing**

| Problem | Best shape |
|---|---|
| rectangle, fixed perimeter or fixed area | square (**ME 2023**) |
| all shapes with a fixed perimeter | circle has the largest area (**ME 2018**: circle > square > triangle) |
| fence with a wall on one side, length $L$ | half of $L$ parallel to the wall; area $\frac{L^2}8$ |
| square sheet of side $a$, corners cut to make a box | cut $\frac a6$ |
| closed can, fixed volume, least metal | height = diameter |
| open can (no lid) | height = radius |
| rectangle in an ellipse | area $2ab$ (**EC 2015**) |
| rectangle in a semicircle of radius $R$ | area $R^2$ |
| rectangle in a right triangle with legs $a,b$ | half of each leg; area $\frac{ab}4$ |
| cone in a sphere | height $\frac43R$ |

**Box, done with Move 5.** $V=x(a-2x)^2=\frac14\cdot4x\cdot(a-2x)(a-2x)$. The sum $4x+2(a-2x)=2a$ is fixed. Equal parts: $4x=a-2x$, $x=\frac a6$.

**Shortest distance to a curve.** From $(3,0)$ to $y^2=4x$: $D^2=(x-3)^2+4x=x^2-2x+9$. Turning point $x=1$: $D^2=8$, $D=2\sqrt2$.
**With $(1,0)$ instead:** $D^2=(x+1)^2$, turning point $x=-1$. But $y^2=4x$ needs $x\ge0$! Take $x=0$: $D=1$. **Check the range.**

**Least time across a boundary. GATE, CH 2018.** A lifeguard runs at $V_L$ on the beach, then swims at $V_S$. Where should they enter the water? Let the entry point be at $x$, and add the two times: $T=\frac{\sqrt{x^2+b^2}}{V_L}+\frac{\sqrt{(d-x)^2+f^2}}{V_S}$. The derivative looks ugly until you **name the pieces**: $\frac x{\sqrt{x^2+b^2}}$ is $\sin\theta_L$, and the other one is $\sin\theta_S$. So $T'=0$ says $\frac{\sin\theta_L}{V_L}=\frac{\sin\theta_S}{V_S}$, or $\frac{\sin\theta_L}{\sin\theta_S}=\frac{V_L}{V_S}$. *Meaning:* the bigger angle is on the faster side. (Light does the same. This is Snell's law.)

**Profit. GATE, CH 2013.** $N$ units a day, each sold at 1000 and costing $500+0.2N^{1.3}$, with 20000 fixed. **Write the profit per day, not per unit:** $N(1000-500-0.2N^{1.3})-20000=500N-0.2N^{2.3}-20000$. Derivative: $500=0.46N^{1.3}$, so $N=1087^{1/1.3}\approx217$. *(Forgetting to multiply by $N$ is the trap.)*

**Worked in full: a fence against a wall.** 100 m of fence, three sides. Largest area?
1. *Sketch and name:* two sides $x$ go away from the wall; one side $y$ is parallel to it.
2. *Condition:* $2x+y=100$. *Quantity:* $A=xy$.
3. *Remove a letter:* $y=100-2x$, so $A=100x-2x^2$. Range $0<x<50$.
4. $A'=100-4x=0$: $x=25$, $y=50$. $A=1250$ m².
5. *Check:* $A''=-4<0$ ✓. At both ends of the range $A=0$ ✓. A square ($x=y=\frac{100}3$) gives only 1111 ✓.
**Common wrong solution:** assuming a square. That is right only when all **four** sides are paid for.

**Worked in full: the cheapest closed can.** Fixed volume $V$, least surface.
1. Radius $r$, height $h$. *Condition:* $\pi r^2h=V$. *Quantity:* $S=2\pi r^2+2\pi rh$ (two discs and the side).
2. $h=\frac V{\pi r^2}$, so $S=2\pi r^2+\frac{2V}r$, $r>0$.
3. $S'=4\pi r-\frac{2V}{r^2}=0$, so $V=2\pi r^3$.
4. Then $h=\frac{2\pi r^3}{\pi r^2}=2r$: **height = diameter**.
5. *Check:* $S\to\infty$ when $r\to0$ and when $r\to\infty$, so the only flat point is the minimum ✓.

**Worked: rectangle in a semicircle of radius $R$.** The corner on the curve is $(x,y)$ with $x^2+y^2=R^2$. Area $2xy$. With $x=R\cos\theta$, $y=R\sin\theta$: $2R^2\cos\theta\sin\theta=R^2\sin2\theta$. The largest is $R^2$, at $\theta=45^\circ$.

## 3.6 Type F: two or more variables

**Steps for $f(x,y)$ with no condition**
1. First try a square or a renaming (**CE 2010, EE 2025, ME 2009** all fall in one line).
2. Otherwise solve $f_x=0$ **and** $f_y=0$. (Partial derivatives: treat the other letter as a number.)
3. Let $r=f_{xx}$, $s=f_{xy}$, $t=f_{yy}$ and compute $rt-s^2$:

| $rt-s^2$ | $r$ | Result |
|---|---|---|
| $>0$ | $>0$ | minimum |
| $>0$ | $<0$ | maximum |
| $<0$ | | **saddle point** (up in one direction, down in another) |
| $=0$ | | no information |

**Example.** $x^3+y^3-3xy$. $3x^2=3y$ and $3y^2=3x$ give $(0,0)$ and $(1,1)$. $r=6x$, $s=-3$, $t=6y$.
At $(0,0)$: $0-9<0$, saddle. At $(1,1)$: $36-9>0$, $r>0$, minimum, value $-1$.

**With a condition $g(x,y)=0$.** Try in this order:
1. Remove a letter (Move 8), or use symmetry $x=y$, or equal parts.
2. **Lagrange:** $\dfrac{f_x}{g_x}=\dfrac{f_y}{g_y}$ together with the condition. *Meaning:* at the best point the two gradients are parallel.

**Example.** Minimum of $x^2+y^2$ on $3x+4y=10$. $\frac{2x}3=\frac{2y}4$, so $y=\frac43x$. Then $x=\frac65$, $y=\frac85$, value 4. *Formula:* $\frac{100}{25}=4$.

**Matrix form. GATE, IN 2014:** $f=\mathbf x^TA\mathbf x+\mathbf b^T\mathbf x+c$ with $A$ symmetric. **Test the options with $1\times1$ matrices:** $ax^2+bx+c$ has its minimum at $-\frac b{2a}$. Only $-\frac12A^{-1}\mathbf b$ becomes that. Done.

**GATE, ME 2021:** $\frac12\mathbf x^TQ\mathbf x-\mathbf r^T\mathbf x$. Same trick: $\frac12qx^2-rx$ is flat at $x=\frac rq$. The only option that becomes $\frac rq$ is $Q^{-1}\mathbf r$.

**On the unit circle:** the maximum of $\mathbf x^TA\mathbf x$ is the **largest eigenvalue** of $A$, and the minimum is the smallest. For $2x^2+2xy+2y^2$, $A=\begin{bmatrix}2&1\cr1&2\end{bmatrix}$ has eigenvalues 3 and 1.

**"Maximum rate of change" is a different question.** It isn't a maximum of $f$. It is the length of the gradient. **GATE, EE 2023:** $(6,8)$ at $(1,1)$, so 10. (See 13.8 in `Limits_Continuity_Differentiability_From_Zero.md`.)

**Why $rt-s^2$ works.** Near a flat point, $f$ changes by about $\frac12(rh^2+2shk+tk^2)$ when you step by $(h,k)$. This is a quadratic in $\frac hk$. If its discriminant $4s^2-4rt$ is negative, it never changes sign: every direction goes up ($r>0$) or every direction goes down ($r<0$). If it is positive, some directions go up and others down: a saddle.

**Worked, easy.** $f=x^2+y^2-4x-6y+20$.
1. $f_x=2x-4=0$, $f_y=2y-6=0$: the point $(2,3)$.
2. $r=2$, $s=0$, $t=2$: $rt-s^2=4>0$ and $r>0$: minimum.
3. Value $4+9-8-18+20=7$. *Check by squares:* $(x-2)^2+(y-3)^2+7$ ✓.

**Worked, medium (several points).** $f=x^3+y^3-3x-12y+20$.
1. $f_x=3x^2-3=0$: $x=\pm1$. $f_y=3y^2-12=0$: $y=\pm2$. **Four** points.
2. $r=6x$, $s=0$, $t=6y$, so $rt-s^2=36xy$.

| Point | $36xy$ | $r$ | Kind | $f$ |
|---|---|---|---|---|
| $(1,2)$ | $72$ | $6$ | minimum | 2 |
| $(-1,-2)$ | $72$ | $-6$ | maximum | 38 |
| $(1,-2)$, $(-1,2)$ | $-72$ | | saddles | |

**Worked, Lagrange.** Largest $xy$ on $x+2y=8$ ($x,y>0$).
1. $f_x=y$, $f_y=x$; $g_x=1$, $g_y=2$. $\frac y1=\frac x2$, so $x=2y$.
2. Condition: $4y=8$, $y=2$, $x=4$. $xy=8$.
3. *Check another allowed point:* $x=2,y=3$ gives 6. Smaller ✓.

**Common wrong solution:** using $rt-s^2$ in a question **with** a condition. For $xy$ it gives $-1$, "saddle", which is true for the free function but doesn't answer this question.

## 3.7 Type G: least squares and best weights

"Minimize the error" gives a quadratic in one unknown. Move 1 finishes it.

**GATE, CE 2013.** Best $x$ for $2x=3$, $4x=1$. $S=(2x-3)^2+(4x-1)^2$. **Don't expand:** $S'=2\cdot2(2x-3)+2\cdot4(4x-1)=40x-20$. $x=0.5$.
*Shortcut:* for $a_ix=b_i$, $x=\dfrac{\sum a_ib_i}{\sum a_i^2}=\dfrac{6+4}{4+16}=0.5$.

**GATE, EC 2023.** Make $\mathbf v_1-\alpha\mathbf v_2$ as short as possible, with $\mathbf v_1=(1,2,0)$ and $\mathbf v_2=(2,1,3)$. It is the same question: $2\alpha=1$, $\alpha=2$, $3\alpha=0$ as closely as possible. $\alpha=\dfrac{\mathbf v_1\cdot\mathbf v_2}{\mathbf v_2\cdot\mathbf v_2}=\dfrac{2+2+0}{4+1+9}=\dfrac27$.

**GATE, EE 2026.** Minimize $E[(X-\alpha Y)^2]$. Expand: $E(X^2)-2\alpha E(XY)+\alpha^2E(Y^2)$. This is a quadratic **in $\alpha$**: $\alpha=\dfrac{E(XY)}{E(Y^2)}=\dfrac{0.9}9=0.1$. $E(X)$ and $E(Y)$ are extra data to confuse you.

**GATE, IN 2007.** Weights $\alpha$ and $1-\alpha$ on two sensors. Minimize $\alpha^2\sigma_1^2+(1-\alpha)^2\sigma_2^2$. $\alpha\sigma_1^2=(1-\alpha)\sigma_2^2$, so $\alpha=\dfrac{\sigma_2^2}{\sigma_1^2+\sigma_2^2}$. *Check:* if sensor 1 is very bad ($\sigma_1$ huge), $\alpha\to0$ ✓. This check alone removes the wrong options.

**Why squares?** An error can be positive or negative. If you just add errors they cancel. Squares are never negative, so the total is 0 only for a perfect fit.

**Worked: best line through the origin.** Data $(1,2),(2,3),(3,5)$; fit $y=mx$.
1. Errors: $m-2,\ 2m-3,\ 3m-5$. $S=(m-2)^2+(2m-3)^2+(3m-5)^2$.
2. $S'=2(m-2)+4(2m-3)+6(3m-5)=28m-46=0$, so $m=\frac{23}{14}=1.643$.
3. *Formula:* $\frac{\sum xy}{\sum x^2}=\frac{2+6+15}{1+4+9}=\frac{23}{14}$ ✓.
4. *Size check:* the separate slopes are 2, 1.5 and 1.67. The answer is between them ✓.

**Common wrong solution:** averaging the three slopes (1.722). Far points must count more, and squares do that.

## 3.8 Type H: numerical flavour

**GATE, IN 2011.** Find the extremum of $x^3-6x$ with Newton-Raphson from $x_0=1$, two steps. **The equation to solve is $f'=0$, not $f=0$.** $g=3x^2-6$: $x_1=1+\frac36=1.5$, $x_2=1.5-\frac{0.75}9=1.4167$. The exact answer 1.4142 is an option, but they ask for $x_2$.

**GATE, ME 2014.** Minimum of $e^{-x}\sin(100x)$. The exact equation is $\tan100x=100$. **Think instead:** $\sin$ swings 100 times faster than $e^{-x}$ falls. So the lowest point is at the *first* bottom of the sine: $100x=\frac{3\pi}2$, $x=0.047$. Value $-e^{-0.047}=-0.954$. (Official range: $-1.00$ to $-0.94$.)

**What to notice in this type.** The method is given (Newton, two steps), so the *exact* answer is a trap. Write the function you are finding a zero of on the first line. For an extremum it is $f'$. Then use $x_{new}=x-\frac{g(x)}{g'(x)}$, and keep 4 decimals until the end.

---

# 4. Maxima and minima inside EE subjects

The same moves, with different letters. If you know these, you don't need to memorise the formulas.

## 4.1 Maximum power transfer (Network Theory)

- **DC:** $R=r$, $P=\frac{V^2}{4r}$ (Move 6).
- **AC, load $R+jX$, both adjustable:** cancel the reactance, then the same as DC. $Z_L=Z_{th}^*$.
- **AC, only $R$ adjustable**, source $r+jX$: $P=\dfrac{V^2R}{(R+r)^2+X^2}=\dfrac{V^2}{R+2r+\frac{r^2+X^2}R}$. Equal parts: $R=\sqrt{r^2+X^2}=|Z_{th}|$.

**Worked, DC.** $V_{th}=12$ V, $R_{th}=3$ Ω. $R_L=3$ Ω: current $\frac{12}6=2$ A, power $2^2\cdot3=12$ W. *Formula:* $\frac{144}{12}=12$ ✓. *Neighbours:* $R_L=2$ gives $2.4^2\cdot2=11.52$ W and $R_L=4$ gives $1.714^2\cdot4=11.76$ W, both smaller ✓. The efficiency at this point is only 50 %.

**Worked, AC, only $R$ adjustable.** $Z_{th}=3+j4$ Ω, $V=10$ V (RMS). $R=|Z_{th}|=5$ Ω. Total impedance $8+j4$, size $\sqrt{80}$. $P=\frac{100}{80}\cdot5=6.25$ W.
**If $X$ is adjustable too:** $Z_L=3-j4$. $P=\frac{100}{4\cdot3}=8.33$ W. More freedom gives more power ✓.

**Common wrong solution:** when the *source* resistance is the adjustable one. Then $R=r$ is wrong: the load gets the most power when the source resistance is as **small** as possible. Ask "which letter can I change?" first.

## 4.2 Maximum efficiency of a transformer (Machines)

Load fraction $x$, iron loss $P_i$, full-load copper loss $P_c$:

$$\eta=\frac{xS\cos\phi}{xS\cos\phi+P_i+x^2P_c}=\frac{S\cos\phi}{S\cos\phi+\frac{P_i}x+xP_c}$$

Divide by $x$ (Move 6), then equal parts (Move 5): $\frac{P_i}x=xP_c$. So **copper loss = iron loss**, and $x=\sqrt{\dfrac{P_i}{P_c}}$.
With $P_i=1$ kW and $P_c=4$ kW: half load.

**Worked.** 50 kVA, iron loss 400 W, full-load copper loss 900 W, power factor 0.8.
1. $x=\sqrt{\frac{400}{900}}=\frac23$ of full load, so 33.33 kVA.
2. Copper loss there: $\left(\frac23\right)^2\cdot900=400$ W = iron loss ✓.
3. Output: $33.33\times0.8=26.67$ kW. Losses: 0.8 kW.
4. $\eta=\frac{26.67}{27.47}=97.1\%$.
5. *Compare full load:* $\frac{40}{40+1.3}=96.9\%$. Slightly smaller ✓.

**Common wrong solution:** $x=\frac{P_i}{P_c}$ without the square root. Copper loss goes with the **square** of the load.

## 4.3 Maximum torque of an induction motor (Machines)

$T\propto\dfrac{sR_2}{R_2^2+s^2X_2^2}=\dfrac1{\frac{R_2}s+\frac{sX_2^2}{R_2}}$. Equal parts: $s=\dfrac{R_2}{X_2}$, and the maximum is $\propto\dfrac1{2X_2}$. **It doesn't depend on $R_2$.** That famous fact is just Move 5.

**Worked.** $R_2=0.2$ Ω, $X_2=1$ Ω per phase at standstill. Maximum torque at $s=\frac{0.2}1=0.2$. With a synchronous speed of 1500 rpm, that is $1500(1-0.2)=1200$ rpm.
**For maximum torque at starting** we need $s=1$: $R_2=X_2=1$ Ω. So add $0.8$ Ω outside (slip-ring motor). The *size* of the maximum torque stays the same; only its place moves.

## 4.4 Power angle (Power Systems)

$P=\frac{EV}X\sin\delta$: maximum $\frac{EV}X$ at $\delta=90^\circ$ (steady-state stability limit).

**Worked.** $E=1.2$, $V=1.0$, $X=0.6$ (per unit). $P_{max}=\frac{1.2}{0.6}=2$. At $P=1$: $\sin\delta=\frac12$, $\delta=30^\circ$. (150° has the same sine, but it is on the falling side: unstable.)
**Why 90°:** $\frac{dP}{d\delta}=\frac{EV}X\cos\delta=0$. Before 90° more angle gives more power; after it, less.

## 4.5 Economic dispatch (Power Systems)

Minimize $F_1(P_1)+F_2(P_2)$ with $P_1+P_2=P_D$. Lagrange: $\dfrac{dF_1}{dP_1}=\dfrac{dF_2}{dP_2}$. **Equal incremental costs.**
Example: $F_1=0.1P_1^2+10P_1$, $F_2=0.05P_2^2+12P_2$, $P_D=100$. $0.2P_1+10=0.1P_2+12$ gives $P_1=40$, $P_2=60$.

**The example, step by step.**
1. Incremental costs: $F_1'=0.2P_1+10$ and $F_2'=0.1P_2+12$.
2. Equal, with $P_2=100-P_1$: $0.2P_1+10=10-0.1P_1+12$.
3. $0.3P_1=12$: $P_1=40$, $P_2=60$. Both incremental costs are 18 ✓.
4. Total cost: $(160+400)+(180+720)=1460$. *Check* a neighbour, 50/50: $(250+500)+(125+600)=1475$. More expensive ✓.

**Why equal?** If unit 1 made its next MW more cheaply than unit 2, you would shift power to it and save money. You stop only when neither is cheaper.
**With limits:** if unit 1 could give at most 30 MW, then $P_1=30$, $P_2=70$. This is "the turning point is outside, so take the end".

## 4.6 Resonant peak (Control Systems)

$|M|=\dfrac1{\sqrt{(1-u^2)^2+4\zeta^2u^2}}$ with $u=\frac\omega{\omega_n}$. A direct derivative is horrible. **Change it:** drop the root and flip (Move 4), then rename $w=u^2$ (Move 2): minimize $(1-w)^2+4\zeta^2w$. It's a quadratic: $w=1-2\zeta^2$. So $\omega_r=\omega_n\sqrt{1-2\zeta^2}$ and $M_r=\dfrac1{2\zeta\sqrt{1-\zeta^2}}$. It exists only if $w>0$: $\zeta<\frac1{\sqrt2}$. (There's step 2 of Move 2 again: check the range.)

**Worked.** $\zeta=0.5$, $\omega_n=10$ rad/s. $\omega_r=10\sqrt{1-0.5}=7.07$ rad/s. $M_r=\frac1{2(0.5)\sqrt{0.75}}=1.155$.
**No peak:** $\zeta=0.8$ gives $1-2(0.64)=-0.28<0$. So $w$ can't be there; take the end $w=0$. The largest gain is 1, at zero frequency.

## 4.7 Breakaway points of a root locus (Control Systems)

On the real axis, $K$ is a maximum at a breakaway point: $\dfrac{dK}{ds}=0$.
**GATE, IN 2020 (Q.36):** $K=-s(s+2)(s+6)=-(s^3+8s^2+12s)$. $3s^2+16s+12=0$: $s=-0.90$ or $-4.43$. Only $-0.90$ is on the locus. $K=0.90\times1.10\times5.10=5.0$.
**GATE, IN 2011 (Q.32):** $s(s+3)+K(s+5)=0$. $K=-\frac{s^2+3s}{s+5}$; numerator of $K'$: $s^2+10s+15=0$, $s=-5\pm\sqrt{10}$.

**IN 2020, step by step.** Open loop $\frac K{s(s+2)(s+6)}$.
1. *Which part of the real axis is on the locus?* Points with an odd number of poles to their right: between $-2$ and 0, and left of $-6$.
2. $1+\frac K{s(s+2)(s+6)}=0$ gives $K=-(s^3+8s^2+12s)$.
3. $\frac{dK}{ds}=0$: $3s^2+16s+12=0$, $s=\frac{-16\pm\sqrt{256-144}}6=\frac{-16\pm10.58}6$, so $-0.90$ or $-4.43$.
4. $-4.43$ is between $-6$ and $-2$: not on the locus. Reject it. The breakaway point is $-0.90$.
5. *Check:* $K(-0.90)=5.05>0$ ✓. At $-4.43$, $K=-16.9<0$, which also shows it isn't allowed.

---

# 5. Stuck? What to do next

Go down this ladder. Move on after 30 seconds at any step.

1. **Name the type** with the table in Part 0.
2. **Look before you differentiate.** Square? Sine? Equal parts? Never negative?
3. **Change it.** Rename, take $\ln$, divide top and bottom, square it, drop constants.
4. **Differentiate, and factor $f'$ at once.** Don't expand.
5. **$f'=0$ can't be solved by hand?** You probably skipped step 3. Or test the options in $f'$: one of them gives 0.
6. **Work from the options.** For "maximum value" options, compute $f$ at each candidate. For "at $x=$" options, put each into $f$ and compare. Remember that the ends count.
7. **Calculator scan (NAT).** Compute $f$ at 5 points across the interval. Zoom in near the best. Three rounds give 2 decimals, because a curve is flat near its top: a small error in $x$ hardly changes the value.
8. **Letters in the options?** Put easy numbers for them (like the $1\times1$ matrix).

| This stalls | Switch to |
|---|---|
| quotient rule getting long | Move 6, or flip it |
| product of three things | $\ln$ |
| root in the function | square it |
| two letters | remove one, or symmetry $x=y$ |
| $f'=0$ has no solution | corner or end point |
| $f''=0$ | sign of $f'$, or series |
| $rt-s^2=0$ | look at $f$ along $y=x$ and $y=-x$ |

---

# 6. Traps and exam tactics

## 6.1 The traps GATE uses

1. **The local maximum is offered as an option, but the end is bigger.** (EE 2012, EC 2017, ME 2025)
2. **The turning point is the wrong kind.** (EC 2022)
3. **The turning point is outside the interval.** (EE 2014, ME 2007)
4. **Value or place?** (CE 2016: both 2 and $-2$ are options)
5. **Right working, wrong letter.** (EC 2016: 30 is $x$, 40 is the side)
6. **$f'$ doesn't exist at the answer.** (EE 2014)
7. **Global for a cubic on all real numbers:** never exists. (EC 2025)
8. **One minimum value, many points.** (EE 2025)
9. **A renamed variable with a limited range.** ($\cos x=2$)
10. **A true-looking statement that needs an extra condition.** (EE 2024)

## 6.2 The 10-second check

- Compute $f$ a little to the left and right of your answer. Is it really the highest or lowest?
- Did you look at **both ends**?
- Units and sign: an area can't be negative.
- Extreme case: does the formula make sense when one letter is 0 or huge?

**Check by type**

| Type | Check |
|---|---|
| value on an interval | no other row of your table beats it, and both ends are in the table |
| place of a local extremum | put it into $f'$: you must get 0; then look at the sign on both sides |
| word problem | the condition still holds with your numbers, and the lengths are positive |
| two letters with a condition | try one other allowed point: it must be worse |
| two letters, no condition | put the point into **both** partials |
| theory statement | try to break it with $x^2-5$, $e^x$, $x^3$, $x^4$, $\lvert x\rvert$ |

## 6.3 Time

- 1 mark: 60 to 90 seconds. Interval question with a cubic: 2 minutes.
- For NAT there is no negative marking, so always write something.
- **MSQ:** test each statement separately, with a counter-example ready.

---

# 7. One-page revision sheet

**Candidates:** $f'=0$, $f'$ doesn't exist, ends.
**Kind:** $+\to-$ max; $-\to+$ min; $f''>0$ min; $f''<0$ max; $f''=0$ no information.
**Closed interval:** roots inside + both ends, compare values.

| Shape | Answer |
|---|---|
| $ax^2+bx+c$ | at $-\frac b{2a}$, value $c-\frac{b^2}{4a}$ |
| $ax+\frac bx$, $x>0$ | min $2\sqrt{ab}$ at $\sqrt{b/a}$ |
| $\frac x{x^2+a}$ | max $\frac1{2\sqrt a}$ at $\sqrt a$ |
| $a\sin x+b\cos x$ | $\pm\sqrt{a^2+b^2}$ |
| $x^ne^{-ax}$ | max at $\frac na$ |
| $x^{1/x}$ | max at $e$ |
| $x^x$ | min at $\frac1e$ |
| $x^my^n$, $x+y=S$ | share $S$ in ratio $m:n$ |
| $x^2+y^2$ on $ax+by=c$ | $\frac{c^2}{a^2+b^2}$ |
| $ax+by$ on $x^2+y^2=1$ | $\pm\sqrt{a^2+b^2}$ |
| rectangle in ellipse | $2ab$ |
| det of symmetric $2\times2$, trace $T$ | max $\frac{T^2}4$ |
| $\sum(a_ix-b_i)^2$ | $x=\frac{\sum a_ib_i}{\sum a_i^2}$ |
| $\mathbf x^TA\mathbf x+\mathbf b^T\mathbf x$ | $-\frac12A^{-1}\mathbf b$ |
| cubic, $a>0$ | smaller root max, larger root min |
| normal curve | top at $\mu$, inflection at $\mu\pm\sigma$ |
| $f(x,y)$ | $rt-s^2>0$: $r>0$ min, $r<0$ max; $<0$ saddle |

**Order of work:** understand (value or place? local or global?), name the type, choose the method (1.6), carry through, check (6.2).
**Tests need conditions:** $f''$ test only where $f'=0$; equal parts only if positive and reachable; $\ln$ only if $f>0$ (1.5).
**If the derivative is long:** square? rename? $\ln$? divide? equal parts? remove a letter?

---

# 8. Every GATE question, with its section

The full text is in `Maxima_Minima_Questions.md`. ✓ means the answer matches the official GATE key printed in the paper PDF; the other papers have no key in the repo. **Cover the last two columns and try to say the key step.** That is the best revision for this topic.


## EE

| Question | Section | Answer | Key step |
|---|---|---|---|
| EE 2008, Q.34 | Move 11 | **(B)** only two minima | A square is never negative, so the minima are where $x^2-4=0$: $x=\pm2$. (At 0 there is a maximum.) |
| EE 2009, Q.38 | 3.4 | **(C)** cannot have more than two extrema and more than three zero crossings | $f'$ is a quadratic: at most 2 roots. $f$ is a cubic: at most 3 roots, and at least 1. $x^3$ kills (D). |
| EE 2010, Q.26 | 3.2 | **(D)** a maximum | $\frac{\sin t}t\approx1-\frac{t^2}6<1$ on both sides. (Take $f(0)=1$.) |
| EE 2011, Q.27 | Move 1 | **(C)** only a maxima at $x=1$ | $=4-(x-1)^2$: a cap with one top. |
| EE 2012, Q.27 ✓ | 1.4 | **(C)** $41$ | $f'=3(x-2)(x-4)$. $f(1)=21$, $f(2)=25$, $f(4)=21$, $f(6)=41$. **Trap:** 25 is only the local maximum. |
| EE 2014 Set 1, Q.2 ✓ | Move 3 | **(A)** $e^{-1}$ | $f'=(1-x)e^{-x}=0$ at $x=1$. $f(1)=\frac1e$. |
| EE 2014 Set 2, Q.28 ✓ | 3.1 | **(B)** $28$ | $f'=3(x-4)(x+2)$. Only $-2$ is inside. $f(-3)=118$, $f(-2)=128$, $f(3)=28$. The minimum is at an end. |
| EE 2014 Set 2, Q.3 ✓ | Move 11 | **(C)** $1$ | It is $(\sqrt[3]{x-1})^2\ge0$, and it is 0 at $x=1$. ($f'$ does not exist there.) |
| EE 2015 Set 1, Q.13 ✓ | Move 8 | **$9$** | $ad$ with $a+d=-6$ is largest when $a=d=-3$. (Take $bc=0$; this assumes a symmetric matrix, so $-bc\le0$.) |
| EE 2015 Set 1, Q.36 ✓ | 3.3 | **(B)** $\frac1{3\sqrt3}$ | $(\lambda+1)(\lambda+2)(\lambda+3)=-2a$. Rename $u=\lambda+2$: $2a=u-u^3$. Three real roots need $2a$ up to the local maximum $\frac2{3\sqrt3}$. |
| EE 2015 Set 2, Q.5 (Aptitude) ✓ | Move 10 | **(C)** 0, 1 | $\vert x\vert$ is smallest at 0. |
| EE 2016 Set 1, Q.1 ✓ | Move 11 | **$0$** | On $[1,2]$ the signs are $(+)(+)(-)$, so $f\le0$. It is 0 at both ends. |
| EE 2018, Q.43 ✓ | 3.1 | **$12$** | $f'=(9x-5)(x-1)$. $f(0)=6$, $f(\frac59)=7.1$, $f(1)=7$, $f(2)=12$. |
| EE 2020, Q.26 ✓ | 3.1 | **(A)** 7 and 1/4 | The bottom is at $x=-\frac b{2a}=-\frac12$: $y=\frac14$. Ends: $y(-2)=7$, $y(0)=1$. |
| EE 2021, Q.3 ✓ | 3.4 | **(C)** exactly one local minimum in $(0,1)$ | $f''>0$: the slope always increases, so it is 0 only once. A cup has one bottom. |
| EE 2023, Q.65 | 3.6 | **$10$** | The maximum rate is the length of the gradient: $(2x_1+3+x_2,\ 4x_2+3+x_1)=(6,8)$, and $\sqrt{36+64}=10$. |
| EE 2024, Q.43 | 3.4 | **(B)** $f(t)$ cannot have two distinct local minima. | Test with $e^t$ (no minimum at all: A is false) and $t^2-5$ (negative minimum: D is false). A cup has at most one bottom. |
| EE 2025, Q.11 | Move 2 | **(B)** The number of elements in the set $S$ is infinite. | Put $t=x+y$: $(t-1)^2+t^2$ is least at $t=\frac12$. Every point of the line $x+y=\frac12$ works. |
| EE 2026, Q.64 | 3.7 | **$0.1$** | Expand: $4-1.8\alpha+9\alpha^2$. Bottom at $\alpha=\frac{1.8}{18}$. $E(X)$ and $E(Y)$ are not needed. |

## EC

| Question | Section | Answer | Key step |
|---|---|---|---|
| EC 2007, Q.22 | 3.1 | **(A)** $18$ | A cup has its maximum at an end: $f(-4)=18$, $f(4)=10$. ($-2.25$ is the minimum.) |
| EC 2008, Q.4 | Move 5 | **(A)** $2$ | The product of the two parts is 1, so the sum is least when they are equal: $1+1$. |
| EC 2010, Q.26 | Move 3 | **(A)** maximum at $x=e$ | Take $\ln$: $y=\frac{\ln x}x$, $y'=\frac{1-\ln x}{x^2}$: plus before $e$, minus after. |
| EC 2012, Q.46 ✓ | 1.4 | **(C)** $41$ | $f'=3(x-2)(x-4)$. $f(1)=21$, $f(2)=25$, $f(4)=21$, $f(6)=41$. **Trap:** 25 is only the local maximum. |
| EC 2014 Set 2, Q.28 ✓ | Move 8 | **$49$** | $ad-b^2$: take $b=0$, then $a+d=14$ gives $7\cdot7$. |
| EC 2014 Set 2, Q.3 ✓ | Move 2 | **(A)** $t=\log_e4$ | Put $u=e^{-t}$: $u-2u^2$ is largest at $u=\frac14$, so $t=\ln4$. |
| EC 2014 Set 3, Q.1 ✓ | 3.2 | **$0$** | $f'=\frac1{1+x}-1=0$ at $x=0$. |
| EC 2014 Set 3, Q.26 ✓ | 3.1 | **$6$** | $f'=6(x-1)(x-2)$. $f(0)=-3$, $f(1)=2$, $f(2)=1$, $f(3)=6$. |
| EC 2014 Set 4, Q.29 ✓ | Move 4 | **(C)** $60^\circ$ | Side $x$, hypotenuse $k-x$. Maximise $4A^2=x^2(k^2-2kx)$: $x=\frac k3$, so $\cos\theta=\frac{k/3}{2k/3}=\frac12$. |
| EC 2015 Set 1, Q.38 ✓ | 3.3 | **(B)** starts at 1, rises to a peak, then falls towards 0 | $f(0)=1$ and $f'=e^{-x}(x-x^2)=xe^{-x}(1-x)$: rises until $x=1$, then falls. |
| EC 2015 Set 1, Q.39 ✓ | Move 9 | **$1$** | Area $4xy=2\cdot x\cdot2y$. With $x^2+(2y)^2=1$, $x\cdot2y\le\frac12$. Area 1. (In general $2ab$.) |
| EC 2016 Set 2, Q.10 (Aptitude) ✓ | Move 8 | **(B)** $40$ | $4s+6x=340$, area $s^2+2x^2$. Put $s=85-1.5x$ and differentiate: $-3s+4x=0$, so $x=30$, $s=40$. **Trap:** 30 is $x$, not $s$. |
| EC 2016 Set 2, Q.3 ✓ | 3.3 | **(B)** $f(x)$ increases, then decreases and increases again. | $f'=3x(x-2)$: $+$ before 0, $-$ between 0 and 2, $+$ after 2. |
| EC 2017 Set 2, Q.30 ✓ | 3.1 | **$-100$** | The local minimum at $x=1$ is only $-\frac23$. At the end $x=-100$ the cube is hugely negative. **Trap:** answering 1. |
| EC 2022, Q.36 | 3.1 | **(B)** $1$ | $f'=\frac8x-2x=0$ at $x=2$, but that is a **maximum**. Ends: $f(1)=2$, $f(e)=3.6$. |
| EC 2023, Q.11 | 3.7 | **(C)** $\frac{2}{7}$ | $\alpha=\frac{\mathbf v_1\cdot\mathbf v_2}{\mathbf v_2\cdot\mathbf v_2}=\frac4{14}$. |
| EC 2025, Q.25 | Move 12 | **(A, B)** | A cubic goes to $\pm\infty$, so no global ones. $f'=6(x+1)(x-2)$: $-1$ is a local **max**, 2 a local **min**. |
| EC 2025, Q.32 | 3.1 | **$0.25$** | Try $t^m$: $m=1,2$. $y=At+Bt^2$, $A=1$, $B=-1$. Maximum of $t-t^2$ at $t=\frac12$. |

## IN

| Question | Section | Answer | Key step |
|---|---|---|---|
| IN 2007, Q.23 | Move 3 | **(C)** $e^{\sqrt{2}}$ | $=e^{\sin x-\cos x}$, and $\sin x-\cos x$ is at most $\sqrt{1+1}$. |
| IN 2007, Q.32 | 3.7 | **(A)** $\frac{\sigma_2^2}{\sigma_1^2+\sigma_2^2}$ | Variance $\alpha^2\sigma_1^2+(1-\alpha)^2\sigma_2^2$. Derivative 0: $\alpha\sigma_1^2=(1-\alpha)\sigma_2^2$. The better sensor gets more weight. |
| IN 2008, Q.23 | Move 1 | **(C)** $4$ | $(x-3)^2$: the farthest point from 3 is 5, so $2^2$. |
| IN 2011, Q.29 | 3.8 | **(C)** $\frac{17}{12}$ | Solve $g=3x^2-6=0$: $x_1=1-\frac{-3}6=1.5$, $x_2=1.5-\frac{0.75}9=1.4167$. **Trap:** 1.4142 is the exact root. |
| IN 2012, Q.29 ✓ | 1.4 | **(C)** $41$ | $f'=3(x-2)(x-4)$. $f(1)=21$, $f(2)=25$, $f(4)=21$, $f(6)=41$. **Trap:** 25 is only the local maximum. |
| IN 2013, Q.37 | Move 7 | **(D)** $\sqrt{2}$ | $y=\cos t+\sin t$, amplitude $\sqrt{1+1}$. |
| IN 2014, Q.26 ✓ | 3.6 | **(C)** $-\frac{\mathbf A^{-1}\mathbf b}2$ | Try $n=1$: $ax^2+bx+c$ has its bottom at $-\frac b{2a}$. Only (C) becomes that. |
| IN 2016, Q.26 ✓ | 3.1 | **$-13$** | $f'=2x^2(3-2x)\ge0$ on $[-1,1]$: always rising, so the minimum is at the left end: $-2-1-10$. |
| IN 2020, Q.31 ✓ | Move 8 | **$0.5$** | Symmetric, so $x=y=\frac12$. Or: distance from origin to the line is $\frac1{\sqrt2}$; square it. |
| IN 2021, Q.23 ✓ | Move 1 | **$100$** | $125-(x-5)^2$: a cap with top at 5, so the lowest is the far end: $f(10)=100$. |
| IN 2022, Q.28 | Move 3 | **$-3$** | Negative only for $x<0$. Put $x=-t$: $-t^3e^{-t}$, and $t^3e^{-t}$ is largest at $t=\frac31$. |
| IN 2023, Q.57 | Move 10 | **$1$** | The curves cross where $x^2-2x-3=0$: $x=-1,3$. Between them the line is on top and falls to $g(3)=1$; after 3 the parabola rises. |

## ME

| Question | Section | Answer | Key step |
|---|---|---|---|
| ME 2007, Q.1 | 3.1 | **(B)** $1$ | 0 is not in the interval. $y$ rises on $[1,5]$, so take $x=1$. |
| ME 2009, Q.24 | Move 11 | **(A)** $1$ | Minimise $D^2=x^2+y^2+z^2=x^2+y^2+xy+1$. The first three terms are never negative, so $D^2\ge1$. |
| ME 2012, Q.24 ✓ | 3.2 | **(D)** a point of inflection | $f'=3x^2$ is 0 at 0 but does not change sign; $f''=6x$ does. |
| ME 2014 Set 2, Q.5 ✓ | 3.8 | **$-0.954$** | $e^{-x}$ hardly changes while $\sin$ swings fast. First low point: $100x=\frac{3\pi}2$, $x=0.047$, so $-e^{-0.047}$. |
| ME 2015 Set 2, Q.12 ✓ | Move 10 | **(A)** a minimum | $\vert x\vert\ge0$, and it is 0 at $x=0$. The missing derivative doesn't matter. |
| ME 2016 Set 1, Q.26 ✓ | 3.1 | **$-5$** | $f'=6x(x-1)$. $f(-1)=-5$, $f(0)=0$, $f(1)=-1$, $f(2)=4$. |
| ME 2016 Set 3, Q.10 (Aptitude) ✓ | Move 8 | **(B)** $40$ | $4s+6x=340$, area $s^2+2x^2$. Put $s=85-1.5x$ and differentiate: $-3s+4x=0$, so $x=30$, $s=40$. **Trap:** 30 is $x$, not $s$. |
| ME 2018 Set 2, Q.4 (Aptitude) ✓ | 3.5 | **(A)** The circle has the largest area. | For a fixed perimeter, the rounder the shape the larger the area. |
| ME 2021 Set 2, Q.27 ✓ | 3.6 | **(B)** $Q^{-1}\mathbf r$ | $1\times1$ test: $\frac12qx^2-rx$ is flat at $x=\frac rq$. |
| ME 2023, Q.48 | Move 5 | **$8$** | Fixed product, least sum: equal sides. $2\times2$ square. |
| ME 2024, Q.15 | 3.4 | **(B)** $\nabla f(\mathbf x_0)^T\mathbf p=0$ and $\mathbf p^T\nabla^2f(\boldsymbol\psi)\mathbf p>0$ | It is $f'=0$, $f''>0$ written for two variables: slope part zero, squared part positive. |
| ME 2025, Q.36 | 3.1 | **(A)** $0$ | $f'=6(x-1)(x-2)$. $f(0)=0$, $f(1)=5$, $f(2)=4$, $f(3)=9$. **Trap:** 4 is only the local minimum. |

## CE

| Question | Section | Answer | Key step |
|---|---|---|---|
| CE 2010, Q.31 | Move 1 | **(A)** is a minimum equal to 10/3 | $4(x-1)^2+6(y-\frac13)^2+8-4-\frac23$. Squares are positive, so it is a minimum, $\frac{10}3$. |
| CE 2011, Q.65 (Aptitude; also in CH and ME) | Move 5 | **(A)** $5$ | Equal parts: $4q=\frac{100}q$, $q^2=25$. |
| CE 2012, Q.57 (Aptitude; also in CH and ME) ✓ | Move 1 | **(A)** $5$ | Profit $=50q-5q^2$: turning point $\frac{50}{10}$. **Trap:** 10 is where the profit is 0. |
| CE 2012, Q.61 (Aptitude; also in CH and ME) ✓ | Move 1 | **(B)** 10 meters | Top at $x=\frac2{0.2}=10$: $y=20-10$. |
| CE 2013, Q.1 | 3.7 | **$0.5$** | $S=(2x-3)^2+(4x-1)^2$. $S'=4(2x-3)+8(4x-1)=40x-20$. |
| CE 2015 Set 2, Q.11 ✓ | 3.4 | **(D)** $f'(x_0)=0$ and $f''(x_0)>0$ | Flat, and bending up. (Strictly this is only sufficient: $x^4$ has a minimum with $f''=0$.) |
| CE 2016 Set 2, Q.2 ✓ | Move 1 | **(D)** −2 (minimum) | $(x-2)^2-2$. **Trap:** 2 is the place, $-2$ is the value. |
| CE 2018 Set 1, Q.3 ✓ | 1.2 | **(D)** neither local maximum nor local minimum | $f'=3x^2$ is positive on both sides: it keeps rising. |
| CE 2019 Set 1, Q.26 ✓ | Move 3 | **(B)** The function $\sqrt[x]{x}$, ($x>0$), has the global minima at $x=e$ | $\sqrt[x]x=x^{1/x}$ has its **maximum** at $e$. |
| CE 2022 Set 1, Q.45 | Move 10 | **(A, B)** | The lines cross at $x=2$: $f=1+\vert x-2\vert$, a V with its corner at 2. |
| CE 2022 Set 2, Q.36 | 3.3 | **(B)** Only statements I, II and IV are correct. | $f=(x-1)(x-2)(x-3)$: up then down between the roots, one max and one min. $f''=6x-12$ is negative before 2, so III is false. |
| CE 2024 Set 2, Q.14 | 3.2 | **(B)** Minima point | $f'=3(x^2-9)=0$ at 3 (inside), $f''(3)=18>0$. $f''=0$ at 0, which is outside. |
| CE 2025 Set 1, Q.48 | 3.1 | **$3$** | $h'=x(4-3x)$. $h(-1)=3$, $h(0)=0$, $h(\frac43)=1.19$, $h(1.5)=1.13$. The end wins. |
| CE 2025 Set 2, Q.44 | Move 12 | **(A, D)** | $f'=3(x-2)(x-3)$. For a positive cubic the smaller root is the max, the larger the min. |

## CH

| Question | Section | Answer | Key step |
|---|---|---|---|
| CH 2008, Q.27 | 3.3 | **(B)** $x=\mu+\sigma,\ \mu-\sigma$ | Put $z=\frac{x-\mu}\sigma$. $(e^{-z^2/2})''=(z^2-1)e^{-z^2/2}=0$ at $z=\pm1$. |
| CH 2010, Q.50 | Move 5 | **(B)** $141$ | Cost per tonne $=45000+5P+\frac{100000}P$. Equal parts: $P^2=20000$. |
| CH 2013, Q.47 | 3.5 | **$217$** | Daily profit $=N(500-0.2N^{1.3})-20000$. Derivative: $500=0.46N^{1.3}$. |
| CH 2014, Q.4 ✓ | 3.4 | **(A)** first derivative | At a minimum $f'=0$, so that term vanishes. |
| CH 2018, Q.3 (Aptitude) ✓ | 3.3 | **(B)** $(\frac\pi2,\pi)$ | Need $\cos x<0$ and $-\sin x<0$: second quarter. |
| CH 2018, Q.30 ✓ | 3.5 | **(D)** $\dfrac{\sin\theta_L}{\sin\theta_S}=\dfrac{V_L}{V_S}$ | $T=\frac{\sqrt{x^2+b^2}}{V_L}+\frac{\sqrt{(d-x)^2+f^2}}{V_S}$. $T'=0$ gives $\frac{\sin\theta_L}{V_L}=\frac{\sin\theta_S}{V_S}$. |
| CH 2020, Q.27 ✓ | 3.1 | **(C)** $16$ | $f'=-5(x-1)(x-3)$: minimum at 1, maximum at 3. $f(3)=16$, and $f(0.5)=10.8$. |
| CH 2022, Q.14 | Move 3 | **(A)** $e$ | Take $\ln$: $e\ln x-x$, derivative $\frac ex-1=0$. |

---

# 9. Practice: 25 questions with answers

All new, easy to hard. Time: 50 minutes. The answers were checked by computer (theory statements by counter-examples).
**Before each one, write the type and the method you will use** (direct, or a move)**.** 21 or more correct means you are ready for the 100-question set, `GATE_Practice_Problems_for_Maxima_Minima.md`.


## Easy (1 mark each)

**1.** The minimum value of $x^2-8x+20$ is ______. *(NAT)*

**2.** The maximum value of $x^3-12x+1$ on $[-3,5]$ is ______. *(NAT)*

**3.** The minimum value of $x^3-12x+1$ on $[0,1]$ is *(MCQ)*

(A) $1$ &emsp; (B) $-15$ &emsp; (C) $-10$ &emsp; (D) $-11$

**4.** For $x>0$, the minimum value of $4x+\dfrac9x$ is ______. *(NAT)*

**5.** The maximum value of $5\sin x-12\cos x+3$ is ______. *(NAT)*

**6.** The derivative of $f$ is $f'(x)=x^2(x-1)^3(x-4)$. The number of points where $f$ has a local maximum or minimum is *(MCQ)*

(A) $0$ &emsp; (B) $1$ &emsp; (C) $2$ &emsp; (D) $3$

**7.** The value of $x$ at which $f(x)=x^3e^{-2x}$ ($x>0$) is maximum is ______. *(NAT)*

**8.** The maximum value of $\dfrac x{x^2+9}$ for real $x$ is *(MCQ)*

(A) $\frac{1}{3}$ &emsp; (B) $\frac{1}{6}$ &emsp; (C) $\frac{1}{9}$ &emsp; (D) $\frac{1}{18}$


## GATE level (2 marks each)

**9.** The minimum value of $\sin^2x-4\sin x+1$ is *(MCQ)*

(A) $-3$ &emsp; (B) $-2$ &emsp; (C) $1$ &emsp; (D) $-4$

**10.** A rectangular field is made against a straight wall with 100 m of fence on the other three sides. The largest possible area in m² is ______. *(NAT)*

**11.** Equal squares are cut from the corners of an 18 cm × 18 cm sheet, and the sides are folded up to make an open box. The largest volume in cm³ is ______. *(NAT)*

**12.** The shortest distance from the point $(1,0)$ to the curve $y^2=4x$ is ______. *(NAT)*

**13.** Let $f(x)=|x^2-1|$ for real $x$. Which statements are true? *(MSQ)*

(A) $f$ has local minima at $x=-1$ and $x=1$ &emsp; (B) $f'(1)=0$ &emsp; (C) $f$ has a local maximum at $x=0$ &emsp; (D) $f$ has no global maximum

**14.** $f''(x)>0$ for every real $x$. Which statements **must** be true? *(MSQ)*

(A) $f'$ is increasing &emsp; (B) $f'(x)=0$ for at least one $x$ &emsp; (C) $f'(x)=0$ for at most one $x$ &emsp; (D) $f$ has a global minimum

**15.** For $f(x,y)=x^3+y^3-3xy$, the points $(0,0)$ and $(1,1)$ are, respectively, *(MCQ)*

(A) a minimum and a maximum &emsp; (B) a saddle point and a maximum &emsp; (C) a saddle point and a minimum &emsp; (D) both saddle points

**16.** The minimum value of $x^2+y^2$ when $3x+4y=10$ is ______. *(NAT)*

**17.** $x$ and $y$ are positive and $x+y=12$. The maximum value of $xy^2$ is ______. *(NAT)*

**18.** The minimum value of $\max\lbrace x^2,\ 6-x\rbrace$ over all real $x$ is ______. *(NAT)*


## Hard (2 marks each)

**19.** The maximum value of $2x^2+2xy+2y^2$ on the circle $x^2+y^2=1$ is ______. *(NAT)*

**20.** A transformer has 800 W iron loss and 1800 W full-load copper loss. The fraction of full load at which its efficiency is maximum is ______ (round off to 2 decimal places). *(NAT)*

**21.** The largest whole number $k$ for which $f(x)=x^3+kx^2+12x+5$ never decreases is ______. *(NAT)*

**22.** The number of real solutions of $e^x=3x$ is *(MCQ)*

(A) $0$ &emsp; (B) $1$ &emsp; (C) $2$ &emsp; (D) $3$

**23.** The maximum value of $\dfrac1{(1-u^2)^2+u^2}$ for real $u$ is ______ (round off to 2 decimal places). *(NAT)*

**24.** Let $f(x)=x^{1/3}(x-4)$ for real $x$. Which statements are true? *(MSQ)*

(A) $f$ has a local extremum at $x=0$ &emsp; (B) $f$ has a local minimum at $x=1$ &emsp; (C) the minimum value of $f$ is $-3$ &emsp; (D) $f'(0)$ does not exist

**25.** $x>0$. The minimum value of $x^2+\dfrac{54}x$ is ______. *(NAT)*


## Quick answer key

For fast marking. The method for each question is in the next part.

| | | | | |
|---|---|---|---|---|
| 1: **4** | 2: **66** | 3: **C** | 4: **12** | 5: **16** |
| 6: **C** | 7: **1.5** | 8: **B** | 9: **B** | 10: **1250** |
| 11: **432** | 12: **1** | 13: **A,C,D** | 14: **A,C** | 15: **C** |
| 16: **4** | 17: **256** | 18: **4** | 19: **3** | 20: $0.67$ ≈ **0.667** |
| 21: **6** | 22: **C** | 23: $1.33$ ≈ **1.333** | 24: **B,C,D** | 25: **27** |

## Methods

| Q | Answer | Method (section or move first) |
|---|---|---|
| 1 | **$4$** | Move 1: $(x-4)^2+4$. |
| 2 | **$66$** | 3.1: $f'=3(x-2)(x+2)$. $f(-3)=10$, $f(-2)=17$, $f(2)=-15$, $f(5)=66$. |
| 3 | **(C)** $-10$ | 3.1: the turning points $\pm2$ are outside, so only the ends count: $f(0)=1$, $f(1)=-10$. **Trap:** $-15$. |
| 4 | **$12$** | Move 5: $2\sqrt{36}$, at $x=\frac32$. |
| 5 | **$16$** | Move 7: $\sqrt{25+144}+3$. |
| 6 | **(C)** $2$ | Move 12: only roots of odd power (1 and 4) change the sign. |
| 7 | **$1.5$** | Move 3: $3\ln x-2x$, so $\frac3x=2$. Pattern $\frac na$. |
| 8 | **(B)** $\frac{1}{6}$ | Move 6: $\frac1{x+9/x}$, bottom at least 6. |
| 9 | **(B)** $-2$ | Move 2: $u=\sin x$ in $[-1,1]$. The turning point $u=2$ isn't allowed, so $u=1$: $1-4+1$. **Trap:** $-3$. |
| 10 | **$1250$** | 3.5: sides $x,x$ and $100-2x$. $2x(100-2x)$ has fixed sum, so $2x=50$: $25\times50$. |
| 11 | **$432$** | 3.5: cut $\frac a6=3$. $3\times12\times12$. |
| 12 | **$1$** | 3.5: $D^2=(x-1)^2+4x=(x+1)^2$, but $x\ge0$ on the curve, so $x=0$. |
| 13 | **(A, C, D)** | Moves 10 and 11: $f\ge0$, and it is 0 at $\pm1$ (corners, so $f'(1)$ doesn't exist). Between them it is $1-x^2$: a cap. |
| 14 | **(A, C)** | 3.4: $e^x$ kills (B) and (D). An increasing $f'$ can be 0 only once. |
| 15 | **(C)** a saddle point and a minimum | 3.6: $rt-s^2=36xy-9$: $-9$ at the origin, $27$ at $(1,1)$ with $r=6>0$. |
| 16 | **$4$** | Move 8: $\frac{c^2}{a^2+b^2}=\frac{100}{25}$. |
| 17 | **$256$** | Move 5: share 12 in the ratio $1:2$: $x=4$, $y=8$. $4\times64$. |
| 18 | **$4$** | Move 10: they cross where $x^2+x-6=0$: $x=-3$ (value 9) and $x=2$ (value 4). Between them the line falls to 4. |
| 19 | **$3$** | 3.6: largest eigenvalue of $\begin{bmatrix}2&1\cr1&2\end{bmatrix}$. Or: $2+2xy$, and $xy\le\frac12$. |
| 20 | **$0.67$** | 4.2: $\sqrt{\frac{800}{1800}}=\frac23$. |
| 21 | **$6$** | 3.3: $f'=3x^2+2kx+12\ge0$ needs $4k^2\le144$. At $k=6$, $f'=3(x+2)^2\ge0$ ✓. |
| 22 | **(C)** $2$ | 3.3: $e^x-3x$ has one minimum, at $\ln3$, with value $3-3\ln3<0$, and rises to $\infty$ on both sides. |
| 23 | **$1.33$** | 4.6: $w=u^2$: the bottom is $w^2-w+1$, least at $w=\frac12$ (allowed), value $\frac34$. |
| 24 | **(B, C, D)** | 1.3: $f'=\frac{4(x-1)}{3x^{2/3}}$. Its sign changes at 1 but **not** at 0. A point where $f'$ doesn't exist is only a candidate. |
| 25 | **$27$** | Move 5: split $\frac{27}x+\frac{27}x$. The product is 729, so each part is 9: $x=3$. |
