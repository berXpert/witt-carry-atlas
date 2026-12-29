# D10 · Counting the initial tangent stabilizer

Base `e18d176a9795d5b173f2e6bf485c0738c338355a` on
`codex/lean-18-dual10`. [Stabilizer10.lean](Stabilizer10.lean)
checks the initial count and first changed degrees in
[D4](../orbit4/README.md#1-fixing-the-first-jet).
It uses [D9 rigidity](../formal9/README.md) with V = 1.

## Cuts and coordinates

Fix a monomial $X^I$ with I prime to three. A parameter is $XU$
with U of constant one. Retain U at exclusive precision n+1,
so a jet stores n free trits in degrees d = 1 through n. The
array index is d−1. Allow any e ≤ n+1 and observe the monomial
below I+e modulo cubes. This includes zero precision for the
stripped observation. If the parameter is retained more precisely
than the first observation, its extra slots matter to subsequent
readings.

The predicate `Fix` compares the actual polynomial coefficients of
$(XU)^I$ and $X^I$ outside degrees divisible by three. The theorem
`criterion` identifies the unconstrained positive slots of $U^I$ as
$$
S=\{1\le d\le n: e\le d\text{ or }3\mid I+d\}.
$$
By `reflect`, agreement of two Ith powers through any precision
forces agreement of their principal units there. This proves the
power map is injective, hence bijective on the finite set of jets.
Zero-fill outside S and apply the inverse bijection to construct
the parameter from its free trits. Theorems `coordinates` and
`count` give an equivalence of the stabilizing jets with functions
$S\to\mathbf F_3$ and exact cardinality $3^{|S|}$.

The construction is by finite bijectivity. It need not enumerate
substitutions to prove existence. The Lean inverse is noncomputable.
The stabilizer is represented as a subtype of tangent jets. The
proof does not bundle composition or inverses as a group, verify
the numerical orbit code, or certify any word classification.

## First changed degrees

For each d in S, `generator` uses the single free trit 1 at d
and zeros elsewhere. Theorem `generatorPower` gives
$U^I=1+X^d$ below n+1. Theorem `firstChange` proves
$X^d\mid U-1$ and $I U_d=1$ in the field. Thus the generator
first changes the actual parameter at absolute degree d+1.
This supplies the count and distinct leading coordinates in D6.
Applying [D6 normal forms](../formal6/README.md) still requires
a group with the compatible action and multiplication law.

## Replay

From the repository root with Lean 4.30.0 and pinned Mathlib run

```sh
(cd lean && lake exe cache get Mathlib.Data.Fintype.Pi Mathlib.Algebra.Field.ZMod Mathlib.Algebra.Polynomial.Expand Mathlib.Algebra.Polynomial.Div Mathlib.Tactic.Ring Mathlib.Tactic.NormNum)
bash research/chapter18/duality/formal10/replay.sh
```

The script accepts an optional absolute path to a matching populated
`lean/.lake`. It builds D8, D9 and D10 in a fresh temporary directory.
The nine new audits and the 22 inherited audits each reported only
`propext`, `Classical.choice` and `Quot.sound`.
