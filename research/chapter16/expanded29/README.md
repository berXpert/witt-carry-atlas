# Adding roots removes the signed rank advantage

Cycle 29 · Base `3ab0fc8c66effa88267fb48eab5a14f7fac682cc`.
Conditional on the [transfer rule](../balance/proof.md), with finite
[rank calculations](results.txt) and [sampled endpoints](endpoints.txt).

Keep the [generated stems at fifteen](../descendants28/README.md)
and add every root $u0b$ where $u$ ends in a unit, $x=d(u)$,
$h=e(u)$, $3h>4x$ and $h\ne2x$. Here $u$ has length thirteen,
$b$ is a unit and leading zeros are included. Append $k\ge1$
blocks, each a zero and a unit, to these parents. No other roots
enter the population. Compare the larger of the two orders
on a word with its value on the digitwise negative. The raw flag
$R$ compares orders directly, $N$ first divides by stem depth, and
$T=2N-R$. Take ternary scalar indicators, zero elsewhere.

| At seventeen | Raw pairs | Normalized pairs | Cut ten $(R,N,T)$ | Cut eleven $(R,N,T)$ |
|---|---:|---:|---|---|
| Original | 502 | 326 | 16, 15, 17 | 13, 11, 13 |
| Enlarged | 822 | 566 | 17, 16, 17 | 12, 11, 12 |

Cut ten still separates raw and normalized ranks, but the signed
combination now ties the larger one. These cut-ten ranks persist
at every later generation. Adding points **lowers** the raw rank
at cut eleven at seventeen.

## Counting the extra paths

By the [zero-before-last calculation](../roots/README.md#zero-before-the-last-unit)
the new parent has depth $2x$, delayed digit $b$, delayed order
$r=\min(3h,6x)$ and $f=g=8x+r$. Thus only the pair $(x,r)$ matters
for transfer. The [checker](check.py) reads every length-thirteen
word in the earlier atlas. It checks that the parent test is
invariant under negation. Of 208,491 eligible pairs of prefixes,
80 have unequal $(x,r)$ across orientations. Both choices of $b$
and both orientations give 320 parent words to retain. All omitted
parents agree under every further block. The classes below count
prefix pairs before choosing $b$.

| Class | Condition | Pairs | Effect |
|---|---|---:|---|
| A | $h<2x$, equal depths, unequal $h$ | 60 | Both gaps |
| B | $h<2x$, unequal depths | 12 | Raw only |
| C | $h>2x$, unequal depths | 8 | Raw only |

In class A both first extensions carry the gap because the two
parent orders coincide on each individual word. Thereafter exactly
one unit retains it on each path, as in [Cycle 28](../descendants28/README.md#four-prescribed-paths-and-one-free-choice).
This adds $60\cdot2\cdot2=240$ pairs of each kind. In B and C,
$r/x$ agrees under negation in every case checked. The orders
therefore scale with depth on both extensions forever, adding
$20\cdot2\cdot 2^k$ raw pairs and no normalized pairs. Adding the
previous counts gives
$$
 |R|/2=558+132\cdot 2^k,\qquad |N|/2=566.
$$
For cut ten treat the seventeen-digit panel as the new starting
point. Three or more additional blocks give the same five
independent suffix indicators as before, four prescribed paths
and the full suffix set. Replacing them with labels preserves
the ranks. Direct calculations for lengths 17, 19, 21 and 23
therefore cover all generations.

## Which parents change the ranks?

The eight combinations of whole classes show that A alone controls
the change at cut ten, and C alone controls the change at cut eleven
at length seventeen. Adding **any one** of the 80 batches separately
raises the signed rank at ten to 19 and the raw rank to 18.
Each batch consists of both signs on both orientations of one
prefix pair. Single additions fail to predict the effect of their union.

The output lists class choices in A, B, C order and then the two
rank triples. Each generation lists the cut, ranks of $R,N,T$,
column union dimension and row union dimension. For direct integer
checks take the lexicographically first prefix pair per class.
Check all twelve parents and both extensions of each. The endpoint
ledger records the word, depth, both child orders, F and G orders
and exclusive cutoff, eight times depth rounded up to a multiple
of 4,096. This sample checks the endpoint calculation separately
from transfer.

## Replay

Use Bash, Python 3.10+, C++17, GMP and assertions. From the root,
set the atlas directory as in the [length-thirteen replay](../census13/README.md#replay).
Adjust local GMP paths if needed.

```bash
set -eo pipefail
D=research/chapter16/expanded29
T=$(mktemp -d)
python3 -B "$D/check.py" "$A/atlas13" | diff -u "$D/results.txt" -
c++ -O3 -std=c++17 "$D/../fifteen/measure.cpp" -lgmpxx -lgmp -o "$T/measure"
python3 -B "$D/check.py" "$A/atlas13" "$T/measure" | diff -u "$D/endpoints.txt" -
```
