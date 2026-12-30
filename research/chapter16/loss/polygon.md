# What a lost rank forces on a regular hexagon

Use the [cycle 20 model](../compress/README.md) with six ternary
digits in natural order on the unit circle and the output at zero.
Measure cost in units of log base two of three. The full cost is 6.

For [2,20], **the exact cost stays 6 on the seven prescribed sites,
even allowing cycles. It also stays 6 for trees with arbitrary extra
junctions.** A cheaper realization would require both extra sites and
a cycle. [Cycle 26](../polygon26/README.md) proves cost six even with both
freedoms for [2,18] through [2,20]. The original lower bounds follow.

[Exhaustive ranks](polygon.txt) show that 126 is the only triple of
rank below 27, with rank 26. Every singleton has rank 3 and all
larger sets have rank at least 9. Swapping digits 2 and 3 makes
all six consecutive triples full, certifying cost 6 even with arbitrary
extra sites by the integrated line bound. Thus one lost rank in the
original labeling has a different effect from the [clustered case](../compress/README.md).

## Wires among prescribed sites

Give each wire weight $\\log_3 D$ for integer dimension D.
Sum the six cut inequalities for cyclic triples against all remaining
sites including the output. The sum of crossing weights is at least
$18-\\log_3(27/26)$. A spoke crosses three cuts. A chord skipping
zero, one or two vertices on its shorter arc crosses 2, 4 or 6 cuts
and has length 1, $\\sqrt3$ or 2. Hence three times cost exceeds or
equals that crossing sum plus at least $\\log_3 2$ if even one
nontrivial chord is non-antipodal. This covers the deficit.
If all nontrivial chords are antipodal, summing singleton cuts already
gives 6 since each chord costs twice its weight. Direct spokes attain 6.

## Trees with arbitrary junctions

Root at the output. For any edge let I be its downstream digits and
$u_i$ their positions. Its weight is at least the log base three of
the I-cut rank, hence at least $\\|\\sum_{i\\in I}u_i\\|$.
Indeed a singleton needs one, and any subset sum has norm at most
two. Cancel opposite pairs and check the remaining at most three
vertices, whose largest sum occurs for three consecutive vertices.
Multiply by edge length and bound below by the dot product of the
outward displacement with that sum. Summing over edges telescopes
along each root path and gives $\\sum_i u_i\\cdot u_i=6$.
A forest can be connected with dimension-one edges. This argument
also works at [2,19].

## Bound allowing all networks

In the three directions pointing to vertices 1, 2, 3, integrate
the line-cut inequality over offsets and divide the sum by two.
Each wire contributes at most its cost since the sum of the three
absolute projections of a unit vector is at most two (maximize over
the eight choices of signs). Direct spokes give equality. For [2,20]
the only deficit occurs along direction 1 over offsets from 0 to 1/2,
where 612 is isolated. Thus the general cost lies in
$[6-\\tfrac14\\log_3(27/26),6]$. The [later proof](../polygon26/README.md) attains the upper endpoint.
