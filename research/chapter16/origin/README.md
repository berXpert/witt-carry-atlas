# Does every descent remember a cancellation three digits earlier?

Base `58305b2bbe3a7b4c47c7f0ea7ef418df39657de3`. **Yes through length thirteen. The all-length
converse is open.** For a word w let d and e be the orders of its
two responses A and B. A descent means d > e. The candidate origin
is the unique prefix s obtained by stripping three digits.

At every tested length, descents are exactly the words s0bb where
s ends in a unit, has orders $(m,2m)$, and b is its faster sign.
At s the children have responses $B-bA^2$. The delayed sign is
$\beta=[t^{2m}]B(s)$, so $b=-\beta$. Thus a descent identifies
a historical event and its direction without identifying the stem.

| Length | Descents | Largest d/m |
|---:|---:|---:|
| 9 | 194 | 61/8 |
| 10 | 714 | 125/16 |
| 11 | 1,830 | 125/16 |
| 12 | 6,266 | 253/32 |
| 13 | 17,126 | 253/32 |

The [backward census](../backward/README.md) covers all 1,594,323
strings at length thirteen by order bounds plus 9,290 direct
zero-child calculations. It compares sets rather than just counts.
It also gives an infinite family with $d=8m-3$, $e=6m$.
So a strict bound $d<8m$ would have the best possible constant.
The simpler proposed upper bound of four times the stem depth plus
its delayed order already fails at length twelve.

## What is proved in each direction

* [Lean](../descentlean/README.md) derives the unique descending sign
  from low-order series and second-order hypotheses. The [written
  comparison](../revisit/README.md) supplies the hypotheses on a
  specified domain. The full Witt-to-series implication is not formalized.
* [Backward reduction](../converse/README.md) proves that before a
  first exceptional zero a descent must be a delayed child of a
  unit-ending tie. To place the earlier tie exactly three steps back,
  one must still exclude a final run of three units and two boundary
  cases involving zeros. The [stronger test](filter.md) sometimes
  computes the exact order in the three-unit case.
* An exceptional zero means that appending zero to a unit-ending
  equal-order pair of depth H produces depth at least $3H/2$.
  The reduction uses the [growth induction](../../../exploration/growth.md).
  Applying it beyond that domain would assume part of what we seek.

## The two branches first separate at seven times the stem depth

Here is a link to the original zero-rise question. Use the
[explicit six windows](../revisit/README.md) at the stem.
Compare the descending response F at s0bb with the response G
at s0ββ0, the equal sibling followed by zero. Write
$\alpha=[t^m]A(s)$. Then
$$
G-F=\alpha t^{7m}+O(t^{7m+1}).
$$
For example s = 1 gives the descent 1022 and the companion 10110.
The comparison is between their response polynomials, even though
the words have different lengths.

**Proof.** Write $a=A(s), f=B(s), x=A(s0), j=B(s0)$.
The window calculation gives $x=a+f$, $j=a^3-afx+O(>4)$,
where $O(>k)$ means order strictly above $km$. Let
$P_u=A(s0uu)$. Subtracting the [repeat formulas](../../../exploration/growth.md#3-which-triples-still-need-work)
gives $P_\beta-P_{-\beta}=\beta j^2+O(>7)$.
For $T=A(s0\beta)=j-\beta x^2$, the zeroth window at
s0β reaches $9m$ by the two shifts. Its second order is $4m$
from the unit formula at s0, since the third coordinate there
has order $6m$. Hence the ghost cutoff also reaches $9m$.
The next unit formula gives $B(s0\beta\beta)=T^3+O(>7)
=-\beta x^6+O(>7)$. Appending zero adds this B to $P_\beta$.
Consequently
$$
G-F=\beta(j^2-x^6)+O(>7)
=\beta a f x^4+O(>7),
$$
using $j-x^3=-afx+O(>4)$ and $-2=1$ in the ternary field.
The leading coefficient is $\beta^2\alpha^5=\alpha$.

Thus if either depth is below $7m$ the two depths agree. If one
exceeds $7m$ the other is exactly $7m$. Both can equal $7m$.
[Direct coefficients](coeff.txt) check all 118 applicable stems
through length five. The [order replay](companion.txt) through
length eight gives the following split.

| Descending depth | Companion depth | Stems |
|---|---|---:|
| Below 7m | Same | 2,104 |
| 7m | 7m | 128 |
| 7m | Above 7m | 312 |
| Above 7m | 7m | 312 |

[Cycle 24](../balance/README.md) explains the two groups of 312.
A final sign flip exchanges sides. A recursive flip also preserves
the larger depth. An immediate
application is that an exceptional companion at depth at least
$9m$ requires the descent depth to be exactly $7m$.

[Measurement experiments](cost.md) · [Replay](../../../CHECKS.md#cycle-twenty-three)
