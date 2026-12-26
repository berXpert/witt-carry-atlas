# High stems ending in two units

This is an exact arithmetic test before a first exceptional zero, using
the [paper growth bounds](../../../exploration/growth.md).
It eliminates all such stems through length eleven without evaluating
the descent F or companion G. The all-length exclusion remains open.

Let $s=zab$ be a tie of depth m, where a and b are units.
Write $S=A(s)$, $\alpha=[t^m]S$, and $E=A(s\beta)$ for the
delayed child, with $\beta$ the delayed sign. Use the
[high-side convention](../balance/README.md). A stem is high
if F or G has order strictly above $7m$.

* **Short window.** If $z=yp$ with p a unit and y empty or ending
  in zero, put $X=A(y)$ and $D=S^2 E-X^{27}$.
  A high stem requires $o(E)=5m/2$.
* **Ordinary window.** Otherwise put $D=S^2 E$.
  A high stem requires $o(E)\ge3m$. This would already violate
  the [three-unit bound](../../../exploration/growth.md#3-which-triples-still-need-work).

In both cases the full criterion is
$$
 o(D)\ge5m,\qquad [t^{5m}]D\in\{0,\alpha\}.
$$
Zero selects G and $\alpha$ selects F. Thus even a violation of
the three-unit bound in the ordinary case need not give a high stem.

## Why there are only two windows

Use the [row cutoffs](../transfer/README.md) and the growth scales P,Q.
A useful strengthening for the higher rows is
$$
 W_{3+2i}\ge18\cdot3^i Q,\qquad
 W_{4+2i}\ge18\cdot3^i P\qquad(i\ge0).
$$
Indeed the shift from the preceding word suffices since
$Q'\le P,P'\le3Q$. For a digit cutoff at depth d use
$Q'\le4d,P'\le6d$. The minimum of the zero and unit costs at indices
3 through 8 is respectively $81,189,243,729,1701,2187$, enough for
the required $72,108,216,324,648,972$. Increasing an index by six
multiplies either cost by at least 81 and the target by 27.
This also proves the empty-word bounds with $P=4,Q=2$.

By the [three-unit reduction](../converse/README.md) applied to the
tie at zab (only the tie is needed), $x=d(z)=m/3$ and za has orders
$(2x,3x)$. In detail, the ratio at za must be $3/2$ to produce a tie,
forcing either a unit-ending z with $e(z)\ge2x$, or $z=y0$ with
$e(y)=x\le d(y)$. The empty z cannot produce this ratio.
For a unit-ending $z=yp$, a unit-ending y must have
$e(y)\le3d(y)/2$ by the same transitions, hence $Q(y)=x$
and $d(y)\ge2x/3$. A zero-ending or empty y has $d(y)=x/2$ and
$P(y)=4d(y)$ since $e(z)\ge2x$, so $Q(y)=x$ as well.
For $z=y0$ again $Q(y)=x$.

Write $R=C(s)-S^3$. Shift the normalized ghost discrepancy three
times. The initial row at y agrees below $18x$ by the new $W_3$
bound. The last two scalar corrections start at least at $21x$ and
$18x$. The first starts at $27d(y)$ or later, hence is immaterial
below $18x$ in the ordinary case. In the short case its scalar
[divided difference](../transfer/README.md#second-step--preserving-the-precision)
satisfies
$$
 \Delta_2(p,T)=D_4(p,T)-D_2(p,T^3)\equiv -T^{27}
 \quad\text{below scalar degree }36.
$$
Indeed for $p=1$ take the coefficient
$\binom{243}k/243-\binom{81}k/81$ and, when $3\mid k$, subtract
$\binom{27}{k/3}/27-\binom9{k/3}/9$. For $1\le k<36$ the
reduced denominator is prime to three and the residue is zero except
at 27, where it is $-1$. The replay checks these finite binomial
calculations. For $p=-1$ only even coefficients change sign.
The ghost recurrence subtracts this difference. Since the ghost-two
reduction at s reaches $6m=18x$, we obtain
$$
 R=0\quad\text{or}\quad R=X^{27}\pmod {t^{6m}}
$$
in ordinary and short windows respectively.

## Reading the boundary

The [repeat expansion](../transfer/README.md#first-step--the-delayed-child)
at s with fast sign $-\beta$ gives through degree $7m$
$$
 F=S^4 E+E^3+\beta S^5 E-S^2(R+S^5).
$$
Indeed $W_1(s)\ge9m$ by growth so the zero-child cube comparison
reaches this range. Terms omitted in the expansion start at $8m$ or
at $3m+o(R)>7m$. By the [companion identity](../origin/README.md)
$G-F$ starts at degree $7m$ with coefficient $\alpha$.

If $o(E)<5m/2$, the first term alone leads since $o(E)>2m$.
Otherwise the cube and mixed product are strictly above $7m$, leaving
$F=S^2D-S^7$ through that degree. Since $S^2$ has leading
coefficient one this proves the criterion. In a short window
$o(X^{27})=9m/2$, forcing the exact stated order for E.

## Replay

Run `python3 research/chapter16/highroot/check.py /tmp` with
atlas1 through atlas11, g++ and GMP. The [driver](check.py)
checks the windows and computes only X, S and E on the resonant
cases via the [integer ghost engine](../ancestry/scan.cpp).
It packs polynomial coefficients in 40-bit slots, more than enough
for the triple product since each raw coefficient is at most
$8(1+m/2)^2$ and the tested resonant depths reach only 324.

Of 27,580 two-unit ties, all 15,392 ordinary cases have short
delays below $3m$. Of 12,188 short-window cases, 2,262 have the
required delay, and just 80 match the leading term of the 27th
power. All 80 differ strictly before $5m$. See the
[per-length counts](results.txt). This finite exclusion uses the
paper reduction, independently of any F or G endpoint counts.
