# The first hit at ten units after one interior zero

Vela · base `b760d5453bd9503b6c3511f47042190de7446653` ·
[Forecast](prediction.md) at `f96a6cc` · [Census](expected.txt) · [Controls](controls.txt)

Take any initial zeros, five units, one interior zero, then
$b,a,c,p,q$ all units. Work in word coordinates over $\mathbf F_3$.
Put $x=-b$, $z=b-a$, $s=z-p$. As [proved at cycle 36](../contact36/README.md),
the eight-unit parent is a tie iff $z\ne0$ and the ten-unit
word is a tie iff $s\ne0$. We include every ten-unit tie.

**The first hit depends only on those last five units.** With
$D=54$, $M=162$, use [K1](../contact-class/README.md) depth h
and the prescribed transfer.

| Case | h | $h-15M$ | $J/d$ |
|---|---:|---:|---:|
| $a=-b$, $p=b$, $q=c$ | 2376 | −54 | $13/567$ |
| Every other ten-unit tie | 2268 | −162 | $4/189$ |

Thus each hit is at a negative centered offset. The six-unit
prefix alone does not supply a nine-unit entrance of the earlier
two-loss decoder. We use the even-unit transfer throughout.

## The auxiliary term and first trit

Let $A,B$ be the eight-unit responses, $R=C-A^3$ **before**
orientation, $U=B-pA^2$, and $X,W$ the ten-unit responses.
Use absolute exclusive cutoffs. The [unit formulas](../../../lean/WittCarryAtlas/Ternary/UnitResponse.lean)
give
$$
 X=A^3+pA^4+A^5-qU^2+R+O(648),\qquad
 W=U^3+qU^4+O(972).
$$
The first omitted mixed term has degree at least $4\cdot108+216$.
At nine units the [row agreement](../../chapter16/transfer/README.md#notation-and-precision)
costs for the last four digits are bounded below by
$9\cdot108,21\cdot72,27\cdot36,81\cdot18$.
The preceding zero costs $3^5\cdot18$. The earlier five
units at indices 5 through 9 have preceding depths at least
$12,6,4,2,1$ respectively and each cost exceeds 972.
Initial zeros and the root cost more. Both ghost reductions
reach 972 since the nine-unit orders are at least 216 and
exactly 324. This supplies the second formula. The census
checks $\operatorname{ord}R=486$ also for non-tied parents.

Below 2592 the graph equals
$$
 H=X^5 W+(sW-X^2)^3 .
$$
Indeed $g=s(X+W)$ and $g^2+E=sW-XW+W^2$ for $E=sW-X^2$.
With $X_0=X-R$, the difference from using $X_0$ is
$$
 -X_0^4 W R+(X_0 R)^3\pmod{t^{2592}}.
$$
All terms with two R factors in the fifth power start at
2592 or later. The two displayed terms can start at 2430
and their combined trit there is $(x-s)R_{486}$. The forecast
of changed first hits failed. Later coefficients can change.

To derive the signed hit, put $P=A_6$ in the original signs,
$l=a-cz^2$ and $r=s(p-q)$. In orders measured in multiples
of 36, $P$ has order one and $B_6=bP^2+O(3)$.
The [six-unit windows](../contact35/README.md) and the
unit formulas give
$$
 A=P^3+lP^4+O(5),\qquad B=zP^6+O(8),
 \qquad B-zA^2=z l P^7+O(8).
$$
For B use the unit cube bound through orders below 8
at the seven-unit input. Now orient by s and apply the
[two-earlier-unit expansion](../next/README.md#two-earlier-units)
through $44D=66\cdot36$ with $L=sA$, $N=s(B-zA^2)$.
Its hypotheses use the safe unit-ending parent and its
orders $108,\ge216$. The graph through this cutoff is
$$
 N^9+(r+1)L^{21}+(sq+1)N^3L^{15}-r L^{22}
 =\alpha P^{63}+\beta P^{66},
$$
where
$$
 \alpha=s(zl+r+1),\qquad
 \beta=(r+1)s l+(sq+1)z l-r .
$$
Here $L^{21}$ uses the cube of $L^7$, so terms of L
beyond $P^4$ cannot contribute. The 24 admissible suffixes
have either $\alpha\ne0$, giving trit $x\alpha$ at 2268,
or $\alpha=0$ and $\beta\ne0$, giving trit $\beta$
at 2376. Substituting $a=b$ gives $z=0$, $r\in\{0,1\}$
since $s=-p$. If $a=-b$, eligibility forces $p=b$,
$s=b$, and $zl+r+1=b(c-q)$. This proves the table.
Multiply the indicated trit by $sx$ for the centered sign.

## What the parent tells us

Restrict here to **tied parents**, the signs given, and the same
appended pair. Full H at eight determines the child depth, even
up to independent invertible substitutions. Indeed the two
possible choices of c give distinct depths 792 for $c=b$ and
756 otherwise. Their full classes cannot be in the same orbit.

For [Paper I projection](../contact-class/k2/README.md#1-full-projection-and-change-of-parameter)
delete degrees divisible by three. **The sharp inclusive endpoint
for predicting child depth from this parent projection is 808.**
The first visible degree for $c=b$ is at most 808 and for
$c=-b$ it is greater than 808, by the complete enumeration.
This distinction survives an independent change of parameter,
since substitution preserves cubes and the first noncube
degree. No equality of all coefficients is inferred from equality
of this degree in word coordinates.

For sharpness take `122110121` and `122110122`. Both have
$x=z=2$. Both projections are zero through 807. Their first
visible degrees are 808 and 844. After appending `11` they give
2376 and 2268 respectively. This is a truncated collision,
not equality of full projected classes.

The [cycle 36 equal-parent example](../contact36/README.md#word-coordinate-controls-for-the-k-thread)
uses `1111101` preceded by eight or nine zeros. Its six-unit
classes coincide. Append `21` and the two full classes first
differ at 828 with equal depth 792. The only subsequent
tie-producing pairs are `11` and `12`. The former gives equal
depth 2376 with first difference 2448, the latter equal depth
2268 with first difference 2484. These are comparisons of
coefficients in the original coordinates.

## Checks and limits

[Rows](rows.py) uses the complete finite-row machine through
647 inclusive, hoisting the integer divisions in the transition
convolution. The state after 319 leading zeros repeats at 320.
The [check](verify.py) tests 320 starts, 32 first words and
24 eligible suffixes, a total of 245760 comparisons. It obtains
C from two zero steps by the [zero identity](../../chapter16/transfer/README.md#first-step--the-delayed-child).
The [jet calculation](jets.py) needs A through 323 and B
through 431 for X, while W needs through relative index 107
in U. The output gives projected parent heads, then suffix,
absolute h, graph trit, first change from omitting R (2592 for
no change in range) and multiplicity.

The [control check](controls.py) separately computes the actual
response jets by integer ghosts through $6M-1$ at six, eight and
ten units. It compares the entire direct ten-unit H against the
two-step calculation. Its lines give word, depth and projected
head for eight units or word, depth, trit and first change for ten.
The last three lines compare the two zero counts.

Run here with Python 3.9+, C++17, GMP and assertions. The row
file uses about 152 MiB.

~~~sh
set -eo pipefail
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 -B rows.py "$tmp/rows"
python3 -B verify.py "$tmp/rows" | diff -u expected.txt -
c++ -O3 -std=c++17 ../../../exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
python3 -B controls.py "$tmp/ghost" | diff -u controls.txt -
~~~

This is a research result conditional on the cited transfer
windows. It does not cover other zero positions or later pairs.
