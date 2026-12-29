# Cycle 47 · Two ways past the row-19 boundary

Base 02c0e2987b8cc39ab805d637f542d2e7919d08d1 ·
[Forecasts](forecast.md) at e658af9 and a6f02c7.

Row 21 resolves **624 of 896** histories without initial zeros.
The other 272 retain a lower bound, as forecast. All 192 histories
at each positive representative stay silent through lattice
index 3644, including 675 positions beyond the first guard.

All tests concern the [59-unit comparison](../cost46/README.md).
The inclusive alternating value 354166638747178 remains a lower
bound. We retain the previous terminal equation and depth ledger.

## Direct restart

From the [896 histories](../cost46/remaining.txt) without initial
zeros take the 46 distinct prefixes of length 21. The
[integer ghosts](../cost43/ghost.cpp) go through degree 314928.
The [restart](restart.py) checks the eleven sparse pairs before
reading the two midpoint arrays at 177147 and 295245.
At this depth the [ordinary order identity](../cost43/README.md)
gives the inclusive first possible error at $19683\cdot3^u$,
where u is the smaller dilation order on the two columns. It
suffices to load both through relative offset 19683. At equality
add the leading trit from **every** later error tied there.
We test silence through the old cut wherever the intervals overlap
and retain the larger certified cut on failure to detect a hit.

[Counts](restart.txt) give depth, K, new test boundary, hit
(−1 for silence), trit and multiplicity. [Residuals](remaining.txt)
retain the input format with last inclusive silent offset.

## Three stages after twice K

For each of the [192 histories](../cost46/positive.txt) at each
of 402 positive representatives write $K=729\cdot3^h$.
Use $2K+3^{h-2}j$ for $0\le j<3645$. For a tied correction
at stage i and side c (zero for X, one for Y), the increment in
the [local square formula](../cost39/README.md#local-correction)
is $j/3^{3-i-c}$. Here $i+c\le3$. Hence the lattice includes
every possible hit. Untied errors and higher dilations begin
at least at $3K$. The first excluded cross term occurs at
$5K/9$ after the boundary, precisely index 3645.

[Collect the coefficients](post.py) on X,Y by pulling each
local reading back through up to two ordinary pairs. For
$T=Y+p\ell X$ the pair outputs before error are
$$
 X_{d/3}+p\ell X_d+qvT_d,\qquad T_{d/3}.
$$
Use zero at fractional indices. Keep the error on each output
as its own term. After collecting modulo three, each surviving
intermediate error starts no earlier than 2187. At equality
add its leading coefficient together with the local slot-two
square adjustments. The next term starts at or after
$2187\cdot5/3=3645$ by the [error list](../cost30/README.md#corrections-through-twice-the-first-cutoff).
These constant adjustments use normalized signs and acquire
the orientation factor s when added to raw inputs.

## Two joint cancellations

Use the [conservative row-13 reduction](../cost33/README.md#conservative-replay).
Treat A from 1059 as unknown. Let p,q be digits 14 and 15
in normalized signs and put $v=B_0-p$, $w=qv$.
Use x,y for the dilation polynomials on row 15. The direct
terms have input index $(13122+j)/3^{i-h+2}$ at power i.
The first unknown at $729+t$, $t\ge330$, enters the direct
terms with factor $p\ell((1+w)x_{h+1}+y_h)$, zero by
[the earlier test](../cost46/transport.py).

The old individual bounds for correction terms end just before
$j=2970$. Write a,b for the combined multipliers of
$X_{j/9},Y_{j/3}$ in those terms. At $j=9t$ the same unknown
can enter these and the shifted fourth power of
$U=B-pA^2$ in direct Y. The latter is $qU^3 U$ read at
$729+t$, giving multiplier $qvp\ell$. The joint factor is
$$
 p\ell\big((1+w)a+b+w y_h\big)=0 .
$$
The program checks this second identity per word. Other
correction reads are below the uncertainty. In these products
an unknown times a positive slot cannot enter since
$1059+486>1349$, the last index needed in the shifted first
output or cubed second input. Cubed factors of the unknown
itself have degree at least 3177 before any shift in the
row-13 variable. The [extended reducer](inputs.py) retains
row-15 arrays through offsets 620 and 1862 and the shifted
product through 1133. Use them together. Individual high
entries can depend on the chosen completion.

[Positive counts](post.txt) give h, first j (−1 for silence),
trit and number of histories over the representatives.
The first forecast about an earlier obstruction to the input
reduction failed. The second cancellation was identified after
the shorter replay and before extending the test.

## Overlap check

[Audit](audit.py) reuses the direct ghost records and independently
generated row-15 inputs for the 64 histories in both incoming
lists, using zero initial zeros. Compare the silent interval with
the direct first hit. [Counts](audit.txt) give h, direct boundary,
hit, coefficient and multiplicity. This checks consistency of the
input routes. Both methods share the terminal functional.

## Replay

Run here with Python 3.9+, C++17 and GMP. The degree-814 rows
can be reused. Keep direct records in sorted key order if
splitting the expensive ghost run.

~~~sh
set -eo pipefail
d=$(mktemp -d)
python3 -B ../scale13/rows.py "$d/rows"
python3 -B inputs.py "$d/rows" > "$d/inputs"
python3 -B post.py "$d/inputs" "$d/positive" | diff -u post.txt -
diff -u ../cost46/positive.txt "$d/positive"
c++ -O3 -std=c++17 ../cost43/ghost.cpp $(pkg-config --cflags --libs gmp) -o "$d/ghost"
cut -c1-21 ../cost46/remaining.txt | LC_ALL=C sort -u | "$d/ghost" > "$d/direct"
python3 -B restart.py "$d/direct" "$d/remaining" | diff -u restart.txt -
diff -u remaining.txt "$d/remaining"
python3 -B audit.py "$d/direct" "$d/inputs" | diff -u audit.txt -
~~~
