# Sparse support along unit pairs and a new directed record

Base `45377255f85c452803039c3a5f87e2ad00fbd7cc` · [Forecast](prediction.md) · [Recursion and ghosts](expected.txt) · [Precursor replay](precursor.txt)

**The comparison slots are forced by the unit recursion, but they can
all vanish.** The first silent examples in the unit-pair search are
four length-13 ties. For instance append `0011` or `0022` to
$v=$ `12111111212220122011`. With final digit $c=1,-1$ respectively,
$$
(d,e,\alpha,\beta)=(275562,314928,1,-c),\qquad
B^7+cA^8=-c\,t^{2211084}+\cdots .
$$
Thus $J=6588$ and $J/d=122/5103$, improving the previous
[365/15309](../record/README.md). This gives a lower bound for
each matching sign. Boundedness remains open. The calculation below
uses the earlier research estimates for a double-zero entrance.

## Support lemma

Write $m=3^j$. At cutoff C call the slots $C-m/3^i$, $0\le i\le j$,
in increasing order. Only degrees strictly below C are constrained.
Suppose a series X is supported on these slots there. If $C\ge 2m$,
its square below $2C-m$ has the slots for that cutoff, with list
$$
 (X_0^2,-X_0X_1,\ldots,-X_0X_j).
$$
Here subscripts index slots. A term outside the window cannot
contribute, and two noninitial terms have degree at least
$2C-2m/3$. The cross coefficient is $2=-1$.

Start with **any safe unit-ending seed** of first order 2 and
second order at least 4. After j successive pairs of arbitrary
nonzero digits the order of A is $2m$. The responses A and B are
supported on the slots below $3m$ and $5m$, respectively. In
particular B has order at least $4m$. This includes steps where the
second order is strictly larger. We prove the claim by induction.
It holds at $j=0$ by the seed orders.

Append the units a then b, writing Y,Z for the responses after a.
By the [unit formulas](../../../lean/WittCarryAtlas/Ternary/UnitResponse.lean)
and the [auxiliary bound](../../../lean/WittCarryAtlas/Ternary/CrossingWindow.lean),
$$
 Y=B-aA^2,\qquad Z=A^3+aA^4+O(t^{9m}).
$$
Indeed the initial $P=6m$ and $3\operatorname{ord}B\ge12m$ permit
the auxiliary cutoff $9m$, and the other unit terms start at
$10m$ or later. Thus Y uses slots below $5m$. The cube of A
uses the slots below $9m$ except the last, by Frobenius.
Since $A=A_0t^{2m}+O(t^{2m+2m/3})$, its fourth power agrees with
$A_0t^{6m}A$ below $9m$ and uses the slots except the first.
Consequently Z has order $6m$ and uses precisely the allowed positions.

At this intermediate step $P=12m$, since Y has order at least
$4m$. By [Safe.unit_cube](../../../lean/WittCarryAtlas/Ternary/FourBranches.lean),
$$
 A'=Z-bY^2,\qquad B'=Y^3+O(t^{15m}).
$$
The square lemma at $C=5m$ and Frobenius now give the required
supports at $9m,15m$. The initial coefficient of Z survives in
$A'$ since $Y^2$ starts at or above $8m$. Safety and unit endings
persist, completing the induction.

More explicitly put $x=A_0$, $z=Y_0$. With missing rightmost entries
of A treated as zero, the update in [check.py](check.py) is
$$
\begin{aligned}
 Y_0 &= B_0-a, & Y_i&=B_i+a x A_i\quad(1\le i\le j),\\
 A'_0&=x, & A'_1&=A_1+a-bz^2,\\
 A'_i&=A_i+a x A_{i-1}+b z Y_{i-1}\quad(2\le i\le j+1),&&\\
 B'&=(Y_0,\ldots,Y_j,0).
\end{aligned}
$$
This proves a closed recurrence on two lists even when $z=0$.

## Initial zeros and coverage

For $0^n c$ with c a unit, the seed lists are always $(-c),(c)$.
For $n=0,1$ use the defining ghosts through degree 4, replayed in
the script. The empty word is safe and appending its first zero
is safe since the empty word does not end in a unit. For $n\ge2$
the [two-zero bounds](../../../lean/WittCarryAtlas/Ternary/GapScale.lean)
give safety by `Safe.zero_again`, depth one by `Safe.double_depth`
from depth one at the first zero, and auxiliary order at least six
by `Safe.double_aux`. The second order is greater than two by
`Safe.high_zero`. Thus appending c gives leading terms from
$-c A^2$ and $c A^4$ respectively. Initial zeros cannot change
either list at **any** later unit-pair level.

The archive check walks backward from the depth-54 targets and
from parent 709 of the [depth-162 targets](../paths/README.md).
All incoming digits through the indicated pairs and seed digit are
units. The preceding vertices are reached only by zeros. Thus these
two complete spectra fit the induction, subject to the archive
reduction. At larger depths this note covers the displayed seed
and unit-pair family. It does not classify arbitrary intervening zeros.
No archive assumptions are needed to generate the unit examples.

## What the child determines

At a tie $B_0=s\ne0$ put $g=s(A+B), E=sB-A^2$ and
$G=g/t^{2m}, F=E/t^{4m}$. Below m both G and F use only the
offsets $d_i=m-m/3^i$. Their slot readings are
$$
 G_i=sA_i,\qquad F_0=0,\qquad F_i=sB_i+A_0A_i\ (i>0).
$$
These give both gaps through offset $2m/3-1$. Every reading is
intrinsic under invertible substitution over $\mathbf F_3$. Each
absolute degree $r=C-3^h$ is even, with $C=3m$ or $5m$,
and $3^h$ divides r. The first possible change to its monomial
is at or above $r+3^h=C$ by Frobenius.

Together with s these readings determine both lists by inversion.
In particular for the **immediate parent** Y,Z of a tie after a
pair, its entire Y list is the child's B list without the last
zero. With either candidate b, its Z list is the child's A list
plus b times the square list for Y. The resulting two candidates
differ at the second slot since $Y_0\ne0$. Both can arise, as
`111112122` and `111212111` show by [replay](expected.txt).
Thus the intrinsic window recovers the parent first list and two
possibilities for the second. This does not preclude further
separation by deeper coefficients.

## The first silent level

Let $H=g^7+g^5E+E^3$, $u=G_0$. The gaps give
$t^{-14m}H\equiv G+uF+t^{-2m}F^3\pmod{t^m}$ by the
[third-scale calculation](../tripling/README.md). The only possible
nonzero coefficients are therefore
$$
 [t^{14m+d_i}]H=G_i+uF_i+F_{i+1},\qquad F_{j+1}=0,
$$
since $(d_i+2m)/3=d_{i+1}$ until the last nonintegral index.
This predicts every possible first position **inside the window**.

| j | m | unit ties | distinct list pairs | silent through $15m-1$ |
|---|---|---|---|---|
| 3 | 27 | 80 | 48 | 0 |
| 4 | 81 | 352 | 148 | 0 |
| 5 | 243 | 1344 | 422 | 0 |
| 6 | 729 | 5504 | 1254 | 4 |
| 7 | 2187 | 21760 | 3694 | 56 |
| 8 | 6561 | 87552 | 10990 | 268 |

The search enumerates all unit words of length $2j+1$ at each
listed level. Silence at level 6 refutes the forecast. On all four
silent ties [integer ghosts](expected.txt) through degree $5m+27$
verify the complete lists and give $\operatorname{ord}H=10962=15m+27$.
The sign is read directly. The formula for H in this longer check
uses the full powers of G and F. Replacing g by $sA$ in that
calculation is exact within the window since $4m>3m+27$.

## Independent measurement beyond the transfer cutoff

The [directed transfer](../paths/README.md) gives only $J\ge6561$
here. Instead append `0122011` for trigger 2 or `0211022` for
trigger 1, calling the result v. The ties are safe and unit-ending.
The two zeros inside this suffix follow ties as in the
[directed entrance](../next/README.md). For all four v the
[precursor computation](precursor.txt) gives orders $56862,52488$
or $13s',12s'$ with $s'=4374$. The next zero is safe since these
orders differ. The following zero is safe by the two-zero lemma.

Write $x=A(v00)$, $y=A(v)$. One may use $A(v)+B(v)$ in place
of x through relative degree 11907 since the order of $B(v0)$
exceeds $2\cdot52488$. The [double-zero calculation](../entrance/README.md)
uses these orders and safety to give, after `00cc` on v,
$$
 A_{\rm final}=x^2 y^3+O(t^{6\cdot52488}),\qquad
 B_{\rm final}=-c x^6+O(t^{8\cdot52488}).
$$
The matching residual through relative degree 11907 thus agrees
with $-c x^{16}(x^{26}-y^{24})$ since $11907<9s'$. Read
$x^{26}-y^{24}$ after stripping their common degree
$26\cdot52488=24\cdot56862$. All four first differences are at
6588. Their coefficients in replay order are $+1,-1,-1,+1$.
The first case gives the result at the top. This uses neither
an extrapolated transfer nor an assumption about paths outside
the tested family.

## Replay

Python 3, C++17 and GMP, from this directory with assertions enabled.

~~~sh
set -eo pipefail
python3 -B check.py | diff -u expected.txt -
c++ -O3 -std=c++17 precursor.cpp $(pkg-config --cflags --libs gmp) -o /tmp/support-v
/tmp/support-v | python3 -B precursor.py | diff -u precursor.txt -
~~~

The [precursor wrapper](precursor.cpp) and [normalized comparison](precursor.py)
adapt [the previous record check](../record/README.md) to four words
with $D=243$ and inclusive cutoff $265D$. With two padding slots
the packed integer bound is $2^{16}3^{46}<2^{128}$. These are
research calculations with no Lean certificate for the census or record.
