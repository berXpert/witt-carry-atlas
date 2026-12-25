# 16.43 · Six digits ahead on a mixed panel

[Protocol](protocol.md) and [384 forecasts](frozen.txt) frozen at
`d1517b61197d2f7895810752e8c951e501056e28` before direct traversal.
[Replay](../../../CHECKS.md#cycle-twelve) · [Scoring](score.py) ·
[Direct orders](orders.txt) · [Results](results.txt)

A failure at w means its ordered child orders disagree with the
reversed pair on its digitwise negative at a tie. A **first** failure
has no earlier failure along that path. Six digits ahead means the
continuation is specified and the forecast uses arithmetic only at
the 13-digit prefix. It also uses the census to exclude earlier
failures through that prefix. Computing the answer directly at 19
requires its children at 20.

## Frozen test

We selected four zero-free prefixes and two containing zeros using
earlier studies, including length-17 outcomes. Each passes the
[window test](roots.py) on both sides. The suffixes are **all** 64
six-sign continuations per prefix. This is a targeted prospective
comparison. Prefixes share ancestors, and some endpoints also follow
known families. There is no random sampling or global recall claim.

| At length 19 | Predicted failure | Predicted match | Abstained |
|---|---:|---:|---:|
| Measured failure | 42 | 0 | 2 |
| Measured match | 0 | 340 | 0 |

Of 44 failures, 34 repeated an earlier break. Among the ten first
failures, eight were forecast and two were unresolved. All 116 paths
marked prior or open had earlier failures. The other 258 paths had
neither an earlier failure nor a failure at 19. All 1,536 signed child
orders agreed after capping. Counts are per mirror pair.

For example, start at `1221111221122`. Appending `111212` gives
a first failure with delayed orders 98,982 and 98,577, a signed gap
of −405. Appending `111211` gives 91,854 on both sides. The final
sign changes the outcome even with the previous eighteen digits fixed.

## Why the horizon matters

[Six-step engine](six.cpp) uses the [two-sign formula](../unitstates/README.md)
three times. The initial precision excess h is 2d at depth d.
Each pair triples depth and adds the previous depth to h.
The successive depths in units of d are 3, 9 and 27, with excess
3, 6 and 15. Thus exclusive child-order cutoffs are 9d, 24d and
69d. [Pair code](pair.inc) is extracted from the earlier engine.
Intermediate odd steps after the prefix have equal child orders
on both sides by the same hypotheses. Two censored delays give
no verdict. One censored delay opposite a shorter one suffices.

Both abstentions start from prefixes containing zeros, at d = 972.
The six-digit cutoff is 67,068. The exact delays were 67,068 and
67,554 in both pairs. Equality with an exclusive bound matters.
The [retrospective retry](retry.py) starts at length 15 with fresh
prefix coefficients, which increases the cutoff to 69,984. It reads
only the frozen words and prefix arithmetic. Its [four signed pairs](retry.txt)
resolve the two cases four digits ahead. This does not alter the
frozen score.

The independent residual traversal uses the cycle-eleven ghost engine
with length 19, 21 initial rows and cap 120,000. It checks 1,512
distinct prefixes of lengths 14 through 19 in both orientations.
