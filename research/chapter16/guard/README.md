# How much redundancy protects cancellation?

Base `989e6e81a5ae2cd9725d83bb7351f58f3a6a82b0`. Read a single ternary parent response.
A known erasure deletes one reading, including a reading of the
starting window. No word or leading-zero pattern is excluded.
The flag says whether the positive and negative child orders differ.
The gap is their absolute difference. The sign says which is larger,
including equality. An ordered pair supplies all three.

**With the eleven-digit window [2,757], a single extra reading at
759 protects the flag.** Either 806 or 809 works as well. Those are
the only single additions in 758–1023 that work. The 759 transcript
still has 526 indistinguishable unordered pairs of words before any
erasure. In 376 of those pairs both words actually exhibit cancellation.
So loss of identity is compatible with robust knowledge of a real delay.

## Why this is a separate question

For a target L, a complete recovery code only has to separate pairs
with different values of L. For a single known erasure it must do so
twice. If two words have the same target, their transcripts can even
coincide. Changing L changes the set of constraints on the arithmetic
readings. The minimum need not decrease strictly when constraints
are removed. Nor does a small label alphabet imply cheap computation.

[Astra Lean](../protect/README.md) proves the general equivalence.
With r known losses and t unknown substitutions, every pair with
different labels must differ in more than $r+2t$ positions. These
decoders need only work on one word at a time. They need not be linear.

## Fixed window, eleven digits

Keep 756 degrees [2,757] and choose distinct additions in 758–1023.
Numbers in the middle columns are extra readings. The last column is
the first K when [2,K] alone survives any one erasure.

| Target | Ordinary | Erase only an addition | Erase anywhere | One schedule for anywhere | K |
|---|---:|---:|---:|---|---:|
| Cancellation | 0 | 0 | 1 | 759 | 759 |
| Gap | 3 | 4 | 4 | 864, 963, 965, 1011 | 846 |
| Sign | 3 | 5 | 5 | 858, 870, 898, 912, 973 | 888 |
| Ordered pair | 3 | 5 | 5 | 870, 894, 897, 977, 1004 | 888 |
| Identity | 4 | 6 | 6 | 831, 846, 870, 894, 926, 995 | 888 |

The [ordinary study](../loss/README.md) computed the unordered pair
rather than the gap alone. At 757 the floor is already known (endpoint
742), so those two ordinary tasks are equivalent. That shortcut
is not assumed after erasure. The ordered schedule protects flag,
gap and sign simultaneously. The total reading count to protect
identity is 762, only one above the count protecting the ordered pair.
These minima are conditional on retaining the window. They are not
unrestricted minima across the whole polynomial.

## What one extra reading buys

Among all 177,147 inputs, 539 unordered pairs agree on the prefix
and 1,337 differ in exactly one position. Of the latter, only 20
disagree on the flag. None of the 539 disagrees on it. A single
degree therefore suffices precisely when it separates all 20.
Among the 539, there are 108 different-gap pairs, 229 different-sign
pairs and 247 different-ordered-pair cases. Each needs two hits.
The [counts and witnesses](results.txt) distinguish the protected
prefix control (tail) from the full test (all).

[Pairs](pairs.py) exhaustively partitions by odd and even degrees.
A pair with at most one difference must agree on one half. The
[second check](verify.py) uses alternating blocks of two degrees and
checks selected distances directly. To get the contiguous endpoints,
take the largest degree of a second difference among relevant pairs,
since all other pairs are already protected by 757. [Output](expected.txt)
also counts unresolved pairs before deletion.

The [search](search.cpp) stores each candidate as a mask over pairs.
A zero-distance pair needs two hits, a distance-one pair needs one.
Choose a pair still requiring two hits if possible. Branch on each
remaining column hitting this pair, excluding earlier choices at
this node from subsequent branches. Each completion belongs to the
branch of its first such column. With one slot left, intersect the
allowed columns for all outstanding pairs. The first successful
budget is therefore minimal. [Driver](run.py) verifies the witnesses.
Column offsets start at zero in the executable.

## No starting window

We separately optimized over **all** coefficient degrees for short
words. The minimum for each of flag, sign, ordered pair and identity
was the same within each column below.

| Ternary digits | Ordinary | With one erasure |
|---|---:|---:|
| 2 | 2 | 3 |
| 3 | 3 | 5 |
| 4 | 4 | 6 |

Indeed the flag lower bound and the word upper bound sandwich all
intermediate targets, including the gap. The [four-digit upper
witness](../../chapter15/erasure/README.md) is checked directly.
[Small census](small.py) and [results](direct.txt) give target,
required distance, a minimum set, distinct transcript count and
numeric cut ranks in digit order. Ranks describe the chosen examples,
without optimization over cost. The protected four-digit flag set
4, 11, 60, 72, 124, 154 gives just 71 transcripts on 81 words.

## What changes in space?

Use two sites one unit apart. Put the first j digits on the left
and all remaining digits and the unaugmented numeric readings on
the right. The cut matrix has a row per prefix and columns indexed
by suffix and degree. Its rank gives the exact wire dimension by
matrix factorization. For j = 5 or 6 the [certificates](geometry.txt)
already give full ranks 243 and 729 on **two disjoint** subsets of
[2,757]. At j = 5 degrees 756 and 757 each suffice alone. At j = 6
use 753, 755, 757 or 750, 752, 754, 756. Consequently even deleting
any one degree keeps cost $j\\log_2 3$ for the base and every schedule
above. [Elimination](geometry.py) operates over the ternary field.
This measures computing numeric readings. The minimum cost of
computing the flag directly and the other layouts remain separate.

[Commands](../../../CHECKS.md#cycle-twenty-two) · [Twelve-digit
prediction](../twelve/README.md) · [Earlier questions](../../../RETROSPECTIVE.md)
