# Linear measurements for the five-unit decoder

Cycle 29 · base `e3e891459c6ff0aee17ff70e0726c35a382574c0` · [Forecast](prediction.md) `88bbd25` · [Results](expected.txt)

The [seven individual readings](../contact28/README.md) compress to
**five fixed ternary linear readings**. For first-hit prediction the
answer depends on whether the continuation is known to be eligible.

| Target | Minimum readings |
|---|---:|
| Identify the five units and whether there were initial zeros | 5 |
| Decide eligibility and return the hit whenever eligible | 5 |
| Return the hit given an eligible continuation | 4 |

These are finite research results in the word parameter. Read the
first response through absolute degree 33 after any initial zeros
and five units. Use the same map for every label and continuation.
Only the decoder gets the continuation. Independent of the readings,
the output lookup may be nonlinear.

## What the prediction means

Use the [8,192 paths](../contact28/compare.py) at N = 6,7,8, including
the paths that fail negative silence. A continuation consists of
the four units to reach nine followed by the N pairs, with its length
known. Eligibility means that this concatenation belongs to that
reverse-path domain. The output is the first nonnegative normalized
offset through 51 and its trit, or (52,0) for silence. This does
not predict later terms or replace the derivative proof.

[domain.py](domain.py) reads the 13 complete states through 33,
verifies the positive-zero prefixes agree and uses the cycle 28
first-hit stabilization to tabulate just z = 0,1. Each of the
64 labels gives 256 eligible continuations. These define 54
distinct partial functions with three different domains. A missing
entry differs from silence. In the promised version a missing
entry imposes no constraint.

## Explicit maps

Use input degrees 18,24,26,27,28,29,30,31,32,33 in that order.
All other entries through 33 are zero. Take the dot product with
each displayed row modulo three.

~~~text
Full label                         Promised hit
0 0 0 2 1 0 0 0 0 1                1 0 0 0 2 0 0 0 1 0
1 0 0 0 0 0 0 1 0 0                2 0 0 1 1 1 1 0 0 0
0 0 0 0 1 0 1 0 0 0                0 0 1 0 0 0 0 0 0 0
1 0 1 0 0 0 0 0 0 0                0 1 0 0 0 0 0 0 0 0
1 1 0 0 0 0 0 0 0 0
~~~

[decoder.py](decoder.py) builds the two inverse tables by enumeration.
For example, the vector (2,1,0,0,0,1,1,2,1,1) reads (1,1,1,2,0)
on the left and (0,0,0,1) on the right. Both give offset 6 and trit
2 on the continuation below.

~~~python
from decoder import build
full, promised = build()
word, positive, table = full[(1,1,1,2,0)]
assert word == '11111' and not positive
suffix = '11111211112111121222'
assert table[suffix] == promised[(0,0,0,1),suffix] == (6,2)
~~~

## Why fewer readings fail

For every pair of labels whose tables differ, forbid the kernel
of the map from containing their difference. In the promised case
use only pairs disagreeing on some common legal continuation.
These conditions are sufficient as well. Within any output fiber
and at any given continuation all required answers then coincide.
Normalize each forbidden difference to first nonzero trit one.
This gives 1,883 constraints for full tables and 620 for promised hits.

[search.cpp](search.cpp) assigns the ten output columns from right
to left. If a normalized difference starts at i, its later columns
are already assigned and exactly one choice for column i would
annihilate it. Exclude that choice. The remaining enumeration
identifies maps differing by invertible row operations. If the
assigned columns span the first k coordinate axes, try all vectors
of that span and, when possible, just the next basis vector.
Every outside vector can be sent to it by extending a basis while
fixing that span pointwise. Induction therefore covers all maps,
including dependent rows. Padding with zero rows includes every
smaller output dimension.

The search exhausts four rows for full tables and three for
promised hits without a solution. Full label recovery implies
full table recovery. This proves both five-reading lower bounds
from one search. For a successful search the output lists columns
with the first row in the least significant trit. The full table
witness can differ from the label witness. Node counts run from
zero through ten columns remaining. The direct lookup checks the
displayed maps on all 16,384 labelled continuations.

## Replay

Use Python 3.9+, C++17 and assertions enabled here.

~~~sh
set -eo pipefail
python3 -B decoder.py | diff -u expected.txt -
~~~
