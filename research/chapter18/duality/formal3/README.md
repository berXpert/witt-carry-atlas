# D3 · Polar readings on the polynomial quotient

Base `25564c69e6aa8b944d64029ba515f2f858da51b7` on
`codex/lean-18-dual3`. [Dual3.lean](Dual3.lean) imports both
[Cohom20](../../../../lean/WittCarryAtlas/Binomial/Cohom20.lean)
and the [standalone D2 pairing](../formal2/Dual2.lean). All
precisions are exclusive.

## From a polynomial to a reading

The coefficients of a ternary polynomial below n give a D2 jet.
Conversely `poly` sums the corresponding monomials. The two operations
recover every jet exactly (`sectionJet`) and every polynomial modulo
the actual Cohom20 denominator (`projectJet`). The induced projection
from jets is additive and has kernel exactly the D2 cubing image
(`projectAdd`, `projectKer`), including when n is zero.

Theorem `representation` assigns each linear reading of H(n) a unique
D2 polar vector b killed by Cartier. Its value on the class of p is
the pairing of b with the jet of p. Conversely `descent` proves that
a vector gives equal readings on all equivalent polynomials precisely
when Cartier kills it. This uses D2's finite additive representation
and annihilator theorems. No Laurent series are needed in Lean.

## One more coefficient

At precision n+1 suppose three does not divide n. Normalize the new
reading by sending the class of Xⁿ to 1. For a tail beginning at d,
`Character` asks a linear functional on H(n+1) to obey the character
law **on the retained generators of that tail**. For every d ≤ j ≤ n
prime to three, every nonzero a and every polynomial f, substitution
by X(a+Xf) must multiply the reading of Xʲ by aⁿ. There is no condition
on earlier generators. For the tail interpretation take d ≤ n.

Theorem `extension` proves that such a normalized functional exists
exactly when every degree in [d,n) is divisible by three. Necessity
already follows from tangent substitutions (`obstruction`). Indeed
the shear X(1+Xⁿ⁻ʲ) adds jXⁿ to Xʲ modulo the precision, so an earlier
retained j contradicts normalization. Conversely only the top
generator remains, and its coefficient has the required character.
The linear functional `top` is constructed directly by quotient lift.

This formalizes the first Frobenius quotient case of the
[D2 extension criterion](../graph2/README.md#2-characters-and-extension)
in generator form. The file does not construct a parameter group action,
identify the span with a bundled tail submodule, or treat the full graph,
higher Frobenius quotients, twists or arithmetic realizability.

## Replay

From the repository root with Lean 4.30.0 and the pinned Mathlib run

```sh
(cd lean && lake build WittCarryAtlas.Binomial.Cohom20)
bash research/chapter18/duality/formal3/replay.sh
```

The script also accepts the absolute path of an already built
`lean/.lake` for the same sources. It copies D2 and D3 into a fresh
temporary directory and reads the compiled dependencies in place.

Replay passed with the full Cohom20 build. All eight D2 and eight D3
axiom audits reported only `propext`, `Classical.choice` and `Quot.sound`.
