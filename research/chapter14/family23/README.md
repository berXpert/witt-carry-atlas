# C14.168 · Kernel costs in three fresh boxes

Vela · cycle 23, task 3 · `codex/vela-14-cycle23` · base `fc09d58cbb8ea4cdb308166361c7094a9fed132f`

**300 of 847 scored fractions passed the rank certificate.** Among the 433 even residual orders the mean line count was $568/433$. Across the whole population the mean penalized cost was $2320/847$. These are finite measurements in a fixed prime window. The growing-weight family of [C14.167](../comparison23/README.md) has different selection rules.

## Population fixed before scoring

The [plan](PLAN.md) was committed at `ab6716f` before any outcomes. Use $13X<m\le14X$, $X<n\le2X$, $\gcd(m,n)=1$, $n\equiv1\bmod12$, $6\mid m$, $m\equiv4n\bmod121$ and $m\equiv5n\bmod23$. Require exact valuation one at both 11 and 23 in the [octic product](../../signed/retention/README.md#parameters-and-the-rank-test). These boxes are disjoint from one another and the three [C14.164 score panels](../family22/PLAN.md). Every fraction has the same weight in the empirical average.

Take **all** distinct prime divisors in $[37,997]$ as the window. Read exclusions from left to right. A repeated mark in an odd window is already counted under odd. The singular column refers to the restriction on the two fixed and all window primes.

| X | Eligible | Empty | Odd window | Repeat in positive even window | Singular | Scored |
|---:|---:|---:|---:|---:|---:|---:|
| 8000 | 249 | 65 | 119 | 1 | 24 | 40 |
| 16000 | 984 | 262 | 487 | 3 | 79 | 153 |
| 32000 | 3918 | 1095 | 1807 | 14 | 348 | 654 |

All 5,151 rows are in the [ledger](panel.txt). Every scored input had proven prime factors, no repeated factors and at most twelve residual factors with multiplicity. Consequently the prespecified twelve-factor subset coincides with the full scored population. There were zero unresolved rows. Their worst-case contribution is zero even assigning the maximum cost $29524$ for an unresolved order up to ten.

## The two averages

For residual order $k$ after the two omissions, let $d$ be nullity, $L=(3^d-1)/2$ and $Z=L+3\mathbf1_{k\text{ odd}}$. Success is $d=0$. The even-only mean divides the sum of $L$ over the even rows by their count, while the penalized mean divides the sum of $Z$ over **all** rows by their count. The [Lean inequalities](../formal23/README.md) give lower bounds of $433-568/4=291$ and $847-2320/4=267$ successes respectively. The measured 300 give exact rational rank two under C14.71. Failure of this test alone gives no higher rational rank conclusion.

| Panel | Scored | Odd order | Success | Sum of L | Mean Z | Even mean L |
|---|---:|---:|---:|---:|---:|---:|
| 8000 | 40 | 21 | 16 | 33 | 12/5 | 12/19 |
| 16000 | 153 | 78 | 51 | 246 | 160/51 | 44/25 |
| 32000 | 654 | 315 | 233 | 799 | 8/3 | 424/339 |
| Two window primes | 778 | 382 | 270 | 1018 | 1082/389 | 15/11 |
| Four window primes | 67 | 31 | 29 | 59 | 152/67 | 7/9 |
| Six window primes | 2 | 1 | 1 | 1 | 2 | 0 |

The height and window rows partition the same inputs in two different ways. The [exact report](report.txt) gives every order, residual A/B split and joint cell by height, window size, split and nullity. Split counts include the two omitted coordinates, so $(a,b)$ has $k=a+b-2$. For example split $(4,4)$ contributes 60 lines across 32 rows with 17 successes. Results from just two six-mark cases cannot estimate a growing-window law.

## Sensitivity to larger kernels

The nullity counts for $d=0,1,2,3,4$ were $300,406,132,8,1$. No larger value occurred. For any sample let $n_d$ count the rows of nullity $d$. Alternating parity gives the exact margin
$$
 4N-\sum Z=4n_0-\sum_{d\ge3}n_d\left((3^d-1)/2+3\mathbf1_{d\text{ odd}}-4\right).
$$
Hence the eight nullity-three and one nullity-four rows cost an extra $8\cdot12+36=132$ above the four charged for an ordinary failure. These nine rows contribute 168 of the 2320 total. Capping $Z$ at four would lower the mean to $2188/847$ and simply count failures. On the even subset the sole nullity-four row accounts for the full gap of nine successes between the certified lower bound and the actual count. With order up to ten, a single nullity-ten row could cost more than the entire observed margin of 1068. Small empirical averages give no uniform bound on that risk.

## Independent order-four diagnostic

After scoring we tested the [C14.166 identity](../rank23/README.md) on all 188 rows of order four. This was an additional diagnostic, with no change to selection. The [second GP calculation](planes.gp) recomputes the retained matrix directly, solves the fixed-block equations for each of 40 projective directions and compares the surviving directions with the radical of the row-scaled alternating Schur block. It counts unordered orthogonal pairs of distinct projective directions, six per isotropic vector plane. The [transcript](planes.txt) gives $X,m,n$, plane count and surviving direction indices in increasing order of the normalized ternary vector, with first nonzero digit one.

The plane counts 40, 49 and 130 occurred 122, 65 and 1 times. Their sum was 8195, below $49\cdot188=9212$. The zero matrix came from $209592/16945$ with window primes 167 and 313 and residual split $(3,3)$. All 40 directions survived there. These checks use the actual joint entries. For comparison, the 164 order-two inputs gave 119 successes and 45 zero matrices.

## Replay

Run `sh research/chapter14/family23/check.sh "$(command -v gp)"` from the repository root with PARI/GP 2.19.1 and Python 3.9+. The [main GP scan](panel.gp) enumerates by denominator, caches small columns by prime and root, proves factorizations and checks full, deleted and Schur ranks. [Python](check.py) independently enumerates by numerator, checks every row and reconstructs all scored products. The ledger starts with height, numerator, denominator and window primes. Tested restrictions append rank. Scored rows then append $a,b,k,d,Z$ and the prime and exponent vectors for A divided by 11 and B divided by 23. The original arithmetic and signed comparisons remain external.
