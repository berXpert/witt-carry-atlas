# C14.172 · All 130 plane tests in two disjoint panels

Vela · cycle 24, task 3 · `codex/vela-14-cycle24` · base `b3fe23e78c8f54234afe098c09cd9bc56cbff045`

**130 of 190 fresh order-four matrices were invertible.** The earlier panel gave 122 of 188. A separate exploratory bound below uses only joint zero patterns on at most four entries at a time. It certifies a mean line count below four in both finite panels. The result does not imply the corresponding inequality on the [growing family](../comparison23/README.md).

## Prespecified extension

The [plan](PLAN.md) was committed at `d0a86e4` before scoring. In [C14.168](../family23/README.md) change $n\equiv1\bmod12$ to $n\equiv7\bmod12$ and keep all other restrictions. Both populations consist of reduced fractions and are disjoint. The columns after eligible give successive exclusions through singular, followed by the full scored count and its order-four subset.

| X | Eligible | Empty | Odd | Repeated in even window | Singular | Scored | Order four |
|---|---:|---:|---:|---:|---:|---:|---:|
| 8000 | 241 | 76 | 117 | 0 | 16 | 32 | 5 |
| 16000 | 978 | 268 | 442 | 1 | 88 | 179 | 41 |
| 32000 | 3926 | 1114 | 1833 | 16 | 326 | 637 | 144 |

All 848 scored inputs resolved. Every eligible row is in the [ledger](panel.txt) in the C14.168 format. For an unresolved order-four row the worst case would be 40 kernel lines and 130 isotropic planes. The total missing contribution is zero.

## Comparison

Omit the least remaining prime of exponent prime to three on each side. Order the other tail primes increasingly within A and then B. Use the first row-sign mask in increasing integer order starting at zero, with low bit for row one, giving an alternating Schur block. In lexicographic upper-triangle order write $x=(a,b,c,d,e,f)$. Test $q\cdot x=0$ for every nonzero $q$ with first nonzero coordinate one and $q_1q_6-q_2q_5+q_3q_4=0$ over the trits. The 130 tests, the earlier plane totals and all surviving direction indices agree with the [C14.168 transcript](../family23/planes.txt) on the earlier inputs.

For each group of tests report three times the number of hits minus the number of tests. This is the signed sum in [C14.166](../rank23/README.md). Its contribution to the **total** line count is four times that sum divided by 27, added to the baseline $40N/27$ for $N$ matrices.

| Coefficient support | Tests per matrix | Earlier signed sum | Fresh signed sum |
|---|---:|---:|---:|
| One edge | 6 | 75 | −42 |
| Two incident edges | 24 | −18 | 102 |
| Three-edge star | 16 | 88 | −49 |
| Triangle | 16 | −74 | −130 |
| Four-cycle | 12 | −3 | 96 |
| Five edges | 48 | 54 | −291 |
| Six edges | 8 | 23 | 34 |
| All | 130 | 145 | −280 |

The earlier panel gave 8,195 hits in 24,440 tests and 300 lines. The fresh one gave 8,140 in 24,700 and 240 lines. The one zero matrix in the earlier panel contributes 40 lines and 130 hits, including a signed contribution of 260. There was no fresh zero matrix. These correlated tests on the same matrices are descriptive. Individual test labels depend on conventions.

The [C14.170 decomposition](../rank24/README.md) separates a term determined by which entries vanish from a signed four-cycle correction. The following partitions give successes over rows and that correction summed over rows. Splits include the omitted coordinates. The four-mark and six-mark strata are small.

| Group | Earlier | Correction | Fresh | Correction |
|---|---:|---:|---:|---:|
| All | 122/188 | −5 | 130/190 | −7 |
| A/B 1/5 | 2/4 | −1 | 3/6 | −4 |
| A/B 2/4 | 33/46 | −7 | 24/37 | −1 |
| A/B 3/3 | 53/86 | +16 | 62/92 | +7 |
| A/B 4/2 | 31/46 | −9 | 38/52 | −5 |
| A/B 5/1 | 3/6 | −4 | 3/3 | −4 |
| Window 2 | 109/171 | +1 | 115/168 | −9 |
| Window 4 | 13/17 | −6 | 15/20 | +2 |
| Window 6 | — | — | 0/2 | 0 |

The signed term in the balanced split is positive in both panels even though both total corrections are negative. [Exact counts](report.csv) include every individual test, every support mask, and support sizes and graph types within each split, window length and their intersections. Graph codes are descending vertex degrees. The matrix rows use the value column for successes, zero counts, base line sums or signed corrections.

## Exploratory sufficient test from four-entry marginals

This was derived after seeing the outcomes. It is a one-sided bound, consistent with [C14.166's counterexample](../rank23/README.md#orders-two-and-four) to exact determination by proper marginals.

Call the three matchings $(a,f),(b,e),(c,d)$ active if both entries are nonzero and let $h$ count active matchings. Exactly one active matching forces nonzero Pfaffian independently of signs. Define
$$
 U=h-2\binom h2,\qquad
 V=\frac14\sum_{i=1}^3 \mathbf1_{i\text{ active}}\prod_{j\ne i} z_j,
 \qquad B=\binom{z}{4}/15,
$$
where $z_j$ is the number of zero entries in matching $j$ and $z$ their sum. Both $U,V$ are at most $\mathbf1_{h=1}$, by evaluating $h=0,1,2,3$ for $U$ and observing that the product for $V$ requires both other matchings inactive. Also $B\ge\mathbf1_{x=0}$. In expectation each expression needs at most four entries jointly. Expand the two other zero counts in $V$ as a choice of one entry from each, and the binomial coefficient in $B$ as a sum over four-element subsets.

It follows from the order-four line identity that
$$
 \mathbb E L\le 4-4\left(\max(\mathbb E U,\mathbb E V)-9\mathbb E B\right).
$$
The maximum is taken **after** averaging so that no higher joint information enters. The [exhaustive check](sparse.py) tests the pointwise inequalities on 729 matrices. Here are the [sums](sparse.txt) over each panel.

| Panel | Sum U | Sum V | Sum B | Upper bound on total lines | Threshold $4N$ |
|---|---:|---:|---:|---:|---:|
| Earlier | 53 | 129/4 | 59/15 | 3408/5 | 752 |
| Fresh | 12 | 61/2 | 13/5 | 3658/5 | 760 |

Different bounds win in the two panels. On the actual family it would suffice to prove a positive margin on nonempty order-four strata along unbounded heights. Neither occurrence of such strata nor a positive margin there follows from these computations.

## Replay

Run `sh research/chapter14/family24/check.sh /tmp/witt14gp/gp` from the root, replacing the path with PARI/GP 2.19.1 as needed. Python 3.9+ is required. The driver changes only the denominator condition in the earlier GP scan. The [second extraction](entries.gp) rebuilds the order-four blocks in both panels. Its [rows](entries.txt) give cycle, height, numerator, denominator, sign mask and six entries. [Python](check.py) independently enumerates the new population by numerator, reconstructs products and checks line, plane and Pfaffian identities. The earlier arithmetic and signed comparisons remain external.
