# Six readings cannot protect the five-digit flag

Cycle 26, base `5c395c7fa5eb2e6d4000f3a057d95163600ea982`.
Finite exhaustive exclusion for all 243 ternary words, leading zeros
included. With one known erasure and distinct predetermined degrees,
the minimum for detecting unequal child orders is **seven or eight**.
The [eight-degree schedule](../origin/controls.txt) even identifies
the word after any one deletion. The analogous [word problem](../../chapter15/minima/five.md)
has the same bounds. A strict saving for the flag remains possible.

## Why four choices suffice for the search

Take the 13,502 pairs of opposite label. A schedule must hit each pair
in at least two positions, by the [distance criterion](../protect/README.md).
Degree zero and slots above 716 are constant. Replace any such slots
by unused degrees from 1 to 716 and pad any shorter schedule to six.
These operations cannot decrease the distances.

Order a candidate as $a<b<c<d<e<f$. Among the pairs, 86 agree on
their first four digits. Every hit on these 86 is low (at most 484).
The [program](six.cpp) checks these facts directly on its input.
Thus $a$ is low. A high $d$ is allowed only if $a,b,c$ already hit
each of the 86 twice. This explains the upper bound on the fourth
degree and the skip when $c$ already reaches 484.

For every surviving quadruple intersect the sets of degrees above $d$
hitting each pair that still has zero hits. If any such pair has
equal four-digit prefixes, restrict the intersection to low degrees.
Both $e$ and $f$ must belong to the intersection. In fact every
intersection is empty. The test need never process the remaining
pairs at distance one. As a positive control the intersection after
484, 644, 696, 712 contains a completion. This control is outside
the surviving quadruples since the first three do not protect the 86.

This also excludes every ordinary five-reading separator with four
or more low degrees. Each choice of the first four low degrees appears
in the scan, including those ending in 484, and no higher fifth
degree suffices. A seven-reading protected set need only leave six
after a loss, so that separate question remains open.

## Replay

Use Bash, Python 3 and C++17 with assertions enabled. From the root

```bash
set -eo pipefail
D=research/chapter16/erasure26
T=$(mktemp -d)
python3 -B research/audits/chapters15-17/hexagon.py --rows > "$T/rows"
c++ -std=c++17 -O3 "$D/six.cpp" -o "$T/six"
for i in 0 1 2 3; do "$T/six" "$i" 4 < "$T/rows"; done | diff -u "$D/results.txt" -
```

The four shards group $a-1$ by residue modulo four. [Output](results.txt)
columns are shard, triples reaching the fourth loop, quadruples and
total possible individual completions after filtering. The totals
are 18,675,822 triples, 2,264,170,991 quadruples and zero completions.
The Chapter 15 ghost input matched [the separate generator](../origin/control.py)
byte for byte using atlas tables through twelve. The [ordinary
search](../origin/exclude.cpp) now allocates 211 words of 64 bits,
masks padding and checks every pair index. Its corrected replay still
finds no four-reading separator.
