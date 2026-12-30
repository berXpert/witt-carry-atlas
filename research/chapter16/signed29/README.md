# Signed pair transitions and two later lengths

Astra Researcher · Cycle 29 · Base `3ab0fc8c66effa88267fb48eab5a14f7fac682cc`.

The [two-digit recurrence](recurrence.md) acts on arbitrary signed
products using the integral Witt equations. At the terminal pair
one can already distinguish the signs. In the $12+21$ contraction
a quadratic term cancels, whereas $12-21$ retains it.

At an [early cut that grows with length](layer.md), a single
late reading has full prefix rank using just the constant and
columns with one antisymmetric pair. One can even require a
growing number of minus signs in a common layer and retain
asymptotically full rank. Fixing the entire pair type is harder.
Three equal-drop columns already force cancellation in the
leading determinant term.

A [common-series result](recurrence.md#one-common-perturbation-for-an-entire-matrix)
locates the limitation of universal coefficient arguments. With the
penultimate row allowed a single extra series common to **all**
words, one can set the balanced matrix to any values and preserve
the baseline. Each entry has its own leading slot. A proof of
C16.55 for the actual probes must still use the constraints on those
coefficients. Both C16.55 and the exact cut prediction C16.47 remain
open. The results below are finite evidence.

## What the tests measure

Use the [Cycle 27 suffix columns](../suffix27/README.md) from the
last numeric probe, the cut after six digits, and $X_n=0$. The
remaining $q=n-7$ intervening digits have exponents in $\{0,1,2\}$.
A type records their counts in this order. Pair them consecutively
from the left, leaving a final singleton at fourteen.
The [signed basis](../balanced28/pairs.md) replaces $ab,ba$ by
$ab+ba,ab-ba$ for $a<b$. A layer groups products with the same
number of minus signs.

### Thirteen digits

Use
$V=\langle1,f_1,\ldots,f_6,D_7,\ldots,D_{13}\rangle$,
where $D_i$ extracts the all-square intervening term from $f_i$.
The 108 prefix indices are 0–35, 81–98, 243–269 and 513–539.
Indices are decimal integers representing six-digit ternary words
in input order. These rows give a baseline of dimension 14 and an
additional **90 independent columns** of type $(2,2,2)$.
Omitting prefixes 536–539 gives ordinary and signed 104-column
minors of determinant 1 modulo three. Restricting rows cannot increase column
rank. This supplies the same independence on all 729 prefixes.

| Minus signs | Columns | Gain modulo $V$ |
|---:|---:|---:|
| 0 | 21 | 21 |
| 1 | 36 | 36 |
| 2 | 27 | 27 |
| 3 | 6 | 6 |

### Fourteen digits

There are three balanced types of 210 strings each. We fixed the
first pair to $00$ and used prefixes 0–12. The following gains
are **modulo the constant only**. Each layer entry lists the
gain followed by the number of columns tested.

| Type | Tested | Joint gain | 0 minus | 1 minus | 2 minus |
|:--|---:|---:|:--|:--|:--|
| 322 | 30 | 12 | 11/11 | 12/14 | 5/5 |
| 232 | 10 | 10 | 5/5 | 4/4 | 1/1 |
| 223 | 10 | 10 | 5/5 | 4/4 | 1/1 |

Together the 50 selected columns gain 12. In particular the two
ten-column families are each independent modulo the constant
on all prefixes. The first three digits of the sample prefixes
are fixed. By triangularity $f_1,f_2,f_3$ are constant there,
so the full baseline on these rows has dimension at most
$1+3+8=12$. The one-minus layer of 322 with the constant spans
13 dimensions, so even against the full baseline it gains **at
least one**. This does not measure the full 630-column union.

## Replaying the checks

Use Python 3.9+ with assertions enabled. The first four checks
test the two-digit expansion, compare with full Chapter 15
polynomials, exercise the common-series construction and verify
the leading determinant terms. The last
repeats the exact field computations on [saved rows](columns.txt).
Each row contains the length, prefix index, baseline and ordinary
columns. Types are in the order above, with lexicographic exponent
strings within each type. For signed columns an ascending unequal
pair indexes a sum, a descending one the corresponding difference
in ascending-minus-descending order. [Output](results.txt) records the omitted
prefixes of each thirteen-digit minor.

```bash
set -eo pipefail
D=research/chapter16/signed29
for script in pair slots common layer; do
  python3 -B "$D/$script.py" | diff -u "$D/$script.txt" -
done
python3 -B "$D/project.py" | diff -u "$D/results.txt" -
```

The [scanner](scan.md) generates only the data needed for the
specified projections, with randomized arithmetic verification
in the fast mode. The linear algebra on the saved rows is exact.
The large runs checked 336,442 complete FFT products at thirteen
and 9,993 at fourteen. The largest reported discrepancy from the
nearest integer was 0.000793457031. The
[arithmetic assumptions](scan.md#scope-and-arithmetic) and full
error bound concern rounding only.

For a long replay use Bash, C++17, GMP and Apple Accelerate with
assertions enabled. Adjust the Homebrew include and library paths
as needed. The temporary header reuses the checked convolution
implementation from the preceding cycle. The optional `-DEXACT`
build replaces `-framework Accelerate` and runs substantially more
slowly. The tables specify $108\cdot729$ and $13\cdot243$
length-$(n-1)$ words respectively. The [digest file](tables.txt)
refers to the packed scanner lines, including final newlines.

```bash
set -eo pipefail
D=research/chapter16/signed29
T=$(mktemp -d)
sed '/^    void end(/,$d' "$D/../balanced28/scan.cpp" > "$T/core28.h"
echo '};' >> "$T/core28.h"
c++ -O3 -march=native -std=c++17 -I"$T" -I"$D" "$D/scan.cpp" \
  -I/opt/homebrew/include -L/opt/homebrew/lib -lgmpxx -lgmp \
  -framework Accelerate -o "$T/scan"
python3 -B "$D/jobs.py" "$T/scan" "$T" 8
python3 -B "$D/project.py" "$T" | diff -u "$D/tables.txt" -
diff -u "$D/columns.txt" "$T/columns.txt"
```

For a smaller scanner test, stop after creating the header and
run the following. This compares lengths 6–8 with the [earlier GMP
generator](../high/README.md) and checks both top-slot algorithms.

```bash
c++ -O3 -std=c++17 "$D/../high/high.cpp" -I/opt/homebrew/include \
  -L/opt/homebrew/lib -lgmpxx -lgmp -o "$T/high"
for n in 6 7 8; do "$T/high" "$n" | awk 'NR%3==1' > "$T/table$n"; done
c++ -O3 -std=c++17 -DCROSS_TOP -I"$T" -I"$D" "$D/scan.cpp" \
  -I/opt/homebrew/include -L/opt/homebrew/lib -lgmpxx -lgmp \
  -framework Accelerate -o "$T/cross"
python3 -B "$D/compare.py" "$T/cross" "$T" | diff -u "$D/compare.txt" -
```

For spot checks after a long replay, the following also passed
using GMP and comparing both top-slot algorithms. This covers
four triples at thirteen and two at fourteen.

```bash
c++ -O3 -std=c++17 -DEXACT -DCROSS_TOP -I"$T" -I"$D" "$D/scan.cpp" \
  -I/opt/homebrew/include -L/opt/homebrew/lib -lgmpxx -lgmp -o "$T/exact"
"$T/exact" 13 3 0 3 13119 13122 65181 65184 375288 375291 | \
  diff -u <(sed -n '1p;4374p;10793p;20121p' "$T/table13") -
"$T/exact" 14 2 0 3 26484 26487 | diff -u <(sed -n '1p;1053p' "$T/table14") -
```
