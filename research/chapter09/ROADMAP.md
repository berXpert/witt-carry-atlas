# Milestone 09 · Prime-specific leading laws

[Earlier chapters](../continuations.md) · [Retrospective](../../RETROSPECTIVE.md#working-map) · [Lean status](../../lean/STATUS.md)

## Research handoff

Milestone 09 treats binary and larger-prime words separately. Binary sibling responses sum to their parent. At primes at least five the leading law with nonzero initial digit depends on the count of nonzero interior digits. Ternary sign labels do not carry over unchanged.

Read [the starting result](../../lean/STATUS.md#milestone-09-results) alongside [the comparison](../../research/chapter16/protect/README.md). This is a proposed continuation of milestone 09 at [536c036](https://github.com/berXpert/witt-carry-atlas/commit/536c036e222338e3afb6a20a9cffad9ac38b3f85). The original results retain their identifiers and evidence levels.

## Open questions

- How do target distances change when the leading-order label depends on the prime?

## Replay

From the repository root with assertions enabled, use the [replay guide](../../CHECKS.md) and the [pinned Lean setup](../../lean/README.md) where applicable.

```sh
python3 -B foundations/binary_regression.py
```

Check the binary branch against Milestone 09.3. Keep the p = 5 population theorem and the proposed label-distance test separate.

## Resume here · Cycle 1

1. **Prime comparison.** How do target distances change when the leading-order label depends on the prime? Choose comparable order labels for p = 2 and p = 5. State the treatment of zeros and the reading menu, then measure the least distance between inputs with distinct labels at two fixed lengths. Return a pair attaining each minimum and an exhaustive check or proof of the lower bound. Start from research/chapter09/ROADMAP.md on current main. Record the base SHA, replay outcome and remaining gap. Use the return format in research/continuations.md.
