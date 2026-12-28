# Cycle 24 · variable-width kernels and the exceptional first slot

Base `8c392b1bffd18d3e6e27932eeeead99c994b7263` on
`codex/lean-18-lift24`. [Lift24.lean](../../../lean/WittCarryAtlas/Binomial/Lift24.lean)
extends [Lift23](../formal23/README.md). Write q = ⌈w/3⌉ and
k = ⌈r/3⌉, with 1 ≤ w ≤ 81 and 0 ≤ r ≤ w for the word application.
Endpoints below are inclusive. Lean uses exclusive cutoffs.

## Formal kernel

Fix s ≠ 0 and g of order 486. In the source kernel a parent difference D
vanishes through 404, a partner h through 728+r, and sD³ + gh through
1214+w. Theorems `kernel` and `unique` show that D admits a partner
exactly when D vanishes through 404+k. Its jet through 404+q determines
the partner through 728+w. The proof uses truncated division against g.

For a first term at 405+j, survival is equivalent to r ≤ 3j. Theorem
`cutoff` shows that both kernel components are zero as jets for all
solutions exactly when r ≥ 3q−2. For instance the first such r is 4
at width 6, 28 at width 30 and 79 at width 81.

## Agreement, including degree 405

For u ≠ 0, compare F = −u X^810 D with Q agreeing with −D³ through
1214+q. This is equality on the linked pair of histories. Assume D is
zero through 404. Theorem `agreement` gives two possibilities for equality.

* D is zero through 404+q.
* u = 1 and D agrees with D[405] X^405 through 404+q.

If D starts at 405, the leading coefficient forces u = 1. Subtracting the
pure degree-405 term preserves agreement for this sign. Any remaining
first term c at j with 405 < j ≤ 404+q contributes −u c at 810+j to
F−Q, strictly before the negative cube reaches 3j. Thus `at405` tests
only the retained slots. An arbitrary later coefficient outside the
window is allowed. In the [width-six example](../example23/README.md),
a degree-407 term is invisible at width six and visible at width seven.

Theorem `nonzero_equal` combines both results. A nonzero **formal**
parent jet in the kernel with agreeing transports exists exactly for
r = 0 and u = 1. The witness is X^405. This existential statement does
not assert that real histories supply the witness.

## Word hypotheses

For the [eleven-unit identity](../formal23/README.md), a history has
arbitrary leading zeros followed by eleven units. Use its parent Y,
the discrepancy E at trigger s and the parent P after the first digit
of (−s,−s). The previous `Lift23.eleven` proves P = −Y³ − sE through
1295. With the same sign and all E coefficients fixed through 1214+w,
`linked` derives the required negative cube law through 1214+q. In
`transformed` each history may use its own order-one polynomial
substitution, applied jointly to Y, E and P. Compare the resulting
observations and use the same nonzero u. The application to a given
key still needs its trigger, multiplier and actual differences.
No census, orbit completeness or pooled membership follows here.

## Replay from the repository root

```sh
cd lean
lake build WittCarryAtlas.Binomial.Lift24
lake env lean ../research/chapter18/formal24/Audit.lean
```

The targeted build passed. The 14 audited declarations used only
propext, Classical.choice and Quot.sound or a subset.
