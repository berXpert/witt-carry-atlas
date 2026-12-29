# D11 · The truncated stabilizer group

Base `2df05d3f62a8d3ff262150fc21216918a0a78989` on
`codex/lean-18-dual11`. [Group11.lean](Group11.lean) supplies
composition on the [D10 stabilizer](../formal10/README.md) and
proves the ordered normal form used in [D4](../orbit4/README.md#1-fixing-the-first-jet).
All upper cuts are exclusive.

## Composition and inverses

Keep D10's n positive slots in a principal unit U. The parameter
$f=XU$ therefore has cut n+2. An element of Stab(I,e,n) fixes
the class of $X^I$ modulo cubes below I+e, with e ≤ n+1.

For a,b in this set, take the first n positive coefficients of
$U_a U_b(f_a)$. The resulting parameter satisfies
$$
f_{ab}=f_b(f_a)\pmod{X^{n+2}}.
$$
This order agrees with the multiplication of substitution operators
in [D7](../formal7/README.md). For closure, D7 descent carries b's
agreement through a. The discarded unit error starts at n+1.
Taking Ith powers preserves that bound and restoring the factor
$X^I$ raises it to I+n+1, enough even if I+e exceeds n+2.

Theorems `assoc` and `cancel` use composition modulo the cut.
Left cancellation follows by induction on degree because substitution
by a tangent parameter preserves the coefficient at the first
possible difference. Finiteness makes each left translation onto.
Selecting preimages of the identity gives right inverses, so the
right group axioms supply a group. The instance is scoped to
`Group11` and uses `Fact (e ≤ n+1)`. Inverse selection is
noncomputable.

## Ordered normal form

Assume I is prime to three. D10 gives a free slot at each d with
$1\le d\le n$ and either $d\ge e$ or $3\mid I+d$. The corresponding
generator first changes f at degree d+1, with coefficient $1/I$.
Theorem `lead` identifies this with the first nonzero coordinate of
D7's filtration. The enumeration `slots` sorts the free slots by
increasing degree. Theorem `normal` applies [D6](../formal6/README.md)
to the actual group and its D10 count. Every stabilizing jet has a
unique ordered product expression with one trit exponent per free
slot. No independent group size or generator assumption remains.

The D7 parameter structure here has the parameter's own cut n+2.
This does not verify the separate higher absolute matrix windows,
the complete orbit elimination or a word census.

## Replay

With Lean 4.30.0 and the pinned Mathlib, from the repository root run

```sh
(cd lean && lake exe cache get Mathlib.Data.Fintype.Prod Mathlib.Data.Fintype.Pi Mathlib.Algebra.BigOperators.Fin Mathlib.Algebra.Field.ZMod Mathlib.Algebra.Polynomial.Expand Mathlib.Algebra.Polynomial.Div Mathlib.Tactic.Ring Mathlib.Tactic.NormNum Mathlib.Algebra.Group.MinimalAxioms Mathlib.Data.Finset.Sort)
bash research/chapter18/duality/formal11/replay.sh
```

The script also accepts an absolute path to a compatible populated
`lean/.lake`. It builds the D6 through D11 modules in a temporary
directory.

All 54 inherited and ten D11 audits passed using only subsets of
`propext`, `Classical.choice` and `Quot.sound`. The module replay
resumed from Matrix7 after the source cache was removed, using
a copy of the same built dependencies. Group11 also passed with
warnings treated as errors.
