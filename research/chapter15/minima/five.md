# Five ternary digits · What a seven-set must do

[Costs and assumptions](../erasure/README.md) · [Python input checks](five.py) · [C++ search](five.cpp) · [Replay](../../../CHECKS.md#ternary-search-and-period)

**Still open:** $7\le q_*(3,5)\le8$. In contrast $q_D(3,5)=8$.
In the model of distinct predetermined degrees and one known erasure,
any seven-set would have to satisfy all three restrictions below.

* At least five degrees are in $1,\ldots,484$ by the original search,
  strengthened to [at least six](../../chapter16/erasure28/README.md) in Cycle 28.
* At least three columns are unbalanced on the 243 words by the search
  here, strengthened to [at least five](../../chapter16/erasure27/README.md)
  in Cycle 27. A balanced column has 81 occurrences of each symbol.
* [Cycle 29](../../chapter16/pivots29/README.md) excludes all five original
  pivots $716,712,696,644,484$ individually.

The balance bound also shows that a successful set cannot contain
a five-reading bijection in other degrees, since each column of such
a bijection would be balanced.

## Endpoints and input checks

[Two integral calculations](five_input.txt) agree on all coefficients
through degree 728 inclusive for all 243 words including zeros.
The input to the search stores actual columns in descending degree order
from 716 through 1, with lexicographic word order within each column.
Degree zero and all degrees above 716 are constant. A seven-set containing
a constant would give a robust six-set on its removal, which the search
already excludes.

At six readings every five-column projection must be a bijection. The
58 balanced degrees form 21,064 six-cliques under pairwise uniformity.
All fail at least one deletion. Every deletion from the eight-set
$\{716,712,696,644,484,473,638,688\}$ preserves 243 distinct words.
The [prefix construction](ternary.md#consequences-for-whole-words)
gives another eight-set. These facts also illustrate why saving a reading
on the first three digits need not lower the known whole-word upper bound.

## At least five balanced columns

The first search takes each of the $\binom{58}{5}=4{,}582{,}116$
balanced five-subsets, without collapsing equivalent degrees. On every
word pair indistinguishable so far, **both** remaining columns must differ.
Intersecting the separating columns leaves 544,977 five-subsets with at
least two candidate additions. Try every first addition among them.
For each pair differing exactly once on the five, the last addition must
separate it whenever the first addition did not. Intersecting these
requirements rules out all completions. The two additions can be unbalanced.

## At least three degrees above 484

Call degrees above 484 high, the others low. A high column ignores the
last digit by 15.1. Reserve three high columns for the end. The remaining
four must already have distance at least two on each triple of words with
a common four-digit prefix. In particular at least two degrees are low.
The three cyclic pairs in every such triple account for all its unordered
pairs. Discard a four-set only if some pair agrees on at least three
columns. The [survivor counts](five.txt) before the high-column tests are

| Low degrees in the four-set | Four-sets surviving |
|---:|---:|
| 2 | 964,656 |
| 3 | 4,442,800 |
| 4 | 6,379,245 |

For two lows each low must permute the last digit on every prefix.
There are nine such degrees, so this count is $\binom92\binom{232}2$.
With three lows there are 19,150 qualifying triples and 232 choices
of a high column. The program enumerates all three rows directly.

**Why the 96-pair filter is exhaustive.** Take the first $s\le96$
pairs agreeing on the four-set, or all if fewer. At most one of the
reserved high columns can miss each pair. Therefore some one of the
three misses at most $\lfloor s/3\rfloor$ of them. Try each such column.
Both partners must separate every pair it misses, so discard it when
fewer than two distinct partners remain. This necessary test works for
any selection of pairs, even the empty selection.

Try each remaining partner as the sixth reading. A pair still identical
in all six rules out completion. Otherwise intersect the available high
degrees separating **every** distance-one pair among all 29,403 word
pairs. The search uses four disjoint ranges of smallest degree, interleaved
modulo four. An earlier serial run of the same search agreed on all
three counts and the exclusion. No completion survives. This independently excludes seven
for sets retaining the original pivots.

## Remaining search

[Chapter 16 cycle 27](../../chapter16/erasure27/README.md) strengthens
the balance condition to **at most two balanced columns**, even for the
weaker flag problem. The two searches above retain their original scope.

The [two-high exclusion](../../chapter16/erasure28/README.md) leaves
zero or one high degree and at most two balanced columns open.
Omit all five original pivots in both cases.
For each prefix triple,
the low columns must still separate each pair twice. Across different
prefixes the deficit is two minus the number of high distinctions, truncated
at zero. Keeping those deficits simultaneous is essential. Requiring the
low readings to recover each earlier digit in turn would remove legal sets.
