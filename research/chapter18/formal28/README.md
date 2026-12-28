# Cycle 28 · uniform scalar separation

Base `86edb940fb5e74229dd3ed779cfa0a913e4c0494` on `codex/lean-18-lift28`.
[Lift28.lean](../../../lean/WittCarryAtlas/Binomial/Lift28.lean) addresses
the lower bound in [Paper II §6](../synthetic2/README.md#6-one-reading-in-a-chosen-parameter-two-uniformly).
The ambient space is the ternary polynomial quotient modulo X⁴³²,
keeping absolute degrees 0 through 431.

## Six pivots

For h = 1,…,6 put f = X + X^(h+1). By `pivot`, the first term of
f¹³⁷ − X¹³⁷ is −X^(137+h). Cubing gives f⁴¹¹ − X⁴¹¹. Thus every row
lies on the grid 414,417,420,423,426,429 in the quotient.

Theorem `triangular` proves that any linear subspace containing the
six rows contains every cube of a polynomial vanishing below 138.
Elimination takes place before cubing. Add a multiple of the pivot
to remove the current coefficient, stopping at 144 because the cube
then vanishes below 432. Theorem `six_slots` gives all six grid
monomials by taking monomial cube roots.

## Conditional lower bound

Use a fixed ternary linear form L. Translate each fiber by its base
point, which subtracts a common scalar from its readings. In the
first fiber assume the translated points include

    0, X⁴⁰⁵ + X⁴¹¹, −X⁴⁰⁵ + X⁴¹¹.

After substitution by f, `Triple` requires pairwise distinct readings
on the three labels. Theorem `kills` then gives L(f⁴¹¹) = 0 by ternary
arithmetic, without normalizing L. If this holds at the identity
and the six steps, the kernel contains all six rows. Hence
`collision` gives L(v) = 0 for v = X⁴¹⁴ − X⁴²⁶ + X⁴²⁹. This prevents
separation of 0 and v in the second fiber even at the identity.
Theorem `obstruction` rules out a linear form working for all tangent
polynomial substitutions, which have order one and linear term one.

The census, realization of both configurations, and the two-reading
upper bound remain external. The result allows the values of readings
to vary with the parameter. It concerns injectivity within a commonly
transformed fiber.

## Replay from the repository root

```sh
cd lean
lake build WittCarryAtlas.Binomial.Lift28
lake env lean ../research/chapter18/formal28/Audit.lean
```

The targeted build passed. All 11 declarations audited use only
propext, Classical.choice and Quot.sound.
