# Milestone 03 · The signed append rule

[Earlier chapters](../continuations.md) · [Retrospective](../../RETROSPECTIVE.md#working-map) · [Lean status](../../lean/STATUS.md)

## Research handoff

The signed child rule compares the second order with twice the first. At equality, leading coefficients decide the sign. The children are actual ternary words. A proposed reduced set of observations still needs a sufficiency argument.

Read [the starting result](../../lean/STATUS.md#milestone-03-results) alongside [the comparison](../../lean/WittCarryAtlas/Ternary/Children.lean). This is a proposed continuation of milestone 03 at [536c036](https://github.com/berXpert/witt-carry-atlas/commit/536c036e222338e3afb6a20a9cffad9ac38b3f85). The original results retain their identifiers and evidence levels.

## Open questions

- Can the cancelling sign be recovered without reconstructing the response?

## Replay

From the repository root with assertions enabled, use the [replay guide](../../CHECKS.md) and the [pinned Lean setup](../../lean/README.md) where applicable.

```sh
(cd ternary/pairs && python3 query.py w=1011 w=1012 w=1021 w=1022)
```

Compare both sibling pairs with the append theorem. The query reads a precomputed graph and checks orders only. Obtain signs from the actual coefficients.

## Resume here · Cycle 1

1. **Sign prediction.** Can the cancelling sign be recovered without reconstructing the response? Write down which readings determine the delayed sign on a tie. Check the rule on 101 and 102, then fix the test family and predict before examining it. Deliver a sufficiency argument or a collision with opposite predicted signs, specifying which coefficients were available. Start from research/chapter03/ROADMAP.md on current main. Record the base SHA, replay outcome and remaining gap. Use the return format in research/continuations.md.
