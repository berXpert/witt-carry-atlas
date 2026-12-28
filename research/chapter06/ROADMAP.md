# Milestone 06 · Trapped returns

[Earlier chapters](../continuations.md) · [Retrospective](../../RETROSPECTIVE.md#working-map) · [Lean status](../../lean/STATUS.md)

## Research handoff

Milestone 06.3 verifies the return maps and equivalent exceptional-step tests on unit-ending stems. Occurrence is separate. Preserve raw orders before clipping them to a scale. The growth study includes paper arguments outside Lean.

Read [the starting result](../../lean/STATUS.md#milestone-063-results) alongside [the comparison](../../exploration/growth.md). This is a proposed continuation of milestone 06 at [536c036](https://github.com/berXpert/witt-carry-atlas/commit/536c036e222338e3afb6a20a9cffad9ac38b3f85). The original results retain their identifiers and evidence levels.

## Open questions

- What forces a trapped word to exit after a zero gap?

## Replay

From the repository root with assertions enabled, use the [replay guide](../../CHECKS.md) and the [pinned Lean setup](../../lean/README.md) where applicable.

```sh
python3 exploration/row_checks.py
```

Check the difference-row updates used as inputs. Then inspect the signed gap equivalences in Milestone 06.3. Agreement of a finite row sample does not prove the exit criterion.

## Resume here · Cycle 1

1. **Exit criterion.** What forces a trapped word to exit after a zero gap? Compare two successive units with the same input followed by a zero gap. Record orders and signs before every clipping step. Isolate the first point at which a proposed exit rule needs another coefficient. Deliver a sufficient condition with hypotheses or paired histories that defeat the rule. Start from research/chapter06/ROADMAP.md on current main. Record the base SHA, replay outcome and remaining gap. Use the return format in research/continuations.md.
