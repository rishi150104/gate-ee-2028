# GATE practice problems: Maxima and minima (100 questions)

Easy to hard. Answers with a one-line method are at the end: **try first, then check**.

**Full worked solutions** for all 100 questions are in the last part, `# Full solutions`. Read them only after trying.

This set covers: turning points, largest and smallest values on an interval, increasing/decreasing and inflection, word problems, two variables, least squares, and maxima inside EE subjects.

| Level | Questions | GATE PYQs | Adapted from a PYQ | New |
|---|---|---|---|---|
| Level 1: Basic | 1-15 | 7 | 0 | 8 |
| Level 2: Easy to medium | 16-40 | 14 | 0 | 11 |
| Level 3: GATE level | 41-80 | 19 | 0 | 21 |
| Level 4: Mixed test | 81-100 | 10 | 0 | 10 |
| **Total** | 100 | **50** | **0** | **50** |

**About the past questions:** the 50 here were chosen from the 83 in `Maxima_Minima_Questions.md`; the rest are there for extra practice. None of the 50 new questions repeats the 25 in the guide.

**The most important habit:** before you write anything, say **which type it is, which method you will use, and roughly how big the answer should be.** Changing the question (complete the square, rename, take $\ln$...) is only one of the steps, and many questions don't need it. Each method starts with the move or section of `GATE_Maxima_Minima_Complete_Guide.md` that it uses, so you can go straight there when stuck.

**How to use it**
1. Do about 10 a day, in order, with written working.
2. Wrong or stuck for 5 minutes? Mark it, read the method, and redo it the next day without looking.
3. Take Level 4 in one sitting. **17 out of 20 or more** means the topic is done. Repeat your wrong ones after 3 weeks.

MCQ = one correct option. MSQ = one or more correct. NAT = type a number.
Calculated answers were checked by computer. For theory questions the key counter-examples were tested, and the reasoning is given.
All 100 questions were then solved a second time by a separate solver who could not see this key; every answer agreed.

---

## Level 1: Basic

15 questions. Aim: under 1 minute each, all correct.

**1.** The minimum value of $x^2-6x+11$ is ______. *(New; 1 mark, NAT)*

**2.** The optimum value of the function $f(x)=x^2-4x+2$ is *(CE 2016 Set 2, Q.2; 1 mark, MCQ)*

(A) 2 (maximum) &emsp; (B) 2 (minimum) &emsp; (C) −2 (maximum) &emsp; (D) −2 (minimum)

**3.** The minimum value of function $y=x^2$ in the interval $[1,5]$ is *(ME 2007, Q.1; 1 mark, MCQ)*

(A) $0$ &emsp; (B) $1$ &emsp; (C) $25$ &emsp; (D) undefined

**4.** The maximum value of $7+4x-x^2$ is ______. *(New; 1 mark, NAT)*

**5.** The maximum value of $x^2$ on the interval $[-3,2]$ is ______. *(New; 1 mark, NAT)*

**6.** At the point $x=0$, the function $f(x)=x^3$ has *(CE 2018 Set 1, Q.3; 1 mark, MCQ)*

(A) local maximum &emsp; (B) local minimum &emsp; (C) both local maximum and minimum &emsp; (D) neither local maximum nor local minimum

**7.** At $x=0$, the function $f(x)=x^3+1$ has *(ME 2012, Q.24; 1 mark, MCQ)*

(A) a maximum value &emsp; (B) a minimum value &emsp; (C) a singularity &emsp; (D) a point of inflection

**8.** $f'(4)=0$ and $f''(4)=-3$. At $x=4$, $f$ has *(New; 1 mark, MCQ)*

(A) a local minimum &emsp; (B) an inflection point &emsp; (C) a local maximum &emsp; (D) nothing that can be decided

**9.** While minimizing the function $f(x)$, necessary and sufficient conditions for a point, $x_0$ to be a minima are: *(CE 2015 Set 2, Q.11; 1 mark, MCQ)*

(A) $f'(x_0)>0$ and $f''(x_0)=0$ &emsp; (B) $f'(x_0)<0$ and $f''(x_0)=0$ &emsp; (C) $f'(x_0)=0$ and $f''(x_0)<0$ &emsp; (D) $f'(x_0)=0$ and $f''(x_0)>0$

**10.** At $x=0$, the function $f(x)=\vert x\vert$ has *(ME 2015 Set 2, Q.12; 1 mark, MCQ)*

(A) a minimum &emsp; (B) a maximum &emsp; (C) a point of inflexion &emsp; (D) neither a maximum nor minimum

**11.** The function $10-\vert x+3\vert$ has its maximum at $x=$ ______. *(New; 1 mark, NAT)*

**12.** $f'(x)=(x-2)(x-5)$ for all real $x$. $f$ has a local maximum at $x=$ *(New; 1 mark, MCQ)*

(A) $2$ &emsp; (B) $5$ &emsp; (C) $\frac{7}{2}$ &emsp; (D) $7$

**13.** The function $f(x)=2x-x^2+3$ has *(EE 2011, Q.27; 2 marks, MCQ)*

(A) a maxima at $x=1$ and a minima at $x=5$ &emsp; (B) a maxima at $x=1$ and a minima at $x=-5$ &emsp; (C) only a maxima at $x=1$ &emsp; (D) only a minima at $x=1$

**14.** For $x>0$, the minimum value of $x+\dfrac{16}x$ is *(New; 1 mark, MCQ)*

(A) $4$ &emsp; (B) $8$ &emsp; (C) $16$ &emsp; (D) $17$

**15.** The maximum value of $3\sin x+4\cos x$ is ______. *(New; 1 mark, NAT)*


---

## Level 2: Easy to medium

25 questions, one idea each. Aim: under 2 minutes each.

**16.** Consider the function $f(x)=-x^2+10x+100$. The minimum value of the function in the interval $[5,10]$ is ______. *(IN 2021, Q.23; 1 mark, NAT)*

**17.** Consider the function $y=x^2-6x+9$. The maximum value of $y$ obtained when $x$ varies over the interval 2 to 5 is *(IN 2008, Q.23; 2 marks, MCQ)*

(A) $1$ &emsp; (B) $3$ &emsp; (C) $4$ &emsp; (D) $9$

**18.** The maximum value of $x^3-6x^2+9x+2$ on $[0,5]$ is ______. *(New; 2 marks, NAT)*

**19.** Consider the function $f(x)=x^2-x-2$. The maximum value of $f(x)$ in the closed interval $[-4,4]$ is *(EC 2007, Q.22; 2 marks, MCQ)*

(A) $18$ &emsp; (B) $10$ &emsp; (C) $-\frac{9}{4}$ &emsp; (D) indeterminate

**20.** For real values of $x$, the minimum value of the function $f(x)=\exp(x)+\exp(-x)$ is *(EC 2008, Q.4; 1 mark, MCQ)*

(A) $2$ &emsp; (B) $1$ &emsp; (C) $\frac{1}{2}$ &emsp; (D) $0$

**21.** $x$ and $y$ are positive and $xy=36$. The minimum value of $x+4y$ is *(New; 1 mark, MCQ)*

(A) $12$ &emsp; (B) $36$ &emsp; (C) $30$ &emsp; (D) $24$

**22.** The variable cost $(V)$ of manufacturing a product varies according to the equation $V=4q$, where $q$ is the quantity produced. The fixed cost $(F)$ of production of same product reduces with $q$ according to the equation $F=\frac{100}q$. How many units should be produced to minimize the total cost $(V+F)$? *(CE 2011, Q.65 (Aptitude; also in CH and ME); 2 marks, MCQ)*

(A) $5$ &emsp; (B) $4$ &emsp; (C) $7$ &emsp; (D) $6$

**23.** The cost function for a product in a firm is given by $5q^2$, where $q$ is the amount of production. The firm can sell the product at a market price of ₹50 per unit. The number of units to be produced by the firm such that the profit is maximized is *(CE 2012, Q.57 (Aptitude; also in CH and ME); 1 mark, MCQ)*

(A) $5$ &emsp; (B) $10$ &emsp; (C) $15$ &emsp; (D) $25$

**24.** The minimum value of $9^x-6\cdot3^x+11$ for real $x$ is ______. *(New; 1 mark, NAT)*

**25.** Let $f(x)=xe^{-x}$. The maximum value of the function in the interval $(0,\infty)$ is *(EE 2014 Set 1, Q.2; 1 mark, MCQ)*

(A) $e^{-1}$ &emsp; (B) $e$ &emsp; (C) $1-e^{-1}$ &emsp; (D) $1+e^{-1}$

**26.** The value of $x$ at which $x^2e^{-4x}$ ($x>0$) is maximum is ______. *(New; 1 mark, NAT)*

**27.** Minimum of the real valued function $f(x)=(x-1)^{2/3}$ occurs at $x$ equal to *(EE 2014 Set 2, Q.3; 1 mark, MCQ)*

(A) $-\infty$ &emsp; (B) $0$ &emsp; (C) $1$ &emsp; (D) $\infty$

**28.** Consider a function $f(x)=1-|x|$ on $-1\le x\le1$. The value of $x$ at which the function attains a maximum, and the maximum value of the function are: *(EE 2015 Set 2, Q.5 (Aptitude); 1 mark, MCQ)*

(A) 0, −1 &emsp; (B) −1, 0 &emsp; (C) 0, 1 &emsp; (D) −1, 2

**29.** The minimum value of $\vert x-2\vert+\vert x-7\vert$ is ______. *(New; 1 mark, NAT)*

**30.** The maximum value of $\dfrac1{x^2-4x+9}$ is ______ (one decimal place). *(New; 1 mark, NAT)*

**31.** For $x>0$, the maximum value of $\dfrac x{x^2+x+4}$ is *(New; 2 marks, MCQ)*

(A) $\frac{1}{4}$ &emsp; (B) $\frac{1}{5}$ &emsp; (C) $\frac{1}{6}$ &emsp; (D) $\frac{1}{3}$

**32.** A political party orders an arch for the entrance to the ground in which the annual convention is being held. The profile of the arch follows the equation $y=2x-0.1x^2$ where $y$ is the height of the arch in meters. The maximum possible height of the arch is *(CE 2012, Q.61 (Aptitude; also in CH and ME); 2 marks, MCQ)*

(A) 8 meters &emsp; (B) 10 meters &emsp; (C) 12 meters &emsp; (D) 14 meters

**33.** The smallest perimeter that a rectangle with area of 4 square units can have is ______ units. (Answer in integer) *(ME 2023, Q.48; 2 marks, NAT)*

**34.** The largest possible area (in m²) of a rectangle whose perimeter is 20 m is ______. *(New; 1 mark, NAT)*

**35.** The perimeters of a circle, a square and an equilateral triangle are equal. Which one of the following statements is true? *(ME 2018 Set 2, Q.4 (Aptitude); 1 mark, MCQ)*

- (A) The circle has the largest area.
- (B) The square has the largest area.
- (C) The equilateral triangle has the largest area.
- (D) All the three shapes have the same area.

**36.** The largest interval on which $f(x)=x^3-3x^2-9x+5$ is decreasing is *(New; 1 mark, MCQ)*

(A) $(-3,1)$ &emsp; (B) $(1,3)$ &emsp; (C) $(-1,3)$ &emsp; (D) $(-\infty,-1)$

**37.** The curve $y=x^3-6x^2+5$ has its point of inflection at $x=$ ______. *(New; 1 mark, NAT)*

**38.** For $0\le x\le2\pi$, $\sin x$ and $\cos x$ are both decreasing functions in the interval ______. *(CH 2018, Q.3 (Aptitude); 1 mark, MCQ)*

(A) $(0,\frac\pi2)$ &emsp; (B) $(\frac\pi2,\pi)$ &emsp; (C) $(\pi,\frac{3\pi}2)$ &emsp; (D) $(\frac{3\pi}2,2\pi)$

**39.** If $f(x)$ is a real and continuous function of $x$, the Taylor series expansion of $f(x)$ about its minima will NEVER have a term containing *(CH 2014, Q.4; 1 mark, MCQ)*

(A) first derivative &emsp; (B) second derivative &emsp; (C) third derivative &emsp; (D) any higher derivative

**40.** The minimum value of $x^2+y^2-4x+6y+15$ is *(New; 2 marks, MCQ)*

(A) $2$ &emsp; (B) $15$ &emsp; (C) $-13$ &emsp; (D) $13$


---

## Level 3: GATE level

40 questions. Aim: 2 to 3 minutes for 1 mark, 4 to 5 for 2 marks.

**41.** The minimum value of the function $f(x)=x^3-3x^2-24x+100$ in the interval $[-3,3]$ is *(EE 2014 Set 2, Q.28; 2 marks, MCQ)*

(A) $20$ &emsp; (B) $28$ &emsp; (C) $16$ &emsp; (D) $32$

**42.** Let $f(x)=3x^3-7x^2+5x+6$. The maximum value of $f(x)$ over the interval $[0,2]$ is ______ (up to 1 decimal place). *(EE 2018, Q.43; 2 marks, NAT)*

**43.** The maximum value of $x\sqrt{8-x^2}$ is ______. *(New; 2 marks, NAT)*

**44.** The minimum value of the function $f(x)=\frac13x(x^2-3)$ in the interval $-100\le x\le100$ occurs at $x=$ ______. *(EC 2017 Set 2, Q.30; 2 marks, NAT)*

**45.** The function $f(x)=8\log_ex-x^2+3$ attains its minimum over the interval $[1,e]$ at $x=$ ______. (Here $\log_ex$ is the natural logarithm of $x$.) *(EC 2022, Q.36; 2 marks, MCQ)*

(A) $2$ &emsp; (B) $1$ &emsp; (C) $e$ &emsp; (D) $\frac{1+e}2$

**46.** Let $F(x)=\displaystyle\int_0^x(t-1)(t-4)\thinspace dt$. The local maximum value of $F$ is ______ (round off to 2 decimal places). *(New; 2 marks, NAT)*

**47.** The largest slope of the curve $y=-x^3+6x^2+2x$ is ______. *(New; 2 marks, NAT)*

**48.** If $e^y=x^{1/x}$, then $y$ has a *(EC 2010, Q.26; 2 marks, MCQ)*

(A) maximum at $x=e$ &emsp; (B) minimum at $x=e$ &emsp; (C) maximum at $x=e^{-1}$ &emsp; (D) minimum at $x=e^{-1}$

**49.** The maximum value of $\dfrac{\ln x}{x^2}$ for $x>0$ is *(New; 2 marks, MCQ)*

(A) $e^{-1}$ &emsp; (B) $\frac{2}{e}$ &emsp; (C) $\frac{1}{2 e}$ &emsp; (D) $e^{-2}$

**50.** The minimum value of $x^{2x}$ for $x>0$ is *(New; 2 marks, MCQ)*

(A) $e^{- \frac{2}{e}}$ &emsp; (B) $e^{- \frac{1}{e}}$ &emsp; (C) $e^{\frac{2}{e}}$ &emsp; (D) $e^{-1}$

**51.** For $0\le t<\infty$, the maximum value of the function $f(t)=e^{-t}-2e^{-2t}$ occurs at *(EC 2014 Set 2, Q.3; 1 mark, MCQ)*

(A) $t=\log_e4$ &emsp; (B) $t=\log_e2$ &emsp; (C) $t=0$ &emsp; (D) $t=\log_e8$

**52.** The minimum value of $\dfrac{x^2+5}{\sqrt{x^2+4}}$ for real $x$ is *(New; 2 marks, MCQ)*

(A) $2$ &emsp; (B) $\frac{5}{2}$ &emsp; (C) $\sqrt{5}$ &emsp; (D) $3$

**53.** For real $x$, the maximum value of $\dfrac{e^{\sin x}}{e^{\cos x}}$ is *(IN 2007, Q.23; 2 marks, MCQ)*

(A) $1$ &emsp; (B) $e$ &emsp; (C) $e^{\sqrt{2}}$ &emsp; (D) $\infty$

**54.** The maximum value of the solution $y(t)$ of the differential equation $y(t)+\ddot y(t)=0$ with initial conditions $\dot y(0)=1$ and $y(0)=1$, for $t\ge0$ is *(IN 2013, Q.37; 2 marks, MCQ)*

(A) $1$ &emsp; (B) $2$ &emsp; (C) $\pi$ &emsp; (D) $\sqrt{2}$

**55.** The maximum value of $6\sin x\cos x+8\cos^2x$ is ______. *(New; 2 marks, NAT)*

**56.** The maximum value of the determinant among all $2\times2$ real symmetric matrices with trace 14 is ______. *(EC 2014 Set 2, Q.28; 2 marks, NAT)*

**57.** $x$ and $y$ are positive and $x+y=5$. The maximum value of $x^3y^2$ is ______. *(New; 2 marks, NAT)*

**58.** The minimum value of $x^2+y^2+z^2$ when $x+2y+2z=9$ is ______. *(New; 2 marks, NAT)*

**59.** The maximum value of $3x+4y$ on the circle $x^2+y^2=4$ is ______. *(New; 2 marks, NAT)*

**60.** The maximum area (in square units) of a rectangle whose vertices lie on the ellipse $x^2+4y^2=1$ is ______. *(EC 2015 Set 1, Q.39; 2 marks, NAT)*

**61.** For a right angled triangle, if the sum of the lengths of the hypotenuse and a side is kept constant, in order to have maximum area of the triangle, the angle between the hypotenuse and the side is *(EC 2014 Set 4, Q.29; 2 marks, MCQ)*

(A) $12^\circ$ &emsp; (B) $36^\circ$ &emsp; (C) $60^\circ$ &emsp; (D) $45^\circ$

**62.** The shortest distance from the point $(0,3)$ to the curve $y=x^2$ is *(New; 2 marks, MCQ)*

(A) $3$ &emsp; (B) $\sqrt{3}$ &emsp; (C) $\frac{11}{4}$ &emsp; (D) $\frac{\sqrt{11}}{2}$

**63.** A closed cylindrical can must hold a volume of $16\pi$ cm³. The radius (in cm) that needs the least metal is ______. *(New; 2 marks, NAT)*

**64.** Consider the real-valued function $g(x)=\max\lbrace(x-2)^2,\ -2x+7\rbrace$, where $x\in(-\infty,\infty)$. The minimum value attained by $g(x)$ is ______ (rounded off to one decimal place). *(IN 2023, Q.57; 2 marks, NAT)*

**65.** The maximum value of $\min\lbrace2x,\ 3-x^2\rbrace$ over all real $x$ is ______. *(New; 2 marks, NAT)*

**66.** Given a function $f(x,y)=4x^2+6y^2-8x-4y+8$. The optimal value of $f(x,y)$ *(CE 2010, Q.31; 2 marks, MCQ)*

(A) is a minimum equal to 10/3 &emsp; (B) is a maximum equal to 10/3 &emsp; (C) is a minimum equal to 8/3 &emsp; (D) is a maximum equal to 8/3

**67.** The distance between the origin and the point nearest to it on the surface $z^2=1+xy$ is *(ME 2009, Q.24; 2 marks, MCQ)*

(A) $1$ &emsp; (B) $\frac{\sqrt{3}}{2}$ &emsp; (C) $\sqrt{3}$ &emsp; (D) $2$

**68.** For $f(x,y)=x^3-3x+y^2$, the point $(-1,0)$ is *(New; 2 marks, MCQ)*

(A) a local minimum &emsp; (B) a local maximum &emsp; (C) not a critical point &emsp; (D) a saddle point

**69.** A scalar valued function is defined as $f(\mathbf x)=\mathbf x^T\mathbf A\mathbf x+\mathbf b^T\mathbf x+c$, where $\mathbf A$ is a symmetric positive definite matrix with dimension $n\times n$; $\mathbf b$ and $\mathbf x$ are vectors of dimension $n\times1$. The minimum value of $f(\mathbf x)$ will occur when $\mathbf x$ equals *(IN 2014, Q.26; 2 marks, MCQ)*

(A) $(\mathbf A^T\mathbf A)^{-1}\mathbf b$ &emsp; (B) $-(\mathbf A^T\mathbf A)^{-1}\mathbf b$ &emsp; (C) $-\frac{\mathbf A^{-1}\mathbf b}2$ &emsp; (D) $\frac{\mathbf A^{-1}\mathbf b}2$

**70.** There is no value of $x$ that can simultaneously satisfy both the given equations. Therefore, find the 'least squares error' solution to the two equations, i.e., find the value of $x$ that minimizes the sum of squares of the errors in the two equations. ______ $\quad2x=3,\quad4x=1$ *(CE 2013, Q.1; 1 mark, NAT)*

**71.** The value of $c$ that minimizes $(2-c)^2+(3-c)^2+(7-c)^2+(8-c)^2$ is ______. *(New; 1 mark, NAT)*

**72.** Let $f(x)$ be a real-valued function such that $f'(x_0)=0$ for some $x_0\in(0,1)$, and $f''(x)>0$ for all $x\in(0,1)$. Then $f(x)$ has *(EE 2021, Q.3; 1 mark, MCQ)*

(A) no local minimum in $(0,1)$ &emsp; (B) one local maximum in $(0,1)$ &emsp; (C) exactly one local minimum in $(0,1)$ &emsp; (D) two distinct local minima in $(0,1)$

**73.** Consider the polynomial $f(x)=x^3-6x^2+11x-6$ on the domain $S$ given by $1\le x\le3$. The first and second derivatives are $f'(x)$ and $f''(x)$. Consider the following statements:<br>I. The given polynomial is zero at the boundary points $x=1$ and $x=3$.<br>II. There exists one local maxima of $f(x)$ within the domain $S$.<br>III. The second derivative $f''(x)>0$ throughout the domain $S$.<br>IV. There exists one local minima of $f(x)$ within the domain $S$.<br>The correct option is: (Note: Count only the turning points inside the interval, not its ends.) *(CE 2022 Set 2, Q.36; 2 marks, MCQ)*

(A) Only statements I, II and III are correct. &emsp; (B) Only statements I, II and IV are correct. &emsp; (C) Only statements I and IV are correct. &emsp; (D) Only statements II and IV are correct.

**74.** Let $f(x)=x^4-4x^3+10$. Which statements are true? *(New; 2 marks, MSQ)*

- (A) $f$ has a local minimum at $x=3$
- (B) $f$ has a local maximum at $x=0$
- (C) $f$ has points of inflection at $x=0$ and $x=2$
- (D) the smallest value of $f$ is $-17$

**75.** $f$ has derivatives of every order, $f'(c)=0$ and $f''(c)=0$. Which statements are true? *(New; 1 mark, MSQ)*

- (A) $f$ must have a point of inflection at $c$
- (B) $f$ may have a local minimum at $c$
- (C) $f$ may have a local maximum at $c$
- (D) $f$ may have neither a maximum nor a minimum at $c$

**76.** $f(x)=x^3+ax^2+bx$ has turning points at $x=1$ and $x=3$. The value of $a+b$ is ______. *(New; 2 marks, NAT)*

**77.** The number of integers $k$ for which $x^3-3x=k$ has three different real roots is ______. *(New; 2 marks, NAT)*

**78.** The maximum value of $a$ such that the matrix $\begin{bmatrix}-3&0&-2\cr1&-1&0\cr0&a&-2\end{bmatrix}$ has three linearly independent real eigenvectors is (Note: Strictly, at the answer itself two eigenvalues join, so the value is a limit that is not quite reached. Choose the limiting value.) *(EE 2015 Set 1, Q.36; 2 marks, MCQ)*

(A) $\frac2{3\sqrt3}$ &emsp; (B) $\frac1{3\sqrt3}$ &emsp; (C) $\frac{1+2\sqrt3}{3\sqrt3}$ &emsp; (D) $\frac{1+\sqrt3}{3\sqrt3}$

**79.** A 12 V DC source has an internal resistance of 3 Ω. The maximum power (in W) it can deliver to a load resistor is ______. *(New; 1 mark, NAT)*

**80.** Two generators have costs $C_1=0.1P_1^2+20P_1$ and $C_2=0.05P_2^2+26P_2$ (Rs./h, with $P$ in MW). They share a load of 300 MW and there are no losses. For the least total cost, $P_1$ (in MW) is ______. *(New; 2 marks, NAT)*


---

## Level 4: Mixed test

20 questions, 45 minutes, no notes, GATE calculator only. Sources are hidden until the answer key.

**81.** The minimum value of $x^2+xy+y^2-3x$ is ______. *(2 marks, NAT)*

**82.** The maximum value of $8xy$ when $x^2+4y^2=4$ is *(2 marks, MCQ)*

(A) $4$ &emsp; (B) $16$ &emsp; (C) $2$ &emsp; (D) $8$

**83.** The maximum value of $4\sin x-\cos2x$ is ______. *(2 marks, NAT)*

**84.** An induction motor has rotor resistance 0.04 Ω and standstill rotor reactance 0.2 Ω per phase. Neglecting the stator impedance, the slip at maximum torque is ______ (one decimal place). *(1 mark, NAT)*

**85.** The maximum value of the function $f(x)=\ln(1+x)-x$ (where $x>-1$) occurs at $x=$ ______. *(1 mark, NAT)*

**86.** A wire of length 340 mm is to be cut into two parts. One of the parts is to be made into a square and the other into a rectangle where sides are in the ratio of 1:2. What is the length of the side of the square (in mm) such that the combined area of the square and the rectangle is a MINIMUM? *(2 marks, MCQ)*

(A) $30$ &emsp; (B) $40$ &emsp; (C) $120$ &emsp; (D) $180$

**87.** $f'(x)>0$ and $g'(x)<0$ for all real $x$. Then $h(x)=f(g(x))$ is *(1 mark, MCQ)*

- (A) always increasing
- (B) constant
- (C) always decreasing
- (D) increasing or decreasing, depending on $f$ and $g$

**88.** Consider the function $f:\mathbb{R}\to\mathbb{R}$, defined as $f(x)=2x^3-3x^2-12x+1$. Which of the following statements is/are correct? *(1 mark, MSQ)*

(A) $f$ has no global maximizer &emsp; (B) $f$ has no global minimizer &emsp; (C) $x=-1$ is a local minimizer of $f$ &emsp; (D) $x=2$ is a local maximizer of $f$

**89.** Let $f(x)=\vert x\vert e^{-\vert x\vert}$ for real $x$. Which statements are true? *(2 marks, MSQ)*

(A) $f$ has a local minimum at $x=0$ &emsp; (B) $f$ has local maxima at $x=-1$ and $x=1$ &emsp; (C) $f$ is differentiable at $x=0$ &emsp; (D) the maximum value of $f$ is $\frac1e$

**90.** For real numbers, $x$ and $y$, with $y=3x^2+3x+1$, the maximum and minimum value of $y$ for $x\in[-2,0]$ are respectively, *(2 marks, MCQ)*

(A) 7 and 1/4 &emsp; (B) 7 and 1 &emsp; (C) −2 and −1/2 &emsp; (D) 1 and 1/4

**91.** A plant manufactures compressors at the rate of $N$ units/day. The daily fixed charges are Rs. 20000 and the variable cost per compressor is Rs. $500+0.2N^{1.3}$. The selling price per compressor is Rs. 1000. The number of compressors to be manufactured, to the nearest integer, in order to maximize the daily profit is ______. *(2 marks, NAT)*

**92.** Let $f:[-1,1]\to\mathbb{R}$, where $f(x)=2x^3-x^4-10$. The minimum value of $f(x)$ is ______. *(2 marks, NAT)*

**93.** The number of real roots of $x^3-12x+17=0$ is *(1 mark, MCQ)*

(A) $0$ &emsp; (B) $1$ &emsp; (C) $2$ &emsp; (D) $3$

**94.** The maximum value of the function $h(x)=-x^3+2x^2$ in the interval $[-1,1.5]$ is equal to ______ (rounded off to 1 decimal place). *(2 marks, NAT)*

**95.** For $x>0$, the minimum value of $\dfrac{(x+4)(x+9)}x$ is ______. *(2 marks, NAT)*

**96.** Consider the set $S$ of points $(x,y)\in\mathbb{R}^2$ which minimize the real valued function $f(x,y)=(x+y-1)^2+(x+y)^2$. Which of the following statements is true about the set $S$? *(1 mark, MCQ)*

- (A) The number of elements in the set $S$ is finite and more than one.
- (B) The number of elements in the set $S$ is infinite.
- (C) The set $S$ is empty.
- (D) The number of elements in the set $S$ is exactly one.

**97.** Let $f(t)$ be a real-valued function whose second derivative is positive for $-\infty<t<\infty$. Which of the following statements is/are always true? *(2 marks, MSQ)*

- (A) $f(t)$ has at least one local minimum.
- (B) $f(t)$ cannot have two distinct local minima.
- (C) $f(t)$ has at least one local maximum.
- (D) The minimum value of $f(t)$ cannot be negative.

**98.** The minimum value of $(x+1)(x+2)(x+3)(x+4)$ for real $x$ is ______. *(2 marks, NAT)*

**99.** The global minimum of $x^3e^{-\vert x\vert}$ for $x\in(-\infty,\infty)$ occurs at $x=$ ______ (round off to one decimal place). *(1 mark, NAT)*

**100.** The minimum value of $x^2(3-x)$ on $[0,4]$ is ______. *(2 marks, NAT)*


---

# Quick answer key

For fast marking. The method for each question is in the next part.

| | | | | |
|---|---|---|---|---|
| 1: **2** | 2: **D** | 3: **B** | 4: **11** | 5: **9** |
| 6: **D** | 7: **D** | 8: **C** | 9: **D** | 10: **A** |
| 11: **-3** | 12: **A** | 13: **C** | 14: **B** | 15: **5** |
| 16: **100** | 17: **C** | 18: **22** | 19: **A** | 20: **A** |
| 21: **D** | 22: **A** | 23: **A** | 24: **2** | 25: **A** |
| 26: **0.5** | 27: **C** | 28: **C** | 29: **5** | 30: **0.2** |
| 31: **B** | 32: **B** | 33: **8** | 34: **25** | 35: **A** |
| 36: **C** | 37: **2** | 38: **B** | 39: **A** | 40: **A** |
| 41: **B** | 42: **12** | 43: **4** | 44: **-100** | 45: **B** |
| 46: $1.83$ ≈ **1.833** | 47: **14** | 48: **A** | 49: **C** | 50: **A** |
| 51: **A** | 52: **B** | 53: **C** | 54: **D** | 55: **9** |
| 56: **49** | 57: **108** | 58: **9** | 59: **10** | 60: **1** |
| 61: **C** | 62: **D** | 63: **2** | 64: **1** | 65: **2** |
| 66: **A** | 67: **A** | 68: **D** | 69: **C** | 70: **0.5** |
| 71: **5** | 72: **C** | 73: **B** | 74: **A,C,D** | 75: **B,C,D** |
| 76: **3** | 77: **3** | 78: **B** | 79: **12** | 80: **120** |
| 81: **-3** | 82: **D** | 83: **5** | 84: **0.2** | 85: **0** |
| 86: **B** | 87: **C** | 88: **A,B** | 89: **A,B,D** | 90: **A** |
| 91: **217** | 92: **-13** | 93: **B** | 94: **3** | 95: **25** |
| 96: **B** | 97: **B** | 98: **-1** | 99: **-3** | 100: **-16** |

---

# Answers and methods

✓ in the Source column means the answer matches the **official GATE key** printed in the paper PDF. The papers for 2007-2011, 2013 and 2022-2026 have no key in the repo, so those answers rest on two separate solutions that agree.


## Level 1: Basic

| Q | Answer | Method | Source |
|---|---|---|---|
| 1 | **$2$** | **Move 1.** $(x-3)^2+2$. | New |
| 2 | **(D)** −2 (minimum) | **Move 1.** $(x-2)^2-2$. **Trap:** 2 is the place, $-2$ is the value. | CE 2016 Set 2, Q.2 ✓ |
| 3 | **(B)** $1$ | **3.1.** 0 is not in the interval. $y$ rises on $[1,5]$, so take $x=1$. | ME 2007, Q.1 |
| 4 | **$11$** | **Move 1.** $11-(x-2)^2$. | New |
| 5 | **$9$** | **1.4.** An end. $-3$ is farther from 0 than 2 is. **Trap:** 4. | New |
| 6 | **(D)** neither local maximum nor local minimum | **1.2.** $f'=3x^2$ is positive on both sides: it keeps rising. | CE 2018 Set 1, Q.3 ✓ |
| 7 | **(D)** a point of inflection | **3.2.** $f'=3x^2$ is 0 at 0 but does not change sign; $f''=6x$ does. | ME 2012, Q.24 ✓ |
| 8 | **(C)** a local maximum | **1.3.** Flat and bending down: a cap. | New |
| 9 | **(D)** $f'(x_0)=0$ and $f''(x_0)>0$ | **3.4.** Flat, and bending up. (Strictly this is only sufficient: $x^4$ has a minimum with $f''=0$.) | CE 2015 Set 2, Q.11 ✓ |
| 10 | **(A)** a minimum | **Move 10.** $\vert x\vert\ge0$, and it is 0 at $x=0$. The missing derivative doesn't matter. | ME 2015 Set 2, Q.12 ✓ |
| 11 | **$-3$** | **Move 10.** The modulus is least (0) where its inside is 0. | New |
| 12 | **(A)** $2$ | **Move 12.** Signs of $f'$: $+,-,+$. Plus to minus happens at 2. | New |
| 13 | **(C)** only a maxima at $x=1$ | **Move 1.** $=4-(x-1)^2$: a cap with one top. | EE 2011, Q.27 |
| 14 | **(B)** $8$ | **Move 5.** Equal parts: $x=\frac{16}x=4$. Sum 8. **Trap:** 4 is the place, not the value. | New |
| 15 | **$5$** | **Move 7.** $\sqrt{9+16}$. | New |

## Level 2: Easy to medium

| Q | Answer | Method | Source |
|---|---|---|---|
| 16 | **$100$** | **Move 1.** $125-(x-5)^2$: a cap with top at 5, so the lowest is the far end: $f(10)=100$. | IN 2021, Q.23 ✓ |
| 17 | **(C)** $4$ | **Move 1.** $(x-3)^2$: the farthest point from 3 is 5, so $2^2$. | IN 2008, Q.23 |
| 18 | **$22$** | **3.1.** $f'=3(x-1)(x-3)$. Values at 0, 1, 3, 5: 2, 6, 2, 22. An end wins. | New |
| 19 | **(A)** $18$ | **3.1.** A cup has its maximum at an end: $f(-4)=18$, $f(4)=10$. ($-2.25$ is the minimum.) | EC 2007, Q.22 |
| 20 | **(A)** $2$ | **Move 5.** The product of the two parts is 1, so the sum is least when they are equal: $1+1$. | EC 2008, Q.4 |
| 21 | **(D)** $24$ | **Move 5.** The product of the two parts is $x\cdot4y=144$: fixed. Each part is 12. | New |
| 22 | **(A)** $5$ | **Move 5.** Equal parts: $4q=\frac{100}q$, $q^2=25$. | CE 2011, Q.65 (Aptitude; also in CH and ME) |
| 23 | **(A)** $5$ | **Move 1.** Profit $=50q-5q^2$: turning point $\frac{50}{10}$. **Trap:** 10 is where the profit is 0. | CE 2012, Q.57 (Aptitude; also in CH and ME) ✓ |
| 24 | **$2$** | **Move 2.** $u=3^x$: $u^2-6u+11=(u-3)^2+2$, and $u=3$ is allowed ($x=1$). | New |
| 25 | **(A)** $e^{-1}$ | **Move 3.** $f'=(1-x)e^{-x}=0$ at $x=1$. $f(1)=\frac1e$. | EE 2014 Set 1, Q.2 ✓ |
| 26 | **$0.5$** | **Move 3.** $2\ln x-4x$: $\frac2x=4$. Pattern $\frac na$. | New |
| 27 | **(C)** $1$ | **Move 11.** It is $(\sqrt[3]{x-1})^2\ge0$, and it is 0 at $x=1$. ($f'$ does not exist there.) | EE 2014 Set 2, Q.3 ✓ |
| 28 | **(C)** 0, 1 | **Move 10.** $\vert x\vert$ is smallest at 0. | EE 2015 Set 2, Q.5 (Aptitude) ✓ |
| 29 | **$5$** | **Move 10.** Anywhere between 2 and 7 the two distances add up to the gap. | New |
| 30 | **$0.2$** | **Move 4.** Make the bottom least: $(x-2)^2+5$. | New |
| 31 | **(B)** $\frac{1}{5}$ | **Move 6.** Divide by $x$: $\dfrac1{x+\frac4x+1}$, and $x+\frac4x\ge4$. | New |
| 32 | **(B)** 10 meters | **Move 1.** Top at $x=\frac2{0.2}=10$: $y=20-10$. | CE 2012, Q.61 (Aptitude; also in CH and ME) ✓ |
| 33 | **$8$** | **Move 5.** Fixed product, least sum: equal sides. $2\times2$ square. | ME 2023, Q.48 |
| 34 | **$25$** | **3.5.** Two sides add to 10: fixed sum, so $5\times5$. | New |
| 35 | **(A)** The circle has the largest area. | **3.5.** For a fixed perimeter, the rounder the shape the larger the area. | ME 2018 Set 2, Q.4 (Aptitude) ✓ |
| 36 | **(C)** $(-1,3)$ | **3.3.** $f'=3(x+1)(x-3)$ is negative between its roots. ($(1,3)$ is only a part.) | New |
| 37 | **$2$** | **3.3.** $y''=6x-12$ changes sign at 2. | New |
| 38 | **(B)** $(\frac\pi2,\pi)$ | **3.3.** Need $\cos x<0$ and $-\sin x<0$: second quarter. | CH 2018, Q.3 (Aptitude) ✓ |
| 39 | **(A)** first derivative | **3.4.** At a minimum $f'=0$, so that term vanishes. | CH 2014, Q.4 ✓ |
| 40 | **(A)** $2$ | **3.6.** $(x-2)^2+(y+3)^2+15-4-9$. | New |

## Level 3: GATE level

| Q | Answer | Method | Source |
|---|---|---|---|
| 41 | **(B)** $28$ | **3.1.** $f'=3(x-4)(x+2)$. Only $-2$ is inside. $f(-3)=118$, $f(-2)=128$, $f(3)=28$. The minimum is at an end. | EE 2014 Set 2, Q.28 ✓ |
| 42 | **$12$** | **3.1.** $f'=(9x-5)(x-1)$. $f(0)=6$, $f(\frac59)=7.1$, $f(1)=7$, $f(2)=12$. | EE 2018, Q.43 ✓ |
| 43 | **$4$** | **Move 4.** Square it: $x^2(8-x^2)$. The two factors add to 8, so each is 4: $f^2=16$. | New |
| 44 | **$-100$** | **3.1.** The local minimum at $x=1$ is only $-\frac23$. At the end $x=-100$ the cube is hugely negative. **Trap:** answering 1. | EC 2017 Set 2, Q.30 ✓ |
| 45 | **(B)** $1$ | **3.1.** $f'=\frac8x-2x=0$ at $x=2$, but that is a **maximum**. Ends: $f(1)=2$, $f(e)=3.6$. | EC 2022, Q.36 |
| 46 | **$1.83$** | **3.2.** $F'=(x-1)(x-4)$: plus to minus at $x=1$. $F(1)=\frac13-\frac52+4$. | New |
| 47 | **$14$** | **3.3.** Maximize the **slope**: $-3x^2+12x+2=14-3(x-2)^2$. | New |
| 48 | **(A)** maximum at $x=e$ | **Move 3.** Take $\ln$: $y=\frac{\ln x}x$, $y'=\frac{1-\ln x}{x^2}$: plus before $e$, minus after. | EC 2010, Q.26 |
| 49 | **(C)** $\frac{1}{2 e}$ | **Move 3.** Rename $u=x^2$: $\frac{\ln u}{2u}$, and $\frac{\ln u}u$ is at most $\frac1e$. | New |
| 50 | **(A)** $e^{- \frac{2}{e}}$ | **Move 3.** $\ln f=2x\ln x$, flat at $x=\frac1e$, where $\ln f=-\frac2e$. | New |
| 51 | **(A)** $t=\log_e4$ | **Move 2.** Put $u=e^{-t}$: $u-2u^2$ is largest at $u=\frac14$, so $t=\ln4$. | EC 2014 Set 2, Q.3 ✓ |
| 52 | **(B)** $\frac{5}{2}$ | **Move 4.** $t=\sqrt{x^2+4}$: $t+\frac1t$. Equal parts need $t=1$, but $t\ge2$. Nearest end: $2+\frac12$. **Trap:** 2. | New |
| 53 | **(C)** $e^{\sqrt{2}}$ | **Move 3.** $=e^{\sin x-\cos x}$, and $\sin x-\cos x$ is at most $\sqrt{1+1}$. | IN 2007, Q.23 |
| 54 | **(D)** $\sqrt{2}$ | **Move 7.** $y=\cos t+\sin t$, amplitude $\sqrt{1+1}$. | IN 2013, Q.37 |
| 55 | **$9$** | **Move 7.** Double angles: $3\sin2x+4\cos2x+4$, at most $5+4$. | New |
| 56 | **$49$** | **Move 8.** $ad-b^2$: take $b=0$, then $a+d=14$ gives $7\cdot7$. | EC 2014 Set 2, Q.28 ✓ |
| 57 | **$108$** | **Move 5.** Share 5 in the ratio $3:2$: $27\times4$. | New |
| 58 | **$9$** | **Move 8.** Squared distance from the origin to a plane: $\frac{81}{1+4+4}$. | New |
| 59 | **$10$** | **Move 9.** $x=2\cos\theta$, $y=2\sin\theta$: $2\times5$. | New |
| 60 | **$1$** | **Move 9.** Area $4xy=2\cdot x\cdot2y$. With $x^2+(2y)^2=1$, $x\cdot2y\le\frac12$. Area 1. (In general $2ab$.) | EC 2015 Set 1, Q.39 ✓ |
| 61 | **(C)** $60^\circ$ | **Move 4.** Side $x$, hypotenuse $k-x$. Maximise $4A^2=x^2(k^2-2kx)$: $x=\frac k3$, so $\cos\theta=\frac{k/3}{2k/3}=\frac12$. | EC 2014 Set 4, Q.29 ✓ |
| 62 | **(D)** $\frac{\sqrt{11}}{2}$ | **3.5.** $D^2=x^2+(x^2-3)^2$. Rename $u=x^2$: $u^2-5u+9$, least $\frac{11}4$ at $u=\frac52$. **Trap:** that is $D^2$. | New |
| 63 | **$2$** | **3.5.** $h=\frac{16}{r^2}$. Area $2\pi\left(r^2+\frac{16}r\right)$; split $\frac8r+\frac8r$, equal parts: $r^3=8$. (Then $h=4$ = diameter ✓.) | New |
| 64 | **$1$** | **Move 10.** The curves cross where $x^2-2x-3=0$: $x=-1,3$. Between them the line is on top and falls to $g(3)=1$; after 3 the parabola rises. | IN 2023, Q.57 |
| 65 | **$2$** | **Move 10.** They cross where $x^2+2x-3=0$: $x=1$ (and $-3$). Up to 1 the rising line is lower; after it the falling parabola is. | New |
| 66 | **(A)** is a minimum equal to 10/3 | **Move 1.** $4(x-1)^2+6(y-\frac13)^2+8-4-\frac23$. Squares are positive, so it is a minimum, $\frac{10}3$. | CE 2010, Q.31 |
| 67 | **(A)** $1$ | **Move 11.** Minimise $D^2=x^2+y^2+z^2=x^2+y^2+xy+1$. The first three terms are never negative, so $D^2\ge1$. | ME 2009, Q.24 |
| 68 | **(D)** a saddle point | **3.6.** $f_x=3x^2-3=0$ ✓, $f_y=0$ ✓. $r=6x=-6$, $t=2$, $s=0$: $rt-s^2<0$. | New |
| 69 | **(C)** $-\frac{\mathbf A^{-1}\mathbf b}2$ | **3.6.** Try $n=1$: $ax^2+bx+c$ has its bottom at $-\frac b{2a}$. Only (C) becomes that. | IN 2014, Q.26 ✓ |
| 70 | **$0.5$** | **3.7.** $S=(2x-3)^2+(4x-1)^2$. $S'=4(2x-3)+8(4x-1)=40x-20$. | CE 2013, Q.1 |
| 71 | **$5$** | **3.7.** The sum of squares is least at the **mean**: $\frac{20}4$. | New |
| 72 | **(C)** exactly one local minimum in $(0,1)$ | **3.4.** $f''>0$: the slope always increases, so it is 0 only once. A cup has one bottom. | EE 2021, Q.3 ✓ |
| 73 | **(B)** Only statements I, II and IV are correct. | **3.3.** $f=(x-1)(x-2)(x-3)$: up then down between the roots, one max and one min. $f''=6x-12$ is negative before 2, so III is false. | CE 2022 Set 2, Q.36 |
| 74 | **(A, C, D)** | **Move 12.** $f'=4x^2(x-3)$: no sign change at 0. $f''=12x(x-2)$ changes sign at 0 and 2. $f(3)=81-108+10$. | New |
| 75 | **(B, C, D)** | **3.4.** Test $x^4$, $-x^4$ and $x^3$ at 0. | New |
| 76 | **$3$** | **1.3.** Build $f'$ from its roots: $3(x-1)(x-3)=3x^2-12x+9$. So $2a=-12$, $b=9$. | New |
| 77 | **$3$** | **3.3.** The line $y=k$ must lie strictly between the local values $-2$ and $2$: $k=-1,0,1$. | New |
| 78 | **(B)** $\frac1{3\sqrt3}$ | **3.3.** $(\lambda+1)(\lambda+2)(\lambda+3)=-2a$. Rename $u=\lambda+2$: $2a=u-u^3$. Three real roots need $2a$ up to the local maximum $\frac2{3\sqrt3}$. | EE 2015 Set 1, Q.36 ✓ |
| 79 | **$12$** | **4.1.** $R_L=3$ Ω. $\frac{V^2}{4R}=\frac{144}{12}$. | New |
| 80 | **$120$** | **4.5.** Equal incremental costs: $0.2P_1+20=0.1(300-P_1)+26$. | New |

## Level 4: Mixed test

| Q | Answer | Method | Source |
|---|---|---|---|
| 81 | **$-3$** | **3.6.** $2x+y=3$ and $x+2y=0$: $(2,-1)$. Value $4-2+1-6$. | New |
| 82 | **(D)** $8$ | **Move 9.** $X=x$, $Y=2y$: $X^2+Y^2=4$, so $XY\le2$. $8xy=4XY$. | New |
| 83 | **$5$** | **Move 2.** $u=\sin x$: $2u^2+4u-1$, a cup, so the maximum is at an end: $u=1$. | New |
| 84 | **$0.2$** | **4.3.** Torque $\propto\dfrac{s}{R^2+s^2X^2}$. Move 6: equal parts give $s=\frac RX$. | New |
| 85 | **$0$** | **3.2.** $f'=\frac1{1+x}-1=0$ at $x=0$. | EC 2014 Set 3, Q.1 ✓ |
| 86 | **(B)** $40$ | **Move 8.** $4s+6x=340$, area $s^2+2x^2$. Put $s=85-1.5x$ and differentiate: $-3s+4x=0$, so $x=30$, $s=40$. **Trap:** 30 is $x$, not $s$. | EC 2016 Set 2, Q.10 (Aptitude) ✓ |
| 87 | **(C)** always decreasing | **3.3.** Chain rule: $h'=f'(g(x))\cdot g'(x)$: plus times minus. | New |
| 88 | **(A, B)** | **Move 12.** A cubic goes to $\pm\infty$, so no global ones. $f'=6(x+1)(x-2)$: $-1$ is a local **max**, 2 a local **min**. | EC 2025, Q.25 |
| 89 | **(A, B, D)** | **Move 10.** Even: solve $te^{-t}$ for $t\ge0$ and mirror it. The slopes at 0 are $\pm1$: a corner. | New |
| 90 | **(A)** 7 and 1/4 | **3.1.** The bottom is at $x=-\frac b{2a}=-\frac12$: $y=\frac14$. Ends: $y(-2)=7$, $y(0)=1$. | EE 2020, Q.26 ✓ |
| 91 | **$217$** | **3.5.** Daily profit $=N(500-0.2N^{1.3})-20000$. Derivative: $500=0.46N^{1.3}$. | CH 2013, Q.47 |
| 92 | **$-13$** | **3.1.** $f'=2x^2(3-2x)\ge0$ on $[-1,1]$: always rising, so the minimum is at the left end: $-2-1-10$. | IN 2016, Q.26 ✓ |
| 93 | **(B)** $1$ | **3.3.** Local maximum $f(-2)=33$ and local minimum $f(2)=1$ are **both** above 0. | New |
| 94 | **$3$** | **3.1.** $h'=x(4-3x)$. $h(-1)=3$, $h(0)=0$, $h(\frac43)=1.19$, $h(1.5)=1.13$. The end wins. | CE 2025 Set 1, Q.48 |
| 95 | **$25$** | **Move 5.** Multiply out, then divide: $x+\frac{36}x+13$. Equal parts: $6+6+13$. | New |
| 96 | **(B)** The number of elements in the set $S$ is infinite. | **Move 2.** Put $t=x+y$: $(t-1)^2+t^2$ is least at $t=\frac12$. Every point of the line $x+y=\frac12$ works. | EE 2025, Q.11 |
| 97 | **(B)** $f(t)$ cannot have two distinct local minima. | **3.4.** Test with $e^t$ (no minimum at all: A is false) and $t^2-5$ (negative minimum: D is false). A cup has at most one bottom. | EE 2024, Q.43 |
| 98 | **$-1$** | **Move 2.** Pair the outer and inner factors: $(u+4)(u+6)$ with $u=x^2+5x$. That is $(u+5)^2-1$, and $u=-5$ is possible because $u\ge-6.25$. | New |
| 99 | **$-3$** | **Move 3.** Negative only for $x<0$. Put $x=-t$: $-t^3e^{-t}$, and $t^3e^{-t}$ is largest at $t=\frac31$. | IN 2022, Q.28 |
| 100 | **$-16$** | **3.1.** $f'=3x(2-x)$. Values at 0, 2, 4: 0, 4, $-16$. | New |

---

# Full solutions

Read a solution only after you have tried the question yourself. Each one has the same parts:

- **Type:** what kind of question it is.
- **Method, and why:** which way to go, and why it is allowed or shorter.
- **Steps:** every line of the working.
- **Check:** a quick test you can also do in the exam.
- **Common mistake:** the slip that gives a wrong answer, if there is a usual one.

## Level 1: Basic

**1.** *Type:* smallest value of a quadratic, all real $x$. *Method, and why:* complete the square. A square is never negative, so the smallest value can be read directly, with no test for max or min.
1. Half of $-6$ is $-3$, and $(x-3)^2=x^2-6x+9$.
2. We need 11, not 9, so add 2: $x^2-6x+11=(x-3)^2+2$.
3. The square is smallest when it is 0, at $x=3$. Then the value is $0+2=2$.

**Answer: $2$.** *Check:* neighbours: $x=2$ gives $4-12+11=3$ and $x=4$ gives $16-24+11=3$. Both are above 2. *Common mistake:* writing 3. That is the place, not the value.

**2.** *Type:* turning point of a quadratic; both the value and the kind are asked. *Method, and why:* complete the square, because it shows the value and the kind together.
1. $(x-2)^2=x^2-4x+4$. We need $+2$, so subtract 2: $f=(x-2)^2-2$.
2. The square has a plus sign, so $f$ can only go up from $-2$. The point is a minimum.
3. At $x=2$: $f=0-2=-2$.

**Answer: (D), $-2$ (minimum).** *Check:* $f(2)=4-8+2=-2$, and $f(1)=f(3)=-1$ are higher. *Common mistake:* option (B). It uses the place $x=2$ as if it were the value.

**3.** *Type:* smallest value on a closed interval. *Method, and why:* look for flat points **inside** the interval, then compare the ends. The interval matters here because the usual bottom of $x^2$ may be outside it.
1. $y'=2x=0$ only at $x=0$. But 0 is not in $[1,5]$, so throw it away.
2. On $[1,5]$, $y'=2x$ is positive. So $y$ rises all the way, and the smallest value is at the left end.
3. $y(1)=1$.

**Answer: (B), $1$.** *Check:* the other end gives $y(5)=25$, which is larger. *Common mistake:* option (A), 0. It is the minimum over all real $x$, but $x=0$ is not allowed.

**4.** *Type:* largest value of a quadratic with $-x^2$. *Method, and why:* complete the square again. The minus sign in front of the square will show that it is a maximum.
1. Take out the minus sign from the $x$ parts: $7-(x^2-4x)$.
2. $x^2-4x=(x-2)^2-4$. So the expression is $7-(x-2)^2+4=11-(x-2)^2$.
3. We subtract something that is never negative. The largest value comes when we subtract 0, at $x=2$: the value is 11.

**Answer: $11$.** *Check:* $x=2$: $7+8-4=11$. $x=1$ and $x=3$ both give 10. *Common mistake:* getting $7-4=3$ in step 2. The minus sign outside changes $-4$ to $+4$.

**5.** *Type:* largest value on a closed interval. *Method, and why:* compare candidates. $x^2$ is a cup, so its flat point is a bottom, and the largest value must be at an end.
1. Flat point: $2x=0$ gives $x=0$, value 0.
2. Ends: $(-3)^2=9$ and $2^2=4$.
3. The largest of 0, 9, 4 is 9.

**Answer: $9$.** *Check:* for $x^2$ only the distance from 0 matters. $-3$ is at distance 3 and 2 is at distance 2, so $-3$ wins. *Common mistake:* 4, from testing only the right end because "2 is bigger than $-3$".

**6.** *Type:* maximum, minimum or neither? *Method, and why:* use the sign of $f'$ on both sides. The $f''$ test fails here because $f''(0)=0$, and then it says nothing.
1. $f'(x)=3x^2$, and $f'(0)=0$. So $x=0$ is a candidate.
2. For $x$ a little below 0, $3x^2>0$: rising. For $x$ a little above 0, $3x^2>0$: still rising.
3. The sign does not change, so the curve rises, becomes flat for a moment, and rises again.

**Answer: (D), neither.** *Check:* $f(-0.1)=-0.001$ is below $f(0)=0$, and $f(0.1)=0.001$ is above it. So 0 is not the highest and not the lowest nearby. *Common mistake:* choosing (A) or (B) only because $f'(0)=0$. Flat makes a point a candidate, not a winner.

**7.** *Type:* what kind of point? *Method, and why:* sign of $f'$ for max/min, then sign of $f''$ for inflection. The $+1$ only lifts the graph, so the shape is that of $x^3$.
1. $f'=3x^2$ is positive on both sides of 0. So there is no maximum and no minimum. (A) and (B) are out.
2. $f''=6x$ is negative for $x<0$ (bends down) and positive for $x>0$ (bends up). The bending changes at 0.
3. A point where the bending changes is a point of inflection.

**Answer: (D), a point of inflection.** *Check:* (C) is out because a polynomial is smooth everywhere, so it has no singularity. *Common mistake:* saying "inflection because $f''(0)=0$". That is not enough: $x^4$ also has $f''(0)=0$ but has no inflection. The **sign change** is what matters.

**8.** *Type:* second derivative test. *Method, and why:* $f'=0$ is given and $f''$ is not zero, so this test is allowed and it decides at once.
1. $f'(4)=0$: the curve is flat at $x=4$.
2. $f''(4)=-3<0$: the slope is decreasing there. It is 0 at 4, so it was positive just before and is negative just after.
3. Up and then down is a cap, so it is a local maximum.

**Answer: (C), a local maximum.** *Check:* test a simple function with these facts: $f=-\frac32(x-4)^2$. It has $f'(4)=0$, $f''(4)=-3$ and a top at 4. *Common mistake:* option (A), from "negative means minimum". Negative $f''$ bends down, and a cap has a top.

**9.** *Type:* theory, conditions for a minimum. *Method, and why:* test each option by its meaning: first the slope, then the bending.
1. (A) and (B): $f'(x_0)$ is not 0. The curve is rising or falling there, so a slightly lower point is close by. No minimum.
2. (C): flat, but $f''<0$ bends down. That is a maximum.
3. (D): flat, and $f''>0$ bends up. That is the bottom of a cup, a minimum.

**Answer: (D), $f'(x_0)=0$ and $f''(x_0)>0$.** *Check:* $x^2$ at 0 has $f'=0$, $f''=2>0$ and a minimum. *Common mistake:* thinking (D) is needed for every minimum. It is only sufficient: $x^4$ has a minimum at 0 with $f''(0)=0$. (D) is still the only correct choice here.

**10.** *Type:* minimum at a corner. *Method, and why:* use "never negative". We cannot use $f'=0$, because the slope is $-1$ on the left of 0 and $+1$ on the right, so $f'(0)$ does not exist.
1. $\vert x\vert$ is a distance from 0, so it is never negative.
2. At $x=0$ it is exactly 0. Nothing can be lower.

**Answer: (A), a minimum.** *Check:* $f(-0.1)=f(0.1)=0.1$, both above $f(0)=0$. *Common mistake:* option (D), from "no derivative, so no minimum". A corner is also a candidate. The definition of a minimum only compares heights.

**11.** *Type:* maximum with a modulus; the **place** is asked. *Method, and why:* no derivative is needed. We subtract a modulus from 10, so the result is largest when the modulus is smallest.
1. $\vert x+3\vert\ge0$, so $10-\vert x+3\vert\le10$.
2. The modulus is 0 when $x+3=0$, so $x=-3$.

**Answer: $-3$.** *Check:* $x=-2$ and $x=-4$ both give $10-1=9$, below 10. *Common mistake:* $+3$ (wrong sign) or 10 (the value, not the place).

**12.** *Type:* $f'$ is given in factors. *Method, and why:* read the sign of $f'$ between its roots. We do not need to find $f$ at all.
1. $f'=0$ at $x=2$ and $x=5$. These cut the number line into three parts.
2. Test one point in each: $x=0$: $(-2)(-5)=10$, plus. $x=3$: $(1)(-2)=-2$, minus. $x=6$: $(4)(1)=4$, plus.
3. At 2 the sign goes from plus to minus: up, then down, so a maximum. At 5 it goes from minus to plus: a minimum.

**Answer: (A), $2$.** *Check:* $f''=2x-7$, and $f''(2)=-3<0$, a cap. *Common mistake:* option (B), from "the larger number is the maximum". Option (C) is where $f''=0$, the inflection point.

**13.** *Type:* how many turning points, and of which kind? *Method, and why:* complete the square. A parabola has exactly one turning point, and the square shows it.
1. $3-(x^2-2x)=3-\lbrack(x-1)^2-1\rbrack=4-(x-1)^2$.
2. We subtract a square, so 4 is the top, at $x=1$. It is a maximum.
3. Far away the square is huge, so $f\to-\infty$ on both sides. There is no minimum anywhere.

**Answer: (C), only a maxima at $x=1$.** *Check:* $f'=2-2x$. $f'(5)=-8$ and $f'(-5)=12$ are not zero, so (A) and (B) are out. $f''=-2<0$, so (D) is out. *Common mistake:* expecting every function to have one maximum **and** one minimum.

**14.** *Type:* $x$ plus a constant over $x$, with $x>0$. *Method, and why:* make the two parts equal. This is allowed because both parts are positive and their product $x\cdot\frac{16}x=16$ is fixed.
1. Equal parts: $x=\frac{16}x$, so $x^2=16$ and $x=4$ (we need $x>0$).
2. The value is $4+\frac{16}4=4+4=8$.

**Answer: (B), $8$.** *Check:* $x=2$ gives $2+8=10$ and $x=8$ gives $8+2=10$, both above 8. The derivative agrees: $1-\frac{16}{x^2}=0$ at $x=4$. *Common mistake:* option (A), 4, the place. Option (D), 17, is the value at $x=1$.

**15.** *Type:* $a\sin x+b\cos x$. *Method, and why:* its largest value is $\sqrt{a^2+b^2}$, because the sum is one single sine wave with this height. It is shorter than solving $f'=0$.
1. Write $3\sin x+4\cos x=5\left(\frac35\sin x+\frac45\cos x\right)$, because $\sqrt{3^2+4^2}=5$.
2. $\left(\frac35\right)^2+\left(\frac45\right)^2=1$, so there is an angle $\phi$ with $\cos\phi=\frac35$ and $\sin\phi=\frac45$. The bracket is $\sin(x+\phi)$.
3. $\sin(x+\phi)$ is at most 1, and $x$ is free, so it does reach 1. The maximum is 5.

**Answer: $5$.** *Check:* when $\sin x=\frac35$ and $\cos x=\frac45$, the value is $\frac95+\frac{16}5=5$. *Common mistake:* $3+4=7$. It is not possible, because $\sin x$ and $\cos x$ are never both 1 at the same $x$.


## Level 2: Easy to medium

**16.** *Type:* smallest value of a cap on a closed interval. *Method, and why:* complete the square, then use distance from the top. A cap falls on both sides of its top, so the lowest point is the end that is farthest from the top.
1. $-(x^2-10x)+100=-(x-5)^2+25+100=125-(x-5)^2$. The top is at $x=5$.
2. On $[5,10]$ the farthest point from 5 is $x=10$.
3. $f(10)=125-25=100$.

**Answer: $100$.** *Check:* directly, $f(10)=-100+100+100=100$ and $f(5)=-25+50+100=125$. The first is smaller. *Common mistake:* 125. It is what $f'=0$ gives, but it is the maximum.

**17.** *Type:* largest value of a cup on a closed interval. *Method, and why:* it is a perfect square, so the value is just (distance from 3) squared. No derivative is needed.
1. $y=x^2-6x+9=(x-3)^2$.
2. Distances from 3: the end 2 is 1 away and the end 5 is 2 away.
3. The larger distance gives the maximum: $y(5)=2^2=4$.

**Answer: (C), $4$.** *Check:* $25-30+9=4$. *Common mistake:* option (A), 1, from the wrong end $x=2$. Option (D), 9, is $y(0)$, but 0 is not in the interval.

**18.** *Type:* largest value of a cubic on a closed interval. *Method, and why:* table of values: flat points inside, plus both ends. We only compare numbers, so no $f''$ is needed.
1. $f'=3x^2-12x+9=3(x^2-4x+3)=3(x-1)(x-3)$. Flat at 1 and 3, both inside $[0,5]$.
2. $f(0)=2$. $f(1)=1-6+9+2=6$. $f(3)=27-54+27+2=2$.
3. $f(5)=125-150+45+2=22$.
4. The largest of 2, 6, 2, 22 is 22.

**Answer: $22$.** *Check:* after $x=3$, $f'>0$, so the curve keeps rising to the end. A large value at 5 makes sense. *Common mistake:* 6. It is only the local maximum. The end wins.

**19.** *Type:* largest value of a cup on a closed interval. *Method, and why:* compare the two ends only. A cup has no top inside, so its flat point can never be the maximum.
1. The bottom is at $x=-\frac b{2a}=\frac12$.
2. The end $-4$ is $4.5$ away from $\frac12$, and the end 4 is $3.5$ away. The farther end, $-4$, is higher.
3. $f(-4)=16+4-2=18$.

**Answer: (A), $18$.** *Check:* $f(4)=16-4-2=10<18$. *Common mistake:* option (B), 10, from testing only $x=4$ (or from $(-4)^2-4-2$, a sign slip). Option (C), $-\frac94$, is the minimum.

**20.** *Type:* sum of two positive parts with a fixed product. *Method, and why:* make the parts equal. $e^x$ and $e^{-x}$ are positive and their product is $e^0=1$, so the sum is least when they are equal.
1. $e^x=e^{-x}$ gives $x=-x$, so $x=0$.
2. The value is $e^0+e^0=1+1=2$.

**Answer: (A), $2$.** *Check:* $f'=e^x-e^{-x}=0$ also gives $x=0$, and $f''=e^x+e^{-x}>0$, a minimum. At $x=1$ the value is $2.718+0.368=3.09>2$. *Common mistake:* option (D), 0. Each part can come close to 0, but then the other part is huge.

**21.** *Type:* fixed product, least sum. *Method, and why:* make the two **parts of the sum** equal. The parts are $x$ and $4y$. Their product is $4xy=144$, fixed, so the rule is allowed.
1. Equal parts: $x=4y$, and each part is $\sqrt{144}=12$.
2. So $x=12$ and $y=3$. The condition holds: $12\times3=36$.
3. The sum is $12+12=24$.

**Answer: (D), $24$.** *Check:* another allowed pair, $x=9$, $y=4$: $9+16=25>24$. *Common mistake:* option (C), 30, from making $x=y=6$. The things to make equal are $x$ and $4y$, not $x$ and $y$. Option (A), 12, is only one part.

**22.** *Type:* least total cost, of the form $aq+\frac bq$. *Method, and why:* equal parts. The product $4q\cdot\frac{100}q=400$ is fixed and $q>0$.
1. Total cost $T=4q+\frac{100}q$.
2. Equal parts: $4q=\frac{100}q$, so $q^2=25$ and $q=5$.

**Answer: (A), $5$.** *Check:* put in the options: $T(5)=20+20=40$, $T(4)=16+25=41$, $T(6)=24+16.7=40.7$, $T(7)=28+14.3=42.3$. The least is at 5. *Common mistake:* minimising only $V$ or only $F$. One wants small $q$ and the other wants large $q$. The answer balances them.

**23.** *Type:* word problem, largest profit. *Method, and why:* first write the function: profit = income minus cost. It is a quadratic, so use $-\frac b{2a}$.
1. Income is $50q$ (₹50 for each of $q$ units). Cost is $5q^2$.
2. Profit $P=50q-5q^2$.
3. $P'=50-10q=0$ gives $q=5$. $P''=-10<0$, so it is a maximum.

**Answer: (A), $5$.** *Check:* $P(5)=250-125=125$. $P(4)=P(6)=120$, both lower. *Common mistake:* option (B), 10. It comes from income = cost, where the profit is 0.

**24.** *Type:* hidden quadratic. *Method, and why:* rename $u=3^x$, because $9^x=(3^x)^2=u^2$. This removes the powers. After renaming we must check that the needed $u$ is possible.
1. The expression is $u^2-6u+11$, with $u>0$ (a power of 3 is always positive).
2. Complete the square: $(u-3)^2+2$. The least value is 2, at $u=3$.
3. Is $u=3$ allowed? Yes: $3^x=3$ at $x=1$.

**Answer: $2$.** *Check:* at $x=1$: $9-18+11=2$. At $x=0$: $1-6+11=6$. *Common mistake:* giving 3 (the value of $u$) or 1 (the place).

**25.** *Type:* a product $xe^{-x}$ on an open interval. *Method, and why:* the direct derivative is short, so use it. Then read its sign.
1. Product rule: $f'=e^{-x}+x(-e^{-x})=(1-x)e^{-x}$.
2. $e^{-x}$ is never 0, so $f'=0$ only at $x=1$.
3. For $x<1$, $f'>0$; for $x>1$, $f'<0$. Up, then down: a maximum. It is the only turning point, so it is the highest of all.
4. $f(1)=1\cdot e^{-1}=\frac1e$.

**Answer: (A), $e^{-1}$.** *Check:* $f(1)=0.368$, $f(0.5)=0.303$, $f(2)=0.271$. *Common mistake:* option (B), $e$, from losing the minus sign in the power.

**26.** *Type:* power times exponential; the place is asked. *Method, and why:* take $\ln$. It is allowed because the function is positive for $x>0$, and $\ln$ always rises, so the top stays at the same $x$. The product becomes a sum.
1. $\ln f=2\ln x-4x$.
2. Derivative: $\frac2x-4=0$, so $x=\frac24=0.5$.
3. $\frac2x-4$ is positive before $0.5$ and negative after, so it is a maximum.

**Answer: $0.5$.** *Check:* the pattern $x^ne^{-ax}$ has its top at $\frac na=\frac24$. Values: $f(0.5)=0.0338$, $f(0.25)=0.0230$, $f(1)=0.0183$. *Common mistake:* $\frac42=2$, the fraction upside down.

**27.** *Type:* a minimum where the derivative does not exist. *Method, and why:* use "never negative". $f'=\frac23(x-1)^{-1/3}$ is never 0, so solving $f'=0$ finds nothing. The definition of a minimum still works.
1. $(x-1)^{2/3}=\left(\sqrt[3]{x-1}\right)^2$. A square is never negative.
2. It is 0 when $x-1=0$, so at $x=1$. Nothing can be lower than 0.

**Answer: (C), $1$.** *Check:* $f(0)=(-1)^{2/3}=1$ and $f(2)=1$, both above 0. For $x\to\pm\infty$ the function grows, so (A) and (D) are out. *Common mistake:* saying "no minimum" because $f'=0$ has no solution. Points where $f'$ does not exist are also candidates.

**28.** *Type:* maximum with a modulus; the place **and** the value are asked, in this order. *Method, and why:* we subtract $\vert x\vert$ from 1, so make $\vert x\vert$ as small as possible.
1. $\vert x\vert$ is smallest at $x=0$, where it is 0. This $x$ is inside $[-1,1]$.
2. The value is $1-0=1$.

**Answer: (C), $0, 1$.** *Check:* at the ends $x=\pm1$, $f=0<1$. *Common mistake:* reading the pair in the wrong order, or option (B), which has place $-1$ and value 0: that is a minimum.

**29.** *Type:* sum of two moduli. *Method, and why:* read $\vert x-2\vert$ as the distance from $x$ to 2. The picture on the number line is faster than splitting into three cases.
1. The sum is (distance to 2) + (distance to 7).
2. If $x$ is between 2 and 7, the two distances together fill the gap exactly: $7-2=5$.
3. If $x$ is outside, one distance alone is already more than 5. So the least value is 5.

**Answer: $5$.** *Check:* $x=3$: $1+4=5$. $x=7$: $5+0=5$. $x=8$: $6+1=7$. *Common mistake:* 0. The two moduli cannot both be 0, because $x$ cannot be 2 and 7 together.

**30.** *Type:* 1 over a quadratic. *Method, and why:* a fraction with a fixed top is largest when its bottom is smallest. This is allowed because the bottom is always positive. It avoids the quotient rule.
1. The bottom is $x^2-4x+9=(x-2)^2+5$.
2. Its least value is 5, at $x=2$. It is never 0 or negative.
3. The largest value of the fraction is $\frac15=0.2$.

**Answer: $0.2$.** *Check:* $x=1$ and $x=3$ both give $\frac16=0.167$, smaller. *Common mistake:* giving 5, which is the least value of the bottom, not of the fraction.

**31.** *Type:* $x$ over a quadratic, $x>0$. *Method, and why:* divide top and bottom by $x$. This is allowed because $x\ne0$. Then $x$ is only in the bottom, and we avoid the quotient rule.
1. $\dfrac x{x^2+x+4}=\dfrac1{x+1+\frac4x}$.
2. $x$ and $\frac4x$ are positive with product 4. Their sum is least when they are equal: $x=2$, sum 4.
3. The least bottom is $4+1=5$, so the largest value is $\frac15$.

**Answer: (B), $\frac15$.** *Check:* put $x=2$ in the original: $\frac2{4+2+4}=\frac2{10}=\frac15$. At $x=1$ and at $x=4$ it is $\frac16$. *Common mistake:* option (A), $\frac14$, from forgetting the $+1$ in the bottom.

**32.** *Type:* word problem with a quadratic; the height is asked. *Method, and why:* the arch is a cap, so its highest point is the turning point. Then put this $x$ back to get the height.
1. $y'=2-0.2x=0$ gives $x=10$.
2. $y(10)=20-0.1\times100=20-10=10$.

**Answer: (B), 10 meters.** *Check:* the arch meets the ground at $y=0$: $x(2-0.1x)=0$, so $x=0$ and $x=20$. The top is in the middle, at 10. *Common mistake:* stopping at $x=10$. Here the place and the height are both 10 by luck. In another question they will differ, so always do step 2.

**33.** *Type:* word problem: fixed product, least sum. *Method, and why:* equal parts. The area fixes the product of the sides, and the perimeter is twice their sum.
1. Sides $a,b>0$ with $ab=4$. Perimeter $P=2(a+b)$.
2. The product is fixed, so $a+b$ is least when $a=b$. Then $a^2=4$ and $a=b=2$.
3. $P=2(2+2)=8$.

**Answer: $8$.** *Check:* a $1\times4$ rectangle also has area 4, but its perimeter is 10. *Common mistake:* 4, from adding only two sides.

**34.** *Type:* word problem: fixed sum, largest product. *Method, and why:* equal parts again, but now the sum is fixed and the product is wanted.
1. $2(a+b)=20$, so $a+b=10$.
2. Area $=a(10-a)=10a-a^2$. The turning point is $a=5$, and then $b=5$.
3. Area $=5\times5=25$.

**Answer: $25$.** *Check:* $4\times6=24$ and $3\times7=21$, both less. *Common mistake:* 100, from taking $a+b=20$. The perimeter counts each side twice.

**35.** *Type:* comparing areas for one fixed perimeter. *Method, and why:* write every area with the same perimeter $P$. Then only the numbers in front of $P^2$ are compared.
1. Circle: $2\pi r=P$, so $r=\frac P{2\pi}$ and the area is $\pi r^2=\frac{P^2}{4\pi}=0.0796P^2$.
2. Square: side $\frac P4$, area $\frac{P^2}{16}=0.0625P^2$.
3. Triangle: side $\frac P3$, area $\frac{\sqrt3}4\cdot\frac{P^2}9=0.0481P^2$.
4. The circle's number is the largest.

**Answer: (A), the circle has the largest area.** *Check:* this fits the general rule: for one perimeter, the rounder the shape, the larger the area. *Common mistake:* option (D), from thinking that equal perimeters mean equal areas.

**36.** *Type:* where is the function decreasing? *Method, and why:* find where $f'<0$. Factor $f'$ and read the signs between the roots.
1. $f'=3x^2-6x-9=3(x^2-2x-3)=3(x+1)(x-3)$.
2. Roots: $-1$ and 3. Test $x=0$ between them: $3(1)(-3)=-9<0$.
3. Outside: $x=4$ gives $3(5)(1)=15>0$, and $x=-2$ gives $3(-1)(-5)=15>0$.
4. So $f$ decreases exactly between $-1$ and 3.

**Answer: (C), $(-1,3)$.** *Check:* $f(-1)=10$ and $f(3)=-22$: it did go down. *Common mistake:* option (B), $(1,3)$. $f$ does decrease there, but the question asks for the **largest** interval. Option (A), $(-3,1)$, has the signs of both roots wrong.

**37.** *Type:* point of inflection. *Method, and why:* solve $y''=0$, then check that $y''$ changes sign. Without the sign change it is not an inflection.
1. $y'=3x^2-12x$ and $y''=6x-12$.
2. $y''=0$ at $x=2$.
3. For $x<2$, $y''<0$ (bends down). For $x>2$, $y''>0$ (bends up). The bending changes.

**Answer: $2$.** *Check:* for a cubic, the inflection is midway between the two flat points. $y'=3x(x-4)$ gives 0 and 4, and the middle is 2. *Common mistake:* 0 or 4, from solving $y'=0$ instead of $y''=0$.

**38.** *Type:* where are two functions both decreasing? *Method, and why:* a function decreases where its derivative is negative. Turn each demand into a sign, then find the quarter that fits both.
1. $(\sin x)'=\cos x$. We need $\cos x<0$. This is true in $(\frac\pi2,\frac{3\pi}2)$, so (A) and (D) are out.
2. $(\cos x)'=-\sin x$. We need $-\sin x<0$, so $\sin x>0$. This is true in $(0,\pi)$, so (C) is out.
3. Both together: $(\frac\pi2,\pi)$.

**Answer: (B), $(\frac\pi2,\pi)$.** *Check:* from $\frac\pi2$ to $\pi$, $\sin$ goes from 1 to 0 and $\cos$ goes from 0 to $-1$. Both fall. *Common mistake:* option (C), where both functions are **negative**. Negative is not the same as decreasing: there $\cos x$ rises from $-1$ to 0.

**39.** *Type:* theory, Taylor series at a minimum. *Method, and why:* write the series and use what a minimum tells us: the slope is 0.
1. About $x_0$: $f(x)=f(x_0)+f'(x_0)(x-x_0)+\frac{f''(x_0)}2(x-x_0)^2+\dots$
2. At a minimum (of a function smooth enough to have this series), $f'(x_0)=0$. So the first derivative term is always missing. This is (A).
3. (B) is wrong: $x^2$ at 0 has a second derivative term.
4. (C) and (D) are wrong: $x^2+x^3$ has a minimum at 0 ($f'=0$, $f''=2$) and it has a third derivative term. $x^2+x^4$ has a fourth derivative term.

**Answer: (A), first derivative.** *Check:* near $x_0$ a first derivative term would be stronger than all the later ones. It would make $f$ lower on one side, and then $x_0$ would not be a minimum. *Common mistake:* option (B), from mixing up "$f'=0$" with "$f''=0$".

**40.** *Type:* two variables with squares and no $xy$ term. *Method, and why:* complete the square for each letter separately. This gives the value and proves that it is a minimum, without $rt-s^2$.
1. $x^2-4x=(x-2)^2-4$.
2. $y^2+6y=(y+3)^2-9$.
3. The total is $(x-2)^2+(y+3)^2-4-9+15=(x-2)^2+(y+3)^2+2$.
4. Both squares are 0 at $(2,-3)$. The least value is 2.

**Answer: (A), $2$.** *Check:* put in $(2,-3)$: $4+9-8-18+15=2$. *Common mistake:* option (C), $-13$, from forgetting the $+15$. Option (B), 15, is the value at $(0,0)$.


## Level 3: GATE level

**41.** *Type:* smallest value of a cubic on a closed interval. *Method, and why:* table of values: flat points inside, plus both ends. The word "minimum value in the interval" means the lowest of all, so the ends must be tested.
1. $f'=3x^2-6x-24=3(x^2-2x-8)=3(x-4)(x+2)$.
2. Roots: 4 and $-2$. 4 is outside $[-3,3]$, so throw it away. Keep $-2$.
3. $f(-3)=-27-27+72+100=118$.
4. $f(-2)=-8-12+48+100=128$.
5. $f(3)=27-27-72+100=28$.
6. The smallest of 118, 128, 28 is 28.

**Answer: (B), $28$.** *Check:* between $-2$ and 4 the product $(x-4)(x+2)$ is negative, so $f$ falls from $-2$ to the end 3. The end must be low. *Common mistake:* option (A), 20. It is $f(4)=64-48-96+100=20$, but $x=4$ is not in the interval.

**42.** *Type:* largest value of a cubic on a closed interval. *Method, and why:* table of values again. The derivative is a quadratic with easy roots, so the direct way is short.
1. $f'=9x^2-14x+5$. Factor it: $(9x-5)(x-1)=9x^2-9x-5x+5$, which is correct.
2. Roots: $x=\frac59$ and $x=1$, both inside $[0,2]$.
3. $f(0)=6$.
4. $f(\frac59)=3(0.1715)-7(0.3086)+2.7778+6=7.13$.
5. $f(1)=3-7+5+6=7$.
6. $f(2)=24-28+10+6=12$. This is the largest.

**Answer: $12$.** *Check:* for $x>1$ both factors of $f'$ are positive, so $f$ rises from 7 all the way to the end 2. *Common mistake:* 7.1, the local maximum at $\frac59$. The end wins.

**43.** *Type:* a product with a square root. *Method, and why:* work with the square. For $x>0$ the function is positive, and a positive function and its square have their tops at the same $x$. The root disappears.
1. Allowed $x$: $8-x^2\ge0$. For negative $x$ the function is negative, so the maximum has $x>0$.
2. $f^2=x^2(8-x^2)$. The two factors add up to 8, which is fixed.
3. A product with a fixed sum is largest when the factors are equal: $x^2=8-x^2=4$, so $x=2$.
4. $f^2=4\times4=16$, so $f=4$.

**Answer: $4$.** *Check:* $f(2)=2\sqrt{8-4}=4$. $f(1)=\sqrt7=2.65$ and $f(2.5)=2.5\sqrt{1.75}=3.31$. *Common mistake:* 16. That is $f^2$. Take the square root at the end.

**44.** *Type:* the **place** of the smallest value on a closed interval. *Method, and why:* table of values. The interval is very long and a cubic becomes very negative on the left, so expect an end.
1. $f=\frac13x^3-x$, so $f'=x^2-1=0$ at $x=\pm1$.
2. $f(1)=\frac13(1)(-2)=-\frac23$ and $f(-1)=\frac13(-1)(-2)=\frac23$.
3. $f(-100)=\frac13(-100)(10000-3)=-333233.3$.
4. $f(100)=+333233.3$.
5. The smallest value is at $x=-100$.

**Answer: $-100$.** *Check:* roughly, $\frac13(-100)^3$ is about $-333000$, which is far below $-\frac23$. *Common mistake:* answering 1. It is only the local minimum.

**45.** *Type:* the place of the minimum on a closed interval. *Method, and why:* find the flat point, see which kind it is, then compare the ends.
1. $f'=\frac8x-2x=0$ gives $x^2=4$, so $x=2$. It is inside, because $e=2.718$.
2. $f''=-\frac8{x^2}-2$ is negative. So $x=2$ is a **maximum**, and the minimum must be at an end.
3. $f(1)=8(0)-1+3=2$.
4. $f(e)=8(1)-e^2+3=11-7.389=3.61$.
5. The smaller one is $f(1)=2$.

**Answer: (B), $1$.** *Check:* $f(2)=8(0.693)-4+3=4.55$, higher than both ends. *Common mistake:* option (A), 2, from stopping at $f'=0$ without checking which kind of point it is.

**46.** *Type:* a function given as an integral. *Method, and why:* the derivative of $\int_0^x g(t)\thinspace dt$ is $g(x)$. So $F'$ is already given, and we integrate only once, for the value.
1. $F'(x)=(x-1)(x-4)$. It is 0 at $x=1$ and $x=4$.
2. Signs: $x=0$ gives $(-1)(-4)=4$, plus. $x=2$ gives $(1)(-2)=-2$, minus. $x=5$ gives $(4)(1)=4$, plus.
3. Plus to minus is at $x=1$: the local maximum. At $x=4$ there is a local minimum.
4. $(t-1)(t-4)=t^2-5t+4$, so $F(1)=\int_0^1(t^2-5t+4)\thinspace dt=\frac13-\frac52+4$.
5. $=\frac{2-15+24}6=\frac{11}6=1.8333$.

**Answer: $1.83$.** *Check:* from 0 to 1 the function inside falls from 4 to 0. So the area is positive and less than half of 4 (the curve is below the straight line). $1.83$ fits. *Common mistake:* putting $x=1$ into $F'$ and getting 0, or using $x=4$, which gives $F(4)=-\frac83$, the local minimum.

**47.** *Type:* largest **slope**, not largest $y$. *Method, and why:* first write the slope as a new function, $m=y'$. Then maximise $m$, which is a quadratic.
1. $m=y'=-3x^2+12x+2$.
2. Turning point of $m$: $m'=-6x+12=0$, so $x=2$. $m''=-6<0$, a maximum.
3. $m(2)=-12+24+2=14$.

**Answer: $14$.** *Check:* complete the square: $m=14-3(x-2)^2$, so it is never above 14. At $x=1$ and $x=3$ the slope is 11. *Common mistake:* 20, from putting $x=2$ into $y$ ($-8+24+4$). Put it into the slope.

**48.** *Type:* $x$ in the power. *Method, and why:* take $\ln$ of both sides. There is no simple power rule for $x^{1/x}$, but $\ln$ brings the power down. We need $x>0$.
1. $\ln(e^y)=y$ and $\ln(x^{1/x})=\frac1x\ln x$. So $y=\dfrac{\ln x}x$.
2. Quotient rule: $y'=\dfrac{\frac1x\cdot x-\ln x\cdot1}{x^2}=\dfrac{1-\ln x}{x^2}$.
3. $y'=0$ when $\ln x=1$, so $x=e$.
4. The bottom $x^2$ is positive. The top $1-\ln x$ is positive for $x<e$ and negative for $x>e$. Up, then down: a maximum.

**Answer: (A), maximum at $x=e$.** *Check:* $y(2)=0.347$, $y(e)=0.368$, $y(4)=0.347$. *Common mistake:* option (D), from mixing this up with $x^x$. That one has a **minimum** at $e^{-1}$. Here $y'(e^{-1})=2e^2$, not 0.

**49.** *Type:* $\ln x$ over a power of $x$; the value is asked. *Method, and why:* the direct quotient rule is short here, so use it.
1. $f'=\dfrac{\frac1x\cdot x^2-\ln x\cdot2x}{x^4}=\dfrac{x-2x\ln x}{x^4}=\dfrac{1-2\ln x}{x^3}$.
2. $f'=0$ when $\ln x=\frac12$, so $x=\sqrt e$.
3. For smaller $x$ the top is positive, for larger $x$ it is negative. So this is the maximum.
4. $f(\sqrt e)=\dfrac{\frac12}{(\sqrt e)^2}=\dfrac1{2e}$.

**Answer: (C), $\frac1{2e}$.** *Check:* $\frac1{2e}=0.184$. $f(2)=\frac{0.693}4=0.173$ and $f(1.5)=\frac{0.405}{2.25}=0.180$, both a little lower. *Common mistake:* option (D), $e^{-2}$, from using $x=e$, the top of $\frac{\ln x}x$. Option (A) is the largest value of $\frac{\ln x}x$.

**50.** *Type:* $x$ in the base and in the power. *Method, and why:* take $\ln$. It is allowed because $x^{2x}>0$ for $x>0$, and $\ln$ keeps the place of the minimum.
1. $\ln f=2x\ln x$.
2. Product rule: $(2x\ln x)'=2\ln x+2x\cdot\frac1x=2\ln x+2$.
3. This is 0 when $\ln x=-1$, so $x=\frac1e$.
4. For $x<\frac1e$ the derivative is negative, for $x>\frac1e$ it is positive. Down, then up: a minimum.
5. Value: $\ln f=2\cdot\frac1e\cdot(-1)=-\frac2e$, so $f=e^{-2/e}$.

**Answer: (A), $e^{-\frac2e}$.** *Check:* $e^{-2/e}=0.479$. $f(0.5)=0.5^1=0.5$ and $f(1)=1$, both higher. *Common mistake:* option (B), $e^{-1/e}$. It is the minimum of $x^x$: the 2 was forgotten. Option (C) has lost the minus sign.

**51.** *Type:* the same exponential twice. *Method, and why:* rename $u=e^{-t}$, because $e^{-2t}=u^2$. We get a quadratic. Write the range of $u$ before solving.
1. For $t\ge0$: $u=e^{-t}$ goes from 1 (at $t=0$) down towards 0. So $0<u\le1$.
2. $f=u-2u^2$. Turning point: $1-4u=0$, $u=\frac14$. It is in the range. The $u^2$ has a minus sign, so it is a maximum.
3. Go back: $e^{-t}=\frac14$, so $e^t=4$ and $t=\log_e4$.

**Answer: (A), $t=\log_e4$.** *Check:* put in the options. (A): $\frac14-\frac2{16}=0.125$. (B): $\frac12-\frac24=0$. (C): $1-2=-1$. (D): $\frac18-\frac2{64}=0.094$. (A) is the largest. *Common mistake:* option (B), from solving $f=0$ instead of $f'=0$.

**52.** *Type:* a repeated square root. *Method, and why:* rename $t=\sqrt{x^2+4}$. Then the fraction becomes a simple sum. The range of $t$ decides this question.
1. $t^2=x^2+4$, so $x^2+5=t^2+1$.
2. $\dfrac{t^2+1}t=t+\dfrac1t$.
3. Range: $x^2\ge0$, so $t\ge\sqrt4=2$.
4. "Equal parts" would need $t=\frac1t$, so $t=1$. But $t=1$ is not allowed.
5. The derivative $1-\frac1{t^2}$ is positive for $t\ge2$. So the sum rises, and the least value is at the start $t=2$: $2+\frac12=\frac52$. There $x=0$.

**Answer: (B), $\frac52$.** *Check:* at $x=0$ the original is $\frac5{\sqrt4}=\frac52$. At $x=1$ it is $\frac6{\sqrt5}=2.68$, higher. *Common mistake:* option (A), 2, from using "equal parts" without checking that $t=1$ is possible.

**53.** *Type:* $e$ to a changing power. *Method, and why:* join the powers. $e^{\text{power}}$ rises with its power, so it is enough to maximise the power.
1. $\dfrac{e^{\sin x}}{e^{\cos x}}=e^{\sin x-\cos x}$.
2. $\sin x-\cos x$ has the form $a\sin x+b\cos x$ with $a=1$, $b=-1$. Its largest value is $\sqrt{1^2+(-1)^2}=\sqrt2$.
3. The maximum is $e^{\sqrt2}$.

**Answer: (C), $e^{\sqrt2}$.** *Check:* at $x=\frac{3\pi}4$, $\sin x=\frac1{\sqrt2}$ and $\cos x=-\frac1{\sqrt2}$. The difference is $\frac2{\sqrt2}=\sqrt2$, so the value is reached. *Common mistake:* option (B), $e$, from testing only easy angles such as $\frac\pi2$ and $\pi$. Option (D) is impossible, because the power never goes above $\sqrt2$.

**54.** *Type:* a differential equation, then a maximum. *Method, and why:* solve the equation first. It is the standard oscillation equation $\ddot y=-y$. Then use the size of a sine wave, so no second derivative is needed.
1. The general solution of $\ddot y+y=0$ is $y=A\cos t+B\sin t$.
2. $y(0)=A=1$.
3. $\dot y=-A\sin t+B\cos t$, so $\dot y(0)=B=1$.
4. $y=\cos t+\sin t$. Its largest value is $\sqrt{1^2+1^2}=\sqrt2$.

**Answer: (D), $\sqrt2$.** *Check:* it is reached at $t=\frac\pi4$, which is allowed ($t\ge0$): $\frac1{\sqrt2}+\frac1{\sqrt2}=\sqrt2$. *Common mistake:* option (B), 2, from adding $1+1$. Option (A), 1, is only the starting value, and $y$ is still rising there.

**55.** *Type:* $\sin x\cos x$ and $\cos^2x$ together. *Method, and why:* change to the angle $2x$. Then it becomes $a\sin2x+b\cos2x$ plus a constant, and we know the size of that.
1. $\sin2x=2\sin x\cos x$, so $6\sin x\cos x=3\sin2x$.
2. $\cos^2x=\frac{1+\cos2x}2$, so $8\cos^2x=4+4\cos2x$.
3. The sum is $3\sin2x+4\cos2x+4$.
4. The first two terms together are at most $\sqrt{9+16}=5$. The maximum is $5+4=9$.

**Answer: $9$.** *Check:* it is reached when $\sin2x=\frac35$ and $\cos2x=\frac45$. Then $\frac95+\frac{16}5+4=9$. At $x=0$ the value is 8, lower. *Common mistake:* 5 (forgetting the $+4$), or 10 from $\sqrt{36+64}$. That rule needs plain $\sin$ and $\cos$ of the same angle.

**56.** *Type:* word problem with matrices. *Method, and why:* write a general symmetric matrix, then the determinant as a formula. The trace condition removes one letter.
1. A symmetric $2\times2$ matrix is $\begin{bmatrix}a&b\cr b&d\end{bmatrix}$. Its determinant is $ad-b^2$.
2. $b$ is free, and $-b^2$ can only lower the value. So take $b=0$.
3. Trace: $a+d=14$. The sum is fixed, so $ad$ is largest when $a=d=7$.
4. The determinant is $7\times7=49$.

**Answer: $49$.** *Check:* $a=6$, $d=8$, $b=0$ gives 48, and $a=d=7$, $b=1$ gives 48. Both are lower. *Common mistake:* $14^2=196$, from putting the whole trace in both places.

**57.** *Type:* product of powers with a fixed sum. *Method, and why:* use the condition to remove $y$. The derivative then factors easily, so the direct way is good.
1. $y=5-x$, with $0<x<5$. Let $f=x^3(5-x)^2$.
2. $f'=3x^2(5-x)^2-2x^3(5-x)$.
3. Take out the common factors: $f'=x^2(5-x)\lbrack3(5-x)-2x\rbrack=x^2(5-x)(15-5x)$.
4. Inside $0<x<5$ only $15-5x=0$ is possible: $x=3$, $y=2$. The bracket is positive before 3 and negative after, so it is a maximum.
5. $f=3^3\times2^2=27\times4=108$.

**Answer: $108$.** *Check:* neighbours: $x=2$, $y=3$ gives $8\times9=72$, and $x=4$, $y=1$ gives 64. A shortcut agrees: share 5 in the ratio of the powers, $3:2$. *Common mistake:* $x=y=2.5$, which gives $97.7$. "Equal" is for $xy$, where both powers are the same.

**58.** *Type:* least sum of squares with one linear condition. *Method, and why:* use geometry. $x^2+y^2+z^2$ is the squared distance from the origin, and the condition is a plane. The nearest point is straight along the normal of the plane. This is shorter than removing a letter.
1. The normal of $x+2y+2z=9$ is $(1,2,2)$. So the nearest point is $(k,2k,2k)$ for some $k$.
2. Put it in the plane: $k+4k+4k=9k=9$, so $k=1$.
3. The point is $(1,2,2)$ and the value is $1+4+4=9$.

**Answer: $9$.** *Check:* the formula gives the same: $\frac{9^2}{1^2+2^2+2^2}=\frac{81}9=9$. Another point of the plane, $(9,0,0)$, gives 81, much larger. *Common mistake:* 3. That is the distance, and the question asks for its square. Another slip is $x=y=z=\frac95$, which gives $9.72$.

**59.** *Type:* a linear expression on a circle. *Method, and why:* use the angle. The circle has radius 2, so $x=2\cos\theta$ and $y=2\sin\theta$ fits every point of it, and the condition is used up.
1. $3x+4y=6\cos\theta+8\sin\theta$.
2. The largest value is $\sqrt{6^2+8^2}=\sqrt{100}=10$.

**Answer: $10$.** *Check:* the point is $\left(\frac65,\frac85\right)$. It is on the circle: $\frac{36+64}{25}=4$. The value is $\frac{18}5+\frac{32}5=10$. *Common mistake:* 5, from forgetting the radius 2. Another slip is using the radius as 4: the 4 in the equation is the radius squared.

**60.** *Type:* largest rectangle in an ellipse. *Method, and why:* write the area with one corner $(x,y)$, then use an angle that fits the ellipse. This avoids a square root.
1. The rectangle is symmetric about both axes. With the corner $(x,y)$, $x,y>0$, its sides are $2x$ and $2y$. Area $=4xy$.
2. The ellipse is $x^2+(2y)^2=1$. So put $x=\cos\theta$ and $2y=\sin\theta$, which means $y=\frac12\sin\theta$.
3. Area $=4\cos\theta\cdot\frac12\sin\theta=2\sin\theta\cos\theta=\sin2\theta$.
4. The largest value of $\sin2\theta$ is 1, at $\theta=45^\circ$.

**Answer: $1$.** *Check:* $x=\frac1{\sqrt2}$, $y=\frac1{2\sqrt2}$: $x^2+4y^2=\frac12+\frac12=1$, and $4xy=4\cdot\frac14=1$. The formula $2ab$ with $a=1$, $b=\frac12$ also gives 1. *Common mistake:* $\frac14$, from using $xy$, which is only one quarter of the rectangle.

**61.** *Type:* geometry word problem; an angle is asked. *Method, and why:* write the area with one letter. It has a root, so maximise the squared area. The area is positive, so the best shape stays the same.
1. Let the side be $x$ and the fixed sum be $k$. Then the hypotenuse is $k-x$.
2. The third side is $\sqrt{(k-x)^2-x^2}=\sqrt{k^2-2kx}$. This needs $x<\frac k2$.
3. Area $A=\frac12x\sqrt{k^2-2kx}$, so $4A^2=x^2(k^2-2kx)=k(kx^2-2x^3)$.
4. Derivative of the bracket: $2kx-6x^2=2x(k-3x)=0$, so $x=\frac k3$ (not 0). The sign goes from plus to minus: a maximum.
5. The hypotenuse is $k-\frac k3=\frac{2k}3$. The angle between them: $\cos\theta=\dfrac{\text{side}}{\text{hypotenuse}}=\dfrac{k/3}{2k/3}=\dfrac12$, so $\theta=60^\circ$.

**Answer: (C), $60^\circ$.** *Check:* take $k=1$. For $60^\circ$: $x=0.333$, area $0.096$. For $45^\circ$: $x=0.414$, area $0.086$. For $36^\circ$: $x=0.447$, area $0.073$. *Common mistake:* option (D), $45^\circ$, guessed because "equal is best". Here the hypotenuse plus one side is fixed, not the two legs.

**62.** *Type:* shortest distance from a point to a curve. *Method, and why:* minimise $D^2$. A distance is never negative, so $D$ and $D^2$ are smallest at the same point, and there is no root.
1. A point on the curve is $(x,x^2)$. $D^2=x^2+(x^2-3)^2$.
2. Rename $u=x^2$, with $u\ge0$: $D^2=u+u^2-6u+9=u^2-5u+9$.
3. The turning point is $u=\frac52$, which is allowed.
4. $D^2=\frac{25}4-\frac{25}2+9=\frac{25-50+36}4=\frac{11}4$.
5. $D=\sqrt{\frac{11}4}=\frac{\sqrt{11}}2$.

**Answer: (D), $\frac{\sqrt{11}}2$.** *Check:* $\frac{\sqrt{11}}2=1.658$. The bottom of the curve $(0,0)$ is at distance 3 (option A). The point beside $(0,3)$, $(\sqrt3,3)$, is at distance $\sqrt3=1.732$ (option B). Both are farther. *Common mistake:* option (C), $\frac{11}4$. That is $D^2$.

**63.** *Type:* word problem with a volume condition. *Method, and why:* the 5 steps: quantity, condition, remove a letter, differentiate, check. Least metal means least total surface.
1. Closed can: surface $S=2\pi r^2+2\pi rh$ (two discs and the side).
2. Volume: $\pi r^2h=16\pi$, so $h=\frac{16}{r^2}$.
3. $S=2\pi r^2+2\pi r\cdot\frac{16}{r^2}=2\pi r^2+\frac{32\pi}r$.
4. $S'=4\pi r-\frac{32\pi}{r^2}=0$, so $r^3=8$ and $r=2$.
5. $S''=4\pi+\frac{64\pi}{r^3}>0$, so it is a minimum.

**Answer: $2$.** *Check:* $S(1)=34\pi$, $S(2)=24\pi$, $S(3)=28.7\pi$. Also $h=\frac{16}4=4=2r$: the best closed can has height = diameter. *Common mistake:* counting only one disc (an open can). Then $2\pi r=\frac{32\pi}{r^2}$ gives $r^3=16$, which is wrong here.

**64.** *Type:* the maximum of two functions. *Method, and why:* find where they cross, then see which one is on top in each part. The top curve has a corner at a crossing, so $f'=0$ alone can miss the answer.
1. Crossing: $x^2-4x+4=-2x+7$, so $x^2-2x-3=0$, $(x-3)(x+1)=0$, $x=-1$ or 3.
2. Between them, test $x=0$: parabola 4, line 7. The line is on top, and it falls until $x=3$.
3. For $x>3$ the parabola is on top, and it rises (its bottom is at 2).
4. For $x<-1$ the parabola is on top. It is at least $(-3)^2=9$ there.
5. So $g$ falls until $x=3$ and then rises. $g(3)=1$ from both formulas.

**Answer: $1$.** *Check:* $g(2)=\max\lbrace0,3\rbrace=3$ and $g(4)=\max\lbrace4,-1\rbrace=4$. Both are above 1. *Common mistake:* 0, the bottom of the parabola at $x=2$. At $x=2$ the line gives 3, so $g$ is 3 there.

**65.** *Type:* the minimum of two functions, then its largest value. *Method, and why:* find the crossings, and this time follow the **lower** curve.
1. Crossing: $2x=3-x^2$, so $x^2+2x-3=0$, $(x+3)(x-1)=0$, $x=-3$ or 1.
2. Between $-3$ and 1, test $x=0$: line 0, parabola 3. The lower one is the line, and it rises up to $x=1$.
3. For $x>1$ the parabola is lower, and it falls.
4. For $x<-3$ the parabola is lower, and it is below $-6$.
5. The top is at $x=1$, with value $2\times1=2$.

**Answer: $2$.** *Check:* $x=0.5$: $\min\lbrace1,2.75\rbrace=1$. $x=1.5$: $\min\lbrace3,0.75\rbrace=0.75$. Both are lower. *Common mistake:* 3, the top of the parabola at $x=0$. There the line gives 0, so the minimum of the two is 0.

**66.** *Type:* two variables, squares, no $xy$ term. *Method, and why:* complete the square for each letter. It gives the value and the kind together.
1. $4x^2-8x=4(x^2-2x)=4(x-1)^2-4$.
2. $6y^2-4y=6\left(y^2-\frac23y\right)=6\left(y-\frac13\right)^2-\frac69=6\left(y-\frac13\right)^2-\frac23$.
3. $f=4(x-1)^2+6\left(y-\frac13\right)^2+8-4-\frac23$.
4. The constant is $4-\frac23=\frac{10}3$. Both squares have plus signs, so $f$ can only be larger: a minimum.

**Answer: (A), a minimum equal to $\frac{10}3$.** *Check:* partials: $8x-8=0$ gives $x=1$ and $12y-4=0$ gives $y=\frac13$. $rt-s^2=8\times12-0=96>0$ with $r=8>0$, a minimum. *Common mistake:* option (C), $\frac83$, from subtracting $\frac43$ instead of $\frac23$ in step 2.

**67.** *Type:* nearest point of a surface to the origin. *Method, and why:* minimise $D^2$, and use the surface to remove $z^2$. Then "never negative" finishes it.
1. $D^2=x^2+y^2+z^2=x^2+y^2+(1+xy)$.
2. $x^2+xy+y^2=\left(x+\frac y2\right)^2+\frac34y^2$. Multiply out to check: $x^2+xy+\frac{y^2}4+\frac{3y^2}4$, correct.
3. Both squares are never negative, so $D^2\ge1$.
4. Equality needs $y=0$ and $x=0$. Then $z^2=1$, so $z=\pm1$. These points are on the surface.
5. $D=\sqrt1=1$.

**Answer: (A), $1$.** *Check:* try $x=1$, $y=-1$: $z^2=0$ and $D^2=2$, farther. *Common mistake:* option (B), from thinking that a negative $xy$ can push $D^2$ below 1. When $xy$ is negative, $x^2+y^2$ grows more than $xy$ falls (step 2), so a distance below 1 is impossible.

**68.** *Type:* classify a point of $f(x,y)$. *Method, and why:* first check that both partials are 0, then use $rt-s^2$. The second test means nothing if the first one fails.
1. $f_x=3x^2-3$: at $x=-1$ it is $3-3=0$. $f_y=2y$: at $y=0$ it is 0. So it is a critical point, and (C) is out.
2. $r=f_{xx}=6x=-6$, $t=f_{yy}=2$, $s=f_{xy}=0$.
3. $rt-s^2=(-6)(2)-0=-12<0$. This means a saddle point.

**Answer: (D), a saddle point.** *Check:* walk away from the point. Along $x$, $x^3-3x$ has a local maximum at $-1$, so $f$ goes down. Along $y$, $y^2$ makes $f$ go up. Down one way and up the other is a saddle. *Common mistake:* option (B), from looking only at $r<0$. The sign of $r$ is used only after $rt-s^2>0$.

**69.** *Type:* minimum of a quadratic in matrix form. *Method, and why:* set the gradient to 0. It works like the one-variable case $ax^2+bx+c$, and that case is also a fast test of the options.
1. For symmetric $\mathbf A$, the gradient of $\mathbf x^T\mathbf A\mathbf x$ is $2\mathbf A\mathbf x$. The gradient of $\mathbf b^T\mathbf x$ is $\mathbf b$.
2. $2\mathbf A\mathbf x+\mathbf b=\mathbf0$, so $\mathbf A\mathbf x=-\frac{\mathbf b}2$.
3. A positive definite matrix has an inverse. So $\mathbf x=-\frac{\mathbf A^{-1}\mathbf b}2$.
4. The second derivative matrix is $2\mathbf A$, which is positive definite. That is the "cup" case, so it is a minimum.

**Answer: (C), $-\frac{\mathbf A^{-1}\mathbf b}2$.** *Check:* take $n=1$: $ax^2+bx+c$ has its bottom at $-\frac b{2a}$. The options become (A) $\frac b{a^2}$, (B) $-\frac b{a^2}$, (C) $-\frac b{2a}$, (D) $\frac b{2a}$. Only (C) agrees. *Common mistake:* option (D), a lost minus sign. (A) and (B) look like the least squares formula, which is a different problem.

**70.** *Type:* least squares, one unknown, two equations. *Method, and why:* write the sum of squared errors as one function of $x$, then differentiate. The question itself defines this function.
1. The errors are $2x-3$ and $4x-1$. $S=(2x-3)^2+(4x-1)^2$.
2. $S'=2(2x-3)\cdot2+2(4x-1)\cdot4=8x-12+32x-8=40x-20$.
3. $S'=0$ gives $x=\frac{20}{40}=0.5$. $S''=40>0$, a minimum.

**Answer: $0.5$.** *Check:* $S(0.5)=4+1=5$. $S(0.4)=4.84+0.36=5.2$ and $S(0.6)=3.24+1.96=5.2$. *Common mistake:* $0.875$, the average of the two separate solutions $1.5$ and $0.25$. The second equation has the larger number 4 in front of $x$, so it pulls the answer closer to its own solution $0.25$.

**71.** *Type:* least squares with a constant. *Method, and why:* differentiate once, and a general rule appears: the best $c$ is the mean.
1. The derivative of each $(a-c)^2$ with respect to $c$ is $-2(a-c)$.
2. The sum must be 0: $(2-c)+(3-c)+(7-c)+(8-c)=0$.
3. $20-4c=0$, so $c=5$. The second derivative is $8>0$, a minimum.

**Answer: $5$.** *Check:* $c=5$: $9+4+4+9=26$. $c=4$: $4+1+9+16=30$. $c=6$: $16+9+1+4=30$. *Common mistake:* giving 26, the least sum. The question asks for $c$.

**72.** *Type:* theory with $f''>0$. *Method, and why:* no formula is given, so use the meaning: $f''>0$ says that the slope $f'$ is always increasing.
1. $f'$ increases on $(0,1)$ and $f'(x_0)=0$. So $f'<0$ before $x_0$ and $f'>0$ after $x_0$.
2. Down, then up: $x_0$ is a local minimum. So (A) is false.
3. An increasing function is 0 only once. There is no second flat point, so there is no second minimum. (D) is false.
4. A local maximum inside $(0,1)$ would need $f'=0$ there. The only such point is $x_0$, and it is a minimum. (B) is false.

**Answer: (C), exactly one local minimum in $(0,1)$.** *Check:* the example $f=(x-0.5)^2$ has $f''=2>0$ and one bottom, at $0.5$. *Common mistake:* option (B), from connecting "positive $f''$" with "maximum". Positive bends up, like a cup.

**73.** *Type:* four statements about a cubic. *Method, and why:* factor $f$, because the roots give the signs and the shape. Then test each statement separately.
1. Try $x=1$: $1-6+11-6=0$. So $x-1$ is a factor, and $f=(x-1)(x^2-5x+6)=(x-1)(x-2)(x-3)$.
2. I: $f(1)=0$ and $f(3)=0$. **True.**
3. $f'=3x^2-12x+11=0$ gives $x=2\pm\frac1{\sqrt3}$, so $1.42$ and $2.58$. Both are inside $(1,3)$.
4. II: $f''=6x-12$. At $1.42$ it is negative, so this is a local maximum. **True.**
5. IV: at $2.58$, $f''$ is positive, so this is a local minimum. **True.**
6. III: $f''(1)=6-12=-6<0$, so $f''$ is not positive on the whole of $S$. **False.**

**Answer: (B), only I, II and IV are correct.** *Check:* $f(1.5)=(0.5)(-0.5)(-1.5)=0.375$ and $f(2.5)=-0.375$. So the curve goes 0, up, 0, down, 0: one top and one bottom. III is false, so (A) is out at once. *Common mistake:* option (C), from finding only one turning point. $f'$ is a quadratic with two different roots, so there are two: one top and one bottom.

**74.** *Type:* MSQ about a quartic. *Method, and why:* factor $f'$ and $f''$ and read their signs. One table of signs answers all four options.
1. $f'=4x^3-12x^2=4x^2(x-3)$. The factor $x^2$ never changes sign. So $f'<0$ for $x<0$ and for $0<x<3$, and $f'>0$ for $x>3$.
2. (A) At 3 the sign goes from minus to plus: a local minimum. **True.**
3. (B) At 0 the sign is minus on both sides: $f$ keeps falling. It is not a maximum. **False.** For example $f(-0.1)=10.0041$ is above $f(0)=10$.
4. (C) $f''=12x^2-24x=12x(x-2)$: plus for $x<0$, minus for $0<x<2$, plus for $x>2$. It changes sign at 0 and at 2, so both are inflections. **True.**
5. (D) $f$ falls all the way to $x=3$ and then rises. So the smallest value is $f(3)=81-108+10=-17$. **True.**

**Answer: (A, C, D).** *Check:* $f(2)=16-32+10=-6$ and $f(4)=256-256+10=10$, both above $-17$. *Common mistake:* marking (B) because $f'(0)=0$. Here $f''(0)=0$ too, so look at the sign of $f'$.

**75.** *Type:* MSQ, theory with $f'=f''=0$. *Method, and why:* test with simple examples at $c=0$. For "must", one counter-example is enough to kill it. For "may", one example is enough to prove it.
1. (A) "must have an inflection": take $f=x^4$. $f'(0)=f''(0)=0$, but $f''=12x^2$ is positive on both sides, so the bending does not change. **False.**
2. (B) "may have a minimum": $x^4$ has its lowest point at 0. **True.**
3. (C) "may have a maximum": $-x^4$ has its highest point at 0. **True.**
4. (D) "may have neither": $x^3$ has $f'(0)=f''(0)=0$ and keeps rising. **True.**

**Answer: (B, C, D).** *Check:* all three examples have derivatives of every order, as the question demands. *Common mistake:* marking (A), from the wrong rule "$f''=0$ means inflection". When $f''=0$ the test only says "I don't know".

**76.** *Type:* turning points are given, find the letters. *Method, and why:* build $f'$ from its roots. Two turning points are the two roots of $f'$, so we get everything without solving two equations.
1. $f'=3x^2+2ax+b$. Its roots are 1 and 3.
2. The leading number is 3, so $f'=3(x-1)(x-3)=3(x^2-4x+3)=3x^2-12x+9$.
3. Compare: $2a=-12$, so $a=-6$. And $b=9$.
4. $a+b=-6+9=3$.

**Answer: $3$.** *Check:* $f'(1)=3-12+9=0$ and $f'(3)=27-36+9=0$. *Common mistake:* leaving out the 3 in front of $(x-1)(x-3)$. That gives $2a=-4$, $b=3$ and $a+b=1$.

**77.** *Type:* number of real roots, with a letter. *Method, and why:* draw $y=x^3-3x$ and the flat line $y=k$. Each crossing is a root. So we need only the two turning values, and we do not solve any cubic.
1. $g=x^3-3x$, $g'=3x^2-3=0$ at $x=\pm1$.
2. $g(-1)=-1+3=2$ is the local maximum. $g(1)=1-3=-2$ is the local minimum.
3. The curve rises to 2, falls to $-2$, and rises again. A flat line cuts it three times only when it is strictly between: $-2<k<2$.
4. The integers are $-1,0,1$: three of them.

**Answer: $3$.** *Check:* $k=0$: $x(x^2-3)=0$ has the roots $0,\pm\sqrt3$, three different ones. *Common mistake:* 5, from including $k=\pm2$. For $k=2$: $x^3-3x-2=(x+1)^2(x-2)$, so there are only two different roots.

**78.** *Type:* eigenvalues, turned into a maximum of a cubic. *Method, and why:* three different real eigenvalues always give three independent eigenvectors. So ask: for which $a$ does the characteristic equation have three real roots? This is the "line and cubic" idea of the last question.
1. $\lambda\mathbf I-\mathbf M=\begin{bmatrix}\lambda+3&0&2\cr-1&\lambda+1&0\cr0&-a&\lambda+2\end{bmatrix}$. Expand along the first row.
2. First term: $(\lambda+3)(\lambda+1)(\lambda+2)$. Third term: $2\lbrack(-1)(-a)-0\rbrack=2a$. So $(\lambda+1)(\lambda+2)(\lambda+3)+2a=0$.
3. Rename $u=\lambda+2$, the middle factor: $(u-1)u(u+1)=u^3-u$. The equation becomes $2a=u-u^3$.
4. Let $h=u-u^3$. $h'=1-3u^2=0$ at $u=\pm\frac1{\sqrt3}$. The local maximum is $h\left(\frac1{\sqrt3}\right)=\frac1{\sqrt3}\left(1-\frac13\right)=\frac2{3\sqrt3}$.
5. The line $2a$ cuts the curve three times only below this height. The limit is $2a=\frac2{3\sqrt3}$, so $a=\frac1{3\sqrt3}$. (Exactly at the limit two eigenvalues join, and that double value has only one independent eigenvector. That is why the question's note calls it a limit.)

**Answer: (B), $\frac1{3\sqrt3}$.** *Check:* $\frac1{3\sqrt3}=0.1925$. For $a=0.19$ the eigenvalues are $-3.15,-1.48,-1.37$, all real and different. For $a=0.2$ two of them are complex. (C) and (D) are both larger than $0.1925$, so they are out. *Common mistake:* option (A), $\frac2{3\sqrt3}$. That is $2a$, not $a$.

**79.** *Type:* maximum power transfer. *Method, and why:* write the power, then divide top and bottom by $R$. This shows the result $R=r$ instead of only remembering it.
1. Current $I=\frac{12}{R+3}$, so $P=I^2R=\dfrac{144R}{(R+3)^2}$.
2. $(R+3)^2=R^2+6R+9$. Divide top and bottom by $R$: $P=\dfrac{144}{R+6+\frac9R}$.
3. The bottom is least when $R=\frac9R$, so $R=3$ Ω. The bottom is then $3+6+3=12$.
4. $P=\frac{144}{12}=12$ W.

**Answer: $12$.** *Check:* $R=2$ gives $\frac{288}{25}=11.52$ W and $R=4$ gives $\frac{576}{49}=11.76$ W. Both are lower. The formula $\frac{V^2}{4r}$ gives $\frac{144}{12}=12$. *Common mistake:* 48, from $\frac{V^2}r$ (the 4 is forgotten), or 24, the total power from the source. Half of it is lost inside.

**80.** *Type:* economic dispatch, two letters and one condition. *Method, and why:* remove a letter with $P_2=300-P_1$ and differentiate. This leads to the rule "equal incremental costs", $\frac{dC_1}{dP_1}=\frac{dC_2}{dP_2}$. It makes sense: if one generator were cheaper for the next MW, we would move load to it.
1. $\frac{dC_1}{dP_1}=0.2P_1+20$ and $\frac{dC_2}{dP_2}=0.1P_2+26$.
2. Set them equal, with $P_2=300-P_1$: $0.2P_1+20=0.1(300-P_1)+26$.
3. The right side is $30-0.1P_1+26=56-0.1P_1$.
4. $0.3P_1=36$, so $P_1=120$ MW and $P_2=180$ MW.

**Answer: $120$.** *Check:* incremental costs: $0.2(120)+20=44$ and $0.1(180)+26=44$, equal. Both powers are positive and add to 300. The second derivative $0.2+0.1>0$, so it is a minimum. *Common mistake:* 140, from forgetting the 2 when differentiating $P^2$ (using $0.1P_1+20=0.05P_2+26$).


## Level 4: Mixed test

**81.** *Type:* two variables, with an $xy$ term, no condition. *Method, and why:* set both partials to 0. The $xy$ term makes completing squares slower, and the partials give two easy linear equations.
1. $f_x=2x+y-3=0$ and $f_y=x+2y=0$.
2. From the second: $x=-2y$. Put it in the first: $-4y+y=3$, so $y=-1$ and $x=2$.
3. $r=2$, $t=2$, $s=1$: $rt-s^2=4-1=3>0$ and $r>0$, so it is a minimum. The function is a quadratic, so this is the lowest value of all.
4. $f(2,-1)=4-2+1-6=-3$.

**Answer: $-3$.** *Check:* nearby points: $f(2,0)=4-6=-2$ and $f(1,-1)=1-1+1-3=-2$. Both are higher. *Common mistake:* putting $y=0$ too early. Then $x^2-3x$ gives $-2.25$, which is not the lowest.

**82.** *Type:* a product on an ellipse. *Method, and why:* stretch the ellipse into a circle. With $X=x$ and $Y=2y$ the condition becomes a fixed sum of squares, and "equal parts" works.
1. The condition is $X^2+Y^2=4$.
2. $8xy=4\cdot x\cdot2y=4XY$.
3. $X^2$ and $Y^2$ have the fixed sum 4, so their product is largest when $X^2=Y^2=2$. Then $XY=2$.
4. $8xy=4\times2=8$.

**Answer: (D), $8$.** *Check:* the point is $x=\sqrt2$, $y=\frac1{\sqrt2}$. Condition: $2+4\cdot\frac12=4$, correct. Value: $8\cdot\sqrt2\cdot\frac1{\sqrt2}=8$. *Common mistake:* option (B), 16, from treating the ellipse as the circle $x^2+y^2=4$, so $xy=2$. Option (C), 2, is only $XY$.

**83.** *Type:* $\sin x$ and $\cos2x$ together. *Method, and why:* write everything in $\sin x$ and rename it. The size rule $\sqrt{a^2+b^2}$ is not allowed here, because the angles $x$ and $2x$ are different.
1. $\cos2x=1-2\sin^2x$. So the function is $4\sin x-1+2\sin^2x$.
2. Let $u=\sin x$, with $-1\le u\le1$: $g=2u^2+4u-1$.
3. $g$ is a cup with its bottom at $u=-\frac4{4}=-1$. From there it rises, so the largest value is at the other end, $u=1$.
4. $g(1)=2+4-1=5$.

**Answer: $5$.** *Check:* at $x=\frac\pi2$: $4(1)-\cos\pi=4+1=5$. Also the first part is at most 4 and the second at most 1, so more than 5 is impossible. *Common mistake:* $-3$, from taking the turning point $u=-1$. That is the minimum.

**84.** *Type:* maximum torque of an induction motor. *Method, and why:* write the torque as a function of slip $s$, then divide top and bottom by $s$ so that $s$ is only in the bottom.
1. Without the stator impedance, torque $\propto\dfrac{sR}{R^2+s^2X^2}$, with $R=0.04$ and $X=0.2$.
2. Divide by $s$: $\dfrac R{\frac{R^2}s+sX^2}$.
3. The two parts in the bottom are positive and their product $R^2X^2$ is fixed. The bottom is least when they are equal: $\frac{R^2}s=sX^2$, so $s=\frac RX$.
4. $s=\frac{0.04}{0.2}=0.2$.

**Answer: $0.2$.** *Check:* at this slip the reactance is $sX=0.2\times0.2=0.04$ Ω, equal to the rotor resistance. That is the known condition for maximum torque. And $0<0.2<1$, a possible motor slip. *Common mistake:* 5, from $\frac XR$. A motor slip is between 0 and 1, so 5 is impossible.

**85.** *Type:* the place of a maximum. *Method, and why:* the derivative is one line, so go direct.
1. $f'=\frac1{1+x}-1$.
2. $f'=0$ gives $1+x=1$, so $x=0$. It is allowed, because $0>-1$.
3. $f''=-\frac1{(1+x)^2}$ is negative for every allowed $x$. The curve bends down everywhere, so this is the highest point of all.

**Answer: $0$.** *Check:* $f(0)=0$, $f(1)=0.693-1=-0.307$ and $f(-0.5)=-0.693+0.5=-0.193$. Both are lower. *Common mistake:* writing $\frac1{1+x}=0$ (the $-1$ is lost) and saying that there is no turning point.

**86.** *Type:* word problem, two shapes and one length condition. *Method, and why:* write the condition and the quantity, then differentiate without expanding. This keeps the numbers small.
1. Square of side $s$: wire $4s$. Rectangle with sides $x$ and $2x$: wire $2(x+2x)=6x$.
2. Condition: $4s+6x=340$, so $s=85-1.5x$.
3. Quantity: $A=s^2+x\cdot2x=s^2+2x^2$.
4. $\frac{dA}{dx}=2s\cdot(-1.5)+4x=-3s+4x=0$, so $x=\frac34s$.
5. Put it in the condition: $4s+4.5s=8.5s=340$, so $s=40$ and $x=30$.
6. $\frac{d^2A}{dx^2}=4.5+4>0$, so it is a minimum.

**Answer: (B), $40$.** *Check:* wire: $160+180=340$, correct. Area: $1600+1800=3400$. For $s=30$, $x=36.7$ and the area is $900+2689=3589$, larger. *Common mistake:* option (A), 30, which is $x$, the short side of the rectangle. Option (D), 180, is the wire used for the rectangle.

**87.** *Type:* theory, increasing or decreasing. *Method, and why:* chain rule, then only signs. No formula for $f$ or $g$ is needed.
1. $h'(x)=f'(g(x))\cdot g'(x)$.
2. $f'$ is positive at every real number, so also at the number $g(x)$. The first factor is plus.
3. $g'(x)$ is minus. Plus times minus is minus, so $h'<0$ for all $x$.
4. So (C) is true. (A) and (B) need $h'>0$ or $h'=0$, and (D) is out because the sign is the same for every such $f$ and $g$.

**Answer: (C), always decreasing.** *Check:* example $f=e^x$ and $g=-x$: $h=e^{-x}$, which decreases. In words: $x$ goes up, $g$ goes down, so $f(g)$ goes down. *Common mistake:* option (D), from thinking that one plus and one minus "can go either way". That is true for the **sum** $f+g$, not for $f(g(x))$.

**88.** *Type:* MSQ about a cubic, global and local points. *Method, and why:* behaviour far away answers the global parts. The factors of $f'$ answer the local parts.
1. For large positive $x$, $2x^3$ is the strongest term and $f\to+\infty$. So there is no highest value. (A) **True.**
2. For large negative $x$, $f\to-\infty$. So there is no lowest value. (B) **True.**
3. $f'=6x^2-6x-12=6(x^2-x-2)=6(x+1)(x-2)$. Signs: plus, then minus between $-1$ and 2, then plus.
4. (C) At $-1$: plus to minus, a local **maximum**, not a minimizer. **False.**
5. (D) At 2: minus to plus, a local **minimum**, not a maximizer. **False.**

**Answer: (A, B).** *Check:* $f''=12x-6$: $f''(-1)=-18<0$ (top) and $f''(2)=18>0$ (bottom). Values: $f(-1)=8$ and $f(2)=-19$. *Common mistake:* marking (C) and (D) because both points are flat. The words "minimizer" and "maximizer" are exchanged there.

**89.** *Type:* MSQ, a function with $\vert x\vert$. *Method, and why:* $f(-x)=f(x)$, so the graph is a mirror image. Solve only for $x\ge0$, where $\vert x\vert=x$, then mirror it.
1. For $x\ge0$: $f=xe^{-x}$ and $f'=(1-x)e^{-x}$. It rises up to $x=1$ and then falls.
2. (A) $f(0)=0$, and for every $x\ne0$ both factors are positive, so $f>0$. A local minimum at 0. **True.**
3. (B) The top at $x=1$ has a mirror top at $x=-1$. **True.**
4. (C) The slope just right of 0 is $(1-0)e^0=1$. By the mirror, the slope just left of 0 is $-1$. They are different: a corner, so not differentiable. **False.**
5. (D) The two tops have the same value $f(1)=e^{-1}$, and nothing is higher. **True.**

**Answer: (A, B, D).** *Check:* $f(0.1)=f(-0.1)=0.09>0$, so 0 is a bottom. $f(2)=0.271<0.368$. *Common mistake:* leaving out (A) because $f'(0)$ does not exist. A minimum does not need a derivative.

**90.** *Type:* largest and smallest value of a cup on a closed interval. *Method, and why:* turning point plus both ends: three numbers to compare.
1. $y'=6x+3=0$ gives $x=-\frac12$, inside $[-2,0]$.
2. $y(-\frac12)=\frac34-\frac32+1=\frac14$.
3. $y(-2)=12-6+1=7$ and $y(0)=1$.
4. The largest is 7 and the smallest is $\frac14$.

**Answer: (A), 7 and 1/4.** *Check:* complete the square: $3\left(x+\frac12\right)^2+\frac14$, never below $\frac14$. *Common mistake:* option (B), 7 and 1, from testing only the ends. Option (C) gives values of $x$, not of $y$.

**91.** *Type:* word problem, largest profit. *Method, and why:* write the **daily** profit. The cost is given per compressor, so multiply it by $N$ first. This is the step where most marks are lost.
1. Income per day: $1000N$. Variable cost per day: $N(500+0.2N^{1.3})=500N+0.2N^{2.3}$. Fixed: 20000.
2. Profit $P=500N-0.2N^{2.3}-20000$.
3. $P'=500-0.2\times2.3N^{1.3}=500-0.46N^{1.3}=0$.
4. $N^{1.3}=\frac{500}{0.46}=1086.96$.
5. $N=1086.96^{1/1.3}$. With $\ln$: $\frac{6.991}{1.3}=5.378$, and $e^{5.378}=216.5$.
6. $N$ must be a whole number. Compare the two neighbours: $P(216)=41197.01$ and $P(217)=41197.14$. So 217 is better.

**Answer: $217$.** *Check:* $P''=-0.598N^{0.3}<0$, so it is a maximum. *Common mistake:* not multiplying the cost by $N$, or writing the new power as $N^{1.3}$ instead of $N^{2.3}$. The fixed cost does not change the answer, because its derivative is 0.

**92.** *Type:* smallest value of a quartic on a closed interval. *Method, and why:* factor $f'$ and look at its sign. If it never changes inside the interval, only the ends matter.
1. $f'=6x^2-4x^3=2x^2(3-2x)$.
2. On $[-1,1]$: $x^2\ge0$ and $3-2x\ge1$. So $f'\ge0$, and $f$ rises all the way. (At $x=0$ it is flat for a moment and rises again.)
3. The minimum is at the left end: $f(-1)=2(-1)-1-10=-13$.

**Answer: $-13$.** *Check:* $f(0)=-10$ and $f(1)=2-1-10=-9$, both higher. *Common mistake:* $-10$, from using the flat point $x=0$. The other root $x=\frac32$ is outside the interval. Another slip is $-(-1)^4=+1$. It is $-1$.

**93.** *Type:* number of real roots of a cubic. *Method, and why:* find the two turning values and compare them with 0. We need only the count, so there is no need to solve the cubic.
1. $f'=3x^2-12=0$ at $x=\pm2$.
2. $f(-2)=-8+24+17=33$, the local maximum. $f(2)=8-24+17=1$, the local minimum.
3. The curve comes up from $-\infty$ to 33, so it crosses 0 once.
4. Then it falls only to 1, which is still above 0, and rises again. No more crossings.

**Answer: (B), $1$.** *Check:* $f(-5)=-125+60+17=-48$ and $f(-4)=-64+48+17=1$. So the only root is between $-5$ and $-4$. *Common mistake:* option (D), 3, from "a cubic has three roots". The other two are complex here.

**94.** *Type:* largest value of a cubic on a closed interval. *Method, and why:* table of values with both ends.
1. $h'=-3x^2+4x=x(4-3x)$. Roots: 0 and $\frac43$, both inside $[-1,1.5]$.
2. $h(-1)=-(-1)+2(1)=1+2=3$.
3. $h(0)=0$.
4. $h(\frac43)=-\frac{64}{27}+\frac{32}9=\frac{-64+96}{27}=\frac{32}{27}=1.19$.
5. $h(1.5)=-3.375+4.5=1.125$.
6. The largest is 3, at the left end.

**Answer: $3$** (type 3.0). *Check:* for $x<0$ the term $-x^3$ is positive, so the left end is high. This fits a cubic with a minus sign: it comes down from the left. *Common mistake:* $1.2$, the local maximum at $\frac43$. Another slip is $-(-1)^3=-1$, which gives $h(-1)=1$.

**95.** *Type:* a fraction with $x$ alone in the bottom, $x>0$. *Method, and why:* multiply out and divide each term by $x$. It becomes $x+\frac{36}x$ plus a constant, so there is no quotient rule.
1. $(x+4)(x+9)=x^2+13x+36$.
2. Divide by $x$: $x+13+\frac{36}x$.
3. $x$ and $\frac{36}x$ are positive with product 36. Equal parts: $x=6$, and their sum is 12.
4. The minimum is $12+13=25$.

**Answer: $25$.** *Check:* put $x=6$ in the original: $\frac{10\times15}6=25$. At $x=4$: $\frac{8\times13}4=26$. *Common mistake:* 12, from forgetting the 13, or 6, the place.

**96.** *Type:* how many points minimise the function? *Method, and why:* rename the repeated piece $t=x+y$. Then it is a one-variable quadratic. At the end, go back and count the points $(x,y)$, not the values of $t$.
1. $f=(t-1)^2+t^2=2t^2-2t+1$, where $t$ can be any real number.
2. $4t-2=0$ gives $t=\frac12$, a minimum.
3. Go back: $S$ is the set of all points with $x+y=\frac12$. This is a whole line.
4. A line has infinitely many points. So (B) is true, and "finite", "empty" and "exactly one" are all false.

**Answer: (B), the number of elements in $S$ is infinite.** *Check:* $(0,\frac12)$ and $(\frac12,0)$ are different points, and both give $\frac14+\frac14=\frac12$. This already kills (C) and (D). *Common mistake:* option (D). There is only one best $t$ and one minimum **value**, but many points give it.

**97.** *Type:* MSQ, theory with $f''>0$ on the whole line. *Method, and why:* "always true" is killed by one counter-example. Test $e^t$ and $t^2-5$ first, both have $f''>0$.
1. (A) $f=e^t$: $f''=e^t>0$, but $f'=e^t$ is never 0. It rises forever and has no local minimum. **False.**
2. (B) Suppose there were two local minima. $f'$ would be 0 at both. But $f''>0$ means that $f'$ is always increasing, so it can be 0 only once. Two are impossible. **True.**
3. (C) $f=t^2$: $f''=2>0$, and it has only a bottom, no top. **False.**
4. (D) $f=t^2-5$: $f''=2>0$, and the minimum value is $-5$. **False.**

**Answer: (B).** *Check:* the picture is a cup, or a part of a cup. It has at most one bottom, and it can be at any height. *Common mistake:* marking (A), because the usual picture $t^2$ has a bottom. In question 72 a point with $f'=0$ was given. Here it is not.

**98.** *Type:* product of four factors. *Method, and why:* pair the outer factors and the inner factors. Both pairs then have the same $x^2+5x$, so we can rename it. Multiplying everything out gives a quartic with a cubic derivative, which is longer.
1. $(x+1)(x+4)=x^2+5x+4$ and $(x+2)(x+3)=x^2+5x+6$.
2. Let $u=x^2+5x$. The product is $(u+4)(u+6)=u^2+10u+24=(u+5)^2-1$.
3. The least value is $-1$, if $u=-5$ is possible.
4. The range of $u$: the bottom of $x^2+5x$ is at $x=-2.5$, with value $-6.25$. So $u\ge-6.25$, and $u=-5$ is allowed.

**Answer: $-1$.** *Check:* $x^2+5x+5=0$ gives $x=\frac{-5\pm\sqrt5}2$, real numbers ($-1.38$ and $-3.62$). At $-1.38$: $(-0.38)(0.62)(1.62)(2.62)=-1.0$. *Common mistake:* $0.5625$, from using the middle point $x=-2.5$. That is a local maximum. Another is 0, from looking only at the roots.

**99.** *Type:* place of the global minimum, with $\vert x\vert$. *Method, and why:* first use the signs to choose the side. $e^{-\vert x\vert}$ is always positive, so $f$ is negative only for $x<0$, and the minimum must be there. Then there is no modulus left.
1. For $x<0$, $\vert x\vert=-x$, so $f=x^3e^x$.
2. $f'=3x^2e^x+x^3e^x=x^2e^x(3+x)$.
3. $f'=0$ for $x<0$ only at $x=-3$.
4. For $x<-3$, $f'<0$; for $-3<x<0$, $f'>0$. Down, then up: a minimum. On the whole negative side there is no other turning point, so it is the lowest value.

**Answer: $-3$** (type $-3.0$). *Check:* $f(-3)=-27e^{-3}=-1.344$. $f(-2)=-1.083$ and $f(-4)=-1.172$ are higher. For $x\ge0$, $f\ge0$. *Common mistake:* $+3$, from using $x^3e^{-x}$. That is the global **maximum**. Another is 0: $f'(0)=0$, but $f$ does not turn there.

**100.** *Type:* smallest value of a cubic on a closed interval. *Method, and why:* table of values with both ends. "Never negative" is not allowed here, because $3-x$ becomes negative after $x=3$.
1. $f=3x^2-x^3$, so $f'=6x-3x^2=3x(2-x)$. Roots: 0 and 2.
2. $f(0)=0$. $f(2)=4\times1=4$.
3. $f(4)=16\times(3-4)=-16$.
4. The smallest is $-16$, at the end $x=4$.

**Answer: $-16$.** *Check:* after $x=2$, $f'<0$, so the curve falls to the end. It passes 0 at $x=3$ and is negative after that. *Common mistake:* 0, from the flat point $x=0$. It is only the lowest value for $x\le3$.
