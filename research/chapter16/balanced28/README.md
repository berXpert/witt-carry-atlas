# Balanced suffixes at eleven and twelve digits

Astra Researcher · Cycle 28 · Base `a1c86cb4ac6fd8a155f387da746fe0c1adb42bba`.

**The last reading supplies 90 independent balanced columns at both
lengths**, even after quotienting by the baseline of [Cycle 27](../suffix27/README.md).
At ten digits there were twenty dimensions of dependence. Reordering
the suffix positions by **any** nonidentity permutation separates
that kernel from itself. The [swap analysis](pairs.md) explains this
test and gives an equivalent form of C16.55 using simultaneous
symmetric and antisymmetric pairs.

The large tables use [randomized arithmetic verification](scan.md).
The linear algebra on the supplied trits is exact. These are finite
computations and written arguments. C16.47 and C16.55 remain open.

## Balanced columns

At cut $j=5$ let $x$ be the integer represented by the first five
ternary digits. Set $X_n=0$. For $i>5$, interpolate $f_i$ at
$X_i=0$ in the intervening digits. Write $U_i(e)$ for its column at
exponent string $e$, and $D_i$ for the all-square column.
Use $V=\langle1,f_1,\ldots,f_5,D_6,\ldots,D_n\rangle$.
The constant is available by triangularity. Each type counts the
occurrences of zero, one and two in $e$. Balanced means the three
counts differ by at most one.

| $n$ | $\dim V$ | Balanced types of $U_n$ | Gains per type | Union gain | Minor size | Determinant mod 3 |
|---:|---:|:--|:--|---:|---:|---:|
| 11 | 12 | 221, 212, 122 | 30, 30, 30 | 90 | 102 | 2 |
| 12 | 13 | 222 | 90 | 90 | 103 | 2 |

Every other type except the already included all-square column also
has full column rank when tested individually. That gives 20 types
in total at eleven and 27 at twelve. The individual tests do not
assert independence of the union of all types.

Each [saved row](balanced.txt) contains length, prefix index,
baseline in the displayed order and balanced columns by the order
of types above, then lexicographically by exponent string.
[Output](swaps.txt) specifies which rows to omit for each square
minor. Full column rank after restricting to these rows implies full
column rank on all prefixes.

A failed shortcut illustrates why extra rows matter. For length
eleven the first 102 prefixes give rank 100 and the first 105 give
101. The unique remaining relation up to scale is printed in the
output. Its values on $x=162,163,164$ are $2,1,1$. These suffice
to rule out that dependency. Individual types already had full rank
on the first 105 rows.

## Keeping five suffix variables

Use all 243 prefixes. At eleven keep digits 6 through 10. At twelve
set digit 6 to zero and keep digits 7 through 11, thus taking zero
as the first suffix exponent. In each case include the constant, all
earlier readings with all their available intervening columns, and
the last all-square column on these five variables. The resulting
dimensions are 128 and 129. Adding the 90 balanced columns
on the five variables adds 90 dimensions in each case.
The twelve-digit statement only uses earlier columns on the same
slice.

To compare lengths in one prefix space, shrink each preceding
family to the constant, the readings before the first varying digit
and one all-square column for each subsequent reading. The joint
dimension of the two baselines is 23. The two 90-column
families together add 180. This checks for dependence after
inserting a zero digit.

## Central cuts

The [extraction output](results.txt) records the following witnesses.

| Length | Last alone before supplement | Left rank | Left minor determinant | Right rank | Right minor determinant |
|---:|---:|---:|---:|---:|---:|
| 11 | 242 | 243 | 1 | 128 | 2 |
| 12 | 242 | 243 | 1 | 371 | 1 |

At cut five take all 243 prefix rows. Column 0 is constant, then
columns 1 through 243 evaluate the last reading on the five digits
above, then columns 244 through 324 evaluate the penultimate reading
on the first four of those digits. In both blocks the reading's own
digit is zero and intervening words are in numeric order. A constant
column is available from the last reading by varying $X_n$.

At eleven this tests the **entire last scalar**. Its rank is 242.
Together with [the seven-digit case](../central/README.md#left-test),
this rules out relying on full last-scalar rank at every length.
The checker records the unique prefix-row relation up to scale.
It also gives the corresponding relation on the twelve-digit zero
slice. Both have nonzero value on the first penultimate column.

At twelve the last reading on the zero slice falls short by one.
A separate scalar minor keeps columns 0 through 243 as candidates
and uses nine additional candidates 244 through 252, now all from
the last reading. Set $X_6=1$ and take the first nine words for
$X_7,\ldots,X_{11}$. The first extra candidate gives zero
on the relation, while the second gives two. This raises the rank to
243, with determinant 1 on the selected columns.

At cut six take all columns of the [generator family](../middle/reduction.md).
Use the constant, the first six readings, then readings 7 through $n$,
with their own and later digits zero and intervening words in numeric
order. The reported row indices are the actual six-digit words in
base three, printed as decimal integers. We use 729 candidate rows
at eleven and 459 at twelve. Thus both equalities needed by
[adjacent-cut propagation](../propagate/README.md) are witnessed.
Conditionally on these numeric tables, the inferred ranks including
the output are

| Length | Ranks | Unit-spaced line cost in bits |
|---:|:--|---:|
| 11 | 3, 9, 27, 81, 243, 128, 48, 22, 14, 12, 11 | 51.670581 |
| 12 | 3, 9, 27, 81, 243, 371, 129, 49, 23, 15, 13, 12 | 60.651505 |

## Checks and replay

Quick check with Python 3.9+ from the repository root. This redoes
the ranks, kernel intersections, signed pair tests and balanced
minor determinants on the saved columns.

```bash
D=research/chapter16/balanced28
python3 -B "$D/swaps.py" | diff -u "$D/swaps.txt" -
```

The full run regenerates the columns and central witnesses. The
[driver](jobs.py) selects $X_n=0$ throughout. Through eleven it
enumerates all $3^{n-1}$ remaining words. For twelve it enumerates
all suffixes for $0\le x<108$ and fixes $X_6=0$ for $108\le x<243$.
This gives 78,732 and 32,805 words respectively.
The scalar supplement takes the additional nine words with $X_6=1$
for each of the latter 135 prefixes, totaling 1,215 more words. The [checker](extract.py)
checks distinct outputs, observed triangular slopes, every
interpolation by substitution, and the ranks and determinants.
Each table digest covers the ASCII digit lines with final newlines.

Use Bash, C++17, GMP and enabled assertions. The faster compilation
uses Apple Accelerate. Adjust the two Homebrew paths as needed.
For an all-integer replay, substitute `-DEXACT` for `-framework Accelerate`.
The all-integer mode is substantially slower.

```bash
set -eo pipefail
D=research/chapter16/balanced28
T=$(mktemp -d)
c++ -O3 -march=native -std=c++17 "$D/scan.cpp" \
  -I/opt/homebrew/include -L/opt/homebrew/lib -lgmpxx -lgmp \
  -framework Accelerate -o "$T/scan"
python3 -B "$D/jobs.py" "$T/scan" "$T" 9
python3 -B "$D/extract.py" "$T" | diff -u "$D/results.txt" -
diff -u "$D/balanced.txt" "$T/balanced.txt"
```

The recorded tables through ten come from the [earlier GMP run](../suffix27/README.md#checks)
by retaining each first line in a block of three. The new scanner
in both modes matched those inputs through eight. The all-integer
mode also agreed on the following half-open intervals of word
indices, using sorted intervals in one invocation per length.

```bash
c++ -O3 -std=c++17 "$D/scan.cpp" -DEXACT \
  -I/opt/homebrew/include -L/opt/homebrew/lib -lgmpxx -lgmp -o "$T/exact"
"$T/exact" 10 0 3 19680 19683 | diff -u <(sed -n '1,3p;19681,19683p' "$T/table10") -
"$T/exact" 11 0 3 39366 39369 | diff -u <(sed -n '1,3p;39367,39369p' "$T/table11") -
"$T/exact" 12 0 3 34992 34995 69984 69987 | \
  diff -u <(sed -n '1,3p;34993,34995p;69985,69987p' "$T/table12") -
```

The recorded large runs used a different partition of the same
indices, splitting length eleven first at word 25,515 and then
running nine equal parts for the remainder. Their arithmetic checks
covered 591,872 full FFT products. The largest reported discrepancy
from the nearest integer was 0.000106811523. Under the stated assumptions,
the bound for an undetected rounding error is below $2.83\times10^{-19}$. The exact-mode spot checks
share the recurrence. No full all-integer replay at eleven or
twelve is claimed.
