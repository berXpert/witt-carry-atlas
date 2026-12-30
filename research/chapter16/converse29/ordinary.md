# The ordinary delayed order from two earlier coordinates

[Cycle 29](README.md) · [Zero endings](zero.md)

This is a paper comparison before a first
[exceptional zero](../../../exploration/growth.md).
Suppose $s=zab$ is a tie with $a,b$ units and $m=d(z)$.
The [three-unit test](../converse/README.md#three-units) gives
$d(s)=3m$. Here we treat $z$ ending in at least two units.
We have $h=e(z)\ge2m$ and $X=A(za)=B(z)-aM^2$ of order $2m$,
where $M=A(z)$. Put $c=\operatorname{lc}X$, $J=X-cM^2$,
$j=o(J)>2m$. If $h>2m$ then $j=h$, otherwise $j$ is the larger
child depth at $z$. Write $O(k)$ for order at least $km$.

## Auxiliary comparison

The [two-window formula](../highroot/README.md#why-there-are-only-two-windows)
for $R=C(z)-M^3$ extends from $h=2m$ to **all $h\ge2m$**.
If $z$ ends in exactly three units, strip these to obtain $y$.
Then
$$
 R=A(y)^{27}+O(6),\quad d(y)=m/6.
$$
Otherwise $R=O(6)$.

Here are the details of the extension.
Write $z=tiq$ with $i,q$ units
and put $f=ti$. The unit transitions force $e(f)=m\le3d(f)/2$,
as a larger ratio gives $e(z)<2d(z)$. Hence $9d(f)\ge6m$.

* If $t$ ends in a unit, then $e(t)\ge2d(t)$ and $m=3d(t)$.
  Indeed $e(t)<3d(t)/2$ would give $e(f)>2d(f)$, and between
  $3d(t)/2$ and $2d(t)$ the relation $e(f)=3d(t)$ would exceed
  $3d(f)/2$. Write $t=yp$. For unit-ending $y$ the same argument
  gives $Q(y)=e(y)=m/3$ and $d(y)\ge2m/9$.
  For $y$ empty or ending in zero, $d(y)=m/6$ and the tie or
  larger ratio requires $P(y)=4d(y)$, so $Q(y)=m/3$ as well.
* Otherwise $t$ cannot be empty since the first unit would give
  $e(f)=2d(f)$. Write $t=y0$. We have $d(f)=2d(t)$ and
  $m=e(f)\le3d(t)$, so $P(t)=m=3e(y)$ and $e(y)\le d(t)$.
  In particular $y$ ends in a unit with $Q(y)=m/3$, $d(y)\ge m/3$.

In the [shift notation](../transfer/README.md#notation-and-precision),
$W_3(y)\ge18Q(y)=6m$ by the stronger bound of the two-window proof.
The last two costs are at least $21d(t),9d(f)\ge6m$.
The first cost is at least $81d(y)$ for zero or $27d(y)$
for a unit. Only $d(y)=m/6$ with a unit matters. In that case the
same scalar binomial check gives $-A(y)^{27}$ strictly below
$36d(y)=6m$, subtracted on the shift. The ghost-two cutoff
$\min(9m,3h)$ reaches $6m$, proving the claim.

## When an order comparison suffices

By the [unit expansion](../unitstates/README.md), retaining $R$
at the first step,
$$
 S=A(s)=M^3+R+aM^4+M^5-bX^2+O(6),\quad
 E=A(sc)=X^3+bX^4-cS^2+O(9).
$$
In the second step $C(za)=X^3+O(9)$ since $W_1(z)\ge9m$ and
$B(za)$ has order $3m$. This shows $c$ is the delayed sign at $s$.
The [ordinary high criterion](../highroot/README.md) needs
$o(E)\ge9m$. Equivalently, for testing below this threshold put
$$
 L=R+(a-b)M^4+M^5+bcM^2J-bJ^2,\qquad
 E=J^3+cM^3 L-cL^2+bX^4+O(9).
$$

* For $b=-a$ the first order is $\min(3j,7m)$ unless $3j=7m$.
* For $b=a$ and $2j<5m$ the cube leads alone at $3j$.
* For $b=a$ and $2j>5m$, the auxiliary term leads at $15m/2$
  if $z$ ends in exactly three units. Otherwise $j<3m$ suffices
  to give order $5m+j$ since the mixed term with $J$ precedes
  both $8m$ and $3j$.

Consequently only $3j=7m$, $2j=5m$ and the last row's
$j\ge3m$ away from exactly three terminal units need any further
test. The [selection](ordinary.py) checks there is no such last
case at prefix lengths twelve and thirteen. At both resonances
the [calculation](delay.cpp) takes both $b$ and all fast $a$.
It uses $A(z),B(z)$ below $4m$, and $A(y)$ below $6m/27$ when
needed. In particular a square in $S$ requires relative precision
$2m$ in $X$, while the cube $M^3$ needs only $m$ relative to $M$.
The square $S^2$ is therefore known below $9m$.

The tempting tighter estimate $o(E)\le8m$ fails. The word
`121110021111221` (including the delayed sign) gives $2618$ at
$m=324$, exceeding $2592$. A separate [full-word check](direct.py)
uses the integer ghosts for every running record of the ratio.
This confirms the strict threshold used in this finite scan and
does not bound the ratio for arbitrary words.
