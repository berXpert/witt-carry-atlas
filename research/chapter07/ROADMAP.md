# Milestone 07 · First exceptional zero

[Earlier chapters](../continuations.md) · [Retrospective](../../RETROSPECTIVE.md#working-map) · [Lean status](../../lean/STATUS.md)

## Research handoff

The safe-prefix theorem proves divisibility by six for e < 2d on safe words. The first exceptional zero is the outstanding obstruction. The finite check through length twelve attained 125/96. Neither that maximum nor the stronger proposed 4/3 boundary is a universal proof.

Read [the starting result](../../lean/STATUS.md#milestone-07-results) alongside [the comparison](../../OPEN-QUESTIONS.md#can-a-zero-raise-the-order-by-half-or-more). This is a proposed continuation of milestone 07 at [536c036](https://github.com/berXpert/witt-carry-atlas/commit/536c036e222338e3afb6a20a9cffad9ac38b3f85). The original results retain their identifiers and evidence levels.

## Open questions

- For a unit-ending tie of depth h, must the order after zero be strictly below 3h/2?

## Replay

From the repository root with assertions enabled, use the [replay guide](../../CHECKS.md) and the [pinned Lean setup](../../lean/README.md) where applicable.

```sh
(cd ternary/divisibility && python3 blocks.py)
```

Use SymPy. Compare the symbolic block checks with the hypotheses of the first-exception theorem. The symbolic check alone does not rule out a reachable exception.

## Resume here · Cycle 1

1. **First exception.** For a unit-ending tie of depth h, must the order after zero be strictly below 3h/2? Derive constraints at the first possible exceptional zero and compare them with the recorded 125/96 case. Preserve all preceding prefixes. Return an all-length inequality under explicit hypotheses or the first unresolved state with its full history. Treat 4/3 and 3/2 as distinct targets. Start from research/chapter07/ROADMAP.md on current main. Record the base SHA, replay outcome and remaining gap. Use the return format in research/continuations.md.
