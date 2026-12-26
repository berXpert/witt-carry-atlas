# Excluding every competitor at twenty digits

The [digit calculation](../last/README.md) selects two stems for one
suffix comparison. To establish the global threshold in the two seed
families we must also exclude every other suffix and every earlier
split. The following finite test makes no assumption on either.

## A short certificate for the last pair

Compute the 262,144 rows from the 4,096 fourteen-digit ghosts as in
the [twenty-digit test](../twenty/README.md), with the initial relative
precision reduced to 2809. After three steps it is
$2809+1944+5832+17496=28081$ at depth 52488, enough through 80568.
Keep only multiples of 27. Three two-unit steps cube the older row
three times. This suggests the projection but does not guarantee
its success, since correction terms can fall on any of those positions.

| Inclusive endpoint | Retained positions | Opposite-flag pairs at distance at most three |
|---|---:|---:|
| 80136 | 72 | 4577 |
| 80316 | 78 | 117 |
| 80567 | 87 | 2 |
| 80568 | 88 | 0 |

Positions count degrees nonzero in at least one row. The two remaining
pairs at 80567 have prefixes 210221121122 and 210222121122, each
followed by 11211211 versus 11221121. The [shift](../formal6/README.md)
and the [old distance check](crossing.txt) supply the matching
lower bound. All 68 old differences start strictly after 26244,
so none of their cubes overlaps 78732. Through 26855, only these
two have two differences, two more have three, and the other 64 have
at least five. Adding the leading term makes the first two the only
survivors through 80567 among these 68.

For the upper bound it suffices to check the 88 positions. Removing
positions can only decrease distance. If no projected pair has distance
at most three, the same holds on the full window. The count 88 is a
sufficient size. No minimality is claimed.

The [program](project.cpp) partitions the retained positions by index
modulo four. Every pair differing at most three times agrees in at
least one part. It groups by a rolling hash of that part, checks
each candidate by direct comparison, and counts a true pair only on
its first agreeing part. Hash collisions merely add comparisons.
The full [results](projections.txt) give stride, cutoff, position
count and counts by common prefix length. This computation needs
no previous pair list. It still generates the family rows and uses
the same recurrence as the census.

## Why the earlier forecast missed 1,470 pairs

At 80136, every true short pair shares at least twelve digits. The
Cycle 5 selection required fourteen and then compared six formal
suffix digits. The [replay](verify.py) tests a wider selection on
the same family. It is a retrospective description, with completeness
verified by the projection and the full rows.

| Shared digits | Short pairs | Missed | Latest fourth change |
|---:|---:|---:|---:|
| 12 | 942 | 942 | 80199 |
| 13 | 524 | 524 | 80316 |
| 14 | 1813 | 0 | 80340 |
| 15 | 1294 | 0 | 80568 |
| 18 | 4 | 4 | 80172 |

Use the same bivariate calculation with **eight** suffix digits.
At depth 648 use weights 4 and 9 for A and Z, one unit of weight
being 162 degrees. Retain A through weights 17, 53, 161, 485 in
successive steps and B through those weights plus three times the
current weight of A. These caps suffice since the next correction
uses at least three additional A weights for an error in A and two
for an error in B. The cubed terms stretch errors threefold. The
first truncated transfer is valid below weights 24 and 36 for A and B,
and the later ones have three times the previous bounds.

All 4,573 pairs in the first four rows agree formally through weight
485. This covers the 1,466 earlier splits. The four remaining pairs
agree through digit 18, but their formal difference starts at
weight 459. To include such pairs compare the last two digits
$p,q$ and $r,s$ after a common prefix of residue g. Use opposite
flags and require

$$p-r-q(g-p)^2+s(g-r)^2=0.$$

This kills the leading fourth power of A. For these four pairs the
two-unit difference through 80172 becomes

$$[q(g-p)-s(g-r)] A^2Z + (s-q) Z^2.$$

Here A and Z belong to the common eighteen-digit prefix. The [direct
calculation](late.py) gives the same four positions 74358, 77274,
79461 and 80172 for each pair, with the [signs shown here](late.txt).
A sparse difference can begin early. The union of the eight-digit
ties and this last-step test produces 174,336 candidate comparisons.
It still requires a distance test. This count is for coverage, not
the number of true positives.

## A sharp bound for the misses

Through 80316 multiples of 27 alone leave nine pairs splitting before
digit 15 of the word, so they cannot certify the sharper bound.
Multiples of nine leave 38 candidates, all inside the original
six-digit forecast. At 80315 one missed pair remains, namely
21012212222221222222 versus 21012212222222121121. Its fourth
difference arrives at 80316. The [comparison](results.txt) checks
the projected sets, then independently compares them with the signed
ledger. See [Cycle 6 replay](../../../CHECKS.md#chapter-17).
