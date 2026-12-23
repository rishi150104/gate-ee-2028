# Limits: full revision (Engineering Maths, Lectures 3 and 4)

Everything we covered on 23 December 2026, in one file: every concept from zero, with worked examples, practice and full solutions.
For a quick look before a test, use `Limits_Revision.md` (the short sheet). To choose a method fast, use `../../Strategy/Subjects/Engineering_Maths/GATE_Limits_Complete_Guide.md`.

**Short forms:** LHL = left-hand limit, RHL = right-hand limit, DNE = does not exist, □ = "any expression that goes to 0", [x] = greatest integer, {x} = fractional part.

| Part | What it teaches |
|---|---|
| 1 | What a limit is, and when it exists |
| 2 | Changing 0/0 questions: factoring, roots, \|x\| and [x] |
| 3 | Standard limits and series |
| 4 | L'Hospital's rule, 0·∞ and ∞ − ∞ |
| 5 | Power forms: 1^∞, 0⁰, ∞⁰ |
| 6 | Unknown constants, two variables, integrals inside limits |
| 7 | Complex z, final value theorem, sequences, long sums |
| One page | Which method for which question |
| Full solutions | Every practice question, step by step |

**How to use it:** read one part, close the file, do its practice on paper, then open the solutions. Mark the ones you got wrong and redo them two days later.

---

# Part 1. What a limit is, and when it exists

## 1.1 Function
A function is a rule: one input x gives one output f(x).

**Example:** f(x) = x² + 1
- f(2) = 4 + 1 = 5
- f(−2) = 4 + 1 = 5

**Domain** means the inputs that are allowed. Two things are banned in real numbers:
- **Dividing by 0:** 1/(x − 3) doesn't allow x = 3.
- **Even root of a negative:** √(x − 1) needs x ≥ 1.

## 1.2 Why we need limits
Take f(x) = (x² − 4)/(x − 2). At x = 2 it gives 0/0, so f(2) doesn't exist.

**Why has 0/0 no value?** Division is multiplication backwards: 6/2 = 3 because 3 × 2 = 6.
- 5/0 = ? needs "? × 0 = 5". No number works.
- 0/0 = ? needs "? × 0 = 0". **Every** number works, so there is no single answer.

So we ask a different question: what happens **near** 2?

| x | 1.9 | 1.99 | 1.999 | 2 | 2.001 | 2.01 | 2.1 |
|---|---|---|---|---|---|---|---|
| f(x) | 3.9 | 3.99 | 3.999 | ✗ | 4.001 | 4.01 | 4.1 |

Both sides head to 4. The graph is the straight line y = x + 2 with one tiny hole at x = 2. The limit tells us the height of that hole.

## 1.3 What a limit is

### 1.3.1 The idea in everyday words
You are walking to a shop. After each minute you are 100 m away, then 10 m, then 1 m, then 10 cm. Anyone watching can say, "you are heading to the shop."

Now suppose the shop is **closed**. You can't go in, but the sentence is still true.

- **Where you are heading** = the limit
- **What happens when you arrive** = the value f(a)

These are two separate questions, and most limit mistakes come from mixing them up.

### 1.3.2 Reading the symbols

**lim(x→a) f(x) = l**

| Symbol | Meaning |
|---|---|
| x → a | x moves closer and closer to a, but **x is never equal to a** |
| f(x) | the output we are watching |
| l | the one number the output gets close to |

"Closer" means as close as you like: not just within 0.1, but within 0.001, within 0.000001, and so on.

### 1.3.3 Seeing it with numbers
Take f(x) = (x² − 4)/(x − 2), near x = 2.

One value by hand, x = 2.1:
- Top: 2.1² − 4 = 4.41 − 4 = 0.41
- Bottom: 2.1 − 2 = 0.1
- Answer: 0.41/0.1 = **4.1**

One value closer, x = 2.01:
- Top: 4.0401 − 4 = 0.0401
- Bottom: 0.01
- Answer: **4.01**

The top and the bottom are **both** becoming tiny, but their **ratio** stays near 4. That is the heart of a 0/0 question: how do two tiny numbers compare?

### 1.3.4 Why the value at the point doesn't matter
Here are three functions that are the same everywhere except at x = 2:

| Function | Just before 2 | At 2 | Just after 2 | Limit |
|---|---|---|---|---|
| A: x + 2 | 3.999 | 4 | 4.001 | 4 |
| B: (x² − 4)/(x − 2) | 3.999 | nothing | 4.001 | 4 |
| C: x + 2, but we set f(2) = 10 | 3.999 | 10 | 4.001 | 4 |

The limit only looks at the "before" and "after" columns. These are the same in all three, so all three limits are 4.

**As graphs:** A is a complete line. B is the same line with a hole at height 4. C has the same hole, plus a single dot at height 10.

There is also a fourth case: **the value exists but the limit doesn't.** Let f(x) = 1 for x < 0 and f(x) = 5 for x ≥ 0. Then f(0) = 5, but the left heads to 1 and the right heads to 5, so there is no limit.

### 1.3.5 Why cancelling is allowed
(x² − 4)/(x − 2) = (x − 2)(x + 2)/(x − 2) = x + 2

You can cancel a factor only when it isn't zero. Is x − 2 zero?

- **At** x = 2, yes. Cancelling would be illegal.
- **Near** x = 2, no. It could be 0.001, but that isn't 0.

A limit only uses x *near* 2, so cancelling is legal.

**So why can we put x = 2 afterwards?** We've swapped to a new function, x + 2. It matches the old one everywhere near 2, so it has the same limit. It also has no hole, so its limit equals its value: 2 + 2 = 4.

**What the cancelling did:** (x − 2) was the piece making both top and bottom zero. We removed the troublemaker.

### 1.3.6 Another example, start to finish
**lim(x→3) (x² − 5x + 6)/(x − 3)**

1. **Substitute.** Top: 9 − 15 + 6 = 0. Bottom: 0. This is 0/0, so rewrite.
2. **Factor the top.** Find two numbers that multiply to 6 and add to −5: they are −2 and −3. So the top is (x − 2)(x − 3).
3. **Cancel** (x − 3). This leaves x − 2.
4. **Substitute:** 3 − 2 = **1**.
5. **Check with a number.** At x = 3.01, the top is 9.0601 − 15.05 + 6 = 0.0101 and the bottom is 0.01. The ratio is 1.01, close to 1. ✓

## 1.4 When you can substitute directly
A function is **continuous** at a point if its graph has no break there: no hole, jump or blow-up. At such points, **limit = f(a)**.

This works for polynomials, sin x, cos x and eˣ everywhere, and ln x for x > 0.

- lim(x→3) (x² + 2x) = 9 + 6 = **15**
- lim(x→0) (cos x + eˣ) = 1 + 1 = **2**
- lim(x→1) (x + 5)/(x + 2) = 6/3 = **2** (fine, because the bottom isn't 0)

## 1.5 Left limit, right limit and the h-method
- **LHL:** come from smaller values. Put x = a − h.
- **RHL:** come from bigger values. Put x = a + h.

Here h is tiny and **positive**, and h → 0. **The limit exists only when LHL = RHL.**

**Example 1: a function in two pieces**

f(x) = x + 1 for x < 2, and f(x) = 5 − x for x ≥ 2. Find the limit at 2.

- LHL: 2 − h is less than 2, so use x + 1: (2 − h) + 1 = 3 − h → **3**
- RHL: 2 + h is more than 2, so use 5 − x: 5 − (2 + h) = 3 − h → **3**
- They are equal, so the limit is **3**.

**Example 2: finding a constant**

f(x) = kx for x < 1, and f(x) = x + 4 for x ≥ 1. Which k makes the limit exist at 1?

- LHL = k(1 − h) → k
- RHL = (1 + h) + 4 → 5
- They must be equal, so **k = 5**.

**Example 3: modulus**

|x| means x if x ≥ 0, and −x if x < 0. For example, |−3| = −(−3) = 3. Find the limit of |x|/x at 0.

- LHL: |−h|/(−h) = h/(−h) = **−1**
- RHL: |h|/h = **1**
- They differ, so **DNE**.

**When to check both sides:** the function is in pieces, has |x| or [x], or has a bottom going to 0.

## 1.6 Infinity
∞ isn't a number. It means "grows beyond any number you choose". So write x → ∞, never x = ∞.

**Dividing by something tiny gives something huge:** 1/0.1 = 10, 1/0.01 = 100, 1/0.001 = 1000.

**Dividing by something huge gives something tiny:** 1/1000 = 0.001. So **1/x → 0 as x → ∞**.

**At x = 0:**
- **1/x:** left is 1/(−h) → −∞, right is 1/h → +∞. They differ, so **DNE**.
- **1/x²:** left is 1/(−h)² = 1/h² → +∞, and right is also +∞. The limit is **∞**.

**Example with x → ∞:** lim (3x² + 2x)/(x² + 5)

Substituting gives ∞/∞. **Rewrite: divide top and bottom by the highest power, x².**

(3 + 2/x)/(1 + 5/x²) → (3 + 0)/(1 + 0) = **3**

## 1.7 The seven indeterminate forms
"Indeterminate" means the form alone doesn't fix the answer. The proof is that the same form can give different answers:

| Form | One example | Another example |
|---|---|---|
| 0/0 (x→0) | 5x/x → 5 | x²/x → 0 |
| ∞/∞ (x→∞) | 3x/x → 3 | x²/x → ∞ |
| 0·∞ (x→0⁺) | x · (1/x) → 1 | x · (5/x) → 5 |
| ∞−∞ (x→∞) | (x + 5) − x → 5 | x² − x → ∞ |
| 1^∞ (x→∞) | (1 + 1/x)ˣ → e ≈ 2.718 | (1 + 2/x)ˣ → e² |
| 0⁰ (x→0⁺) | xˣ → 1 | (e^(−1/x))ˣ → 1/e |
| ∞⁰ (x→∞) | x^(1/x) → 1 | (eˣ)^(1/x) → e |

The last three rows are solved in Part 5.

**Why isn't 1^∞ just 1?** The base isn't exactly 1, only close to it. There is a tug of war: the base pulls towards 1, while the huge power pushes away from it.

- 1.001^1000 ≈ 2.717
- 1.01^1000 ≈ 21,000

**Not indeterminate, because both parts pull the same way:**
- 0/∞ = 0: a tiny number divided by a huge one is even tinier.
- 0^∞ = 0: 0.1 × 0.1 × 0.1... shrinks.
- ∞ + ∞ = ∞ and ∞ · ∞ = ∞.

## 1.8 A limit that fails by swinging: sin(1/x) at 0

### 1.8.1 First, what sin does
As the angle grows, sin goes up and down like a wave, always between −1 and 1. Angles are in radians, with π ≈ 3.14.

| Angle | 0 | π/2 | π | 3π/2 | 2π | 5π/2 |
|---|---|---|---|---|---|---|
| sin | 0 | **1** | 0 | **−1** | 0 | **1** |

One full wave takes 2π ≈ 6.28. After that it repeats forever.

### 1.8.2 What the inside, 1/x, does
In sin(1/x), the angle is 1/x, not x.

| x | 1 | 0.1 | 0.01 | 0.001 |
|---|---|---|---|---|
| Angle 1/x | 1 | 10 | 100 | 1000 |
| Full waves completed (angle ÷ 6.28) | 0.16 | 1.6 | 16 | 159 |

Going from x = 0.01 to 0.001 is a tiny step, but the wave goes up and down about 143 times in it. There are **infinitely many** waves before you reach 0.

### 1.8.3 Finding exactly where it hits 1 and −1
sin is 1 at angles π/2, 5π/2, 9π/2... and −1 at 3π/2, 7π/2, 11π/2...

Set 1/x equal to each angle, then flip it. For example, 1/x = π/2 gives x = 2/π ≈ 0.637.

| x | 0.637 | 0.212 | 0.127 | 0.091 | 0.071 |
|---|---|---|---|---|---|
| 1/x | π/2 | 3π/2 | 5π/2 | 7π/2 | 9π/2 |
| sin(1/x) | **1** | **−1** | **1** | **−1** | **1** |

x is getting closer to 0, but the output keeps jumping between 1 and −1.

### 1.8.4 Why this means there is no limit
Suppose someone claims, "the limit is 0." Then very near x = 0, **every** output should be close to 0. But however near you go, there is always a point where the output is 1, so the claim fails.

Suppose they say, "the limit is 1." There is always a nearby point where the output is −1, so that fails too. The same happens for any number they pick, so the limit is **DNE**.

**The general test (two paths):** if two different ways of approaching a give two different answers, the limit doesn't exist.
- Path 1, using only the points where sin(1/x) = 1: the answer is 1.
- Path 2, using only the points where sin(1/x) = −1: the answer is −1.
- 1 ≠ −1, so DNE.

### 1.8.5 How it differs from other failures

| Function at 0 | What happens | LHL | RHL |
|---|---|---|---|
| \|x\|/x | jumps | −1 | 1 |
| 1/x | blows up in opposite directions | −∞ | +∞ |
| sin(1/x) | never settles | DNE | DNE |

In the first two, each side has a clear direction. In sin(1/x), **even one side alone** has no answer.

### 1.8.6 Look-alikes that exams mix up

| Limit | Answer | Why |
|---|---|---|
| sin(1/x), x → 0 | DNE | the angle → ∞, so it swings |
| sin(1/x), x → ∞ | 0 | the angle 1/x → 0, and sin 0 = 0 |
| sin x, x → ∞ | DNE | the angle → ∞, so it swings |
| x·sin(1/x), x → 0 | 0 | still swings, but the wave's height shrinks to 0 |
| (sin x)/x, x → ∞ | 0 | a number between −1 and 1, divided by something huge |

**How to decide:**
1. **Look at the angle.** Does it settle, or go to ∞?
2. **If it goes to ∞,** sin swings. Look at what multiplies it.
3. **If the multiplier → 0,** the answer is 0. If there is no multiplier, it's DNE.

## 1.9 Sandwich theorem
**Idea:** if you are stuck between two friends and both walk to the same door, you reach that door too.

**Rule:** if g(x) ≤ f(x) ≤ k(x) near a, and both g and k → L, then f → L.

**Example:** lim(x→0) x·sin(1/x)

1. sin(1/x) is always between −1 and 1.
2. So x·sin(1/x) is always between −|x| and |x|.
3. Both −|x| and |x| → 0.
4. So the limit is **0**.

**Shortcut: (going to 0) × (stays bounded) = 0.** "Bounded" means it stays within fixed limits.

## 1.10 Limit laws
If **both** limits exist as ordinary numbers, you can split them:

- lim(f ± g) = lim f ± lim g
- lim(f · g) = lim f · lim g
- lim(f/g) = lim f / lim g, only if lim g ≠ 0

**Trap:** don't split (x + 5) − x as x → ∞. It becomes ∞ − ∞, but the answer is 5. Simplify first.

## 1.11 ε–δ: the exact meaning of "close"
- **ε (epsilon):** how close you want the **output** to be to l.
- **δ (delta):** how close the **input** must be to a to achieve that.

**Example (Lecture 3):** lim(x→5) √(x − 1) = 2. Find δ for ε = 1.

1. The output must be within 1 of 2: 1 < √(x − 1) < 3
2. Square: 1 < x − 1 < 9
3. Add 1: 2 < x < 10
4. Distance from 5 to each end: 5 − 2 = **3**, and 10 − 5 = **5**
5. Take the **smaller**: **δ = 3**. With 5, the left side would go outside the allowed range.

## 1.12 What to do with any limit question
1. **Substitute.** If you get a normal number and there is no break there, you're done.
2. **Non-zero number over 0?** Check the sign on each side: the answer is ∞, −∞ or DNE.
3. **Indeterminate form?** Rewrite (factor, cancel, divide by the highest power), then substitute.
4. **Pieces, |x| or [x]?** Find LHL and RHL.
5. **Zero × something bounded?** The answer is 0.

## Practice 1
1. lim(x→3) (x² − 9)/(x − 3)
2. lim(x→4) |x − 4|/(x − 4)
3. lim(x→∞) (5x² − x)/(2x² + 7)
4. f(x) = x² for x < 2, and f(x) = kx for x ≥ 2. Which k makes the limit exist at 2?
5. lim(x→0) x²·cos(1/x)
6. Which are indeterminate: 0/7, ∞−∞, 0^∞, 1^∞?

---

# Part 2. Changing 0/0 questions

**The main idea:** 0/0 means something is making the top and the bottom zero together. Find that piece, bring it into the open, and cancel it.

## 2.1 Factoring

**You need to know (factor theorem):** if putting x = a makes a polynomial 0, then (x − a) is a factor of it. So in a polynomial 0/0 at x = a, you **already know** what will cancel: (x − a).

**Useful identities:**
- a² − b² = (a − b)(a + b)
- a³ − b³ = (a − b)(a² + ab + b²)

**Example 1: lim(x→2) (x³ − 8)/(x² − 4)**

1. **Substitute:** (8 − 8)/(4 − 4) = 0/0. So (x − 2) is hiding in both.
2. **Top:** x³ − 2³ = (x − 2)(x² + 2x + 4)
3. **Bottom:** x² − 2² = (x − 2)(x + 2)
4. **Cancel:** (x² + 2x + 4)/(x + 2)
5. **Substitute:** (4 + 4 + 4)/4 = **3**

**Example 2 (Lecture 3): lim(x→1) (x³ − x²·ln x + ln x − 1)/(x² − 1)**

**You need to know:** ln 1 = 0, because e⁰ = 1.

1. **Substitute:** (1 − 0 + 0 − 1)/(1 − 1) = 0/0.
2. **Look for terms that belong together.** Two terms have ln x and two don't, so group them:
   (x³ − 1) − (x²·ln x − ln x)
3. **Take ln x out** of the second group:
   (x³ − 1) − ln x·(x² − 1)
4. **Notice** that x² − 1 is exactly the bottom. Split into two fractions:
   (x³ − 1)/(x² − 1) − ln x
5. **Factor the first:** (x − 1)(x² + x + 1)/[(x − 1)(x + 1)] = (x² + x + 1)/(x + 1)
6. **Substitute:** 3/2 − 0 = **3/2**

The question looked frightening, but grouping turned it into an easy one.

## 2.2 Rationalising, for square roots

**The problem:** in (√(x + 4) − 2)/x at 0, you get 0/0, but there is nothing to factor. The x is locked inside the root.

**The tool:** (A − B)(A + B) = A² − B². Squaring a root removes it. The partner (A + B) is called the **conjugate**: same terms, opposite middle sign.

**Why it's allowed:** we multiply top *and* bottom by the same thing. That is multiplying by 1, so the value doesn't change.

**Example 3: lim(x→0) (√(x + 4) − 2)/x**

1. **Substitute:** (2 − 2)/0 = 0/0.
2. **Conjugate** of √(x + 4) − 2 is √(x + 4) + 2. Multiply top and bottom by it.
3. **Top:** (x + 4) − 4 = **x**. The x is now free.
4. **Bottom:** x·(√(x + 4) + 2). Leave it as it is; don't expand.
5. **Cancel x:** 1/(√(x + 4) + 2)
6. **Substitute:** 1/(2 + 2) = **1/4**

**Example 4, with two roots: lim(x→0) (√(1 + x) − √(1 − x))/x**

1. **Substitute:** (1 − 1)/0 = 0/0.
2. **Multiply** top and bottom by √(1 + x) + √(1 − x).
3. **Top:** (1 + x) − (1 − x) = 2x. Watch the sign: minus times minus x is **plus** x.
4. **Cancel x:** 2/(√(1 + x) + √(1 − x))
5. **Substitute:** 2/(1 + 1) = **1**

## 2.3 Rationalising ∞ − ∞

**Example 5: lim(x→∞) (√(x² + 6x + 1) − x)**

**The tempting mistake:** "for huge x, √(x² + 6x + 1) is about √(x²) = x, so the answer is x − x = 0." The numbers say otherwise:

| x | 100 | 1000 |
|---|---|---|
| √(x² + 6x + 1) − x | 2.961 | 2.996 |

It is heading to 3. The approximation threw away a small part, and after subtracting, that small part was the whole answer.

**The correct way:**

1. **There is no bottom, so write it over 1.** Then multiply top and bottom by √(x² + 6x + 1) + x.
2. **Top:** (x² + 6x + 1) − x² = 6x + 1. The x² terms cancelled.
3. **Now we have** (6x + 1)/(√(x² + 6x + 1) + x), which is ∞/∞.
4. **Divide top and bottom by x.** Inside a root, dividing by x means dividing by x², because x = √(x²) when x > 0:
   (6 + 1/x)/(√(1 + 6/x + 1/x²) + 1)
5. **Everything over x goes to 0:** 6/(√1 + 1) = 6/2 = **3**

**Shortcut:** lim(x→∞) (√(x² + bx + c) − x) = **b/2**. Here b = 6, so the answer is 3. The c never matters.

## 2.4 Which tool to pick

| What you see | What to do |
|---|---|
| Polynomial over polynomial, 0/0 | factor out (x − a) |
| Four or more mixed terms | group them, and look for the bottom hiding in the top |
| A root minus something | multiply by the conjugate |
| Root minus x, as x → ∞ | conjugate, then divide by x |

## Practice 2A
1. lim(x→1) (x² + 4x − 5)/(x − 1)
2. lim(x→3) (x³ − 27)/(x² − 9)
3. lim(x→0) (√(x + 9) − 3)/x
4. lim(x→∞) (√(x² + 10x) − x)
5. lim(x→0) x²·sin(1/x): does it exist? Say why.

---

# Part 2 (continued). |x|, [x] and {x}

These functions **change their formula** at certain points. So the main move is always the same: **find LHL and RHL separately, and remove the symbol on each side first.**

## 2.5 Modulus |x|

**The idea:** |x| is the distance of x from 0. Distance is never negative, so |5| = 5 and |−5| = 5.

**As a formula:**
- if x ≥ 0, |x| = x
- if x < 0, |x| = **−x**

**Doesn't −x look negative?** Not when x itself is negative. For x = −5, −x = −(−5) = +5. The minus sign is there to *remove* the negative.

**For anything inside:** check the sign of the *inside*.
- Inside is positive → drop the bars.
- Inside is negative → drop the bars and put a minus in front.

For example, |x − 3| is x − 3 when x > 3, and −(x − 3) = 3 − x when x < 3.

**Example 1: lim(x→3) |x² − 9|/(x − 3)**

1. **Substitute:** 0/0.
2. **Factor the inside:** |x² − 9| = |x − 3|·|x + 3|.
3. **Which part changes sign at 3?** Only x − 3. Near 3, x + 3 is about 6, so its bars simply drop.
4. **RHL (x > 3):** (x − 3)(x + 3)/(x − 3) = x + 3 → **6**
5. **LHL (x < 3):** −(x − 3)(x + 3)/(x − 3) = −(x + 3) → **−6**
6. 6 ≠ −6, so **DNE**.

**Example 2: lim(x→0) (|2x − 1| − |2x + 1|)/x**

1. **Substitute:** (1 − 1)/0 = 0/0.
2. **Check each inside near x = 0:**
   - 2x − 1 is about −1, negative. So |2x − 1| = 1 − 2x.
   - 2x + 1 is about 1, positive. So |2x + 1| = 2x + 1.
3. **Top:** (1 − 2x) − (2x + 1) = −4x
4. **Divide by x:** **−4**

**The lesson:** modulus doesn't always mean DNE. Trouble comes only when the *inside becomes 0* at your point. Here neither inside was 0 at x = 0, so both sides agreed.

## 2.6 The hidden modulus: √(x²) = |x|

Many people write √(x²) = x. Test it with x = −3: √9 = 3, not −3. So **√(x²) = |x|**.

**Example 3: lim(x→−∞) √(x² + 1)/x**

1. **Take x² out of the root:** √(x² + 1) = √(x²)·√(1 + 1/x²) = |x|·√(1 + 1/x²)
2. **x is negative**, so |x| = −x.
3. **Now:** −x·√(1 + 1/x²)/x = −√(1 + 1/x²)
4. **1/x² → 0**, so the limit is **−1**.

**Check:** at x = −100, √10001/(−100) ≈ −1.00005 ✓. As x → +∞, the answer would be +1.

## 2.7 Greatest integer function [x]

**The idea:** [x] is the biggest integer that is **not more than x**. On a number line, stand at x and step **left** to the nearest integer. If you are already on an integer, stay there.

| x | 2.9 | 3 | 3.1 | 0.4 | −0.4 | −2.3 |
|---|---|---|---|---|---|---|
| [x] | 2 | 3 | 3 | 0 | **−1** | **−3** |

**The trap is negatives.** [−2.3] isn't −2, because −2 is *more* than −2.3. Going left gives −3.

**The graph is a staircase:** flat between integers, with a jump of 1 at every integer.

**Example 4: lim(x→3) [x]**
- **LHL:** x is like 2.999, so [x] = **2**
- **RHL:** x is like 3.001, so [x] = **3**
- They differ, so **DNE**.

**Rule at any integer I:** LHL = I − 1 and RHL = I, so the limit of [x] never exists there.

**At a non-integer there is no problem:** near 2.5, both 2.499 and 2.501 give 2, so the limit is **2**.

## 2.8 [something]: ask from which side it arrives

For [g(x)], do two things:
1. Find what g(x) tends to.
2. If that is an **integer**, ask: is g(x) slightly **below** or slightly **above** it?

Slightly below I gives I − 1. Slightly above I gives I.

**Example 5: three limits at x = 0**

| Limit | Inside near 0 | Left | Right | Limit |
|---|---|---|---|---|
| [x²] | tiny positive, like 0.0001 | 0 | 0 | **0** |
| [−x²] | tiny negative, like −0.0001 | −1 | −1 | **−1** |
| [cos x] | just below 1, like 0.9999 | 0 | 0 | **0** |

All three limits exist, because the inside arrives from the **same side** both times.

**Look at [cos x] again.** At exactly x = 0, [cos 0] = [1] = 1. But the limit is 0. So never put the limit inside the bracket first: **the limit of [g] isn't always [the limit of g].**

**Example 6 (from your lectures): lim(x→0) [sin(|x|/x)]**

Work from the inside outwards:

| Step | Left (x < 0) | Right (x > 0) |
|---|---|---|
| \|x\|/x | −1 | 1 |
| sin of it (1 is in radians) | −0.84 | 0.84 |
| [ ] of it | **−1** | **0** |

−1 ≠ 0, so **DNE**.

**Example 7 (from your lectures): lim(x→1) [sin⁻¹x]**

**You need to know:** sin⁻¹x asks "which angle has sine x?" Sine never goes above 1, so the domain is −1 ≤ x ≤ 1.

- **LHL:** sin⁻¹x comes up to π/2 ≈ 1.57 from below, so [ ] = 1.
- **RHL:** needs x > 1, which is outside the domain. There is no RHL.

Your teacher's verdict is **DNE**, because one side is missing. Be aware that many textbooks use only the side that exists at the end of a domain, and would say 1. In an exam, look for x → 1⁻ in the question: then the answer is clearly 1.

## 2.9 Fractional part {x}

**The idea:** {x} is what is left after removing [x]: **{x} = x − [x]**. It always satisfies 0 ≤ {x} < 1.

- {3.7} = 3.7 − 3 = 0.7
- {5} = 5 − 5 = 0
- {−2.3} = −2.3 − (−3) = **0.7**, not 0.3

**Example 8: lim(x→3) {x}**
- **LHL:** 2.999 − 2 = 0.999 → **1**
- **RHL:** 3.001 − 3 = 0.001 → **0**
- **DNE**. This happens at every integer.

## 2.10 [x] with the sandwich theorem

When the inside goes to ∞, checking just below or above an integer is no use. Use this fact instead:

**t − 1 < [t] ≤ t**

For example, with t = 7.6: 6.6 < 7 ≤ 7.6 ✓

**Example 9: lim(x→0) x·[1/x]**

1. **Put t = 1/x:** 1/x − 1 < [1/x] ≤ 1/x
2. **Right side, x > 0.** Multiply by x: 1 − x < x[1/x] ≤ 1. Both ends → 1, so **RHL = 1**.
3. **Left side, x < 0.** Multiplying by a negative **flips** the signs: 1 ≤ x[1/x] < 1 − x. Both ends → 1, so **LHL = 1**.
4. The limit is **1**.

## 2.11 What to do when you see these

| You see | First question | Then |
|---|---|---|
| \|g(x)\| | Is g zero at the point? | Yes: do both sides. No: use its sign and drop the bars |
| √(g²) | – | Write \|g\| |
| [g(x)] | Does g tend to an integer? | Yes: check below or above, on both sides. No: just take [ ] |
| {g(x)} | – | Write g − [g] |
| [g(x)] with g → ∞ | – | Sandwich: g − 1 < [g] ≤ g |

## Practice 2B
1. lim(x→2) |x² − 4|/(x − 2)
2. lim(x→0) (|x − 3| − 3)/x
3. lim(x→−∞) √(4x² + 1)/x
4. lim(x→0) [1 − x²]
5. lim(x→2) ([x] + [−x]). Do both sides carefully; the answer may surprise you.

---

# Part 3. Standard limits, and how to use them

**Why we need them:** in (sin x)/x at 0 you get 0/0, but there is nothing to factor and no root. So we work out a few basic results once, then **reshape every question until one of them appears**.

## 3.1 First, radians
A radian measures an angle by the **arc length** it cuts on a circle of radius 1. An angle of x radians cuts an arc of length x.

- Full circle = 2π radians = 360°
- 1° = π/180 radians

All the results below need radians. We'll see what goes wrong with degrees in Example 3.

## 3.2 The main one: (sin x)/x → 1 as x → 0

**The numbers:**

| x | 0.5 | 0.1 | 0.01 |
|---|---|---|---|
| sin x | 0.4794 | 0.09983 | 0.0099998 |
| (sin x)/x | 0.9589 | 0.9983 | 0.99998 |

**The picture:** on a circle of radius 1, sin x is the *straight* height, and x is the *curved* arc. For a tiny angle, the curve is almost straight, so the two lengths are almost equal and their ratio is almost 1.

**The proof, using the sandwich theorem.** For a small positive angle x, compare three areas, each sitting inside the next:

| Shape | Area |
|---|---|
| Small triangle inside the circle | ½ sin x |
| Slice of the circle | ½ x |
| Big triangle outside | ½ tan x |

1. So sin x < x < tan x.
2. Divide by sin x: 1 < x/sin x < 1/cos x
3. Flip everything, which reverses the signs: cos x < (sin x)/x < 1
4. As x → 0, cos x → 1. Both ends → 1, so **(sin x)/x → 1**.
5. For negative x, sin(−x)/(−x) = (sin x)/x, so the left side is the same.

## 3.3 The most important skill: matching the box

The result is really: **sin(□)/□ → 1, whenever □ → 0.**

Two conditions must hold:
1. The □ inside sin and the □ below must be **exactly the same**.
2. That □ must go to **0**.

If the bottom doesn't match, **make it match, then repair the damage**.

**Example 1: lim(x→0) sin 5x/x**

1. The inside is 5x, but the bottom is only x. They don't match.
2. Multiply top and bottom by 5: 5·(sin 5x)/(5x)
3. Now the box is 5x, and it → 0. So: 5 × 1 = **5**

**Example 2: lim(x→0) sin 3x/sin 7x**

1. Give each sin its own box: [(sin 3x)/(3x) × 3x] / [(sin 7x)/(7x) × 7x]
2. Both brackets → 1. What is left is 3x/7x.
3. **3/7**

**Example 3 (from your lectures): lim(x→0) sin(x°)/x**

1. Change to radians: x° = πx/180.
2. sin(πx/180)/x: the box is πx/180, so multiply and divide by π/180.
3. **π/180**, not 1.

**Trap: as x → ∞, (sin x)/x → 0, not 1.** The box isn't going to 0, so the rule doesn't apply. It's a bounded number divided by a huge one.

## 3.4 Its relatives

**(tan x)/x → 1.** Because tan x = sin x/cos x, we get (sin x)/x × 1/cos x → 1 × 1 = 1.

**(sin⁻¹x)/x → 1.** Let sin⁻¹x = t, so x = sin t. It becomes t/sin t → 1.

**(tan⁻¹x)/x → 1.** Same method, with x = tan t.

**(1 − cos x)/x² → 1/2.** Here is why:

**You need to know:** 1 − cos x = 2 sin²(x/2).

1. (1 − cos x)/x² = 2 sin²(x/2)/x²
2. The box is x/2, and x² = 4·(x/2)². So this is 2/4 × [sin(x/2)/(x/2)]²
3. = 1/2 × 1 = **1/2**

**With m inside:** (1 − cos mx)/x² → **m²/2**. The box is mx, and squaring brings out m².

**Example 4: lim(x→0) (1 − cos 4x)/(x·sin 3x)**

1. **Substitute:** 0/0.
2. **1 − cos needs x² under it.** sin 3x needs 3x. Divide top and bottom by x²:
   [(1 − cos 4x)/x²] / [(sin 3x)/x]
3. **Top:** 4²/2 = 8. **Bottom:** 3.
4. **8/3**

**Example 5: (1 − cos mx)/(1 − cos nx)** → (m²/2)/(n²/2) = **m²/n²**

## 3.5 Exponential: (eˣ − 1)/x → 1

**What is e?** It is a fixed number, about 2.718. It is special because the curve eˣ passes through height 1 at x = 0 with a **slope of exactly 1**.

(eˣ − 1)/x is "how much it went up ÷ how far we moved from 0". That is the slope at 0, so it tends to 1.

| x | 0.1 | 0.01 | −0.01 |
|---|---|---|---|
| (eˣ − 1)/x | 1.0517 | 1.0050 | 0.9950 |

**Box form:** (e^□ − 1)/□ → 1, when □ → 0.

**For another base:** (aˣ − 1)/x → **ln a**. This is because aˣ = e^(x·ln a), so the box is x·ln a, and ln a comes out in front.

**Example 6: lim(x→0) (aˣ − bˣ)/x**

1. The rule needs "− 1", which is missing. **So subtract 1 and add 1:**
   aˣ − bˣ = (aˣ − 1) − (bˣ − 1)
2. Divide each part by x: ln a − ln b
3. **ln(a/b)**

**Example 7: lim(x→0) (e^(5x) − e^(2x))/sin 3x**

1. **Top:** (e^(5x) − 1) − (e^(2x) − 1). Divided by x, this → 5 − 2 = 3.
2. **Bottom:** sin 3x divided by x → 3.
3. 3/3 = **1**

## 3.6 Logarithm: ln(1 + x)/x → 1

**You need to know:** ln undoes e. If ln(1 + x) = t, then 1 + x = eᵗ, so x = eᵗ − 1.

So ln(1 + x)/x = t/(eᵗ − 1), which is the last rule upside down. It → 1.

**Box form:** ln(1 + □)/□ → 1. The inside must be **1 + something small**.

**Example 8: lim(x→0) ln(1 + 4x)/(e^(2x) − 1)**

1. ln(1 + 4x)/x → 4
2. (e^(2x) − 1)/x → 2
3. 4/2 = **2**

## 3.7 Power: (xⁿ − aⁿ)/(x − a) → n·aⁿ⁻¹

**Why?** Take n = 3: (x³ − a³)/(x − a) = x² + ax + a². At x = a that is three equal terms: 3a². With n in place of 3, you get n terms of aⁿ⁻¹.

**Example 9: lim(x→2) (x⁵ − 32)/(x − 2)**

1. **Reshape:** 32 = 2⁵, so n = 5 and a = 2.
2. 5 × 2⁴ = 5 × 16 = **80**

## 3.8 When x doesn't go to 0: shift

All the rules want something going to 0. If x → a, **put x = a + h**, so h → 0.

**Example 10: lim(x→1) sin(πx)/(x − 1)**

1. **Substitute:** sin π = 0, so 0/0. But the box πx → π, not 0. The rule doesn't fit yet.
2. **Put x = 1 + h:** sin(π + πh)/h
3. **You need to know:** sin(π + θ) = −sin θ. So it is −sin(πh)/h.
4. The box is πh → 0. The answer is **−π**.

**Example 11: lim(x→1) ln x/(x − 1)**
Put x = 1 + h: ln(1 + h)/h → **1**

**Example 12: lim(x→2) sin(x − 2)/(x² − 4)**
The box x − 2 already → 0. Factor the bottom: [sin(x − 2)/(x − 2)] × 1/(x + 2) → 1 × 1/4 = **1/4**

## 3.9 All in one table

Here □ must go to 0:

| Form | Limit |
|---|---|
| sin□/□, tan□/□, sin⁻¹□/□, tan⁻¹□/□ | 1 |
| (1 − cos□)/□² | 1/2 |
| (e^□ − 1)/□ | 1 |
| (a^□ − 1)/□ | ln a |
| ln(1 + □)/□ | 1 |
| (xⁿ − aⁿ)/(x − a), x → a | n·aⁿ⁻¹ |

**How to reshape:**
1. **Is something going to 0?** If not, shift with x = a + h.
2. **Give each function its own box** underneath.
3. **Missing a "1"?** Add and subtract 1.
4. **Collect the leftover numbers.** They are the answer.

## Practice 3A
1. lim(x→0) tan 6x/sin 2x
2. lim(x→0) (1 − cos 6x)/x²
3. lim(x→0) (3ˣ − 1)/sin x
4. lim(x→0) (e^(4x) − 1)/ln(1 + 8x)
5. lim(x→3) (x⁴ − 81)/(x − 3)
6. lim(x→0) x/tan⁻¹(5x)

---

# Part 3 (continued). Series

## 3.10 Why the standard limits aren't enough
Try **lim(x→0) (x − sin x)/x³**.

You might say, "near 0, sin x is about x, so the top is x − x = 0 and the answer is 0." Check with x = 0.1:
- sin 0.1 = 0.0998334
- Top: 0.1 − 0.0998334 = 0.0001666
- Bottom: 0.001
- Ratio: **0.1666**, which is about 1/6, not 0

"sin x is about x" isn't detailed enough here. After x cancels, the answer sits in the **small leftover**. Series tell us exactly what that leftover is.

## 3.11 What a series is

**You need to know (factorial):** 2! = 2 × 1 = 2, 3! = 3 × 2 × 1 = 6, 4! = 24, 5! = 120.

**The idea:** near 0, a difficult function can be copied by a polynomial. Each extra term makes the copy better:

| Copy of sin x | Value at x = 0.1 |
|---|---|
| x | 0.1 |
| x − x³/6 | 0.09983333 |
| real sin 0.1 | 0.09983342 |

**Where do the numbers come from?** We choose them so the polynomial has the same value, same slope, same second derivative and so on, at x = 0:

f(x) = f(0) + f′(0)·x + f″(0)·x²/2! + f‴(0)·x³/3! + ...

**Example: building the sin x series**

| Derivative | sin x | cos x | −sin x | −cos x |
|---|---|---|---|---|
| Value at 0 | 0 | 1 | 0 | −1 |

So sin x = 0 + 1·x + 0 + (−1)·x³/3! + ... = **x − x³/6 + ...**

## 3.12 The list to remember

| Function | Series |
|---|---|
| sin x | x − x³/6 + x⁵/120 − ... |
| cos x | 1 − x²/2 + x⁴/24 − ... |
| tan x | x + x³/3 + ... |
| eˣ | 1 + x + x²/2 + x³/6 + ... |
| ln(1 + x) | x − x²/2 + x³/3 − ... |
| (1 + x)ⁿ | 1 + nx + n(n − 1)x²/2 + ... |
| sin⁻¹x | x + x³/6 + ... |
| tan⁻¹x | x − x³/3 + ... |
| sinh x | x + x³/6 + ... |
| cosh x | 1 + x²/2 + ... |
| tanh x | x − x³/3 + ... |

**Ways to remember them:**
- **sin has odd powers and cos has even powers.** Their signs alternate.
- **sinh and cosh** are the same as sin and cos, with all plus signs.
- **eˣ** has every power, all plus, with factorials.
- **ln(1 + x)** has every power and alternating signs, with **no factorials**.
- **tan and tan⁻¹** both have x³/3: plus for tan, minus for tan⁻¹.
- **sin and sin⁻¹** both have x³/6: minus for sin, plus for sin⁻¹.

**The old standard limits come from here.** For example, (sin x)/x = 1 − x²/6 + ... → 1.

## 3.13 The method
1. **Look at the power below.** If it is x³, you need every term up to x³ on top.
2. **Write each series up to that power.** Higher powers vanish after dividing.
3. **Cancel** the lower terms.
4. **Divide.** What is left is the answer.

**Why do higher powers vanish?** x⁵/x³ = x², which → 0.

**Example 1: lim(x→0) (x − sin x)/x³**
- **Top:** x − (x − x³/6) = x³/6
- **Divide by x³:** **1/6** ✓ matches 0.1666

**Example 2: lim(x→0) (tan x − sin x)/x³**
- **Top:** (x + x³/3) − (x − x³/6)
- x cancels: x³/3 + x³/6 = x³/2
- **1/2**

**Example 3 (from Lecture 4): lim(x→0) (x·cos x − ln(1 + x))/x²**

The bottom is x², so stop at x².
- x·cos x = x(1 − x²/2) = x − x³/2. Up to x², this is just **x**.
- ln(1 + x) = x − x²/2
- **Top:** x − x + x²/2 = x²/2
- **1/2**

**Example 4, a product: lim(x→0) (eˣ·sin x − x − x²)/x³**

1. **Multiply** (1 + x + x²/2)(x − x³/6), and keep only up to x³:

| Power | Where it comes from | Total |
|---|---|---|
| x | 1·x | x |
| x² | x·x | x² |
| x³ | (x²/2)·x and 1·(−x³/6) | 1/2 − 1/6 = 1/3 |

2. eˣ·sin x = x + x² + x³/3
3. **Subtract** x + x². This leaves x³/3.
4. **1/3**

**Example 5, series below too: lim(x→0) (eˣ − e⁻ˣ − 2x)/(x − sin x)**

- **For e⁻ˣ,** put −x in place of x: 1 − x + x²/2 − x³/6
- eˣ − e⁻ˣ = 2x + x³/3. The even powers cancelled.
- **Top:** x³/3. **Bottom:** x³/6.
- (1/3) ÷ (1/6) = **2**

**Example 6, a root: lim(x→0) (√(1 + x) − 1 − x/2)/x²**

- √(1 + x) = (1 + x)^(1/2), so n = 1/2.
- **The x² term:** n(n − 1)/2 = (1/2)(−1/2)/2 = −1/8
- √(1 + x) = 1 + x/2 − x²/8
- **−1/8**

## 3.14 The golden rule: when may you replace sin x by x?

**Safe:** when sin x is a **factor**, meaning it multiplies or divides the whole thing.

(sin x · tan x)/x² → (x · x)/x² = 1 ✓

**Unsafe:** when it is being **added or subtracted**, because the main parts may cancel.

(tan x − sin x)/x³ → (x − x)/x³ = 0 ✗. The real answer is 1/2.

**A second way to do that one, using factors only:**
1. tan x − sin x = tan x·(1 − cos x)
2. Now these are factors, so replace: tan x by x, and 1 − cos x by x²/2
3. x · (x²/2)/x³ = **1/2** ✓

## 3.15 Factor out the common term

**Example 7: lim(x→0) (eˣ − e^(sin x))/(x − sin x)**

1. **Take out e^(sin x):** e^(sin x)·(e^(x − sin x) − 1)/(x − sin x)
2. **See the box:** □ = x − sin x, and it → 0. So (e^□ − 1)/□ → 1.
3. e^(sin 0) = 1, so the answer is **1**.

No series needed. Look for a box before you start expanding.

## 3.16 Arriving at 1 from below or above

For [(sin x)/x], we need to know whether (sin x)/x is just below or just above 1. The **next term** of the series tells us.

| Function | Series | Near 0 | [ ] limit |
|---|---|---|---|
| (sin x)/x | 1 − x²/6 | below 1 | **0** |
| (tan x)/x | 1 + x²/3 | above 1 | **1** |
| (sin⁻¹x)/x | 1 + x²/6 | above 1 | **1** |
| (tan⁻¹x)/x | 1 − x²/3 | below 1 | **0** |

In these four, the next term has x², which is positive on **both** sides. So left and right agree.

**Trap: turning it upside down flips the side.** (sin x)/x is below 1, so x/(sin x) is above 1, and [x/sin x] → **1**.

## 3.17 Where left and right differ
The Lecture 4 slides say [(eˣ − 1)/x] → 1 and [ln(1 + x)/x] → 0. That is true **only from the right (x → 0⁺)**.

Here the next term has **x**, not x², so its sign changes from side to side:

| Function | Series | Left, x = −0.01 | Right, x = 0.01 | [ ] left | [ ] right |
|---|---|---|---|---|---|
| (eˣ − 1)/x | 1 + x/2 | 0.995 | 1.005 | 0 | 1 |
| ln(1 + x)/x | 1 − x/2 | 1.005 | 0.995 | 1 | 0 |

So for the plain two-sided x → 0, both bracket limits are **DNE**. The limits *without* brackets are still 1.

**Why the slide's graph test misses this:** eˣ − 1 is above the line y = x on both sides. But on the left, dividing by a **negative** x flips "above" into "below".

**In the exam:** if it says x → 0⁺, use 1 and 0. If it says x → 0, the correct answer is DNE.

## 3.18 Which method to pick

| What you see | Use |
|---|---|
| Only products and quotients | standard limits, box method |
| Main parts cancel by subtracting | series |
| x³ or higher below | series |
| e^A − e^B | take out e^B |
| [ ] around a limit equal to 1 | the next term, on both sides |

## Practice 3B
1. lim(x→0) (eˣ − 1 − x)/x²
2. lim(x→0) (x − tan⁻¹x)/x³
3. lim(x→0) (cos x − 1 + x²/2)/x⁴
4. lim(x→0) (sin⁻¹x − sin x)/x³
5. lim(x→0) [x/tan x], where [ ] is the greatest integer
6. lim(x→0) (e^(3x) − e^(tan 3x))/(3x − tan 3x)

---

# Part 4. L'Hospital's rule, 0·∞ and ∞ − ∞

## 4.1 What you need first: derivatives

**The derivative f′(x) is the slope:** how fast f is changing at x. If f′(2) = 5, then moving a tiny h from x = 2 changes f by about 5h.

| f | f′ | | f | f′ |
|---|---|---|---|---|
| xⁿ | n·xⁿ⁻¹ | | sin x | cos x |
| constant | 0 | | cos x | −sin x |
| eˣ | eˣ | | tan x | sec²x |
| ln x | 1/x | | cot x | −cosec²x |

**Chain rule:** differentiate the outside, then multiply by the derivative of the inside.
- sin 3x → 3 cos 3x
- e^(x²) → 2x·e^(x²)

**Product rule:** (u·v)′ = u′v + u·v′
- x·ln x → 1·ln x + x·(1/x) = ln x + 1

## 4.2 The rule

If f/g gives **0/0** or **∞/∞** at x = a, then

**lim f/g = lim f′/g′**, as long as the limit on the right exists or is ±∞.

You differentiate the top **alone** and the bottom **alone**. This is **not** the quotient rule.

## 4.3 Why it works
Take a 0/0 case, so f(a) = 0 and g(a) = 0. Move a tiny step h from a:

- The top starts at 0 and changes by about f′(a)·h, so top ≈ f′(a)·h.
- The bottom starts at 0 too, so bottom ≈ g′(a)·h.
- Ratio: f′(a)·h / [g′(a)·h]. The h cancels, leaving **f′(a)/g′(a)**.

**In words:** two cars start from the same line. Very soon after the start, the ratio of their distances is the ratio of their **speeds**.

**This also shows why 0/0 is required.** If one car starts 5 km ahead, comparing speeds doesn't tell you the ratio of distances.

## 4.4 Using it

**Example 1 (from Lecture 4): lim(x→2) (x⁶ − 24x − 16)/(x³ + 2x − 12)**

1. **Check the form.** Top: 64 − 48 − 16 = 0. Bottom: 8 + 4 − 12 = 0. It is 0/0, so the rule is allowed.
2. **Differentiate each:** (6x⁵ − 24)/(3x² + 2)
3. **Substitute 2:** (192 − 24)/(12 + 2) = 168/14 = **12**

Factoring a sixth-degree polynomial would have been slow. This is where the rule shines.

**Example 2, several rounds: lim(x→0) (x − sin x)/x³**

| Round | Fraction | At x = 0 | What to do |
|---|---|---|---|
| start | (x − sin x)/x³ | 0/0 | continue |
| 1 | (1 − cos x)/3x² | 0/0 | continue |
| 2 | sin x/6x | 0/0 | continue |
| 3 | cos x/6 | 1/6 | **stop** |

The answer is **1/6**, the same as from series.

**Shortcut:** at round 2 you could stop early, since (sin x)/x → 1 gives 1/6 at once. Mix methods freely.

## 4.5 The most common mistake: not checking each round

**Example 3: lim(x→0) (1 − cos x)/(x + x²)**

1. Start: 0/0, so the rule is allowed.
2. Round 1: sin x/(1 + 2x). Substitute: 0/1 = **0**. This is a normal number, so **stop**.

If you carry on without checking, you get cos x/2 → 1/2, which is **wrong**.

**Habit:** after every round, substitute before doing anything else.

## 4.6 ∞/∞, and who grows faster

**Example 4: lim(x→∞) (ln x)/x**
1. ∞/∞, so the rule is allowed.
2. (1/x)/1 = 1/x → **0**

**Example 5: lim(x→∞) x²/eˣ**
1. ∞/∞ → 2x/eˣ, still ∞/∞
2. → 2/eˣ → **0**

Each round cuts the power of x by one, but eˣ never gets weaker. So eˣ beats any power of x.

**Growth order as x → ∞:** ln x ≪ x ≪ x² ≪ x¹⁰⁰ ≪ eˣ

Slower over faster → 0. Faster over slower → ∞.

## 4.7 When the rule fails

**Case A: the form is wrong.** lim(x→2) (x² + 3)/(x + 1) is simply 7/3. Using the rule would give 2x/1 = 4, which is wrong.

**Case B: f′/g′ has no limit.** Take lim(x→∞) (x + sin x)/x.
- It is ∞/∞, and the rule gives (1 + cos x)/1, which swings forever.
- That does **not** mean the answer is DNE. It means the rule tells you nothing.
- **Go back:** 1 + (sin x)/x → 1 + 0 = **1**

**Case C: it goes round in circles.** Take lim(x→∞) (eˣ + e⁻ˣ)/(eˣ − e⁻ˣ).
- Round 1 gives (eˣ − e⁻ˣ)/(eˣ + e⁻ˣ), the same thing upside down. Round 2 brings back the original.
- **Instead, divide by the biggest term, eˣ:** (1 + e⁻²ˣ)/(1 − e⁻²ˣ) → **1**

**Case D: derivatives get messier each round.** Use series or standard limits.

## 4.8 The form 0·∞

L'Hospital needs a **fraction**. So move one factor to the bottom by flipping it:

**f·g = f/(1/g)**, which becomes 0/0, or **g/(1/f)**, which becomes ∞/∞.

**Which one should you flip?** Keep on top whatever becomes simpler when differentiated. **Keep ln on top.** Tan flips nicely, because 1/tan = cot.

**Example 6: lim(x→0⁺) x·ln x**

**You need to know:** as x → 0⁺, ln x → −∞. For example, ln 0.001 ≈ −6.9.

1. **Form:** 0·(−∞).
2. **Keep ln on top and flip x:** ln x/(1/x), which is −∞/∞.
3. **Differentiate each:** (1/x)/(−1/x²)
4. **Simplify before substituting:** (1/x) × (−x²) = −x
5. → **0**

**Check:** 0.001 × (−6.9) = −0.0069 ✓ close to 0.

Remember this one. It is the key to xˣ in Part 5.

**Example 7 (from Lecture 4): lim(x→1) (1 − x)·tan(πx/2)**

1. **Form:** at x = 1, 1 − x = 0 and tan(π/2) blows up. So it is 0·∞.
2. **Flip tan:** (1 − x)/cot(πx/2). Since cot(π/2) = 0, this is 0/0.
3. **Differentiate the top:** −1
4. **Differentiate the bottom:** −cosec²(πx/2) × π/2 (chain rule)
5. **Substitute x = 1:** cosec(π/2) = 1, so −1/(−π/2) = **2/π**

**Example 8, no L'Hospital needed: lim(x→∞) x·sin(1/x)**

1. **Form:** ∞·0.
2. **Put t = 1/x,** so t → 0: (sin t)/t → **1**

Compare with x → 0, where the same expression gave 0. Always look at where x is going.

## 4.9 The form ∞ − ∞

You can't differentiate a difference to find its limit. First turn it into **one fraction**:

| What you see | Tool |
|---|---|
| Two fractions | common denominator |
| Roots | conjugate (Part 2) |
| sec, tan, cot | write as sin and cos |
| ln − ln | ln A − ln B = ln(A/B) |

**Example 9: lim(x→0) (1/x − 1/(eˣ − 1))**

1. **Common denominator:** (eˣ − 1 − x)/[x(eˣ − 1)]. Now it is 0/0.
2. **Top by series:** x²/2
3. **Bottom:** eˣ − 1 is a factor there, so it may be replaced by x: x·x = x²
4. **1/2**

**Example 10 (from Lecture 4): lim(x→0) (1/x² − 1/sin²x)**

1. **Common denominator:** (sin²x − x²)/(x²·sin²x)
2. **Bottom:** sin²x is a factor, so replace it: x²·x² = x⁴. So the top is needed up to x⁴.
3. **sin²x** = (x − x³/6)² = x² − 2·x·(x³/6) + ... = x² − x⁴/3
4. **Top:** −x⁴/3
5. **−1/3**

**Trap:** replacing sin²x by x² in the *top* gives 0, because there it is being subtracted. That is the golden rule from Part 3.

**Example 11: lim(x→π/2) (sec x − tan x)**

1. **Write as sin and cos:** (1 − sin x)/cos x, which is 0/0
2. **L'Hospital:** (−cos x)/(−sin x)
3. **Substitute:** 0/1 = **0**

**Example 12: lim(x→∞) (ln(2x + 1) − ln(x + 3))**

1. **Combine:** ln[(2x + 1)/(x + 3)]
2. **Inside:** divide by x → 2
3. **ln 2**

## 4.10 The full plan
1. **Substitute** and name the form.
2. **0·∞** → flip one factor. **∞ − ∞** → make one fraction.
3. **Now it is 0/0 or ∞/∞.** Try the quickest tool first: cancel, box, or series.
4. **Otherwise use L'Hospital,** and substitute after every round.
5. **Swinging, looping or getting messy?** Go back and divide by the biggest term, or use series.

## Practice 4
1. lim(x→1) (x⁵ − 1)/(x³ − 1)
2. lim(x→0) (eˣ − cos x)/sin x
3. lim(x→0⁺) x²·ln x
4. lim(x→∞) x·(e^(1/x) − 1)
5. lim(x→0) (1/ln(1 + x) − 1/x)
6. lim(x→∞) (2x + cos x)/x. Does L'Hospital work here?

---

# Part 5. The power forms 1^∞, 0⁰ and ∞⁰

These appear when **both** the base and the power change with x.

## 5.1 What you need first: logs and e

**ln asks: "e to what power gives this?"** So ln e = 1, ln 1 = 0, ln e⁵ = 5.

| Law | Example |
|---|---|
| ln(aᵇ) = b·ln a | ln(2ˣ) = x·ln 2 |
| e^(ln y) = y | e^(ln 7) = 7 |

**The first law is the key to this whole part:** ln brings a power **down** to the ground, where it becomes ordinary multiplication.

## 5.2 Where e comes from
You put ₹1 in a bank at 100% interest per year.

- **Added once a year:** 1 + 1 = ₹2
- **Added twice, 50% each time:** 1.5 × 1.5 = ₹2.25
- **Added n times:** (1 + 1/n)ⁿ

| n | 1 | 2 | 10 | 100 | 1000 |
|---|---|---|---|---|---|
| (1 + 1/n)ⁿ | 2 | 2.25 | 2.594 | 2.705 | 2.717 |

It doesn't stay at 1, and it doesn't run off to ∞. It settles at **e ≈ 2.718**.

The base 1 + 1/n goes to 1 and the power goes to ∞, so this is exactly the form 1^∞. The base is *slightly more* than 1, and the huge power builds up that small extra.

## 5.3 One method for all three forms

For y = f^g:

1. **Take ln:** ln y = g·ln f
2. **This is now 0·∞.** Find its limit with Part 4. Call it L.
3. **Undo the ln:** the answer is **e^L**.

| Form | What g·ln f becomes |
|---|---|
| 1^∞ | ∞ · ln 1 = ∞·0 |
| 0⁰ | 0 · ln 0 = 0·(−∞) |
| ∞⁰ | 0 · ln ∞ = 0·∞ |

**The most common mistake:** finding L and forgetting step 3. The answer is e^L, not L.

## 5.4 A shortcut for 1^∞

**If f → 1 and g → ∞: the answer is e^L, where L = lim (f − 1)·g**

**Why does it work?**
1. ln f = ln(1 + (f − 1)).
2. f − 1 is a small box going to 0, and ln(1 + □)/□ → 1.
3. So ln f may be replaced by f − 1, and g·ln f becomes g·(f − 1).

**In words:** L = (how far the base is from 1) × (the power).

**Example 1: lim(x→∞) (1 + 2/x)ˣ**
- **Base** → 1, **power** → ∞ ✓
- L = (2/x)·x = 2
- **e²**

**Example 2: lim(x→0) (1 + 3x)^(1/x)**
- **Base** → 1, **power** → ∞ ✓
- L = 3x·(1/x) = 3
- **e³**

**Example 3 (from your lectures): lim(x→∞) ((x + 3)/(x − 1))ˣ**

1. **Base:** divide by x, → 1 ✓. **Power** → ∞ ✓
2. **f − 1:** (x + 3)/(x − 1) − 1 = [(x + 3) − (x − 1)]/(x − 1) = 4/(x − 1)
3. L = 4x/(x − 1) → 4
4. **e⁴**

**Example 4: lim(x→0) (cos x)^(1/x²)**
1. cos 0 = 1 ✓ and the power → ∞ ✓
2. L = (cos x − 1)/x² = **−1/2** (from 1 − cos x ≈ x²/2, with the sign reversed)
3. **e^(−1/2)** = 1/√e

**Examples 5 and 6 (from your lectures): with 1/x² as the power**

| | ((tan x)/x)^(1/x²) | ((sin x)/x)^(1/x²) |
|---|---|---|
| Base by series | 1 + x²/3 | 1 − x²/6 |
| f − 1 | x²/3 | −x²/6 |
| L = (f − 1)/x² | 1/3 | −1/6 |
| Answer | **e^(1/3)** | **e^(−1/6)** |

**A quick check on the sign:** if the base is just above 1, the answer is more than 1. If it is just below 1, the answer is less than 1.

**Example 7: lim(x→1) x^(1/(1 − x))**
1. **Base** → 1 ✓, and the power blows up ✓
2. L = (x − 1)·1/(1 − x) = −1
3. **1/e**

**Example 8: lim(x→0) ((aˣ + bˣ)/2)^(1/x)**
1. **Base:** (1 + 1)/2 = 1 ✓
2. f − 1 = (aˣ + bˣ − 2)/2 = [(aˣ − 1) + (bˣ − 1)]/2
3. L = (ln a + ln b)/2 = ½·ln(ab)
4. e^(½ ln(ab)) = **√(ab)**

## 5.5 When the shortcut is illegal
It works **only when the base → 1.** Check that first, every time.

**Example 9: lim(x→∞) ((2x + 1)/(x + 3))ˣ**
- The base → **2**, not 1. It is like 2 × 2 × 2 × ... → **∞**.

**Example 10: lim(x→∞) ((x + 1)/(2x + 3))ˣ**
- The base → **1/2**. It is like ½ × ½ × ½ × ... → **0**.

Neither of these is indeterminate.

## 5.6 The form 0⁰

**Why is it undecided?** Two habits fight each other: "0 to any positive power is 0" and "anything to the power 0 is 1".

**Example 11: lim(x→0⁺) xˣ**

| x | 0.5 | 0.1 | 0.01 | 0.001 |
|---|---|---|---|---|
| xˣ | 0.707 | 0.794 | 0.955 | 0.993 |

1. ln y = x·ln x
2. This → 0 (Part 4, Example 6)
3. e⁰ = **1**

**Example 12: lim(x→0⁺) x^(sin x)**
1. ln y = sin x·ln x
2. sin x is a factor, so replace it by x: x·ln x → 0
3. e⁰ = **1**

**But 0⁰ isn't always 1. Example 13: lim(x→0⁺) x^(1/ln x)**
1. **Power:** 1/ln x → 1/(−∞) = 0, so this really is 0⁰.
2. ln y = (1/ln x)·ln x = 1
3. e¹ = **e**

So always calculate. Never guess 1.

## 5.7 The form ∞⁰

**Example 14: lim(x→∞) x^(1/x)**
1. ln y = (ln x)/x → 0, because ln grows slower than x
2. e⁰ = **1**

**Example 15: lim(x→0⁺) (1/x)^(sin x)**
1. ln(1/x) = −ln x, so ln y = −sin x·ln x → 0
2. **1**

**Example 16: lim(x→∞) (eˣ + x)^(1/x)**
1. ln y = ln(eˣ + x)/x
2. **Take out the biggest term:** eˣ + x = eˣ(1 + x/eˣ), so its ln is x + ln(1 + x/eˣ)
3. **Divide by x:** 1 + (something → 0)/x → 1
4. **e**

## 5.8 The four look-alikes

| Limit | Form | Answer |
|---|---|---|
| (1 + 1/x)ˣ, x → ∞ | 1^∞ | **e** |
| (1 + x)^(1/x), x → 0 | 1^∞ | **e** |
| (1 + x)^(1/x), x → ∞ | ∞⁰ | **1** |
| (1 + 1/x)ˣ, x → 0⁺ | ∞⁰ | **1** |

The first two are the same limit: put 1/x in place of x and one turns into the other. **Always read where x is going before you write e.**

## 5.9 A harder one, step by step

**Example 17: lim(x→0) ((1 + x)^(1/x) − e)/x**

1. **Substitute:** (e − e)/0 = 0/0. So we need the *next* term after e.
2. **Let y = (1 + x)^(1/x):** ln y = ln(1 + x)/x = 1 − x/2 + ...
3. **Undo the ln:** y = e^(1 − x/2) = e·e^(−x/2)
4. **Use eᵗ = 1 + t:** y = e(1 − x/2) = e − ex/2
5. **Top:** y − e = −ex/2
6. **Divide by x:** **−e/2**

## 5.10 The full plan

1. **Find the limit of the base and of the power separately.** Name the form.
2. **Base → a positive number other than 1, and power → ∞?** It is 0 (if the base is below 1) or ∞ (if above 1). Finished.
3. **1^∞:** L = lim (f − 1)·g, answer e^L.
4. **0⁰ or ∞⁰:** L = lim g·ln f, answer e^L.
5. **Check:** did you put L back on top of e?

## Practice 5
1. lim(x→0) (1 + 3x)^(2/x)
2. lim(x→∞) ((x + 5)/(x + 2))ˣ
3. lim(x→0) (cos 2x)^(1/x²)
4. lim(x→0⁺) (sin x)ˣ
5. lim(x→∞) ((2x + 1)/(3x + 4))ˣ
6. lim(x→0) ((2ˣ + 8ˣ)/2)^(1/x)

---

# Part 6. Constants, two variables and integrals

## Section A. Finding unknown constants

## 6.1 The idea
Until now you had the function and looked for the limit. Now you are **told** the limit and must find a missing number, like a or b.

**The key fact:** if the bottom → 0 but the answer is a normal finite number, **the top must also → 0**.

**Why?** If the top went to 5, you would have 5/0, which blows up. It can't be finite. So the form must be 0/0, and that gives you your first equation.

**Example 1: lim(x→2) (x² + ax + b)/(x − 2) = 7. Find a and b.**

1. **Bottom → 0,** so the top is 0 at x = 2: 4 + 2a + b = 0
2. **Now it is 0/0.** L'Hospital: (2x + a)/1 → 4 + a
3. **This equals 7:** a = 3
4. **Back to step 1:** b = −4 − 6 = −10
5. **Check:** x² + 3x − 10 = (x − 2)(x + 5). Cancel, and 2 + 5 = 7 ✓

## 6.2 With series: compare powers
**The rule:** write the top as a series. If the bottom is xⁿ:
- every power **below** xⁿ must have coefficient **0**, otherwise it blows up
- the coefficient of xⁿ is the limit

**Example 2 (from Lecture 4): lim(x→0) (A + B cos x + C sin x)/x² = 2**

1. **Expand up to x²:** A + B(1 − x²/2) + C·x
2. **Group by power:**

| Power | Coefficient | Must be |
|---|---|---|
| constant | A + B | 0 |
| x | C | 0 |
| x² | −B/2 | 2 |

3. −B/2 = 2 gives **B = −4**, then **A = 4**, and **C = 0**.

**Example 3 (from Lecture 4): lim(x→0) (x(1 + a cos x) − b sin x)/x³ = 1**

1. **Expand up to x³.**
   - x(1 + a cos x) = x + ax − ax³/2
   - b sin x = bx − bx³/6
2. **Coefficient of x:** 1 + a − b = 0, so b = 1 + a
3. **Coefficient of x³:** −a/2 + b/6 = 1. Multiply by 6: −3a + b = 6
4. **Put b = 1 + a:** −3a + 1 + a = 6, so −2a = 5
5. **a = −5/2, b = −3/2**

## 6.3 When x → ∞

**Example 4: lim(x→∞) ((x² + 1)/(x + 1) − ax − b) = 0**

1. **Divide:** x² + 1 = (x + 1)(x − 1) + 2, so the fraction is x − 1 + 2/(x + 1).
2. **Expression:** (1 − a)x + (−1 − b) + 2/(x + 1)
3. **The x term must vanish,** or it goes to ±∞: **a = 1**
4. **The constant must be 0:** **b = −1**

**Example 5, with 1^∞: lim(x→∞) (1 + a/x + b/x²)^(2x) = e²**

1. L = (a/x + b/x²)·2x = 2a + 2b/x → 2a
2. 2a = 2, so **a = 1**
3. b vanished, so **b can be any real number**. That is a genuine answer, not a mistake.

---

## Section B. Limits with two variables

## 6.4 What changes
With one variable you can approach a point from only two sides: left and right.

With f(x, y), the point (a, b) lies on a flat **plane**. You can walk to it from every direction, along straight lines or curves. **The limit exists only if every path gives the same answer.**

## 6.5 First, try substituting

**Example 6 (from Lecture 4): lim as x→1, y→2 of 3x²y/(x² + y² + 5)**

The bottom is 1 + 4 + 5 = 10, not 0. So substitute: 6/10 = **3/5**

Trouble starts only when you get 0/0.

## 6.6 Iterated limits: one variable at a time
- **L₁:** first y → b, then x → a
- **L₂:** first x → a, then y → b

**If L₁ and L₂ both exist and are different, the limit is DNE.**

**Example 7: (x − y)/(x + y) at (0, 0)**
- **y → 0 first:** x/x = 1, so L₁ = **1**
- **x → 0 first:** −y/y = −1, so L₂ = **−1**
- They differ, so **DNE**

## 6.7 The trap: equal does not prove it exists

**Example 8: xy/(x² + y²) at (0, 0)**

1. **Iterated:** y → 0 first gives 0/x² = 0. x → 0 first also gives 0. So L₁ = L₂ = 0.
2. **Now walk along the line y = mx:**
   x·mx/(x² + m²x²) = m/(1 + m²)
3. **The answer depends on m:** the line y = x gives 1/2, and y = 2x gives 2/5.
4. Different paths give different answers, so **DNE**.

L₁ and L₂ only test two paths. Your slide says "equal means the limit exists", but that is not strictly true. Use it only to *disprove* a limit.

## 6.8 Lines may not be enough

**Example 9: x²y/(x⁴ + y²) at (0, 0)**

- **Along y = mx:** mx³/(x⁴ + m²x²) = mx/(x² + m²) → **0** for every line
- **Along the curve y = x²:** x⁴/(x⁴ + x⁴) = **1/2**
- **DNE**

**How to choose the curve:** make the bottom's terms the same size. Here y² should match x⁴, so take y = x².

## 6.9 How to prove that it does exist
**Use polar coordinates:** x = r cos θ, y = r sin θ. Then x² + y² = r², and going to (0, 0) simply means r → 0, from any direction θ.

**Example 10: x²y/(x² + y²) at (0, 0)**
1. r³cos²θ sin θ/r² = r·cos²θ sin θ
2. cos²θ sin θ always stays between −1 and 1.
3. (Goes to 0) × (bounded) = **0**, for every direction. The limit exists.

**A quick guess when the bottom is x² + y²:** compare total powers. If the top has a higher power (3 against 2), the limit is 0. If the powers are equal, it usually depends on direction.

---

## Section C. Limits with an integral inside

## 6.10 What you need first
∫₀ˣ f(t) dt is the **area under f** from 0 to x. As x moves right, more area is added.

**How fast does the area grow?** Move x by a tiny h. You add a thin strip of width h and height f(x), so the extra area is f(x)·h. The rate is therefore **f(x)**:

**d/dx ∫₀ˣ f(t) dt = f(x)**

Integrating and then differentiating brings you back to f.

## 6.11 The Newton–Leibniz rule
When the ends are functions of x:

**d/dx ∫ from h(x) to g(x) of f(t) dt = f(g)·g′ − f(h)·h′**

**In words:** put the top end into f and multiply by its derivative. Subtract the same thing for the bottom end.

**Why the extra g′?** It is the chain rule: the end itself is moving, at speed g′.

**Example 11: d/dx ∫ from x to x² of eᵗ dt**
- **Top end:** e^(x²)·2x
- **Bottom end:** eˣ·1
- **Answer:** 2x·e^(x²) − eˣ

**Example 12 (from Lecture 4): d/dx ∫ from 0 to sin²x of sin⁻¹(√t) dt,** for 0 < x < π/2
1. **Put in the top end:** sin⁻¹(√(sin²x)) = sin⁻¹(sin x) = x
2. **Times its derivative:** 2 sin x cos x = sin 2x
3. **Bottom end** is constant, so it gives 0.
4. **x·sin 2x**

## 6.12 Using it in limits
If the two ends of the integral come together, the area → 0. That often makes a 0/0, and L'Hospital removes the integral.

**Example 13: lim(x→0) (∫₀ˣ cos(t²) dt)/x**
1. **Form:** no area over 0, so 0/0 ✓
2. **Differentiate:** cos(x²)/1 → **1**

You never had to work out the integral, which has no simple formula anyway.

**Example 14: lim(x→0⁺) (∫ from 0 to x² of sin√t dt)/x³**
1. **Form:** 0/0 ✓
2. **Top:** sin(√(x²))·2x = 2x·sin x, for x > 0
3. **Bottom:** 3x²
4. (2/3)·(sin x)/x → **2/3**

**Note:** the arrow must be x → 0⁺. From the left, √(x²) = −x, and the answer is **−2/3**. So 2/3 is the right-hand limit, and strictly the two-sided limit is DNE. It is the hidden modulus from Part 2 again.

**Example 15: lim(x→1) (∫ from x to x² of e^(t²) dt)/(x − 1)**
1. **At x = 1** both ends are 1, so 0/0 ✓
2. **Top:** e^(x⁴)·2x − e^(x²)·1
3. **At x = 1:** 2e − e = **e**

**Example 16, x inside the integral: lim(x→0) (∫₀ˣ (x − t)·e^(t²) dt)/x²**

The simple rule needs f to contain **only t**. So take x out first:
1. x·∫₀ˣ e^(t²) dt − ∫₀ˣ t·e^(t²) dt
2. **Differentiate (product rule on the first):** ∫₀ˣ e^(t²) dt + x·e^(x²) − x·e^(x²) = ∫₀ˣ e^(t²) dt
3. **Now:** (∫₀ˣ e^(t²) dt)/2x, still 0/0
4. **Again:** e^(x²)/2 → **1/2**

## Practice 6
1. lim(x→1) (x² + ax + b)/(x − 1) = 5. Find a and b.
2. lim(x→0) (ae^x − b)/x = 3. Find a and b.
3. Does lim (x² − y²)/(x² + y²) exist at (0, 0)?
4. Does lim x³/(x² + y²) exist at (0, 0)?
5. lim(x→0) (∫₀ˣ sin(t²) dt)/x³
6. d/dx ∫ from x to x³ of ln t dt, for x > 0

---

# Part 7. Complex z, final value, sequences, long sums

## 7.1 Limits with a complex number z

**What you need first**
- **i** is the number with **i² = −1**. (In circuits it is written j.) So 1/i = −i, i³ = −i, i⁴ = 1.
- A **complex number** is z = x + iy. Draw it as the point (x, y) on a plane: x goes right, y goes up. So i is the point (0, 1).
- **Two factoring rules.** z² − a² = (z − a)(z + a) as usual. And **z² + 1 = (z − i)(z + i)**, because z² + 1 = z² − i². In the same way z² + 4 = (z − 2i)(z + 2i).
- **Conjugate:** z̄ = x − iy. **Size:** |z|² = x² + y² = z·z̄.
- **Euler:** e^{iθ} = cos θ + i sin θ. So e^{iπ} = −1.

**The idea.** z → i means that the point z moves towards the point (0, 1). On a line you can come only from the left or the right. On a plane you can come from **every direction**, and all of them must give the same answer.

**Why GATE questions are still easy.** If the expression contains only z (no z̄, |z|, Re z or Im z), it behaves exactly like a real function of x. The direction makes no difference. So **factoring, L'Hospital, series and the standard limits all work without change.** The only new thing is the arithmetic with i.

**Example 1 (easy): lim_{z→2i} (z² + 4)/(z² − 2iz)**
1. Put z = 2i. Top: (2i)² + 4 = −4 + 4 = 0. Bottom: −4 − 2i·2i = −4 + 4 = 0. Form 0/0.
2. Top = (z − 2i)(z + 2i). Bottom = z(z − 2i).
3. Cancel (z − 2i): (z + 2i)/z.
4. Put z = 2i: 4i/(2i) = **2**. The answer can be a real number.

**Example 2 (GATE EE 2017, Set 1, Q.2): lim_{z→i} (z² + 1)/(z³ + 2z − i(z² + 2))**
1. Top at i: −1 + 1 = 0. Bottom at i: i³ + 2i − i(−1 + 2) = −i + 2i − i = 0. Form 0/0.
2. *Look for the bracket that repeats.* z³ + 2z = z(z² + 2). So the bottom is z(z² + 2) − i(z² + 2) = (z − i)(z² + 2).
3. Top = (z − i)(z + i). Cancel (z − i): (z + i)/(z² + 2).
4. Put z = i: 2i/(−1 + 2) = **2i**, option (D).
5. *Check by L'Hospital:* 2z/(3z² + 2 − 2iz). At i the bottom is −3 + 2 + 2 = 1, so 2i ✓

**Common wrong solution:** in step 5, writing −2i·i = −2 instead of **+2**. Then the bottom is −3 and the answer is −2i/3, which isn't an option. Work out i·i slowly.

**Example 3 (the number isn't on an axis): lim_{z→1+i} (z² − 2i)/(z − 1 − i)**
1. (1 + i)² = 1 + 2i + i² = 2i. So the top is z² − (1 + i)², and the form is 0/0.
2. Factor: (z − (1 + i))(z + (1 + i)). Cancel.
3. z + 1 + i at z = 1 + i is **2 + 2i**.

**Example 4 (with e): lim_{z→iπ} (e^z + 1)/(z − iπ)**
1. e^{iπ} = −1, so the form is 0/0.
2. L'Hospital: e^z/1 at iπ = **−1**.

**When z̄, |z| or Re z appears: test directions**

*lim_{z→0} z̄/z*
1. Come along the real axis: z = x, z̄ = x. The ratio is 1.
2. Come along the imaginary axis: z = iy, z̄ = −iy. The ratio is −1.
3. 1 ≠ −1, so the limit **does not exist**.

*lim_{z→0} |z|²/z* looks similar, but |z|² = z·z̄, so it is z̄, and that goes to **0** from every direction. Simplify first, and test directions only if something is left.

## 7.2 The final value theorem

**What you need first**
- **Steady state** = what a signal becomes after a long time: lim_{t→∞} f(t). For f = 5 − 3e^{−2t} it is 5, because e^{−2t} dies.
- The **Laplace transform** turns f(t) into F(s) = ∫₀^∞ f(t)e^{−st} dt. You need only this table:

| f(t), t > 0 | F(s) | Poles | After a long time |
|---|---|---|---|
| 1 (a step) | 1/s | 0 | stays at 1 |
| t (a ramp) | 1/s² | 0, 0 | grows |
| e^{−2t} | 1/(s + 2) | −2 | dies |
| e^{2t} | 1/(s − 2) | +2 | explodes |
| sin 3t | 3/(s² + 9) | ±3j | swings for ever |
| e^{−t} sin 3t | 3/((s + 1)² + 9) | −1 ± 3j | dies while swinging |

- A **pole** is a value of s that makes the bottom of F(s) zero. Look at the table: **the real part of the pole decides everything.** Negative dies, positive explodes, zero with a j part swings.

**The theorem:** lim_{t→∞} f(t) = lim_{s→0} sF(s), **only if f really settles.**

**Why it works**
1. A standard Laplace fact: ∫₀^∞ f′(t)e^{−st} dt = sF(s) − f(0).
2. Let s → 0. Then e^{−st} → 1, and the left side becomes ∫₀^∞ f′(t) dt = f(∞) − f(0).
3. So f(∞) − f(0) = lim sF(s) − f(0). Cancel f(0): f(∞) = lim sF(s).
4. Step 2 used the number f(∞). **If f never settles, that number doesn't exist and the proof is worthless**, although sF(s) at s = 0 may still give a nice-looking number.

**How to test whether it settles.** Write sF(s) and cancel. Every pole that is **left** must have a negative real part. Quick tests without solving:

| Bottom of sF(s) | All real parts negative when |
|---|---|
| s + a | a > 0 |
| s² + as + b | a > 0 and b > 0 |
| s³ + as² + bs + c | a, b, c > 0 and **ab > c** (ab = c means it swings) |

**The routine**
1. Write sF(s) and cancel.
2. Test the poles that are left.
3. Pass → put s = 0. Fail → write "no final value" and stop.

**Example 1 (easy): F = 12/(s(s + 2)(s + 3))**
1. sF = 12/((s + 2)(s + 3)).
2. Poles −2 and −3: both negative ✓
3. s = 0: 12/6 = **2**.

**Example 2: three traps that all look harmless**

| F(s) | sF(s) at 0 | Poles left | Truth |
|---|---|---|---|
| 1/(s − 2) | 0 | +2 | f = e^{2t} → ∞ |
| 4/(s² + 4) | 0 | ±2j | f = 2 sin 2t, swings |
| 1/s² | ∞ | 0 (one s is left) | f = t → ∞ |

The first two are dangerous: the 0 looks like a normal answer.

**Example 3: feedback systems.** Unity feedback means that the output Y is compared with the input R, and the error E = R − Y drives G. So Y = GE, which gives **E = R/(1 + G)** and **Y = GR/(1 + G)**.

*G = 10/((s + 2)(s + 5)), unit step input. Find the final error.*
1. sE = s·(1/s)/(1 + G) = (s + 2)(s + 5)/((s + 2)(s + 5) + 10).
2. Bottom: s² + 7s + 20. Both coefficients positive ✓ It settles.
3. s = 0: 10/20 = **0.5**. The output settles at 1 − 0.5 = 0.5.

**Example 4 (GATE EC 2024, Q.13): the same question with G = 6/(s(s + 1)(s + 2))**
1. sE = s(s + 1)(s + 2)/(s(s + 1)(s + 2) + 6). At s = 0 this is 0, which is option (A).
2. Test: s³ + 3s² + 2s + 6, so ab = 3 × 2 = 6 and c = 6. **ab = c: it swings.**
3. The error never settles: option **(D)**.

**Example 5 (GATE IN 2007, Q.41): a ramp.** A thermometer 1/(τs + 1) measures a bath whose temperature is kt. Find the final value of (reading − true).
1. The input is k/s². The error is (k/s²)(1/(τs + 1) − 1) = (k/s²)·(−τs)/(τs + 1) = −kτ/(s(τs + 1)).
2. sE = −kτ/(τs + 1). Pole −1/τ: negative ✓
3. s = 0: **−kτ**. The reading and the bath both go to ∞, but their **difference** settles. Test the quantity that is asked about, not its parts.

**Example 6 (find K): F = (s + 6)/(s(s² + 2s + K)), final value 3.**
1. sF at 0 is 6/K = 3, so K = 2.
2. Test: s² + 2s + 2, both positive ✓ **K = 2**. If the test had failed, the right answer would be "no such K".

**Common wrong solution:** testing the poles of F instead of sF. F = 12/(s(s+2)(s+3)) has a pole at 0, so a student says "not allowed". One pole at 0 is fine: it *is* the constant that remains. It cancels in sF.

**Two relatives**
- **Initial value theorem:** f(0⁺) = lim_{s→∞} sF(s), when the top of F has a lower power than the bottom. For F = (3s + 1)/(s² + 4s + 1): sF → 3s²/s² = **3**. No pole test is needed here.
- **Discrete signals:** lim_{n→∞} x[n] = lim_{z→1} (1 − z⁻¹)X(z). The poles that are left must lie **inside the unit circle**, |z| < 1. For X = 0.5z/((z − 1)(z − 0.5)): (1 − z⁻¹)X = 0.5/(z − 0.5), pole 0.5 ✓, and z = 1 gives **1**. True signal: 1 − 0.5ⁿ → 1 ✓. For X = z/(z − 2) the formula gives 0, but x[n] = 2ⁿ explodes.

## 7.3 Sequences

**What you need first**
- A **sequence** is a list of numbers x₁, x₂, x₃, … The small number is only the position in the list. n takes whole values, so you can't differentiate the list itself.
- lim_{n→∞} xₙ = L means that the terms settle at L.
- The basic list **rⁿ**: 0.5ⁿ is 0.5, 0.25, 0.125, … → 0, but 2ⁿ → ∞, and (−1)ⁿ jumps between 1 and −1. So **rⁿ → 0 exactly when −1 < r < 1.**

**Kind 1: a formula in n.** Treat n like x → ∞ and use the usual methods.
- (3n² + n)/(n² + 5): divide by n² → **3**
- (2ⁿ + 3ⁿ)/3ⁿ⁺¹: divide by 3ⁿ: ((2/3)ⁿ + 1)/3 → **1/3**

**Kind 2: each term is made from the one before (a recursion).**

*The idea.* If the list settles at L, then far along **both** xₙ and xₙ₋₁ are L. Put L in both places and solve. L is called the **fixed point**: feed it in and it comes out unchanged.

**Example 1 (GATE IN 2021, Q.2): xₙ = 0.5xₙ₋₁ + 1, x₀ = 0**
1. L = 0.5L + 1, so 0.5L = 1 and L = 2.
2. **Does it settle?** Terms: 0, 1, 1.5, 1.75, 1.875. Yes. The limit is **2**, option (C).

*Why step 2 is needed, and a fast test.* Look at the distance from L. For xₙ = r·xₙ₋₁ + c we have L = rL + c. Subtract: xₙ − L = r(xₙ₋₁ − L). So **each step multiplies the distance by r**, and

xₙ = L + rⁿ(x₀ − L).

It settles exactly when −1 < r < 1 (or if you start exactly at L). In Example 1, r = 0.5: the distance is halved every time. The start x₀ doesn't matter.

**Example 2 (the trap): xₙ = 2xₙ₋₁ + 1, x₀ = 0**
1. L = 2L + 1 gives L = −1.
2. r = 2, not between −1 and 1. Terms: 0, 1, 3, 7, 15 → **∞**. The −1 is only where it *would* stay if it started there.

**Example 3 (not a straight line): xₙ₊₁ = √(6 + xₙ), x₀ = 0**
1. L = √(6 + L), so L² − L − 6 = 0 and L = 3 or −2.
2. A square root is never negative, so L = **3**.
3. Terms: 0, 2.449, 2.907, 2.984 ✓ It settles.
4. *Fast test for any rule xₙ₊₁ = g(xₙ):* near L the multiplier r is the slope g′(L). It settles, from a start near L, if |g′(L)| < 1. Here g′ = 1/(2√(6 + x)) = 1/6 at 3 ✓

**Common wrong solution:** keeping both roots, or choosing −2 because it was found first. Always look at the sign of the terms.

## 7.4 Long sums: from adding to an integral (Riemann sums)

**What you need first**
- **Σ_{k=1}^{n}** means "put k = 1, 2, …, n and add". Σ_{k=1}^{3} k² = 1 + 4 + 9.
- **∫₀¹ f(x) dx** is the area under f between 0 and 1.

**The idea.** Cut the piece from 0 to 1 into n strips. Each strip has width **1/n**. The right edges are at 1/n, 2/n, …, n/n, so strip k has height **f(k/n)**. The total area of the strips is

(1/n) Σ_{k=1}^{n} f(k/n).

With more and thinner strips, the steps fit the curve better, and in the limit you get the exact area:

**lim (1/n) Σ f(k/n) = ∫₀¹ f(x) dx**

See it with f = x²: n = 2 gives 0.625, n = 10 gives 0.385, n = 100 gives 0.338, and ∫₀¹ x² dx = 0.333.

**The trap that makes this necessary.** In Σ 1/(n + k) every term goes to 0, so "the sum is 0" looks right. But there are n terms, each about 1/n in size. n × (1/n) isn't 0. The two effects balance, and the integral tells you how.

**The routine**
1. **Pull 1/n out** (often by dividing by n or n²).
2. **Write the rest with k/n only.** If a single n or k is left over, it isn't this type yet.
3. **Translate:** k/n → x, 1/n → dx.
4. **Ends:** the first k/n and the last k/n, as n → ∞.
5. Integrate.

**Example 1 (easy): lim Σ_{k=1}^{n} 1/(n + k)**
1. 1/(n + k) = (1/n)·1/(1 + k/n).
2. f(x) = 1/(1 + x). Ends: 1/n → 0 and n/n = 1.
3. ∫₀¹ dx/(1 + x) = **ln 2** = 0.693. Check: n = 10 gives 0.669 ✓

**Example 2 (a root): lim Σ_{k=1}^{n} 1/√(n² + nk)**
1. √(n² + nk) = n√(1 + k/n), so each term is (1/n)·1/√(1 + k/n).
2. ∫₀¹ (1 + x)^{−1/2} dx = [2√(1 + x)]₀¹ = 2√2 − 2 = **0.828**.

**Example 3 (other ends): lim Σ_{k=1}^{2n} n/(n² + k²)**
1. Each term is (1/n)·1/(1 + (k/n)²).
2. The last k is 2n, so the last k/n is **2**. The strips still have width 1/n.
3. ∫₀² dx/(1 + x²) = tan⁻¹2 = **1.107**.

**Example 4 (a product): lim ((1 + 1/n)(1 + 2/n)…(1 + n/n))^{1/n}**
1. ln turns a product into a sum: ln y = (1/n) Σ ln(1 + k/n).
2. ∫₀¹ ln(1 + x) dx = [(1 + x) ln(1 + x) − x]₀¹ = 2 ln 2 − 1 = 0.386.
3. Undo the ln: e^{2 ln 2 − 1} = **4/e** = 1.472.

**Example 5 (looks the same, but isn't): lim Σ_{k=1}^{n} 1/√(n² + k)**
1. Divide: (1/n)·1/√(1 + k/n²). The letter group is k/n², **not** k/n. So this isn't a Riemann sum.
2. k is at most n, so every term lies between 1/√(n² + n) and 1/√(n² + 1).
3. There are n terms, so the sum lies between n/√(n² + n) and n/√(n² + 1). Both → 1.
4. By squeezing, the limit is **1**.

**Common wrong solution:** in Example 3, using the ends 0 to 1 by habit. That gives π/4 = 0.785.

## Practice 7

1. lim_{z→3i} (z² + 9)/(z − 3i)
2. lim_{z→i} (z⁴ − 1)/(z² + 1)
3. Does lim_{z→0} Re(z)/z exist?
4. Final value of f for F = 12/(s(s + 3)(s + 4))
5. Final value of f for F = (s + 2)/(s(s² + 9))
6. Unity feedback, G = K/(s(s + 2)(s + 4)), K > 0, unit step. For which K does the output settle, and where?
7. xₙ₊₁ = 0.2xₙ + 4, x₀ = 100. Find the limit.
8. xₙ₊₁ = −1.5xₙ + 5, x₀ = 0. Find the limit.
9. xₙ₊₁ = √(12 + xₙ), x₀ = 0. Find the limit.
10. lim_{n→∞} Σ_{k=1}^{n} n²/(n + k)³
11. lim_{n→∞} Σ_{k=1}^{3n} 1/(n + k)

---

# The whole topic on one page

| What you see | First move |
|---|---|
| Normal number after substituting | Finished |
| Number over 0 | Check the sign on both sides |
| 0/0, polynomials | Factor out (x − a) |
| 0/0, roots | Conjugate |
| 0/0, sin, e, ln in products | Box method |
| 0/0, main parts cancel | Series |
| 0/0 or ∞/∞, anything else | L'Hospital, checking each round |
| 0·∞ | Flip one factor |
| ∞ − ∞ | Make one fraction, or conjugate |
| 1^∞ | e^L, with L = lim (f − 1)g |
| 0⁰, ∞⁰ | e^L, with L = lim g·ln f |
| \|x\|, [x], {x} | LHL and RHL |
| Unknown constants | Top must → 0, then compare powers |
| Two variables, 0/0 | Paths to disprove, polar to prove |
| Integral inside | Newton–Leibniz, then L'Hospital |
| Complex z | Only z: factor or L'Hospital. With z̄, \|z\|, Re z: test directions |
| Final value, t → ∞ | Check the poles of sF(s), then put s = 0 |
| Each term from the one before | Put L in both places, then check that it settles |
| Long sum, n → ∞ | Pull out 1/n, write k/n, change to an integral |

---

# Full solutions

Try each question on paper first. Every solution shows the steps, and many also show a check or the usual mistake.

## Practice 1 (Part 1)

**1. lim(x→3) (x² − 9)/(x − 3)**
1. Substitute: 0/0, so rewrite.
2. x² − 9 = (x − 3)(x + 3). Cancel (x − 3), which is allowed because x is only near 3.
3. x + 3 → **6**
- *Common mistake:* writing "0/0, so no limit". 0/0 means "work more".

**2. lim(x→4) |x − 4|/(x − 4)**
1. The inside of the modulus is 0 at 4, so do both sides.
2. Right (x > 4): (x − 4)/(x − 4) = 1. Left (x < 4): −(x − 4)/(x − 4) = −1.
3. 1 ≠ −1: **DNE**
- *Common mistake:* dropping the bars and answering 1.

**3. lim(x→∞) (5x² − x)/(2x² + 7)**
1. ∞/∞. Divide top and bottom by x²: (5 − 1/x)/(2 + 7/x²)
2. 1/x and 7/x² → 0: **5/2**
- *Common mistake:* saying ∞/∞ = 1.

**4. f(x) = x² for x < 2, kx for x ≥ 2. Which k makes the limit exist at 2?**
1. LHL uses x²: 4. RHL uses kx: 2k.
2. 4 = 2k, so **k = 2**
- *Check:* with k = 2 both sides give 4 ✓

**5. lim(x→0) x²·cos(1/x)**
1. cos(1/x) swings, but stays between −1 and 1.
2. So −x² ≤ x²·cos(1/x) ≤ x². Both ends → 0.
3. By the sandwich theorem: **0**
- *Common mistake:* saying DNE because cos(1/x) alone has no limit.

**6. Which are indeterminate: 0/7, ∞ − ∞, 0^∞, 1^∞?**
1. 0/7 = 0, a normal number. 0^∞ = 0, because a tiny number multiplied by itself gets even tinier.
2. **∞ − ∞ and 1^∞** are indeterminate.

## Practice 2A (factoring and rationalising)

**1. lim(x→1) (x² + 4x − 5)/(x − 1)**
1. 1 + 4 − 5 = 0, so 0/0 and (x − 1) is a factor of the top.
2. Two numbers that multiply to −5 and add to 4: 5 and −1. Top = (x − 1)(x + 5).
3. Cancel: x + 5 → **6**

**2. lim(x→3) (x³ − 27)/(x² − 9)**
1. 0/0. Top = (x − 3)(x² + 3x + 9). Bottom = (x − 3)(x + 3).
2. Cancel: (9 + 9 + 9)/(3 + 3) = 27/6 = **9/2**
- *Common mistake:* writing x³ − 27 = (x − 3)³.

**3. lim(x→0) (√(x + 9) − 3)/x**
1. 0/0 with a root. Multiply top and bottom by √(x + 9) + 3.
2. Top: (x + 9) − 9 = x. Cancel x: 1/(√(x + 9) + 3)
3. 1/(3 + 3) = **1/6**

**4. lim(x→∞) (√(x² + 10x) − x)**
1. ∞ − ∞. Multiply and divide by √(x² + 10x) + x. Top: 10x.
2. Divide by x: 10/(√(1 + 10/x) + 1) → 10/2 = **5**
- *Check:* the shortcut b/2 with b = 10 gives 5 ✓

**5. lim(x→0) x²·sin(1/x)**
1. sin(1/x) stays between −1 and 1, and x² → 0.
2. −x² ≤ x²·sin(1/x) ≤ x², so the limit **exists and is 0**

## Practice 2B (modulus and greatest integer)

**1. lim(x→2) |x² − 4|/(x − 2)**
1. |x² − 4| = |x − 2|·|x + 2|. Only x − 2 changes sign at 2.
2. Right: x + 2 → 4. Left: −(x + 2) → −4.
3. **DNE**

**2. lim(x→0) (|x − 3| − 3)/x**
1. Near 0, x − 3 is about −3, negative. So |x − 3| = 3 − x on both sides.
2. Top: 3 − x − 3 = −x. Divide by x: **−1**
- *Common mistake:* seeing a modulus and answering DNE at once. The inside isn't 0 here.

**3. lim(x→−∞) √(4x² + 1)/x**
1. √(4x² + 1) = |x|·√(4 + 1/x²)
2. x is negative, so |x| = −x. The fraction is −√(4 + 1/x²).
3. → −√4 = **−2**
- *Common mistake:* answering +2, from √(x²) = x.

**4. lim(x→0) [1 − x²]**
1. x² is positive on both sides, so 1 − x² is just below 1, like 0.9999.
2. The greatest integer is 0 on both sides: **0**
- *Common mistake:* answering [1] = 1. That is the value at 0, not the limit.

**5. lim(x→2) ([x] + [−x])**
1. Left, x = 1.999: [1.999] = 1 and [−1.999] = −2. Sum −1.
2. Right, x = 2.001: [2.001] = 2 and [−2.001] = −3. Sum −1.
3. Both sides agree: **−1**. The two jumps cancel. (The value at 2 is 0, but the limit doesn't look there.)
- *Common mistake:* saying DNE because [x] alone has no limit at 2.

## Practice 3A (standard limits)

**1. lim(x→0) tan 6x/sin 2x**
1. Give each its own box: (tan 6x)/(6x) → 1 and (sin 2x)/(2x) → 1.
2. What is left: 6x/2x = **3**

**2. lim(x→0) (1 − cos 6x)/x²**
1. The rule is m²/2 with m = 6: 36/2 = **18**
- *Common mistake:* forgetting to square, 6/2 = 3.

**3. lim(x→0) (3ˣ − 1)/sin x**
1. Divide top and bottom by x: (3ˣ − 1)/x → ln 3, and (sin x)/x → 1.
2. **ln 3** ≈ 1.099

**4. lim(x→0) (e^(4x) − 1)/ln(1 + 8x)**
1. Divide both by x: the top → 4, the bottom → 8.
2. **1/2**

**5. lim(x→3) (x⁴ − 81)/(x − 3)**
1. 81 = 3⁴, so use n·aⁿ⁻¹ with n = 4, a = 3.
2. 4 × 27 = **108**

**6. lim(x→0) x/tan⁻¹(5x)**
1. (tan⁻¹5x)/(5x) → 1, so tan⁻¹5x behaves like 5x.
2. x/5x = **1/5**

## Practice 3B (series)

**1. lim(x→0) (eˣ − 1 − x)/x²**
1. eˣ = 1 + x + x²/2. The top is x²/2.
2. **1/2**

**2. lim(x→0) (x − tan⁻¹x)/x³**
1. tan⁻¹x = x − x³/3. The top is x − x + x³/3 = x³/3.
2. **1/3**

**3. lim(x→0) (cos x − 1 + x²/2)/x⁴**
1. The bottom is x⁴, so go up to x⁴: cos x = 1 − x²/2 + x⁴/24.
2. The top is x⁴/24: **1/24**
- *Common mistake:* stopping at x²/2 and answering 0.

**4. lim(x→0) (sin⁻¹x − sin x)/x³**
1. (x + x³/6) − (x − x³/6) = x³/3
2. **1/3**

**5. lim(x→0) [x/tan x]**
1. (tan x)/x = 1 + x²/3, just above 1 on both sides.
2. Upside down, x/tan x is just below 1 on both sides.
3. The greatest integer is **0**

**6. lim(x→0) (e^(3x) − e^(tan 3x))/(3x − tan 3x)**
1. Take out e^(tan 3x): e^(tan 3x)·(e^□ − 1)/□ with □ = 3x − tan 3x → 0.
2. 1 × 1 = **1**

## Practice 4 (L'Hospital, 0·∞, ∞ − ∞)

**1. lim(x→1) (x⁵ − 1)/(x³ − 1)**
1. 0/0. Differentiate each: 5x⁴/(3x²)
2. At 1: **5/3**

**2. lim(x→0) (eˣ − cos x)/sin x**
1. (1 − 1)/0 = 0/0. Differentiate each: (eˣ + sin x)/cos x
2. At 0: (1 + 0)/1 = **1**
- *Common mistake:* the derivative of −cos x is **+**sin x.

**3. lim(x→0⁺) x²·ln x**
1. 0·(−∞). Keep ln on top: ln x/(1/x²), which is −∞/∞.
2. Differentiate each: (1/x)/(−2/x³) = −x²/2
3. **0**

**4. lim(x→∞) x·(e^(1/x) − 1)**
1. ∞·0. Put t = 1/x, so t → 0: (eᵗ − 1)/t
2. **1**

**5. lim(x→0) (1/ln(1 + x) − 1/x)**
1. ∞ − ∞. One fraction: (x − ln(1 + x))/(x·ln(1 + x))
2. Top by series: x²/2. Bottom: ln(1 + x) is a factor, so replace it by x: x².
3. **1/2**

**6. lim(x→∞) (2x + cos x)/x**
1. ∞/∞, so L'Hospital may be tried: (2 − sin x)/1. It swings, so it tells you nothing.
2. Go back and divide by x: 2 + (cos x)/x → 2 + 0 = **2**
- *Common mistake:* writing DNE because the L'Hospital result swings.

## Practice 5 (power forms)

**1. lim(x→0) (1 + 3x)^(2/x)**
1. Base → 1, power → ±∞: 1^∞.
2. L = 3x·(2/x) = 6: **e⁶**

**2. lim(x→∞) ((x + 5)/(x + 2))ˣ**
1. Base → 1, power → ∞.
2. Base − 1 = [(x + 5) − (x + 2)]/(x + 2) = 3/(x + 2)
3. L = 3x/(x + 2) → 3: **e³**

**3. lim(x→0) (cos 2x)^(1/x²)**
1. Base → 1, power → ∞.
2. L = (cos 2x − 1)/x² = −(2²/2) = −2: **e⁻²**
- *Common mistake:* losing the minus sign. The base is below 1, so the answer must be below 1.

**4. lim(x→0⁺) (sin x)ˣ**
1. 0⁰, so use ln: ln y = x·ln(sin x)
2. sin x = x·(sin x)/x, so ln(sin x) = ln x + ln((sin x)/x). Then x·ln(sin x) = x·ln x + x·(something → 0) → 0.
3. e⁰ = **1**

**5. lim(x→∞) ((2x + 1)/(3x + 4))ˣ**
1. The base → 2/3, not 1. So the e^L shortcut isn't allowed.
2. 2/3 multiplied by itself a huge number of times: **0**

**6. lim(x→0) ((2ˣ + 8ˣ)/2)^(1/x)**
1. Base → 1, power → ±∞.
2. L = (ln 2 + ln 8)/2 = ½·ln 16
3. e^(½ ln 16) = √16 = **4**

## Practice 6 (constants, two variables, integrals)

**1. lim(x→1) (x² + ax + b)/(x − 1) = 5**
1. The bottom → 0 and the answer is finite, so the top is 0 at 1: 1 + a + b = 0
2. L'Hospital: 2x + a → 2 + a = 5, so **a = 3**
3. b = −1 − 3 = **−4**
- *Check:* x² + 3x − 4 = (x − 1)(x + 4) → 5 ✓

**2. lim(x→0) (a·eˣ − b)/x = 3**
1. The top must be 0 at 0: a − b = 0
2. Then a(eˣ − 1)/x → a = 3. So **a = 3, b = 3**

**3. Does lim (x² − y²)/(x² + y²) exist at (0, 0)?**
1. Along the x-axis (y = 0): x²/x² = 1
2. Along the y-axis (x = 0): −y²/y² = −1
3. They differ: **no, DNE**

**4. Does lim x³/(x² + y²) exist at (0, 0)?**
1. Top has power 3, bottom 2, so expect 0. Now prove it.
2. Polar: r³cos³θ/r² = r·cos³θ. Its size is at most r → 0, for every direction.
3. **Yes, the limit is 0**

**5. lim(x→0) (∫₀ˣ sin(t²) dt)/x³**
1. 0/0, because there is no area at x = 0.
2. Differentiate each: sin(x²)/(3x²)
3. The box x² → 0: **1/3**

**6. d/dx ∫ from x to x³ of ln t dt, for x > 0**
1. Top end: ln(x³)·3x² = 9x²·ln x
2. Bottom end: ln x·1
3. **(9x² − 1)·ln x**
- *Common mistake:* forgetting the 3x² from the moving top end.

**Test question. lim(x→0) (x − sin x)/(1 − cos x)** (this is GATE ME 2014 Set 1, Q.2)
1. 0/0. Series: top x³/6, bottom x²/2.
2. The ratio is x/3 → **0**
- *Check by L'Hospital:* (1 − cos x)/sin x is 0/0 again, then sin x/cos x → 0 ✓

## Practice 7 (complex z, final value, sequences, sums)

**1.** *Type:* 0/0, only z. *Method:* factor.
1. z² + 9 = (z − 3i)(z + 3i). Cancel.
2. z + 3i at 3i: **6i**.
3. *Check:* L'Hospital gives 2z = 6i ✓ *Common mistake:* writing z² + 9 = (z + 3)(z − 3), which is z² − 9.

**2.** *Type:* 0/0, because i⁴ = 1 and i² = −1. *Method:* factor.
1. z⁴ − 1 = (z² + 1)(z² − 1). Cancel z² + 1.
2. z² − 1 at i: −1 − 1 = **−2**.
3. *Check:* L'Hospital: 4z³/(2z) = 2z² = −2 ✓ *Common mistake:* taking i² = 1, which gives 0.

**3.** *Type:* Re(z) appears, so test directions.
1. Real axis, z = x: x/x = 1.
2. Imaginary axis, z = iy: Re(z) = 0, so 0.
3. They differ: **the limit does not exist**. *Common mistake:* testing only the real axis and answering 1.

**4.** *Type:* final value. *Method:* the routine.
1. sF = 12/((s + 3)(s + 4)). Poles −3, −4 ✓
2. s = 0: 12/12 = **1**.
3. *Check:* f = 1 − 4e^{−3t} + 3e^{−4t} → 1, and f(0) = 0 ✓ *Common mistake:* saying it isn't allowed because F has a pole at 0. That one cancels.

**5.** *Type:* final value, with a trap.
1. sF = (s + 2)/(s² + 9). At s = 0 it is 2/9.
2. Poles ±3j: the real part is 0, so f swings for ever. **No final value.**
3. *Common mistake:* answering 2/9. That is only the middle level that f swings around.

**6.** *Type:* final value with a letter. *Method:* poles first.
1. sY = K/(s(s + 2)(s + 4) + K). Bottom: s³ + 6s² + 8s + K.
2. It settles when ab > c: 6 × 8 = 48 > K. So **0 < K < 48**.
3. For those K, s = 0 gives K/K = **1**. The output reaches the input and the error is 0.
4. At K = 48 it swings, and above 48 it grows. *Common mistake:* answering "1 for every K".

**7.** *Type:* straight-line recursion.
1. L = 0.2L + 4, so 0.8L = 4 and L = 5.
2. r = 0.2, between −1 and 1 ✓ The limit is **5**.
3. *Check:* 100, 24, 8.8, 5.76, 5.15 ✓ *Common mistake:* thinking that the start 100 changes the limit.

**8.** *Type:* the same, with a trap.
1. L = −1.5L + 5 gives L = 2.
2. r = −1.5 is outside −1 to 1. Terms: 0, 5, −2.5, 8.75, −8.125. The swings grow, so there is **no limit**.
3. *Common mistake:* answering 2 without looking at r.

**9.** *Type:* recursion with a root.
1. L² = 12 + L, so (L − 4)(L + 3) = 0 and L = 4 or −3.
2. The terms are never negative: **4**.
3. *Check:* 0, 3.464, 3.932, 3.991 ✓

**10.** *Type:* long sum.
1. n²/(n + k)³ = n²/(n³(1 + k/n)³) = (1/n)·1/(1 + k/n)³.
2. ∫₀¹ (1 + x)^{−3} dx = [−1/(2(1 + x)²)]₀¹ = −1/8 + 1/2 = **3/8**.
3. *Check:* n = 100 gives 0.3706 ✓ *Common mistake:* saying 0 because each term → 0.

**11.** *Type:* long sum with other ends.
1. Each term is (1/n)·1/(1 + k/n). The last k/n is 3n/n = 3.
2. ∫₀³ dx/(1 + x) = ln 4 = **1.386**.
3. *Common mistake:* using 0 to 1, which gives ln 2.
