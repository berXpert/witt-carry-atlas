# KJ1 · Formal joint differential contact

Base `2d7f5306e5537ff0df6f4f7c549898a6b2a73c2e`.
[Research argument](../knowledge-jet/README.md) ·
[Lean module](../../../lean/WittCarryAtlas/Binomial/JointContact.lean) ·
[Axiom audit](Audit.lean)

## Full power series

* `cleared` and `homogeneity` work over any commutative ring.
  `quotient_identity` proves the division formula in a field for
  nonzero e and a.
* Over any field, `transport` applies the formal chain rule to H,E,A
  under the **same** substitution. The resulting N transforms with
  weight six. No derivative must be nonzero for this statement.
* For zero constant term and nonzero linear coefficient α of the
  parameter, `order_pull` preserves order at every natural weight w,
  including infinite order of the zero series. At finite order n,
  `leading` gives the multiplier α^(n+w). See also `order_mul_unit`,
  `order_contact` and `signed_contact`. The last theorem assumes n even
  and α² = 1, as holds for either nonzero orientation over F₃.
  Characteristic three alone does not imply the square condition.
* `Ratios` requires E′ and A′ nonzero and witnesses R,S in the
  power-series ring with H′ = R E′ = S A′. It allows H′ = 0.
  `ratios_transport` constructs witnesses after substitution and
  `scalar_transport` identifies the resulting Q for any such witnesses
  with the pullback at weight zero. This avoids treating a nonunit
  denominator as invertible. Laurent series with poles are outside scope.

## Finite jets

`jet` proves that equality of all three input jets below m+1 suffices
for equality of N below m. This uniform absolute bound does not
optimize the separate cutoffs using input orders. The particular
F₃ cancellations, ghost computations and population tests are separate
research checks.

## Replay

From the repository root with the locked Lean and mathlib versions

```sh
cd lean
lake exe cache get Mathlib.RingTheory.PowerSeries.Derivative Mathlib.Tactic.Ring Mathlib.Tactic.FieldSimp
lake build WittCarryAtlas.Binomial.JointContact
lake env lean ../research/chapter18/formal-kj1/Audit.lean
```

The targeted build passed. All 20 declarations use at most
`propext`, `Classical.choice` and `Quot.sound`.
