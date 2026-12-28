# Cycle 29 · attaining the six slots and forcing three readings

Base `e3e891459c6ff0aee17ff70e0726c35a382574c0` on `codex/lean-18-lift29`.
[Lift29.lean](../../../lean/WittCarryAtlas/Binomial/Lift29.lean) proves the
conditional lower bound in [Paper II §8](../synthetic2/README.md#8-how-much-does-knowing-the-child-save).
All jets use absolute degrees below 432 over the ternary field.

## One composed substitution

A tangent polynomial agrees with X below degree 2. Starting from X,
a chain composes on the right with X + c X^(h+1) for h = 1,…,k.
Each coefficient c is free and may be zero. Every chain is tangent.

For any polynomial p vanishing below degree 138, `attain_root`
constructs a chain f of length k with

    f^137 = X^137 + p  modulo X^(138+k).

At step h the coefficient of degree 137+h changes by −c. Substituting
in the existing terms of degree ≥138 changes nothing below 138+h,
by the first-change bound of Lift26. Taking c equal to the current
error cancels it. Cubing after six steps proves `attain`,

    f^411 = X^411 + p³  modulo X^432.

These cubes fill the six slots 414,417,420,423,426,429 since their
coefficients are those of p at 138 through 143. This strengthens
the linear span statement in Lift28 to realization by one chain.

## Two orbit models

Write A = X^405, P = X^414 + X^426, Q = X^423 + X^429.
For either nonzero sign s, `DisjointReadings` asks a fixed pair L of
linear forms to separate the two sets after every common tangent change

    aA + bP,   a′(A−sQ) + b′P,    a,a′ nonzero, b,b′ arbitrary.

Readings may vary within a set. A common translation cancels.
Equal first signs force detection of bP + dQ whenever d ≠ 0
(`necessary`). A tangent change with quadratic coefficient c fixes
A and Q and sends P to P + cQ. Thus even the identity and c = −1
force L to be injective, hence bijective, on the P,Q coordinates.

By `attain_plane` any bP + dQ is an attainable correction to X^411.
Choose its readings to equal L(A) − L(X^411). The resulting chain
makes the difference X^411 − A invisible. Theorem `three_readings`
therefore excludes any fixed pair separating both the mixed orbits
and this single comparison from the 1112200 model in every parameter.
A scalar instrument could be padded with a zero coordinate, so it is
excluded too. The arithmetic census, realization of the models and
sufficiency of three readings remain external.

## Replay from the repository root

```sh
cd lean
lake build WittCarryAtlas.Binomial.Lift29
lake env lean ../research/chapter18/formal29/Audit.lean
```

The targeted build passed. All 21 audited declarations use only
propext, Classical.choice and Quot.sound.
