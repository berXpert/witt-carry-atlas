# One scalar coefficient behind two sharp endpoints

Base `baefe26a8def97ba10bf5f6c4cf0e2cf1479dd75` · [Forecast](prediction.md) · [Certificates and replay](expected.txt)

**The same power-ten cost supplies the last noncube term at levels
seven and eight.** A sufficient starting window is the first response
through 12 and second through 18 at `211`, together with the known
preceding orders and signs. The proof follows the two sharp families
in the original parameter. The [level-seven](../scale12/README.md)
and [level-eight](../scale13/README.md) censuses give maximality in
their respective initial-zero families. This note explains attainment
without repeating either census.

Let $e,j,k$ independently be 1 or 2, with 2 denoting $-1$.
Form $w$ by taking the stem `2111`, digit e, and the suffix below.
Append j and then four copies of k.

| Level | m | Suffix in w | First order at w | Two offsets | Last noncube endpoint |
|---|---:|---|---:|---|---:|
| 7 | 81 | `21212` | 433 | 271 + 327 | 11290 |
| 8 | 243 | `2122121` | 1297 | 811 + 975 | 33862 |

In either row, the final trigger is k, and the first noncube term
of the final discrepancy has coefficient $-k$. Reversing the last
digit makes the class zero through the indicated endpoint.

## Why a single delay gives both offsets

Put $h(F)=\operatorname{ord}(tF')$, so h sees the first degree
prime to three. Write A,B for the responses just before the final
digit i of w, with $i=-1$ or 1 respectively. Their orders are
$2m,4m$ with first sign 1. The calculation below gives
$$
 U=A(w)=B-iA^2=-t^{16m/3+1}+O(t^{16m/3+2}).
$$
Write $D=16m/3+1$. By the [differential estimate](../differential10/README.md)
$h(B)\ge17m/3-1>D$. Since $3\nmid D$, differentiation gives
$h(A)=D-2m=10m/3+1$ with noncube coefficient $-i$.

After j let the responses be X,W and put $P=X^2$.
The [unit formulas](../../../lean/WittCarryAtlas/Ternary/UnitResponse.lean)
give $X=A^3+iA^4+A^5-jU^2+O(t^{12m})$ and
$W=U^3+jU^4+O(t^{18m})$. Thus X has first sign 1 and its
first noncube term is at $6m+h(A)$ with coefficient $-1$.
Relative to $12m$, the first noncube term of P is at
$h(A)$ with coefficient 1. W starts at offset $3D-12m=4m+3$
with coefficient $-1$. The [extended auxiliary estimate](../scale12/README.md#why-differentiation-extends-the-w-window)
and its [tripled version](../scale13/README.md#a-direct-control-at-eleven-units)
give $h(W)\ge\min(4D,20m)$. This exceeds
$12m+h(A)+4m+3$ at both scales.

For the last two pairs put $Y=W-kP$, $Q=kP^2-kY^2$ and
$\partial=t\,d/dt$. Then $P+kY=kW$, so
$$
 \partial Q=-W\partial P+kY\partial W .
$$
Only the first product contributes at offset $h(A)+4m+3$
above $24m$. The offset is 1 modulo three, so the Q coefficient
is 1. The [two-pair maps](../compose/README.md) shift by
$18m+90m$ with coefficients 1 and $-k$ respectively.
Indeed $Y_{12m}=-k$, the next trigger is $-2k=k$, and the
second multiplier is $k(1+k^2)$. The final degree is therefore
$132m+h(A)+4m+3$. The intermediate index $42m+h(A)+4m+3$
is strictly below the common exclusive precision $51m-1$.
These facts also explain why j disappears.

## The short prefix and the power-ten cost

Denote by $A_n,B_n,C_n$ the two responses and the auxiliary
coordinate after n digits, with $A_0=-t-t^2$. Here $O(r)$ means
order at least r. Direct [integer ghosts](../arcs/check.py)
through degree 18 at the first three prefixes give
$$
 A_3=t^6+t^9-t^{10}+t^{11}+t^{12}+O(13),\qquad
 B_3=t^{12}+t^{16}+t^{18}+O(19).
$$

The critical $[t^{10}]A_3$ has an independent explanation. Use
[the normalized row differences](../../chapter16/transfer/README.md#notation-and-precision)
$L_r=G_{r+2}-\phi G_r$ where $\phi$ substitutes $t^3$. Appending
the initial 2 gives $L_0=L_1(\varnothing)-\Delta_0(-1,A_0)$
modulo $3\mathbf Z_{(3)}$. Through 10 the empty contribution
has zero Euler derivative modulo three. Indeed the zero-digit
cost there is $t^9/3$, and the unit cost at position one vanishes.
The power-nine cost at position zero also dies on differentiation.
Power ten has coefficient 1 at digit $-1$, so after subtraction
the derivative at 10 is $-1$. The divided powers in $G_2$ start
at 12 or later, hence $[t^{10}]C_1=-1$.
In $A_3=B_2-A_2^2$ the other terms at 10 cancel:
$A_1^4,A_1^5,A_2^2$ contribute $0,1,1$ before their signs.

### Auxiliary corrections used below

In the table the three numbers are the preceding first orders
entering positions zero, one and two of the scalar costs. For
$n=5,\ldots,8$ the word starts `2111` followed by e and enough
of `212` to reach n.

| n | Orders | Inclusive cutoff | $C_n-A_n^3$ through cutoff |
|---|---|---:|---|
| 3 | 4, 2, 1 | 28 | $-t^{27}$ |
| 4 | 6, 4, 2 | 55 | $t^{54}$ |
| 5 | 15, 6, 4 | 109 | $t^{108}$ |
| 6 | 18, 15, 6 | 163 | $t^{162}$ |
| 7 | 36, 18, 15 | 325 | 0 |
| 8 | 54, 36, 18 | 487 | $t^{486}$ |

These follow successively by the [same ghost calculation](../scale13/README.md#the-surviving-scalar-cost).
The cutoffs permit at most powers 9,20,29 respectively.
[check.py](check.py) tests that the only nonzero costs there
are $-T^9/3$ and $-T^{27}$ at positions zero and two. All
earlier costs lie beyond the cutoffs by the
[row bounds](../../../lean/WittCarryAtlas/Ternary/RowAgreement.lean).
In particular the position-three thresholds are at least
81,81,162,324,486,1215 respectively, counting the empty-root
bound for the first case. At position zero let the preceding
order be r. The [unit cube estimate](../../../lean/WittCarryAtlas/Ternary/FourBranches.lean)
gives $B_n=A_{n-1}^3+O(4r)$, so the divided third power in
$G_2$ cancels $T^9/3$ below $10r$ by choosing agreeing lifts.
The ninth power of $A_n$ is out of range. The remaining
$A_{n-3}^{27}$ gives the last column.

## Two polynomial reductions

Let $p=A_5$, $q=B_5$. The first four digits give
$A_4=B_3-A_3^2=t^{15}+t^{17}+t^{18}+O(19)$.
At digit e the square of $A_4$ starts at 30 and its fourth
power at 60. Using the first two auxiliary rows above,
$$
\begin{aligned}
 p&=A_3^3+A_3^4-t^{27}+O(29)
   =t^{18}+t^{24}+t^{27}-t^{28}+O(29),\\
 q&=A_4^3+t^{54}+O(56)=t^{45}+t^{51}-t^{54}+O(56).
\end{aligned}
$$
In particular $p_{28}=(A_3)_{10}$. Put $r=q^2-p^5$.
Then $r=-t^{99}-t^{100}+O(101)$ and $r_{100}=p_{28}$.

Write $x=A_7$, $y=B_7$ and $F=y-x^2$ after the next `21`.
Put $l=q+p^2$. The table and unit identities give
$$
 x=p^3-p^4+p^5+p^6-l^2+O(110),\qquad
 y=l^3+l^4+p^9+O(164).
$$
The powers $p^6,p^9$ represent $t^{108},t^{162}$ in these windows.
In particular $F=p^7+O(135)$ with order 126. The expressions
use the actual series p,q. Their longer unknown terms disappear
only after the following reduction.

Put $L=y+x^2=F-x^2$, $Z=B_8$. Through 325,
$Z=x^3-x^4+x^5+x^6$, where the sixth power collects
$-x^2y^2-x^4y$. For the first delay $U_7$ the signs are `212`
after the seventh digit. Through 433 this gives
$$
\begin{aligned}
 U_7&=L^3+L^4+(Z-L^2)^2\\
    &=F^3-x^7+x^5F+x^3F^2+x^8\\
    &=q^3r^3+p^{16}qr+p^{14}q^2(q^2+p^5).
\end{aligned}
$$
The second line needs x through 109 and y through 163.
The last line is the first weighted certificate, with weights
18,45 on p,q. Since $q^2+p^5=r-p^5$, the contributions at
432 are $-1,-1,-1$. They cancel. Only $p^{16}qr$ contributes
at 433, with coefficient $r_{100}=-1$.

For the second delay $U_8$ use `22121` after the seventh digit.
Write $T=t^{486}$,
$X_9=Z+L^2$, $W_9=L^3-L^4+T$, $R=W_9-X_9^2$.
The unit formula requires $X_9$ through 325 and $W_9$ through
487. Through 1297 the second weighted certificate gives
$$
\begin{aligned}
 U_8&=R^3-R^4-(X_9^3+X_9^4+X_9^5+R^2)^2\\
    &=U_7^3-(F^3+x^7)x^9 U_7+x^{17}F^3-x^{15}T.
\end{aligned}
$$
This identity uses weights $54,126,486$ on x,F,T. It is valid
with $U_7$ known only through 433. Its cube starts at 1299.
The last two terms start at 1296 and cancel through 1297 since
$x=t^{54}+O(72)$ and the other factors are cubes. Finally
$F^3+x^7$ starts with $-t^{378}$, so the coefficient at 1297
is again $-1$. Thus the two offsets at each scale follow from
the same degree-ten input.

## Replay and scope

From here with Python 3 and assertions enabled, run

~~~sh
python3 -B check.py | diff -u expected.txt -
~~~

The script checks the scalar costs, expands both weighted identities,
and compares the delayed orders with direct integer ghosts through
1297. The earlier endpoint checks supply independent full-word
controls. This is a research proof on the listed words. Neither
the weighted identities nor the observed repetition establish a
recurrence at the next scale.
