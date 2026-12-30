# KJ2 · Precision of aligned derivative ratios

Base `dd308b00691a8598475dfc6796bbae44b529d5c5`.
[Lean module](../../../lean/WittCarryAtlas/Binomial/JointCut.lean) ·
[Axiom audit](Audit.lean) · [KJ1 transport](../formal-kj1/README.md)

## Common projected cut

Over a field of characteristic three, `Seen b cut` compares coefficients
at degrees b+1+i for 0 ≤ i < cut, skipping multiples of three.
The derivative baselines b are **2267, 647, 323** for H,E,A.
`derivative_window` proves equality of the corresponding derivative
coefficients, including the zeros. With supplied factorizations
by X^(b+k), `stripped` gives equality below the exclusive width cut−k.
Natural subtraction gives an empty window if k ≥ cut.

Use one parameter φ = Xz. For baselines b = c + d, write the two
derivatives as X^(b+k)u and X^(c+k)v with u = qv. Give the same
factorizations on the comparison side with u′ = q′v′ and v′ a unit.
If both substituted inputs agree with the comparison inputs in the
projected windows, `aligned` proves that q′ and z^d (q ∘ φ) agree
below degree cut−k. See `move`, `quotient` and `unstrip`. The gaps d
for e/a, h/e and h/a are 324, 1620 and 1944.

## First correction of h/a

Assume α = z(0) satisfies α² = 1, covering both orientations over F₃.
`gap_power` writes z^1944 as 1 + X^243 w by raising z⁸ to 3⁵.
Thus `gap_coeff` removes the extra factor below 243. For a supplied
constant a, `correction` proves that if q−a has finite order
n < min(cut−k,243), q′−a has that same order and its leading coefficient
is multiplied by α^n. This uses the full KJ1 scalar transport theorem.

`signed_HA` specializes to the H,A windows at cut 300 and proves
leading coefficient equality for even n. At k = 196 the last
available offset is 103. An invisible correction cannot be assigned
a finite order by this theorem. Alignment, the finite lookup table,
and sharpness of a common cut are outside this formal result.

## Replay

From the repository root

```sh
cd lean
lake exe cache get Mathlib.RingTheory.PowerSeries.Derivative Mathlib.Tactic.Ring Mathlib.Tactic.FieldSimp
lake build WittCarryAtlas.Binomial.JointCut
lake env lean ../research/chapter18/formal-kj2/Audit.lean
```

The targeted build passed. All 13 audited declarations use at most
`propext`, `Classical.choice` and `Quot.sound`.
