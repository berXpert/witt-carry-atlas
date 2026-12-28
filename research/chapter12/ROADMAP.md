# Milestone 12 · Prescribed cancellation

[Earlier chapters](../continuations.md) · [Retrospective](../../RETROSPECTIVE.md#working-map) · [Lean status](../../lean/STATUS.md)

## Research handoff

Milestone 12.3 permits arbitrarily large absolute excess by varying scale. Milestone 12.4 classifies exact identities with positive second exponent on the empty word. Relative excess on a fixed ray remains a separate problem. Chapter 18 now gives results for particular 8/7 families.

Read [the starting result](../../lean/STATUS.md#milestone-124-results) alongside [the comparison](../../research/chapter18/README.md). This is a proposed continuation of milestone 12 at [536c036](https://github.com/berXpert/witt-carry-atlas/commit/536c036e222338e3afb6a20a9cffad9ac38b3f85). The original results retain their identifiers and evidence levels.

## Open questions

- Which observations distinguish high finite contact from an exact signed identity?

## Replay

From the repository root with assertions enabled, use the [replay guide](../../CHECKS.md) and the [pinned Lean setup](../../lean/README.md) where applicable.

```sh
(cd lean && lake build WittCarryAtlas.Binomial.Prescribed WittCarryAtlas.Binomial.Identity)
```

Use the pinned Lean project. Record the sign and exponent hypotheses before comparing a finite truncation. See the signed binomial replay in CHECKS.md for the independent C++ checks.

## Resume here · Cycle 1

1. **Finite contact.** Which observations distinguish high finite contact from an exact signed identity? Fix the ray, sign and word family. Compare the empty identity control with a nonempty 8/7 witness using both absolute and normalized excess. Determine a separating precision for the stated domain or give two examples indistinguishable at the proposed cutoff. Keep the restricted Chapter 18 bounds local to their families. Start from research/chapter12/ROADMAP.md on current main. Record the base SHA, replay outcome and remaining gap. Use the return format in research/continuations.md.
