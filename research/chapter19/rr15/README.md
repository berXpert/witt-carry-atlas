# RR15 · A fixed direction for every optimal grid support

[Chapter 19](../README.md) · [Forecast](forecast.md) · [Alignment proof](geometry/README.md) ·
[Direction check](direction.py) · [Independent review](review/README.md) · [Lean](formal/README.md)

**Yes. The two triples and four pairs lie on six parallel lines.**
For every optimal 37-site union, in all three [RR14 allocations](../rr14/README.md),
the direction normalized by unit change in $u=U_{27}$ is

$$
d=e_{U_{27}}-e_{V_{27}}.
$$

Over the ternary field each step increases $U_{27}$ by one, decreases
$V_{27}$ by one and fixes the other 28 coordinates. The two triples
fill their lines. Each pair omits one grid point. The direction is
the same even across different optimal unions. The base points and
the omitted sites are separate questions.

Base `9a4fdc68cf50079063fcb0c783dcc0de724ccb2e`. The
[forecast](forecast.md) at `715b4ab` predicted alignment and left
uniqueness of the direction open.

## From cubic cancellation to parallel lines

Use the [RR8 order and offsets](../rr8/image/README.md) on the joint
image of the 56 silent histories. Normalize the three tests to the
[RR11 coordinates](../rr11/README.md) 100, 010 and 001. A test
annihilates every polynomial of degree at most three. The grid G
has depth 32808 and R consists of the remaining 132 observations.

Put $x=U_{-2187}$, $s=V_{-2187}$, $a=U_{-729}$, $D=U_0-V_6$
and $q=U_9$. The [RR14 theorem](../rr14/grid/README.md) gives six
occupied grid cells labeled by $(x,D,q)$, three for each sign of x.
The key is that $a=-x$ on G and $a=0$ on R. Multiplying any coordinate
by $a,ax,aD,aq$ gives four legal tests of its values on G alone.

The [alignment proof](geometry/README.md) first uses the A weights
to separate the two triples. The three points in each sum to zero,
which gives collinearity over the ternary field. Within each sign
the three cell slopes must then agree because their first moment
columns have just one independent relation. The $aq$ equation
equates the slopes across signs. Equivalently, the [twelve equations](review/README.md)
on fourteen sites have a seven-dimensional kernel spanned by the six
cell indicators and u. Hence every cell has the form $p=b_i+u v$
on its occupied sites, with one common vector v.

## Why the direction cannot change between unions

Write $[f]_R$ for the residual weighted sum under an arbitrary test
and similarly for G. By definition $B=[qu]_R$. We claim the vector
identity $[q p]_R=B d$, where p is the full observation vector.
Here is a quadratic polynomial certificate for that claim.

Put $w=V_0$ and $t=U_{18}$. Define three fixed vectors by the table.
Unlisted entries vanish.

| Vector | Entries equal to +1 | Entries equal to −1 |
|---|---|---|
| L | $U_{-2187},U_{-243},U_{-27},V_{-81},V_9$ | $U_9,V_{-2187},V_{-729},V_{-27},V_{27}$ |
| M | $U_0,V_0$ | none |
| N | $U_{18}$ | $V_{18}$ |

On the entire image,

$$
1_R(p)\,q(p)\,(p-u d)=(x-s)(-q L+w M+t N).
$$

Indeed, on G we have $x=s$. On R with $q=0$, either $x=s$ or
$w=t=0$. On R with $q\ne0$ we have $q=x-s=-x$ and
$p-u d=x L+w M+t N$. The [finite check](expected.txt) verifies
these cases and all 30 components of the displayed equality at
each of the 26,376 observations. The right side has degree at
most two, so its weighted sum vanishes. This proves the claim.

Apply it to the normalized B test. Its residual contribution to
the $q p$ moment is d. On each grid cell the mass is zero, so the
intercept $b_i$ drops out. Each sign half contributes v because its
$qu$ moment equals one by RR14. The global moment therefore gives
$$
v+v+d=0,\qquad v=d.
$$
The [check](direction.py) also verifies closure of the grid under
addition of d. Thus all six full lines belong to the arithmetic
grid, including the four unused points.

## Reproduction and scope

Run `bash research/chapter19/rr15/replay.sh` from the repository root.
The [audit](review/README.md) rechecks 212,784 moment sums for the
three RR14 examples and independently recovers all thirty normalized
within-cell differences across them. The universal argument uses
the cell theorem and the quadratic certificate, with no enumeration
of optimal unions. [Lean](formal/README.md) proves five conditional
vector lemmas. The arithmetic hypotheses and full-image checks
remain external. This result concerns the fourteen grid sites.
