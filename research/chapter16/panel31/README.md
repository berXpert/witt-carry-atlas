# All 630 balanced columns at fourteen, on thirteen prefixes

Cycle 31 · Base `40f45eb8cfcc79b9f66d57639d8fd7f9ff666b37`.
[Projection](panel.py) · [Saved rows](panel.txt) · [Ranks](results.txt)

At the cut after digit six, **every two distinct balanced
columns are linearly independent modulo constants**. All 198,135
pairs pass already on the thirteen rows used in the
[earlier sample](../signed29/README.md#fourteen-digits).
Consequently this pairwise conclusion also holds on all 729 rows,
subject to the product checks below. A relation modulo the
constant on the full set would restrict to the same relation here.

The joint gain on these rows is twelve, the maximum possible.
This leaves open joint independence on the full set, as well
as independence modulo the larger [baseline](../suffix27/README.md).
The baseline in every measurement below consists of the constant only.

## Gains and their scope

Take the last intercept with $X_{14}=0$. The prefix index ranges
from decimal 0 to 12 in ternary, padded on the left to six digits. The
remaining seven trits are $X_7,\ldots,X_{13}$. Interpolate on
all their values. The columns are indexed by seven exponents
with counts of $0,1,2$ as shown. Each type has 210 columns.
The [signed basis](../balanced28/pairs.md) uses three consecutive
pairs starting at $X_7$ and a singleton at $X_{13}$. A descending
unequal pair indexes a difference in ascending-minus-descending
order. An ascending pair indexes a sum.

| Type | Ordinary gain | 0 minus of 51 | 1 minus of 90 | 2 minus of 57 | 3 minus of 12 |
|---|---:|---:|---:|---:|---:|
| (3,2,2) | 12 | 12 | 12 | 12 | 12 |
| (2,3,2) | 12 | 12 | 12 | 12 | 11 |
| (2,2,3) | 12 | 12 | 12 | 12 | 11 |

The twelve columns with three differences in the first type
are independent modulo constants. The two gains of eleven are
lower bounds for the full prefix space. The next rows should
test whether the two dependencies disappear.
Each of the 21 choices of two positions fixed at exponent zero
gives 50 ordinary columns, with joint gain twelve in every case.
The original 50 columns fixed just the first two positions.

## Why a fifth term matters

Use the [Cycle 29 scanner](../signed29/scan.md), mode 2, extending
the retained terms through lag five. Each balanced exponent string
has at most three zeros, so some position from $X_{10}$ to $X_{13}$
is active. The discarded contributions at $b\le9$ depend only on
the earlier digits and vanish on extraction. Lag five at $b=10$
must be allowed when the last three exponents are all zero.
The slot $h_{14}=3^{14}+2$ is prime to three, so the same
differentiated formula applies. The table contains shifted readings
and is suitable for these contractions only.

There are 28,431 suffix evaluations. The projection reproduces
all 650 earlier entries. A second evaluation of all 8,190 entries
used the tensor product of the three weight rows $(1,0,0)$,
$(0,-1,1)$ and $(-1,-1,-1)$ for exponents zero, one and two.
Three packed triples also matched exact GMP products with the
direct top cube check enabled.

The fast run checked 87,996 products with maximum reported
distance 0.000244140625 from an integer. The first prefix used
nine separate intervals of 243 words each. The replay groups it
in one process, changing the number of shared products.
The [randomized verification bounds](../signed29/scan.md#scope-and-arithmetic)
apply unchanged. The extra lag uses the existing square on
$Y_{10}$, and the direct comparison is run in exact mode only.
Rank computations on the saved rows are exact over the ternary field.

## Replay

From the root with assertions enabled, use Python 3.10+.
The saved rows contain a decimal prefix, SHA-256 of its 729 packed
lines with final newlines, then the 630 ordinary entries in the
type order above and lexicographic order within each type.

```bash
set -eo pipefail
D=research/chapter16
python3 -B "$D/panel31/panel.py" | diff -u "$D/panel31/results.txt" -
```

To regenerate, use Bash, C++17, GMP and Apple Accelerate. Adjust
the library paths and worker count for the host. The source change
below affects only the lag cutoff in `finish_row`. The first and
last triples of prefix zero and first triple of prefix twelve are
the three exact controls.

```bash
set -eo pipefail
D=research/chapter16
T=$(mktemp -d)
sed '/^    void end(/,$d' "$D/balanced28/scan.cpp" > "$T/core28.h"
echo '};' >> "$T/core28.h"
sed 's/j <= 4 &&/j <= 5 \&\&/' "$D/signed29/scan.cpp" > "$T/five.cpp"
flags=(-O3 -std=c++17 -I"$T" -I"$D/signed29" -I/opt/homebrew/include -L/opt/homebrew/lib)
c++ "${flags[@]}" -march=native "$T/five.cpp" -lgmpxx -lgmp -framework Accelerate -o "$T/scan"
python3 -B "$D/panel31/panel.py" "$T" 13 "$T/scan" 2
cmp "$T/panel.txt" "$D/panel31/panel.txt"
c++ "${flags[@]}" -DEXACT -DCROSS_TOP "$T/five.cpp" -lgmpxx -lgmp -o "$T/exact"
"$T/exact" 14 2 0 3 2184 2187 26244 26247 |
  diff -u <(head -1 "$T/p0"; tail -1 "$T/p0"; head -1 "$T/p12") -
```
