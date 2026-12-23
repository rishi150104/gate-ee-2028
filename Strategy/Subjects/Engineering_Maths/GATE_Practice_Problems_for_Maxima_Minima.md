# GATE practice problems: Maxima and minima (100 questions)

Easy to hard. Answers with a one-line method are at the end: **try first, then check**.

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
