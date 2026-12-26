# 16.76 · Replacement changes the cost of a reading

Base `0bd679ca31f6d7133ccf098f25177ccd6ec6448f`.
[Independent review, proofs and identities](Witt-wire-cost.md) ·
[New redundancy audit](closure.txt)

The side investigation fixes one **unaugmented** numeric vector at
the right endpoint. It searches sets of exactly n distinct coefficients
recovering all ternary words of length n. This differs from the
[binary experiment](../distance/README.md), which includes a constant
and optimizes the site. A minimum here is a minimum in this specific
class. The canonical vector can still saturate its own upper bound
when some replacement is cheaper.

| Digits | Valid sets | Optimal | Minimum product | Canonical product | Most extra readings on an optimum |
|---:|---:|---:|---:|---:|---:|
| 2 | 13 | 4 | 4 | 6 | 1 |
| 3 | 90 | 90 | 36 | 36 | 0 |
| 4 | 330 | 12 | 360 | 420 | 1 |
| 5 | 19,620 | 15,728 | 6,480 | 6,480 | 3 |
| 6 | 32,730 | 15,584 | 173,502 | 173,502 | 2 |
| 7 | 948,640 | 522,720 | 7,348,320 | 7,348,320 | 0 |

At four digits replace 160 by 156 alongside 212, 228 and 232.
The middle rank falls from seven to six. An essential measurement
can contribute no new direction at a particular cut. At five digits
472 and 621 distinguish the two middle ranks. At six, sharing a
nonconstant slope can be as cheap as sharing a constant one. See
the [slope audit](slopes.txt). Optimality for every length from five
on remains conjectural.

## When can we append more degrees?

The last cut is decisive. A new degree must be in the linear span
of the original readings as functions of the word. Otherwise the last
rank increases. Conversely, the same linear combination works at every
earlier cut. All qualifying degrees can be appended simultaneously.
Distinct degrees may compute identical functions. This count makes
no erasure guarantee.

For a valid n-set the output runs through the entire vector space
exactly once. Every nonzero linear combination is therefore balanced.
[closure.py](closure.py) only has to check the balanced degrees. Row
reduction of the evaluation table separates groups of columns with
disjoint row support. The span test splits across groups, so only
the distinct choices within each group need elimination. The counts
in closure.txt give the number of additional degrees and frequency
among all valid sets and the optimal subset. At four digits eight
optima admit one extra and four admit none. At seven no valid set
admits even one extra. Moving an endpoint changes the question.

## Replay and provenance

The side report is preserved with its original scope and replay
description. The repository includes the source and summary checks.
Regenerate the compressed degree tables locally. The comparison uses
the repository blob ending in one newline. The side package pinned
the same Python source with an additional blank line. Only that hash
in compare.py was adjusted. The seven-digit comparison widens the
reference cube to 96-bit slots in memory.

Run in this directory with NumPy and assertions enabled.

```sh
python3 atlas_wire.py --digits 1 2 3 4 5 6 7 --dense-through 4 --repo-ranks ../ranks.py
python3 verify_tables.py replay
python3 slopes.py --results replay | diff -u slopes.txt -
python3 closure.py replay | diff -u closure.txt -
```

The supplied independent review also reports a separate unpeeled
search and dense checks through five. The integration replay uses
the factored search with dense verification of all sets through four
and representatives thereafter. No Lean certification is claimed.
