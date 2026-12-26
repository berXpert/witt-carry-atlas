# 16.74 · The minimum for five known erasures

Base `0bd679ca31f6d7133ccf098f25177ccd6ec6448f`.
Use the [six-bit capacity model](../capacity/README.md). Within its
75 compatible degrees (44 and 47 through 120), **21 readings suffice
and 20 are impossible**. Retaining all pivots raises the minimum to
**22**. Both constructions have exactly the original minimum rank
product 240. Only the second minimum addresses all extensions of the
pivot set at unchanged optimal cost. We have not excluded other encoders
outside the compatible pool when the pivots can be replaced.

| Selection | Degrees |
|---|---|
| 21, replacement allowed | 44, 47, 51, 53, 54, 57, 60, 61, 63, 71, 75, 76, 79, 89, 92, 93, 101, 106, 109, 114, 120 |
| 22, pivots kept | 44, 47, 48, 51, 53, 54, 56, 57, 60, 61, 63, 68, 73, 74, 79, 82, 83, 94, 109, 116, 119, 120 |

Both augmented vectors have ranks (1,2,4,5,3,2,1) at site three.
Their products at the right endpoint are 563,200 and 612,352, versus
25,088 for the six pivots. Local operations and output length are
uncharged. A known erasure removes an output entry after computation.

## Why protection stops at five

The words 000000 and 000001 differ only at 44, 47, 51, 60, 61 and 63
in the pool. All six are mandatory for distance six. Erasing exactly
those six defeats even the full 75. The [witness test](witness.py)
checks all 2,016 pairs. The 21-reading set has 78 closest pairs and
the 22-reading set has 43. Every deletion of five entries therefore
preserves injectivity. These are illustrative optima, without a census
of all minimizers.

## Exclusion by integer inequalities

Split the remaining candidates into 12 optional low degrees below 64
and 57 high ones. The latter ignore the final bit. Of all 4,096 low
choices, exactly 1,408 give six separations on every sibling pair.
Fix one surviving choice and the required high pivots, if any.
For each of the 496 pairs of five-bit prefixes take the worst of
their four possible final-bit combinations. Subtract the separations
already achieved from six. Each remaining high reading contributes
the same distinction for all four combinations. Thus we need a
binary vector x with at most k ones and Zx at least d, where k is the
remaining budget and each row of Z records the available distinctions.

The [replay](bound.py) rejects an impossible row immediately. Otherwise
it seeks nonnegative integer weights w such that
$$
w^T d > \text{sum of the k largest entries of } w^T Z.
$$
Such a node is impossible by summing its constraints. SciPy proposes
weights via a continuous relaxation. Only the exact integer inequality
prunes a node. When it fails, branch on one column absent and present,
subtracting that column from the demand and one from the budget in
the second branch. All matrix products fit signed 64-bit arithmetic
since there are at most 496 rows, demand at most six and each weight
is checked to be at most 100 million. Positive residual demand with
a negative budget is rejected immediately. The solver's reported
optimum is never used as an exclusion.

## Replay

Use Python with NumPy and SciPy, assertions on. Run from this directory.

```sh
python3 witness.py | diff -u witnesses.txt -
OPENBLAS_NUM_THREADS=1 python3 bound.py
```

[Example traversal](bounds.txt) gives pivot flag, optional low count,
nodes, weighted exclusions and surviving low choices. Summing the
last column must give 1,408 for each flag. Search order and counts
can change with the LP solver. Completion without assertion failure
after both flags certifies both lower bounds. This is a computational
proof with replay, separate from the Lean work.

## Beyond five losses

The [complete cost comparison](frontier.md) includes all four
through ten bit tradeoffs, the rank formula and the nested sets.
Reproduce the tables with Python 3.10+ and NumPy from this directory.

```sh
python3 sites.py | diff -u sites.txt -
python3 frontier.py 10 | diff -u frontier.txt -
python3 flag.py | diff -u flag.txt -
```
