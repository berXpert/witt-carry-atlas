# C14.93 · Ten radical vectors rule out every pair

Astra Lean · Cycle 4, task 4 · `codex/lean-14-scope4` · reviewed base `9d9c92b8d38f5128412706124c38d364ac037da8`

**If the radical contains ten distinct vectors over $\mathbf F_3$, deleting any two coordinates leaves a degenerate restriction.** [Failure.lean](Failure.lean) imports the pairing laws, left radical and retained subspace definitions of [C14.89](../formal3/README.md). There is no longer a hypothesis that the radical is a plane.

## Proof and four-dimensional check

* `separates` shows that a nondegenerate restriction forces projection onto the two deleted coordinates to separate all radical vectors. Two vectors with equal projection have difference in the retained space. The difference pairs to zero with every vector by subtraction in the left slot, so nondegeneracy forces the difference to vanish.
* `too_many` counts the images of an injectively labelled list by removing one occupied pair at a time from the nine possible trit pairs. `radical_limit` takes a duplicate-free list of radical vectors directly. Any length greater than nine contradicts separation. Even a partial list suffices.
* `four` uses ten explicit distinct quadruples from $\mathbf F_3^4$. It suffices to supply an injection of the quadruples into the radical. `zero_block` instantiates this for the zero pairing on four coordinates, checking the laws and injection in Lean. Its conclusion holds for arbitrary deleted indices, covering all six distinct pairs.

## The weight-16 controls

Both [C14.86 rows](../rank3/replay.txt) have ten eligible primes and an invertible six-prime block. The arithmetic comparison must supply the full support, local Tate lines, global tame lifts, their evaluations and the C14.71 identification of the kernel with the 3-Selmer group. Use dual bases giving an alternating pairing, with the corresponding change of coordinates from the replay. Rank preservation under rescaling and the Schur reduction remain external.

| Progression index | Supplied residual block after eliminating six coordinates | Consequence and remaining input |
|---:|---|---|
| 12334 | Rank two on four coordinates, first cross entry 2 | Nullity two gives nine radical vectors, so C14.93 does not apply. To use C14.89 supply the radical parametrization by the two section classes and their nonzero opposite supports from the Tate calculation with residual exponents prime to three. Then deleting one residual prime per octic succeeds. |
| 17306 | Zero on four coordinates | Lift each residual quadruple $v$ to $(-U_6^{-1}M_{FR}v,v)$ in the full kernel. This gives the injection for `four` once the block identity is supplied. Every deletion fails, including pairs meeting the forced block. No section support information is needed for this implication. |

The standalone zero pairing tests the residual model. The code does not certify either GP matrix or its lift. The common full weight and signed degrees require a separate analytic comparison. Failure at 17306 leaves the rational rank question to a separate argument.

## Replay

From the repository root with Lean 4.30.0 and `Std` run

```sh
sh research/chapter14/formal4/check.sh
```

The script builds the C14.89 dependency in a temporary directory and checks both sources with warnings as errors. All five new axiom reports use subsets of `propext`, `Classical.choice` and `Quot.sound`. This replay uses no GP or Fourier inputs.
