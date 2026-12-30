# An earlier test for a zero-ending short prefix

Cycle 29 · Vela · [Base and replay](README.md)

This is a paper reduction at arbitrary length on the
[growth domain](../../../exploration/growth.md), before a first
exceptional zero. The last section uses finite checks. The reduction
leaves specific earlier comparisons open. In particular, a proof for
one family of equal pairs does not classify all equal pairs.

## Short windows with a zero-ending prefix

Use the [short-window notation](../fifteen/short.md).
For a tie $s=v0pab$ with three terminal units let $v$ end in zero,
$x=d(v)$, $y=v0$, $X=A(y)$, $V=B(y)$, $z=yp$,
$M=A(z)=V-pX^2$. Signs are nonzero elements of the ternary field.
Since $v$ ends in zero, $e(v)>2x$, $d(y)=x$ and $P(y)=4x$.
The zero comparison gives $C(y)=O(6)$ where $O(j)$ always means
order at least $jx$ in this section. Thus $B(z)$ starts with
$pX^4$, forcing $a=-p$ and delayed sign $a$ at $s$.
By the repeat formula at $y$,
$$
 J=A(zp)=X^5-X^2V-pV^2+O(6).
$$
A high stem needs $o(E)=15x$ for $E=A(sa)$.

Write $v=w0$ and $P=A(w),Q=B(w)$. If $o(V)<3x$ then
$o(V)=3e(w)$ by the zero comparisons at $w,v$. This requires
$d(w)=e(w)<x$, an equal pair rising on zero. Here
$o(J)=2x+o(V)$. The [three-unit bound](../converse/README.md#three-units)
already excludes high for $3o(J)<14x$ by the lone cube in $E$,
for either $b$. On all remaining paths with $o(V)\ge8x/3$,
the hypotheses $W_1(v)\ge6x,W_2(v)\ge12x$ used in the
[short expansion](../fifteen/short.md#removing-the-first-two-signs)
follow from $Q(v)>4x/3,P(v)\ge8x/3$ in the growth bounds.
Indeed $P(v)<8x/3$ would give $o(V)=P(v)$ since
$V=C(v)-A(v)B(v)X$. Hence that expansion applies.

**Opposite final signs.** For $b=p$ the only possibility is
$3o(J)=14x$. Thus $o(V)=8x/3$, or $8x=9d(w)=9e(w)$.
We have $X=P+Q+O(2)$ and $V=Q^3+O(4)$ by the zero rules.
Then
$$
 E=J^3-M^7+O(14+2/3)
   =X^6(pX^8-Q^9)+O(14+2/3).
$$
In the cube the omitted $X^5$ term starts at weight 15.
The seventh power allows a relative error $2/3$. Thus only
$p=\operatorname{lc}Q$ is possible, and
$$
 o\big(Q^9-p(P+Q)^8\big)\ \ge\ (8+2/3)x
$$
is necessary.

**Equal final signs.** For $b=-p$ we need $o(J)=5x$.
In particular $o(V)\ge3x$. The
[prefix comparison](../fifteen/short.md#a-test-at-the-prefix) requires
$K=J+X^5=O(6)$ since an earlier term produces a mismatch below $28x$.
If $o(V)>3x$ then $K$ starts with $-X^5$, so equality is necessary.
It forces $e(w)=x\le d(w)$, with $w$ unit-ending. Now
$X=P+Q+O(3)$ and $V=Q^3+O(4)$, giving
$$
 K=-X^2(P-Q)^3+O(6).
$$
Thus $d(w)=e(w)=d(w0)=x$ and **$o(P-Q)\ge4x/3$** are necessary.
These conclusions use no length cutoff.

## Going further back from the equal pair

Consider the family $w=u0bb$ with $u$ unit-ending,
$m=d(u)$ and $h=e(u)>2m$. Use $O(j)$ now in units of $m$.
Write
$$
 T=A(u),\quad U=B(u),\quad R=C(u)-T^3,\quad
 Z=T+U,\quad Y=T^3+R-TUZ.
$$
In this family $x=6m$. Indeed $B(w)=-bZ^6+O(8)$ by the unit
formula at $u0b$ with first response $Y-bZ^2$ of order $2m$,
second of order $4m$, and $W_0(u0b)\ge9m$.
The repeat formula at $u0$ gives
$$
 P-Q=U^3-Z^2(Y-Z^3)+b(Z^6-Y^2)-Z^7-Z^4Y+O(8).
$$
Here $C(u0)=U^3+O(9)$ and $R=O(9/2)$ by growth.
Thus both leading signs are $-b$ at $6m$, so $d(w0)=6m$.
Through degree $7m$ the formula simplifies to
$$
 \boxed{\quad P-Q=U^3+T^4U-T^2R+T^7\quad}.
$$
For example $Z^6-Y^2$ vanishes through $7m$ since $Y-T^3$
has order strictly above $4m$. The equal-pair test needs
$o(P-Q)\ge8m$, so any nonzero term through $7m$ suffices to exclude it.

* For a single final unit in $u$, $h<5m/2$ gives order $4m+h$.
  A larger or equal $h$ requires $u=t0p$ with $t$ unit-ending,
  $3e(t)=4d(t)$ and cancellation at $4d(t)$ in $B(u)$.
  This already needs the [boundary comparison](README.md#zero-before-the-last-unit)
  at $t$ to match through all degrees below $13d(t)/3$.
* With at least two final units except exactly three,
  the [auxiliary comparison](ordinary.md) gives $R=O(6)$.
  Thus the order is $4m+\min(h,3m)$ unless $h=3m$.
* With exactly three final units, $R$ starts at $9m/2$.
  Thus the order is $4m+\min(h,5m/2)$ unless $h=5m/2$.

The cube is strictly later than $4m+h$ since $h>2m$.
The second row leaves $h=3m$ open. The last row admits a
further reduction, given next.

## Three final units and $h=5m/2$

Write $u=ypca$ with $y$ empty or ending in zero, $t=yp$,
$f=tc$. The [ordinary comparison](ordinary.md) gives
$d(y)=r=m/6$, $P(y)=4r$, $Q(y)=2r$, $t$ a tie at $2r$
and $e(f)=6r$. From now on weights are in units of $r$.
By growth $d(f)=5r$ since $B(u)$ starts at $15r$.
Indeed $d(f)\ge6r$ would give $e(u)\ge18r$ and at
$d(f)<6r$ the growth estimate for $C(f)$ and the unit
corrections give $e(u)=3d(f)$.

Put $L=A(y),G=B(y),V=A(f)$. We have $o(G)\ge3r$.
For $y$ empty this is immediate. Otherwise $y=z0$ with
$d(z)=r,3e(z)\ge4r$. For unit-ending $z$ the zero rule
gives $o(G)=3r$. For zero-ending $z$, $o(G)<3r$ would
give $o(V)=2r+o(G)<5r$ by the repeat calculation.
Thus $A(t)=G-pL^2$, and by the unit identities
$$
 T=-pL^6+cL^8+O(9),\qquad U=V^3+O(18).
$$
The first identity uses $C(t)=A(t)^3+O(9)$.
Using $R=L^{27}+O(36)$, the boxed formula gives
$$
 P-Q=T^2L^{12}\big((1+pcL^2)V^3-L^{15}\big)+O(42).
$$
Consequently the bracket must vanish below weight 18.
The competition between $(V-L^5)^3$ and $pcL^2V^3$
forces $o(V-L^5)=17r/3$. In particular $y$ cannot be empty
since then $r=1$.

**Unit-ending $z$.** If $3e(z)=4r$, the tie and its delay
of $5r$ require the boundary comparison already stated.
Otherwise $3e(z)>4r$, $c=p$, and with $A=A(z), B=B(z)$
we have $L=A+B$ and
$$
 V-L^5=B^3-L^2G+O(6),\qquad G=A^3-ABL+O(4).
$$
The weight-five term can cancel only for $3e(z)=5r$ and
$\operatorname{lc}A=\operatorname{lc}B$. Write $\Delta=B^3-A^5$.
Then $V-L^5=\Delta-A^4B+O(6)$. The bracket becomes
$$
 (1+L^2)\Delta^3-A^{12}\Delta-A^{16}B+O(18)
$$
since $L^{17}=A^{17}-A^{16}B+O(18)$. The middle term
has weight strictly above 17. If $j=o(\Delta)-5r$, its weight
is $17+j/r$, while the others have weights $15+3j/r$ and
$17+2/3$. The minimum is unique unless
**$j=8r/9$**, when $\operatorname{lc}\Delta=\operatorname{lc}B$
is necessary. This is the other sign of the
[one-word theorem](../precursor28/README.md). Its proof works unchanged
for $A^5-B^3$ since the off-grid term of $A^5$ survives either sign.
Only the final comparison changes, never the pair update.
Thus at most one word in the entire unit-pair tree of each entry
can pass even the weaker $j\ge r/3$.

**Zero-ending $z$.** Now $c=p$ and $V-L^5=-L^2G+O(6)$.
Thus $o(G)=11r/3$. Since $G=C(z)-A(z)B(z)L$ and $e(z)>2r$,
we need $P(z)=11r/3$ by the growth estimates. Hence $z=t'0$
with $t'$ unit-ending and $d(t')=r,e(t')=11r/9$.
Set $P'=A(t'),Q'=B(t')$. The zero comparisons give
$G=(Q')^3+O(4)$ and $L=P'+Q'+O(3)$. The bracket above is
$L^6(L^{11}-(Q')^9)+O(18)$, forcing agreement of
$(P'+Q')^{11}$ and $(Q')^9$ below weight 12.

## What the checks settle

[The survey](survey.py) and [audit](audit.py) check all 4,320
unit-ending nonrising equal pairs through length twelve. Every one
is in the family just analyzed. Their direct maximum excess
$(o(P-Q)-x)/x$ is $7/48$, short of $1/3$. This direct test
also rules out these same predecessors in ordinary windows.
All four rising pairs at $9/8$ through twelve fail the opposite-sign
comparison. Their maximum excess above $8x$, divided by $x$, is $1/108$.

The extra reductions cover longer words. Across all 72 prefixes $t'$
at $11/9$ through thirteen the maximum excess divided by $r$ is $4/27$.
Here we check only to weight $11+1/3$, sufficient to find a mismatch.
The [companion sign check](equal.py) covers all 6,384 equal-sign entries
at $5/3$ through thirteen. The maximum $j/r$ there is $4/9$.
Only 2,209 meet the weaker $1/3$ threshold, and none of the proper
unit-pair extensions do. The finite decision procedure checks both
second signs for each of 440 entries with a surviving first sign.
This excludes that branch for **arbitrarily many** unit pairs
above the tested entries. Neither the observed maximum nor the
absence of new entries is asserted at larger entry lengths.
