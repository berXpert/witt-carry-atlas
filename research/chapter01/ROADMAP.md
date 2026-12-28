# Milestone 01 · Orders and cancellation

[Earlier chapters](../continuations.md) · [Retrospective](../../RETROSPECTIVE.md#working-map) · [Lean status](../../lean/STATUS.md)

## Research handoff

Milestone 01 proves order comparison and uniqueness of the cancelling sign for polynomials. Chapter 16 proves that any two inputs with different labels must differ in at least two reading positions to tolerate one known erasure. A polynomial identity by itself does not establish that a measurement set has this property.

Read [the starting result](../../lean/STATUS.md#milestone-01-results) alongside [the comparison](../../research/chapter16/protect/README.md). This is a proposed continuation of milestone 01 at [536c036](https://github.com/berXpert/witt-carry-atlas/commit/536c036e222338e3afb6a20a9cffad9ac38b3f85). The original results retain their identifiers and evidence levels.

## Open questions

- Which leading cancellations can be recognized after one coefficient is erased?

## Replay

From the repository root with assertions enabled, use the [replay guide](../../CHECKS.md) and the [pinned Lean setup](../../lean/README.md) where applicable.

```sh
(cd lean && lake build)
```

Build the pinned Lean project. Locate the polynomial cancellation statement in Milestone 01 and the target-distance theorem under Protect16. Record which hypotheses are used in the new comparison.

## Resume here · Cycle 1

1. **Label recovery.** Which leading cancellations can be recognized after one coefficient is erased? Fix a ternary tie family and record the cancellation label and the allowed readings before enumerating. Use the signed children of 101 and 102 as controls. Report either a pair of different labels agreeing after one deletion or a distance certificate over the stated domain. Keep the polynomial criterion separate from the finite enumeration. Start from research/chapter01/ROADMAP.md on current main. Record the base SHA, replay outcome and remaining gap. Use the return format in research/continuations.md.
