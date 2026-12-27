# One seed forces the block

Base `90c02510226e82f3e2336eeb8e73f259d77e4e64` · [Forecast](prediction.md) `b1be451` · [Projection](projection.py) · [Derivative](derivative.py) · [Output](expected.txt)

**Single-seed theorem.** Take the prefix `122211211`, insert any k
unit pairs and then append S = `112112121222`. Among ties, reaching
or exceeding the record requires the insertion to be a power of
`2211`. Every such power gives equality. This removes the second
seed from the [common-block theorem](../blocks/README.md#2-a-common-block-is-forced-at-every-length).
It uses the same response windows and the fixed cut and suffix.

For the second prefix `211112122`, exchange the digits in the block
and S. We exclude all lengths whose first departure from alternating
pairs takes the delayed branch. The other departure is possible even
under sparse silence. Its all-length behavior remains open.

## Absorb the injections

Use the [centered coordinates and error bounds](../blocks/README.md#the-row-and-its-valuation)
at scale m. For stripped responses $x+P,\beta+Q$, put
$p=t^{-m}P,q=t^{-m}Q$, $Tg=g^3$. Replace the centered vector by
$$
 \widehat p=p+x t^{-m},\qquad \widehat q=q-\beta t^{-m}.
$$
The opposite signs are essential. For a pair a,b let $z=\beta-a$,
$c=ax,e=bz$. Then
$$
 \binom{\widehat p'}{\widehat q'}=
 \begin{pmatrix}T+c(1+e)&e\\ cT&T\end{pmatrix}
 \binom{\widehat p}{\widehat q}+\binom{E_A}{E_B}.
$$
Indeed $c(1+e)x-e\beta=a-bz^2$ and $cx-\beta=-z$.
The final graph row $(-x+sT,s+xT)$ acting on the two added
monomials contributes exactly $t^{-M}$ at final scale M for trigger
$s=\beta\ne0$. This absorbs the graph constant as well.

Pull the row back to the seed and write it as $T^d(U,V)$ with U,V
primitive as a pair. By the [valuation rule](../blocks/README.md#the-row-and-its-valuation)
$d\le k+4$. At any intermediate scale m the first and second errors
are transported by powers $T^l$ satisfying respectively
$m3^l\ge81\cdot3^d$ and $3m3^l\ge81\cdot3^d$.
They affect no negative offsets. They also contribute **zero at
exactly** $54\cdot3^d$. To see this, a strict inequality places
even the first possible contribution above that offset. At equality
use the [inclusive error formulas](../blocks/README.md#endpoint-check-for-the-errors).
The squares of P and $Q+cP$ at $5m/3$ vanish. Both inputs have
zero coefficient at m, since the centered constants start at zero
and the update preserves zero. Two slots after $2m/3$ already sum
to at least $16m/9$. The other possible term involves the coefficient
of $Q+cP$ at m, also zero.

## A forced boundary coefficient

Write $U_i,V_i$ for powers of T. All offsets in this paragraph
are divided by $3^d$. Negative silence at $-3,-9,-27,-81$
forces, from the [seed jets](expected.txt),
$$
 U_0=0,\quad U_1=V_0\ne0,\quad U_2+V_2-U_3=0.
$$
For example, the last equation uses the new term $-V_0$ at
$-81$, cancelled by $U_1 p_{-27}$. Degree $-1$ has zero
coefficients in both coordinates, so the fourth powers of T add
nothing. At positive offset 54 the first seed consequently gives
$$
 2V_0+U_2+V_2-U_3=2V_0\ne0 .
$$
The second seed gives zero because its oriented $p_{18}$ adds
$U_1$. This explains the asymmetric result without any bound on k.

The target is $51\cdot81\cdot3^k$. If $d\le k+3$, the first seed
fails strictly before it. Equality $d=k+4$ forces the trit entering
S to be 1 and every inserted pair to gain a power of T. The
[reverse transition proof](../blocks/README.md#the-forced-digits)
now forces alternating pairs returning to 1, hence powers of
`2211`. Their equality follows from the [insertion identity](../blocks/README.md#3-why-the-forced-block-cannot-improve-the-record).
The graph approximation is valid throughout since its cutoff $M/3$
exceeds both the target and the tested boundary.

## The delayed branch at every length

Orient the second prefix by negating both responses. Start at sign
1 and take i alternating pairs $(-\beta,-\beta)$, then the pair
$(-\beta,\beta)$. Here $\beta$ is updated after each step.
The scale just before departure is $h=81\cdot3^i$. Assume sparse
silence. At the initial cut the primitive row satisfies
$U_0=0,U_1=V_0\ne0$. This condition propagates forward through
each alternating pair. Indeed $e=1$, so the row after the pair
must have zero first constant to give zero before it. Removing
one power of T from the product, the zero first constant requires
$2U_1+V_0=0$ on that later row.

At departure $e=-1$. The later primitive row must now have
$U_0\ne0$, since otherwise the product after removing T has first
constant $cV_0\ne0$. There is no gain. Equating the previous
first linear and second constant coefficients gives
$U_0+cV_0=-U_0$, hence $U_0=zxV_0\ne0$. Write j for the common
valuation at this later cut. Then $d=i+j$ and $j\le k-i-1+4$.

At this cut $m=3h$ and the [delayed identity](../contact20/README.md#how-the-delay-resolves-a-short-projection)
gives $q+zx p=z t^m p^2+t^{-5m}u$.
The delayed response u starts at $16h+1$ by the
[alternating theorem](../delay15/README.md), since the physical
second seed is the first extension of `2111121`.
At offset $(h+1)3^j$ only the constant row after stripping $T^j$
can contribute from this cut, because $3\nmid h+1$. The square
can contribute at h but has no term at $h+1$. For every later
step at scale l, the valuation rule at this cut gives
$l3^b\ge3h3^j$ for a first error transported by $T^b$ and
$l3^b\ge h3^j$ for a second. At equality the errors can contribute
at $h3^j$ and then no earlier than $5h3^j/3$ by sparse support.
Thus the delayed coefficient survives. Its offset is at most
$82/153$ of the target, even if something else hits earlier.

Sparse silence alone does **not** force this departure. The first
counterexamples occur at five pairs, including normalized
`1121111112`. Its first pair takes the second sign to zero.
The [ten-length calculation](../contact20/README.md) covers these
finite examples. A proof for every zero-sign departure is missing.

## The next derivative test also cancels

This independent calculation continues the [strict derivative reduction](../contact20/README.md#a-direct-reduction-of-the-strict-derivative-estimate).
Retain its preceding bounds, set $r=3m$, $m\ge243$, and orient
$\beta=1$ by reversing signs if necessary. We are in its remaining
case $f=1,a=-1,b=1$. Use P,Q now for stripped inputs at scale m,
first sign x, and A,B for the outputs at r. Write
$$
 n=t^{2m},\quad y=Q-eP^2,\quad G=eP^4-y^2,\quad
 F=B-A^2,\quad \phi=F/n,\quad U=B+A^2 .
$$
Here $y_0=1$, $Q_0=1+e$, $\phi_0=x$ and $D=t\,d/dt$.
Let $\delta=\operatorname{ord}DP$, $\epsilon=\operatorname{ord}DQ$.
In particular $\delta<5m/3-1\le\epsilon$. For the next first
row X, below offset $\delta+2m/3+1$ after division,
$$
 DX/t^{10m}=C DP+J DQ,\quad
 C=eP[-A\phi(P^2+y)+U y^3],\quad
 J=-A\phi y+U y^3 .
$$
Indeed the previous formula gives $-A\phi DA/n+U DB/n^2$.
Use $DA/n=DG-nP^4DP+O(n^2)$ and
$DB/n^2=y^3Dy+O(n^2)$ from the [pair estimates](../cost19/README.md#the-inherited-comparisons).
The old cutoff $5r-1$ leaves $5m-1$ after division.

Index the sparse slots of P and y by 1 at $2m/3$ and 2 at
$8m/9$. Write
$$
 c=x(y_2+xP_2)+(e+1)xP_1 .
$$
Then $J_0=1$ and $C=e x c\,t^{2m/3}+O(t^{2m/3+1})$.
Indeed $\phi=(y-P^2)^3/n+P^3G\pmod n$, so its first possible
positive slot has coefficient $y_2+xP_2+x(exP_1+y_1)$.
Substitution gives c. This yields an explicit next test.

* For $e=1$ the preceding sign is $Q_0=-1$. If the last digit
  forming P is 1, $\epsilon<\delta+2m/3$ and the J term wins.
  Otherwise $\epsilon=\delta+2m/3$ and the leading DQ trit is
  the negative of the leading DP trit. These comparisons follow
  by applying the same pair derivative at $m/3$ with its strict
  input bound. Thus cancellation occurs precisely when $xc=1$.
* For $e=-1$ the preceding sign is zero. The pair derivative
  gives $\delta=2m/3+d(P_{\rm prev})$ and
  $\epsilon>\delta+2m/3$ since the intermediate constant vanishes.
  A nonzero c decides this case. Otherwise one needs more terms.

The [slot and direct checks](expected.txt) show this second
cancellation is real. For `111111111121121`, $m=243$,
$\delta=245$, $\epsilon=407$. The predicted meeting at 407
cancels and the first surviving offset after division is **506**.
The three other checks verify the two unequal-order cases and a
surviving short comparison. The counts at levels 5 through 7
use oriented unit histories and the digit cases just described.
This step does not close the all-scale induction.

## Replay

From here use Python 3.9+ with assertions, GMP and C++17.

~~~sh
set -eo pipefail
tmp=$(mktemp -d)
c++ -O3 -std=c++17 ../../../exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
(python3 -B projection.py && python3 -B derivative.py "$tmp/ghost") | diff -u expected.txt -
~~~
