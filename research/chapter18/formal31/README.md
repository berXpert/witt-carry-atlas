# Cycle 31 · joint cubic and polar obstruction

Base `9bbacc3f80a0f0da3b9930f557f477ace2288886` on `codex/lean-18-lift31`.
[Lift31.lean](../../../lean/WittCarryAtlas/Binomial/Lift31.lean) proves
the conditional joint measurement statements of [Paper II §11](../synthetic2/README.md#11-selecting-a-formula-or-reading-the-child-directly).
Parent jets retain absolute degrees below 432.

## One formula on both signs

Let Hᵢ = E[3i], with the cube positions retained. Put x,z,p,q equal
to parent coefficients at 405,407,414,423. The formula is

    (x−z)(H₄₂₃ − H₄₀₉ − H₄₁₁ − sq − zp + H₄₀₇ H₄₁₄).

Theorem `orbit` proves the labels 0 and 1 for both nonzero signs s
on the translated sets

    W + uA + b(P+cQ),    W + u(A−sQ) + b(P+cQ),

with u nonzero and b arbitrary. As in Lift29, A = X⁴⁰⁵,
P = X⁴¹⁴ + X⁴²⁶, Q = X⁴²³ + X⁴²⁹. The linear sign is absorbed
into u. Theorem `center` cancels the two shifts in the origin.
Theorem `label` reduces the product to u² times the requested label.

Applying the theorem requires the following identities after
substitution, with c,k,g₃,g₅ the coefficients of f/X at 1,2,3,5
in the tangent parameter.

    H₄₀₇ = −c,   H₄₀₉ = −g₃,   H₄₁₁ = g₃ + ck − c − g₅
    W[405] = W[407] = −sc
    W[414] = s(H₄₁₄ + k),   W[423] = s(H₄₂₃ + g₅ + c)

The realization of these orbits and the seven identities for
actual parent and child jets are external. The function reads E
at 1221,1227,1233,1242,1269. Its displayed expression has total
degree at most three including s.

## Why two shears rule out a quadratic

Theorem `polar_obstruction` considers two parent functions with
the same bilinear second difference B. The origins and assigned
values can differ. On each orbit, varying b at opposite signs of
u gives B(A,P+cQ) = B(A−sQ,P+cQ) = 0. Two distinct shears force
B(A,Q) = B(A−sQ,Q) = 0. Symmetry then equates the two diagonal
values at A and A−sQ. For either direction v, constancy at ±v
makes B(v,v) the value at the origin minus the assigned label.
Consequently the two labels coincide on each fiber.

Theorem `quadratic_obstruction` covers the form M(y,y)+L(y)+a
with a shared bilinear M and independently chosen L,a. Fixing the
child in a joint quadratic has this form by grouping the terms
quadratic in the parent. The Lean theorem starts from this form.
No polynomial syntax conversion, arithmetic availability of two
shears or minimal number of measured coefficients is certified.

## Replay from the repository root

```sh
cd lean
lake build WittCarryAtlas.Binomial.Lift31
lake env lean ../research/chapter18/formal31/Audit.lean
```

The targeted build passed. All 13 audited declarations use only
propext, Classical.choice and Quot.sound.
