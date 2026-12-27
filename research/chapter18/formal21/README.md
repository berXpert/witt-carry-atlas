# Cycle 21 · relative comparison at depth 486

Base `90c02510226e82f3e2336eeb8e73f259d77e4e64` on
`codex/lean-18-relative21`. [Relative21.lean](../../../lean/WittCarryAtlas/Binomial/Relative21.lean)
links the [local lifting equation](../formal11/README.md) to the
[discrepancy quotient](../formal20/README.md) for the 31 precisions of
[Paper I, §3](../synthetic/README.md#3-a-lifting-obstruction-is-a-relative-frobenius-class).
Every cutoff is exclusive. The parameters are M = 243, w = 30, m = 729+r,
0 ≤ r ≤ 30, with s nonzero in F₃ and g of order 486.

## Linear comparison

Use polynomials vanishing below 1215 as targets. The submodule
`relations` uses the original `Lift18.Image` predicate. Its elements
agree below 1245 with s a³ + g h for some a vanishing below 405 and h
vanishing below m. This includes all errors of order at least 1245.
Thus `Cok` takes the quotient by the actual image on jets.

The linear equivalence `comparison` identifies this cokernel with

    ker(H(486+m) → H(1215)),     486+m = 1215+r.

It sends a target P to its class at 486+m. The kernel computation
`project_zero` uses `Lift18.image_iff`. For surjectivity, a relative
class has a representative agreeing with a cube below 1215.
Subtracting that cube gives a target with the same class at 486+m.
This works at both endpoints, in particular giving the zero relative
space at r = 0.

For P = E + g² − sY³ vanishing below 1215, `obstruction` identifies
its image with [E + g²] at 486+m. By `solvable` this class vanishes
exactly when there exist admissible a,h with E + (g+h)² = s(Y+a)³
below 1245.

## Forgetting one coefficient

For each of the 30 steps m+1 → m, `natural` proves the equality of
linear maps obtained by forgetting before or after comparison.
The map on cokernels is surjective by `forget_onto`. Its kernel is
the image of `boundary`, which maps c to the class of g c X^m.
The kernel of that boundary is precisely the set of readings h[m]
from the coarser lifting kernel (`boundary_kernel`, `exact_boundary`).

Under comparison, `boundary_slot` gives the class of
g[486] c X^(486+m) at 486+m+1. Since g[486] is nonzero, the
[slot test](../formal20/README.md) kills that whole slot exactly
when 3 divides r. The other steps introduce one independent check.

All statements concern formal lifts with fixed s,g. They do not assert
that a lift is realized by a word, transport affine solution sets between
ties, or verify the separate cycle 20 boundary correction.

## Replay from the repository root

```sh
cd lean
lake build WittCarryAtlas.Binomial.Relative21
lake env lean ../research/chapter18/formal21/Audit.lean
```

The targeted build passed. The audit checked 23 declarations, including
the linear equivalence and both sides of the commuting square. Their
only axioms were propext, Classical.choice and Quot.sound.
