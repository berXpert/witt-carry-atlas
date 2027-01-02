# Why two applications can leave just one trit

[Implicit matrices](README.md) · [Replay](collapse.py) · [Chapter 20 sign blocks](../../notes/Witt-tensor.md)

**Research argument.** Use the four Chapter 20 matrices, words of length $L$ on both sides and slopes through degree $m\ge 1$. Let $q$ be the smallest power of three **strictly greater** than $2m^2$. Let $h\ge 1$. When $q3^{h-1}$ divides $L$,

$$
K_L^s = \mathbf 1_Z\mathbf 1_Z^T \pmod{3^h}
\quad(s\ge2),\qquad
Z=\{w:g_w(0)=0\}.
$$

Here $g_w$ acts on truncated slopes and $K_L[u,v]=[g_v(g_u(0))=0]$. The powers are actual square matrix products in the original orientation. The kernel is generally asymmetric. In particular, at $m=9,L=243$ the rank over $\mathbb F_3$ goes from **19,683 to 1**. Both sets of keys are full by the replay and the smaller [reachability calculation](../../notes/Witt-tensor.md#testing-cancellation-has-rank-exactly-3-to-the-power-m). The second power sums the input on $Z$, copies the resulting trit to every position in $Z$ and returns zero elsewhere. All three answers to that sum are possible, so one trit is sharp once the input has been read. This is a result about finite-order cancellation and modular counts. The integer square does not undergo this collapse.

## The shared middle word

Write $P(w)=g_w(0)$ and $Q(w)=g_w^{-1}(0)$. Both vanish on precisely $Z$. The middle table is

$$
B_L[x,y]=\#\{w:Q(w)=x,\ P(w)=y\},\qquad
K_L^2[u,v]=B_L[P(u),Q(v)].
$$

The **same** word must send $x$ to 0 and 0 to $y$. Marginal counts alone lose this constraint. On functions of two slopes take the operator

$$
(TF)(x_1,x_2)=\sum_{a\in\{A,B,C,D\}}F(g_a(x_1),g_a(x_2)).
$$

Then $B_L[x,y]=(T^L\mathbf 1_{(0,y)})(x,0)$ with the written letters acting in order. We can prove a period for this operator without storing it.

## An order bound from the trits

For each letter let $g(X)=(c+dX)/(a+bX)$ with matrix identity at $z=0$. The coefficients of a slope start at degree one. Give the coefficient of degree $i$ weight $i$. Then

$$
g(X)-X=\frac{c+(d-a)X-bX^2}{a+bX}.
$$

Every numerator term contains at least one explicit $z$. Expanding the unit denominator by geometric series, the correction to coordinate $i$ has weighted degree at most $i-1$. Consequently substituting $g$ in any monomial leaves its highest-weight term unchanged. The four copies add up to one copy over $\mathbb F_3$, so $T-I$ strictly lowers weight. In representing a function on finitely many trits, exponents 0, 1 and 2 suffice by interpolation at the three field elements. Reducing $x_i^3=x_i$ only lowers weight. On all pairs the maximum would be $2m(m+1)$.

We can tighten this by keeping the first disagreement fixed. Indeed

$$
g(X)-g(Y)=(X-Y)\frac{ad-bc}{(a+bX)(a+bY)}.
$$

The last factor has constant term one. Off the diagonal write $X=Y+z^r(e+D)$ with fixed $1\le r\le m$, fixed $e=\pm1$ and $D$ starting in degree one, through degree $m-r$. This subset is invariant. In these coordinates $Y$ still changes by a multiple of $z$, and the correction to $D$ is $(e+D)$ times the last factor minus $(e+D)$. Thus it too contains an explicit $z$ in every term. With the degree weights on $Y,D$ the bound is now

$$
m(m+1)+(m-r)(m-r+1)\le 2m^2.
$$

The diagonal needs only $m(m+1)$. Thus $(T-I)^q=0$ on every part. Since $q$ is a power of three, $T^q=I$ over $\mathbb F_3$.

Return to the integer sum of the permutation actions. Write $T^q=I+3A$ with $A$ integral. Cubing $I+3^j A$ increases the guaranteed precision by at least one trit for $j\ge1$. This proves $T^{q3^{h-1}}=I\bmod 3^h$. Applying it to the indicator above leaves exactly $[x=0][y=0]$. In particular $|Z|\equiv1$. The only rows that see $Z$ are those in $Z$, all with a one in every such column, and likewise for columns. Hence $K_L^2$ has the asserted form and every further multiplication preserves it.

## How far does it go?

* For a general length take $r=L\bmod(q3^{h-1})$. Then $B_L=B_r\bmod 3^h$, and the rank of $K_L^2$ over the field for $h=1$ is at most $\min(3^m,4^r)$. Only the **middle** word shortens. The two exterior keys still come from words of length $L$. The function `square_action` uses suffix sums and enumerates residual words up to length 10. Large remainders can still be expensive.
* At depth nine the **exact** ranks of the squares at lengths 243 through 250 are **1, 3, 9, 33, 129, 507, 1,929, 6,492**. Both exterior maps cover all keys at every such length by padding with C. The square therefore contains the entire middle table as a submatrix and only duplicates its rows and columns. The replay computes its rank by sparse modular elimination on the residual counts. The period is sufficient. We have no proof here of its minimality. At depth two and length three, the middle table has 17 nonzero entries modulo three, showing that just taking a power of three as the length can fail.
* [The replay](collapse.py) evolves all starting pairs $(x,0)$ at $m=1,2,3,4$, checking modulo three at length $q$, a residual length two, and modulo nine at $3q$. It checks the orientation against explicit squares for lengths 1 through 4. At depth nine it checks a full distribution on a closed set of 177,147 pairs from the single start $(18,0)$ at lengths 243 and 729. The two keys here share six digits and differ by one in digit seven, taken second minus first. The general proof covers the other starts.
* At depth nine the two **single** slope counts from zero return modulo three with least period 81. The replay finds the first killing power of $T_{\rm single}-I$ on each zero impulse is 69. The order is a power of three, and $27<69\le81$. This test alone cannot certify a period for the two-slope operator.
* At $L=243$ the replay counts the two key populations with arbitrary precision integers, verifies they are positive, and computes the action of the square on the rotating product weights of [the large example](README.md). The retained trit is 1. The argument has been separately reviewed for the two-slope orientation and the lifting step. No Lean formalization or claim of priority.
