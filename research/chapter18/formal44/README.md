# Cycle 44 · One or three signed predecessors

Base `aa4beaabe64cc055009aa1544bc5db7357042913` on
`codex/lean-18-reverse44`. The [Lean module](../../../lean/WittCarryAtlas/Binomial/Reverse44.lean)
proves the subset invariant of [Paper II §41](../synthetic2/README.md#41-how-many-histories-give-one-ratio)
on the [Reverse42 signed graph](../formal42/README.md).

## Statement

For terminal signed state t and any finite list ps of normalized
first letters in **forward** order, `Pred t ps s` means there is
a path from s to t spelling ps. The theorem `unique_iff` gives
exactly one predecessor if and only if every letter is one,
including the empty list. By `one_or_three`, any other nonempty
predecessor set has exactly three elements. The proof supplies
an injective parametrization by the entire ternary field with
image precisely that set. A zero label is rejected.

## Why a triple stays a triple or disappears

Letter one has an invertible midpoint update. For letter two,
the first output component is forced by the second. Inverting
a singleton either fails this compatibility check or constrains
the predecessor midpoint to an affine line. Both cases have the
form

$$
 z=z_*,\qquad a=a_*,\qquad c u+d v=1,
$$

where a is the surviving offset scalar. The inconsistent case
uses $c=d=0$. Pullback by another nonzero letter substitutes
a linear midpoint update into the equation and transports the
fixed scalar by a nonzero multiplier. The right side remains
one. Thus any nonempty result still has a nonzero coefficient
pair and cannot contain the zero midpoint vector.
`line_triple` parametrizes its three solutions. This argument
works for every length without traversing a subset automaton.

## Boundary and replay

These are signed states, so the count omits multiplicities from
different raw prefixes and coincident edges. The unrestricted
statement does not require the 17-step reachability theorem.
For arithmetic use, one must still identify the graph and
surviving labels with actual updates, supply the ghost-derived
seed data and account for which predecessor states occur.
Intersecting with restricted prefix support may remove some
members of a triple. The graph count alone does not imply
uniqueness of a raw history.

Run from the repository root with pinned Lean dependencies.

```sh
cd lean
lake build WittCarryAtlas.Binomial.Reverse44
lake env lean ../research/chapter18/formal44/Audit.lean
```

The targeted build passed. The [audit](Audit.lean) checked ten public
declarations, with dependencies contained in `propext`, `Classical.choice`
and `Quot.sound`.
