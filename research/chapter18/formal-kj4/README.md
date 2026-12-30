# KJ4 · Stable tangent prefixes and cutoff coverage

Base `d37490ec2070022e292a1b300975f07e2d68fa5a`.
[Stable prefixes](../../../lean/WittCarryAtlas/Binomial/TangentPrefix.lean) ·
[Frontier](../../../lean/WittCarryAtlas/Binomial/TangentFrontier.lean) ·
[Axiom audit](Audit.lean)

## Stability under later choices

Work over a field of characteristic three. Suppose two substitutions
Xu and Xv have u−v divisible by X^i. For every power of three B
dividing d, `monomial_bound` proves that (Xu)^d − (Xv)^d is divisible
by X^(d+iB). This uses Frobenius on the difference of the powers
u^(d/B) and v^(d/B).

For an ordinary ratio X^b T, `ratio_prefix` gives equality of the
two transformed stripped ratios u^b T(Xu), v^b T(Xv) below length n
when every nonzero T coefficient at j < n has a power of three B
dividing **b+j** with j+iB ≥ n. Only these finitely many source
indices need checking. For E′/A′ take b=324 and use the
[KJ3 precision bound](../formal-kj3/README.md).

At i=1, `tangent` compares every tangent substitution to the identity.
For later steps, `compose_tail` proves that appending a substitution
Xu with u−1 divisible by X^i to an existing parameter Xv preserves
the parameter coefficients below relative index i. Thus the stable
prefix test can use the original support even after earlier changes.

## Coverage and minimality

In H,E,A order, `coverage` uses Lean's omega tactic to prove that
in the integer box [0,324]³ the points above at least one generator

    (300,0,300)  (312,312,0)  (311,311,299)  (0,311,311)

are exactly those below none of the six bounds

    (324,311,298)  (324,310,299)  (299,324,310)
    (299,310,324)  (311,324,298)  (310,324,299).

`classification` accepts a monotone predicate with the four positive
and six negative certificates as hypotheses, and proves its equivalence
to membership in the upper region throughout the box. `minimal`
proves that region has precisely the four stated minimal points.
The finite parent reductions, search runs and witness substitutions
supplying the hypotheses are external research checks.

## Replay

From the repository root

```sh
cd lean
lake exe cache get Mathlib.RingTheory.PowerSeries.Derivative Mathlib.Tactic.Ring Mathlib.Tactic.FieldSimp
lake build WittCarryAtlas.Binomial.TangentPrefix WittCarryAtlas.Binomial.TangentFrontier
lake env lean ../research/chapter18/formal-kj4/Audit.lean
```

The two targeted builds passed. All 15 audited declarations use at
most `propext`, `Classical.choice` and `Quot.sound`.
