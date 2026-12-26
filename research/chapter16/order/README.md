# 16.80 · Is there one best order for adding redundancy?

Base `3a31126d21fdeacbf748de06c4143bae92f3d7bc`. Binary words, ordinary
informative degrees, the original pivots retained, and a single movable
augmented output on the unit line. We compare two distinct constraints.

## More wire budget · add whole groups

The [exchange argument](../nested/README.md) certifies the nested
monomial construction at every wire budget from four to thirteen bits.
Among degree sets of a given derivative dimension it uniquely maximizes
size and distinguishes **each pair** at least as many times as any
competitor. The argument uses the elimination pivots of the derivative
functions. Replacing the largest included index with the smallest
missing one cannot reduce any pair's separation count under the
verified exchange inequalities. Uniform validity is open.

The [new tables](levels.txt) list length, derivative dimension h,
rank product, maximum readings and maximum known erasures. Every
pair is tested at every step. All 80 new steps are strict increases
in size and protection. Together with [cycle eighteen](../distance/frontier.md)
this gives 124 levels across ten lengths. The price is the log base
two of the product. Local computation and output width are uncharged.

| Bits | First pool | Losses | Second pool | Losses | Full pool | Losses |
|---:|---:|---:|---:|---:|---:|---:|
| 11 | 2,168 | 57 | 2,298 | 114 | 4,083 | 929 |
| 12 | 4,217 | 53 | 4,343 | 112 | 8,177 | 1,881 |
| 13 | 8,442 | 107 | 8,693 | 227 | 16,368 | 3,849 |

The [independent eleven-bit enumeration](results.txt) tests all
148 reachable derivative spans. It generates the current and previous
levels with packed ghosts, checks the flip identity and optimizes
placement using the pivot ranks. For each price interval it bounds
competitors' distances by the minimum over siblings. The proposed
pool attains that upper bound on **all** word pairs in the sense
that its minimum over all pairs equals the best sibling minimum.
Here the distance column precedes subtraction of one for erasures.
The separate [C++ calculation](lengths.cpp) uses the exchange study's
tables and counts pair differences cumulatively across the monomial
groups, with earlier middle digits least significant.

## More readings at fixed wire cost · a counterexample

Four bits suffice to rule out a single degree list whose initial
segments maximize protection at every reading count. The pivot set is
15, 22, 25, 26. It costs log₂(12) at site two. Exactly 19 degrees
including those pivots fit at this price, by the [capacity test](../capacity/README.md).

* One erasure requires six readings. The unique optimum adds **6, 17**.
* Two erasures require nine. Each of the six optima drops **17**.
  One adds **6, 10, 13, 19, 20** to the pivots.
* Three erasures require twelve readings. There are 15 optima.

The [direct check](four.py) tries all 32,768 subsets of the remaining
15 degrees and checks every distinct pair constraint. The [list](four.txt)
shows exactly what must change. A second example occurs at five bits
where the unique eight-set cannot extend to any of four optimal
eleven-sets. At six bits some chains survive through three erasures.

The [second search](search.cpp) increases the allowed additions until
the first success for each distance. At a node choose an unsatisfied
pair. If it still needs r hits among c available columns, reject when
c is less than r, force all when equal, and otherwise branch on the
first selected member, excluding earlier alternatives. This partitions
the completions without duplicates. The [output](chains.txt) has three
rows per length 4, 5 and 6. Columns give required distance, minimum
size, number of optima, how many extend some full chain from preceding
rows of that length, and an example optimum.

Thus the price thresholds support nested groups, while selecting
a few individual degrees from an affordable group is a different
optimization. No universal single-degree order exists even here.
