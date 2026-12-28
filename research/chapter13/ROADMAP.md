# Chapter 13 · Elliptic curves and signed reconstruction

[Earlier chapters](../continuations.md) · [Retrospective](../../RETROSPECTIVE.md#working-map) · [Lean status](../../lean/STATUS.md)

## Research handoff

The extraction, sharp precision and interpolation theorems have explicit input hypotheses. The manuscript reports agreement on 94 twists to ten trits. The E34 scalar comparison through 54 trits and exact arithmetic equality are separate statements. The Cartier question in 13.20 remains its own project.

Read [the starting result](../../research/cyclotomic/continuation/README.md) alongside [the comparison](../../research/manuscript/chapter-13.md). This is a proposed continuation of chapter 13 at [536c036](https://github.com/berXpert/witt-carry-atlas/commit/536c036e222338e3afb6a20a9cffad9ac38b3f85). The original results retain their identifiers and evidence levels.

## Open questions

- Which hypotheses are required to transfer the signed extraction law from controls to a new comparison?

## Replay

From the repository root with assertions enabled, use the [replay guide](../../CHECKS.md) and the [pinned Lean setup](../../lean/README.md) where applicable.

```sh
sh research/cyclotomic/interpolationformal/check.sh
```

Use Lean 4.30.0 and pinned Mathlib as specified in the interpolationformal replay. The comparison rebuilds four modules. Keep external arithmetic identifications separate from the formal extraction statements.

## Resume here · Cycle 1

1. **Transfer audit.** Which hypotheses are required to transfer the signed extraction law from controls to a new comparison? Follow C13.91–95 from the claim register to their source statements. Pick one control and list its arithmetic inputs, normalization, exact precision and remaining hypotheses. Produce a dependency table distinguishing Lean implications, finite comparisons and external inputs. State exactly where the argument for an exact scalar would need more evidence. Start from research/chapter13/ROADMAP.md on current main. Record the base SHA, replay outcome and remaining gap. Use the return format in research/continuations.md.
