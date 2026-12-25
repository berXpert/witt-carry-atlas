# 16.5 · Resolving cycles with coefficient readings

Base `659e75206941222c3ca2d2034bab50df38de7eb1`. Run
`python3 research/chapter16/readings/check.py` with the parameterized
[tie sampler](../ties/check.py). We enumerate every ternary word of
each length, including leading zeros, modulo $t^{160}$ at lengths five
and six and $t^{314}$ at seven. Every child order used is witnessed.

For each tie word take the edge $(p,m)$ of signed child orders. Compare
two row sets, the lexicographically first word per edge and **all** tie
words. We want to recover the total weight on each edge in an arbitrary
linear combination of rows over $\mathbb F_3$. We know the two marginal
order histograms and add readings through degree $K$ inclusive from both
children. Numeric readings give weighted sums of coefficients. Indicators
give weighted histograms of coefficient values, with zero counts inferred
from total weight. We do not require recovery of individual word weights.

| Length | Words | Edges | Initial deficit | First per edge, either encoding | All, indicators | All, numeric |
|---:|---:|---:|---:|---:|---:|---:|
|5|86|40|1|18|19|20|
|6|194|54|3|26|38|83|
|7|714|134|23|56|164|313|

The last three columns give the least $K$ for these consecutive readings.
At length seven all 23 dimensions of ambiguity persist through degree
157 with indicators and 300 with numeric readings. They vanish within the
next seven and thirteen degrees respectively. The first representative per
edge severely understates the cost when weights can move within an edge.

## Rank certificate

Let $J$ be joint edge indicators, $M$ the two marginal order blocks and
$C$ all coefficient columns through the current degree. Compute

$$
\delta=\operatorname{rank}[J,C]-\operatorname{rank}[M,C].
$$

Each marginal column sums joint columns. Thus the second column space lies
in the first, and equality means every joint column is a linear combination
of available readings. Equivalently every row weighting annihilating
$[M,C]$ also annihilates $J$. By rank-nullity the image of these invisible
weights under the joint reading has dimension $\delta$. This accounts for
repeated edges without assuming identical coefficients on a fiber. The
script prints every change as (degree, deficit), starting at −1 for orders
alone. These are finite field checks with no claim of optimal sparse sampling.
