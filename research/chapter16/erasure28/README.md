# Five low readings cannot support two high ones

Cycle 28 · Base `a1c86cb4ac6fd8a155f387da746fe0c1adb42bba`.
Finite exhaustive search at five ternary digits with leading zeros,
distinct predetermined degrees and one known erasure. Each pair of
words with opposite unequal-child-order flags must differ in at least
two readings. Word recovery also requires this condition.

**Any protected seven-set for either problem needs at least six
readings in 1 through 484.** The [earlier searches](../erasure27/README.md)
already require at most two high degrees (above 484) and at most
two balanced columns. The present exclusion takes exactly two high
degrees and makes no restriction on balance. Both minima remain
seven or eight. In particular at most one of 716, 712, 696 and 644
can be retained. These bounds do not require that the low readings
recover the earlier digits in order.

## The five-low filter

Use the same [243-word input](../erasure26/README.md) with 13,502
opposite-label pairs. Constant slots are excluded by the six-reading
result. Degrees 485, 647 and 701 are constant, as are zero and all
degrees greater than 716. Order the five low degrees as $a<b<c<d<e$.
There are 86 opposite pairs with equal first four digits. The
[program](two.cpp) checks that they are precisely the pairs which
no high degree separates.

On these 86 pairs let $Z$ mean no hit and $L$ mean fewer than two
hits after the first three choices. Write $H_d$ for the pairs hit
by $d$. Both $d$ and $e$ must hit $Z$. Thus test $d$ only if
$Z\subseteq H_d$. For that $d$, the pairs requiring a hit by $e$
are exactly $Z\cup(L\setminus H_d)$. Each low quintuple enters
the next test once if and only if it protects the 86 pairs.

On all pairs tied after five low readings, both high readings must
differ. Intersect the masks of separating high degrees. The code
starts at the second 64-bit block since all first 64 pairs already
have two hits. Try each surviving degree $f$ and remove it and
earlier candidates from the intersection. Now intersect the
remaining mask with the separators of every pair at distance one
after six readings. A surviving $g$ would give a witness.

## Counts and replay

The [output](two.txt) gives the shard, four-low prefixes clearing
the first test with room for a fifth, five-low sets protecting the
86 pairs, nonempty high masks and choices of $f$ tested.
Of 906,362,784 four-low prefixes, the search obtained 14,434,986,403
five-low sets. Only 32,204 had a nonempty mask. Across 33,297 sixth
choices no seventh survived. A [second count](count.cpp) groups
the fifth degrees into 64-bit blocks, intersects their allowed masks
and counts set bits. Both shard totals agree on the four- and
five-reading counts. This cross-check shares the input and pair
criterion. It stops before testing any high degree.

From the root with Bash, Python 3 and C++17, assertions enabled,
split $a-1$ by parity. The shards may run independently.

```bash
set -eo pipefail
T=$(mktemp -d)
D=research/chapter16/erasure28
python3 -B research/audits/chapters15-17/hexagon.py --rows > "$T/rows"
c++ -O3 -std=c++17 "$D/two.cpp" -o "$T/two"
c++ -O3 -std=c++17 "$D/count.cpp" -o "$T/count"
"$T/count" < "$T/rows" | diff -u <(cut -d' ' -f1-3 "$D/two.txt") -
for i in 0 1; do "$T/two" "$i" 2 < "$T/rows"; done | diff -u "$D/two.txt" -
```

With one high degree left to test, a six-low block must already
separate all opposite-label pairs and protect the 86 twice. A
single common high degree must hit every remaining distance-one
pair. This provides a separate search target before the all-low case.
