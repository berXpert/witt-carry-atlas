# How quickly can neighboring ranks change?

Base `ae76a13c89fe4a5078f43c75cd9e37546a0192fa`. For the
[numeric readings](../probeslean/README.md) over any prime field,
put $n=j+1+s$ and let $r_j$ be the column rank at cut $j$.
For every pair of neighboring cuts, including the final output,

$$
r_{j+1}\le p r_j,\qquad r_j\le p r_{j+1}.
$$

[Slice.lean](../../../lean/WittCarryAtlas/Neighbors16/Slice.lean)
fixes the last prefix digit to any field element $a$. For an actual
probe column this moves $a$ to the front of its suffix.

[Ratio.lean](../../../lean/WittCarryAtlas/Neighbors16/Ratio.lean)
proves the two bounds with different linear maps. Taking every slice
of a function at cut $j+1$ determines the function, giving an injection
into $p$ copies of the space at cut $j$. In the reverse direction take
$p$ possibly different functions at cut $j+1$, one per digit, and sum
their corresponding slices. Every individual column at cut $j$ occurs
by setting all but one function to zero. The image is exactly the
earlier column space.

## A quantitative refinement of propagation

Write $B_j=j+1+\sum_{i=0}^{n-j-1}p^i$. The
[adjacent-cut proof](../propagate/README.md) propagates zero deficits.
[Deficit.lean](../../../lean/WittCarryAtlas/Neighbors16/Deficit.lean)
also bounds nonzero deficits.

$$
p(p^j-r_j)\le p^{j+1}-r_{j+1},\qquad
B_{j+1}-r_{j+1}\le B_j-r_j\quad(s>0).
$$

The first inequality follows directly from the growth bound and holds
even at the output. For the second, embed the coefficients of a relation
on the later generators into the earlier index set by extending them by
zero. Restriction to digit zero proves the image is a relation. This map
is injective, so the dimension of the space of relations cannot increase.
At cuts with at least one suffix digit, rank-nullity identifies that
dimension with the difference between the generator count and the rank.

In particular a one-dimensional shortfall from the generator bound
cannot grow to two at a later interior cut. The inequalities alone
do not establish the central rank equalities.
