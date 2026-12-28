# Linear time for complete sparse coverage

Fix the first digit $-\ell$ and record the constants and m
positive slots in both [sparse lists](../cost33/realization.md).
Use x to mark slot number and work modulo $x^{m+1}$.
Thus $X_0=\ell$, the starting point is $(\ell,-\ell)$, and
the other $2m+1$ trits are free in the target. Let $n_m$
denote the least number of subsequent pairs at which every
target is realized. Then for $m\ge4$,
$$
 \lceil\log_{1+\sqrt5}(3\cdot9^m)\rceil \le n_m\le20m-38.
$$
Every larger exact pair count also works. The first four
values at either sign are 4, 7, 9, 12 by finite enumeration.
In particular $n_m=\Theta(m)$.

Recall that an actual pair of units p,q acts by
$$
 P_p(X,Y)=((1+p\ell x)X,Y+p\ell X+p),\qquad
 Q_q(X,Y)=(X+qzx(Y+z),Y),\quad z=Y_0,
$$
in order P then Q, using the **updated** z. Both maps
are permutations, so one can extend a full level by a fixed
pair. For the lower bound discard one q choice whenever
the updated z vanishes. Counts ending in zero and nonzero
then evolve from $(0,1)^t$ by the matrix
$\left(\begin{smallmatrix}0&1\\4&2\end{smallmatrix}\right)$.
From a nonzero z just one p gives zero. From zero both
p give nonzero. The total has initial values 1,3 and
$U_{n+2}=2U_{n+1}+4U_n$, hence $U_n\le(1+\sqrt5)^n$.

## Two blocks of independent choices

On $Y_0=0$, two successive pairs $(p,p),(-p,1)$ act by
$$
 D_p(X,Y)=((1-p\ell x)(X-xY),(1+p\ell x)Y).
$$
Pairs $(1,-1),(-1,1)$ act by
$$
 C(X,Y)=((1-\ell x)((1+\ell x)X+x(Y+\ell X)),
               (1-\ell x)Y+xX).
$$
Both identities follow by substitution. Both keep $Y_0=0$.
D fixes $Y_1$ and C adds $\ell$ to it.

For r positive use r heights numbered 0 to $r-1$.
At each height use two copies of the list $D_+,D_-$
in application order. A choice $c_h=0,1,2$ reverses the
order in the first $c_h$ copies at height h. Between
heights insert one $D_+$. This costs $10r-2$ pairs.
The total diagonal entries A and B are the products of
$1-p\ell x$ and $1+p\ell x$, independent of the choices.
Write $R=(1+\ell x)/(1-\ell x)$. At each step the first
coordinate divided by the running first diagonal product
decreases by $xY$ times the **preceding** ratio of the two
products (second over first), where Y is the block input.
The ratio before each copy at height h is $R^h$. Hence
the final first coordinate changes relative to all zeros by
$$
 x A Y (R-R^{-1})\sum_{h=0}^{r-1} c_h R^h .
$$
The second coordinate is always BY. For $Y_1\ne0$
the prefactor has order three. The polynomials
$1,R,\dots,R^{r-1}$ form a basis modulo $x^r$, by triangular
change from the powers of $R-1$, of order one. Thus at
$m\ge r+2$ the choices freely and uniquely prescribe
$X_3,\dots,X_{r+2}$ without changing lower slots.

## Targeting both lists

If the final $z=Y_0$ is nonzero, reserve a final pair
$(-z,1)$ and undo it on the target. This gives second
constant zero. Reserve immediately before that pair (or
at the end if z vanishes) zero to two C steps so the
target before this suffix has $Y_1=-\ell$. Use

1. a prefix of at least nine pairs,
2. a block with $r=m-3$,
3. one C,
4. a block with $r=m-2$,
5. the reserved suffix.

The last four costs total at most $20m-54+2+5$. Undo
them with zero choices to find the needed prefix output
through slot three. Its $Y_1=\ell$. Reach those slots by
the nine-pair table and padding with a fixed pair repeated
as needed, undoing the padding before table lookup.
The table is obtained by starting at the constant state
and replacing each level with the union of its four images.
[The replay](linear.py) checks the exact size $3^7$ at
level nine for each sign.

In the first block $X_3,\ldots,X_{m-1}$ are free. Through
C they vary $Y_4,\ldots,Y_m$ freely via $x\Delta X$.
The second block multiplies this variation by a fixed unit,
so one can set precisely the required Y. There $Y_1=-\ell$
and the second block independently sets $X_3,\ldots,X_m$.
Neither adjustment spoils $X_0,\ldots,X_2$ or
$Y_0,\ldots,Y_3$ before the suffix. This proves the bound.

For a distributional version fix any input agreeing with
the starting point through slot three. Choose z uniformly,
undo the possible final pair, then sample just $X_1,X_2$
and $Y_1,Y_2,Y_3$ uniformly on that zero fiber. Complete
higher slots arbitrarily, for example by zeros, when
selecting the prefix and suffix. The C steps preserve
agreement on those five slots in both directions. The two
blocks therefore biject their $2m-5$ trits onto the remaining
coordinates before the suffix for **every** fixed such input.
Independent uniform trits give a uniform output, using
a word distribution independent of the higher input.
Taking the low quotient after undoing the final pair matters
because P can mix $X_3$ into $Y_3$.

## Consequence for division depth

Use the [triangular construction](../cost32/triangular.py)
with d divisions and r subsequent silent slots, $m=d+r+6$.
Realize its initial lists in $20m-38$ pairs and append its
d forward pairs. In raw orientation pair j starting at zero
is $(-1,1)$ initially, then $((-1)^j,(-1)^j)$ for $j>0$.
Indeed the normalized construction reverses orientation
after each step, and multiplying both arrays and both
digits by the same sign commutes with the pair action.
Final normalization is by $(-1)^d$. The unit count is
$$
 1+2(20m-38+d)=42d+40r+165.
$$
Thus no sublinear bound in word length can hold for the
number of divisions in this sparse test. For $d=24,r=12$
the [explicit words](linear.txt) use 1653 units at either
sign. These conclusions concern the projected sparse
calculation. They do not prescribe midpoint values or
derivative orders.
