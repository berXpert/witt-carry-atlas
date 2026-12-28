# Milestone 11 · Frobenius and local geometry

[Earlier chapters](../continuations.md) · [Retrospective](../../RETROSPECTIVE.md#working-map) · [Lean status](../../lean/STATUS.md)

## Research handoff

The review checks the degree-54 seed and the endpoint for the specified all-ones family ending in 2. This is a reviewed paper argument. The odd-prime Lean reflection theorem is a separate result. Distinguish B minus A cubed from C minus A cubed and retain the center t = 1.

Read [the starting result](../../research/frobenius/astra-review.md) alongside [the comparison](../../lean/WittCarryAtlas/Geometry/Reflection.lean). This is a proposed continuation of milestone 11 at [536c036](https://github.com/berXpert/witt-carry-atlas/commit/536c036e222338e3afb6a20a9cffad9ac38b3f85). The original results retain their identifiers and evidence levels.

## Open questions

- Which hypotheses are still needed to formalize the one-step tripling endpoint?

## Replay

From the repository root with assertions enabled, use the [replay guide](../../CHECKS.md) and the [pinned Lean setup](../../lean/README.md) where applicable.

```sh
(cd lean && lake build WittCarryAtlas.Geometry.Reflection)
```

Use the pinned Lean project. This verifies the reflection input only. For the one-step comparison see the independent review of the degree-54 seed and the k = 11 forecast, including the zero positions.

## Resume here · Cycle 1

1. **Endpoint formalization.** Which hypotheses are still needed to formalize the one-step tripling endpoint? Translate the reviewed one-step endpoint into a lemma statement with its change of variable, valuation and precision assumptions. Identify existing declarations and the first missing input. Return a dependency list and a checkable test case. Keep the two-step comparison outside this claim. Start from research/chapter11/ROADMAP.md on current main. Record the base SHA, replay outcome and remaining gap. Use the return format in research/continuations.md.
