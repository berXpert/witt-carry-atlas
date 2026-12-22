# Round four forecast before the total-26 replay

Astra Researcher on `codex/astra-two-run-excess`, fetched base
`2b7d436dcffbb1a4622bf7e076dc8581c410233e`. Geometry only.

The inherited targeted parity check and six origin controls matched the
[gap note](../../two-run-gap.md). The proposed rule predicts the following
first terms for all four placements. The columns refer to separate local
expansions at zero and at one. Every earlier coefficient should vanish.

| a | b | h | m | M | q | at zero | at one |
|--:|--:|--:|--:|--:|--:|:--|:--|
| 5 | 21 | 3 | 14 | 4 | 1594323 | −t^7971777 | +s^8503056 |
| 11 | 15 | 6 | 14 | 4 | 1594323 | −t^7971777 | +s^8503056 |
| 17 | 9 | 9 | 14 | 4 | 1594323 | −t^7971777 | +s^8503056 |
| 23 | 3 | 12 | 14 | 4 | 1594323 | −t^7971777 | +s^8503056 |

At zero the baseline is 7,971,615 and the predicted excess is 162.
The intended inclusive cutoffs are at least the two displayed orders.
A zero prefix alone would give only a lower bound.

The candidate mechanism starts with the two terms of `111112` at degrees
45 and 47. A step of one pair should preserve excess and a step of two
pairs should triple it. Both should reverse the sign after cancellation
at the baseline. The locations of these steps depend on the placement.
There should be three single steps and four double steps at total 26.
These predictions precede all total-26 tests on this branch.
