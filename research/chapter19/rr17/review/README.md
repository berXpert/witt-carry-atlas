# RR17 · Independent audit of 1,944 realizations

Base `584f7419e95935c8ea97d8a0756a4c6651a942cf`,
[forecast](../forecast.md) `0131a65`. The [checker](check.py) reads only
the [RR8 image](../../rr8/image/rows.txt), the [RR14 table](../../rr14/allocations.txt)
and a file of consecutive triples of weighted rows ordered 100, 010, 001.
It reconstructs all labels from the points and weights.

For every triple it checks image membership, distinct sites within
each row, unit weights, the three pairing vectors and the joint split
of 14 grid and 23 residual sites. The thirteen grid costs identify the
allocation. The absent equal-sign groups determine $\kappa$. For each
$h=w/x$ in order 0, 1, 2 the opposite-sign group of size three gives
the sign $x$. These data recover the [RR16 pattern](../../rr16/groups/README.md).

For each group compute the common intercept $p-u d$ with
$d=e_{U_{27}}-e_{V_{27}}$. The ten groups are ordered lexicographically
by $(x,s,w)$ with trits 0, 1, 2. Use $U_{18}$ for groups with $s=-x$
and $w\ne0$, and $U_{27}+V_{27}$ otherwise. The audit checks on all
twelve ordinary residual groups that these trits distinguish their
three lines, even when the intercept itself is outside the image.
A repeated pattern and line choice fails the check.

## All cubic moments

Each site contributes a vector of 5,456 monomial values reduced
modulo three, including the constant, squares and cubes. Iterating
over the variables in order, append all monomials ending in the
current variable, in ascending degree. This permits repetitions and
enumerates each monomial once by its last index. Packing one value
per byte allows exact integer multiplication by each weight and
addition across the row. A byte holds at most $37\cdot 2\cdot 2=148$,
so there is no carry between monomials. Every byte must reduce to
zero modulo three.

All **31,819,392** sums vanished. The [output](expected.txt) gives
27 distinct selections for each of 72 patterns. Its digest covers the
sorted keys, one per line with a final newline, using single spaces
between allocation ID, omission trit, three signs and ten line trits.
This is a finite verification of realizability. Exhaustiveness depends
on the separate necessity argument.

Run from this directory with a temporary file for the generated rows.

```sh
set -eo pipefail
rows=$(mktemp)
trap 'rm -f "$rows"' EXIT
python3 -B ../construct.py > "$rows"
python3 -B check.py "$rows" | diff -u expected.txt -
```
