# Level seven · The differential endpoint at depth 4374

Base `8ae92ce7a663253a1773e3c2b5474eb3b5cee05e` ·
[Initial prediction](prediction.md) · [Zero-prefix prediction](zeros-prediction.md)

Take a run of any number of zeros followed by fifteen units with
final orders $(4374,8748)$. Write s for the leading sign of the
second response and d for the final digit. With
$E=sB_{\rm final}-A_{\rm final}^2$,
$$
 d=s\quad\Longleftrightarrow\quad [E]\ne0\text{ in }H^1(C_{11291}).
$$
Thus **11290** is the sharp inclusive endpoint with s and the
class. The prediction was ten degrees too high. The sharp pair
`211112121211111` and `211112121211112` has $s=1$ and first sign 1.
Its two classes through 11290 are respectively $2t^{11290}$ and zero.
The [direct ghosts](direct.txt) check both through 11419.

This is a research calculation for the indicated family. It does
not classify histories with internal zeros or price individual probes.
The [complex](../cohomology/README.md) removes cube monomials. Put
$\partial=t\,d/dt$ and $h(F)=\operatorname{ord}\partial F$,
allowing infinity. Tests of h are invariant under invertible parameter
changes by the chain rule.

## Three pairs with a short input window

Use actual responses A,B after the zeros and the first nine units.
Call the remaining units $i,j,a,b,c,d$ in order. The [sparse
recursion](../support/README.md) gives the following orders.

| Suffix since nine units | First | Second |
|---|---|---|
| empty | A of order 162 | B of order at least 324 |
| i | U of order at least 324 | V of order 486 |
| ij | X of order 486 | W of order at least 972 |

Put $P=X^2$, $Y=W-aP$, $z=Y_{972}$, $s=z-c$. Ties have
$s\ne0$. For the pair ab the [wider operation](../compose/README.md#derivation-and-a-wider-operation)
at scale 243 uses
$$
 Q=aP^2-bY^2.
$$
At the following scale 729 the leading multiplier for cd has
factor $1+ds$. Opposite digits give zero class throughout the
window. For a matching digit the multiplier is nonzero and the
total shift is $6\cdot243+10\cdot729=8748$. Thus
$$
 \min(h(E),11291)=\min(8748+h(Q),11291).
$$
The intermediate exclusive cutoff is $11291-7290=4001$,
below both $17\cdot243-1=4130$ and $17\cdot729/3-1=4130$.

### Selecting the corrections

Only the derivative of Q through degree $2542=1944+598$ is
needed. Differentiate before truncating:
$$
 \partial Q=-a(P+bY)\partial P+bY\partial W.
$$
Write $T=P+bY$. In this paragraph offsets for P,T,Y,W are measured
from 972. The first noncube offset of P lies between 242 and 364.
The lower bound follows from sparse support. The upper bound is an
explicit assertion on every visited prefix. The first noncube offset
of W is at least 404 by the window below.

* If $1+bz\ne0$, T has nonzero constant after stripping its order.
  The first noncube offset of P is exactly that of Q measured from
  1944. The W term is too late.
* Otherwise T vanishes below offset 162 by the sparse gaps.
  In the first product the last needed offsets of T and P are
  $598-242=356$ and $598-162=436$. In the second product Y
  is needed only through $598-404=194$, but $\partial W$ is needed
  through offset 598. This additional term is retained even when
  the two products start together.

Consequently X through degree 922 suffices. With $O(n)$ denoting
order at least n, the required formulas are
$$
\begin{aligned}
 U&=B-iA^2,\\
 V&=A^3+iA^4+A^5+O(972),\qquad X=V-jU^2,\\
 W&=U^3+jU^4+O(1458),\qquad
 \partial W=jU^3\partial U+O(1571).
\end{aligned}
$$
The value formula for W is used only through degree $972+356$.
At higher degrees only its derivative enters. Since $h(U)\ge404$
by sparse support, $h(W)\ge972+404$. The cube in V needs A through
307, its fourth power needs A through 436, and the fifth power
only through 274. Both $U^2$ through 922 and $U^4$ through 1570
need U through 598. Therefore **A through 436 and B through 598**
suffice. The implementation uses the same 598 cutoff on both.

### Why differentiation extends the W window

The [unit identity](../../../lean/WittCarryAtlas/Ternary/UnitResponse.lean)
and [row bound](../differential10/README.md#extra-precision-for-z)
give the asserted V formula. At the prefix ending in i,
$\operatorname{ord}U\ge324$ and $\operatorname{ord}V=486$.
[Safe.aux_window](../../../lean/WittCarryAtlas/Ternary/CrossingWindow.lean)
gives $C=U^3+O(1458)$ for the auxiliary coordinate C there.
Every term of W other than $C+jU^4$ starts at 1620 or later.
It remains to show $\partial C=O(1571)$.

Use the [row differences](../../chapter16/transfer/README.md#notation-and-precision)
$L_k=G_{k+2}-\phi G_k$ with $\phi(t)=t^3$. Rational comparisons
mean that coefficient differences lie in $3\mathbf Z_{(3)}$.
The operator $\partial$ preserves this agreement. Tracing $L_0$
back over the last three digits introduces scalar costs
$\Delta_k(e,R)=D_{k+2}(e,R)-D_k(e,R^3)$ for $k=0,1,2$,
with R the corresponding preceding first response lifted integrally.
The minimum orders of R are 162,108,54 respectively. Hence through
1570 the respective power cutoffs are 9,14,29. All earlier costs
vanish by [row agreement](../../../lean/WittCarryAtlas/Ternary/RowAgreement.lean):
the next seven lower bounds are
$81\cdot36,189\cdot18,243\cdot12,729\cdot6,1701\cdot4,
2187\cdot2,6561\cdot1$.
The earlier zero and empty-root cutoffs also exceed 1570.

For both signs the coefficient of $R^k$ in any of these costs,
multiplied by k, is zero modulo $3\mathbf Z_{(3)}$ in the indicated
range. [direct.py](direct.py) checks all 104 rational coefficients
from the binomial definition, using separate indices for the cost
and the power. This multiplication is essential because a coefficient
can have denominator three. Thus $\partial L_0$ vanishes through
1570. The term $\phi G_0$ has integral coefficients supported on
multiples of three, so $\partial G_2$ vanishes there too.

Finally the [normalized ghost](../../../lean/WittCarryAtlas/Ternary/OpposedStart.lean)
is $G_2=\widetilde U^9/9+\widetilde V^3/3+\widetilde C$
for the lifted difference row. Differentiate over the rationals
before reducing. The first two contributions reduce to
$U^8\partial U$ and $V^2\partial V$. The first is above 1570 by
order alone. The second starts no earlier than $972+728$ since
$h(A)\ge242$ and the V formula gives $h(V)\ge486+242$.
This proves the required derivative estimate without asserting
the longer value congruence for C.

## Where the last term comes from

All eight latest unit words have one of four eleven-unit prefixes
shown by [verify.py](verify.py), followed by $a=b=c=d$.
For those prefixes, measured from 972,

* the first noncube term of P is at 271 with coefficient 1,
* W starts at 327 with coefficient 2,
* W has no noncube term through offset 598.

Since $ab=1$, $T=bW$. Only the first product survives in
$\partial Q$, and its first offset is $327+271=598$.
This gives $8748+1944+598=11290$.
The latest cases thus require the first surviving W coefficient
after cancellation. The two leading signs alone give a zero
multiplier at the preceding step.

## Coverage and replay

[zeros.py](zeros.py) and [zeros.cpp](zeros.cpp) use the
[finite-row bounds](../../../exploration/finite-coverage.md#exact-finite-rows)
through 598 and the [existing transition](../decoder/transition.cpp).
The full states at 294 and 295 initial zeros coincide. Determinism
therefore covers every initial zero count. Each nine-unit prefix
uses all four choices of i,j and all four of a,b. There are two
choices of c if $z=0$ and one otherwise, since $z-c$ must be
nonzero. Each has exactly one matching d. The [histograms](zeros.txt)
count 3,209,600 matching representatives at zero counts 0 through
294. All are visible by 11290, and only the eight unprefixed
examples reach that last index.

For the unit control, [direct.py](direct.py) uses integer ghosts
through 1699 at all 2048 eleven-unit words, avoiding the derivative
correction on W. The cutoff follows from $11420-7290-2430=1700$
exclusive in the wider formula. All 10880 matching readings agree
as a histogram with the shorter computation. Of these, 8128 use
the leading term and 2752 the delayed calculation. A trial run
dropped the factor a in the first derivative product. Comparing
the two histograms exposed the error. The corrected run includes
this factor throughout. The final checks also evaluate the sixteen
endpoint words and siblings directly, independently of either
transfer formula.

From this directory with Python 3, C++17 and GMP, run

~~~sh
set -eo pipefail
c++ -O3 -std=c++17 ../../../exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o /tmp/scale12-ghost
python3 -B direct.py /tmp/scale12-ghost | diff -u direct.txt -
python3 -B zeros.py | diff -u zeros.txt -
python3 -B verify.py /tmp/scale12-ghost | diff -u verify.txt -
~~~

The first two scans can run independently. The last command checks
the committed histograms and replays the endpoint mechanism.
No census or endpoint theorem is formalized in Lean here.
