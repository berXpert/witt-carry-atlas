# KJ3 · Optimal unequal H, E and A cutoffs

Base `7ab35cdec7fa00dfa7c9b7f641f627d04f5f1ffd` ·
[Population](population/README.md) · [Direct witnesses](review/README.md) ·
[Canonical decoder](normal/README.md) · [Lean](../../formal-kj3/README.md)

**Exactly two triples are Pareto optimal.** The order is H,E,A.
A larger cut includes more coefficients. Each entry is exclusive,
relative to 2268, 648 or 324 respectively. Zero omits a reading.

| Minimal cuts | H below | E below | A below |
|---|---:|---:|---:|
| (300, 0, 300) | 2568 | omitted | 624 |
| (297, 320, 320) | 2565 | 968 | 644 |

Thus saving one, two or three H positions from 300 costs the same
minimum E and A windows. Increasing just one of E and A cannot make
up for a deficit in the other. If costs are linear per relative
position with positive weights, prefer the second row exactly when
$3w_H>320w_E+20w_A$, with a tie at equality.

## Scope and completeness

Use [KJ2](../kj2/README.md) throughout. For the 245760 Cycle 39
parents supply x,s and use one invertible parameter over F3 with
either linear sign acting simultaneously on the three projections
modulo cubes. Predict both twelve-unit depths and H trits. Within
the integer box from 0 through 324 in each coordinate, a triple
suffices **if and only if** it dominates one of the two rows.
The same frontier holds for just the depths. This classifies
203200 sufficient triples out of 34328125 by monotonicity.

* KJ2 supplies the first row. Its [unequal witnesses](../kj2/windows/edges.txt)
  exclude H below 297 or A below 300 even with both companions full.
* For H from 297 through 299, the [sweep](population/README.md)
  proves sufficiency when both E and A reach 320. Only stripped
  H heads 190 and 191 need another test. Their respective thresholds
  are 317 and 320 when the J offset 108 lies outside the H window.
  A [second calculation](normal/README.md) gives an explicit lookup
  using six coefficients after normalizing the quotient.
* At k=191, [integer ghosts](review/expected.txt) give unequal
  depths for `11122012211` and `22111012212`. Two negative
  substitutions match them at (299,324,319) and (299,319,324).
  This excludes all remaining triples. For k=190 the controls
  likewise exclude 316 when H is at most 298.

The upper proof relies on the earlier parent reduction and finite
computations. The lower witnesses use direct compositions.
[UnequalCut](../../formal-kj3/README.md) verifies the derivative
precision and why matching A forces H in a vanishing J window,
including the k=191 specialization. The census and the frontier
classification remain outside Lean. No conclusion is drawn for
the tangent-only frontier or cuts beyond 324.

[Reproduce KJ3](../../../../CHECKS.md#kj3-unequal-cutoffs) ·
[Next question](../../ROADMAP.md#kj3--unequal-cutoffs)
