# KJ3 · Unequal derivative windows

Base `7ab35cdec7fa00dfa7c9b7f641f627d04f5f1ffd`.
[Lean module](../../../lean/WittCarryAtlas/Binomial/UnequalCut.lean) ·
[Axiom audit](Audit.lean) · [KJ2 precision](../formal-kj2/README.md)

## E and A at different cuts

Use the KJ2 projected windows over a field of characteristic three.
Let φ = Xz be the common change, and e,a the exclusive cuts measured
from 648,324. Suppose both pairs of derivatives admit factorizations
E′ = X^(647+k)u and A′ = X^(323+k)v, with u = qv and a unit denominator
on the target side. Then `bottleneck` shows that matching E and A
forces the target ratio after stripping to equal z^324 (q ∘ φ)
below degree min(e,a)−k. The proof restricts the two windows to
the shorter one before applying KJ2. This necessary condition alone
does not construct a matching change.

## When A determines the H match

Write J = H′ + s X^1944 A′. Assume z(0)² = 1 as for either orientation
over F₃. By `transport`, the difference between (J ∘ φ)φ′ and J computed
on the changed inputs is

$$
 s X^{1944} (z^{1944}-1) (A\circ\varphi)'.
$$

If A′ is divisible by X^(323+k), the error starts no earlier than
2267+k+243 by the KJ2 power calculation. Hence `preserve` transports
vanishing below 2267+h whenever h ≤ k+243.

For h ≤ a, `redundant` assumes this vanishing on **both** original
pairs with the same s. Matching A at cut a then forces H at cut h.
The proof reads the shifted derivative coefficients and cancels the
nonzero degree factors at every retained index.

At k=191, `match319` identifies matching E,A at (319,319) with matching
H,E,A at (299,319,319) under these hypotheses. The stripped ratio
has 128 available coefficients. Offset 108 lands just outside the
H window. At k=190 it lands inside the 299 cut, so one must still
check the zero-J hypothesis. The specific ghost matches, finite
population and minimality of cuts remain external research checks.

## Replay

From the repository root

```sh
cd lean
lake exe cache get Mathlib.RingTheory.PowerSeries.Derivative Mathlib.Tactic.Ring Mathlib.Tactic.FieldSimp
lake build WittCarryAtlas.Binomial.UnequalCut
lake env lean ../research/chapter18/formal-kj3/Audit.lean
```

The targeted build passed. All ten audited declarations use at most
`propext`, `Classical.choice` and `Quot.sound`.
