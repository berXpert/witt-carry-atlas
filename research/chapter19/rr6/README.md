# RR6 · Intrinsic recovery at fifteen units

[Chapter 19](../README.md) · [Forecast](forecast.md) · [Decoder](decoder/README.md) ·
[Independent review](review/README.md) · [Plane bases](planes.md) ·
[Lean](formal/README.md) · [Replay](replay.sh)

Base `7c54849437631ae937d08a05cfa9f68826ae0ff6`. Forecast `3ed08ab`
preceded the calculations.

**Both depth and the graded leading term survive a common change of
parameter on all 56 silent histories.** The joint reading needs just
27 degrees beyond the two sparse boundaries. The forecast allowed 162.
At the sharp common cut, two adaptive linear readings suffice given
the signs. Three fixed ones are necessary.

## What survives reversal

Take the 56 rows of the [RR5 census](../rr5/ghost/rows.txt) with
$h\ge32805$. Put $U=A(f)$ and $V=B(f)$ for the same invertible
ternary series $f=e t+O(t^2)$. The leading signs $x=U_{4374}$ and
$s=V_{8748}$ are unchanged. For $g=s(A+B)$ and $E=sB-A^2$, substitution
takes $H=g^7+g^5E+E^3$ to $H(f)$. A head $Lt^h$ therefore becomes
$e^h Lt^h$. The intrinsic object is its class in
$(t)^h/(t)^{h+1}$. Only the 12 odd heads change sign under reversal.
The table reports the coefficient **in the observed parameter**.
For the original word convention replace the odd coefficient by $-x$.

With inclusive cuts $(6588,10962)$ put
$$
Y=U_{6480}+U_{5832},\qquad W=V_{10935},\qquad D=V_{10962}-sxU_{6588}.
$$

| Condition in order | Count | h | Observed coefficient |
|---|---:|---:|---:|
| $Y=-x$ | 8 | 32808 | 1 |
| $Y=x$ | 4 | 32814 | 1 |
| $Y=0$, $W\ne0$ | 12 | 32805 | $-xW$ |
| $Y=W=0$, $D\ne0$ | 24 | 32832 | $xD$ |
| $Y=W=D=0$ | 8 | 32856 | $-xs$ |

The RR5 pair itself fails. At $x=s=1$ the word `212112121111122`
at depth 32856 after $f=t(1+t^7)$ gives $(U_{6561},U_{6723})=(0,1)$.
The word `212111212222122` at depth 32832 gives the same pair in
word coordinates. They share all seven sparse pairs.

On the 44 histories in the four mixed fibers, $Y=0$. At the odd
head $W=e$. On the last two rows parameter motion in the two
offset-27 coefficients cancels in D. The [decoder proof](decoder/README.md)
checks the required supports on every history and explains why
higher substitution terms cannot change the answer. This is a
conditional decoder for inputs already known to be silent. Under
[Paper III's transfer](../../chapter18/papers/III.md#2-transfer-to-the-final-word)
the corresponding normalized contact is $(h-13122)/826686$.

## Joint precision

Measure offsets from 6561 and 10935, including the endpoint.
On each mixed fiber the [independent calculation](review/README.md)
gives two incomparable ways to recover the head within the forecast
window. Use both series through offset 27, or just B through offset
57. The B-only decoder also recognizes the special histories
and obtains the signs it needs directly from B. There are collisions through offsets
$(162,26)$ and $(26,56)$ in every sector. These rule out every weaker
choice in that window by truncation. For instance the depth-32856 word above matches the depth-32832
word above through $(162,26)$ after substituting $t(1+2t^6+t^7)$
in the former. The witnesses leave open whether longer
A jets can compensate for still less B information.

## What a measurement costs

A raw query reads one coefficient. A linear query returns one trit
from a linear combination chosen with any supplied information.
Adaptive queries may also use earlier answers. All costs here are
worst case at the joint cut $(6588,10962)$.

| Information supplied | Raw fixed | Raw adaptive | Linear fixed | Linear adaptive |
|---|---:|---:|---:|---:|
| Signs and mixed fiber | 3 | 3 | 2 | 2 |
| Signs only, all 56 | 5 | 4 | 3 | 2 |
| Silence only, all 56 | 5 | 5 | — | — |

[Raw query bounds](decoder/README.md). Dashes leave linear costs
without signs open. On the mixed set read W and D. With signs alone
read Y, W and D, or **first ask for $Q=W+Y$**. At most one summand
is nonzero. If Q vanishes, ask for D. Otherwise ask for Y, which
separates the two special depths from the odd case where $W=Q$.
Even a single mixed fiber has four different word heads, exceeding
one trit's capacity.

### Why two fixed linear readings fail

Take $x=s=1$. The [witness calculation](costs.py) applies
$f=t(1+ct^d)$ for all three c to each of [five words](costs.txt).
Write $(u,v)=(U_{6588},V_{10962})$. For the three deepest word heads
the remaining coefficients are identical, and the nine pairs fill
the ternary plane. Depth 32856 occurs precisely on $v-u=0$.
Consequently the kernel of any successful linear map restricted to
this plane must be contained in the diagonal. Its image has at least
three points, even for depth alone.

For each special depth, the remaining coefficients are again fixed
as c varies within that word. At 32808 the three pairs are
$(0,1),(1,0),(2,2)$ using $d=8$. At 32814 they are
$(2,1),(2,2),(2,0)$ using $d=2$. In each triple every difference
between distinct points is off the diagonal. Each special depth
therefore needs three further outputs, disjoint from the deep
outputs and from each other. Depth 32805 needs at least one more.
This requires at least ten outputs. Two fixed ternary readings have
only nine. The same argument on the deep plane plus 32805 excludes
one linear measurement of depth on the mixed set.

## Why plane tests succeed again

[Eleven explicit planes](planes.md) give two trees, one per sign
type. Each edge equates two later depth classes. Projection retains
enough edges at every shorter prefix. Thus a readable depth function
admits a cubic precisely when all values after 30618 agree. A
quadratic already suffices in that case. [Lean](formal/README.md)
verifies the kernel and coarsening arguments given the rows.
The arithmetic enumeration and substitution proofs remain external.
