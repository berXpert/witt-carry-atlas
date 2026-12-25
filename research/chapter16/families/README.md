# Reversal families and short extensions

Base `56840a0d11f89fe912ec392505dcf83515701afa`. These are finite
calculations on the [length-nine exceptions](../symmetry/README.md).
For each pair take the word w beginning with 1. Write d for the parent
order, m for the larger signed child order and Δ for m(−w) − m(w).
Digitwise negation swaps 1 and 2. The smaller child order on both sides
is 2d.

| w | d | m(w) | m(−w) | Δ |
|---|---:|---:|---:|---:|
| 122111111, 122111211 |162|426|411|−15|
| 122112211 |162|411|407|−4|
| 122211101, 122221101 |108|357|361|4|
| 122211111, 122221111 |162|411|415|4|
| 122211212, 122221212 |162|423|433|10|

The two positive-four rows inherit the length-seven discrepancy.
In contrast, `1221122` has equal delayed orders 135, but appending
`11` and negating the entire word gives the negative-four row.
Likewise `1222112` and `1222212` start with equal delays 126 and suffix
`12` creates the ten-degree gap. The two prefixes `1221111` and
`1221112` underlying the fifteen-degree gap are off the boundary
at (54,135). The ancestry statements use the length-seven and length-nine
tables, with negation applied to the suffix as well.

## Which extensions preserve the difference?

Let a be the digit giving the smaller order 2d, and b the other nonzero
digit. For the opposite word these roles swap. Across all 18 roots and
all suffixes of lengths one through three, the following are exactly
the suffixes returning to a tie. The formulas use the original d and m.

| Suffix | Smaller order | Delayed order | Effect on Δ |
|---|---:|---:|---|
| 0a | 4d | m+4d | Preserves all nine |
| 0b | 4d | 6d | Zero |
| aa | 6d | min(m+5d,8d) | Preserves seven, zero for d=108 |
| ab | 6d | 7d | Zero |
| 001, 002 | 4d | 5d | Zero |
| a01, a02 | 8d | 9d | Zero |

No one-digit extension is a tie. Among 36 paired two-digit returns,
16 keep the signed discrepancy and 20 show zero. All 36 three-digit
returns show zero. Zero here refers only to the current signed orders.

For example, the +4 root `122211101` has a=2. Suffix `02` gives
789 versus 793. Suffix `22` gives 864 on both sides. For `122211212`
the same two suffixes give 1071 versus 1081 and 1233 versus 1243.

## Controls

The table is specific to these roots. Applying its two-digit predictions
to all 1,026 ties of lengths 1 through 7 gives 36 failures for 0a,
zero for 0b, 502 for aa, and 196 for ab. Every 0a failure ends in
`122` or `211`, has a tie two digits earlier, and yields 13d/2 as
its delayed order. For example, `10122` has d=12, m=33, a=1. The
delayed order of `1012201` is 78, below the predicted 81.

Run `python3 research/chapter16/families/check.py` from the repository
root. The targeted residual-ghost replay uses successive precisions
500, 800, 1800 and 4000 for lengths 9 through 12. Each queried order
must have a surviving term. Add `--controls` to regenerate the comparison
tables through nine. No exhaustive scan beyond length nine is claimed.
