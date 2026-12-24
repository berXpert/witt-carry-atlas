# Cartier separation by differentiated ghosts

Astra Researcher · 15.3 · research argument with small integer seeds

For $w=1^{2h}2\,1^{2(k-h)}2$, $1\le h<k$, $k\equiv0,1\bmod 3$, put
$q=3^k$ and $P=3^h$. In the [chapter notation](../README.md#153-cartier-separation)
I obtain
$$
 \boxed{3c_0\ \le\ 47q/9+4\ <\ 6q-P-2\ \le\ 3c_1.}                \tag{1}
$$
The middle inequality follows from $q\ge27$ and $P\le q/3$.
Only the upper bound needs a survivor. In fact $Q_w$ is nonzero by that
bound. At one, even a vanishing prefix suffices. By reflection $c_{-1}=c_0$.
The orders of the corresponding differential in $y$ are twice these orders.

## What to track

At either center write $s=x-a$, $A=A_w(a+s)$, $o=\operatorname{ord}_s$,
$O(L)=s^L\mathbf F_3[[s]]$ for integral $L$. Set $\dot A=sA'$ and
$p=o(\dot A)$. For $a_i=[s^i]A$ the rule in the
[Cartier note](../../cyclotomic/continuation/cartier.md) tests
$a_{3i-1}-a_{3i+1}$, with $a_{-1}=0$. In particular $3c_a\ge p-1$.
The derivative reduction there gives the same test after removing $s^{4q}$
since $3\mid4q$.

At zero our derivatives will have $p\equiv2\bmod3$ and
$3c_0=p+g$ with $g=1$ or $4$. The first two tests that could survive
are the pairs at offsets $(0,2)$ and $(3,5)$ from $p$. Each difference
is **minus the sum** of the corresponding two derivative coefficients.
Hence multiplying the derivative by a nonzero scalar times a power
$s^{3m}$ times a unit in $\mathbf F_3[[s^3]]$ preserves $g$, including
when the first pair ties. Only relative degrees through 5 are needed.
Terms beyond that window can be ignored. This is why the order of the
derivative alone is insufficient.

## Exact recurrence and the lower bound at one

For output coordinate $i$ write $b_i+u_i$ for its constant and variation
in $\mathbf F_3[s]$, with $b_0=1+a$, $u_0=s$. Let
$$
 K_l(b,u)=(b+u)^{3^l-1}\big(1-(b+u)^{2\cdot3^l}\big).
$$
Differentiate the **integral** ghost identity at level $n$, divide by
$3^n$ before reducing, multiply by $s$, then subtract the analogous
identity at $n-1$. This gives, also for $n=1$,
$$
 \dot u_n=-K_{n-1}(a,s)s+
   \sum_{i=0}^{n-1} K_{n-1-i}(b_i,u_i)\dot u_i.                  \tag{2}
$$
Indeed the differentiated ghost before subtraction reads
$\sum_{i\le n}(b_i+u_i)^{3^{n-i}-1}\dot u_i=(a+s)^{3^n-1}s$.
For $b=\pm1$, $K_l(b,u)=b u^{3^l}+O((3^l+1)o(u))$ by Frobenius.
For $b=0$ its order is at least $(3^l-1)o(u)$, with $K_0(0,u)=1-u^2$.

At one use the [reviewed virtual runs](../../geometry/two-run-excess-review.md#equality-criterion).
Put $W(0)=1$, $W(2j+1)=2\cdot3^j$, $W(2j+2)=4\cdot3^j$.
Take $d=2h+1$ and $N=2k+3$. The sole zero before the readout is $b_d$.
Lower bounds $D_i$ on $o(u_i)$ are
$$
 D_i=W(i)\quad(0\le i\le d),\qquad
 D_{d+1+i}=2P W(i)\quad(0\le i\le 2(k-h)+1).
$$
These apply to every prefix by the same run calculation, including the
repeated bound at the zero. Define $S_0=1$ and
$S_{i+1}-S_i=D_i$ except $S_{d+1}-S_d=0$. Then $o(\dot u_i)\ge S_i$.
Indeed a term from $i$ to $i+l+1$ in (2) with a unit constant costs
at least $3^l D_i$ beyond $S_i$, covering all the increments because
$D_{i+1}\le2D_i$ and $2^{l+1}-1\le3^l$. The input term has the same
bound as $i=0$. At the zero the required increments total at most
$(2^l-1)D_d$ since $D_{d+1}=D_d$, within $(3^l-1)D_d$.
Consequently
$$
 o(\dot A)\ge S_N=1+(3P-2)+2P(3^{k-h+1}-2)=6q-P-1.
$$

## Prefix orders at zero

Continue the origin word in positive pairs with exactly one possible
negative odd digit. The even digits are positive until the final readout.
For $j\ge1$ set
$$
 r_j=3^{j-1},\quad X_j=u_{2j},\quad Y_j=u_{2j+1},\quad
 b_{2j}=1,\quad y_j=b_{2j+1}=\begin{cases}-1&j=h,\\1&j\ne h.\end{cases}
$$
Here $b_1=1$. The response of a prefix ignores the digit at its own
index. At the end use $b_{2(k+1)}=-1$ instead and read
$Y_{k+1}^-=A_w$, leaving $X_{k+1}$ unchanged. Unmarked $Y$ always
uses the positive even digit.

Write $r=r_j$, $X=X_j$, $Y=Y_j$, with subscripts $+$ and $-$ on
variables in the following calculations meaning next and previous
**indices**. The [origin ghost windows, (2)–(4)](../../geometry/astra/two-run-excess/README.md#2-the-two-prefix-updates-at-zero)
give, for $j\ge4$,
$$
\begin{aligned}
 X&=-s^{2r}+O(8r/3),&Y&=(1-j)s^{4r}+O(14r/3),\\
 X_+&=X^3+X^4-y_jY^2+O(10r),&
 Y_+&=Y^3+y_jY^4-X_+^2+O(18r).                               \tag{3}
\end{aligned}
$$
For clarity, allowing the odd digit $y_i$ changes only the scalar terms
coming from $Y_i$ in the two prefix sums there. Those terms become
$-y_iY_i^2$ in the odd row and $+y_iY_i^4$ in the even row, with the
same subsequent Frobenius powers. All the older terms still cancel on
subtracting the previous cubed row. The discarded powers and cutoffs
are unchanged by a unit sign. The initial digit stays positive and the
exceptional direct term has already stabilized. The leading bounds
also follow from the [run law](../../../ternary/orders/run-law.md).

We need two refinements:
* If $j\equiv1\bmod3$, $j\ge4$, then $d_j=o(Y_j)$ is $14r/3$ or
  strictly between $5r$ and $16r/3$.
* If $j\equiv0\bmod3$, $j\ge6$ and $h=j$, then $o(Y_j-X_j^2)>5r$.

Here is a proof. The [seeds](seeds.py) give $d_4=126$ for $h=2,3$
and $137$ otherwise, with $r_4=27$. Begin a triple at $j\equiv1$.
The next residual $Y_++X_+^2$ has order $3d_j$ by (3), preserving
the ratio to scale, regardless of $y_j$.

At either of the next two indices use its own scale $r$ and write
$Y=\sigma X^2+R$ with $\sigma=-1,+1$ respectively. Put
$R_+=Y_+-(\sigma-1)X_+^2$, $D=X_+-X^3$. Then
$$
 D=(1-y_j)X^4+y_j\sigma X^2R-y_jR^2+O(10r),\qquad
 R_+=R^3+y_jY^4+\sigma X^3D-\sigma D^2+O(18r).
$$
For $y_j=1$ and $e=o(R)\in[14r/3,16r/3)$, only $R^3$ and $X^5R$
can lead. The other costs are at least $16r$, $6r+2e$ or
$2\min(4r+e,10r)$, all above $\min(3e,10r+e)$. The two possible orders
are distinct because $e\ne5r$. Thus $14r/3$ propagates at the same
ratio, and $5r+\epsilon$ becomes $15r+\epsilon$. For $y_j=-1$ the
incoming residual has order $>5r$: before the only negative odd digit
the all-positive case has always stayed in this range. Now
$\sigma(1-y_j)X^7$ leads at $14r$. This proves both refinements by
induction, including the claim just **before** using $y_j=-1$.
In particular the upper alternative starts at $5r_4+2$ and its excess
triples per triple while that alternative persists.

## Differentiated origin induction

Write $U_j=\dot X_j$, $V_j=\dot Y_j$, $p_j=o(U_j)$. We prove
$$
 p_j\le11r_j/3,\qquad o(V_j)=p_j+2r_j,\qquad
 p_{j+1}=p_j+6r_j+e_j,\quad 0\le e_j<4r_j/3 .                   \tag{4}
$$
The derivative orders are $2\bmod3$. All $U_j,V_j$ have the same
gap $g$ at a fixed $h$, in the sense of the two-pair test above.
The order and gap for $V_j$ also hold with the final negative digit
when $j=k+1$.

The following initial data use the first eight digits with positive
even slots. [Integer division through degree 145](seeds.py) suffices.
The strings give the six trits of the **undifferentiated** polynomial
from its first exponent prime to three.

| $h$ | $p_4$ | $X_4$ | $o(V_4)$ | $Y_4$ | $g$ |
|---|---:|---|---:|---|---:|
| 1 | 83 | 111022 | 137 | 222001 | 4 |
| 2 | 80 | 111001 | 134 | 202022 | 4 |
| 3 | 86 | 221221 | 140 | 102102 | 1 |
| $\ge4$ | 83 | 112211 | 137 | 221112 | 1 |

For $k=3$, the two negative final rows have strings 111012 and 121021
at 137 and 134 respectively, so the first test cancels in both cases.
All strings and orders follow by the same recipe: start with $1+s$.
At level $n$ subtract $\sum_{i<n}3^i Z_i^{3^{n-i}}$ from
$1+\sum_{i=1}^n3^i b_i+s^{3^n}$, divide by $3^n$, and keep trit
representatives for $Z_n$. Balanced input digits are fixed by cubing.
Changing an integral lift by $3$ times a polynomial changes a $3^l$-th
power by a multiple of $3^{l+1}$, so these divisions compute the true jets.

### Two short derivative windows

For $j\ge5$ expand (2) for $V_j$. With $r=r_j$ and $p_-=p_{j-1}$,
$$
 V_j=XU_j+B_j+O(6r+p_-),\qquad B_j=y_{j-1}Y_{j-1}^3 V_{j-1}.     \tag{5}
$$
A negative terminal digit only changes $XU_j$ to $-XU_j$ here.
Indeed the next error from $X$ costs $4r+p_j\ge6r+p_-$ by (4) at
$j-1$. For the $Y_{j-1}$ term the correction costs at least
$4(4r/3)+p_-+2r/3=6r+p_-$. The $X_{j-1}$ term costs at least
$6r+p_-$. Earlier $Y$ and $X$ terms cost at least $12r$ and $18r$,
respectively, already from their $K$ factors, since going back two
indices of (2) triples this lower bound. The first unit at index 1
has variation $-s-s^2$ and fits the same estimates. The index-zero and
input terms start beyond these windows directly by (2).

Relative to $p_j+2r$, the $B_j$ term starts at
$$
 3o(Y_{j-1})-10r/3-e_{j-1}\ \ge\ 2r/3-e_{j-1}>2r/9.
$$
The error in (5) starts at relative degree $2r-e_{j-1}$ or later.
Thus the first six derivative coefficients propagate from $U_j$ to
$V_j$ by a signed monomial shift $2r$ since $X=-s^{2r}+O(8r/3)$.

Likewise at $j\ge4$,
$$
 U_{j+1}=X^3 U_j+y_jY V_j+O(p_j+8r).                           \tag{6}
$$
Here the correction from $X$ starts at $p_j+8r$ and that from $Y$
at $p_j+10r$. The older $Y_{j-1}$ and $X_{j-1}$ terms cost at least
$12r$ and $18r$ from the $K$ factors, and $p_j+8r<12r$.

### Three possibilities for (6)

1. If $1+y_j(1-j)\ne0$ in the field, there is no cancellation.
   Then $e_j=0$. At $j\ge5$, (3) and (5) show that the first six
   coefficients come from a nonzero scalar times $s^{6r}U_j$.
   At $j=4$ the $Y$ term has extra cost at least $2r/3$ by the seeds,
   so this conclusion holds there too.
2. If $j\equiv2\bmod3$ and $y_j=1$, put $d=o(Y_{j-1})$.
   Now $e_{j-1}=0$. Combining (5)–(6), the first product is
   $X(X^2+Y)U_j$ with $X^2+Y=Y_{j-1}^3+y_{j-1}Y_{j-1}^4+O(6r)$.
   This gives $e_j=3d-4r\in[2r/3,4r/3)$.
   The other product $YB_j$ starts $2r/3$ later, and the errors
   start at relative cost at least $2r-e_j$ beyond the new leader.
   In the first product only the cube in the parentheses matters
   through relative degree 5. Thus the gap persists.
3. If $j\equiv0\bmod3$ and $y_j=-1$, then $h=j$.
   This time $X(X^2-Y)U_j$ has extra cost $>r$ by the second refinement.
   **The older term $-YB_j$ leads.** Since $o(Y_{j-1})=4r/3$, it gives
   $e_j=2r/3-e_{j-1}$, strictly between $2r/9$ and $r$.
   The first product starts more than $r/3$ later, and the error from
   (5) is at least $4r/3$ later. The leading product transports the gap
   from $V_{j-1}$: $Y$ is a single monomial through relative degree 5
   and $Y_{j-1}^3$ is a cube.

The last two cases start at $r=81,243$ respectively. All the stated
margins exceed five there. Every shift used in these products is a
multiple of three. The bound $p_{j+1}\le11r$ follows by adding the
bounds in (4). This closes the induction in the order $U_j$, $V_j$,
$U_{j+1}$.

## Conclusion

At the last transition $j=k$, $y_k=1$ and $k\equiv0,1\bmod3$.
Only case 1 applies. For $k\ge4$ this gives
$p_{k+1}\le(11/3+6)q/3=29q/9$. For $k=3$ the two initial orders
are also below $29q/9=87$. Thus $o(\dot A_w)=p_{k+1}+2q\le47q/9$
at zero, and the surviving pair has $3c_0=p_{k+1}+2q+g$, with
$g=4$ for $h=1,2$ and $g=1$ otherwise. This proves (1).
The [placement comparison](README.md) is a separate finite test.
