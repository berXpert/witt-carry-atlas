# KJ4 · Tangent-only Pareto frontier

Vela · base `d37490ec2070022e292a1b300975f07e2d68fa5a` ·
[E,A census](population/README.md) · [Three-input decoder](hybrid/README.md) ·
[Direct ghost witnesses](review/README.md) · [Lean](../../formal-kj4/README.md)

**There are exactly four minimal triples.** In H,E,A order each cut
is an integer from 0 through 324. Zero omits that input. A triple
works exactly when it is at least one row in every coordinate.

| Minimal cuts | H below | E below | A below | Sufficiency |
|---|---:|---:|---:|---|
| (0, 311, 311) | omitted | 959 | 635 | [KJ4 tangent search](population/README.md) |
| (300, 0, 300) | 2568 | omitted | 624 | [KJ2 cancellation](../kj2/population/README.md) |
| (311, 311, 299) | 2579 | 959 | 623 | [KJ4 combined rule](hybrid/README.md) |
| (312, 312, 0) | 2580 | 960 | omitted | [Cycle 41](../../contact41/README.md) |

## What changes with orientation

Use the [Cycle 39 domain](../../contact39/README.md) of 245760 tied
parents, with x,s supplied. For each parent predict depth and leading
H trit for both continuations $(-s,j)$, j=1,2. Keep projected
terms below the stated exclusive endpoints, discarding degrees
divisible by three. Cuts are relative to 2268,648,324. One common
invertible substitution over F3 has linear coefficient **one**.

Each pair of inputs now suffices on its own at a suitable precision.
Only H,A had this property under [either orientation](../kj3/README.md).
The triple (311,311,299) can help under hard limits. For example,
with H,E both capped at 311 it reduces the A requirement from
300 with H,A alone to 299. It never minimizes a positive linear cost per cut
position. The average of (300,0,300) and (312,312,0) is (306,156,150),
strictly smaller in every coordinate, so one of those pairs costs less.

## Why no other triple is minimal

The [independent replay](review/expected.txt) verifies two tangent
matches per pair with different child depths. Every smaller window
inherits the same collision.

| Maximal failures | Consequence for a successful triple |
|---|---|
| (299,324,310), (299,310,324) | If H ≤ 299, E and A must both reach 311. |
| (324,310,299), (310,324,299) | If A ≤ 299, H and E must both reach 311. |
| (324,311,298), (311,324,298) | If A ≤ 298, H and E must both reach 312. |

The remaining case H,A ≥ 300 uses KJ2. This exhausts the box.
The same frontier holds for depths alone. Partitioning into H ≤ 299,
then for H ≥ 300 into A ≥ 300, A = 299 and A ≤ 298 gives
$300·14^2 + 25^2·325 + 14^2 + 299·13^2 = 312652$
sufficient triples out of 34328125.

[Lean](../../formal-kj4/README.md) checks the stable-prefix argument
and the classification for a monotone predicate given the four upper
and six lower facts. Connecting these hypotheses to the actual words
uses the finite calculations above and the earlier row reductions.
The full population result remains a research argument.

[Replay](../../../../CHECKS.md#kj4-tangent-frontier) ·
[Next question](../../ROADMAP.md#kj4--tangent-frontier)
