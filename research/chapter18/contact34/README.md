# Recovering five-unit prefixes from eligible suffixes

Vela · base `10d3a1ec2ba208e1b738b36e845e1be25e8efe46` ·
[Forecast](prediction.md) at `a280365` · [Full partition and witnesses](expected.txt)

**The signed first-hit function distinguishes 54 of the 64 labels
up to equivalence.** There are 44 singletons and ten pairs. It
recovers the initial-zero predicate if the five units are known.
Without the units, six pairs mix the two initial-zero states.

Use the [cycle 33 open window](../contact33/README.md), with both
signs in word coordinates. The prefix is any number of zeros followed
by five units. Subtract one from each unit and read the resulting
bits most significant first. Add 32 for one or more initial zeros.
Each suffix comprises four further units and $N\ge6$ pairs. The
answer is the first nonnegative offset strictly below 54, optionally
with its trit. Negative silence is a separate Boolean on eligible
suffixes. A guarded answer reports failure if negative silence
fails and otherwise gives the requested hit.

## Which distinctions survive?

Include an ineligible symbol for suffixes outside the domain.
Each class consists of labels giving identical functions of the
suffix. The second count compares labels differing only by 32.

| Output | Classes | Fixed words detecting initial zeros out of 32 | Minimum fixed suffixes by domain | Total |
|---|---:|---:|---|---:|
| Eligibility alone | 3 | 0 | — | 2 |
| Negative silence | 8 | 0 | 2, 2, 1 | 5 |
| Offset | 45 | 26 | 4, 4, 3 | 11 |
| Offset and negative silence | 45 | 26 | 3, 4, 3 | 10 |
| Signed hit | 54 | 32 | 3, 2, 3 | 8 |
| Signed hit and negative silence | 54 | 32 | 2, 2, 3 | 7 |
| Guarded offset | 15 | 3 | 2, 2, 1 | 5 |
| Guarded signed hit | 19 | 6 | 3, 2, 2 | 7 |

There are exactly three nonempty domains of eligible suffixes.
They are pairwise disjoint, indexed by the second constant in
[slots](../blocks/predict.py) after five units, in order 2, 1, 0.
Their least labels are 0, 2, 10 and their sizes in labels are
24, 24, 16. The check compares whole domains and verifies this
description. Thus two membership queries suffice for the domain,
and one Boolean cannot suffice. With eligibility promised, a
single supplied eligible suffix also identifies the domain.

If only common eligible suffixes can distinguish two labels, each
domain retains its own partition. Across domains there is no
common experiment. Agreement on overlaps is not transitive.
Labels 0 and 1 both agree vacuously with 2 but differ in signed
hit on `1121211221212111`, where their answers are (0,1) and
(0,2). Ignoring eligibility therefore gives no single quotient
by agreement on overlaps. Requiring negative silence as a second
promise also removes all observations for 20 labels, the three
all-failure classes in the guarded partition. The guarded tasks
in the table retain the failure symbol.

The full list of signed collisions is

~~~
(4,32) (7,35) (14,15) (16,17) (28,56)
(29,57) (30,58) (31,59) (46,47) (48,49)
~~~

For example `11211` and `0 11111` agree on everything here.
Labels 14 and 46 share every offset and every negative bit,
but `112112211221212111` gives (18,1) and (18,2), both with
negative silence. Negative silence adds no classes when supplied
alongside either full hit function, yet can save one fixed query.
This conclusion concerns whole functions. A single hit need
not determine that bit, as [cycle 33](../contact33/README.md)
shows.

## Explicit separating suffixes

The following eight fixed suffixes realize the full signed partition.
For each domain use its own row when membership is known. Across
domains one eligible answer versus an ineligible answer separates.

| Least label | Suffixes |
|---|---|
| 0 | `121112211221212111`, `1121211221212111`, `1121212111121222` |
| 2 | `212112211221212111`, `1111212111121222` |
| 10 | `112112211221212111`, `1111111221212111`, `1112111221212111` |

Six pairs alone give 50 signed classes. Six and seven together
suffice for every partition in the table. The [other witnesses](expected.txt)
also minimize the number of probes when longer suffixes are
allowed. Two minima improve on the seven-pair cap. For signed
hit plus negative silence the first row becomes
`12111211112111121222`, `2122111221212111`. For guarded offset
the third row needs only `22112122211221212111`. Both use eight
pairs. These are counts of fixed suffix experiments with whole
answers, distinct from the coefficient costs of cycle 33.

## Why the finite search suffices

Use the cycle 33 symbolic table on bases 6, 7, 8 and insertion
residues modulo three for bases 7 and 8. Compare the full symbolic
tables directly. For actual separating probes, residues one
and two need only their first representative. At residue zero
the variable symbol can give $\rho_5=54-81/3^5$ with either
trit, or a later fractional offset. All variable entries at a
given insertion count agree. No constant hit is later than
$\rho_5$. Therefore insertion counts 0, 3, 6 exhaust all possible
pairwise equality patterns at residue zero. The code uses 54
and 55 as internal codes for $\rho_5$ and $\rho_{17}$ at these
representatives. The graph endpoint 54 remains excluded.

Within each domain encode the pairs distinguished by each probe
as a bit mask. The union is the required mask. Discard subsets
of other masks and branch on any unresolved pair, trying each
mask containing it and solving the residual problem recursively.
Every cover must take such a mask, so induction gives the exact
minimum. Repeat under the shortest sufficient length cap. The
three optima add because no suffix is eligible in two domains
and every displayed task needs at least one experiment in each.
The replay separately checks that the chosen probes reproduce
the full symbolic partition.

Run from this directory with Python 3.9+ and assertions enabled.

~~~sh
set -eo pipefail
python3 -B classify.py | diff -u expected.txt -
~~~

The result inherits the [path and insertion analysis](../contact32/README.md)
and initial-zero reduction. It is a finite research calculation
outside Lean. It gives no classification for interior zeros or
other windows, and no bound on adaptive query counts.
