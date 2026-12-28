# Milestone 05 · Opposed centers

[Earlier chapters](../continuations.md) · [Retrospective](../../RETROSPECTIVE.md#working-map) · [Lean status](../../lean/STATUS.md)

## Research handoff

Milestone 05.5 proves occurrence in both families. The center search gives exact minima through index eleven. At index twelve it excludes family-one centers through length 52. A lower bound is not a witness. Length counts center digits only.

Read [the starting result](../../exploration/centers.md) alongside [the comparison](../../lean/STATUS.md#milestone-055-results). This is a proposed continuation of milestone 05 at [536c036](https://github.com/berXpert/witt-carry-atlas/commit/536c036e222338e3afb6a20a9cffad9ac38b3f85). The original results retain their identifiers and evidence levels.

## Open questions

- What forces the minimum center length at index twelve in family one?

## Replay

From the repository root with assertions enabled, use the [replay guide](../../CHECKS.md) and the [pinned Lean setup](../../lean/README.md) where applicable.

```sh
T=$(mktemp -d)
g++ -O3 -std=c++17 exploration/centers.cpp -o "$T/centers"
"$T/centers" 26 | diff -u exploration/centers.txt -
```

Use Bash with pipefail and GNU C++17. This is the saved center-search comparison in Chapter 16 cycle 22. Allow time for enumeration. Witness verification is a separate step there.

## Resume here · Cycle 1

1. **Minimum length.** What forces the minimum center length at index twelve in family one? Recover the split-state convention and compare the earlier witnesses to the forward recurrence. Seek a residue-path obstruction for the next length before increasing the bound. Return a witness with a matching lower certificate or an explicit exclusion range and the first untested length. Start from research/chapter05/ROADMAP.md on current main. Record the base SHA, replay outcome and remaining gap. Use the return format in research/continuations.md.
