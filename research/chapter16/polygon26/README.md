# Exact costs on three regular polygons

Cycle 26, base `5c395c7fa5eb2e6d4000f3a057d95163600ea982`. Written argument
and finite checks. This extends the [one-triple audit](../../audits/chapters15-17/hexagon.md)
by weighting the projections separately for each prime factor of a wire
dimension. In particular it covers **two** deficient triple directions
on the hexagon at $[2,18]$.

Use [one copy of the exact tensor](../geometry.md) over the ternary field,
integer wire dimensions, arbitrary finite auxiliary sites and cycles.
The digits are in natural order on a regular polygon of circumradius one.
The unaugmented numerical output is at its center. Costs use units of
$\log_2 3$. The shortest contiguous intervals that both distinguish all
words and retain the full cost have the following widths.

| Digits | Width | Witness | Cost | Cyclic ranks in order of first digit |
|---:|---:|---|---:|---|
| 4 | 6 | [33,38] | 4 | 9,9,8,9 |
| 5 | 8 | [63,70] | 5 | 27,27,25,27,27 |
| 6 | 10 | [172,181] | 6 | 27,27,27,25,27,27 |

Every interval one slot shorter has a collision, and any shorter
interval can be extended to that length. The same cost proof works
for [2,9], [2,19] and [2,18] respectively without requiring identity.
In particular projection gives cost six also for [2,19] and [2,20]
on the hexagon. The [clustered polygons](../compress/README.md)
have different answers.

## From integer cuts to directional weights

For the square take two perpendicular unit normals through edge
midpoints. For the pentagon take its five vertex vectors, and for
the hexagon one vector from each opposite vertex pair. Set
$H(e)=\sum_u|u\cdot e|$. Its maximum on unit vectors is respectively
$\sqrt2, 1+\sqrt5, 2$, attained at every vertex direction. Indeed
$H$ is the maximum of the signed sums of the normals dotted with $e$.
For the square this is Pythagoras. For the pentagon the sum of all
normals is zero, so up to sign any signed sum is twice the sum of at
most two normals, largest for adjacent ones. For the hexagon choose
the signs of the normals so that $u_1+u_3=u_2$.

On almost every cut perpendicular to such a normal let $k$ count the
vertices away from the output, and $P$ be the product of dimensions
crossing. Its rank lower bound is $3^k$ except where tabulated below.
The largest blocks have size two on the square and three otherwise.
Smaller nonempty blocks on these cuts lie in a full block, so have
full rank by extending any putative row relation. For the hexagon
only singletons need this observation. For the pentagon every adjacent
pair belongs to two triples.

Write $x=v_2(P), y=v_5(P), z=v_{13}(P)$. The table gives an integer $q$
such that $\log_3 P\ge k+q/25$ on each cut. In an exceptional direction
the listed lower bound replaces $3^k$ only at maximal $k$. Use the same
$q$ at all offsets, including cuts with no digits on the far side.

| Polygon | Normal | Lower bound at maximal $k$ | $q$ |
|---|---|---:|---|
| Square | through deficient pair | 8 | $-x$ |
| | other | 9 | $2x$ |
| Pentagon | through deficient triple | 25 | $-y-z$ |
| | each other | 27 | $2(y+z)$ |
| Hexagon | $u_1$ | 25 | $-y-z$ |
| | $u_3$ | 26 | $y-z$ |
| | $u_2$ | 27 | $y+4z$ |

At [2,18] orient $u_1,u_3$ along the lines of the normals through
vertices 1 and 6, choosing signs as above. Each lower bound holds
on either side of the output. The [checker](check.py) verifies the
inequalities for $1\le P<125$ by raising to the 25th power. For
$P\ge125$ any positive surcharge is at most $\frac14\log_3 P$
since $2^{25}\ge3^8$ and $5^{25}\ge3^{16}$, and $125^3>27^4$.

## Paying for two deficient directions

Move the surcharge to the left and integrate over all offsets. Since
valuations are additive, the contribution of a wire of dimension $D$
and displacement $e$ becomes
$$
\sum_u\left(\log_3 D-q_u(D)/25\right)|u\cdot e|.
$$
Split $\log_3 D$ into the logs of the prime factors with multiplicity.
For each prime $p$ divide its contribution by $\log_3 p$ and put
$t=1/(25\log_3 p)$. It suffices to stay within the original maximum
of $H$ for $\|e\|=1$. Unaffected primes are immediate.

* Square, $p=2$. The squared maximum is
  $(1+t)^2+(1-2t)^2=2-2t+5t^2\le2$ since $0<t<1/10$.
* Pentagon, $p=5,13$. The exceptional absolute projection is bounded
  by the other four combined since the five vectors sum to zero.
  Its increase by a factor $1+t$ is paid for by the decreases to $1-2t$.
* Hexagon, $p=5$. The same triangle argument works with factors
  $1+t,1-t,1-t$ in order $u_1,u_2,u_3$.
* Hexagon, $p=13$. This time both outside weights are $1+t$ and
  the middle weight is $1-4t$. With matching outside signs the signed
  sum has norm $2-2t$ or $6t$. With opposite signs use
  $u_1-u_3\perp u_2$ to get squared norm
  $3(1+t)^2+(1-4t)^2=4-2t+19t^2\le4$ since $t<1/25$.

The integral of $k$ summed over normals is the sum of $H$ over the
vertices. Every vertex attains the same maximum. Dividing by it gives
cost at least the number of vertices. One dimension-three spoke per
digit attains this bound.

## Boundary and replay

At [2,17] on the hexagon one triple has rank 24. A crossing product of
24 has neither a factor 5 nor a factor 13, so the hexagon certificate
above fails. The exact cost there stays open.

From the repository root, with Python 3 and assertions enabled, run

```bash
set -o pipefail
D=research/chapter16/polygon26
python3 -B "$D/check.py" | diff -u "$D/results.txt" -
```
