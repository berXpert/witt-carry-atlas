# 16.75 · The full tradeoff between wire cost and erasures

Use the [binary pivot model](../capacity/README.md). Keep all pivots,
allow distinct informative degrees and choose the output site freely.
An augmented vector is produced before any known erasures. The
[complete tables](frontier.txt) give every improvement at four through
ten bits, with the omitted informative degrees for each winning set.
Take base-two logs of the products for wire cost.

| Bits | Product budget | Maximum readings | Maximum erasures |
|---:|---:|---:|---:|
| 6 | 240 | 75 | 5 |
| 6 | 288 | 92 | 9 |
| 6 | 448 | 106 | 15 |
| 6 | 512 | 120 | 21 |
| 7 | 1,920 | 156 | 13 |
| 7 | 2,304 | 188 | 25 |
| 7 | 3,584 | 219 | 37 |
| 7 | 4,096 | 247 | 47 |

Both maxima are attained together. At six bits the winning sets are
44 and 47–120, then 24, 27, 30 and 32–120, then 14 and 16–120,
then all 120. The first jump costs log₂(6/5), about 0.263. A budget
of 384 buys no improvement over 288. At ten bits, the first step
takes us from 1,081 readings and 25 erasures to 1,147 and 55.

## Why a small enumeration suffices

Write the input as $(u,v,b)$, with $s=\lceil m/2\rceil$ bits in u,
$t=m-1-s$ in v, and final bit b. Use the cut notation of the
[two-cut reduction](../binarycuts/README.md). For every measured length
the pivots alone have $S_j\ge2^j$ before s and $R_j\ge2^{m-j}$ from
s onward. These lower bounds persist under additions. The opposite
ranks cannot exceed these respective counts, so site s is optimal
for **every** pivot superset, possibly tied.

Let V be the span of the last-bit derivatives as functions of v,
taking all prefixes u and all selected degrees. It contains 1 by the
last pivot. For each $0\le i\le t$, let $V_i$ be the span obtained
by fixing the first i bits of v in every possible way. Then
$$
S_{s+i}=2^{t-i}+\dim V_i.
$$
Indeed the pivot rows span every function independent of b, as well
as b itself by triangularity and saturation. Modulo that space of
b-independent functions the final-bit difference is an isomorphism
onto the derivative span. Earlier prefix ranks are already full.

For fixed V add **every** degree whose derivative rows belong to V.
This cannot increase any cut rank at s or decrease minimum distance.
Thus every candidate is dominated by its enlargement. We enumerate
all attainable V by starting with the constants and adjoining the
entire derivative space of one degree at a time. Quotient out constants
by subtracting the value at zero. Canonical binary elimination removes
duplicates. The last-bit identity gives these rows directly from the
preceding level. The ten-bit search needs only 141 spaces. For each
enlargement we check all pairs of words. The smaller [six-bit audit](sites.py)
also checks all 16 possible subspaces of the three-dimensional
quotient, with direct rank elimination at each site.

## The minimum cost of h derivative dimensions

Put $h=\dim V$. Splitting a function into two restrictions is injective,
so $\dim V_i\ge\lceil h/2^i\rceil$. Under the rank hypotheses above,
the product therefore satisfies
$$
P(h)\ \ge\ 2^{s(s-1)/2}
\prod_{i=0}^{t}\left(2^{t-i}+\left\lceil h/2^i\right\rceil\right).
$$
This lower bound is attained for every integer $1\le h\le2^t$.
For the proof use the [scheduled minor argument](../independence14/README.md).
Order square-free monomials by binary index, first digit least significant.
At the preceding level the first $2^s h$ scheduled coefficients span
exactly the corresponding initial segment of monomials. The leading-loss
formula excludes later monomials and gives nonzero diagonal entries.
Use these **same degrees at the current level**, alongside the pivots.
Their derivatives are the preceding coefficients. They are informative
because none of those derivatives is identically zero.

The initial segment consists of all u monomials times the first h
monomials in v. Fixing u and spanning therefore yields exactly the
first h in v. Fixing i further bits shifts each binary monomial index
right by i, or kills the monomial. Taking the fixed bits all one
realizes every surviving index. The dimension is exactly
$\lceil h/2^i\rceil$ simultaneously at every cut. This proves
attainment as a written argument conditional on the stated cut ranks
and the earlier high-degree theorem.

## What remains conjectural

Take **all** degrees whose derivative uses only those first h monomials
in v. These sets are nested. At each of the 44 steps across lengths
four through ten this rule recovers the optimizer found by the full
search, for both size and erasure tolerance. [Independent transform](flag.py)
checks this using the subset Möbius transform. Its [output](flag.txt)
lists length, h, excluded count and symmetric difference with the
enumerated winner. Every difference is zero.

The dimension argument alone does not prove these enlargements contain
the most degrees or have the best distance at all lengths. The question
is whether a different space can admit more degrees or protect the
closest pair better on a longer word.
