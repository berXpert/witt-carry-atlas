# 16.81 · Comparing bases with the same wire model

Use n input sites, one movable numeric output with a leading constant,
ordinary distinct informative degrees, unit spacing and arithmetic over
the corresponding prime field. Counts include the pivots. Protection
against known erasures is the minimum pair distance minus one.
A product P means a cost of log₂(P). The symbol count and the wire
cost are separate. One ternary reading has three possible values.

| Digits | Binary product | Binary pool | Losses | Ternary product | Ternary pool | Losses |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 2 | 4 | 0 | 2 | 12 | 3 |
| 3 | 4 | 10 | 1 | 6 | 46 | 15 |
| 4 | 12 | 19 | 3 | 24 | 104 | 19 |
| 5 | 48 | 42 | 5 | 216 | 319 | 51 |

Each price is the pivot minimum. Among tied sites the table takes
the largest compatible pool. At three ternary digits, sites 1 and 2
both have product six but their capacities are 14 and 46. At five
ternary digits the right endpoint admits only twelve degrees at its
own pivot cost and cannot protect against a single erasure there.
[Fixed-site checks](results.txt) list base, length, site, product,
capacity, erasures and number of informative degrees.

## Allowing replacement

In the [right-endpoint experiment](../alternative/README.md) without
a leading constant, the canonical ternary degrees could be improved
at two and four digits. Here **every valid set of exactly n readings
ties at its best site**, for both bases through five digits. This
includes all 330 ternary four-sets. The two changes to the model
are made together, so this comparison does not isolate their individual
effects. The [search](replace.py) recursively requires each partial
transcript to be uniform, necessary because exactly n readings must
be bijective. The [results](replace.txt) give base, length, valid count,
pivot and minimum products, optimal count, one example and its sites.

## More budget

For ternary lengths two through five, [all improvements](final.txt)
admit nested simultaneous winners for maximum degree count and
maximum erasure tolerance with pivots retained. For four digits the
six product budgets are 24, 30, 36, 63, 72 and 81. They allow
19, 28, 45, 60, 78 and 86 losses respectively. At five digits the
budgets scale by nine and protection rises from 51 to 289. The
output lists excluded informative degrees. This does not assert a
ternary monomial rule or an all-length extension.

[Enumeration](trade.py) uses the two cuts adjacent to a site. Adding
a reading is free there exactly when both sets of restricted vectors
are already in the corresponding spans. Restricting those vectors
further proves preservation at every more distant cut. Thus closing
a set under both inclusions preserves cost and can only help distance.
Enumerate pairs of spaces by starting with the pivot pair and adding
each degree type once, keeping distinct reduced bases. For each pair
test the full closure, and check winning products independently with
the [all-sites procedure](baseline.py).

Let s be the ceiling of n/2. The pivot ranks printed in final.txt
force sites earlier than s or later than s+1 to be weakly dominated
by moving inward, as the competing rank is bounded by its input-side
dimension. Site s+1 can be skipped once its prefix rank at cut s
reaches the suffix count. Site s is then at least as good, including
after any further additions. A site whose pivot cost already exceeds
the full input-count bound at s can also be skipped. The remaining
pairs exhaust the relevant budgets.

## 16.82 · Returning to the full tensor

[Window test](windows.py) asks a different question. How short a
consecutive degree interval preserves all linear combinations of the
response rows? Use the original coefficients, without augmentation.
The [results](windows.txt) give base, length, full rank, minimum width,
first and last degree, and number of shortest intervals.

| Digits | Binary shortest interval | Ternary shortest interval |
|---:|---|---|
| 1 | 1–3 | 2–4 |
| 2 | 1–5 | 2–13 |
| 3 | 1–8 | 2–28 |
| 4 | 1–17 | 2–82 |
| 5 | 1–32 | 2–245 |

All ten intervals are unique in the measured range. For example the
five-digit ternary response needs 244 consecutive columns to retain
rank 243. The scan inserts columns by increasing degree. At a pivot
collision keep the vector with the newer label and pass the reduced
older vector onward. For each possible left endpoint the span of
vectors bearing labels at or above it is preserved by that operation.
They have distinct leading positions after insertion, so the smallest
retained label of a full basis gives the latest admissible start for
each right endpoint. Dense elimination checks every reported winner
and excludes every interval one shorter through four digits.
