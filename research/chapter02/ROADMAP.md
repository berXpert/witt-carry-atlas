# Milestone 02 · Locality and precision

[Earlier chapters](../continuations.md) · [Retrospective](../../RETROSPECTIVE.md#working-map) · [Lean status](../../lean/STATUS.md)

## Research handoff

Witt locality and word encoding are formalized. Knowing which input coordinates contribute does not give a sharp polynomial truncation bound. The later adaptive experiments provide a comparison with a different observation model.

Read [the starting result](../../lean/STATUS.md#milestone-02-results) alongside [the comparison](../../research/chapter16/forecast/README.md). This is a proposed continuation of milestone 02 at [536c036](https://github.com/berXpert/witt-carry-atlas/commit/536c036e222338e3afb6a20a9cffad9ac38b3f85). The original results retain their identifiers and evidence levels.

## Open questions

- How much input precision is necessary to determine one chosen output coefficient?

## Replay

From the repository root with assertions enabled, use the [replay guide](../../CHECKS.md) and the [pinned Lean setup](../../lean/README.md) where applicable.

```sh
python3 check.py
```

Use the ten small ghost-equation examples as controls. Run a separate truncation comparison for the chosen coefficient. The quick check does not certify minimal precision.

## Resume here · Cycle 1

1. **Precision budget.** How much input precision is necessary to determine one chosen output coefficient? Choose a fixed word length and one output coefficient. State whether each bound is inclusive. Compare full and truncated evaluations on the same inputs and exhibit the first disagreement at the preceding cutoff. Return the input budget, output budget and a witness or proof of sufficiency. Start from research/chapter02/ROADMAP.md on current main. Record the base SHA, replay outcome and remaining gap. Use the return format in research/continuations.md.
