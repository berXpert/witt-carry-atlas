# Cycle 2 · Can we spot the 80 words from their digits?

**Yes, for the twelve-digit window.** A [six-digit block test](../digits/README.md)
selects exactly 80 words from all 531,441 inputs without reading a
coefficient. It was fitted to the first census. The [Lean filter](../formal/README.md)
verifies its output inside the two families against the reference list.
The more ambitious question remains open. Can the arithmetic itself
force every vulnerable pair into those families, without a full scan?

A word is vulnerable here if some opposite-flag word differs at most
three times among parent coefficients 2 through K. Both words count.
This is worst-case ambiguity under known erasures. It does not mean
every deletion loses the flag.

## What the digits tell us

Require 120 or 210 and nine nonzero digits. If digits 4 and 5 agree,
the sixth digit does not affect membership. Six common endings contribute
48 words and three prefix-specific endings add six. A second table
covers the remaining 26. For example, 120111111211 and 120112111211
both pass. The unrestricted [classifier](../digits/check.py) rejects
everything outside this domain.

A [ledger of all 78 pairs](ledger.tsv) records their seed, first differing
digit, residues and signed coefficient differences. Every pair shares
its four-digit seed. Every pair splits by digit eight.

| First differing digit | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|
| Pairs | 6 | 27 | 12 | 33 |

There are 19,784 words at depth 648. The control excludes a simple
explanation by depth or by presence of cancellation alone.

| At depth 648 | No delay | Delay |
|---|---:|---:|
| Vulnerable | 47 | 33 |
| Other members of the two families | 273 | 671 |
| Outside those families | 14,792 | 3,968 |

The [last-digit law](../flip/README.md) goes beyond classification.
On the gap-zero side of each pair, flipping digit twelve preserves its
flag and changes only degree 972 and possibly 990 through the window.
It preserves vulnerability against the same partner in 58 of 78 cases.
The other 20 comparisons exceed distance three. This statement concerns
that partner, not every possible partner of the new word.

## A prediction from shorter prefixes

For a test independent of the fitted block table, use the
[Chapter 16 two-unit recurrence](../../chapter16/unitstates/README.md)
inside the two seed families. Initialize A and B by exact integer ghost
recursion only at shorter prefixes. At each appended pair p,q use
$X=B-pA^2$ and compute over the ternary field

$$
A'=A^3+pA^4+A^5-qX^2+O(6d),\qquad B'=X^3+qX^4+O(9d).
$$

Here d is the order of A. The [seed argument](../ancestry/README.md)
maintains order B at least 2d. To check the stronger windows needed
here, the row cutoff recurrence at length four gives $W_4=756$
for each of the four seeds. After one pair the second-index window
is at least $\min(756,81\cdot8,27\cdot16)=432$. After another
pair the zeroth window is at least $\min(432,21\cdot24,18\cdot24)=432$.
The first is at least 648 by the seed argument. The second is at
least three times the zeroth. At length eight these are the required
$6d,9d,18d$ with $d=72$, and the two-unit recurrence preserves them.

Start with A below degree 3d and B below 4d. More generally if A and B
are known below d+h and 2d+h, respectively, replace (d,h) by
(3d,d+h). Cubing triples the error order. The products in the two
updates retain the indicated precision because d/2 ≤ h ≤ 2d.
Use the residue for the flag, sort the rows to obtain the first flag
endpoint, then compare opposite labels that agree on at least one
of four interleaved sets of degrees. A pair with three differences
must agree on one. This is a truncated response calculation, separate
from the direct digit-only classifier.

At twelve and fourteen the length-eight seed calculation agrees with
every independently generated full-family ghost row through degrees
1079 and 3023 respectively. At twelve it also reproduces every
unequal-flag pair and its support in the full census. At sixteen both
length-ten and length-twelve initializations agree through 9071.
Those two runs share the recurrence. No full sixteen-digit ghost scan
or all-word claim is made.

## The new length does not simply triple

At sixteen digits inside the two families, the first flag endpoint is
**8892**, eighteen degrees earlier than three times 2970. The words
1201111121111212 and 1201111121121121 first differ there. The table
counts pairs at distances one, two and three at the specified K.

| Length | Family size | K | Pairs by distance | Distinct vulnerable words |
|---|---:|---:|---|---:|
| 12 | 1,024 | 990 | 16, 21, 41 | 80 |
| 14 | 4,096 | 2970 | 12, 31, 65 | 140 |
| 16 | 16,384 | 8892 | 116, 335, 827 | 1,614 |
| 16 | 16,384 | 8910 | 10, 50, 111 | 276 |

**Six extra readings suffice to reproduce the final set of 171 pairs.**
Among degrees 8893 through 8910, exactly 8898, 8901, 8904, 8907,
8908 and 8910 are indispensable. For each disappearing pair of old
distance d, mark every new position at which it differs. At least
4−d marked positions must be selected. When exactly 4−d positions
are marked they are all forced. The union of these forced positions
already satisfies every constraint. A surviving pair stays vulnerable
in every subset. This proves uniqueness for matching the final pair
set, without claiming identical distances or minimality for matching
only the endpoint count.

The mechanism for the outermost degrees now has a visible boundary.
The [sibling formula](../flip/README.md) changes 8748 and potentially
8910. At 8892 only the first of those degrees is visible. This alone
does not explain every lost pair.

[Replay instructions](../../../CHECKS.md#chapter-17) · [Recurrence output](results.txt)
· [Controls and sensitivity](control.txt) · [Return to roadmap](../ROADMAP.md)

## A smaller vulnerable set can still require four checks

For the sixteen-digit family, keep either full window and allow linear
ternary checks computed from its readings before any erasure. The
[certificate](repairs.py) specifies each matrix in the increasing degree
order printed in [repairs.txt](repairs.txt). Unlisted columns are zero.

| K | Singleton axes | Minimum checks for 1, 2, 3 losses |
|---|---|---|
| 8892 | 8748, 8856, 8874, 8892 | 1, 3, 4 |
| 8910 | 8748, 8856, 8892 | 1, 2, 4 |

For r losses at least r checks are necessary by any single-coordinate
witness. With exactly r checks, each such column must have no zeros.
At 8892 all six pairs of the four axes occur with both relative signs.
For two checks only two directions have no zeros, so a pair of columns
coincides up to sign and some difference is lost. At 8910 there is
only one such pair left, and the two-check construction works.

**One signed pair is enough to defeat three checks.** In both windows
8748 and 8892 each carry a singleton difference and jointly support both
relative signs. With just three checks, the ratio of their two nonzero
column entries in each row must be 1 or −1. A ratio repeats in at least
two rows. One witnessed difference kills those two checks, leaving at
most one new difference plus two original ones. Three erasures can
remove all distinctions. The argument applies over the ternary field
regardless of how many other input columns are available.

For the upper bounds the script evaluates each proposed matrix on every
short opposite-label direction, up to sign. All distances exceed the
required number of losses. The gap takes only two values here, so both
the flag and the gap have these costs.

The [identity control](repairs.txt) gives the same collision in both
windows. Words 1201111111212122 and 1201111111212211 agree even through
8910. Direct flag rank at the middle cut is three in either case by
the [residue argument](../scale/README.md). Both sides still attain
all three residues at length sixteen. Thus the word collision and
direct flag rank persist while the cost of two-loss protection falls.

Their residues are 1 and 2 respectively. Both have gap 1458, but
opposite children are delayed. Consequently no function of this
window can recover the delayed sign for every family word, even
before erasure. This includes any checks computed solely from it.
