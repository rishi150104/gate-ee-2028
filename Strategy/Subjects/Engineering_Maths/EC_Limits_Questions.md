# Limits: GATE EC PYQs (2007-2026)

Every question about limits found in the 21 GATE EC papers (2007-2026), with options as printed. Answers are not included.
Found by searching the OCR text in `ocr_text/EC/`, then checked against the PDF pages in `EC/`.

## A. Calculus limits (Engineering Mathematics)

### EC 2007, Q.4 (1 mark)
$$\lim_{\theta \to 0} \frac{\sin(\theta/2)}{\theta} \text{ is}$$
- (A) 0.5
- (B) 1
- (C) 2
- (D) not defined

### EC 2014 Set 2, Q.4 (1 mark)
The value of
$$\lim_{x \to \infty} \left(1 + \frac{1}{x}\right)^{x}$$
is
- (A) ln 2
- (B) 1.0
- (C) e
- (D) ∞

## B. Limits as t → ∞ (Signals & Systems, Control Systems)

### EC 2010, Q.31 (2 marks)
Given $f(t) = \mathcal{L}^{-1}\left[\dfrac{3s+1}{s^3 + 4s^2 + (K-3)s}\right]$. If $\lim_{t \to \infty} f(t) = 1$, then the value of $K$ is
- (A) 1
- (B) 2
- (C) 3
- (D) 4

### EC 2017 Set 2, Q.19 (1 mark, numerical)
Consider the state space realization
$$\begin{bmatrix}\dot{x}_1(t)\\ \dot{x}_2(t)\end{bmatrix} = \begin{bmatrix}0 & 0\\ 0 & -9\end{bmatrix}\begin{bmatrix}x_1(t)\\ x_2(t)\end{bmatrix} + \begin{bmatrix}0\\ 45\end{bmatrix}u(t), \quad \begin{bmatrix}x_1(0)\\ x_2(0)\end{bmatrix} = \begin{bmatrix}0\\ 0\end{bmatrix},$$
where $u(t)$ denotes the unit step function. The value of $\lim_{t \to \infty} \left|\sqrt{x_1^2(t) + x_2^2(t)}\right|$ is ______.

### EC 2017 Set 2, Q.34 (2 marks, numerical)
The transfer function of a causal LTI system is $H(s) = 1/s$. If the input to the system is $x(t) = [\sin(t)/\pi t]\,u(t)$, where $u(t)$ is a unit step function, the system output $y(t)$ as $t \to \infty$ is ______.

### EC 2022, Q.33 (2 marks, numerical)
Let $x_1(t) = e^{-t}u(t)$ and $x_2(t) = u(t) - u(t-2)$, where $u(\cdot)$ denotes the unit step function.
If $y(t)$ denotes the convolution of $x_1(t)$ and $x_2(t)$, then $\lim_{t \to \infty} y(t)$ = ______ (rounded off to one decimal place).

### EC 2024, Q.13 (1 mark)
In the feedback control system shown below, $G(s) = \dfrac{6}{s(s+1)(s+2)}$.

`R(s) → (+) → E(s) → [G(s)] → Y(s)`, with unity negative feedback from Y(s) to the summing junction.

$R(s), Y(s)$ and $E(s)$ are the Laplace transforms of $r(t), y(t)$ and $e(t)$, respectively. If the input $r(t)$ is a unit step function, then ______.
- (A) $\lim_{t \to \infty} e(t) = 0$
- (B) $\lim_{t \to \infty} e(t) = \dfrac{1}{3}$
- (C) $\lim_{t \to \infty} e(t) = \dfrac{1}{4}$
- (D) $\lim_{t \to \infty} e(t)$ does not exist, $e(t)$ is oscillatory
