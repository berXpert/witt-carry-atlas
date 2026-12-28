# Milestone 08 · Scale and divisibility

[Earlier chapters](../continuations.md) · [Retrospective](../../RETROSPECTIVE.md#working-map) · [Lean status](../../lean/STATUS.md)

## Research handoff

Milestone 08.1 proves the cutoff 72. The proposed extension to 756 requires its own coverage certificate. A complete word census at bounded length cannot replace that argument. The independent minimum-scale control for 8/7 is nine.

Read [the starting result](../../lean/STATUS.md#milestone-081-results) alongside [the comparison](../../OPEN-QUESTIONS.md#must-every-second-order-below-the-square-threshold-be-divisible-by-six). This is a proposed continuation of milestone 08 at [536c036](https://github.com/berXpert/witt-carry-atlas/commit/536c036e222338e3afb6a20a9cffad9ac38b3f85). The original results retain their identifiers and evidence levels.

## Open questions

- Can the arbitrary-length divisibility certificate be extended beyond e = 72 toward 756?

## Replay

From the repository root with assertions enabled, use the [replay guide](../../CHECKS.md) and the [pinned Lean setup](../../lean/README.md) where applicable.

```sh
(cd ternary/pairs && python3 query.py 7,8 63,72 w=10220011)
```

Confirm the small pair exclusion and the word at (63,72). The independent Lean proof covers arbitrary lengths. Inspect the coverage declarations in Milestone 08.1 before proposing a larger bound.

## Resume here · Cycle 1

1. **Certificate coverage.** Can the arbitrary-length divisibility certificate be extended beyond e = 72 toward 756? Recover the certificate contract and the current cutoff. Identify the first state absent at the next proposed cutoff. Deliver one independently checkable increment with coverage and boundary cases, or a precise missing input. Preserve the 8/7 minimum-scale control. Do not claim 756 from a bounded word search. Start from research/chapter08/ROADMAP.md on current main. Record the base SHA, replay outcome and remaining gap. Use the return format in research/continuations.md.
