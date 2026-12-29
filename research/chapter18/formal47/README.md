# Cycle 47 · Signed loops with identical low actions

Base `02c0e2987b8cc39ab805d637f542d2e7919d08d1`.
See [Paper II §48](../synthetic2/README.md#48-a-lower-bound-even-with-every-probe)
and [Loop47.lean](../../../lean/WittCarryAtlas/Binomial/Loop47.lean).

## Scope

* `Runs` records a path by concatenating individual `Reverse42.Edge`
  proofs. Each leaf checks its normalized first label, destination
  constant and action. `signed` validates the paths
  `(21)^n 1121` and `1121 (12)^n` for every natural n. Both
  start at the actual midpoint (−1,1) and constant 1 with either
  nonzero offset sign. Both finish at (1,1) and constant −1 with
  the sign flipped n+1 times. `label_lengths` and `distinct` give
  the loop lengths and the label distinction for positive n.
* `slots_pair` identifies the polynomial action at any width with
  `Reverse45.advance`. The constant coefficient is slot **one**.
  `slots_surjective` supplies a polynomial representative of every
  finite input. The bridge includes each of its affine translations.
* `pulse p c` adds c times the column (−p−X,1) times the row
  (1,p) applied to the input. `loop_eq` gives c = X.
  `pulse_comp` and `pulse_cube` give the update c ↦ X²c³ under
  cubing. For n = 3^r including 1, `power` gives c = X^(2n−1).
  Consequently `fixed` and `collision` give equality through every
  width m < 2n, including 2n−1 at length 2n+4.
* `access` restricts equality to any supplied family of common
  probes. It makes no assumption that an arithmetic prefix can
  realize them. These are normalized actions with unrestricted
  signed entrance. Realization, the ratio decoder, the first
  difference at slot 2n and the global width bounds are outside
  this module.

## Replay from the repository root

```sh
cd lean
lake build WittCarryAtlas.Binomial.Loop47
lake env lean ../research/chapter18/formal47/Audit.lean
```

The [audit](Audit.lean) checks dependencies of all listed declarations.
The build passed and all 27 entries use at most `propext`, `Classical.choice` and `Quot.sound`.
