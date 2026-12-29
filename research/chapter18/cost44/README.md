# The first 59-unit screens

Cycle 44 · base `aa4beaabe64cc055009aa1544bc5db7357042913` ·
[Forecast](forecast.md) at `ec96a31`

For initial zeros followed by 59 units the alternating lower
bound remains **354166638747178 inclusive**. The counts below
precede the derivative tests. They do not prove sufficiency.

## Two different gates

The [six-slot recurrence](gates.cpp) extends the [earlier
calculation](../cost37/README.md) by one pair. It sums prefix
multiplicities, checking the last signs before merging equal
states. The [first three blocks](gates.txt) agree byte for
byte with the previous census. At 22 pairs we get

| Minus branch | Signed passes | Immediate stops | Still to test |
|---|---:|---:|---:|
| Delayed | 87240655176 | 58188936752 | 29051718424 |
| Opposite | 47476172874 | 47476172874 | 0 |
| Matching | 43621503248 | 29176634970 | 14444868278 |

The separate [plus count](plus.txt) at 21 pairs is **585924**.
[The implementation](plus.cpp) meets five pairs from the end,
with two bit masks per polynomial encoding trits one and two.
Start at $X_0=2,Y_0=1$ and double for sign reversal. Writing
$w=Y_0-p$, the forward positive slots obey
$$
 Y'_i=Y_i-pX_i,\quad X'_1=X_1+p-qw^2,\quad
 X'_{i+1}=X_{i+1}-pX_i+qwY'_i\quad(i\ge1).
$$
Invert in ascending slot order. Enumerate every final six-slot
key passing the [old plus condition](../cost38/filter.cpp)
for each candidate final sign P. In particular $Y_i=P X_i$
for $2\le i\le6$ and the required next sign is nonzero.
Undo five pairs and store the suffix and P at the resulting
key. Every earlier history selects exactly its compatible jobs
since the six slots evolve autonomously. Replay each job on the
full arrays and test the equality at **all** slots from two on.
Degree grows by at most one per pair, so 32 bits suffice.
At $w=0$ either q has identical action and contributes weight
two together, both forwards and backwards. The two controls
give 225112 and 358484 signed passes at 19 and 20 pairs.

## Restart depth and inherited exclusions

At depth d take $r=15-d$ ordinary steps. For a desired inclusive
offset $3^h$ with $5\le h\le5+r$, restart no later than row
$15+2(h-5)$, or earlier at the first i with $L_i\ge h$.
Indeed $L_i\ge5+i$ and [the order identity](../cost43/README.md)
excludes later ordinary errors strictly below $3^{L_i+1}$.
This bound is sharp for that particular certificate on abstract
ordinary rows. Starting at the delayed terminal with nonzero
first constant, choose $w=1$ whenever the current second
constant allows it, zero otherwise. The first constant never
vanishes, so $L_i=5+i$. Changing the second backward step to
$w=2$ instead gives a plateau if there is another step.
[Examples](depth.txt) show two profiles at d zero. They make
no claim of surviving the arithmetic gates. The restart also
requires accurate input data and a valid terminal comparison.

At $T=3^{19}$ the [four lower envelopes](../cost43/scale.py)
have exceptional right crossings $972T,324T,108T,972T$.
Use the same stripped delay identifications as in the
[scale comparison](../cost42/README.md#scale-comparison) and
[plus ledger](../cost36/ledger.md#independent-plus-comparison).
For the three distinct crossings in order, the relevant earlier
scales t are $T/3,T/9,T/27$. Each crossing equals $2916t$,
inside the large-delay region $l\ge2808t$ of the corresponding
[57](../cost42/README.md#scale-comparison),
[55](../cost36/ledger.md#inherited-precision) or
[53](../cost33/README.md#inherited-precision) unit argument.
Only $2916t+1$ survives there. Equivalently, for the plus
comparison divide the first crossing by three to test the
underlying delay. This checks the index shifts conditional on
those branch reductions and their earlier exclusions. The
[arithmetic replay](depth44.py) does not rederive the reductions.

For the next census use 16 descent entries (through sparse
slot 21), 64-bit caps, and retain pullback degrees through 20.
The [depth bound](../cost37/README.md#a-depth-bound-independent-of-the-census)
gives $K\le3^{19}$, so the integral nonlinear ties below twice
K need at most 19 positive indices. At r zero use the special
410 cutoff there. The proposed plus window through $3^{16}$
still requires a hit check. Neither census of actual hits is
included here.

## Replay

From here with Python 3.9+ and C++17, assertions enabled.

~~~sh
set -eo pipefail
d=$(mktemp -d)
python3 -B depth44.py | diff -u depth.txt -
c++ -O3 -std=c++17 gates.cpp -o "$d/gates"
"$d/gates" | diff -u gates.txt -
head -15 gates.txt | diff -u ../cost37/gates.txt -
c++ -O3 -std=c++17 plus.cpp -o "$d/plus"
"$d/plus" | diff -u plus.txt -
~~~
