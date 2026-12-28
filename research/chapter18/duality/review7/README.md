# D7 · One more pair can separate equal thirteen-unit observations

Start `bec6f05ab89349c6ddc754c8e1d5fb21085d2f41` ·
[Forecast](prediction.md) `af9de58` · [Replay](replay.sh) ·
[Output](expected.txt)

**The full D6 orbit, even with its signs, does not determine the next
full orbit.** Start with five or six zeros followed by `1211111121222`.
[D6](../orbit6/README.md) gives the same parent observation. Append
`12` to both. The children agree up to common substitution at
relative cut 3889. At 3890 their canonical residual coefficients
at 3889 are 2 and 0, even allowing parameter reversal. This is the
first cut where any fixed-label D6 merger can split under a single
common pair. Both children have the same actual contact.

The calculation is a research argument with complete finite checks
on the four D6 parents and arbitrary initial zeros. It uses the K1
entrance. There is no silence assumption on the children. A common
parameter acts simultaneously on the two observations at a stop.
Equivalence at different stops is tested separately.

## Two different future questions

Write w for the unit string, z for the number of initial zeros and
s for the parent trigger. The first sign x equals s.

| w | s | Parent centered trit |
|---|---:|---:|
| 1211111121222 | 2 | 2 |
| 1211112121222 | 2 | 1 |
| 2122221212111 | 1 | 1 |
| 2122222212111 | 1 | 2 |

**Strict future contact on the [K6 domain](../../contact-class/k6/README.md).**
There are exactly two response functions, indexed by s. This excludes
the present reading, which additionally distinguishes the two trits.
[future7.py](future7.py) checks all four single pairs and all sixteen
double pairs using the [K3 sparse rows](../../contact-class/k3/README.md).
Every tied output has a negative hit, so these tests are independent
of z. For a single pair starting with s the output is a nontie. For
$(-s,-s)$ the normalized offset and centered trit are $(-1/9,1)$.
For $(-s,s)$ they are $(-1,2)$. To distinguish s even when both
final stops must be ties, use `1122`. The normalized offsets are
$-1/3$ at s = 1 and $-1/9$ at s = 2, with trit 2 in both cases.
Thus all 18 extra D6 mergers when labels are forgotten can be
separated by this one continuation. At every later stop allowed
by K6 both zero and positive initialization have reached the
absorbing ineligible state 142 of [K2](../../contact-class/k2/README.md).
Nineteen units are outside that domain.

**Next projected observations.** At the fifteen-unit child let
$M=2187$. Take the joint orbit of E,H modulo cubes with exclusive
cuts $4M+L,14M+L$. The table counts distinct outputs within each
specified branch. The common-pair claim always compares parents
with the same s. When s varies, the branch specifies the digits
relative to s and the actual appended pair changes.

| Pair | Paper I multiplier | L | Classes per w | Tangent or labeled | Either orientation, no labels |
|---|---:|---:|---:|---:|---:|
| $(-s,-s)$ | nonzero | 4374 | 12 | 48 | 30 |
| $(-s,s)$ | zero | 3889 | 12 | 48 | 30 |
| $(-s,s)$ | zero | 4374 | 256 | 1024 | 522 |

In both twelve-class rows use D6's representative $q_{12}(z)$,
equal to $z-1$ for 6,9,12 and $\min(z,14)$ otherwise. In the last
row use $q_{256}(z)$, equal to $z-1$ for 252 and 255 and
$\min(z,257)$ otherwise. Tangent equivalence is exactly equality
of w and the indicated representative. Reversal adds precisely
the mergers between different w with equal parent trit and equal
representative, starting at representative 3 in the twelve-class
rows and 5 in the last row. These have opposite signs and hence
are excluded when retaining labels.

The forecast of collapse on the zero branch failed. In fact the
minimum number of states to return the next full orbit or a nontie
for any supplied pair is **1024**. The pair starting with s detects
the sign via the nontie. Within one sign, $(-s,s)$ separates all
(w, $q_{256}$) choices. These suffice since $q_{256}$ refines
$q_{12}$. The state count concerns unrestricted encoding of this
domain. It does not assert that the states can be read off the
parent orbit. A zero multiplier only kills the [leading window](../../synthetic/README.md#2-a-category-of-measurements),
whose largest relative child cut is $17\cdot729/3-1-2\cdot729=2672$.

## Why the parent data suffice for the finite calculation

The replay uses the [D6 complete rows](../orbit6/rows.cpp) through
degree 1943. Their entire state after 967 zeros is fixed under
another zero. For each of the 968 representatives and each w the
input consists of 972 terms of both stripped eleven-unit responses
A,B. Denote the stripped thirteen-unit responses by a,b. The
[D5 pair formulas](../orbit5/README.md#precision-audit) give 1458
exact terms of each. We need a little more of b, **only modulo
cubes**. If the last two digits of w are u,v and $y=B-uA^2$, then
$$
 b=y^3+v t^{972}y^4+\text{cube error from degree 1458}
 \pmod {t^{1944}}.
$$
Indeed use the [even auxiliary estimate](../../delay15/README.md#uniform-auxiliary-window)
at $d=486$. Before removing degree $6d=2916$ the 27th power starts
at $9d$. The other errors start at $10d$, including the fifth
power and both mixed terms in the [unit update](../../../../lean/WittCarryAtlas/Ternary/UnitResponse.lean)
since the even orders are at least $2d,3d$. The two displayed
terms use at most 648 and 972 coefficients of y.

Now take p = −s and second digit q, set $Y=b-pa^2$, $D=t^{1458}$.
The stripped child responses up to relative cut 4374 satisfy
$$
 X=a^3+D(pa^4-qY^2)+D^2 a^5,\qquad W=Y^3+qD^2Y^4 .
$$
The new trigger is −s. Put $e=-sW-X^2$ and
$R=[H]-t^{10M}[E]$, writing the latter in offsets from $14M$.
By D5 the cube term in the graph disappears. Since $X^3=s$ in
the window by the gap,
$$
 R=[X^5W-e]=[s(X^2+1)(W+s)] .
$$
Here $W+s$ starts at or above 1458, so 2916 exact terms of X
suffice. W through the whole window needs only Y below 1458.
Both follow from the exact parent prefixes.

[The check](child.py) obtains R head (3698,1) and projected E heads
(2240,2) and (2726,1) in the two branches respectively. The shift
is natural throughout because each E offset plus M exceeds 4374.
To normalize R using E requires at most $4374-3698=676$ terms
of E from its head. Thus the first branch needs e below 2916,
where the exact prefixes suffice. In the zero branch we need
projected e below 3402. Pad a from 1458 to 1944 by zeros and
use the approximate b above. In $pa^4-qY^2$ the derivative in a
is $pa(a^2+qY)$ with zero constant since $q=s$ and $Y_0=-s$.
Its order is at least 486 by the gap. Thus the first-order a
error starts at 1944, and quadratic errors start still later.
The b error is a cube multiplied by a series constant below 486.
Only cube errors in X from 2916 remain below 3402. They stay cubes
in its square by the gap. W is exact. This proves the required
projection without treating the padded series as genuine word jets.

## Orbit checks

Use [D5 normalization and exact elimination](../orbit5/README.md#4-an-exact-stabilizer-calculation)
with absolute E heads 10988 or 11474 and absolute R head 34316.
E can be normalized beyond the R width by triangular extension.
All three degrees are even, so reversal negates the odd residual
offsets and preserves canonical zero choices. The replay checks
both directions of each class description using exact byte strings.
Triangularity permits prefix restriction. In the opening example
both canonical vectors have 1 at odd offset 135 and hence reversal
cannot repair their first disagreement at offset 191.

[controls.py](controls.py) independently computes both child responses
by integer ghosts through 13121 inclusive at z = 0,5,6,13 in both
branches for every w. It compares the raw depth, trit and the
entire 676-term normalization inputs. Run `bash replay.sh` here
with Python 3, NumPy, C++17, GMP and pkg-config. Scratch builds
and rows remain outside the repository.
