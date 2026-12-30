# Length fifteen · Equal cut ranks can hide different spaces

Cycle 27 base `456295d1c7ca135166308ba400f5cccdb7696c4f`.
[Output](results.txt) · [Measured words](ledger.txt) · [Short-window proof](short.md)

**Every predicted discrepancy passed direct measurement.** The
[forecast](../census13/README.md#longer-controls-and-projections)
gave 410 raw gap pairs and 326 normalized pairs among generated
stems. Both scalar flags attain the same fourteen internal ranks.
A separate [root calculation](short.md) excludes all 661,036
short-window ties at length fifteen from being high. [Cycle 29](../converse29/README.md) subsequently
settled the ordinary and zero-boundary cases. These pair counts
are now complete among high stems at length fifteen.

## Predictions and observations

Take the 491,562 unit-ending ties at length thirteen and append
zero and either unit. Each resulting stem $s$ has depth $m$.
Write $b$ for the digit giving the greater immediate child order.
Read $f$ at $s0(-b)(-b)$ and $g$ at $s0bb0$. Compare the larger
order $H$ to the corresponding order on the digitwise negative
word. A raw gap compares $H$ and a normalized gap compares $H/m$.
Count a negated pair once and mark both words in the scalar tensor.

The [driver](direct.py) reconstructs the two orders for every
parent by the [cycle 26 algorithm](../census13/check.py). The
delayed signs in each negated pair are opposite. Keep both
extensions and both orientations whenever the parents differ
in depth, delayed child order, $f$ or $g$. This gives 252 parent
pairs. All remaining parents have equal inputs to the [transfer
rule](../balance/proof.md), hence produce no gaps under that rule.
This last deduction uses the paper result.

For the selected 1,008 words the [integer calculation](measure.cpp)
checks the depth, the tie, both child orders and both response
orders directly. It infers the delayed sign from the two measured
children. The [ledger](ledger.txt) lists every word in digit
order with those orders. All 820 predicted raw-gap words and all
188 selected negative controls agree with transfer. Thus the
following table is a direct test of 504 pairs. Extending it to
every generated discrepancy uses the coverage argument above.

| Pair type | Raw gaps | Normalized gaps | Controls |
|---|---:|---:|---:|
| Same depth, high F | 159 | 159 | 47 |
| Same depth, high G | 159 | 159 | 47 |
| Different depths, high F | 46 | 4 | 0 |
| Different depths, high G | 46 | 4 | 0 |

All 159 same-depth high G gaps pass child reversal. All other
measured raw gaps fail it. The following parent pairs passed
reversal at thirteen and had neither order high. Both extensions
of every row now have a gap. Starting only from reversal failures
and already high parents would lose all eight pairs.

| Parent representative | High order | High order on negative |
|---|---:|---:|
| `1221110210122` | 14,112 | 14,114 |
| `1221110210211` | 14,112 | 14,114 |
| `1221110220122` | 14,157 | 14,112 |
| `1221110220211` | 14,157 | 14,112 |

## Where the different spaces occur

Let $R,N$ be the two scalar indicators on all fifteen-digit words,
zero outside the specified generated discrepancies. Put $D=R-N$.
The 84 extra pairs occur in $R$ alone. At each internal cut the
prefix is the row index and the suffix the column index.
Over the ternary field the ranks are

| Tensor | Cuts one to fourteen |
|---|---|
| $R$ and $N$ | 2,2,2,4,6,10,13,15,20,13,8,4,2,2 |
| $D$ | 2,2,2,4,4,6,8,5,3,2,3,1,1,1 |

For cuts **one through nine** the prefix spaces (column spans)
of $R,N$ agree. For cuts **ten through fourteen** the suffix
spaces (row spans) agree. On the other side in each case the
span of the union increases dimension by exactly the rank of $D$.
The check appends a tag to the two sets of suffixes to measure the
rank of $[R\ N]$, and reverses all words to measure the other side.

Consequently $N+uD$ has the common rank for **every** field scalar
$u$, including the untested weight $-1$. For example, in the first
nine cuts the columns of $D$ belong to the column span of $N$.
The row spans of $D$ and $N$ intersect trivially by the measured
dimension increase. Therefore a left relation on $N+uD$ for
$u\ne0$ must annihilate $N$ and $D$ separately. Conversely
each left relation on $N$ already annihilates $D$. Transpose
this argument for the last five cuts. The two flags agree in
[unit-line cost](../cost/README.md#why-the-cost-on-a-line-is-exact)
even though which side changes depends on the cut.

## Replay

Use the same `atlas1` through `atlas13` files as the
[previous run](../census13/README.md#replay), Bash, C++17, GMP
and Python 3.10+ with assertions enabled. From the repository root

```bash
JOBS=4 bash research/chapter16/fifteen/replay.sh "$T"
```

Set `PYTHON` or `CXX` to select a different interpreter or compiler.
On Apple Silicon with Homebrew GMP use
`CPATH=/opt/homebrew/include` and `LIBRARY_PATH=/opt/homebrew/lib`.
The replay regenerates and compares both the ledger and the output.

The companion has length nineteen. The initial recurrence uses
moduli through $3^{21}$, so the scanner uses 64-bit unsigned
residues and differences. Every input coefficient to a cube is
below $3^{20}<2^{32}$ and the stored length is at most 32,768.
Thus the sum of products in each coefficient is strictly below
$2^{126}$ and the 128-bit slot bound is safe. Cycle 28 also checks
the [wider input bounds](../descendants28/README.md#direct-checks-and-replay)
needed for length seventeen before each nonzero cube. The recurrence
follows [the original scanner](../ancestry/scan.cpp) and shares
its arithmetic method.

The direct endpoint mode rounds $8m$ up to a multiple of 64 for
an exclusive cutoff, ranging from 4,544 to 23,360. Every endpoint
must have a witnessed nonzero coefficient. The maximum measured
order is 21,385. The [prefix scan](precursor.py) uses twice its
input depth and the [short-window scan](short.py) three times
stem depth, likewise rounded up. The latter reports $-1$ when
the required order $5m/2$ fails, even if the response is zero
through the cutoff. No inference about its exact later order
is needed.
