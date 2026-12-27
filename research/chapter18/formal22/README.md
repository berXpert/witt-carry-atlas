# Cycle 22 · fixed-width transport of formal lifting equations

Base `0b6a70dd3d413c640a8b8f6a603c58cadba793c4` on
`codex/lean-18-lift22`. [Lift22.lean](../../../lean/WittCarryAtlas/Binomial/Lift22.lean)
checks the differential square and relative transport from
[Paper I §4](../synthetic/README.md#4-transport-of-the-precision-sequence)
at M = 243 and 729. Coefficients are in F₃, all cutoffs exclusive.
Fix 729 ≤ m ≤ 759, so r = m−729 runs from 0 through 30. Let g and f
have order 486 and 1458 respectively, let s,t be nonzero signs,
and let x be the pair multiplier, possibly zero.

## The differential square

| Entry | Source degrees | Target degrees | Linear map |
|---|---|---|---|
| a | [405,415) | [1215,1225) | (xs/t) X^810 a |
| h | [m,759) | [1458+m,2217) | x d h |
| P | [1215,1245) | [3645,3675) | x X^2430 P |

Here d has order at least 1458 and satisfies f d = X^2430 g below
2946. The proof constructs d by truncated division (`ratio_exists`).
It is unique below 1488, precisely 30 slots after the initial shift.
This is enough since h has order at least 729. Theorems `intervals`,
`representatives` and `ratio_independent` check the orders, input
precision and independence of the choice of d. The h coefficient at m
moves to 1458+m with multiplier x g[486]/f[1458] by `slot_map`.
Theorem `connecting` verifies that transporting the source connecting
class gives the target boundary class with that same multiplier.

Theorem `square` proves that applying the P map to s a³ + g h agrees
below 3675 with t (mapA a)³ + f (mapH h). Cubing commutes exactly.
For the other summand the error order is at least 2946 + 729 = 3675.
Thus `mapped_solution` takes a solution to one with the transported
right side.

## Relative classes and forgetting

The map `push` restricts [Cohom20.move](../formal20/README.md) to

    ker(H(1215+r) → H(1215)) → ker(H(3645+r) → H(3645)).

It is bijective for x ≠ 0 and zero for x = 0. The proof of surjectivity
uses the full shift image, then reflects vanishing at the lower cut.
Theorem `natural` gives compatibility with forgetting. Composing with
[Relative21.comparison](../formal21/README.md) gives `induced` on the
actual source cokernel. Theorems `induced_rep` and `forget` prove its
formula on representatives and all 30 forgetting squares.

At the target, `target_iff` characterizes the image of the differential
by vanishing of the class in H(3645+r). By `target_representative` a relative class has an admissible
representative by subtracting a cube matching it below 3645. For a source
P vanishing below 1215, `solvability` says its transported right side
admits a formal solution exactly when x = 0 or P had a formal solution.

These maps apply to linearized equations with the specified right side.
They neither choose an affine correction for an independently observed
target nor claim that transported parents occur among words. The results
require no word-domain assumption or parameter change.

## Replay from the repository root

```sh
cd lean
lake build WittCarryAtlas.Binomial.Lift22
lake env lean ../research/chapter18/formal22/Audit.lean
```

The targeted build passed. All 28 public definitions and theorems in the
audit used only propext, Classical.choice and Quot.sound.
