# How much response can we remove?

Place six ternary digits in word order around a regular unit hexagon.
Keep the output at its center. **Degree 32 alone costs exactly as much
to realize as all 2,187 coefficient slots together.** It partitions
729 words into just three classes of sizes 295, 208 and 226.
The value tells us little about which word was supplied. Computing it
still requires full linear dimension across every line separating three
consecutive digits from the center.

We use the [exact pairwise wire model](../geometry.md) over the prime
field with free local linear maps. A digit is a basis index. The output
is the ordinary vector of selected coefficients of the response U,
without a constant channel. A singleton is a scalar tensor. We count
slots including zeros, indexed from 0 through $p^{m+1}-1$. All intervals
are inclusive. Cost equality refers to the minimum sum of length times
log base two of dimension. It does not imply equal cut ranks everywhere,
identical optimal networks or a decoder.

## One fixed experiment

Use six unit vectors with digits 6,1,2 at angles −0.001, 0, 0.001 radians
and 3,4,5 directly opposite in that order. Keep the center output.
Delete high degrees from [2,K]. Each row gives the **least** K that
retains the indicated property.

| Property | K | Slots | What goes wrong one step earlier |
|---|---:|---:|---|
| Linear recovery of every response superposition | 730 | 729 | 728 coordinates cannot span 729 dimensions |
| Identify an unknown word | 49 | 48 | Only 721 distinct readings |
| Recover both ordered child orders | 41 | 40 | A collision has different order pairs |
| Detect a tie and identify the delayed sign | 34 | 33 | Even the tie flag is ambiguous |
| Retain the full minimum wire cost | 21 | 20 | The 612 cut drops from 27 to 26 and gives a cheaper network |

The middle three rows allow arbitrary postprocessing of one word.
See the [label census](../truncate/README.md) and [linear window proof](../window/README.md).
At K = 21 there are only 407 distinct readings. The same equality of
cost holds for the regular hexagon. The strict drop at K = 20 here
uses the specified close spacing.

## Why the planar certificate works

For a set I of digits, make a matrix with rows indexed by their assignments
and columns by all remaining digits together with the selected output
coordinate. Suppose every I opposite the output across a separating
line has rank $p^{|I|}$. The [integrated cut bound](../geometry.md)
then gives the direct star cost, attained by sending each digit to
the output. For unit distances this is $m\\log_2 p$. A relation on
a smaller set would extend to a larger set by fixing the added row
indices. Thus testing supersets suffices.

With cyclic labels 1 through m on a regular polygon, the digits opposite
the center lie in an open semicircle. They fit in a consecutive block
of $k=\\lceil m/2\\rceil$ digits. We check all m such blocks, including
wraparound. This test also works for the clustered polygons below.
For six digits all six matrices at degree 32 are invertible 27 by 27
matrices. Other partitions can lose rank. The 125 partition, for
example, has rank 26.

| Ternary digits | All singleton degrees passing the test | First K for [2,K] | First deficient block at K−1 | Rank |
|---:|---|---:|---|---:|
| 4 | 12, 15, 19, 20 | 10 | 41 | 8 of 9 |
| 5 | none | 20 | 512 | 26 of 27 |
| 6 | 32, 33, 36, 44, 61, 73, 79 | 21 | 612 | 26 of 27 |

The binary square and hexagon have no singleton passing this test in
natural order. Failure of the test alone leaves the minimum cost open.

## A construction proving strict loss

Cluster any chosen cyclic block of k digits at angular spacing 0.001
on the unit circle. Put the remaining digits in cyclic order antipodal
to the first m−k members of the block. Each open semicircle contains
at most one from each opposite pair and at most one unpaired digit,
so the previous certificate still applies.

If the chosen block has positive rank $r<3^k$, send its other digits
to a middle member and factor its flattening through r coordinates.
Send that index to the center. Every outside digit keeps its direct leg.
In units of $\\log_2 3$ the cost for the block is at most
$$
0.002+\\log_3 r < k
$$
because there are at most two short chords and even
$\\log_3(27/26)>0.002$. Rank zero is trivial. This uses only existing
sites. Choosing each row's deficient block proves all three fixed-start
thresholds above. Further deletion is local projection and cannot
increase cost. On the four-site layout with 12 clustered, degree 12
retains full cost. Swapping digits 2 and 3 puts 13 together instead.
Its rank is eight, so the same scalar now costs strictly less.

## If the window can move

Here we change the clustered block as specified in the table and then
hold all sites fixed while searching. Require both identification and
full cost. Every shortest identifying interval fails on the indicated
block. One additional slot in a suitably placed interval suffices.

| Digits | Minimum identifying width | Number at that width | Cluster | Largest cluster rank among them | Exact joint width | Example |
|---:|---:|---:|---|---:|---:|---|
| 4 | 6 | 4 | 34 | 8 | 7 | [11,17] |
| 5 | 8 | 3 | 345 | 25 | 9 | [24,32] |
| 6 | 10 | 9 | 456 | 25 | 11 | [40,50] |

The examples also attain full cost on regular polygons. There the
[Cycle 26 proof](../polygon26/README.md) gives joint widths 6, 8 and 10. For five clustered digits,
cost alone needs exactly three slots. Two columns give block rank at
most $2\\cdot 3^2=18$, while [19,21] passes every block.

## An output-location control

Keep the regular unit hexagon with one digit at (1,0). Move only the
output to (R,0) with R = 100000. For [2,729] gather the five other
digits at (1,0) and send the result to the output. The cost is at most
$10\\log_2 3+(R-1)\\log_2 728$, strictly below the full star lower
bound $6(R-1)\\log_2 3$ since
$(R-1)\\log_2(729/728)>10\\log_2 3$.
At the center the very same interval contains [2,21] and has full cost.
At this distant output even the first deletion from [2,730] changes
the minimum cost.

## Evidence and scope

[Dense replay](six.py) tests every scalar and scans all starts by width
from the counting bound, filtering collisions before computing ranks.
[Results](verified.txt) include table digests and every winning start.
[Selected ranks](planes.txt) list start, end, output rank, distinct
word count and cyclic ranks starting at digit 1. The two long six-digit
rows give only endpoints and distinct count. [Singleton details](single.txt)
use zero-based digit indices. [Further cuts](cuts.txt) use the
[latest independent column search](audit.py) through five digits.
See [replay instructions](../../../CHECKS.md#cycle-twenty).
These are finite calculations and written geometric proofs. The
[Lean results](../project/README.md) concern independent projections.
They do not certify the polygon calculations or the cost integral.
