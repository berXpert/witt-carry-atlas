# Milestone 04 · Ternary carry rules

[Earlier chapters](../continuations.md) · [Retrospective](../../RETROSPECTIVE.md#working-map) · [Lean status](../../lean/STATUS.md)

## Research handoff

The finite census links 26,248 descents through length 13 to earlier stems. The forward rule uses precision hypotheses and the converse is partial. For a descending pair with d > e, the proved criterion for the combined next-order and sign prediction is ord(C) > d + 2e. The census of orders alone does not check the sign.

Read [the starting result](../../exploration/descending.md) alongside [the comparison](../../research/chapter16/converse/README.md). This is a proposed continuation of milestone 04 at [536c036](https://github.com/berXpert/witt-carry-atlas/commit/536c036e222338e3afb6a20a9cffad9ac38b3f85). The original results retain their identifiers and evidence levels.

## Open questions

- Does every descent arise from the known three-digit suffix, and when is the next zero predictable?

## Replay

From the repository root with assertions enabled, use the [replay guide](../../CHECKS.md) and the [pinned Lean setup](../../lean/README.md) where applicable.

```sh
python3 exploration/descending.py --jobs 4
```

Follow the 04c checkpoint in the replay guide. Compare the 960-word test with the later Chapter 16 backward census. Preserve the different coverage limits.

## Resume here · Cycle 1

1. **Descent converse.** Does every descent arise from the known three-digit suffix, and when is the next zero predictable? Read the Chapter 16 converse and list its remaining hypotheses. Isolate one uncovered stem class. Test 1022 as a descending control and 1011 as its sibling. Record d, e and the third-coordinate bound on the full path. Return a reduction or a minimal failed implication, with the order and sign checks separated. Start from research/chapter04/ROADMAP.md on current main. Record the base SHA, replay outcome and remaining gap. Use the return format in research/continuations.md.
