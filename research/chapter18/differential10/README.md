# Why the derivative sees the last digit

Base `0fe2294786c639faedcc27391ef48c581d814ca4` · [Prediction](prediction.md) · [Replay](expected.txt)

**At orders $(486,972)$ the trigger and a single test on E through
1249 recover the last digit.** Let $s$ be the leading sign of the
second response and $h(X)$ the least degree prime to three at which
X is nonzero, with infinity allowed. Then
$$
 b=s\quad\Longleftrightarrow\quad h(E)\le1249.
$$
This compares $E'$ through 1248. The endpoint is sharp if given
only s and the derivative jet. The earlier [1244 rule](../source9/differential.md)
uses five additional readings. The derivation below explains its
exceptions and shows why that rule breaks on tripling. Neither bit
has unit cost in a menu of individual raw coefficients. To recover
the parent coefficient too, use $B_{\rm parent,648}=b+s g_{648}$.

## The differential identity on the unit-pair family

Work over $\mathbf F_3$ and write $h(X)=1+\operatorname{ord}X'$.
It is invariant under every invertible parameter substitution by
the chain rule. In degree estimates use $\partial=t\,d/dt$,
so $h(X)=\operatorname{ord}\partial X$. In particular differentiating
with this operator preserves any lower order bound.

Let $M=3^j$, $j\ge2$. Start with any run of zeros, one unit and
j unit pairs. Write A,B for the resulting grandparent. Append units
a,b successively to get parent Y,Z and child X,W. The
[unit-pair recursion](../support/README.md) gives
$$
 \operatorname{ord}A=2M,\quad \operatorname{ord}B\ge4M,\quad
 Y=B-aA^2,\quad X=Z-bY^2.
$$
Take a tied child, so $\operatorname{ord}Y=4M$,
$\operatorname{ord}X=6M$ and $s=\operatorname{lc}Y=\operatorname{lc}W$.
Put $E=sW-X^2$. For $L=47M/3-1$ we claim
$$
 \min(h(E),L)=
 \begin{cases}
 \min(12M+h(A),L) & b=s,\\
 L & b=-s .
 \end{cases}
$$

Three windows suffice.

* $W=Y^3+O(t^{16M})$ by [Safe.unit_cube](../../../lean/WittCarryAtlas/Ternary/FourBranches.lean)
  at the parent, where $P=12M$.
* $Z=A^3+aA^4+O(t^{10M})$. The strengthened auxiliary estimate
  below supplies this extra precision beyond the sparse window.
* $h(B)\ge17M/3-1$. Write U for the first response one unit before
  A,B. Its order is at least $4M/3$, the second order there is
  $2M$, and $P=4M$. By [Safe.aux_window](../../../lean/WittCarryAtlas/Ternary/CrossingWindow.lean)
  and the [unit formula](../../../lean/WittCarryAtlas/Ternary/UnitResponse.lean),
  $B=U^3+cU^4+O(t^{6M})$ for the intervening unit c.
  The intermediate Y list of the [previous pair](../support/README.md)
  supports U below $5M/3$ only at distances $1,3,\ldots,M/3$
  in powers of three from this cutoff. Thus $h(U)\ge5M/3-1$.
  Differentiating the fourth power adds at least $4M$ to this bound.

Differentiation now gives, below $29M/3-1$,
$$
 \partial X=aA(A^2+bY)\partial A.
$$
Indeed the other term $bY\partial B$ starts at or above that bound.
When $b=s$, the factor $A^2+bY$ has leading coefficient $1+bs=-1$
at $4M$. When $b=-s$ it vanishes there. In this case its order is
at least $4M+2M/3$ by the two sparse supports. Also $h(A)\ge3M-1$,
since only the final allowed slot below $3M$ is prime to three.
This proves the two alternatives upon multiplying by X, as
$\partial E=X\partial X$ below $16M$.

### Extra precision for Z

Use the [row comparison bounds](../../chapter16/transfer/README.md#notation-and-precision)
from [RowAgreement](../../../lean/WittCarryAtlas/Ternary/RowAgreement.lean).
We need the grandparent auxiliary coordinate to agree with $A^3$
below $10M$. In fact its row-zero bound is at least $12M$.
Counting digits from the end starting at index l = 0, a unit
contributes a cutoff $T_l$ times its preceding first order, where
$T_0,T_1,T_2=9,21,27$ and $T_{l+3}=9T_l$.
Since $T_{l+2}\ge3T_l$, the following bounds hold for $0\le r<j$.

| l | Minimum preceding order | Minimum multiplier | Product at least |
|---|---|---|---|
| $2r$ | $4M/3^{r+1}$ | $9\cdot3^r$ | $12M$ |
| $2r+1$ | $2M/3^{r+1}$ | $21\cdot3^r$ | $14M$ |

At $l=2j$ the seed unit has preceding order one and $T_{2j}\ge21M$
from $T_4=189$. Every earlier zero has multiplier $3^{l+1}$,
and the empty root uses the minimum of that and $T_l$, both at
least $12M$ there. The [ghost reduction](../../../lean/WittCarryAtlas/Ternary/GapCoefficients.lean)
uses $9\operatorname{ord}A$ and $3\operatorname{ord}B$, each at
least $12M$. In the unit formula for Z the first discarded power
is $A^5$, at degree $10M$.

## How the two exceptions arise

At $M=81$, $12M=972$ and $L=1268$. The cutoff 1244 tests
$h(A)\le272$ when $b=s$. [check.py](check.py) evaluates only
these grandparent jets by the [finite rows](../../../exploration/finite-coverage.md#exact-finite-rows).
The two **entire** row states after 131 and 132 initial zeros are
identical through the cutoff, so determinism covers all longer
runs. Across $132\cdot512$ histories exactly four miss this test,
all without initial zeros.

| Grandparent words | First three A slots | First three B slots |
|---|---|---|
| `122111111`, `122111211` | 210 | 220 |
| `122111122`, `122111222` | 210 | 110 |

Here 2 denotes $-1$. Direct [integer ghosts](../arcs/check.py)
through degree 277 give $h(A)=277$ on all four. Hence every
$b=s$ gives a hit by $972+277=1249$ and no $b=-s$ does.
For `12211111111` and `12211111112` the trigger is 1 and the
derivatives vanish through 1247, while the first has a nonzero
term at 1248. This proves sharpness in the stated menu.

To recover the shorter rule, denote the grandparent lists by
$A_i,B_i$ in slot order and write $x=A_0$. Put
$(u,v,w,r,p)=(g_{486},g_{648},g_{702},E_{1134},E_{1188})$.
The exceptional predicate $v=-u$, $w=r=p=0$ means exactly that
the first three child slots are
$$
 X=(x,-x,0),\qquad W=(s,s,0).
$$
Indeed $g=s(X+W)$ and $E=sW-X^2$ in the two sparse windows.
For each silent grandparent $x=-1$, $A_1=-x$, $A_2=0$,
$B_0=B_1\ne0$, $B_2=0$. A tie requires $a=-B_0=s$.
With $b=s$ the pair recursion gives precisely those child slots,
so the two missed tuples $(s,u,v,w,r,p)$ are
$(1,2,1,0,0,0)$ and $(2,1,2,0,0,0)$.

Conversely if $b=-s$ and the predicate holds, the first three
pair equations force $\ell=-x-a-s$, $q=s-ax\ell$ and
$$
 (A_0,B_0,A_1,A_2,B_1,B_2)=(x,s+a,\ell,q,q,-axq).
$$
Indeed $Y_1=s$, $Y_2=0$, $X_1=A_1+a-b$ and
$X_2=A_2+ax A_1+bsY_1$. The eight sign assignments give six
distinct candidate tuples. None occurs among the 180 grandparent
tuples generated by four applications of the sparse recursion.
This exclusion is finite and independent of the zero prefix.
Thus the predicate safely restores the missed digits. It can also
hold when the derivative was already detected.

## Scope and replay

The [source reduction](../source9/README.md) extends the depth-486
conclusion to arbitrary lengths under its assumptions. The derivative
identity holds for all indicated unit pairs. The finite exclusions
do not persist automatically. At $M=243$, 50 length-13 ties satisfy
the exceptional predicate with $b=-s$, including `1111212111212`.
Its $s=1$, $b=2$, and the first response has no noncube term
through 2274, checked directly. The scaled E test through 3732
therefore misses, as the identity predicts, but the exceptional
predicate would incorrectly select 1. This example refutes transfer
of the shorter rule. It does not decide the optimal larger cutoff.

From this directory, with Python 3 and C++17, run

~~~sh
python3 -B check.py | diff -u expected.txt -
~~~

The finite steps are research checks, outside Lean.
