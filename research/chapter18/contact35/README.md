# One interior zero shifts the tie to the other parity

Vela · base `e6419552126ddee2522d81a361bdd2993674d310` ·
[Forecast](prediction.md) at `9e2133e` · [Certificate](expected.txt)

**No eligible suffix remains at the prescribed entrance.** After
arbitrarily many initial zeros, five units, a zero and $4+2N$
units, for every $N\ge0$ the two response orders satisfy
$$
 d\ge216\cdot3^N,\qquad e=324\cdot3^N<2d .
$$
The original first baseline $162\cdot3^N$ is lost. Even changing
the scale cannot give a tie. Thus none of the [ten signed
collisions](../contact34/README.md) splits by a first-hit test
here. All suffixes return ineligible in recognition mode and
there is no experiment under the promise. A maximum over these
eligible paths is undefined.

There is a separate [K1](../contact-class/README.md) control
one unit after the inserted zero. At that tie all ten pairs
**do** split by the relative class, although they have the same
depth, leading scalar and transferred contact. These two conclusions
use different observation points.

## The order obstruction

Count units, omitting zeros. After five units the [support
lemma](../support/README.md) gives orders $18,\ge36$. The zero
is safe since the orders differ, by [the exceptional step
criterion](../../../lean/WittCarryAtlas/Ternary/TwoZeros.lean).
Every subsequent unit preserves [safety](../../../lean/WittCarryAtlas/Ternary/DivisibilityScales.lean).
The [finite calculation](audit.py) gives the orders $(18,54)$
immediately after the zero, and $(36,72)$ after the sixth unit b,
with leading coefficients $(-b,b)$. The first order doubles since
the unit update is $A'=B-bA^2$.

After $6+2k$ units put $s=36\cdot3^k$. Inductively the orders
are $(s,\ge2s)$. Indeed [Safe.unit_cube](../../../lean/WittCarryAtlas/Ternary/FourBranches.lean)
permits $B'=A^3+O(t^n)$ when $n\le4d$, $n\le3e$ and
$2n\le3P+1$, with $P=\min(3d,2e)$ at a unit ending.

* Here $P=3s$, so use $n=4s$. The next orders are
  $(\ge2s,3s)$, allowing any cancellation in the first response.
* Now $P=6s$ and $n=6s$ suffices. The first response after one
  further unit has order exactly $3s$ because the square has order
  at least $4s$. The second has order at least $6s$.

Taking the first step at $k=N+1$ proves the obstruction.
At nine units the first orders are exactly
$216,252,288,294,297$ across the finite representatives, all with
second order 324. No reverse-row classification or silence
assumption enters this argument.

## Earlier tie as a control for the filtered class

Stop at the sixth unit b and denote this word by T. Take
$M=18$, $D=6$, $x=-b$ and trigger $s=b$. Now use
$g=s(A+B), E=sB-A^2$ and $R=C-A^3$ at T. The finite check gives
$$
 \operatorname{ord}R=180=30D,\qquad
 \operatorname{ord}E\in\{108,114,117\}.
$$
The $36D$ auxiliary bound used for uninterrupted units
[fails](../contact11/README.md#where-the-extra-precision-comes-from).
To check the transfer directly, measure orders in units of D.
The [repeated-unit formula](../entrance/README.md#2-a-tie-construction)
only requires $R=O(27)$ at the first safe tie. Its auxiliary
term has order at least $12+30=42$, the required error cutoff,
and $E^3$ has order at least 54. Hence in oriented signs
$A(T022)=g^4E+O(42)$. This is the input to the rest of the
[transfer calculation](../contact11/README.md), whose two
[ghost corrections](../entrance/README.md#3-precision-of-the-two-ghost-corrections)
use only the safe tie and the subsequent prescribed digits and
orders. In particular the same precision through weights below
48 applies to this earlier tie.

At $L=16M=288$ the filtered graph representative is
$$
 H=g^7+g^5E+E^3\equiv g^7\pmod {t^{288}},
$$
since $5\cdot36+108=288$. Its depth is 252 with trit 2,
so the normalized leading offset is $-18$ relative to $15M$
and its centered trit is 1. Append `0211022` for $s=1$ or
`0122011` for $s=2$, then `00cc` for either unit c. The transferred
orders are $(6804,7776)$ and $J=252-6M=144$, giving $J/d=4/189$.
The coefficient at that excess in $B^7+cA^8$ is c. This is
a negative-offset control, outside the silent regime.

Use the [label convention](../contact34/README.md) with each
positive initial-zero count allowed independently. For either
common choice of b the following is the first absolute degree
at which the two H jets differ.

| Degree | Label pairs |
|---|---|
| 263 | (29,57), (30,58) |
| 264 | (14,15), (16,17), (46,47), (48,49) |
| 267 | (4,32), (7,35), (28,56), (31,59) |

Even K1's quotient $Q_2$ distinguishes each pair since none
of these degrees is divisible by nine. Yet $Q_2$ kills
their common leading degree 252, which survives in $Q_3$.
The comparison is in word coordinates or after a common
invertible substitution. No independent orbit claim follows.
The table compares sets of jets because different positive
zero counts at one label need not give the same jet.

## Scope and replay

The [complete finite rows](../../../exploration/finite-coverage.md#exact-finite-rows)
through degree 324 have 158 initial states including the fixed
point at 157 zeros. [The replay](audit.py) checks equality of
the entire state at the fixed point and walks every unit
extension to nine. Value 325 denotes no term through the cutoff.
For the six-unit control it reads $X=A(T0)$ and $Y=B(T0)$,
then uses $B=X-A$ and $R=Y+ABX-A^3$ by the [zero identity](../../chapter16/transfer/README.md#first-step--the-delayed-child).
Only degrees 36 through 71 of g enter the H computation.
The final lines of the [output](expected.txt) list the two
labels, b, the two jet counts and the set of first differences
over the entire Cartesian product.

Run here with Python 3.9+, C++17 and assertions enabled.

~~~sh
set -eo pipefail
python3 -B audit.py | diff -u expected.txt -
~~~

This is a research argument with finite checks. It relies on
the earlier transfer estimates and does not cover another
location of the zero or arbitrary interior zeros.
