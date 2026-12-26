# Separated readings force rank at least 35 at the seven-digit middle cut

Base `b4f6cbac177023c5954cd40e5bbdce5dbcb5ed7b`. The mixed case of
the [placement argument](../three/README.md) admits a stronger bound.
For readings $F,G$ on opposite sides of a cut with unfolding $M$,

$$
\operatorname{rank} M\ \ge\ \operatorname{rank} F+\operatorname{rank} G-1.
$$

[Bound.lean](../../../lean/WittCarryAtlas/Mixed16/Bound.lean) proves
this over every prime field. Take $F$ on the right and $G$ on the
left. Let $S$ be the span of rows with all left output coordinates
constant, inside the full row space $T$. Selecting the right coordinate
of $F$ gives $\dim S\ge\operatorname{rank} F$. Now project onto the
all-constant right coordinate with a linear map $P$. The image $P(S)$
has dimension at most one, while $P(T)$ contains every row of $G$.
Rank-nullity and inclusion of the restricted kernels give

$$
\dim T-\dim S\ \ge\ \dim P(T)-\dim P(S).
$$

The proof works regardless of the number of output blocks. It requires
only the indicated row and column selections, with an all-ones matrix
at their constant coordinates.

[Placement.lean](../../../lean/WittCarryAtlas/Mixed16/Placement.lean)
uses explicit selectors. The theorem `all_sites` takes the minimum of
three lower bounds, obtained by adjoining a constant row to $F$ when
it is on the left, adjoining $G$ horizontally when both are on the
right, and using the rank sum minus one for the remaining placement.

The theorem `seven` specializes to the actual Chapter 15 coefficient
functions for slots 6 and 5 in zero-based numbering. It assumes the
[finite ranks](../three/check.py) of 26 and 10, and both augmented
ranks of 27. It proves a lower bound of 27 for every placement and
**35 in either separated orientation**. Consequently any layout
attaining 27 at this cut must keep readings six and seven on the same
side. The two readings can still occupy different sites on that side.

The finite ranks and the realization of selectors in a concrete layout
are hypotheses. The Lean proof does not enumerate words or placements.
