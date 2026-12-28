# Milestone 10 · Rational realization

[Earlier chapters](../continuations.md) · [Retrospective](../../RETROSPECTIVE.md#working-map) · [Lean status](../../lean/STATUS.md)

## Research handoff

Milestone 10.3 proves existence for every rational ratio at least one. Existence supplies an upper bound on the first scale. At 8/7 the pair (63,72) from 10220011 gives scale nine and Milestone 08.2 establishes minimality.

Read [the starting result](../../lean/WittCarryAtlas/Ratios/Realization.lean) alongside [the comparison](../../OPEN-QUESTIONS.md#what-fixes-the-minimum-scale-of-a-rational-ratio). This is a proposed continuation of milestone 10 at [536c036](https://github.com/berXpert/witt-carry-atlas/commit/536c036e222338e3afb6a20a9cffad9ac38b3f85). The original results retain their identifiers and evidence levels.

## Open questions

- Which scale first realizes a prescribed ratio?

## Replay

From the repository root with assertions enabled, use the [replay guide](../../CHECKS.md) and the [pinned Lean setup](../../lean/README.md) where applicable.

```sh
(cd ratios/rational && python3 witt.py 8/7 63/40)
(cd ternary/pairs && python3 query.py 7,8 63,72 w=10220011)
```

Compare the constructor with the minimum-scale control. Record the two orders, not only the reduced ratio. An overflow sentinel in the pair graph cannot establish equality.

## Resume here · Cycle 1

1. **Minimum scale.** Which scale first realizes a prescribed ratio? Reproduce the 8/7 control and fix one new reduced target before querying the pair graph. Preserve leading and trailing zeros. Return the smallest witnessed scale and classify every smaller candidate as excluded or unresolved. Treat an overflow mark as unknown, never as equality. Start from research/chapter10/ROADMAP.md on current main. Record the base SHA, replay outcome and remaining gap. Use the return format in research/continuations.md.
