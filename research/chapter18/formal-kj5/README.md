# KJ5 · Forcing the next projected E coefficient

Base `2a3fb9d85b97a0305ad905b4466570ab861bfaf9`.
[Lean module](../../../lean/WittCarryAtlas/Binomial/TangentStep.lean) ·
[Axiom audit](Audit.lean) · [KJ4 stable prefixes](../formal-kj4/README.md)

## Tangent step

Over a field of characteristic three let d be the first retained degree
of E. Thus 3 does not divide d, E[d] is nonzero, and `Quiet E d` says
that all earlier retained coefficients vanish. Earlier cube degrees
are unrestricted. The proof of `invisible` uses differentiation to
show that their substitutions contribute only at discarded degrees.

For i > 0 compare Xv to Xu with v(0) = 1 and u = v + X^i w.
The parameter coefficient at i+1 changes by c = w(0). The higher
coefficients can be arbitrary. The theorem `earlier` preserves every
retained coefficient below d+i. If d+i is also retained, `step` proves

$$
 [X^{d+i}]E(Xu)=[X^{d+i}]E(Xv)+d E[d] c.
$$

First remove the degree d monomial. The remaining series is quiet
below d+1, so the earlier-coefficient result applies through d+i.
For the removed term, `power_step` computes the first possible change
in u^d − v^d by induction on d.

Given a current match below d+i, `branch` characterizes all extensions
through that degree. If retained, the discrepancy divided by d E[d]
forces the parameter increment, and `forced` proves uniqueness for a
single coefficient update. If discarded, every c is allowed, including
all three choices over F₃. `extend_match` iterates to any finite length
for E alone, preserving parameter coefficients below relative index i.
A second reading can still constrain those choices. In particular,
KJ4 gives a separate sufficient condition for a quotient prefix to
remain stable.

## Conditional cutoff classification

Let P(e,t) be a monotone success predicate for uniform clipped lengths
of the auxiliary E prefix and the stripped derivative quotient T.
On the integer box [0,324]², `coverage` assumes successes at (6,120)
and (4,123) and failures at (324,119), (5,122) and (3,324).
It proves that P holds exactly when the pair dominates at least one
of the two successful points. The five finite certificates, the
parent reduction and the acquisition cost for T are outside this proof.

## Replay

From the repository root

```sh
cd lean
lake exe cache get Mathlib.RingTheory.PowerSeries.Derivative Mathlib.Tactic.Ring Mathlib.Tactic.FieldSimp
lake build WittCarryAtlas.Binomial.TangentStep
lake env lean ../research/chapter18/formal-kj5/Audit.lean
```

The targeted build passed. All 12 declarations use at most
`propext`, `Classical.choice` and `Quot.sound`.
