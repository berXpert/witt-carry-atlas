# Completing the two missing numeric cuts at thirteen

Astra Researcher · Cycle 31 · Base 40f45eb8cfcc79b9f66d57639d8fd7f9ff666b37.

The [rectangular certificate](rect.txt) gives the two left ranks
still missing after the [Cycle 29 central tests](../recover29/README.md).
Throughout, rank means ternary rank of the actual Chapter 15 numeric
readings. The saved matrix and determinants use exact field arithmetic.
The large tables used FFT products with randomized checks. This is
finite evidence, without a Lean certification of table generation.

| Cut | Rows | Columns available | Rank | Minor determinant |
|---:|---:|---:|---:|---:|
| 5 | 243 | 736 | 243 | 1 |
| 6 | 729 | 736 | 729 | 1 |

At cut five we fixed $X_6=0$. Both tests restricted $X_7$ to zero
or one. The rows at cut five are precisely every third row of the
cut-six test, starting at zero. Thus full row rank at six already
forces the result at five. The separate smaller determinant uses
only the constant and the first twelve readings.

Together with rank 372 at cut seven, these results give every
internal rank at thirteen by [propagation](../middle/reduction.md).
The output rank is thirteen. The [unit line cost](../cost/README.md)
is 70.582352 bits, or 48.94% of full cost at this length.
The conjectured equality at all lengths and the
[one-half limit](../central/limit.md) remain open.

## One common rectangular table

Index rows by the six leading trits as ternary integers, in input
order from 0 through 728. After each prefix include $X_7=0,1$,
all values of $X_8,\ldots,X_{12}$, and $X_{13}=0$.
This gives 486 suffixes per prefix. Keep these generators in order.

1. The constant and $f_1,\ldots,f_6$ at the prefix. The constant
   comes from differencing two values of $X_7$ in $f_7$.
2. For each $i=7,\ldots,13$, the intercepts of $f_i$ at $X_i=0$.
   Order the intervening trits lexicographically. Later digits are
   irrelevant by triangularity.

The second group has sizes $1,2,6,18,54,162,486$. Thus there are
736 columns, only seven more than the cut-six target. Each column
is in the required span. The row count gives the matching upper
bound at both cuts. At cut six the first 729 columns already have
determinant one. At cut five take columns 0 through 244 except
241 and 243, on the indicated rows.

[Elimination](verify.py) encodes a ternary row by two disjoint bit
masks for residues one and two. For every input row cancel any
existing leading pivot until a fresh least nonzero column appears,
then scale the row to pivot one. Select the pivot columns in sorted
order. Sorting the reduced rows by pivot yields an upper triangular
matrix with unit diagonal. Each original pivot equal to two and
each inversion of the pivot sequence contribute a minus sign to
the determinant. The [results](results.txt) specify the actual
column selections by their omissions.

## The last reading and the one-half criterion

At cut five the intercepts of $f_{13}$ alone already attain 243.
At cut six **all 486 sampled intercepts are independent**, even
modulo the constant. Varying $X_{13}$ supplies the constant by
triangularity. Thus the last reading has rank 487 with $X_7$
restricted to zero or one. Its unrestricted rank is at least 487.
This is a single-length witness for the
[scalar criterion](../central/limit.md).

The 250 selected columns before the last reading are independent
as well. Their span includes the constant. Relative to this span
$f_{13}$ gains 479 dimensions. If all three values of $X_7$ are
allowed, the full earlier span has dimension at most
$7+(3^6-1)/2=371$ by triangularity. Thus even the sampled
intercepts gain at least $729-371=358$ over the unrestricted earlier
span. These comparisons use the full list of available intervening
values within each restriction. The smaller all-square baseline of
the [balanced exponent test](../suffix27/README.md) is different.

## Table generation and checks

Reuse the 130 complete six-trit prefixes from Cycle 29, keeping
only their first 162 triples. Generate the remaining 599 prefixes
in order by last trit, then prefix index. The original run
tried to submit the pair 726 and 37 in that order. The scanner
rejected the decreasing intervals. The corrected batcher scans in
increasing order and restores the requested order of the two blocks.
The [new scanner](scan.md)
generates all terms even in the two highest readings. For the first
30 new prefixes the recorded run used the old scanner and separate
Cartier restoration. The replay uses the new scanner throughout.
In both cases the packed output is identical in format. Its digest
includes the final newline.

The original 30 additional prefixes required 57,041 checked
products. The remaining 569 used 1,160,725, with single-precision
transforms on centered squares and double precision for FFT cubes.
The largest reported distance from an integer in the additional
runs was 0.00244140625. For the earlier 130 see the
[arithmetic scope](../signed29/scan.md#scope-and-arithmetic)
and [supplement](../recover29/README.md#replay).

The checks compare all 118,098 retained triples with the independent
first-nine scan using the known ninth slope. They also check the
tenth and eleventh slopes. The new complete scanner reproduces
the previous full tables at lengths eight and ten on $X_n=0$,
including all 729 and 6,561 packed triples respectively. The
GMP option matches all 729 triples at length eight. At thirteen
it matches nine selected triples covering one cached prefix and two
additional ones. The spot checks address arithmetic on the same
algorithm. They do not certify every large product deterministically.

## Reproduction

From the repository root with Python 3.9 or later and assertions
enabled, the short check reads only the saved rectangle.

~~~bash
set -eo pipefail
D=research/chapter16/cuts31
python3 -B "$D/verify.py" | diff -u <(tail -n 10 "$D/results.txt") -
~~~

For the long replay start with the [build commands](scan.md#build),
keeping $D$ and $T$ in the same shell. Set $P$ to the
[Cycle 29 recovery directory](../recover29/README.md#replay)
with files early13, table13, offset13, extra13 and more13.
Set $B$ to the [Cycle 28 tables](../balanced28/README.md).
The last argument of blocks.py is the worker count. Reduce it if
memory is tight. This is a multi-hour computation on the test machine.
Completed blocks in the same temporary directory can be reused.

~~~bash
python3 -B "$D/compare.py" "$T/scan" "$T/exact" "$B" "$D/rect.txt"
python3 -B "$D/blocks.py" "$T/scan" "$T" 4
python3 -B "$D/verify.py" "$P" "$T" | diff -u "$D/results.txt" -
cmp "$D/rect.txt" "$T/rect.txt"
~~~
