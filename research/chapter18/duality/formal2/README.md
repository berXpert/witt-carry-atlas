# D2 · Finite polar coordinates in Lean

Base `e6419552126ddee2522d81a361bdd2993674d310`, branch
`codex/lean-18-dual2`. [D1, §1](../README.md#1-representing-readings)
identifies the coefficient pairing with residue. [Dual2.lean](Dual2.lean)
works directly in those coordinates with only Lean's standard library.

For exclusive precision n the two copies of `Fin n → Fin 3` index
monomials and polar readings respectively. The pairing sums products
modulo three. At every n, including zero, `eval` tests a monomial,
`rep` represents every additive reading by its basis values, and
`unique` proves uniqueness. The proof splits the first coefficient
off the vector and uses repeated addition for scalar 2.

For q = ⌈n/3⌉, `cube` inserts q coefficients at multiples of three
and `cartier` reads them back. Theorems `adjoint` and `annihilator`
give the transpose and its kernel condition. Thus readings killing
cubes correspond exactly to vectors supported away from multiples of
three. Theorem `graph` tests the signed pairing
$⟨v,a⟩-⟨Fv,b⟩$ for all v and gives $a=Cb$.
Theorem `forgetAdjoint` identifies zero extension as transpose of
truncation. Theorem `moveAdjoint` handles any scalar s and shift d
from n to n+d, returning $s b_{i+d}$ at i. For Paper I take
$d=10M$ and the pair multiplier for s. Since three divides d,
the formula preserves vanishing on cube positions.

The development verifies finite coordinate identities. The identification
with Laurent residues, compatibility with parameter changes, descent to
the existing Mathlib quotient and arithmetic realization of the shift
are outside this file. No new word census or conjectural assumption enters.

## Replay and audit

From the repository root run

```sh
lean +v4.30.0 research/chapter18/duality/formal2/Dual2.lean
```

Passed with Lean 4.30.0. Each of the eight concluding `#print axioms`
checks reported only `propext`, `Classical.choice` and `Quot.sound`.
