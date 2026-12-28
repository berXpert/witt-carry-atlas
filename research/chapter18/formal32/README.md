# Cycle 32 · the joint cubic on substituted canonical jets

Base `c2027239c567e188e245f9e985e1a7eea5f11015` on
`codex/lean-18-lift32`. [Lift32.lean](../../../lean/WittCarryAtlas/Binomial/Lift32.lean)
discharges all seven substitution identities in
[Lift31](../formal31/README.md) for the mixed model in
[Paper II §11](../synthetic2/README.md#11-selecting-a-formula-or-reading-the-child-directly).

## Inputs and theorem

Let s be either ternary unit and f any ternary polynomial agreeing
with X below degree 2. Substitute it into the two canonical polynomials

    E(f) = f^1134 − f^1206 − f^1218 + f^1224
    W(f) = s(f^324 − f^402 − f^406 − f^408 − f^422 − f^424 − f^426).

Theorem `orbit` applies the joint cubic to the two sets

    W(f) + u A(f) + b P(f)
    W(f) + u (A(f) − s Q(f)) + b P(f),

where A(f) = f^405, P(f) = f^414 + f^426, Q(f) = f^423 + f^429,
u is nonzero and b arbitrary. It proves the labels 0 and 1.
All parent jets are taken modulo X^432. The reading uses the
parent through 423 and Hᵢ = E(f)[3i] through i = 423, so the last
child degree read is 1269.

## Coefficients

Write f = XG with G₀ = 1. By `compressed`, H is the coefficient
sequence of f^378 − f^402 − f^406 + f^408. Theorem `child_slots`
gives

    H₄₀₇ = −G₁
    H₄₀₉ = −G₃
    H₄₁₁ = G₃ + G₁G₂ − G₁ − G₅.

The nontrivial contribution from f^402 at 411 uses the coefficient
of degree 3 in G^134 = G² (G^44)³. The factor G^405 agrees with
1 below 81. This reduces the other two nearby powers to G and G³.
Theorem `parent_slots` gives the unsigned origin coefficients at
405,407,414,423 as −G₁, −G₁, H₄₁₄ + G₂ and H₄₂₃ + G₅ + G₁.
Theorem `orbit_unit` supplies these identities to Lift31. The final
theorem uses the tangent direction laws of Lift29.

The canonical inputs are explicit polynomial models. Identifying
them and these orbits with actual arithmetic histories is external.
The theorem makes no minimality claim on measured coefficients.

## Replay from the repository root

```sh
cd lean
lake build WittCarryAtlas.Binomial.Lift32
lake env lean ../research/chapter18/formal32/Audit.lean
```

The targeted build passed. All nine audited declarations use only
propext, Classical.choice and Quot.sound.
