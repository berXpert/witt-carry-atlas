# A seven-set needs five unbalanced readings

Cycle 27 · Base `456295d1c7ca135166308ba400f5cccdb7696c4f`.
Exhaustive exclusions for five ternary digits, leading zeros included,
distinct predetermined degrees and one known erasure. For either the
unequal-child-order flag **or the whole word**, every successful
seven-set must satisfy both conditions.

* At least five degrees are low, in 1 through 484.
* At least five columns are unbalanced on the 243 words. Equivalently
  at most two have exactly 81 occurrences of each symbol.

The conditions can overlap. In particular at least three of the
five original balanced pivots must be discarded. This strengthens
the [word restrictions](../../chapter15/minima/five.md) and extends
both restrictions to the flag. The minima still lie in **7–8**.
Deleting any one of 716, 712, 696, 644, 484, 473, 638, 688 leaves
243 distinct rows. All eight are balanced. That successful eight-set
and the tempting approach of keeping three pivots cannot give seven
by a single deletion or by replacing only the other positions.

## Common test

Each opposite-label pair must differ twice. This is necessary and
sufficient for flag protection, and necessary for identity. There
are 13,502 such pairs. The [six-reading result](../erasure26/README.md)
excludes constant slots, since deleting one leaves all distances
unchanged. The only constants in 1 through 716 are 485, 647 and 701.
Degree zero and all higher slots beyond 716 are constant too.

For any five chosen readings each remaining zero-distance pair must
be distinguished by **both** additions. Intersect the masks of degrees
hitting those pairs. Try each surviving sixth degree and require a
larger seventh degree in that same mask which hits every pair still
at distance one. The programs fail with a witness if any exists.
Both use increasing order within each reserved group. Different choices
of the reserved group can test the same set multiple times.

## Three high degrees

[seven.cpp](seven.cpp) reserves three degrees above 484. None can hit
the 86 opposite-label pairs with equal first four digits. The other
four degrees $a<b<c<d$ therefore have at least two lows, and each
of those pairs has to be hit once by $a,b,c$ and twice by $a,b,c,d$.
Test every such quadruple. Take the smallest reserved degree as
the fifth reading. Only unused nonconstant highs are eligible as
partners. The sixth and seventh need not exceed $d$.

[Counts](seven.txt) give the shard, surviving quadruples with two,
three and four lows respectively, five-reading choices with nonempty
partner mask, and sixth-degree trials. The three quadruple counts
sum across shards to 964,656, 5,009,112 and 18,342,758. The first
two agree with the 36 qualifying low pairs times $\binom{232}{2}$
and the 21,591 qualifying low triples times 232. These intermediate
counts include constant high degrees. No seventh survives.

## Three balanced degrees

[three.cpp](three.cpp) reserves each triple among 58 balanced degrees.
Choose the other four as $d<e<f<g$ with no balance restriction.
The five readings in the common test are the triple plus $d,e$.
The partner mask starts strictly above $e$, omitting the reserved
triple, and removes each $f$ before testing $g$. A pair tied on the
first four and hit by $e$ counts as a single, as does a pair hit once
on the first four and missed by $e$.

[Counts](three.txt) give the shard, four-reading choices, five-reading
choices and five-reading choices with nonempty mask. Across 21,910,952
four-reading choices and 7,790,478,248 five-reading choices, 32,531,879
masks are nonempty. None yields a solution. This leaves the joint search
over at most two highs and at most two balanced readings. The first
case to try is two highs, where all five low readings must protect
every one of the 86 pairs.

## Replay

Use Bash, Python 3 and C++17 with assertions enabled. Shard by the
zero-based index of the first degree in the first group modulo four.
The loops can also be run in parallel with separate output per shard.

```bash
set -eo pipefail
D=research/chapter16/erasure27
T=$(mktemp -d)
python3 -B research/audits/chapters15-17/hexagon.py --rows > "$T/rows"
for x in seven three; do
  c++ -std=c++17 -O3 "$D/$x.cpp" -o "$T/$x"
  for i in 0 1 2 3; do "$T/$x" "$i" 4 < "$T/rows"; done | diff -u "$D/$x.txt" -
done
```
