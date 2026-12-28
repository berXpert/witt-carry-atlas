# D8 · Why the aligned rows lose the same unknown tail

Base `b3fe23e78c8f54234afe098c09cd9bc56cbff045` ·
[Forecast](prediction.md) `bb2fc57` · [Controls](expected.txt)

The D7 padding test $p\alpha=\rho\eta$ follows from the first
visible terms. The same two scalars multiply the unknown high tail
and the known leading term. This also explains the initial 486
zeros after subtraction. The other branch gets 972 zeros because
its first visible degree comes from one earlier response. Both
bounds are sharp, separately for each of the four difficult heads.

This research argument uses the [D7 precision formulas](../orbit7/README.md#precision-proof)
and their domain. It does not use D7's finite proportionality or
gap checks. We condition on the stated head or heads, leaving the
classification of which words have them to D7.

## Two transfers

Use stripped eleven-unit responses C,G and thirteen-unit responses
A,B. The last six digits are m,n,P,Q,p,q. Keep D7's definitions
of d,v,f,L,c,x,s and the aligned rows $e_0,R_0$. Write [ ] for
deletion of cube degrees and $h$ for first surviving degree.
All bounds are exclusive. By the [inherited estimates](../../cost16/README.md#conventions-and-inherited-bounds)
$$
 242\le\delta=h(C)\le364,\quad h(G)\ge404,\qquad
 728\le j=h(A)\le1084,\quad h(B)\ge1214.
$$
Set $V=t^{486}$, $y=G_0-m=B_0$,
$\lambda=mx(1+ny)$ and $\mu=nymx$. Then
$$
 [A]=\lambda V[C]\pmod {t^{890}},\qquad
 [B]=\mu V^2[C]\pmod {t^{1376}}.                 \tag{1}
$$
Indeed the [pair formulas](../../realize/README.md#two-unit-steps)
give $C^3+V(mC^4-nZ^2)+V^2 C^5$ and $Z^3+nV^2Z^4$
with $Z=G-mC^2$. In the two shifted products only the first 404
terms matter. A product of two positive tails is a cube there:
its earliest noncube is at least $162+242$. Thus only the linear
variation in C enters. In particular $j\ge486+\delta$, with
equality for nonzero $\lambda$.

For the next transfer put
$$
 \alpha=Px(1+Qc),\quad \beta=QcPx,\quad
 \gamma=PQ(xL_{486}+cA_{486}).
$$
Through the same exclusive cut 1376,
$$
 [d]=[(\alpha+\gamma V)A+QcB],\qquad
 [f]=[(\beta+QcP A_{486} V)A+QcB].              \tag{2}
$$
The divided cube in d disappears. The derivatives in A of the
remaining polynomials are $PA^3+QPAL$ and $QPL^3 A$.
Their B derivatives have constant $Qc$. These are valid linear
expansions in the **noncube** parts because $2j\ge1456$.
For the A multiplier only degrees below $1376-728=648$ matter,
hence just 0 and 486 by sparse support. For B only the constant
matters. This argument never multiplies projected classes without
specifying representatives.

## The branch qs = −1

Suppose the two D7 rows have the same head index
$k=i-7290\in\{746,784\}$. Recall
$$
 e_0=x[-f+(p-q)d^2+qpxvd],\qquad R_0=p[d].
$$
By (2), a head that early in $R_0$ forces $\alpha\ne0$ and
$j=k$. Hence $\lambda\ne0$ by (1), $\delta=k-486$, and
$h(B)\ge k+486$. Since d,v are constant below 486 and v is
a cube, we obtain through $k+486$
$$
 e_0=\eta[A],\quad R_0=p\alpha[A],\qquad
 \eta=x(-\beta+(2(p-q)d_0+qpxv_0)\alpha).
$$
Consequently $\eta\ne0$ and the head ratio is exactly
$\rho=p\alpha/\eta$. The first 486 slots of $R_0-\rho e_0$
from k vanish.

Now change A arbitrarily from degree 1458 and change only cubes
of B from that degree. In the 486 remaining slots below 1944,
products of two errors vanish, divided cubes are unchanged, and
all multipliers can be replaced by their constants. Thus the same
column $(\eta,p\alpha)$ multiplies the projected A error. This
proves cancellation for every padding, even independent of the
realizability of the chosen tail. The gap also means the leading
unit needed in normalization stops at most at $1943-486=1457$
exclusive in D7. The substitution correction at 729 still applies.

**First possible defect.** Set
$$
 D_1=\gamma+Qc\mu/\lambda,\qquad
 F_1=Qc(P A_{486}+\mu/\lambda),\qquad
 J=2(p-q)d_{486}+qpx v_{486}.
$$
At degree $k+486$ the aligned coefficient equals
$$
 \frac{px A_k}{\eta}
 (\alpha F_1-\beta D_1-J\alpha^2).
$$
Indeed (1) and (2) give the two new contributions $D_1 A_k$
and $F_1 A_k$ in d,f beyond their constant multiples of A.
The d and v multipliers in e supply $J\alpha A_k$ inside
the factor x. Subtracting kills $A_{k+486}$.
When $c=0$, necessarily $p=q$ and f vanishes below 1944.
Then $e_0=v[d]$ and $R_0-\rho e_0=-\rho(v-v_0)[d]$.
In particular if $v_{486}=0$ and $v_{648}\ne0$, the gap is
exactly 648 by the sparse offsets of L.

## The branch qs = 1

Let $k=i-5832\in\{1214,1222\}$. Here the head comes from
$e_0=-p[d]$ at low precision. If $\alpha\ne0$, (2) would give
head $j\le1084$. Thus $Qc=-1$ and (1)–(2) imply
$$
 [d]=(\gamma\lambda+Qc\mu)V^2[C]\pmod {t^{1376}}.
$$
The scalar cannot vanish, so $k=972+\delta$. Also $h(f)=j$
since $\beta\ne0$. In the D7 relation
$R_0=(1-xU)e_0+x t^{1458}[f]$, the series U is constant below
1458 because it is $(v+pxd)^3$ there. The head ratio is
$1-xU_0$. The difference therefore starts exactly
$1458+j-k\ge972$ slots after k. This index lies within the
D7 window since $j\le1084$. The aligned difference uses f
only through index 1142 at most, below the unknown tail.
This argument does not require computing the individual high
coefficients of $e_0$.

## Replay

Run `bash replay.sh` here with Python 3, C++17, pkg-config and GMP.
[check.py](check.py) uses integer ghosts through degree 4859 inclusive
after eleven and thirteen units, independently of D7's finite rows.
Seven controls chosen from D7 at zero initial zeros check both
sharp gaps and two delayed gaps. For qs = −1 the checks also
compare the full and padded shorter rows and the first defect
formula. The proof concerns the aligned difference in word
coordinates, before the D7 parameter correction and elimination.
It gives no new stopping domain or Lean theorem.
