# Limits, Continuity and Differentiability from Zero to GATE

This guide starts from school algebra and ends at the hardest questions GATE has asked on these topics. You need nothing else before it.

**The marks need five skills, not one:**

| Skill | The question to ask yourself | Where it is taught |
|---|---|---|
| 1. Concept | What does the word mean, and is this rule **allowed** here? | Chapter 2, 7.1, 8.1, 9.1, 9.7 |
| 2. Recognise | Which type is it? | signals in Chapter 3; tables in 7.10, 8.8, 9.6 |
| 3. Choose | Which method is shortest for *this* question? | 2.5, 7.10, 8.8, 9.6, 10.6, Chapter 11 |
| 4. Change | Does the question need rewriting first? (Often it doesn't.) | Chapter 3, 13.2 |
| 5. Finish and check | Is every line right, and does the answer make sense? | 7.11, 8.9, 9.8, 10.1, 10.4, 13.12 |

Changing the question (Chapter 3) is **one** skill out of the five. It gets a long chapter because there are many small tricks, not because it earns all the marks. Many continuity, differentiability and mean value questions need no trick at all: they need the right condition and careful working.

## How to use this guide

| Days | Read | Then practise |
|---|---|---|
| 1-2 | Chapters 1 and 2 | Limits set, Q.1-15 |
| 3-6 | Chapter 3, two or three moves a day | Limits set, Q.16-40 |
| 7-8 | Chapters 4, 5 and 6 | Limits set, Q.41-80 |
| 9 | Chapter 10 (exam tricks) | Limits set, Q.81-100, timed |
| 10-12 | Chapter 7 | Continuity set |
| 13-16 | Chapters 8 and 9 | Differentiability set |
| 17-19 | Chapter 13 | `GATE_Practice_Extra_Tools_and_Mixed_Tests.md`, Part A |
| 20 and 27 | Chapter 11 (revision sheet) | Mixed test 1, then Mixed test 2 a week later |

**Rule for every example:** cover the solution. Say the **type**, the **method**, and **why that method is allowed**. Try for 2 minutes, then read. Reading solutions without trying feels like learning but isn't.

Some worked examples here come back in the practice sets. Solve them again there without looking.

The practice sets are `GATE_Practice_Problems_for_Limits.md`, `..._for_Continuity.md` and `..._for_Differentiability.md`.

## Contents

1. Basics you need first
2. What a limit is, **and the five steps for every question (2.5)**
3. The 14 moves: what to do when the direct way doesn't work
4. Shortcuts: small-x replacements and series
5. Special types of limits
6. Limits inside EE subjects
7. Continuity (**which method: 7.10, full solution and checks: 7.11**)
8. Differentiability (**which method: 8.8, full solution and checks: 8.9**)
9. Mean value theorems (**which theorem: 9.6, when they fail: 9.7**)
10. Exam tricks, and choosing between two methods
11. One-page revision sheet
12. Every GATE question, and which section solves it
13. **Extra tools for new question types:** hard derivatives, Taylor series about any point, partial derivatives, two variables

---

# Chapter 1. Basics you need first

Skip a section only if you can do its "check yourself" line.

## 1.1 Function

A **function** is a machine: you put in $x$, it gives out one number $f(x)$.
If $f(x) = x^2 + 1$, then $f(3) = 10$ and $f(a+h) = (a+h)^2 + 1$. Whatever is inside the bracket replaces $x$ everywhere.

**Function inside a function:** $f(g(x))$ means find $g(x)$ first, then put that answer into $f$.
If $g(x) = -x$ and $f(x) = x^2$, then $f(g(3)) = f(-3) = 9$.

**Piecewise function:** different rules on different parts.
$f(x) = \begin{cases} x+1, & x < 2 \cr 5, & x \ge 2 \end{cases}$ means: use $x+1$ to the left of 2, and 5 from 2 onwards. So $f(1) = 2$ and $f(2) = 5$.

## 1.2 Factoring

**Factoring** means writing a sum as a product. It lets you cancel.

| Formula | Example |
|---|---|
| $a^2 - b^2 = (a-b)(a+b)$ | $x^2 - 9 = (x-3)(x+3)$ |
| $a^3 - b^3 = (a-b)(a^2+ab+b^2)$ | $x^3 - 8 = (x-2)(x^2+2x+4)$ |
| $a^3 + b^3 = (a+b)(a^2-ab+b^2)$ | $x^3 + 1 = (x+1)(x^2-x+1)$ |
| $x^2 + (p+q)x + pq = (x+p)(x+q)$ | $x^2 - 5x + 6 = (x-2)(x-3)$ |

**Very useful fact:** if putting $x = a$ into a polynomial gives 0, then $(x-a)$ is a factor.
Example: $x^3 - 3x + 2$ at $x = 1$ gives $1-3+2 = 0$, so $(x-1)$ is a factor. Dividing: $(x-1)(x^2+x-2) = (x-1)^2(x+2)$.

*Check yourself:* factor $2x^2 - 7x + 3$. (Answer: $(2x-1)(x-3)$.)

## 1.3 Powers and roots

- $x^a \cdot x^b = x^{a+b}$, $\dfrac{x^a}{x^b} = x^{a-b}$, $(x^a)^b = x^{ab}$
- $x^{-a} = \dfrac{1}{x^a}$, $\sqrt{x} = x^{1/2}$, $\sqrt[3]{x} = x^{1/3}$
- $\sqrt{x^2} = |x|$, **not** $x$. For $x = -5$: $\sqrt{25} = 5 = |-5|$.

## 1.4 $e$ and $\ln$

$e \approx 2.718$ is a fixed number. $\ln x$ is the power to which you raise $e$ to get $x$. So $\ln$ and $e$ undo each other:

$$e^{\ln x} = x, \qquad \ln(e^x) = x$$

- $\ln 1 = 0$, $\ln e = 1$, $e^0 = 1$
- $\ln(ab) = \ln a + \ln b$, $\ln\dfrac ab = \ln a - \ln b$, $\ln(a^b) = b\ln a$

**The rule you'll use most:** $A^B = e^{B\ln A}$. It brings a difficult power down to the ground.

When $x$ is very large: $e^x$ is huge, $e^{-x}$ is almost 0, and $\ln x$ is large but grows very slowly. When $x$ is a tiny positive number, $\ln x$ is a large negative number.

## 1.5 Trigonometry

Angles are always in **radians** in calculus: $180^\circ=\pi$.

| $x$ | 0 | $\pi/6$ | $\pi/4$ | $\pi/3$ | $\pi/2$ | $\pi$ |
|---|---|---|---|---|---|---|
| $\sin x$ | 0 | 1/2 | $1/\sqrt2$ | $\sqrt3/2$ | 1 | 0 |
| $\cos x$ | 1 | $\sqrt3/2$ | $1/\sqrt2$ | 1/2 | 0 | $-1$ |

$\sin x$ and $\cos x$ always stay between $-1$ and $1$. Mathematicians call this **bounded**.

| Formula | Why you need it |
|---|---|
| $\tan x = \dfrac{\sin x}{\cos x}$ | first step for any tan |
| $\sin^2x + \cos^2x = 1$ | |
| $1 - \cos 2x = 2\sin^2x$, so $1-\cos x = 2\sin^2\frac x2$ | turns $1-\cos$ into a square |
| $\sin 2x = 2\sin x\cos x$ | |
| $\cos A - \cos B = 2\sin\frac{A+B}{2}\sin\frac{B-A}{2}$ | |
| $\sin(\pi + h) = -\sin h$, $\cos(\pi+h) = -\cos h$ | shifting to $\pi$ |
| $\cos\left(\frac\pi2 + h\right) = -\sin h$, $\sin\left(\frac\pi2+h\right) = \cos h$ | shifting to $\pi/2$ |

$\tan^{-1}x$ is the angle whose tan is $x$. For very large $x$ it approaches $\frac\pi2$; for very large negative $x$, $-\frac\pi2$.

## 1.6 Modulus and greatest integer

**Modulus** $|x|$ removes the minus sign: $|x| = x$ if $x \ge 0$, and $|x| = -x$ if $x < 0$. For $x = -3$: $-x = 3$. So "$-x$" is a positive number here.

To open any modulus, find where the inside is 0 and split there. $|x-2|$ is $x-2$ for $x \ge 2$ and $2-x$ for $x < 2$.

**Greatest integer** $[x]$ is the largest whole number that is not more than $x$: $[2.7] = 2$, $[2] = 2$, $[1.999] = 1$, $[-0.5] = -1$ (not 0!).

**Fractional part** $\lbrace x\rbrace  = x - [x]$. So $\lbrace 2.7\rbrace  = 0.7$.

## 1.7 Derivatives: just enough

The **derivative** $f'(x)$ is the slope (steepness) of the graph at $x$. You'll see its full meaning in Chapter 8. For now learn the table, because L'Hospital's rule needs it.

| $f$ | $f'$ | $f$ | $f'$ |
|---|---|---|---|
| constant | 0 | $e^x$ | $e^x$ |
| $x^n$ | $nx^{n-1}$ | $a^x$ | $a^x\ln a$ |
| $\sqrt x$ | $\dfrac{1}{2\sqrt x}$ | $\ln x$ | $\dfrac1x$ |
| $\sin x$ | $\cos x$ | $\tan x$ | $\dfrac{1}{\cos^2x}$ |
| $\cos x$ | $-\sin x$ | $\tan^{-1}x$ | $\dfrac{1}{1+x^2}$ |

**Three rules:**
- **Product:** $(uv)' = u'v + uv'$. Example: $(x\sin x)' = \sin x + x\cos x$.
- **Quotient:** $\left(\dfrac uv\right)' = \dfrac{u'v - uv'}{v^2}$.
- **Chain (function inside a function):** differentiate the outside, keep the inside, then multiply by the derivative of the inside. $(\sin 3x)' = \cos 3x \cdot 3$. $(e^{-x^2})' = e^{-x^2}\cdot(-2x)$.

*Check yourself:* derivative of $\ln(1+4x)$. (Answer: $\frac{4}{1+4x}$.)

## 1.8 Integrals: just enough

Integration is the reverse of differentiation, and $\int_a^b f\thinspace dx$ is the area under $f$ from $a$ to $b$.

$\displaystyle\int x^n dx = \frac{x^{n+1}}{n+1}$, $\displaystyle\int\frac{dx}{x} = \ln|x|$, $\displaystyle\int e^x dx = e^x$, $\displaystyle\int\cos x\thinspace dx = \sin x$, $\displaystyle\int\frac{dx}{1+x^2} = \tan^{-1}x$

To get a number: put in the top value, subtract the bottom value. $\int_0^3x^2dx = \frac{27}{3} - 0 = 9$.

---

# Chapter 2. What a limit is

## 2.1 The idea

Take $f(x) = \dfrac{x^2-9}{x-3}$. At $x = 3$ you get $\frac00$, which has no meaning. But go *near* 3:

| $x$ | 2.9 | 2.99 | 2.999 | 3 | 3.001 | 3.01 | 3.1 |
|---|---|---|---|---|---|---|---|
| $f(x)$ | 5.9 | 5.99 | 5.999 | ? | 6.001 | 6.01 | 6.1 |

The values are clearly heading to 6. We write $\displaystyle\lim_{x\to3}\frac{x^2-9}{x-3} = 6$.

> **A limit is the number that $f(x)$ gets closer and closer to as $x$ gets closer to $a$. It does not care what happens exactly at $a$.**

That second sentence is why we may cancel $(x-3)$: near 3, $x - 3$ is not 0.

## 2.2 Left limit and right limit

You can come to $a$ from two sides.

- **Left limit** $\lim_{x\to a^-}$: $x$ is slightly less than $a$.
- **Right limit** $\lim_{x\to a^+}$: $x$ is slightly more than $a$.

> **The limit exists only if the left limit and the right limit are equal (and finite).**

Example: $\dfrac{|x|}{x}$ near 0. Right side: $\frac xx = 1$. Left side: $\frac{-x}{x} = -1$. Not equal, so **the limit does not exist**.

You must check both sides separately when you see: $|\ |$, $[\ ]$, a piecewise function, $e^{1/x}$, $\tan^{-1}\frac1x$, or an even root near its end point. Otherwise one calculation is enough.

## 2.3 Rules about 0 and infinity

$\infty$ is not a number. It means "growing without end".

**These have a clear answer:**

| Form | Answer | Think |
|---|---|---|
| $\dfrac{\text{number}}{\infty}$ | 0 | 5 divided by a huge number |
| $\dfrac{\text{non-zero number}}{0}$ | $\pm\infty$ (check the sign on each side) | 5 divided by a tiny number |
| $\infty + \infty$, $\infty\cdot\infty$ | $\infty$ | |
| bounded $\times\ 0$ | 0 | |
| $\dfrac{\text{bounded}}{\infty}$ | 0 | $\dfrac{\sin x}{x}$ for large $x$ |

**These seven do NOT have a clear answer.** They are called **indeterminate forms**, and almost every GATE limit is one of them:

$$\frac00,\quad \frac\infty\infty,\quad 0\cdot\infty,\quad \infty-\infty,\quad 1^\infty,\quad 0^0,\quad \infty^0$$

Why is $\frac00$ unclear? Near 0: $\frac{2x}{x}$ is 2, $\frac{x^2}{x}$ is 0, and $\frac{x}{x^3}$ is huge. All are "$\frac00$" with different answers. The answer depends on **which part goes to 0 faster**. That single idea explains this whole subject.

## 2.4 The first step, always

> **Put $x = a$ into the expression first.**
> - You get a number: that's the answer. Stop.
> - You get non-zero over 0: the answer is $\infty$, $-\infty$ or "doesn't exist".
> - You get an indeterminate form: name it, then use Chapter 3.

*Example.* $\displaystyle\lim_{x\to2}(x^2+3x-1) = 4+6-1 = 9$. Finished.

## 2.5 The five steps for every question

1. **Understand.** What is asked: a value, a constant, a count, or a true statement? Which letter moves, and to where? One side or both?
2. **Name the type.** Substitute, then name the form.
3. **Choose the method, and say why it is allowed.** If two would work, take the shorter one (10.6).
4. **Carry it through.** One change per line. Write "lim" until you substitute.
5. **Check.** Sign, size, and one number near the point (10.1).

**A full solution.** (Come back to this after Chapter 4 if the words are new.) $\displaystyle\lim_{x\to0}\frac{1-\cos2x}{x\ln(1+3x)}$
1. *Understand:* a value, $x\to0$. No modulus or bracket, so one calculation covers both sides.
2. *Type:* $\frac00$ with $\cos$ and $\ln$.
3. *Choose:* L'Hospital is allowed, but the bottom is a product, so it grows. Replacement (4.1) is allowed too, because every part is **multiplied or divided**; nothing cancels. It is shorter.
4. *Carry through:* $1-\cos2x\approx\frac{(2x)^2}2=2x^2$. $\ln(1+3x)\approx3x$. So $\frac{2x^2}{x\cdot3x}=\frac23$.
   **Where slips happen here:** $(2x)^2$ is $4x^2$, not $2x^2$; and the extra $x$ in the bottom is easy to lose.
5. *Check:* at $x=0.01$ the calculator gives about 0.677, at $x=0.001$ about 0.668. It is heading to 0.667 ✓.

**Not every question needs a change.** Before looking for a trick, ask:
- Does substitution already give a number? (2.4)
- Does the question give an inequality with equal ends? Then the answer is that end. (CE 2019, Move 12)
- Is it a "which statement is true" question? Then you need a definition or a counter-example, not a calculation.

---

# Chapter 3. The 14 moves: what to do when the direct way doesn't work

This chapter trains skill 4 of the five. Do steps 1 to 3 of section 2.5 first: a move is useful only after you know the type.

Each move has a **signal** (what you see), the **action**, and examples from easy to GATE level.

| # | Move | Signal |
|---|---|---|
| 1 | Factor and cancel | polynomials, $\frac00$ |
| 2 | Take out the biggest power | $x\to\infty$ |
| 3 | Conjugate | square roots with a minus |
| 4 | Shift to zero | $x\to a$ where $a\ne0$, with trig, $\ln$ or $e$ |
| 5 | Build the standard limit | $\sin$, $\tan$, $e$, $\ln$ with something inside |
| 6 | Use a trig formula first | $1-\cos$, $\tan-\sin$ |
| 7 | Add and subtract the same thing | two different functions in one top |
| 8 | Join into one fraction | $\infty-\infty$ |
| 9 | Move one factor down | $0\cdot\infty$ |
| 10 | Bring the power down | $1^\infty$, $0^0$, $\infty^0$ |
| 11 | Put $t = 1/x$ | $x\to\infty$ with $\frac1x$ inside something |
| 12 | Squeeze | $\sin$ or $\cos$ of something wild |
| 13 | L'Hospital's rule | $\frac00$ or $\frac\infty\infty$, easy to differentiate |
| 14 | Series | power of $x$ below, long top |

## Move 1. Factor and cancel

**Signal:** polynomials, and putting $x=a$ gives $\frac00$.
**Why it works:** $\frac00$ means $(x-a)$ is hiding in the top *and* in the bottom. Find it and cancel it.

**Example 1 (easy).** $\displaystyle\lim_{x\to1}\frac{x^2-3x+2}{x^2-1}$
1. Put $x=1$: $\frac00$.
2. Factor: $\dfrac{(x-1)(x-2)}{(x-1)(x+1)}$.
3. Cancel: $\dfrac{x-2}{x+1}$. Put $x=1$: $\dfrac{-1}{2}$.

**Example 2 (a shortcut formula).** $\displaystyle\lim_{x\to a}\frac{x^n-a^n}{x-a} = na^{n-1}$ for any power $n$.
ME 2008: $\displaystyle\lim_{x\to8}\frac{x^{1/3}-2}{x-8}$. Here $2 = 8^{1/3}$, so $n=\frac13$, $a=8$: $\frac13\cdot8^{-2/3} = \frac13\cdot\frac14 = \frac1{12}$.

**Example 3 (two powers).** $\displaystyle\lim_{x\to1}\frac{x^{10}-1}{x^4-1}$. Divide the top and the bottom by $(x-1)$ and use the formula on each: $\frac{10}{4} = \frac52$.

**Example 4 (GATE, EE 2017, complex number).** $\displaystyle\lim_{z\to i}\frac{z^2+1}{z^3+2z-i(z^2+2)}$, where $i^2=-1$.
1. Top: $z^2+1 = z^2-i^2 = (z-i)(z+i)$.
2. Bottom: $z^3+2z = z(z^2+2)$. So the bottom is $z(z^2+2)-i(z^2+2) = (z-i)(z^2+2)$.
3. Cancel $(z-i)$: $\dfrac{z+i}{z^2+2}$. Put $z=i$: $\dfrac{2i}{-1+2} = 2i$.

Complex limits like this work exactly like real ones.

## Move 2. Take out the biggest power

**Signal:** $x\to\infty$ and a fraction.
**Action:** divide every term by the biggest power of $x$ in the bottom. Every $\frac1x$ then becomes 0.

**Example 1.** CE 2020: $\displaystyle\lim_{x\to\infty}\frac{x^2-5x+4}{4x^2+2x} = \lim\frac{1-\frac5x+\frac4{x^2}}{4+\frac2x} = \frac14$.

**Shortcut: compare the highest powers.**
- Same power: answer = ratio of their coefficients.
- Bottom has the higher power: 0.
- Top has the higher power: $\pm\infty$.

**Example 2 (root).** CE 2020: $\displaystyle\lim_{x\to\infty}\frac{\sqrt{9x^2+2020}}{x+7}$. For large $x$, 2020 is nothing next to $9x^2$, so the root behaves like $3x$. Answer $\frac{3x}{x} = 3$.

**Example 3 (trap: $x\to-\infty$).** $\displaystyle\lim_{x\to-\infty}\frac{\sqrt{4x^2+1}}{x+3}$. The root behaves like $\sqrt{4x^2} = 2|x| = -2x$, because $x$ is negative. Answer $\frac{-2x}{x} = -2$.
*Safe method:* put $x=-t$ with $t\to+\infty$ before anything else.

**Who wins when $x\to\infty$?** Learn this order:
$$\ln x \ \ll\ x^{\text{small power}} \ \ll\ x^{\text{big power}} \ \ll\ e^x \ \ll\ x!$$
CE 2021: $\displaystyle\lim_{x\to\infty}\frac{x\ln x}{1+x^2}$ behaves like $\frac{\ln x}{x}$, and $x$ beats $\ln x$. Answer 0.

**Example 4 (biggest base).** $\displaystyle\lim_{x\to\infty}(3^x+7^x)^{1/x}$. Take $7^x$ out: $\left(7^x\right)^{1/x}\left(1+(\tfrac37)^x\right)^{1/x} = 7\cdot(1+0)^0 = 7$.

**Example 5 (a sine added).** CE 2014: $\displaystyle\lim_{x\to\infty}\frac{x+\sin x}{x} = 1+\frac{\sin x}{x} = 1+0 = 1$. $\sin x$ is bounded, so it can't compete with $x$.

## Move 3. Conjugate

**Signal:** a square root with a minus: $\sqrt A-\sqrt B$ or $\sqrt A-B$.
**Action:** multiply the top and bottom by the same thing with a **plus**. This uses $(a-b)(a+b)=a^2-b^2$, which removes the roots.

**Example 1.** $\displaystyle\lim_{x\to0}\frac{\sqrt{1+x}-1}{x}$
$$\frac{\sqrt{1+x}-1}{x}\cdot\frac{\sqrt{1+x}+1}{\sqrt{1+x}+1} = \frac{(1+x)-1}{x(\sqrt{1+x}+1)} = \frac{1}{\sqrt{1+x}+1} \to \frac12$$

**Example 2 (GATE, IN 2016).** $\displaystyle\lim_{n\to\infty}\left(\sqrt{n^2+n}-\sqrt{n^2+1}\right)$. The form is $\infty-\infty$.
1. There is no fraction, so put it over 1. Multiply top and bottom by $\sqrt{n^2+n}+\sqrt{n^2+1}$.
2. Top: $(n^2+n)-(n^2+1) = n-1$.
3. Bottom: both roots behave like $n$, so it is about $2n$.
4. $\dfrac{n-1}{2n}\to\dfrac12$.

**Shortcut for large $x$:** $\sqrt{x^2+bx+c} \approx x+\dfrac b2$. (Complete the square to see why.)
- ME 2016: $\sqrt{x^2+x-1}-x \to \frac12$, in one second.
- CE 2025: $x-\sqrt{x^2+x} \to -\frac12$. Watch the sign.

**Trap:** don't say "$\sqrt{x^2+x}\approx x$, so the answer is 0". When the big parts cancel, the small leftover *is* the answer.

**Example 3 (cube root).** $\sqrt[3]{x^3+3x^2}-x$ as $x\to\infty$. Take $x$ out: $x\left[(1+\tfrac3x)^{1/3}-1\right]$. For small $u$, $(1+u)^n\approx1+nu$ (Chapter 4). So it is $x\cdot\frac13\cdot\frac3x=1$.

## Move 4. Shift to zero

**Signal:** $x\to a$ with $a\neq0$, and trig, $\ln$ or $e$ in the question.
**Why:** all standard limits are about "something going to 0". So make it go to 0.
**Action:** put $x=a+h$, so $h\to0$. Replace **every** $x$.

**Example 1.** $\displaystyle\lim_{x\to\pi/2}\frac{\cos x}{x-\frac\pi2}$. Put $x=\frac\pi2+h$. The bottom is $h$. The top is $\cos(\frac\pi2+h)=-\sin h$. So $\frac{-\sin h}{h}\to-1$.

**Example 2 (GATE, CH 2009).** $\displaystyle\lim_{x\to\pi/2}\frac{\cos x}{(x-\pi/2)^3}$. Same shift: $\frac{-\sin h}{h^3} = -\frac{\sin h}{h}\cdot\frac1{h^2}\to-1\cdot\infty=-\infty$. ($h^2$ is positive on both sides, so both sides agree.)

**Example 3 (GATE, ME 2020).** $\displaystyle\lim_{x\to1}\frac{1-e^{-c(1-x)}}{1-x\thinspace e^{-c(1-x)}}$
1. $1-x$ appears twice. That's the hint: put $t=1-x$, so $t\to0$ and $x=1-t$.
2. It becomes $\dfrac{1-e^{-ct}}{1-(1-t)e^{-ct}}$.
3. Open the bottom: $1-e^{-ct}+te^{-ct}$.
4. For small $t$, $1-e^{-ct}\approx ct$ (from $e^u\approx1+u$) and $te^{-ct}\approx t$.
5. $\dfrac{ct}{ct+t}=\dfrac{c}{c+1}$.

**Tip:** the substitution is usually already printed in the question. Look for a group that repeats.

## Move 5. Build the standard limit

These are the tools of the whole subject. **Learn them by heart.** As $u\to0$:

$$\frac{\sin u}{u}\to1 \qquad \frac{\tan u}{u}\to1 \qquad \frac{1-\cos u}{u^2}\to\frac12$$
$$\frac{e^u-1}{u}\to1 \qquad \frac{a^u-1}{u}\to\ln a \qquad \frac{\ln(1+u)}{u}\to1 \qquad \frac{(1+u)^n-1}{u}\to n$$

**The secret:** $u$ can be **anything** that goes to 0: $3x$, $x^2$, $\frac1x$ for large $x$, even $\sin x$. But the *same* thing must be below.

**Action:** see what is inside the function, multiply and divide to put the same thing below, then fix the leftover.

**Example 1.** $\displaystyle\lim_{x\to0}\frac{\sin5x}{x}$. Inside is $5x$, so we want $5x$ below: $\frac{\sin5x}{5x}\cdot5\to1\cdot5=5$.

**Example 2.** $\displaystyle\lim_{x\to0}\frac{\tan3x}{\sin7x} = \frac{\tan3x}{3x}\cdot\frac{7x}{\sin7x}\cdot\frac{3x}{7x}\to\frac37$.

**Example 3 (GATE, ME 2016).** $\displaystyle\lim_{x\to0}\frac{\ln(1+4x)}{e^{3x}-1}$. Top $\approx4x$, bottom $\approx3x$. Answer $\frac43$.

**Example 4 (GATE, ME 2015).** $\displaystyle\lim_{x\to0}\frac{1-\cos(x^2)}{2x^4}$. Here $u=x^2$, so $u^2=x^4$: $\frac12\cdot\frac{1-\cos u}{u^2}\to\frac12\cdot\frac12=\frac14$.

**Example 5 (GATE, CE 2014: which letter moves?).** $\displaystyle\lim_{\alpha\to0}\frac{x^\alpha-1}{\alpha}$. The moving letter is $\alpha$. $x$ is just a fixed number. This is $\frac{a^u-1}{u}$ with $a=x$. Answer $\ln x$.

**Example 6 (divide first).** ME 2015: $\displaystyle\lim_{x\to0}\frac{-\sin x}{2\sin x+x\cos x}$. Divide **every term** by $x$: $\dfrac{-\frac{\sin x}{x}}{2\frac{\sin x}{x}+\cos x}\to\dfrac{-1}{2+1}=-\dfrac13$.

**Trap:** $\frac{\sin x}{x}\to1$ only when $x\to0$. When $x\to\infty$ (CH 2008) it is bounded over infinity, so 0.

## Move 6. Use a trig formula first

**Signal:** $1-\cos$, a difference of cosines, or $\tan-\sin$.

**Example 1.** $\displaystyle\lim_{x\to0}\frac{\tan x-\sin x}{x^3}$
1. Take $\tan x$ common: $\sin x=\tan x\cos x$, so the top is $\tan x(1-\cos x)$.
2. $\dfrac{\tan x}{x}\cdot\dfrac{1-\cos x}{x^2}\to1\cdot\dfrac12=\dfrac12$.

**Trap:** replacing $\tan x$ by $x$ and $\sin x$ by $x$ gives $x-x=0$. Wrong! Section 4.2 explains when replacement is allowed.

**Example 2.** $\displaystyle\lim_{x\to0}\frac{\cos ax-\cos bx}{x^2}=\frac{b^2-a^2}{2}$. For $a=3,b=5$: 8. (Derived in Move 7. Worth remembering.)

**Example 3 (GATE, CE 2019).** $\displaystyle\lim_{x\to0}\frac{x\sin x}{1-\cos x}$. Divide the top and bottom by $x^2$: $\dfrac{\frac{\sin x}{x}}{\frac{1-\cos x}{x^2}}\to\dfrac{1}{1/2}=2$.

## Move 7. Add and subtract the same thing

**Signal:** two *different* functions together, such as $e^x$ and $\cos x$. Neither standard limit fits, because each needs its own "$-1$".
**Action:** add and subtract the missing piece. Usually it's 1. The value doesn't change, but the question splits into two easy ones.

**Example 1.** $\displaystyle\lim_{x\to0}\frac{3^x-2^x}{x}=\frac{(3^x-1)-(2^x-1)}{x}\to\ln3-\ln2=\ln\frac32$.

**Example 2.** $\displaystyle\lim_{x\to0}\frac{e^{x^2}-\cos x}{x^2}=\frac{(e^{x^2}-1)+(1-\cos x)}{x^2}\to1+\frac12=\frac32$.

**Example 3 (cosines).** $\cos ax-\cos bx=(1-\cos bx)-(1-\cos ax)$. Divided by $x^2$: $\frac{b^2}2-\frac{a^2}2$.

**Example 4 (a product: add a middle term).** $\displaystyle\lim_{x\to0}\frac{1-\cos x\cos2x}{x^2}$. Subtract and add $\cos x$:
$$1-\cos x+\cos x(1-\cos2x).$$
Divide by $x^2$: $\frac12+1\cdot\frac{4}{2}=\frac52$.

**Example 5 (hidden factoring).** $8^x-4^x-2^x+1$: write $8^x=4^x\cdot2^x$. Then it is $4^x(2^x-1)-(2^x-1)=(2^x-1)(4^x-1)$. Divided by $x^2$: $\ln2\cdot\ln4=2(\ln2)^2$.

## Move 8. Join into one fraction

**Signal:** $\infty-\infty$ with fractions.
**Action:** take a common denominator. It becomes $\frac00$, which you can already solve.

**Example (GATE, CE 2021).** $\displaystyle\lim_{x\to1}\left(\frac1{\ln x}-\frac1{x-1}\right)$
1. One fraction: $\dfrac{(x-1)-\ln x}{(x-1)\ln x}$.
2. Shift: $x=1+t$: $\dfrac{t-\ln(1+t)}{t\ln(1+t)}$.
3. $\ln(1+t)\approx t-\frac{t^2}2$ (Chapter 4). Top $\approx\frac{t^2}2$. Bottom $\approx t\cdot t$.
4. Answer $\frac12$.

**Same idea with other functions:** $\frac1x-\frac1{e^x-1}\to\frac12$, and $\frac1x-\frac1{\sin x}\to0$.

## Move 9. Move one factor down

**Signal:** $0\cdot\infty$.
**Action:** $A\cdot B=\dfrac{A}{1/B}$. Now it is $\frac00$ or $\frac\infty\infty$. **Keep $\ln$ on top**; $\frac{1}{\ln x}$ is painful to differentiate.

**Example 1.** $\displaystyle\lim_{x\to0^+}x\ln x=\frac{\ln x}{1/x}$, form $\frac{-\infty}{\infty}$. L'Hospital (Move 13): $\frac{1/x}{-1/x^2}=-x\to0$. Remember it: $x\ln x\to0$.

**Example 2.** $\displaystyle\lim_{x\to\pi/2}\left(x-\frac\pi2\right)\tan x$. Shift: $h\cdot\frac{\sin(\pi/2+h)}{\cos(\pi/2+h)}=h\cdot\frac{\cos h}{-\sin h}\to-1$.

## Move 10. Bring the power down

**Signal:** $x$ in the base **and** in the power: $f(x)^{g(x)}$.

### 10a. The form $1^\infty$ (the most common)

Base goes to 1, power goes to $\infty$. The answer is **not** 1: a number slightly more than 1, multiplied by itself a huge number of times, can become anything.

> **One-line formula:** if $f\to1$ and $g\to\infty$, then $\ \lim f^g=e^{\lim g\thinspace (f-1)}$.

*Why:* $f^g=e^{g\ln f}$, and when $f$ is close to 1, $\ln f\approx f-1$.

**Recipe:** power × (base − 1), find its limit, put it on $e$.

| Question | power × (base − 1) | Answer |
|---|---|---|
| EC 2014: $(1+\frac1x)^x$, $x\to\infty$ | $x\cdot\frac1x=1$ | $e$ |
| CE 2015: $(1+\frac1x)^{2x}$, $x\to\infty$ | $2x\cdot\frac1x=2$ | $e^2$ |
| $(1-\frac3x)^x$, $x\to\infty$ | $x\cdot(-\frac3x)=-3$ | $e^{-3}$ |
| $(\cos x)^{1/x^2}$, $x\to0$ | $\frac{\cos x-1}{x^2}\to-\frac12$ | $e^{-1/2}$ |
| $\left(\frac{2x+3}{2x-1}\right)^x$, $x\to\infty$ | $x\cdot\frac{4}{2x-1}\to2$ | $e^2$ |
| $x^{1/(1-x)}$, $x\to1$ | $\frac{x-1}{1-x}=-1$ | $e^{-1}$ |

**GATE, CE 2024 (a word problem).** $i_{eff}=\lim_{m\to\infty}(1+\frac{0.05}m)^m-1=e^{0.05}-1=0.0513$, that is **5.13 %**.

**Averages of powers.** $\displaystyle\lim_{x\to0}\left(\frac{a^x+b^x}{2}\right)^{1/x}=\sqrt{ab}$. For 2 and 8: $\sqrt{16}=4$.

**Trap:** check that the base really goes to 1. $(3^x+7^x)^{1/x}$ as $x\to\infty$ is not $1^\infty$; use Move 2.

### 10b. The forms $0^0$ and $\infty^0$

Write $f^g=e^{g\ln f}$ and find the limit of $g\ln f$.
- $x^x$ as $x\to0^+$: $x\ln x\to0$, so the answer is $e^0=1$.
- $x^{1/x}$ as $x\to\infty$: $\frac{\ln x}x\to0$, so the answer is 1.

## Move 11. Put $t=1/x$

**Signal:** $x\to\infty$ and $\frac1x$ sits inside $\sin$, $e$ or $\ln$.
**Example.** $\displaystyle\lim_{x\to\infty}x\sin\frac1x$. With $t=\frac1x\to0$: $\frac{\sin t}t\to1$.

Compare three look-alikes:

| | Answer | Reason |
|---|---|---|
| $\displaystyle\lim_{x\to0}\frac{\sin x}{x}$ | 1 | standard |
| $\displaystyle\lim_{x\to\infty}x\sin\frac1x$ | 1 | standard after $t=\frac1x$ |
| $\displaystyle\lim_{x\to0}x\sin\frac1x$ (IN 2023) | 0 | bounded × 0 |

## Move 12. Squeeze

**Signal:** $\sin$ or $\cos$ of something that goes to infinity.
**Idea:** you can't follow the wild part, but you know it stays between $-1$ and 1. If the outside goes to 0, everything is squeezed to 0.

**Example 1 (IN 2023).** $-|x|\le x\sin\frac1x\le|x|$. Both ends go to 0, so the middle does too.

**Example 2 (GATE, CE 2019).** The question itself gives $2-\frac{x^2}3<\frac{x\sin x}{1-\cos x}<2$. As $x\to0$ both ends go to 2. Answer 2, with no calculation.

**Note:** $\sin\frac1x$ alone, as $x\to0$, has **no limit**. It keeps swinging.

## Move 13. L'Hospital's rule

> If $\dfrac fg$ is $\dfrac00$ or $\dfrac\infty\infty$, then $\displaystyle\lim\frac fg=\lim\frac{f'}{g'}$, **provided the new limit exists**.

Differentiate the top and the bottom **separately**. Don't use the quotient rule.

**Example 1 (GATE, ME 2007).** $\displaystyle\lim_{x\to0}\frac{e^x-(1+x+\frac{x^2}2)}{x^3}$
1. $\frac00$. Differentiate: $\dfrac{e^x-1-x}{3x^2}$, again $\frac00$.
2. Again: $\dfrac{e^x-1}{6x}$, again $\frac00$.
3. Again: $\dfrac{e^x}{6}\to\dfrac16$.

**Check the form before every round.** If it's no longer $\frac00$ or $\frac\infty\infty$, stop and substitute.

**Make it easy before you differentiate.** This is what separates a 30-second solution from a 5-minute one:
1. **Take out factors that have a normal limit.** In $\dfrac{\cos x\thinspace (x-\sin x)}{x^3}$, $\cos x\to1$. Take it out as 1 and never differentiate it.
2. **Replace multiplied parts by easy ones** (Section 4.2). In $\dfrac{x-\sin x}{x\thinspace (1-\cos x)}$ write the bottom as $x\cdot\frac{x^2}2$ first.
3. **Simplify after each round.** Cancel common things before the next one.

**Four ways L'Hospital fails:**

| Failure | Example | Use instead |
|---|---|---|
| Wrong form | $\frac{x+1}{x+2}$ at $x\to0$ is just $\frac12$ | substitute |
| The new limit oscillates | CE 2014: $\frac{x+\sin x}x$ gives $1+\cos x$ | Move 2. The original limit still exists (it's 1) |
| It goes in circles | $\frac{\sqrt{9x^2+2020}}{x+7}$ | Move 2 |
| It gets longer each round | $\frac{x-\sin x}{x^3\thinspace e^x\cos x}$ | replace first, or series |

**Finding an unknown constant (GATE, ME 2022).** $p=\displaystyle\lim_{x\to\pi}\frac{x^2+\alpha x+2\pi^2}{x-\pi+2\sin x}$ is finite. Find $\alpha$ and $p$.
1. Bottom at $\pi$: $0+0=0$.
2. For a finite answer the top must also be 0: $\pi^2+\alpha\pi+2\pi^2=0$, so $\alpha=-3\pi$.
3. Now it is $\frac00$. L'Hospital: $\dfrac{2x-3\pi}{1+2\cos x}$ at $\pi$: $\dfrac{-\pi}{1-2}=\pi$.

> **Key idea:** "the limit is finite" and "the bottom is 0" together mean "the top is 0". This gives you an equation for the unknown.

## Move 14. Series

**Signal:** a power of $x$ below, and L'Hospital would need 3 or more rounds. This is Chapter 4.

## Summary: a full example using many moves

$\displaystyle\lim_{x\to0}\frac{\sin2x+a\sin x}{x^3}$ is finite. Find $a$ and the limit.
1. Form $\frac00$. A power of $x$ below: series (Move 14).
2. $\sin u\approx u-\frac{u^3}6$. So the top is $\left(2x-\frac{8x^3}6\right)+a\left(x-\frac{x^3}6\right)$.
3. Collect: $(2+a)x+\left(-\frac86-\frac a6\right)x^3$.
4. The $x$ term over $x^3$ would blow up, so $2+a=0$ and $a=-2$.
5. What remains: $-\frac86+\frac26=-1$.

---

# Chapter 4. Shortcuts: small-x replacements and series

## 4.1 The replacement table

When $u\to0$, you may replace:

| Function | Replace by | Function | Replace by |
|---|---|---|---|
| $\sin u$, $\tan u$, $\sin^{-1}u$, $\tan^{-1}u$ | $u$ | $1-\cos u$ | $\dfrac{u^2}2$ |
| $e^u-1$ | $u$ | $a^u-1$ | $u\ln a$ |
| $\ln(1+u)$ | $u$ | $(1+u)^n-1$ | $nu$ |

These are just the standard limits written in a faster way.

**Example (GATE, ME 2014).** $\dfrac{e^{2x}-1}{\sin4x}\approx\dfrac{2x}{4x}=\dfrac12$. Five seconds.

**Example (inside another).** $\dfrac{1-\cos(1-\cos x)}{x^4}$. Let $u=1-\cos x\approx\frac{x^2}2$. Then $1-\cos u\approx\frac{u^2}2=\frac{x^4}8$. Answer $\frac18$.

## 4.2 When replacement is allowed

> **Multiply or divide: allowed. Add or subtract: be careful.**

- $\dfrac{\sin x\cdot(e^x-1)}{x^2}$: everything is multiplied. Replace freely: $\frac{x\cdot x}{x^2}=1$. ✓
- $\dfrac{\tan x-\sin x}{x^3}$: replacing gives $\frac{x-x}{x^3}=0$. ✗ (The real answer is $\frac12$.)

*Why?* A replacement throws away small leftovers. In a subtraction the main parts cancel and only those leftovers remain, so you threw away the answer.

**Test:** after replacing, if the main parts **cancel to 0**, it isn't allowed. Use more terms (the series below). If they don't cancel, it's fine: $\frac{\sin3x+\sin2x}{x}\approx\frac{3x+2x}x=5$ ✓.

## 4.3 The series to remember

A series writes a function as a long polynomial. Near 0, a few terms are enough.

$$e^x=1+x+\frac{x^2}2+\frac{x^3}6+\dots \qquad \ln(1+x)=x-\frac{x^2}2+\frac{x^3}3-\dots$$
$$\sin x=x-\frac{x^3}6+\dots \qquad \cos x=1-\frac{x^2}2+\frac{x^4}{24}-\dots$$
$$\tan x=x+\frac{x^3}3+\dots \qquad (1+x)^n=1+nx+\frac{n(n-1)}2x^2+\dots$$

**How many terms?** Look at the power of $x$ below. If the bottom behaves like $x^3$, keep terms up to $x^3$ on top and ignore the rest.

**Example 1 (ME 2007 again).** $e^x-(1+x+\frac{x^2}2)$: the first three terms are removed, so the next one is left: $\frac{x^3}6$. Over $x^3$: $\frac16$. No L'Hospital.

**Example 2 (CH 2026).** $\dfrac{e^x-x-1}{\cos x-1}=\dfrac{x^2/2}{-x^2/2}=-1$.

**Example 3 (ME 2014).** $\dfrac{x-\sin x}{1-\cos x}=\dfrac{x^3/6}{x^2/2}=\dfrac x3\to0$.

**Example 4.** $\dfrac{xe^x-\ln(1+x)}{x^2}$: the top is $(x+x^2)-(x-\frac{x^2}2)=\frac{3x^2}2$. Answer $\frac32$.

**Four leftovers worth memorising:**

$$x-\sin x\approx\frac{x^3}6 \qquad \tan x-x\approx\frac{x^3}3 \qquad \tan x-\sin x\approx\frac{x^3}2 \qquad x-\ln(1+x)\approx\frac{x^2}2$$

---

# Chapter 5. Special types of limits

## 5.1 Modulus, greatest integer, $e^{1/x}$

Do the left and right sides separately.

| Function at 0 | From the left | From the right | Limit |
|---|---|---|---|
| $\dfrac{\lvert x\rvert}x$ | $-1$ | 1 | no |
| $e^{1/x}$ | 0 | $\infty$ | no |
| $\dfrac{e^{1/x}-1}{e^{1/x}+1}$ | $-1$ | 1 | no |
| $\tan^{-1}\frac1x$ | $-\frac\pi2$ | $\frac\pi2$ | no |
| $e^{-1/x^2}$ | 0 | 0 | 0 |

*How to do the third one on the right side:* $e^{1/x}$ is huge there, so divide the top and bottom by it: $\frac{1-e^{-1/x}}{1+e^{-1/x}}\to1$.

**Greatest integer:** ask "is the inside slightly more or slightly less than the whole number?"
- $\left[\dfrac{\sin x}x\right]$ at 0: $\frac{\sin x}x$ is slightly **less** than 1 (like 0.999), so the answer is **0**, not 1.
- $\left[\dfrac{\tan x}x\right]$ at 0: $\frac{\tan x}x$ is slightly **more** than 1, so the answer is 1.

**GATE, CH 2019.** $\displaystyle\lim_{x\to\pi/2}\left|\frac{\tan x}x\right|=\infty$. Without the modulus, the sides are $+\infty$ and $-\infty$.

## 5.2 Sequences

A **sequence** is a list of numbers $x_1,x_2,x_3,\dots$ When each number is made from the previous one, use this trick:

> If the list settles at $L$, then $x_n$ and $x_{n-1}$ are both $L$ in the end. Replace both by $L$ and solve.

**GATE, IN 2021.** $x_n=0.5x_{n-1}+1$. So $L=0.5L+1$ and $L=2$. *Check that it settles:* 0, 1, 1.5, 1.75, 1.875 … yes. (It settles when the multiplier is between $-1$ and 1.)

**Example.** $x_{n+1}=\sqrt{6+x_n}$, $x_0=0$: $L^2=6+L$ gives 3 or $-2$. Square roots are positive, so 3.

## 5.3 Long sums: turn them into an integral

**Signal:** a sum of $n$ terms with $n\to\infty$, containing $\frac kn$.
**Trap:** each term goes to 0, but there are infinitely many, so the sum isn't 0.

> $\displaystyle\lim_{n\to\infty}\frac1n\sum_{k=1}^nf\left(\frac kn\right)=\int_0^1f(x)\thinspace dx$

**Steps:** (1) take $\frac1n$ out, (2) write everything else in $\frac kn$, (3) change $\frac kn$ to $x$, $\frac1n$ to $dx$, and the sum to $\int_0^1$.

**Example.** $\displaystyle\sum_{k=1}^n\frac1{n+k}=\frac1n\sum\frac1{1+\frac kn}\to\int_0^1\frac{dx}{1+x}=\ln2$.

**Example with $n!$.** $L=\displaystyle\lim\frac{(n!)^{1/n}}n$. Take $\ln$: $\ln L=\frac1n\sum\ln\frac kn\to\int_0^1\ln x\thinspace dx=-1$. So $L=\frac1e$.

## 5.4 A limit with an integral inside

**Signal:** $\frac00$ with $\int_0^{\text{something}}$ on top.
**Action:** use L'Hospital. To differentiate the integral:

> **Leibniz rule:** $\displaystyle\frac{d}{dx}\int_0^{g(x)}f(t)\thinspace dt=f(g(x))\cdot g'(x)$. Put the top limit into $f$, then multiply by the derivative of the top limit.

**Example.** $\displaystyle\lim_{x\to0^+}\frac1{x^3}\int_0^{x^2}\sin\sqrt t\thinspace dt$. Derivative of the top: $\sin(\sqrt{x^2})\cdot2x=2x\sin x$. Below: $3x^2$. So $\frac{2\sin x}{3x}\to\frac23$.

**GATE, CH 2010.** $g(0)=0$, $g'(0)=2$. Find $\displaystyle\lim_{x\to0}\int_0^{g(x)}\frac{2t}x\thinspace dt$.
1. $t$ is the moving letter inside, so $\frac1x$ comes out: $\frac1x\int_0^{g(x)}2t\thinspace dt=\frac{g(x)^2}x$.
2. Split: $g(x)\cdot\frac{g(x)}x$.
3. $g(x)\to0$, and $\frac{g(x)}x\to g'(0)=2$. Answer $0\cdot2=0$.

**An integral to remember (EC 2017):** $\displaystyle\int_0^\infty\frac{\sin t}t\thinspace dt=\frac\pi2$.

## 5.5 Two variables

$(x,y)$ can come to $(0,0)$ along infinitely many paths. The limit exists only if **every** path gives the same value.

**To show it doesn't exist:** find two paths with different values. Try $y=mx$ first.

**GATE, CE 2016.** $\dfrac{xy}{x^2+y^2}$. Put $y=mx$: $\dfrac{mx^2}{x^2(1+m^2)}=\dfrac m{1+m^2}$. It depends on $m$, so the limit doesn't exist.

**If every line gives the same value, try a curve that makes the powers equal.** For $\frac{x^2y}{x^4+y^2}$, lines give 0. But put $y=x^2$ (so $x^4$ and $y^2$ match): $\frac{x^4}{2x^4}=\frac12$. It doesn't exist.

**To show it exists:** if the total power on top is higher than below, it's usually 0. $\frac{x^2y}{x^2+y^2}$: the piece $\frac{x^2}{x^2+y^2}$ is at most 1, so the size is at most $|y|\to0$.

## 5.6 "The limit equals..." with unknowns at infinity

$\displaystyle\lim_{x\to\infty}\left(\frac{x^2+3x+1}{x+1}-ax-b\right)=0$. Divide: $\frac{x^2+3x+1}{x+1}=x+2-\frac1{x+1}$. So $a=1$, $b=2$.

---

# Chapter 6. Limits inside EE subjects

In EE, "$t\to\infty$" means **steady state**: what the output becomes after a long time.

## 6.1 First-order systems

Many systems follow $\tau\dfrac{dy}{dt}+y=\text{input}$. Two facts are enough:
- $e^{-t/\tau}\to0$ after a long time.
- In steady state with a constant input, **all derivatives are 0**.

**GATE, EC 2017.** $\dot x_2=-9x_2+45$. In steady state $\dot x_2=0$, so $x_2=5$. Also $\dot x_1=0$ from the start, so $x_1$ stays 0. $\sqrt{0+25}=5$.

**GATE, EE 2018.** $\dot x_1=x_2-x_1$, $\dot x_2=x_1-x_2$. Add: the sum never changes. Subtract: $(x_2-x_1)'=-2(x_2-x_1)$, so the difference dies out. So both end at the same finite value.

**GATE, IN 2007.** A thermometer with lag $\tau$ following a ramp $kt$ always reads the temperature of $\tau$ seconds ago. Error: $-k\tau$.

**Worked example: a charging capacitor, start to finish.** A 10 V source charges $C=100\ \mu$F through $R=2$ kΩ. The capacitor starts at 4 V. Find the final voltage, and the voltage at $t=0.2$ s.
1. *Time constant:* $\tau=RC=2000\times100\times10^{-6}=0.2$ s.
2. *Final value:* after a long time nothing changes, so the derivative is 0. No current flows, so no voltage is lost in $R$. $v(\infty)=10$ V.
3. *Shape:* the distance from the final value shrinks like $e^{-t/\tau}$: $v=v(\infty)+[v(0)-v(\infty)]e^{-t/\tau}=10-6e^{-t/0.2}$.
4. *At 0.2 s:* $10-6e^{-1}=10-2.21=7.79$ V.
5. *Check:* at $t=0$ the formula gives $10-6=4$ ✓. For $t\to\infty$ it gives 10 ✓. And 7.79 is between them ✓.

**Why the starting value didn't matter for step 2:** the starting part is multiplied by $e^{-t/\tau}$, which dies. That is what "limit at infinity" means in a circuit.

## 6.2 Final value theorem

The **Laplace transform** changes $f(t)$ into $F(s)$. You don't need to go back to $t$ to find the final value:

> $\displaystyle\lim_{t\to\infty}f(t)=\lim_{s\to0}sF(s)$, **only if $f(t)$ really settles.**

**When does it settle?** Find the **poles** (values of $s$ that make the bottom of $F(s)$ zero). After removing one pole at $s=0$, all the others must have a **negative real part**.

**GATE, EC 2010.** $F(s)=\dfrac{3s+1}{s^3+4s^2+(K-3)s}$ and the final value is 1.
1. $sF(s)=\dfrac{3s+1}{s^2+4s+(K-3)}$.
2. $s\to0$: $\dfrac1{K-3}=1$, so $K=4$.
3. Check the poles: $s^2+4s+1=0$ gives two negative roots. Valid.

**GATE, EC 2024 (the trap).** $G=\dfrac6{s(s+1)(s+2)}$, unity feedback, step input. The theorem gives $e=0$, and that's option (A), but it's **wrong**.
1. The closed-loop bottom is $s(s+1)(s+2)+6=s^3+3s^2+2s+6=(s+3)(s^2+2)$.
2. Roots of $s^2+2$: $s=\pm j\sqrt2$. The real part is 0, so the output oscillates for ever.
3. The limit doesn't exist.

> **Always check the poles before trusting $sF(s)$.** Quick check for $s^3+as^2+bs+c$ (all positive): stable if $ab>c$; oscillates if $ab=c$. Here $3\times2=6$: oscillates.

**GATE, IN 2024.** Forward $\frac1{s(s+1)}$, feedback $K$, unit step. $\frac YR=\frac{G}{1+GH}=\frac1{s^2+s+K}$. At $s=0$: $y=\frac1K$. The error asked is $r-y=1-\frac1K=\frac{K-1}K$. Read the definition: it isn't $r-Ky$.

**GATE, IN 2021.** $G=\frac2{s+1}$, step input. The final output is $G(0)=2$, so $e=y-\mu=2-1=1$. *Shortcut: step input to a stable system → final output = $G(0)$.*

**Three more, from easy to hard**

*Easy.* $F(s)=\dfrac{10}{s(s+2)(s+5)}$.
1. Remove one $s$: $sF(s)=\frac{10}{(s+2)(s+5)}$.
2. Poles left: $-2$ and $-5$. Both negative, so the signal settles and the theorem is allowed.
3. Put $s=0$: $\frac{10}{10}=1$.

*Medium.* $F(s)=\dfrac{4}{s^2+4}$. Putting $s\to0$ in $sF(s)$ gives 0.
1. The poles are $\pm2j$: real part 0, not negative. The theorem is **not allowed**.
2. Really $f(t)=2\sin2t$, which swings for ever. **No final value.** The 0 was meaningless.

*GATE level.* $F(s)=\dfrac{s+6}{s(s^2+s+K)}$ and the final value is 2. Find $K$ and test it.
1. $sF(s)=\frac{s+6}{s^2+s+K}$, so $\frac6K=2$ and $K=3$.
2. Test: $s^2+s+3=0$ has roots $-\frac12\pm j1.66$. Real part $-\frac12<0$ ✓. The answer stands.
3. If the test had failed, "no such $K$" would be the right answer, not 3.

## 6.3 Integrator and convolution

**GATE, EC 2017.** $H(s)=\frac1s$ is an **integrator**: its output is the area under the input. $\frac1\pi\int_0^\infty\frac{\sin t}tdt=\frac1\pi\cdot\frac\pi2=0.5$.

**GATE, EC 2022.** A decaying signal $e^{-t}u(t)$ convolved with a pulse that lasts 2 seconds. After the pulse ends nothing feeds the output, so it decays to 0.

---

# Chapter 7. Continuity

## 7.1 Meaning

A function is **continuous** at $a$ if you can draw its graph through $a$ without lifting your pen. In symbols, three things must be equal:

> **left limit = right limit = value $f(a)$**

If any one is missing or different, it's **discontinuous** at $a$. (GATE ME 2014 asked exactly this definition.)

## 7.2 The four kinds of breaks

| Kind | What happens | Example at 0 |
|---|---|---|
| **Removable** | limit exists, but $f(a)$ is missing or wrong | $\dfrac{\sin x}x$ |
| **Jump** | left and right limits are finite but different | $\dfrac{\lvert x\rvert}x$ |
| **Infinite** | goes to $\pm\infty$ | $\dfrac1{x^2}$ |
| **Oscillating** | never settles | $\sin\dfrac1x$ |

Only a **removable** break can be repaired by choosing $f(a)$.

**GATE, EE 2010.** "At $t=0$, $\frac{\sin t}t$ has…" options: minimum, discontinuity, inflection, **maximum**. The hole is removable (value 1), and $\frac{\sin t}t<1$ on both sides. The accepted answer is maximum.

**How to name the kind of break.** Find the left limit and the right limit, then ask in this order:
1. Is one of them infinite? → **infinite** break.
2. Does one of them not settle at all? → **oscillating**.
3. Both finite but different? → **jump**.
4. Both finite and equal, but $f(a)$ is missing or different? → **removable**.

**Example (all in one).** $f(x)=\dfrac{x^2-1}{x^2-3x+2}$.
1. The bottom is $(x-1)(x-2)$, so the suspects are 1 and 2.
2. *At 1:* the top is 0 too. Cancel: $\frac{x+1}{x-2}\to\frac2{-1}=-2$ from both sides. The limit exists, but $f(1)$ doesn't. **Removable**; repair it with $f(1)=-2$.
3. *At 2:* the top is $4-1=3$, not 0. So $\frac30$: **infinite**. No value can repair it.

**Common wrong solution:** "I cancelled $(x-1)$, so 1 isn't a problem any more." Cancelling helps you find the *limit*. The original function still has no value at 1.

## 7.3 Type 1: find the constant

**Recipe:** find the limit using Chapters 3-4, then set it equal to the value.

**GATE, CE 2011.** $f(x)=\dfrac{\lambda\cos x}{\frac\pi2-x}$ for $x\ne\frac\pi2$, and $f(\frac\pi2)=1$. Put $h=\frac\pi2-x$: $\cos x=\sin h$, so the limit is $\lambda$. So $\lambda=1$.

**Two joints, two unknowns.** $f=x+1$ for $x\le1$; $ax+b$ for $1<x<3$; $x+5$ for $x\ge3$. At 1: $a+b=2$. At 3: $3a+b=8$. Subtract: $a=3$, $b=-1$.

**Why the recipe works.** Continuity asks for three equal things: left limit, right limit, value. The question gives you a letter in one of them. So write all three, and make them equal.

**Worked, easy.** $f=kx+1$ for $x\le2$, and $x^2+3$ for $x>2$.
1. Left limit and value (the "$\le$" is on this rule): $2k+1$.
2. Right limit: $4+3=7$.
3. $2k+1=7$, so $k=3$. *Check:* $3\cdot2+1=7$ ✓.

**Worked, medium.** $f=\dfrac{\sqrt{1+kx}-\sqrt{1-kx}}x$ for $-1\le x<0$, and $\dfrac{2x+1}{x-1}$ for $0\le x\le1$ (away from 1). Continuous at 0.
1. *Right limit and value:* $\frac{0+1}{0-1}=-1$.
2. *Left limit:* $\frac00$ with two roots and a minus: conjugate. The top becomes $(1+kx)-(1-kx)=2kx$.
3. So it is $\dfrac{2kx}{x\left(\sqrt{1+kx}+\sqrt{1-kx}\right)}=\dfrac{2k}{\sqrt{1+kx}+\sqrt{1-kx}}\to\dfrac{2k}2=k$.
4. Equal: $k=-1$.
5. *Check* at $x=-0.01$ with $k=-1$: $\frac{\sqrt{1.01}-\sqrt{0.99}}{-0.01}\approx-1.000$ ✓.

**Worked, GATE (CE 2011 in full).** $f=\dfrac{\lambda\cos x}{\frac\pi2-x}$ for $x\ne\frac\pi2$, $f(\frac\pi2)=1$.
1. Put $x=\frac\pi2$: the top is $\lambda\cdot0$, the bottom is 0. Form $\frac00$.
2. The point isn't 0 and there is a cosine, so shift: $h=\frac\pi2-x$. Then $x=\frac\pi2-h$ and $\cos(\frac\pi2-h)=\sin h$.
3. The function is $\frac{\lambda\sin h}h\to\lambda\cdot1$. The same formula works on both sides, so one limit is enough.
4. Limit = value: $\lambda=1$.

**Common wrong solution.** "$f(x)=\frac{e^{2x}-1}x$, $f(0)=k$. At 0 the top is 0, so $k=0$." The top *and* the bottom are 0. The limit is 2, so $k=2$. A $\frac00$ is a question, not an answer.

## 7.4 Type 2: where is it discontinuous?

**Always continuous everywhere:** polynomials, $\sin$, $\cos$, $e^x$, $|x|$. Sums, products and compositions of continuous functions are also continuous.

**Look for breaks only here:**
1. Bottom $=0$. **GATE, ME 2016:** $\frac{x^2-3x-4}{x^2+3x-4}$ breaks where $(x+4)(x-1)=0$: $-4$ and 1.
2. The joints of a piecewise function.
3. $[\ ]$: where the **inside** is a whole number.
4. $\operatorname{sgn}$ of something: where the inside changes sign.

**Greatest integer examples:**
- $[x^2]$ in $(0,2)$: $x^2=1,2,3$, so $x=1,\sqrt2,\sqrt3$. Three points.
- $x[x]$: at $x=0$ the factor $x$ is 0 and kills the jump. So it is continuous at 0 but breaks at the other integers.
- **Always test each point.** $[\sin x]$ at $\frac{3\pi}2$: $\sin$ touches $-1$ there, but the integer part is $-1$ on both sides too, so there is no break.

**Why these are the only suspects.** Continuous pieces stay continuous when you add, multiply or put one inside another. Something can go wrong only where you divide by 0, where the rule changes, or where a function that jumps (like $[\ ]$) is at its jump.

**Worked, easy.** $[2x]$ on $(0,2)$.
1. The inside $2x$ runs from 0 to 4 (ends not included).
2. Whole numbers strictly between: 1, 2, 3.
3. $2x=1,2,3$ gives $x=\frac12,1,\frac32$. **Three** suspects.
4. *Test one:* just left of $\frac12$, $[2x]=0$; just right, 1. A jump. The other two are the same. Answer 3.

**Worked, GATE (ME 2016 in full).** $\dfrac{x^2-3x-4}{x^2+3x-4}$.
1. A fraction of polynomials: only the zeros of the **bottom** matter.
2. $x^2+3x-4=(x+4)(x-1)=0$ at $-4$ and 1.
3. *Top there:* at $-4$: $16+12-4=24$. At 1: $1-3-4=-6$. Neither is 0, so both are infinite breaks.
4. Answer: $-4$ and 1.

**Common wrong solution:** factoring the top, $(x-4)(x+1)$, and answering 4 and $-1$. There the function is 0, which is perfectly continuous. The options contained this trap.

**Worked, GATE level.** $f(x)=[x]+[-x]$. Where is it continuous?
1. Suspects: whole numbers.
2. *At a whole number* $n$: $[n]+[-n]=n-n=0$.
3. *Just beside it,* for example $x=2.3$: $2+(-3)=-1$. For every non-whole $x$ the sum is $-1$.
4. So at each whole number the limit is $-1$ but the value is 0: a removable break. It is continuous at all other points.
5. *Lesson:* both sides agree here, and it still breaks. **Always compare with the value too.**

## 7.5 Type 3: function inside a function

**GATE, EE 2017.** $g(x)=-x$ for $x\le1$, $x+1$ for $x\ge1$. $f(x)=1-x$ for $x\le0$, $x^2$ for $x>0$. How many breaks does $f(g(x))$ have in $(-\infty,0)$?
1. In this interval $x<0$, so $g(x)=-x$, which is **positive**.
2. A positive input to $f$ uses the rule $x^2$: $f(g(x))=(-x)^2=x^2$.
3. $x^2$ is continuous. Answer **0**.

**Method:** fix the interval, find the sign or size of the inner function, then choose the rule of the outer one.

**Why there are two sources of trouble.** In $f(g(x))$, a break can come from $g$ itself, or from $g(x)$ landing on a break of $f$. Check both.

**Worked, medium.** $f(u)=\dfrac1{u^2+u-2}$ and $u=g(x)=\dfrac1{x-1}$. How many breaks has $f(g(x))$?
1. *Breaks of $g$:* $x=1$. That is one.
2. *Breaks of $f$:* $u^2+u-2=(u+2)(u-1)=0$, so $u=-2$ or $u=1$.
3. *When does $g$ land there?* $\frac1{x-1}=1$ gives $x=2$. $\frac1{x-1}=-2$ gives $x-1=-\frac12$, so $x=\frac12$.
4. Total: $1,\ 2,\ \frac12$. **Three.**

**EE 2017, continued: what about all real $x$?** ($g=-x$ for $x\le1$, $x+1$ beyond; $f(u)=1-u$ for $u\le0$, $u^2$ for $u>0$.)
1. $x<0$: $g=-x>0$, so $f=(-x)^2=x^2$.
2. $0\le x\le1$: $g=-x\le0$, so $f=1-(-x)=1+x$.
3. $x>1$: $g=x+1>0$, so $f=(x+1)^2$.
4. *At 0:* left 0, right 1: a jump. *At 1:* left 2, right 4: a jump.
5. So there are two breaks, but **neither is inside $(-\infty,0)$**. That is why the GATE answer is 0.

**Common wrong solution:** seeing the joint of $f$ at 0 and answering 1. The question's interval was open at 0. Underline the interval first.

## 7.6 Type 4: rational/irrational functions

$f=x$ for rational $x$ and $1-x$ for irrational $x$. Rational and irrational numbers are mixed everywhere, so the only chance is where both rules agree: $x=1-x$, $x=\frac12$. **Set the two rules equal and solve.**

**Why "set them equal" works.** Close to any point there are rational and irrational numbers. So as $x\to a$ the function keeps jumping between the two rules. It settles only if both rules go to the **same** number at $a$.

**Worked, easy.** $f=x$ (rational), $1-x$ (irrational).
1. $a=1-a$, so $a=\frac12$.
2. Near $\frac12$, for example 0.501: the rules give 0.501 and 0.499. Both are close to $\frac12$ ✓. Value $f(\frac12)=\frac12$ ✓. Continuous there.
3. At any other point, say 0.2: one rule heads to 0.2 and the other to 0.8. No limit.
4. Answer: continuous at exactly **one** point.

**Worked, medium.** $f=x^2$ (rational), $4$ (irrational): $a^2=4$, so $a=\pm2$. **Two** points.

**Worked, no answer.** $f=1$ (rational), $0$ (irrational): $1=0$ never. Continuous **nowhere**.

**Common wrong solution:** "$\frac12$ is rational, so only the first rule counts." The *value* uses one rule. The *limit* sees both.

## 7.7 Type 5: intermediate value theorem (IVT)

> A continuous function can't skip values. If $f(a)$ and $f(b)$ have **opposite signs**, there is **at least one root** between them.

If you walk from below sea level to above it, you must cross sea level.

- **GATE, EE 2015.** "Continuous and no root in $[a,b]$" means the signs are the same: $f(a)f(b)>0$.
- The reverse isn't true: same signs doesn't mean no root ($x^2-1$ on $[-2,2]$ has two).

**Counting roots exactly: IVT + slope.** **GATE, EE 2021:** $p(x)=x^4-4x^3+2$ in $(0,1)$.
1. $p(0)=2$, $p(1)=-1$. Opposite signs: **at least** one.
2. $p'(x)=4x^3-12x^2=4x^2(x-3)<0$ in $(0,1)$. Always going down: **at most** one.
3. Exactly one.

**Facts about polynomials (EE 2009, EE 2020):** degree $n$ has at most $n$ real roots and at most $n-1$ turning points. **An odd degree always has at least one real root.**

**How to count roots: the full method**
1. Find where $f'=0$. These points cut the line into pieces.
2. On each piece $f$ only rises or only falls, so it can cross 0 **at most once**.
3. Look at the signs of $f$ at the cutting points and at the ends. Each change of sign is exactly one root.

**Worked, easy.** $x^3+x-1$. $f'=3x^2+1>0$ always, so it only rises: at most one root. $f(0)=-1$, $f(1)=1$: at least one. **Exactly one**, in $(0,1)$.

**Worked, medium.** $x^3-3x+1$. $f'=3(x-1)(x+1)$, zero at $\pm1$.

| $x$ | $-2$ | $-1$ | 1 | 2 |
|---|---|---|---|---|
| $f$ | $-1$ | 3 | $-1$ | 3 |

The sign changes three times. **Three real roots.**

**Common wrong solution.** Testing only the two ends: $f(-2)=-1$, $f(2)=3$, "opposite signs, so one root". Opposite signs mean **at least** one. You need the slope to say "exactly".

## 7.8 Type 6: integrals of continuous functions

**Bounds (GATE, EC 2025).** If $m\le f\le M$ on $[2,8]$, the area is between $6m$ and $6M$ (6 is the width). An option is guaranteed if its lower bound is $\le6m$ **and** its upper bound is $\ge6M$. Only $(5m,7M)$ works, because $f\ge0$.

**Perfect square trick (GATE, CE 2026).** $\int_0^2f(x)[x-f(x)]dx=\frac23$. Find $f(1)$.
1. $xf-f^2=\frac{x^2}4-\left(f-\frac x2\right)^2$. (Complete the square.)
2. $\int_0^2\frac{x^2}4dx=\frac23$ exactly. So $\int_0^2(f-\frac x2)^2dx=0$.
3. A square is never negative. If its total area is 0 and $f$ is continuous, it is 0 everywhere: $f=\frac x2$, $f(1)=\frac12$.

**Infinite break inside the interval (GATE, CE 2023).** $\int_{-1}^1\frac{dx}{x^2}$: don't put limits into $-\frac1x$ (it gives $-2$, impossible for a positive function). The function is infinite at 0. Split there: $\int_0^1\frac{dx}{x^2}=\infty$. It **doesn't converge**.
Rule: $\int_0^1\frac{dx}{x^p}$ is finite only when $p<1$.

**Why the bounds work.** If the curve always lies between height $m$ and height $M$, its area lies between two rectangles with the same width.

**Worked, easy.** $1\le f\le3$ on $[0,4]$. Width 4. So $4\le\int_0^4f\thinspace dx\le12$. An option of 13 is impossible; 5 is possible but not certain.

**Worked, medium.** Between which numbers is $\int_0^1e^{x^2}dx$? There is no antiderivative, but none is needed.
1. $x^2$ rises on $[0,1]$, so $e^{x^2}$ rises from $e^0=1$ to $e^1=2.718$.
2. Width 1. So the integral is between **1 and 2.718**. (The true value is 1.463.)

**EC 2025, slowly.** $0\le m\le f\le M$, width $8-2=6$. We know $6m\le I\le6M$, and nothing better.
1. "$\beta\le I\le\alpha$ for **every** such $f$" needs $\beta\le6m$ and $\alpha\ge6M$.
2. $\beta=5m$: since $m\ge0$, $5m\le6m$ ✓. $\alpha=7M\ge6M$ ✓.
3. An option such as $7m$ fails: take $f=m$ everywhere, so $I=6m<7m$ (when $m>0$).

## 7.9 In circuits

**Capacitor voltage and inductor current can't jump** (without impulses). That's continuity: use it to find values just after switching.

**Why they can't jump.** $i=C\frac{dv}{dt}$. A jump in $v$ would need an infinite current. In the same way $v=L\frac{di}{dt}$: a jump in $i_L$ would need an infinite voltage.
**What *can* jump:** the capacitor's current, the inductor's voltage, and everything in a resistor.

**Worked, easy.** A capacitor at 4 V is connected at $t=0$ to 10 V through 2 kΩ. Find the current just after.
1. Before the switch: $v_C=4$ V, current 0.
2. Voltage can't jump: $v_C(0^+)=4$ V.
3. The resistor has $10-4=6$ V: $i(0^+)=\frac{6}{2000}=3$ mA. The **current** jumped from 0 to 3 mA, and that is allowed.

**Worked, medium.** An inductor carries 2 A. At $t=0$ the source is removed and the current must flow through a 10 Ω resistor. What voltage appears?
1. Current can't jump: $i_L(0^+)=2$ A.
2. $|v|=2\times10=20$ V, whatever the source voltage was. With 1000 Ω it would be 2000 V: this is why opening an inductive circuit makes a spark.

**Common wrong solution:** using the *final* value (capacitor open, inductor short) for the moment just after switching. Those are for $t\to\infty$. At $0^+$ use the old $v_C$ and $i_L$.

## 7.10 Which method? Decide before you write

| The question says | What it really tests | Method | Section |
|---|---|---|---|
| "find $k$ so that $f$ is continuous" | limit = value | find each side, set them equal; one equation for each joint | 7.3 |
| "what value should $f(a)$ have?" | is the break removable? | find the limit; if it exists, that is the value | 7.2 |
| "how many points of discontinuity?" | do you know the suspects? | list the suspects, then test **each one** | 7.4 |
| $[\ ]$ of something | where the inside is a whole number | solve inside $=n$, then test both sides | 7.4 |
| $f(g(x))$ | which rule of $f$ is used | find the values of $g$ first | 7.5 |
| one rule for rational, one for irrational $x$ | where the rules agree | set the two rules equal | 7.6 |
| "has a root", "how many roots" | intermediate value theorem | signs at the ends, then the sign of $f'$ | 7.7 |
| $\int f$ with only bounds on $f$ | area between two rectangles | width × smallest and width × largest | 7.8 |
| $f(x,y)$ at $(0,0)$ | every path gives the same value | polar form, or two paths | 5.5, 13.9 |
| "which statement is true" | the definition | test with $\lvert x\rvert$, $\frac{\lvert x\rvert}x$, $\frac1x$, $\sin\frac1x$ | 7.1, 7.2 |

**One side or both?** If the same formula works on both sides of $a$ and nothing in it changes there, one limit is enough. If the rule changes at $a$, or you see $|\ |$, $[\ ]$, $e^{1/x}$ or $\tan^{-1}\frac1x$, do both.

**When is each theorem allowed?**
- **IVT needs continuity on the whole closed interval.** $\frac1x$ on $[-1,1]$: the ends are $-1$ and 1, opposite signs, but there is **no root**. The break at 0 spoils it.
- **"Continuous, so it has a largest and a smallest value"** needs a **closed** interval. $\frac1x$ on $(0,1]$ is continuous but has no largest value.
- **"Sum of continuous functions is continuous"** is true. The reverse isn't: two broken functions can add up to a continuous one ($[x]+(x-[x])=x$).

## 7.11 A full solution, the usual slips, and the check

$$f(x)=\begin{cases}\dfrac{1-\cos4x}{x^2},&x<0\cr a,&x=0\cr\dfrac{\sqrt x}{\sqrt{16+\sqrt x}-4},&x>0\end{cases}\qquad\text{Find }a\text{ so that }f\text{ is continuous at }0.$$

1. *Understand:* we need three equal things: left limit, right limit, and $f(0)=a$.
2. *Type:* find the constant. The rule changes at 0, so do both sides.
3. *Left:* $\frac00$. $1-\cos4x\approx\frac{(4x)^2}2=8x^2$, all divided by $x^2$: **8**.
4. *Right:* $\frac00$ with a root and a minus: conjugate. $\dfrac{\sqrt x\thinspace(\sqrt{16+\sqrt x}+4)}{(16+\sqrt x)-16}=\sqrt{16+\sqrt x}+4\to$ **8**.
5. *Conclude:* both sides are 8, so $a=8$. (If they were different, the answer would be "no value of $a$ works".)
6. *Check:* at $x=-0.01$, $f\approx7.999$. At $x=0.0001$, $f\approx8.001$ ✓.

**Usual slips**

| Slip | How to avoid it |
|---|---|
| finding one side and stopping | write three lines before you start: left =, right =, value = |
| using the wrong rule at the joint | look where the "=" sign is ($\le$ or $<$); only that rule gives $f(a)$ |
| counting a suspect without testing it | $x[x]$ at 0 and $[\sin x]$ at $\frac{3\pi}2$ aren't breaks |
| counting the ends of an open interval | $(0,2)$ doesn't include 2 |
| cancelling a factor and forgetting the hole | $\frac{x^2-1}{x-1}$ is still not defined at 1 |

**Check your answer**

| Answer type | Quick check |
|---|---|
| a constant | put it back; compute $f$ at $a-0.01$, $a$ and $a+0.01$: nearly equal |
| two constants | put them back at **both** joints |
| a number of breaks | for each one, say which kind it is (7.2); if you can't, it may not be a break |
| a number of roots | the signs along the interval must agree with it |

**Stuck?** Draw the graph near the point, even roughly. Then test the options in the definition, one by one.

---

# Chapter 8. Differentiability

## 8.1 Meaning

The slope between two points is $\frac{\text{rise}}{\text{run}}$. Bring the second point closer and closer, and you get the slope **at** a point:

$$f'(a)=\lim_{h\to0}\frac{f(a+h)-f(a)}h$$

**Differentiable** at $a$ means this limit exists: the slope from the left (**LHD**) equals the slope from the right (**RHD**). On a graph: one clear tangent, with no sharp corner.

| Not differentiable because of | Example |
|---|---|
| a break | $\frac{\lvert x\rvert}x$ |
| a corner | $\lvert x\rvert$: slopes $-1$ and 1 |
| a vertical tangent | $x^{1/3}$: slope infinite |
| a cusp (sharp point, vertical on both sides) | $x^{2/3}$ |

> **Differentiable ⟹ continuous. Continuous does NOT ⟹ differentiable** ($|x|$). (GATE EC 2016.)

**Using the definition, slowly.** $f=|x-1|$ at $a=1$.
1. $f(1)=0$, so the fraction is $\dfrac{f(1+h)-f(1)}h=\dfrac{|h|}h$.
2. *Right* ($h>0$): $\frac hh=1$. *Left* ($h<0$): $\frac{-h}h=-1$.
3. The two slopes differ, so $f'(1)$ doesn't exist. On the graph this is the tip of a V.

**Why differentiable forces continuous.** $f(a+h)-f(a)=\frac{f(a+h)-f(a)}h\cdot h\to f'(a)\cdot0=0$. So $f(a+h)\to f(a)$, and that is continuity.

## 8.2 Type 1: modulus

**Rule 1.** $|g(x)|$ has a corner where $g=0$, if $g'\ne0$ there.
- **GATE, ME 2010:** $|2-3x|$: corner at $x=\frac23$.
- $|x^2-4|$: corners at $\pm2$.
- $|x^2-2x+1|=|(x-1)^2|$: a double root, no corner.

**Rule 2 (a big time-saver).** $(x-a)|x-a|$ is differentiable at $a$. In general, $|x-a|\cdot k(x)$ (with $k$ continuous) is differentiable at $a$ **exactly when $k(a)=0$**.
- **GATE, IN 2026:** $x|x|$: here $k=x$ and $k(0)=0$. Differentiable.
- $e^x|\sin x|$ (**GATE, CE 2023**): $e^x$ is never 0, so all the corners stay.
- $(x^2-1)|x^2-3x+2|$: corners at 1 and 2, but $x^2-1$ is 0 at 1. Only 2 remains. Answer: 1 point.

**Rule 3 (how many times?).** $|x|^3$ (**GATE, IN 2007**): $f'=3x|x|$, $f''=6|x|$, and that has a corner. So twice, not three times. In general $|x|^n$ with $n$ odd: $n-1$ times.
- **GATE, EE 2018:** $x^2$ on the right and $-x^2$ on the left is $x|x|$. $f'=2|x|$: once.
- **GATE, EE 2024:** $(\max(0,t))^2$: $f'=2\max(0,t)$, continuous with a corner. Once.

**max and min:** draw both curves. Corners are where they **cross with different slopes**. **GATE, CE 2022:** $\max(3-x,x-1)$: the lines cross at $x=2$ and form a V. So it is continuous, has a minimum at 2, and isn't differentiable there.

**Why Rule 1 works.** Near a simple zero, $g$ is almost a straight line crossing the axis. The modulus folds the negative half upwards, so the slope changes from $-g'$ to $+g'$. If $g'=0$ there, both are 0 and there is no corner.
**Why Rule 2 works.** The slope of $|x-a|k(x)$ at $a$ is $k(a)$ from the right and $-k(a)$ from the left. They agree only when $k(a)=0$.

**Worked, medium.** Where is $(x^2-1)|x^2-3x+2|$ not differentiable?
1. Inside the modulus: $(x-1)(x-2)$. Suspects 1 and 2.
2. *At 1:* write it as $|x-1|\cdot k$, with $k=(x^2-1)|x-2|$. $k(1)=0$. No corner.
3. *At 2:* $|x-2|\cdot k$, with $k=(x^2-1)|x-1|$. $k(2)=3\cdot1=3\ne0$. Corner.
4. Answer: only at **2**.

**Worked, GATE (EE 2018 in full).** $f=x^2$ for $x\ge0$, $-x^2$ for $x<0$. How many times differentiable at 0?
1. *First derivative:* $2x$ on the right, $-2x$ on the left. Both are 0 at 0, and the values agree, so $f'(0)=0$ exists. In one formula: $f'=2|x|$.
2. *Second derivative:* the slope of $2|x|$ is 2 on the right and $-2$ on the left. Different.
3. So it is differentiable **once**.

**A modulus on the inside.** Compare at 0:

| $f$ | Right slope | Left slope | Result |
|---|---|---|---|
| $\sin\lvert x\rvert$ | 1 | $-1$ | corner |
| $\cos\lvert x\rvert$ | 0 | 0 | smooth, because $\cos\lvert x\rvert=\cos x$ |
| $e^{\lvert x\rvert}$ | 1 | $-1$ | corner |

**Common wrong solution:** "there is a modulus, so it isn't differentiable." $x|x|$, $\cos|x|$ and $|x|^3$ all have a modulus and are differentiable at 0. **Test it.**

## 8.3 Type 2: piecewise with unknown constants

> **Step 1: values equal** (continuity). **Step 2: slopes equal.** Two equations, two unknowns.

**GATE, EE 2017.** $f=e^x$ for $x<1$ and $\ln x+ax^2+bx$ for $x\ge1$.
1. Values at 1: $e=0+a+b$.
2. Slopes at 1: $e=1+2a+b$.
3. Subtract: $0=1+a$, so $a=-1$ and $b=e+1$. **Unique** values: option B. (Option C uses only step 1. That's the trap.)

**Trap:** $f=x^2$ for $x\le1$, $2x+1$ for $x>1$. The slopes are 2 and 2, but the values are 1 and 3. It isn't even continuous, so it isn't differentiable. **Never skip step 1.**

**GATE, CH 2021.** $f=-x$ for $x<0$, $x^2$ for $x\ge0$. At 0: values 0, 0 ✓; slopes $-1$, 0 ✗. Continuous, not differentiable. At 1 it's simply $x^2$: both.

**Why two steps.** Slopes can match while the curves are at different heights: two parallel pieces with a gap. So the heights must be fixed first.

**Worked, easy.** $f=a\sin x+b$ for $x<0$, $e^{2x}$ for $x\ge0$.
1. *Values at 0:* $0+b=1$, so $b=1$.
2. *Slopes at 0:* $a\cos0=a$ and $2e^0=2$. So $a=2$.
3. *Check:* just left, $2\sin(-0.01)+1=0.980$; just right, $e^{0.02}=1.020$. Both are 0.02 away from 1 ✓.

**Worked, GATE (EE 2017 in full).** $f=e^x$ for $x<1$; $\ln x+ax^2+bx$ for $x\ge1$.
1. *Values:* left $e$; right $\ln1+a+b=a+b$. So $a+b=e$.
2. *Slopes:* left $e$; right $\frac1x+2ax+b$ at 1, which is $1+2a+b$. So $1+2a+b=e$.
3. *Subtract the first from the second:* $1+a=0$, so $a=-1$. Then $b=e+1$.
4. *Check:* values $-1+e+1=e$ ✓. Slopes $1-2+e+1=e$ ✓.
5. One pair only, so "unique values of $a$ and $b$" is right.

**Common wrong solution:** stopping after step 1 and choosing "for all $a,b$ with $a+b=e$". That gives only a *continuous* function. For $a=0,b=e$ the slopes are $e$ and $1+e$: a corner.

## 8.4 Type 3: use the definition at a strange point

When $f(0)$ is given separately, use $f'(0)=\lim\frac{f(h)-f(0)}h$.

| $f$ (with $f(0)=0$) | $\frac{f(h)}h$ | Result at 0 |
|---|---|---|
| $x\sin\frac1x$ | $\sin\frac1h$, no limit | continuous only |
| $x^2\sin\frac1x$ | $h\sin\frac1h\to0$ | differentiable, but $f'$ isn't continuous |
| $x^3\sin\frac1x$ | $h^2\sin\frac1h\to0$ | differentiable, $f'$ continuous |

So for $x^p\sin\frac1x$: $p>0$ continuous, $p>1$ differentiable, $p>2$ derivative continuous.

**Why the usual rule isn't enough here.** The derivative rules need a formula that holds *around* the point. At 0 the formula contains $\frac10$, and $f(0)$ is given separately. The definition uses only the values, so it always works.

**Worked, easy.** $f=\dfrac{1-\cos x}x$ for $x\ne0$, $f(0)=0$. Find $f'(0)$.
1. $\dfrac{f(h)-f(0)}h=\dfrac{1-\cos h}{h^2}$.
2. This is the standard limit: $\frac12$. So $f'(0)=\frac12$.

**Worked, medium.** $f=x^2\sin\frac1x$, $f(0)=0$.
1. *Continuous?* $|f|\le x^2\to0=f(0)$ ✓.
2. *Differentiable at 0?* $\frac{h^2\sin(1/h)}h=h\sin\frac1h\to0$ (squeeze). So $f'(0)=0$ ✓.
3. *Is $f'$ continuous at 0?* For $x\ne0$: $f'=2x\sin\frac1x-\cos\frac1x$. The first part goes to 0. The second swings between $-1$ and 1. So $f'$ has no limit at 0: **not continuous**.
4. An MSQ may offer all three statements. Two are true.

**Common wrong solution:** taking the formula of step 3, finding no limit, and answering "not differentiable at 0". The limit of $f'$ and the value $f'(0)$ are different things.

## 8.5 Type 4: limits that are secretly derivatives

> $\displaystyle\lim_{h\to0}\frac{f(a+mh)-f(a+nh)}h=(m-n)f'(a)$

- $\frac{f(3+h)-f(3-h)}h$: $m-n=2$, so $2f'(3)$.
- $\frac{f(a+3h)-f(a-2h)}h$: $5f'(a)$.

This also solves ordinary limits: $\frac{x^{1/3}-2}{x-8}$ is the derivative of $x^{1/3}$ at 8.

**Why the formula works.** Add and subtract $f(a)$ on top: $\dfrac{f(a+mh)-f(a)}h-\dfrac{f(a+nh)-f(a)}h$. The first is $m\cdot\dfrac{f(a+mh)-f(a)}{mh}\to m f'(a)$. The second gives $nf'(a)$.

**Worked, easy.** $f'(3)=4$. Find $\displaystyle\lim_{h\to0}\frac{f(3+2h)-f(3-h)}h$. Here $m=2$, $n=-1$: $(2+1)\cdot4=12$. Watch the sign of $n$.

**Worked, GATE level.** $f(2)=4$, $f'(2)=1$. Find $\displaystyle\lim_{x\to2}\frac{xf(2)-2f(x)}{x-2}$.
1. Form $\frac{8-8}0=\frac00$.
2. We want $f(x)-f(2)$ to appear, so subtract and add $2f(2)$ on top: $xf(2)-2f(2)-2f(x)+2f(2)=(x-2)f(2)-2[f(x)-f(2)]$.
3. Divide by $x-2$: $f(2)-2\cdot\frac{f(x)-f(2)}{x-2}\to f(2)-2f'(2)=4-2=2$.
4. *Check* with an easy function: $f=x+2$ has $f(2)=4$, $f'(2)=1$. The top is $4x-2x-4=2(x-2)$, so the limit is 2 ✓.

*Another way:* L'Hospital gives $f(2)-2f'(x)\to2$. It needs $f'$ to exist near 2 and to be continuous there. The first way needs only $f'(2)$.

## 8.6 Type 5: rules like $f(x+y)=f(x)f(y)$

Use the definition and break $f(x+h)$ with the rule:
$f'(5)=\lim\frac{f(5)f(h)-f(5)}h=f(5)\cdot\lim\frac{f(h)-1}h=f(5)f'(0)$.
**Shortcut:** guess the function. $f(x+y)=f(x)f(y)$ means $f=e^{cx}$. $f(x+y)=f(x)+f(y)$ means $f=cx$.

**Inverse function:** if $g=f^{-1}$, then $g'(b)=\dfrac1{f'(a)}$ where $f(a)=b$. For $f=x^3+x$, $g'(2)$: first solve $f(a)=2$, so $a=1$; then $\frac1{3+1}=\frac14$.

**Worked, easy.** $f(x+y)=f(x)f(y)$ for all $x,y$, $f(5)=32$, $f'(0)=\ln2$. Find $f'(5)$.
1. We know a *rule*, not a formula, so use the definition: $f'(5)=\lim\frac{f(5+h)-f(5)}h$.
2. The rule with $x=5,y=h$: $f(5+h)=f(5)f(h)$. So the top is $f(5)[f(h)-1]$.
3. *Why is $\frac{f(h)-1}h\to f'(0)$?* Put $y=0$ in the rule: $f(5)=f(5)f(0)$, so $f(0)=1$. Then $\frac{f(h)-f(0)}h$ is exactly the definition of $f'(0)$.
4. $f'(5)=32\ln2=22.18$. *Check:* $f=2^x$ fits everything given, and its slope at 5 is $2^5\ln2$ ✓.

**Worked, medium.** $f(x+y)=f(x)+f(y)+2xy$ and $f'(0)=3$. Find $f(2)$.
1. Put $x=y=0$: $f(0)=2f(0)$, so $f(0)=0$.
2. $f'(x)=\lim\frac{f(x)+f(h)+2xh-f(x)}h=\lim\left(\frac{f(h)}h+2x\right)=3+2x$.
3. Integrate: $f=3x+x^2$ (the constant is 0 because $f(0)=0$). $f(2)=6+4=10$.
4. *Check the rule:* $(x+y)^2+3(x+y)=x^2+y^2+2xy+3x+3y$ ✓.

**Inverse function, worked.** $f=x+e^x$, $g=f^{-1}$. Find $g'(1)$.
1. Which $x$ gives $f=1$? $0+e^0=1$, so $x=0$.
2. $f'=1+e^x$, $f'(0)=2$.
3. $g'(1)=\frac12$. *Why:* swapping $x$ and $y$ turns "rise over run" upside down.
**Common wrong solution:** using $f'(1)$. The 1 is a value of $f$, not an $x$.

## 8.7 Minimum at a corner

A minimum can be where $f'=0$ **or where $f'$ doesn't exist**.
- **GATE, ME 2015:** $|x|$ has a minimum at 0.
- **GATE, EE 2014:** $(x-1)^{2/3}=\left(\sqrt[3]{x-1}\right)^2\ge0$, and it is 0 at $x=1$. Minimum at 1, though $f'$ doesn't exist there.

**Worked, GATE level.** $f=x^{2/3}(5-x)$. Find the local maximum and minimum.
1. Write it as powers: $5x^{2/3}-x^{5/3}$.
2. $f'=\frac{10}3x^{-1/3}-\frac53x^{2/3}=\dfrac{10-5x}{3x^{1/3}}$.
3. *Candidates:* the top is 0 at $x=2$; the bottom is 0 at $x=0$ ($f'$ doesn't exist, but $f(0)=0$ does).
4. *Signs of $f'$:* for $x<0$: $\frac+-=-$. For $0<x<2$: $\frac++=+$. For $x>2$: $\frac-+=-$.
5. Down, up, down: **minimum at 0** (value 0), **maximum at 2** (value $3\cdot2^{2/3}=4.76$).

**Common wrong solution:** solving only $f'=0$ and reporting one extremum. The sharp point at 0 is lost.

## 8.8 Which method? Decide before you write

**First ask: is it continuous there?** If not, it isn't differentiable, and you are finished.

| The question shows | Method | Section |
|---|---|---|
| one smooth formula (no joint, no modulus) | the derivative rules; no left and right needed | 1.7, 13.1 |
| $\lvert g(x)\rvert$, or something times it | corners only where $g=0$; use Rules 1 and 2 | 8.2 |
| "how many times differentiable?" | differentiate each side, compare at the joint, repeat until they differ | 8.2 |
| $\max$ or $\min$ of two functions | find the crossings, compare slopes there | 8.2 |
| two rules with unknown constants | values equal, **then** slopes equal | 8.3 |
| $f(0)$ given separately; $x^p\sin\frac1x$ | the definition $\frac{f(h)-f(0)}h$ | 8.4 |
| a limit with $f(a+h)$ in it | it is a derivative in disguise | 8.5, 13.7 |
| $f(x+y)=\dots$ | the definition, or guess the function | 8.6 |
| $x$ in the base and the power, hidden $y$, a letter $t$ | $\ln$, implicit, parametric | 13.3, 13.4 |
| "how many points is $f$ not differentiable at?" | list the suspects: breaks, zeros inside a modulus, joints, vertical tangents. Test each | 8.1, 8.2 |
| "which statement is true" | test $\lvert x\rvert$, $x\lvert x\rvert$, $x^{1/3}$, $x^2\sin\frac1x$ | 8.1, 8.4 |

**Slopes of the pieces, or the definition?**
- **Comparing the slopes of the two pieces is allowed** when $f$ is continuous at the joint and both slopes have a limit there.
- If a slope has **no** limit there, that proves nothing. $x^2\sin\frac1x$ has $f'=2x\sin\frac1x-\cos\frac1x$, which swings for ever near 0. But the definition gives $h\sin\frac1h\to0$, so $f'(0)=0$ exists. **Use the definition.**

## 8.9 A full solution, the usual slips, and the check

$f(x)=ax^2+b$ for $x\le2$ and $x^3$ for $x>2$. Find $a$ and $b$ so that $f$ is differentiable at 2.

1. *Understand:* two unknowns, so we need two equations.
2. *Type:* piecewise with constants. Both pieces are smooth, so comparing slopes is allowed once the values agree.
3. *Values at 2:* $4a+b=8$.
4. *Slopes at 2:* $2ax=4a$ on the left, $3x^2=12$ on the right. So $a=3$.
5. *Back to step 3:* $12+b=8$, so $b=-4$.
6. *Check:* $3\cdot4-4=8$ and $2^3=8$ ✓. Slopes $2\cdot3\cdot2=12$ and $3\cdot4=12$ ✓. With the calculator: $\frac{f(2.001)-f(2)}{0.001}\approx12.006$ and $\frac{f(2)-f(1.999)}{0.001}\approx11.997$ ✓.

**Usual slips**

| Slip | How to avoid it |
|---|---|
| using only the slopes (or only the values) | two unknowns need two equations |
| leaving $x$ in the slope equation | put in the number of the joint: $2ax$ becomes $4a$ |
| losing the chain factor | $(\sin3x)'$ is $3\cos3x$ |
| "the inside is 0, so there is a corner" | check for a double root, or a factor outside that is 0 there |
| "$f'$ doesn't exist, so no minimum" | $\lvert x\rvert$ has one (8.7) |

**Check your answer**

| Answer type | Quick check |
|---|---|
| constants | put them back into **both** the values and the slopes |
| $f'(a)$ is a number | $\dfrac{f(a+0.001)-f(a-0.001)}{0.002}$ |
| "differentiable" or "not" | compute the slope from each side separately. **Don't use the formula in the row above here:** for $\lvert x\rvert$ at 0 it gives 0, although there is a corner |
| a number of corners | sketch the graph and count the sharp points |

**Stuck?** Go back to the definition. It is slower, but it works for every function.

---

# Chapter 9. Mean value theorems

These are in the official EE syllabus.

## 9.1 Rolle's theorem

If $f$ is (1) continuous on $[a,b]$, (2) differentiable inside, (3) $f(a)=f(b)$, then somewhere inside $f'(c)=0$.
*Picture:* you start and end at the same height, so at some point you were level.

**Use:** counting roots. Between two roots of $f$ there's a root of $f'$. $(x-1)(x-2)(x-3)(x-4)$ has 3 gaps, so $f'$ has 3 real roots.

**Why it is true.** If $f$ is flat all the way, every point has slope 0. If not, it goes up or down and must come back to the same height. So it has a highest or lowest point **inside**, and there a smooth curve is level.

**Worked, easy.** $\sin x$ on $[0,\pi]$. Smooth everywhere ✓. $\sin0=\sin\pi=0$ ✓. $\cos c=0$ gives $c=\frac\pi2$, inside ✓.

**Worked, medium: how many real roots has $x^4-4x+1$?**
1. $f'=4x^3-4=4(x^3-1)$ has **one** real root, $x=1$.
2. Between any two roots of $f$ there is a root of $f'$. Three roots of $f$ would need two roots of $f'$. So $f$ has **at most 2**.
3. *Signs:* $f(0)=1$, $f(1)=-2$, $f(2)=9$. Two changes, so **at least 2**.
4. **Exactly 2.**

**Worked, GATE level.** $f=x^3+bx^2+ax$ satisfies Rolle's theorem on $[1,3]$ with $c=2+\frac1{\sqrt3}$. Find $a,b$.
1. *Equal ends:* $1+b+a=27+9b+3a$, so $a+4b=-13$.
2. *Slope 0:* $3c^2+2bc+a=0$. Here $c^2=4+\frac4{\sqrt3}+\frac13$, so $3c^2=13+\frac{12}{\sqrt3}$.
3. Put it in: $13+\frac{12}{\sqrt3}+4b+\frac{2b}{\sqrt3}+a=0$. From step 1, $a+4b=-13$, so $\frac{12+2b}{\sqrt3}=0$ and $b=-6$.
4. $a=-13+24=11$. *Check:* $f(1)=1-6+11=6$ and $f(3)=27-54+33=6$ ✓.

**Common wrong solution:** "$f(a)=f(b)$, so $c$ is the midpoint." True only for quadratics.

## 9.2 Lagrange's mean value theorem (LMVT)

If (1) and (2) hold, then for some $c$ inside:

$$f'(c)=\frac{f(b)-f(a)}{b-a}$$

*Picture:* if your average speed was 75 km/h, your speedometer showed exactly 75 at some moment.

**Recipe:** (1) average slope, (2) $f'(c)$ = that slope, (3) solve, (4) **keep only $c$ strictly inside**.

- **GATE, CH 2016.** $x^3+5$ on $(1,4)$: slope $\frac{69-6}3=21$. $3c^2=21$, $c=\sqrt7=2.65$.
- **GATE, EC 2015.** $1-x^2+x^3$ on $[-1,1]$: slope $\frac{1-(-1)}2=1$. $3c^2-2c-1=0$ gives $c=1$ or $-\frac13$. 1 is an end point, so $-\frac13$.
- **Shortcut: for any quadratic, $c$ is the midpoint.** **GATE, ME 2021:** $x^2-2x+2$ on $[1,3]$: $c=2$. Two seconds.
- **GATE, EE 2013.** $5x^2+10x$ on $(1,2)$: average slope $40-15=25$. *Check:* $y'$ runs from 20 to 30, and the end values 20 and 30 aren't reached in an **open** interval.

**Why it is true.** Tilt the page until the line joining the two ends is level. Now it is Rolle's theorem.

**Worked, easy.** $f=\sqrt x$ on $[0,4]$. Average slope $\frac{2-0}4=\frac12$. $\frac1{2\sqrt c}=\frac12$ gives $c=1$, inside ✓. ($f'$ doesn't exist at 0, but the theorem needs it only **inside**.)

**Worked, medium.** $\ln x$ on $[1,e]$. Average slope $\frac{1-0}{e-1}$. $\frac1c=\frac1{e-1}$, so $c=e-1=1.718$ ✓.

**Worked, GATE (EC 2015 in full).** $f=1-x^2+x^3$ on $[-1,1]$.
1. A polynomial: conditions hold ✓.
2. $f(1)=1-1+1=1$. $f(-1)=1-1-1=-1$. **Careful:** $(-1)^3=-1$.
3. Average slope $\frac{1-(-1)}{1-(-1)}=\frac22=1$.
4. $f'=3x^2-2x$. So $3c^2-2c-1=0$, $(3c+1)(c-1)=0$: $c=-\frac13$ or $c=1$.
5. The interval inside is $(-1,1)$. 1 is an end: **reject it**. $c=-\frac13$.
6. *Check:* $f'(-\frac13)=\frac39+\frac23=1$ ✓.

**Common wrong solution:** reporting $c=1$, or "two values". Step 5 is where the mark is.

## 9.3 Using a bound on the slope

If $|f'|\le M$, then $|f(b)-f(a)|\le M|b-a|$: with a speed limit, the distance is limited.

**GATE, EC 2019.** $f(-1)=0$ and $|f'|\le2$. So $|f(x)-0|\le2|x-(-1)|$, which gives $f(x)\le2|x+1|$.
*Fast way:* test the extreme function $f=2(x+1)$ in each option. Only B survives.

**Worked, easy.** $f(0)=2$ and $f'(x)\le3$. How large can $f(4)$ be? In 4 steps to the right it climbs at most $3\cdot4=12$. So $f(4)\le14$, reached by the line $2+3x$.

**Worked, medium: show $|\sin a-\sin b|\le|a-b|$.** $\sin a-\sin b=\cos c\cdot(a-b)$ for some $c$, and $|\cos c|\le1$. Done.

**Worked, estimate $\sqrt{26}$.** On $[25,26]$: $\sqrt{26}-5=\frac1{2\sqrt c}\cdot1$ with $25<c<26$. Since $\sqrt c>5$, it is less than $\frac1{10}$. So $5<\sqrt{26}<5.1$. (True value 5.099.)

**GATE (EC 2019 in full).** $f(-1)=0$ and $|f'|\le2$ everywhere. Which bound on $f(x)$ is right?
1. We know one value, at $-1$. Apply LMVT between $-1$ and $x$: $f(x)-f(-1)=f'(c)\thinspace(x-(-1))$.
2. So $|f(x)|=|f'(c)|\cdot|x+1|\le2|x+1|$.
3. That includes $f(x)\le2|x+1|$: option B.
4. *Killing the others:* $f=2(x+1)$ obeys both conditions. Put it in the other options at a large $x$ or at $x=0$, where $f(0)=2$. They fail.
**Common wrong solution:** writing $2|x|$. The distance is measured from $-1$, not from 0.

## 9.4 Integral form

$\int_a^bf\thinspace dx=f(\xi)(b-a)$ for some $\xi$ (**GATE, ME 2018**). Area = average height × width.

**Why it is true.** The average height lies between the lowest and the highest value. A continuous function takes every value between them (IVT). So somewhere it equals its average.

**Worked, easy.** $f=x^2$ on $[0,3]$.
1. Area $\int_0^3x^2dx=9$. Width 3. Average height 3.
2. $\xi^2=3$, $\xi=\sqrt3=1.732$, inside ✓. ($-\sqrt3$ is outside.)

**Condition:** $f$ must be **continuous**. If $f=0$ on $[0,1]$ and 2 on $(1,2]$, the average is 1, and $f$ is never 1.

**Don't mix them up:** LMVT is about the average **slope**. This one is about the average **height**.

## 9.5 Cauchy's form

$\dfrac{f'(c)}{g'(c)}=\dfrac{f(b)-f(a)}{g(b)-g(a)}$. For $x^2,x^3$ on $[1,2]$: $\frac{2c}{3c^2}=\frac37$, so $c=\frac{14}9$.

**Conditions:** both functions continuous on $[a,b]$ and differentiable inside, and $g'\ne0$ inside. With $g=x$ it becomes LMVT.

**Worked in full.** $f=x^2$, $g=x^3$ on $[1,2]$.
1. Right side: $\frac{4-1}{8-1}=\frac37$.
2. Left side: $\frac{2c}{3c^2}=\frac2{3c}$. (We may cancel $c$, because $c\ne0$ on this interval.)
3. $\frac2{3c}=\frac37$, so $9c=14$ and $c=\frac{14}9=1.556$, inside ✓.

**Worked, trig.** $f=\sin x$, $g=\cos x$ on $[0,\frac\pi2]$.
1. Right side: $\frac{1-0}{0-1}=-1$. 2. Left side: $\frac{\cos c}{-\sin c}$. 3. So $\cos c=\sin c$ and $c=\frac\pi4$ ✓.

**Common wrong solution:** using LMVT on each function and dividing. That gives two *different* $c$'s: here $\frac32$ for $x^2$ and $\sqrt{7/3}=1.528$ for $x^3$. Cauchy's $c$ is the same in both.

## 9.6 Which theorem?

| The question says | Use | Section |
|---|---|---|
| same height at both ends, "$f'(c)=0$" | Rolle | 9.1 |
| "find $c$", "average rate", "at some point the slope is" | Lagrange (LMVT) | 9.2 |
| a limit on $\lvert f'\rvert$; "largest possible $f(b)$" | LMVT as a speed limit | 9.3 |
| $\int_a^bf$ equals $f$ at some point × width | integral form | 9.4 |
| two functions, a ratio of slopes | Cauchy | 9.5 |
| "$f$ has a root" | IVT, not a mean value theorem | 7.7 |
| "at most how many roots?" | Rolle: if $f'$ has $n$ real roots, $f$ has at most $n+1$ | 9.1 |

## 9.7 When the theorems fail

Check **both** conditions before you solve for $c$: continuous on $[a,b]$, and differentiable inside.

| $f$ on the interval | Broken condition | Average slope | Is there a $c$? |
|---|---|---|---|
| $\lvert x\rvert$ on $[-1,1]$ | corner at 0 | 0 | **no**: the slope is only $-1$ or 1 |
| $\frac1x$ on $[-1,1]$ | break at 0 | 1 | **no**: $-\frac1{x^2}$ is always negative |
| $x$ on $[0,1)$, with $f(1)=0$ | break at the **end** 1 | 0 | **no**: the slope is always 1 |
| $x^{1/3}$ on $[-1,1]$ | vertical tangent at 0 | 1 | **yes**: $c=\pm\frac1{3\sqrt3}\approx\pm0.192$ |

> **If the conditions hold, a $c$ is guaranteed. If they fail, there is no guarantee, but a $c$ may still exist** (last row).

So "the theorem can't be applied" and "no such $c$ exists" are different statements. An MSQ can offer both.

**The reverse is false too.** $f'(c)=0$ doesn't mean that two points have the same height: $x^3$ has $f'(0)=0$ but never repeats a value.

## 9.8 A full solution, the usual slips, and the check

How many values of $c$ satisfy Rolle's theorem for $f=x^3-6x^2+11x-6$ on $[1,3]$?

1. *Allowed?* A polynomial is continuous and differentiable everywhere ✓. $f(1)=0$ and $f(3)=0$: equal ✓.
2. *Solve:* $3c^2-12c+11=0$, so $c=2\pm\frac1{\sqrt3}$, that is 1.423 and 2.577.
3. *Inside?* Both are strictly between 1 and 3 ✓. Answer **2**.
4. *Check:* $f=(x-1)(x-2)(x-3)$ has two gaps between its roots, so $f'$ has a root in each ✓.

**Usual slips**

| Slip | How to avoid it |
|---|---|
| dividing by the wrong width | $b-a$ on $[-1,1]$ is 2, not 0 or 1 |
| keeping a $c$ at an end or outside | write "$a<c<b$" next to every root |
| setting $f(c)$, not $f'(c)$, equal to the slope | the theorem is about **slope** |
| solving without testing the conditions | look for $\lvert\ \rvert$, a bottom that is 0, a fractional power |

**Check your $c$:** put it into $f'$. You must get the average slope back. For a quadratic it must be the midpoint.

---

# Chapter 10. Exam tricks

## 10.1 The calculator trick (your safety net)

The GATE screen calculator can check almost any limit in 20 seconds. **First make sure it is on Rad, not Deg.**

> Put a number **near** $a$ and look. For $x\to0$ use $x=0.01$. For $x\to\infty$ use $x=1000$.

$\dfrac{\ln(1+4x)}{e^{3x}-1}$ at $x=0.01$: $\frac{0.039221}{0.030455}=1.288$. The options are 0, $\frac1{12}$, $\frac43$, 1. Clearly $\frac43$.

- Use $x=0.1$ (not 0.0001) when the bottom is $x^3$ or $x^4$. With a tiny $x$ the calculator loses digits and gives nonsense.
- Try $-0.01$ too, if there is a modulus or $\frac1x$ in a power.
- For $1^\infty$, compute power × (base − 1).
- **It can't detect a limit that oscillates.** If two nearby numbers give very different values, suspect "doesn't exist".

## 10.2 Kill the options

- **Sign:** is the expression positive near $a$? Remove negative options.
- **Size:** $\frac{\sin x}x<1$ always, so a limit like $\left[\frac{\sin x}x\right]$ can't be 1.
- **Letters in the options:** put easy numbers. ME 2020 has $c$ in the options: take $c=1$. Then the options are 1, 2, $\frac12$, 2; compute once and choose. (If two options tie, take $c=2$.)
- **"For all functions" questions:** test $|x|$, $x^2$, $x^3$, $x\sin\frac1x$, $\frac{|x|}x$. One of them usually kills each wrong option.

## 10.3 Know the answer from the form

| You see | Answer |
|---|---|
| $\sqrt{x^2+bx}-x$, $x\to\infty$ | $\frac b2$ |
| $(1+ax)^{b/x}$, $x\to0$ | $e^{ab}$ |
| $(1+\frac ax)^{bx}$, $x\to\infty$ | $e^{ab}$ |
| $\frac{\cos ax-\cos bx}{x^2}$ | $\frac{b^2-a^2}2$ |
| $\frac{a^x-b^x}x$ | $\ln\frac ab$ |
| $\left(\frac{a^x+b^x}2\right)^{1/x}$, $x\to0$ | $\sqrt{ab}$ |
| $(a^x+b^x)^{1/x}$, $x\to\infty$ | the bigger of $a,b$ |
| $\frac{x^m-1}{x^n-1}$, $x\to1$ | $\frac mn$ |
| MVT point of a quadratic | midpoint |
| Step input, stable system | $G(0)$ |

## 10.4 The most common mistakes

1. Using L'Hospital when the form isn't $\frac00$ or $\frac\infty\infty$.
2. Replacing $\sin x$ by $x$ inside a subtraction that cancels.
3. $\sqrt{x^2}=x$ for negative $x$.
4. Writing 1 for $1^\infty$.
5. $\frac{\sin x}x=1$ when $x\to\infty$.
6. $\left[\frac{\sin x}x\right]=1$. It's 0.
7. Comparing slopes without checking values first.
8. Keeping an MVT answer that is an end point.
9. Final value theorem without checking the poles.
10. "L'Hospital's result doesn't exist, so the limit doesn't exist." Wrong: try another move.
11. Calculator in degrees.

## 10.5 Time plan

- 1-mark limit: 60 to 90 seconds. 2-mark: up to 3 minutes.
- No idea after 30 seconds? Name the form, then scan the signal column of Chapter 3.
- Still stuck? Calculator trick, choose, mark for review.
- For numerical answers there is no negative marking: always fill in something. For MCQs, guess only if you can remove at least one or two options.

## 10.6 Two methods both work: which is quicker?

| Question | Usually quicker | Change over when |
|---|---|---|
| $\frac00$ polynomials, small powers | factor | powers are high ($x^7-2x^5+1$ over $x^3-3x^2+2$ at 1): one round of L'Hospital gives $\frac{-3}{-3}=1$ |
| $\frac00$, everything multiplied | replacements (4.1) | parts are subtracted and cancel: use series |
| $\frac00$ with $x^3$ or higher below | series | you don't remember the series: L'Hospital, simplifying each round |
| $\sqrt{x^2+bx}-x$ at $\infty$ | the $\frac b2$ shortcut | the coefficient of $x^2$ isn't 1: conjugate |
| $1^\infty$ | power × (base − 1) | the base doesn't go to 1: take out the biggest term |
| $\frac\infty\infty$ | compare the biggest terms | there is an integral on top: L'Hospital with Leibniz |
| "for all functions", "always true" | counter-examples | you can't break an option: prove it with a theorem |
| letters in the options | put in easy numbers | two options give the same value: try another number |

**Rule:** if a method hasn't made the question shorter after two lines, stop and take the next one.

---

# Chapter 11. One-page revision sheet

**Order of attack for any limit**

1. Substitute. A number? Done.
2. Name the form.
3. Modulus, $[\ ]$, piecewise or $e^{1/x}$? Do both sides separately.
4. $x\to a\ne0$ with trig, $\ln$ or $e$? Shift: $x=a+h$.
5. Choose by form:

| Form | First choice | Second choice |
|---|---|---|
| $\frac00$ polynomial | factor | $\frac{x^n-a^n}{x-a}=na^{n-1}$ |
| $\frac00$ with roots | conjugate | $(1+u)^n\approx1+nu$ |
| $\frac00$ trig, $e$, $\ln$ | replacements | series, then L'Hospital |
| $\frac\infty\infty$ | highest power | who wins: $\ln\ll x^n\ll e^x$ |
| $\infty-\infty$ | conjugate or one fraction | series |
| $0\cdot\infty$ | move one factor down | $t=\frac1x$ |
| $1^\infty$ | $e^{\lim g(f-1)}$ | $e^{g\ln f}$ |
| $0^0,\infty^0$ | $e^{g\ln f}$ | |
| wild sine or cosine | squeeze | |
| integral on top | Leibniz + L'Hospital | |
| long sum | integral from 0 to 1 | |

**Five steps for every question:** understand, name the type, choose (is it allowed?), carry through, check.
**Continuity:** left = right = value. **Differentiability:** values equal, then slopes equal.
**Which method:** continuity 7.10, differentiability 8.8, mean value theorems 9.6.
**Breaks:** bottom 0, joints, $[\ ]$. **Corners:** zeros inside a modulus, joints, crossings of max/min. Test each suspect.
**Check:** constants go back into values **and** slopes; $c$ goes back into $f'$ and must be strictly inside.
**Theorems need their conditions:** IVT continuous on $[a,b]$; Rolle and LMVT also differentiable inside. $|x|$ on $[-1,1]$ breaks them.
**$|x-a|\thinspace k(x)$:** differentiable at $a$ only if $k(a)=0$.
**IVT:** opposite signs → a root. **Rolle:** equal ends → $f'=0$. **LMVT:** $f'(c)$ = average slope.
**$x^x$:** take $\ln$ first. **Taylor about $a$:** $x=a+h$. **$f^{(n)}(0)$** = $n!$ × coefficient. **Partial derivative:** put the frozen numbers in first.
**Two variables:** $x=r\cos\theta$, $y=r\sin\theta$, then count the power of $r$: 0 broken, 1 continuous only, more than 1 differentiable (details and exceptions in 13.9).

---

# Chapter 12. Every GATE question, and which section solves it

These are all the questions on these topics in the EE, EC, IN, ME, CE and CH papers from 2007 to 2026. The full question text is in `Limits_Questions.md` and `Continuity_Questions.md`. ✓ means the answer matches the official GATE key printed in the paper PDF. **Before the exam you should be able to solve every line of this table.**


## Limits (53)

| Question | Section | Answer | Key step |
|---|---|---|---|
| EE 2010, Q.26 | 7.2 | **(D)** a maximum | As $t \to 0$, $f \to 1$, and $\sin t/t = 1 - t^2/6 + \dots < 1$ on both sides, so it is a maximum (taking $f(0)=1$). |
| EE 2017 Set 1, Q.2 ✓ | Move 1 | **(D)** $2i$ | The denominator is $(z^2+2)(z-i)$ and the numerator is $(z+i)(z-i)$. Cancel: $\frac{2i}{i^2+2} = 2i$. |
| EE 2018, Q.33 ✓ | 6.1 | **(C)** $x_{1f} = x_{2f} < \infty$ | Add the equations: $x_1+x_2$ is constant. Subtract them: $x_2-x_1$ decays as $e^{-2t}$. Both settle at the average of the initial values. |
| EE 2020, Q.2 ✓ | 12.1 below | **(C)** $\frac{1}{2\pi}\int_{-\pi}^{\pi} \sin p\theta \cos q\theta\thinspace  d\theta = 0$ | See 12.1 below. |
| EC 2007, Q.4 | Move 5 | **(A)** $0.5$ | $\sin(\theta/2) \sim \theta/2$. |
| EC 2010, Q.31 | 6.2 | **(D)** $4$ | Final value: $\lim_{s\to0} sF(s) = \frac{1}{K-3} = 1$, so $K=4$. Poles of $s^2+4s+1$ are in the left half plane, so the theorem is valid. |
| EC 2014 Set 2, Q.4 ✓ | Move 10 | **(C)** $e$ | The definition of $e$. |
| EC 2017 Set 2, Q.19 ✓ | 6.1 | **$5$** | $x_1$ stays 0. $\dot x_2 = -9x_2+45$ settles at $45/9 = 5$. |
| EC 2017 Set 2, Q.34 ✓ | 6.3 | **$0.5$** | $1/s$ integrates: $\frac1\pi\int_0^\infty \frac{\sin t}{t}dt = \frac1\pi\cdot\frac\pi2$. |
| EC 2022, Q.33 | 6.3 | **$0$** | For $t>2$, $y = \int_{t-2}^{t} e^{-\tau}d\tau = e^{-t}(e^2-1) \to 0$. |
| EC 2024, Q.13 | 6.2 | **(D)** $\lim_{t\to\infty} e(t)$ does not exist, $e(t)$ is oscillatory | Characteristic equation: $s^3+3s^2+2s+6 = (s+3)(s^2+2)$. Poles at $\pm j\sqrt2$, so $e(t)$ keeps oscillating. The final value theorem would wrongly give 0, which is option A. |
| IN 2007, Q.41 | 6.1 | **(D)** $-k \tau$ | First-order lag: $\theta = k(t-\tau+\tau e^{-t/\tau})$, so the error tends to $-k\tau$. |
| IN 2008, Q.2 | Move 5 | **(C)** $1$ | Standard limit. |
| IN 2016, Q.2 ✓ | Move 3 | **$0.5$** | Conjugate: $\frac{n-1}{\sqrt{n^2+n}+\sqrt{n^2+1}} \to \frac12$. |
| IN 2021, Q.2 ✓ | 5.2 | **(C)** $2$ | At the limit, $x = 0.5x+1$, so $x=2$. It converges because $\vert 0.5\vert <1$. |
| IN 2021, Q.46 ✓ | 6.2 | **$1$** | $y(\infty) = G(0) = 2$, so $e(\infty) = 2-1$. |
| IN 2023, Q.23 | Move 12 | **(A)** $0$ | Squeeze: $\vert x\sin(1/x)\vert  \le \vert x\vert  \to 0$. |
| IN 2024, Q.44 | 6.2 | **(A)** $\frac{K - 1}{K}$ | $\frac{Y}{R} = \frac{1}{s^2+s+K}$, so $y(\infty) = \frac1K$ and $e_{ss} = 1-\frac1K$. **Trap:** the error is $r-y$, not $r-Ky$ (which would give 0). |
| ME 2007, Q.27 | Move 13, 4.3 | **(B)** $\frac{1}{6}$ | The next term of the $e^x$ series is $x^3/6$. |
| ME 2008, Q.3 | Move 1 | **(B)** $\frac{1}{12}$ | Derivative of $x^{1/3}$ at 8: $\frac13\cdot 8^{-2/3} = \frac1{12}$. |
| ME 2011, Q.13 | Move 5 | **(D)** $1$ | Standard limit. |
| ME 2012, Q.14 ✓ | Move 5 | **(B)** $\frac{1}{2}$ | Standard limit. |
| ME 2014 Set 1, Q.2 ✓ | 4.3 | **(A)** $0$ | $\frac{x^3/6}{x^2/2} = \frac x3 \to 0$. |
| ME 2014 Set 2, Q.2 ✓ | 4.1 | **(B)** $0.5$ | $\frac{2x}{4x}$. |
| ME 2015 Set 1, Q.14 ✓ | Move 5 | **(C)** $\frac{1}{4}$ | $1-\cos(x^2) \sim x^4/2$. |
| ME 2015 Set 3, Q.26 ✓ | Move 5 | **$-\frac{1}{3}$** | Divide by $x$: $\frac{-1}{2+1}$. Enter $-0.33$. |
| ME 2016 Set 3, Q.2 ✓ | Move 5 | **(C)** $\frac{4}{3}$ | $\frac{4x}{3x}$. |
| ME 2016 Set 3, Q.28 ✓ | Move 3 | **(C)** $\frac{1}{2}$ | Conjugate: $\frac{x-1}{\sqrt{x^2+x-1}+x} \to \frac12$. |
| ME 2017 Set 1, Q.2 ✓ | Move 5 | **(D)** $-1$ | $x^2-\frac{\sin x}{x} \to 0-1$. |
| ME 2020 Set 1, Q.2 ✓ | Move 4 | **(C)** $\frac{c}{c + 1}$ | Let $t = 1-x$. Numerator $\sim ct$; denominator $= 1-(1-t)e^{-ct} \sim ct+t$. |
| ME 2021 Set 1, Q.2 ✓ | Move 5 | **(C)** $\frac{1}{2}$ | Standard limit. |
| ME 2022 Set 1, Q.11 | Move 13 | **(A)** $\alpha=-3\pi$, and $p=\pi$ | The denominator is 0 at $\pi$, so the numerator must be too: $3\pi^2+\alpha\pi=0$, $\alpha=-3\pi$. L'Hospital: $\frac{2\pi-3\pi}{1-2} = \pi$. |
| CE 2010, Q.1 | Move 5 | **(A)** $\frac{2}{3}$ | $\sin(ax)/x \to a$. (The square brackets are ordinary brackets here, not the greatest integer function.) |
| CE 2014 Set 1, Q.1 ✓ | Move 2 | **(C)** $1$ | Divide by $x$: $1+\frac{\sin x}{x} \to 1$. L'Hospital gives $1+\cos x$, which oscillates and proves nothing. |
| CE 2014 Set 2, Q.26 ✓ | Move 5 | **(A)** $\ln x$ | Standard form $\frac{a^t-1}{t} \to \ln a$. The variable is $\alpha$, not $x$. (The paper writes $\log x$ for $\ln x$.) |
| CE 2015 Set 2, Q.14 ✓ | Move 10 | **(D)** $e^2$ | $(e)^2$. |
| CE 2016 Set 2, Q.5 ✓ | 5.5 | **(D)** Limit does not exist | Along $y=mx$ the value is $\frac{m}{1+m^2}$, which depends on $m$. |
| CE 2017 Set 1, Q.21 ✓ | Move 5 | **$-1$** | $\frac{\tan x}{x}\cdot\frac{1}{x-1} \to 1\cdot(-1)$. |
| CE 2019 Set 1, Q.1 ✓ | Move 5 | **(A)** $\lim_{x\to0}\left(\frac{\sin4x}{\sin2x}\right)=2$ and $\lim_{x\to0}\left(\frac{\tan x}{x}\right)=1$ | $\frac{4x}{2x} = 2$ and $\frac{\tan x}{x} \to 1$. |
| CE 2019 Set 2 (PDF header: Set No 3), Q.3 ✓ | Move 6, 12 | **(D)** $2$ | Squeeze: both sides tend to 2. |
| CE 2020 Set 1, Q.2 ✓ | Move 2 | **(B)** $\frac{1}{4}$ | Same degree: ratio of leading coefficients. |
| CE 2020 Set 2, Q.2 ✓ | Move 2 | **(C)** $3$ | Take $x$ out of the root: $\frac{x\sqrt{9+2020/x^2}}{x(1+7/x)} \to 3$. L'Hospital loops here. |
| CE 2021 Set 1, Q.18 ✓ | Move 8 | **$0.5$** | Let $t=x-1$: $\frac{t-\ln(1+t)}{t\ln(1+t)} \sim \frac{t^2/2}{t^2}$. |
| CE 2021 Set 2, Q.1 ✓ | Move 2 | **(A)** $0$ | Behaves like $\frac{\ln x}{x} \to 0$. |
| CE 2024 Set 2, Q.47 | Move 10 | **5.13** | $e^{0.05}-1 = 0.05127$. |
| CE 2025 Set 1, Q.36 | Move 3 | **(B)** $-0.5$ | Conjugate: $\frac{-x}{x+\sqrt{x^2+x}} \to -\frac12$. Watch the sign. |
| CH 2008, Q.3 | Move 5 | **(B)** $0$ | Bounded over infinite. The value 1 is for $x\to0$. |
| CH 2009, Q.21 | Move 4 | **(A)** $-\infty$ | Let $h = x-\frac\pi2$: $\frac{-\sin h}{h^3} \sim -\frac{1}{h^2} \to -\infty$ from both sides. |
| CH 2010, Q.30 | 5.4 | **(C)** $0$ | The integral is $\frac{g(x)^2}{x} = g(x)\cdot\frac{g(x)}{x} \to 0\cdot2$. |
| CH 2018, Q.46 ✓ | 2.3 | **$0$** | $\frac{dy}{dx} = -2xe^{-x^2}$, so the expression is $-2e^{-x^2} \to 0$. |
| CH 2019, Q.2 ✓ | 5.1 | **(A)** $\infty$ | $\vert \tan x\vert  \to \infty$ from both sides and $x \to \frac\pi2$. The modulus is what makes the two sides agree. |
| CH 2023, Q.11 | 4.1 | **(B)** $2$ | $e^x-1 \sim x$. |
| CH 2026, Q.22 | 4.3 | **(A)** $-1$ | $\frac{x^2/2}{-x^2/2}$. |

**12.1 EE 2020, Q.2, worked out.** The question asks what is true for **all** allowed choices.
- **(C) is the answer.** $\sin p\theta$ is odd (it changes sign when $\theta$ does) and $\cos q\theta$ is even. Odd × even is odd, and an odd function integrated from $-\pi$ to $\pi$ always gives 0.
- (A) fails for $n=-m$, which is allowed because $m\ne n$. For $m=1,n=-1$ the integral is $-\frac\pi2$.
- (B) fails for $p=1,q=2$: the integral is $\frac43$.
- (D) is the limit trap. For most $p,q$ the integral stays bounded, so dividing by $2\alpha\to\infty$ gives 0. But for $q=-p$ the average of $-\sin^2p\theta$ is $-\frac12$, not 0.

*Lesson:* for "true for all", try the special values $q=-p$, 0 and 1.


## Continuity (14)

| Question | Section | Answer | Key step |
|---|---|---|---|
| ME 2014 Set 3, Q.2 ✓ | 7.1 | **(D)** the limit must exist at the point and the value of limit should be same as the value of the function at that point | This is the definition: left limit = right limit = value. |
| ME 2016 Set 2, Q.2 ✓ | 7.4 | **(C)** $-4$ and 1 | Denominator $(x+4)(x-1) = 0$. A rational function breaks only where the denominator is 0. |
| CE 2011, Q.27 | 7.3 | **(C)** $1$ | Let $h=\frac\pi2-x$: $\frac{\lambda\sin h}{h} \to \lambda$. |
| EC 2016 Set 1, Q.3 ✓ | 8.1 | **(B)** P is false, Q is true, R is true | Differentiable implies continuous, not the reverse ($\vert x\vert$). |
| CE 2023 Set 1, Q.11 | 7.8 | **(D)** The integral does not converge | The integrand is infinite at 0, inside the interval. Each half, $\int_0^1 x^{-2}dx$, diverges. Blind use of $-1/x$ gives $-2$, the trap. |
| EE 2015 Set 1, Q.12 ✓ | 7.7 | **(C)** $f(a)\cdot f(b)>0$ | If the signs were opposite, the intermediate value theorem would force a root. |
| EE 2017 Set 2, Q.26 ✓ | 7.5 | **(A)** $0$ | For $x<0$: $g=-x>0$, so $f(g)=x^2$, continuous. The breaks are at 0 and 1, outside the open interval. |
| CE 2022 Set 1, Q.45 | 8.2 | **(A, B)** | The lines meet at $x=2$ in a V: continuous, lowest point there, but a corner. |
| EE 2010, Q.26 | 7.2 | **(D)** a maximum | The gap at 0 is removable with $f(0)=1$, and $f<1$ on both sides. The accepted answer is the maximum, not the discontinuity. |
| EE 2021, Q.26 ✓ | 7.7 | **(B)** one real root | $p(0)=2$, $p(1)=-1$: at least one. $p'=4x^2(x-3)<0$: at most one. |
| EE 2020, Q.1 ✓ | 7.7 | **(A)** $d$ can be chosen to ensure that $x=0$ is a root for any given set $a,b,c$. | Take $d=0$. (B) $(x-1)^3$. (C) an odd degree always has a real root. (D) a large $c$ of sign opposite to $a$ gives three real roots, so strictly it is false, but it is loosely worded and the **official key accepted A or D**. |
| EE 2009, Q.38 | 7.7 | **(C)** cannot have more than two extrema and more than three zero crossings | The derivative is quadratic: at most 2 extrema. The cubic has at most 3 zeros, and at least one. |
| EC 2025, Q.51 | 7.8 | **(A)** $\beta=5m,\ \alpha=7M$ | The length is 6, so $6m \le I \le 6M$. Any $\beta\le6m$ with $\alpha\ge6M$ works (as $f\ge0$). |
| CE 2026 Set 1, Q.36 | 7.8 | **(C)** $\frac{1}{2}$ | $\int_0^2\frac{x^2}{4}dx=\frac23$ too, so $\int_0^2\left(f-\frac x2\right)^2dx=0$. $f$ is continuous, so $f=\frac x2$ everywhere. |

## Differentiability and mean value theorems (17)

| Question | Section | Answer | Key step |
|---|---|---|---|
| ME 2012, Q.12 ✓ | 8.1 | **(C)** continuous and non-differentiable | Slopes: $-1$ on the left, $+1$ on the right. |
| ME 2010, Q.5 | 8.2 | **(C)** is continuous $\forall x\in\mathbb{R}$ and differentiable $\forall x\in\mathbb{R}$ except at $x=2/3$ | The corner is where the inside is 0: $x=\frac23$. |
| ME 2015 Set 2, Q.12 ✓ | 8.7 | **(A)** a minimum | $\vert x\vert \ge0$ with equality at 0. A minimum can sit at a corner; $f'=0$ isn't required. |
| EE 2014 Set 2, Q.3 ✓ | 8.7 | **(C)** $1$ | It is a square of a cube root, so $\ge0$, and is 0 at $x=1$. $f'$ doesn't exist there (a cusp). |
| IN 2026, Q.12 | 8.2 | **(D)** $f(x)$ is continuous and differentiable at $x=0$. | $x^2$ and $-x^2$: both have value 0 and slope 0 at 0. |
| EE 2018, Q.11 ✓ | 8.2 | **(D)** $f(x)$ is differentiable but its first derivative is not differentiable at $x=0$. | $f'(x)=2\vert x\vert$: continuous, with a corner at 0. |
| IN 2007, Q.24 | 8.2 | **(C)** twice differentiable but not thrice | $f''=6\vert x\vert$, which has a corner at 0. |
| CH 2021, Q.16 ✓ | 8.3 | **(A, B, C)** | At 1 it is just $x^2$. At 0 the slopes are $-1$ and $0$. |
| CE 2023 Set 1, Q.48 | 8.2 | **(A)** The function is continuous at all $x$ | Corners at $x=n\pi$. The factor $e^x$ grows, so it is neither periodic nor bounded. |
| ME 2018 Set 1, Q.3 ✓ | 9.4 | **(A)** $f(\xi)(b-a)$ | Area = average height times width. |
| ME 2021 Set 1, Q.34 ✓ | 9.2 | **(C)** $2$ | For any quadratic the MVT point is the midpoint. |
| CH 2016, Q.29 ✓ | 9.2 | **2.65** | $3c^2=\frac{69-6}{3}=21$, $c=\sqrt7$. |
| EE 2017 Set 1, Q.26 ✓ | 8.3 | **(B)** $f(x)$ is differentiable at $x=1$ for the unique values of $a$ and $b$. | Value: $a+b=e$. Slope: $1+2a+b=e$. So $a=-1$, $b=e+1$, unique. Option C uses only continuity. |
| EE 2024, Q.44 | 8.2 | **(B)** $f(t)$ is differentiable and its derivative is continuous. | $f'=2\max(0,t)$: continuous, but with a corner at 0. |
| EE 2013, Q.46 | 9.2 | **(B)** $25$ | MVT: $\frac{40-15}{1}=25$. Also $y'=10x+10$ lies strictly between 20 and 30. |
| EC 2015, Q.12 ✓ | 9.2 | **(B)** $-\frac{1}{3}$ | $3x^2-2x=\frac{1-(-1)}{2}=1$ gives $x=1,-\frac13$. Reject 1: it is an end point. |
| EC 2019, Q.26 ✓ | 9.3 | **(B)** $f(x)\le2\vert x+1\vert$ | MVT between $-1$ and $x$: $\vert f(x)-0\vert \le2\vert x+1\vert$. Test $f=2(x+1)$: it breaks A, C and D. |

---

# Chapter 13. Extra tools for new question types

GATE likes to take an old idea and ask it in a new shape. This chapter covers the shapes that Chapters 1 to 11 don't. EE itself asked two of them: a partial derivative in 2017 and a directional rate of change in 2025.

The rules here are short. In each section, do three things: **recognise** the shape from the table below, see whether a small change makes it shorter, then apply the rule and **check** (13.12).

| You see | Obvious method, and why it hurts | Change it first | Section |
|---|---|---|---|
| $\sin^{-1}$ or $\tan^{-1}$ of something ugly | chain rule: a page of algebra | put $x=\tan\theta$ or $\sin\theta$; the inverse cancels | 13.2 |
| $x^x$, $(\sin x)^x$, long products | no rule fits | take $\ln$ | 13.3 |
| $x$ and $y$ mixed, can't solve for $y$ | solving for $y$ | differentiate as it stands | 13.4 |
| $x(t)$ and $y(t)$ | removing $t$ | divide the two derivatives | 13.4 |
| "10th derivative at 0" | differentiating 10 times | read it from the series | 13.6 |
| Taylor series about $x=a$ | many derivatives | $x=a+h$, then a series you know | 13.5 |
| $f(a+h)-2f(a)+f(a-h)$ | L'Hospital twice | it is $f''(a)$ in disguise | 13.7 |
| $\dfrac{\partial f}{\partial x}$ at a point | differentiating everything | put the numbers for $y,z$ in first | 13.8 |
| "$f(x,y)$ is differentiable at $(0,0)$?" | only checking the partials | use $x=r\cos\theta$, $y=r\sin\theta$ | 13.9 |

## 13.1 The rest of the derivative table

You know $x^n,\sin,\cos,\tan,e^x,\ln x$ from 1.7. Add these:

| Function | Derivative | Memory hook |
|---|---|---|
| $\sec x$ | $\sec x\tan x$ | |
| $\csc x$ | $-\csc x\cot x$ | every "co" function gets a minus |
| $\cot x$ | $-\csc^2x$ | |
| $\sin^{-1}x$ | $\dfrac1{\sqrt{1-x^2}}$ | |
| $\cos^{-1}x$ | $-\dfrac1{\sqrt{1-x^2}}$ | because $\sin^{-1}x+\cos^{-1}x=\frac\pi2$ |
| $\tan^{-1}x$ | $\dfrac1{1+x^2}$ | |
| $\sinh x=\dfrac{e^x-e^{-x}}2$ | $\cosh x$ | no minus signs here |
| $\cosh x=\dfrac{e^x+e^{-x}}2$ | $\sinh x$ | |
| $a^x$ | $a^x\ln a$ | |

$\sin^{-1}x$ means "the angle whose sine is $x$". It is **not** $\frac1{\sin x}$.

**Two rules used all the time**
- **Product:** $(uv)'=u'v+uv'$. &emsp; **Quotient:** $\left(\dfrac uv\right)'=\dfrac{u'v-uv'}{v^2}$.
- **Chain:** differentiate the outside, keep the inside, then multiply by the derivative of the inside. $\left(e^{x^2}\right)'=e^{x^2}\cdot2x$.

## 13.2 Simplify before you differentiate

**A habit that saves time.** If the function is already tidy, skip this and differentiate. A derivative of an ugly expression is ugly. A derivative of a tidy one is one line.

| Ugly | Change | Tidy |
|---|---|---|
| $\sin^{-1}\dfrac{2x}{1+x^2}$ (for $\lvert x\rvert<1$) | $x=\tan\theta$ | $2\tan^{-1}x$ |
| $\cos^{-1}\dfrac{1-x^2}{1+x^2}$ (for $x>0$) | $x=\tan\theta$ | $2\tan^{-1}x$ |
| $\tan^{-1}\dfrac{2x}{1-x^2}$ (for $\lvert x\rvert<1$) | $x=\tan\theta$ | $2\tan^{-1}x$ |
| $\tan^{-1}\dfrac{1+x}{1-x}$ (for $x<1$) | $1=\tan\frac\pi4$ | $\frac\pi4+\tan^{-1}x$ |
| $\sin^{-1}\left(2x\sqrt{1-x^2}\right)$ (small $x$) | $x=\sin\theta$ | $2\sin^{-1}x$ |
| $\ln\sqrt{\dfrac{1+x}{1-x}}$ | log rules | $\frac12[\ln(1+x)-\ln(1-x)]$ |
| $\dfrac{x^2+3x+2}{x+1}$ | factor | $x+2$ |

**How to choose:** $1+x^2$ → $x=\tan\theta$. &emsp; $\sqrt{1-x^2}$ → $x=\sin\theta$. &emsp; $\sqrt{x^2-1}$ → $x=\sec\theta$.

**Example.** Differentiate $\sin^{-1}\dfrac{2x}{1+x^2}$ at $x=\frac12$.
1. $1+x^2$ is there, so put $x=\tan\theta$.
2. $\dfrac{2\tan\theta}{1+\tan^2\theta}=\sin2\theta$.
3. $\sin^{-1}(\sin2\theta)=2\theta=2\tan^{-1}x$.
4. Derivative: $\dfrac2{1+x^2}=\dfrac2{1.25}=1.6$.

**Example (modulus).** **GATE, CH 2022:** $f=e^{-|x|}$, find $f'(-1)$. Remove the modulus first. Near $-1$, $|x|=-x$, so $f=e^x$ and $f'(-1)=\frac1e$.

## 13.3 $x$ in the base and in the power: take $\ln$

$x^n$ has a fixed power. $a^x$ has a fixed base. $x^x$ has neither, so **neither rule works**.

**Steps:** (1) take $\ln$ of both sides, so the power comes down. (2) Differentiate; the left side gives $\frac{y'}y$. (3) Multiply by $y$.

**Example.** $y=x^x$. $\ln y=x\ln x$. $\dfrac{y'}y=\ln x+1$. So $y'=x^x(1+\ln x)$.

**Example.** $y=x^{\sin x}$. $\dfrac{y'}y=\cos x\ln x+\dfrac{\sin x}x$. At $x=\frac\pi2$: $y=\frac\pi2$, so $y'=\frac\pi2\left(0+\frac2\pi\right)=1$.

**Also use it for long products and quotients.** $y=\dfrac{(x+1)^3\sqrt{x+4}}{(x+2)^2}$ at $x=0$: $y=\frac{1\cdot2}4=\frac12$. $\dfrac{y'}y=\dfrac3{x+1}+\dfrac1{2(x+4)}-\dfrac2{x+2}=3+\frac18-1=\frac{17}8$. So $y'=\frac{17}{16}$. No quotient rule at all.

## 13.4 $y$ hidden, or a third letter $t$

**Implicit (hidden $y$).** Differentiate every term as it stands. Whenever you differentiate a $y$, write $y'$ after it.

**Example.** $x^3+y^3=6xy$ at $(3,3)$.
1. $3x^2+3y^2y'=6y+6xy'$. (Right side: product rule.)
2. **Put the numbers in now**, before solving: $27+27y'=18+18y'$.
3. $y'=-1$.

**Shortcut with partial derivatives (13.8):** move everything to one side, $F(x,y)=0$. Then $y'=-\dfrac{F_x}{F_y}$.

**Parametric (letter $t$).** $\dfrac{dy}{dx}=\dfrac{dy/dt}{dx/dt}$.

**The trap is the second derivative:**

$$\frac{d^2y}{dx^2}=\frac{\frac d{dt}\left(\frac{dy}{dx}\right)}{dx/dt}\qquad\text{(divide by }dx/dt\text{ again)}$$

**Example.** $x=t-\sin t$, $y=1-\cos t$ at $t=\pi$.
1. $\dfrac{dy}{dx}=\dfrac{\sin t}{1-\cos t}$. **Simplify first:** $\dfrac{2\sin\frac t2\cos\frac t2}{2\sin^2\frac t2}=\cot\frac t2$.
2. Its $t$-derivative: $-\frac12\csc^2\frac t2=-\frac12$ at $\pi$.
3. Divide by $\frac{dx}{dt}=1-\cos\pi=2$. Answer $-\frac14$.

**GATE, CE 2014.** $x=t^3+2t$, $y=-3e^{-2t}$, $z=2\sin5t$. Acceleration is the second derivative of each: at $t=0$ they are $0,-12,0$. Magnitude 12.

## 13.5 Taylor series about any point

**What it is.** A polynomial that copies $f$ near $x=a$:

$$f(x)=f(a)+f'(a)(x-a)+\frac{f''(a)}{2!}(x-a)^2+\frac{f'''(a)}{3!}(x-a)^3+\dots$$

The coefficient of $(x-a)^n$ is $\dfrac{f^{(n)}(a)}{n!}$, where $f^{(n)}$ is the $n$th derivative. Written with $x\to x+h$ (**GATE, CE 2019**): $f(x+h)=f(x)+hf'(x)+\frac{h^2}{2!}f''(x)+\dots$

### The move: $x=a+h$

You already know the series at 0 (4.3). So **bring the question to 0**:

> Put $x=a+h$. Use $e^{a+h}=e^ae^h$, or $\sin(a+h)$ formulas, or $\ln(a+h)=\ln a+\ln(1+\frac ha)$. Then use the known series in $h$.

| Question | After $x=a+h$ | Answer |
|---|---|---|
| **ME 2008:** $e^x$ about 2, coefficient of $(x-2)^4$ | $e^2e^h$ | $\dfrac{e^2}{4!}$ |
| **EC 2008:** $e^x+\sin x$ about $\pi$, coefficient of $(x-\pi)^2$ | $e^\pi e^h-\sin h$ | $\dfrac{e^\pi}2$ ($\sin h$ has no $h^2$) |
| **EC 2009:** $\dfrac{\sin x}{x-\pi}$ about $\pi$ | $-\dfrac{\sin h}h$ | $-1+\dfrac{(x-\pi)^2}{3!}-\dots$ |
| $\ln x$ about 1 | $\ln(1+h)$ | $h-\frac{h^2}2+\dots$ |
| $\dfrac1x$ about 2 | $\dfrac1{2+h}=\dfrac12\cdot\dfrac1{1+h/2}$ | $\frac12-\frac h4+\frac{h^2}8-\dots$ |

### More series, and how to build them

$$\frac1{1-x}=1+x+x^2+x^3+\dots\qquad\sinh x=x+\frac{x^3}6+\frac{x^5}{120}+\dots\qquad\cosh x=1+\frac{x^2}2+\frac{x^4}{24}+\dots$$
$$\tan^{-1}x=x-\frac{x^3}3+\frac{x^5}5-\dots\qquad\sin^{-1}x=x+\frac{x^3}6+\frac{3x^5}{40}+\dots$$

You can build most series from the ones you know:

| Build by | Example |
|---|---|
| **replacing $x$** | $e^{-x^2}=1-x^2+\frac{x^4}2-\dots$ |
| **multiplying** | $x^2e^x=x^2+x^3+\frac{x^4}2+\dots$ |
| **integrating** | $\frac1{1+x^2}=1-x^2+x^4-\dots$, so $\tan^{-1}x=x-\frac{x^3}3+\frac{x^5}5-\dots$ |
| **differentiating** | $\frac1{(1-x)^2}=1+2x+3x^2+\dots$ |

**Example (EC 2014).** $3\sin x+2\cos x=3\left(x-\frac{x^3}6\right)+2\left(1-\frac{x^2}2\right)=2+3x-x^2-\frac{x^3}2$. *Fast:* the four options differ in the signs of $x$ and $x^2$. Find only those two.

**Example (CH 2024).** $(1-x)-e^{-x}$: $e^{-x}$ starts with $1-x$, which cancels. Next: $-\frac{x^2}2$.

### Odd and even: answers without any work

- **Even** function ($f(-x)=f(x)$): only even powers. **Odd** ($f(-x)=-f(x)$): only odd powers.
- **GATE, EC 2008:** which has only odd powers: $\sin x^3$, $\sin x^2$, $\cos x^3$, $\cos x^2$? Only $\sin x^3$ is odd.
- **GATE, EC 2018:** coefficient of $x^2$ in $\int_0^xe^{-t^2/2}dt$. The inside is even, so its integral from 0 is odd. Answer 0.

**Approximation questions.** "$t\ll\tau$" means $\frac t\tau$ is small, so keep only the first term. **GATE, CH 2012:** $e^{-t/\tau}\approx1-\frac t\tau$.

## 13.6 High derivatives

**At $x=0$: don't differentiate. Read the series backwards.**

> $f^{(n)}(0)=n!\times(\text{coefficient of }x^n)$

- $f=\tan^{-1}x$, $f^{(5)}(0)$: the coefficient of $x^5$ is $\frac15$. $5!\times\frac15=24$.
- $f=x^2e^x$, $f^{(10)}(0)$: the coefficient of $x^{10}$ is $\frac1{8!}$. $\frac{10!}{8!}=90$.
- $f=\sin(x^3)$, $f^{(9)}(0)$: $\sin x^3=x^3-\frac{x^9}6$. $-\frac{9!}6=-60480$. And $f^{(8)}(0)=0$: there is no $x^8$.

**At a general $x$: split first, then use a pattern.**

| $f$ | $n$th derivative |
|---|---|
| $e^{ax}$ | $a^ne^{ax}$ |
| $\sin ax$ | $a^n\sin\left(ax+\frac{n\pi}2\right)$ |
| $\dfrac1{x+a}$ | $\dfrac{(-1)^nn!}{(x+a)^{n+1}}$ |

$\dfrac1{x^2-1}$ fits none of these. Split it: $\frac12\left(\frac1{x-1}-\frac1{x+1}\right)$. Now each piece fits. $\sin^2x$ doesn't fit either: write $\frac{1-\cos2x}2$.

**Worked in full.** The 6th derivative of $e^{x^2}$ at 0.
1. Differentiating 6 times would take pages. We need only one number, at 0, so use the series.
2. $e^u=1+u+\frac{u^2}2+\frac{u^3}6+\dots$ with $u=x^2$: the $x^6$ term is $\frac{x^6}6$.
3. $f^{(6)}(0)=6!\times\frac16=120$.
4. The 5th derivative at 0 is 0, because only even powers appear.

**Worked in full.** The 10th derivative of $\sin2x$ at $x=0$: $2^{10}\sin\left(0+\frac{10\pi}2\right)=1024\sin5\pi=0$. *Check:* sine has only odd powers ✓.

**Common wrong solution:** giving the coefficient ($\frac16$) and forgetting $6!$.

## 13.7 A limit that is secretly $f''$

In 8.5 you saw limits that are secretly $f'$. The next one:

> $\displaystyle\lim_{h\to0}\frac{f(a+h)-2f(a)+f(a-h)}{h^2}=f''(a)$

*Why:* $f(a\pm h)=f(a)\pm hf'(a)+\frac{h^2}2f''(a)$. Add the two: the $f'$ parts cancel and $2f(a)+h^2f''(a)$ is left.

- **With step $mh$:** the answer is $m^2f''(a)$.
- **Example.** $\displaystyle\lim_{h\to0}\frac{\ln(3+2h)-2\ln3+\ln(3-2h)}{h^2}$. Here $f=\ln x$, $m=2$: $4f''(3)=4\left(-\frac19\right)=-\frac49$.
- **It also hides in ordinary limits.** $\dfrac{e^x+e^{-x}-2}{x^2}$ is the pattern for $e^x$ at 0, so the answer is $f''(0)=1$.

This pattern is also how computers find second derivatives, so it returns in Numerical Methods.

## 13.8 Partial derivatives

$f(x,y)$ is a height above each point of a map. Stand at a point:
- $f_x=\dfrac{\partial f}{\partial x}$: the slope if you walk **east** ($y$ is frozen).
- $f_y=\dfrac{\partial f}{\partial y}$: the slope if you walk **north** ($x$ is frozen).

**Rule:** treat the frozen letters as numbers, and use the usual rules.

> **The move: put the numbers for the frozen letters in FIRST.** Then only one letter is left.

**GATE, EE 2017.** $f=(x^2+y^2-2z^2)(y^2+z^2)$. Find $f_x$ at $(2,1,3)$.
1. $y=1$, $z=3$ now: the second bracket is $10$. The first is $x^2-17$.
2. $f=10x^2-170$. $f_x=20x=40$.

**GATE, EC 2020.** $f=e^{1-x\cos y}+xze^{-1/(1+y^2)}$, find $f_x$ at $(1,0,e)$. With $y=0$, $z=e$: $f=e^{1-x}+x$. $f_x=-e^{1-x}+1=0$. A frightening question becomes one line.

**GATE, EC 2015.** Where is $\partial_y(x^2+y^2)$ equal to $\partial_x(6y+4x)$? $2y=4$, so the line $y=2$.

**Second derivatives.** $f_{xx}$, $f_{yy}$, and the mixed one $f_{xy}$. For normal functions $f_{xy}=f_{yx}$: **choose the easier order.** For $f=x^2y+\sin(e^y)$, find $f_{xy}$: do $x$ first ($2xy$), and the ugly part disappears. Then $2x$.

**Euler's shortcut.** Replace $x,y$ by $tx,ty$. If the whole function just gets multiplied by $t^n$, it is **homogeneous of degree $n$**, and

$$xf_x+yf_y=nf$$

*Signal:* the question asks for exactly $xf_x+yf_y$. **Example.** $u=\frac{x^3+y^3}{x-y}$: degree $3-1=2$. So the answer is $2u$; at $(2,1)$ it is $2\times9=18$.
If $u$ is inside another function, **undo that function first**. $u=\sin^{-1}\frac{x^2+y^2}{x+y}$ isn't homogeneous, but $\sin u$ is, with degree 1. So $(xu_x+yu_y)\cos u=\sin u$, which gives $\tan u$.

**Chain rule along a path.** If $x$ and $y$ depend on $t$: $\dfrac{df}{dt}=f_x\dfrac{dx}{dt}+f_y\dfrac{dy}{dt}$. *Often faster:* put $x(t),y(t)$ into $f$ and differentiate once.

**Slope in any direction.** Put the partials in a list: $\nabla f=(f_x,f_y)$, the **gradient**.
- Rate of change in a direction = $\nabla f\thinspace \cdot$ (**unit** vector in that direction).
- The **largest** rate is the length $\sqrt{f_x^2+f_y^2}$, in the direction of $\nabla f$.

**GATE, EE 2025.** $V=x^2+x+y^2+1$ at the origin towards $(1,2)$. $\nabla V=(2x+1,2y)=(1,0)$. Unit vector $\frac{(1,2)}{\sqrt5}$. Rate $\frac1{\sqrt5}=0.447$, rounded: **0**. If you forget to divide by $\sqrt5$ you get 1.

**GATE, EE 2023.** $f=x_1^2+2x_2^2+3x_1+3x_2+x_1x_2+1$ at $(1,1)$, largest rate: $\nabla f=(2+3+1,\ 4+3+1)=(6,8)$. $\sqrt{36+64}=10$.

## 13.9 Continuity and differentiability with two variables

The same words as before, but there are now infinitely many directions.

**The chain of truth:**

> partials exist and are continuous ⟹ **differentiable** ⟹ **continuous** and all partials exist

None of these arrows can be reversed. The most common wrong option is "both partials exist, so $f$ is continuous". **False.**

**The move: $x=r\cos\theta$, $y=r\sin\theta$.** Then $x^2+y^2=r^2$, and "$(x,y)\to(0,0)$" is simply $r\to0$. All directions are handled at once.

**The four tests at $(0,0)$, in order** (with $f(0,0)=0$):

| Test | How | Pass if |
|---|---|---|
| 1. Continuous? | write $f$ in $r,\theta$, let $r\to0$ | $\to0$ with no $\theta$ left |
| 2. $f_x$? | $\lim_{h\to0}\frac{f(h,0)}h$ | the limit exists |
| 3. $f_y$? | $\lim_{k\to0}\frac{f(0,k)}k$ | the limit exists |
| 4. Differentiable? | $\dfrac{f-xf_x(0,0)-yf_y(0,0)}r$ | $\to0$ for every $\theta$ |

**Why test 4?** Differentiable means that close to the point the surface looks like a flat plane. The top is the gap between the surface and the plane. It must vanish faster than the distance $r$.

**The four examples that cover almost every question** ($f(0,0)=0$, and all have $f_x=f_y=0$ at the origin because $f=0$ on both axes):

| $f$ | In polar form | Continuous? | $\frac fr$ | Differentiable? |
|---|---|---|---|---|
| $\dfrac{xy}{x^2+y^2}$ | $\cos\theta\sin\theta$ | **no** | | no |
| $\dfrac{xy}{\sqrt{x^2+y^2}}$ | $r\cos\theta\sin\theta$ | yes | $\cos\theta\sin\theta$ | **no** |
| $\dfrac{x^2y}{x^2+y^2}$ | $r\cos^2\theta\sin\theta$ | yes | $\cos^2\theta\sin\theta$ | **no** |
| $\dfrac{x^2y^2}{x^2+y^2}$ | $r^2\cos^2\theta\sin^2\theta$ | yes | $\to0$ | **yes** |

> **Shortcut: count the power of $r$** (when every term on top has the same degree, and the bottom is a power of $x^2+y^2$). Power 0: not continuous. Power 1: continuous, but not differentiable unless $f$ is simply $ax+by$. Power above 1: differentiable.

**When the shortcut fails:** if the bottom isn't a power of $x^2+y^2$ (like $x^4+y^2$), use the curve trick in 5.5.

**Example.** $\sqrt{|xy|}=r\sqrt{|\cos\theta\sin\theta|}$. Power 1: continuous, both partials 0, not differentiable.

**The four tests, worked in full** for $f=\dfrac{x^3}{x^2+y^2}$, $f(0,0)=0$.
1. *Continuous?* $f=\frac{r^3\cos^3\theta}{r^2}=r\cos^3\theta$. Its size is at most $r\to0$ ✓.
2. *$f_x(0,0)$:* $\frac{f(h,0)-0}h=\frac{h^3/h^2}h=1$. It exists, and it is 1.
3. *$f_y(0,0)$:* $f(0,k)=0$, so it is 0.
4. *Differentiable?* The flat plane would be $1\cdot x+0\cdot y=r\cos\theta$. The gap divided by $r$ is $\frac{r\cos^3\theta-r\cos\theta}r=\cos^3\theta-\cos\theta=-\cos\theta\sin^2\theta$. This depends on $\theta$ and doesn't go to 0. **Not differentiable.**
5. *Lesson:* continuous ✓, both partials exist ✓, and still not differentiable. Here $f_x\ne0$, so you must subtract it in test 4.

## 13.10 Tangents and asymptotes

- **Tangent** at $x=a$: $y-f(a)=f'(a)(x-a)$. **Normal:** slope $-\frac1{f'(a)}$. **GATE, CE 2014:** $y=5x^2+3$ at $(0,3)$ has slope $10x=0$, so the tangent is parallel to the $x$-axis.
- **Vertical asymptote:** where the bottom is 0 and the top isn't. **Horizontal:** $y=\lim_{x\to\pm\infty}f$.
- **Slant:** when the top is one degree higher, **divide**. $\frac{2x^2+3x+1}{x-1}=2x+5+\frac6{x-1}$, so $y=2x+5$. The leftover tells you which side the curve is on.

**Worked: tangent and normal.** $y=x^3-2x$ at $x=2$.
1. The point: $y=8-4=4$, so $(2,4)$.
2. The slope: $3x^2-2=10$.
3. Tangent: $y-4=10(x-2)$, so $y=10x-16$. *Check:* at $x=2$ it gives 4 ✓.
4. Normal: slope $-\frac1{10}$, $y-4=-\frac1{10}(x-2)$.

**Worked: all asymptotes** of $\dfrac{x^2+1}{x-1}$.
1. *Vertical:* the bottom is 0 at 1 and the top is $2\ne0$, so $x=1$.
2. *Horizontal:* the top has the higher degree, so none.
3. *Slant:* divide: $x+1+\frac2{x-1}$. The last part dies at infinity, so $y=x+1$.
**Common wrong solution:** calling every zero of the bottom an asymptote. $\frac{x^2-1}{x-1}$ has only a hole at 1.

## 13.11 Mistakes in this chapter

1. Power rule on $x^x$.
2. $\sin^{-1}x$ read as $\frac1{\sin x}$.
3. Forgetting $y'$ when differentiating $y^2$.
4. $\frac{d^2y}{dx^2}$ with $t$: not dividing by $\frac{dx}{dt}$ the second time.
5. Taylor coefficient without $\frac1{n!}$; or $f^{(n)}(0)$ without $n!$.
6. Expanding in powers of $x$ when the question says "about $x=a$".
7. Directional rate without the **unit** vector.
8. "Partials exist, so it is continuous."

## 13.12 Check your answer

| You found | Quick check with the calculator |
|---|---|
| a derivative at a point | $\dfrac{f(a+0.001)-f(a-0.001)}{0.002}$. For 13.2's example at $x=\frac12$ this gives 1.600 ✓ |
| a Taylor series about $a$ | put $h=0.1$ in both. $\ln1.1=0.0953$, and $h-\frac{h^2}2=0.095$ ✓ |
| $y'$ from a hidden $y$ | the point must satisfy the original equation; then test the sign on a sketch |
| $\frac{\partial f}{\partial x}$ | the first row, with $y$ and $z$ fixed at their numbers |
| a directional rate | its size can't be more than $\lvert\nabla f\rvert$ |
| "differentiable at $(0,0)$" | it must also be continuous, with both partials |

**Now practise:** Part A of `GATE_Practice_Extra_Tools_and_Mixed_Tests.md` (25 questions). Then take the two mixed tests, one week apart.
