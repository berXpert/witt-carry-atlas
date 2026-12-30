# A protected seven-set must replace every original pivot

Cycle 29 · Base `3ab0fc8c66effa88267fb48eab5a14f7fac682cc`. [Search](pivot.cpp) · [Counts](results.txt)

Take all 243 ternary words of length five. Read seven distinct
predetermined degrees and lose one known answer. For the flag of
unequal child orders, any two words with opposite labels must differ
on at least two of the seven readings. The same necessity holds for
word recovery. **Neither task can use even one of the five original
pivots** $484,644,696,712,716$ within such a seven-set. This is a
finite exhaustive exclusion. The [minimum](../../chapter15/minima/five.md)
for each problem is still seven or eight.

## Which cases are left?

A constant column would leave six readings protecting the flag,
already excluded. Degree zero and degrees above 716 are constant.
[Cycle 28](../erasure28/README.md) shows that at least six of the
seven degrees lie in $1,\ldots,484$. Thus the remaining search
can use either seven degrees below 484 or six below 484 and a
single degree above 484 outside the original pivots. At most two
of the seven can be [balanced](../erasure27/README.md).

## Exhaustion with one prescribed degree

Fix a pivot and order the other degrees $a<b<c<d<f<g$.
For a high pivot all six other degrees are at most 484. For pivot
484 at least five other degrees are at most 483. In either case
$d\le482$. Enumerate all $\binom{482}{4}=2{,}221{,}046{,}360$
quadruples. For a high pivot allow completions through 484.
For pivot 484 allow completions through 716, skipping the pivot,
even when both final degrees are high. This enlarges the search.

Start with the 13,502 opposite pairs. For each pair store the mask
of degrees separating it. Sort the pairs with those tied on the
pivot first. To complete a quadruple, intersect the masks for all
pairs still tied after the five readings, restricting to eligible
degrees greater than $d$. Both $f$ and $g$ must belong to this
intersection. For each surviving $f$, restrict to larger $g$ and
intersect with the masks of all pairs originally hit exactly once
by the five readings that $f$ also misses. Every surviving $g$
would work for the flag. The program stops on any witness.
No pivot admitted a completion. The search uses no balance test.

## Replay

From the root with Bash and C++17, assertions enabled, run

```sh
set -eo pipefail
D=research/chapter16/pivots29
T=$(mktemp -d)
python3 -B research/audits/chapters15-17/hexagon.py --rows > "$T/rows"
c++ -O3 -march=native -std=c++17 "$D/pivot.cpp" -o "$T/pivot"
for p in 484 644 696 712 716; do
    "$T/pivot" "$p" 0 1 < "$T/rows"
done | diff -u "$D/results.txt" -
```

Columns give pivot, shard, number of opposite pairs tied on the
pivot, quadruples, nonempty intersections and choices of $f$ tried.
For parallel runs the final arguments are a zero-based shard index
and the number of shards. The shard index is the remainder of
$a-1$ modulo the number of shards. Sum the last three counts.
