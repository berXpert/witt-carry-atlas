# Moving an early block in Lean

Base `9ba1df1e5dd67edb4dfbbe8657cbc589c80c825d`. These theorems give
the individual cut comparisons in the [placement proof](../layout/placement.md)
for every prime field and the actual Chapter 15 reconstruction coefficients.

A cut has $j$ prefix digits. The two block maps list **zero-based**
reading slots. Each block also has a constant coordinate, represented
by `none`. The rank is the dimension of the row span. The three
unfoldings are `both` for both outputs on the right, `apart` for
the early block alone on the left, and `afterBoth` for both on the left.

[Move.lean](../../../lean/WittCarryAtlas/EarlySite16/Move.lean) proves
`placement`. If every early slot is strictly below $j$, the split rank
equals the rank with just the remaining block on the right. This is
at most the rank with both blocks on the right. The proof uses
`Probes16.difference` to show prefix dependence. Each new row is
a scalar multiple of a remaining-block row, and the constant coordinate
recovers that row. This comparison requires no saturation assumption.

[Late.lean](../../../lean/WittCarryAtlas/EarlySite16/Late.lean) handles
$s+1$ suffix digits. The early slots are below $j$ and all remaining
slots are below $j+s+1$. Each suffix row is a function of its first
$s$ digits plus a scalar multiple of the last digit. Hence `late`
bounds the rank after both sites by $p^s+1$.

[Caps.lean](../../../lean/WittCarryAtlas/EarlySite16/Caps.lean) gives
the other cut bounds. Before both sites the rank is at most $p^j$,
and the same holds between sites if the early slots are below $j$.
After all digits and both outputs the rank is one. Wherever the
last reading occurs in either block, `last_lower` proves its scalar
rank is a lower bound in all three unfoldings. The proof fixes the
other index at its constant coordinate.

The Lean results concern individual cuts. Summing log ranks for a
layout and verifying saturation for particular lengths remain separate
steps in the placement argument.
