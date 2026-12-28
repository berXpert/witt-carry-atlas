# Cycle 30 · one value per mixed orbit

Base `e4728979bf40f90815ada9cd5251f99e771cf546` on `codex/lean-18-lift30`.
[Lift30.lean](../../../lean/WittCarryAtlas/Binomial/Lift30.lean) verifies the
orbit arguments in [Paper II §9](../synthetic2/README.md#9-measuring-an-orbit-by-one-value).
The parent space is the ternary polynomial quotient modulo X⁴³².

## Three translates

`Labels` asks for values l and r on the respective sets

    W + uA + bR,    W + u(A − sS) + bR,

for all nonzero ternary u and all ternary b. The function can take
values in any type. Theorem `collapse` lets the labels depend on q
but uses the same function at all three origins W + qS. Take b = 0.
The second set at q intersects the first sets at q−s and q+s, so

    l(q−s) = r(q) = l(q+s).

Applying the same equality at q+s gives l(q) = r(q) since 2s = −s.
Thus `obstruction` excludes separation by any common reader.
For a child-dependent function this applies when all three translates
share the visible child. The proof needs no assumption on independence
of the directions and no structure on the output.

## Centered square

Write A = X⁴⁰⁵, P = X⁴¹⁴ + X⁴²⁶, Q = X⁴²³ + X⁴²⁹. After a sign ε
and tangent change with quadratic coefficient c, use directions
εA, R = P + cQ and S = εQ. Given c and the center d, evaluate

    T(Y) = Y[423] − c Y[414],    square(Y) = (T(Y) − d)².

When d = T(W) and s, ε are nonzero, `centered` proves the two
values are 0 and 1. Indeed T kills A and R and takes Q to 1.
`substituted` derives these directions from the tangent substitution
law in Lift29. The switched sign is supplied explicitly.
Theorem `affine` rules out an affine scalar reader even with a fixed
origin by comparing opposite u on each set. Theorem `short` rules out
any function of degrees 0 through 422 inclusive since Q vanishes
on this prefix.

The arithmetic realization of the translated sets and the precision
of child data needed to obtain c and d or to distinguish translations
remain external. In particular the E endpoint 1269 is not certified
by these theorems.

## Replay from the repository root

```sh
cd lean
lake build WittCarryAtlas.Binomial.Lift30
lake env lean ../research/chapter18/formal30/Audit.lean
```

The targeted build passed. All 12 audited declarations use only
propext, Classical.choice and Quot.sound.
