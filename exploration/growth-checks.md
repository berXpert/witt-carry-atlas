# Checking the growth inequalities at bounded scale and arbitrary length

[Paper argument](growth.md) · [Graph](../ternary/orders/README.md) · [Backward comparison](../ternary/pairs/tail/comparison.md) · [Handling unbounded zero gaps](../ternary/pairs/tail/precision.md)

**Finite computational result, outside Lean.** With the previously constructed graph and row-comparison algorithms, every ternary prefix $w$ with $Q(w)\le108$, of any length, satisfies
$$
2d(wabc)\le9Q(w)-6
$$
for all 27 triples. There are exact equalities, for example `202020202` followed by `111` has $Q=64$ and $d=285$. This is a gap of three degrees from 288. The unrestricted additive bound is a new conjecture.

The [earlier graph check](internal-powers.md) gives $G_2$ for $Q\le81$. The [paper reduction](growth.md) together with the earlier exceptional-zero study also gives $G_2$ for $Q<252$. The computation below only needs the earlier graph check for its application to internal powers.

## Consequence for the tracked powers

Take a unit source at prefix $v$ with $2s$ digits after the unit, $s\ge2$, and first possible degree $M=3^{s+1}d(v)$. The suffix starting at the unit has $2s+1$ digits. Apply $G_2$ to its first $s-1$ pairs and the strengthened triple bound at the end. For $M\le486$ the starting scale of the last triple is at most
$$
3^{s-1}Q(v)\le 2M/9\le108.
$$
Every earlier pair therefore needs $G_2$ only up to scale 36, by induction from $Q(v)\le 2d(v)$. Thus $d(w)\le M-3$. For the initial source $x_0=1$ the first digit gives $Q\le4$, then $s-2$ pairs precede the triple. This gives $d(w)\le2\cdot3^s-3$ when $4\cdot3^{s-2}\le108$, covering even the initial source $M=729$. This last observation does not cover every interior source of that degree.

This study concerns the selected even-row scalar terms in the unrolled recurrence. Other terms can supply the same degrees. The missing-power conjecture for all exponents remains open.

## What the computation covers

The [graph audit](growth_checks.py) decorates a vertex with the incoming scale, since a zero needs its predecessor's order. At a unit use the minimum first order of the two unit children. At a zero take twice the minimum of the first orders before and after the zero. Overflow 244 is sufficient to decide the scale cutoff. At $Q\le108$ there are 23,976 triples of decorated states and digits. Of these, 21,576 have an exact terminal label and 2,400 require extra work.

The [reverse pass](growth_reverse.cpp) deliberately enumerates incoming edges separately, so duplicate decorated states can contribute more than once. It also checks the empty prefix separately. Every scale in range is even. In each overflow case, keep the threshold $9Q/2$ and trace all possible predecessors of the four fixed digits (the incoming edge and the triple). At each earlier vertex either proceed through all incoming edges or discharge the branch as follows.

1. The existing `target.hpp` test compares the suffix with the stationary row using the bounds in [comparison.md](../ternary/pairs/tail/comparison.md). Accept a product only when both labels are exact and the certified order has the required gap. A product exceeding the required bound cannot justify pruning. The maximum traversal depth is reported, and hitting the safety guard aborts the program.
2. When the earlier vertex has order one, every prefix there consists only of zeros. This also follows by checking the two order-one vertices and their incoming edges in the graph. Keep the suffix after this cut. If several cuts produce the same suffix, keep the smallest threshold. Testing every possible leading gap then covers even gaps that were absent from a particular path.

The [direct pass](growth_direct.cpp) uses the degree-540 rows from the earlier seven-unit study, with the comparison argument for a parameter of order one. The suffixes are stored in a trie. For each leaf compute its first response on the stationary input, pull the required precision backward, and obtain a sufficient leading-zero length. The root vertex is 1367 and its zero child 1358 is fixed by zero. Hence the earlier `prepare` routine can use the lower bound from the two possible starts. The stationary calculation covers every gap at and above its threshold. Shorter gaps are computed separately from actual rows. A failed order test or unresolved overflow aborts. The counts below include one stationary test per suffix.

| Quantity | $Q\le80$ | $Q\le108$ |
|---|---:|---:|
| Incoming-edge triples with exact final label | 35,500 | 43,941 |
| Incoming-edge triples with overflow | 356 | 6,414 |
| Reverse visits | 56,604 | 1,737,570 |
| Certified products | 1,038 | 25,556 |
| Smallest product gap | 6 | 6 |
| Maximum reverse depth in digits | 32 | 56 |
| Distinct suffixes for the direct pass | 9,760 | 316,152 |
| Largest sufficient leading gap | 55 | 91 |
| Direct and stationary tests | 58,810 | 4,915,412 |
| Minimum direct gap | 3 | 3 |

The larger direct run used a diagnostic that accumulated the minimum gap and rejected a nonpositive gap. It returned 3. The committed driver enforces the full three-degree margin on every row. The stricter driver was also run at 80. The larger reverse stream was reproduced byte for byte with the committed reverse algorithm.

## Independent bounded-length checks

The [Python audit](growth_checks.py) also reads the integer-ghost stream from the earlier twelve-digit experiment. It tests the two scale transitions, the exact equality conditions, the minimum triple gap and the sign rule at a tie before `0bb`. These tests are independent of the graph labels. The small scalar comparison is checked separately through index 10.

| Two appended digits, $u$ any unit | Equality | Strictly smaller |
|---|---:|---:|
| $uu$ | 118,096 | 0 |
| $0u$ | 5,680 | 53,368 |
| $u0$ | 2,548 | 56,500 |
| $00$ | 0 | 29,524 |

There were 265,716 two-digit tests through length eleven and 797,148 three-digit tests through length twelve. The minimum three-degree gap occurred 130 times. Of these, 35 ended in `111`, 35 in `222` and 10 in each of the other six unit-only triples. Counts include leading zeros. The largest ratio $d(wabc)/Q(w)$ in this stream was $285/64$.

## Reproduction

Run the following from the repository root on Linux with Python 3 and GNU C++17. Keep assertions enabled and run the two C++ stages in the indicated directory. The full pass can take several minutes. The smaller check uses 80 in place of 108.

```sh
set -eu
python3 exploration/growth_checks.py
(
  cd ternary/pairs/seven
  ulimit -s 131072
  cmp automaton.txt proof/automaton.txt
  cmp automaton.txt ../../orders/automaton.txt
  g++ -O3 -std=c++17 ../../../exploration/growth_reverse.cpp -o /tmp/growth_reverse
  g++ -O3 -std=c++17 ../../../exploration/growth_direct.cpp -o /tmp/growth_direct
  /tmp/growth_reverse 108 > /tmp/growth-input
  /tmp/growth_direct < /tmp/growth-input
)
```

For the independent word sweep, reuse the stream from [the earlier experiment](internal-powers.md#reproduction), or generate it using GMP.

```sh
g++ -O3 -std=c++17 exploration/power_tree.cpp -lgmp -o /tmp/power_tree
/tmp/power_tree 12 7 > /tmp/powers12
python3 exploration/growth_checks.py /tmp/powers12
python3 check.py
```
