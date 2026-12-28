# Cycle 25 · first moving coefficient under substitution

Base `0aec704783e6d29f52bb326d5c75494f7816f732` on
`codex/lean-18-lift25`. [Lift25.lean](../../../lean/WittCarryAtlas/Binomial/Lift25.lean)
formalizes the quadratic law from [the tie classification](../lifts24/README.md#why-the-lookup-is-exhaustive).
All series are polynomials over F₃ and endpoints below are inclusive.

## One substitution acting on all observations

Write f = εX + bX² + … with ε nonzero. Put c = b/ε, so that
f = ε(X+cX²+…). For each row the hypothesis lists **all allowed**
support positions strictly before d. Any of these entries may vanish.

| Row | d | Allowed positions before d |
|---|---:|---|
| Y | 405 | 324, 378, 396, 402, 404 |
| E | 1215 | 1134, 1188, 1206, 1212, 1214 |
| g | 729 | 486, 648, 702, 720, 726, 728 |

Theorem `early` preserves all three windows below d, including
the intervening zeros. Theorems `parent`, `discrepancy` and `response`
give the next coefficient of each row p.

    (p ∘ f)[d] = ε p[d] + c W(p)
    W(p) = ∑ (i / (d−i)) p[i]  over the allowed positions i.

The quotient in W is computed in the natural numbers before reduction
modulo three. For Y the weights in table order are +1,−1,−1,−1,−1.
For E and g they are all −1. The proof writes i = m·3^r where
d−i = 3^r and m is positive and even. Frobenius reduces the first
change to coefficient m+1 of f^m. After factoring out X from f,
differentiation at zero gives that coefficient as m c.

## What one history can do

For a tangent substitution (ε = 1), `tangent_test` characterizes
simultaneously fixing E through 1215 and changing Y at 405. The exact
conditions are W(E) = 0, W(Y) ≠ 0 and b ≠ 0. Theorem `tangent_exists`
proves the corresponding existence criterion. The substitution X+X²
works whenever the two weight tests pass.

This is the width-one E observation. For the formal example E = X^1216,
W(E) vanishes, so any supported Y with nonzero weight admits the width-one
change. But fixing E through 1217 forces b = 0 by `later`, since the
coefficient at 1217 is c. Theorem `width_three` then rules out any
change at Y[405] by a tangent substitution. For instance one may take
Y = X^324. These example polynomials satisfy the support conditions,
with no assertion that a word realizes them.

The intended application is to the sparse rows of eleven-unit ties
with a joint parameter change on a history. The sparse support is a
hypothesis. No census of actual words, existence of a substitution
preserving E at all widths, or control of parent coefficients past
405 follows from the first-slot criterion alone.

## Replay from the repository root

```sh
cd lean
lake build WittCarryAtlas.Binomial.Lift25
lake env lean ../research/chapter18/formal25/Audit.lean
```

The targeted build passed. All 18 audited declarations used only
propext, Classical.choice and Quot.sound or a subset.
