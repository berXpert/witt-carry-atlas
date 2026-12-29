# RR25 · Independent census and rank audit

Base `8d26ee916bb5d3e211b3650a6390351fcd10997d`. The [checker](check.py)
was prepared at `6f6f4d9`. The first transformed census ran after
the [forecast](../forecast.txt) freeze `3cffd0d`.
The audit shares the 56 RR5 silent
histories, depth and leading labels, and the integer ghost executable.
Generation and interpolation use no predicted rank or defect table.

## Exact substitution counts

Recompute the two raw series through absolute degrees 6615 and
10989. Check every omitted coefficient through these cuts vanishes.
Use orientations $e=1,2$ with head label $e^h L$, followed by the
elementary changes $t\mapsto t(1+c_k t^k)$ for $1\le k\le17$ with
all three choices at each step. Each k selects the next coefficient
of $f/(et)$ uniquely. Send a term at absolute degree n to $n+kr$
with multiplier $\binom nr c_k^r$ using the unmodified input for
that step. Every nonzero contribution lands on a retained offset.
Later parameters have no effect. For $k\ge18$ each positive offset
has first possible shift at least 54 by Frobenius. At zero the stride
is at least 2187, and at negative offset $-d$ the next possible offset
is at least $17d$ for $d\ge27$.

Keep complete states through the first five elementary changes.
Pool equal labeled jets, retaining their multiplicity. For residual
jets continue this procedure through step 17. For grid jets keep the
entries through offset 18 and the aligned sums $U_j+V_j$ for
$j=21,24,\ldots,54$. Move each upper V entry into U to obtain a
representative with zero V tail.

For each step from six through seventeen the checker verifies that
each representative maps back to its own compressed class. It also
checks that the image of each discarded direction has zero compression.
By linearity this proves closure for arbitrary tails. Through offset
$3+3k$ of V, the elementary change adds only $c_k V_3$ at that final
position, verified on the exact substitution matrix. Since $V_3$ is
nonzero on the grid, every parameter prefix produces every possible V
tail exactly once. Each class represents $3^{12}$ points at 54,
$3^{11}$ at 51 and $3^{10}$ at 48. Its multiplicity is the number of
trials giving **each** represented point.

## Projection checks

Dropping the last grid pair removes one independent trit per class.
Check that the compressed classes still have distinct parents. For
residual observations sum the multiplicities of all children and
divide by three because the final parameter acts trivially on the
shorter jet. The checker requires equal multiplicities among siblings.
Continue to offset 27 and compare every labeled multiplicity against
the [RR8 census](../../rr8/image/README.md).

After the first run we added checks on every parent against the
[carry predictions](../carry/README.md). The appended grid sum is
zero at 48 and 51 and $V_6-V_{18}$ at 54. For residual parents at 48
the pair is always zero. At 51 exactly twelve residual parents
split in two. At 54 the 720 residual parents give 660 triples and
60 full nine-point planes. In each branch we check the actual pairs,
including the line equations depending on the old coordinates.
The parent compression and rank calculations do not use these checks.

## Polynomial dimensions

Use the two shifted signs and $V_6,V_9,V_{12},V_{15},V_{18}$ as
keys for the compressed grid. Verify bijectivity and reconstruct the
affine map from the zero key and seven axes. Check every coordinate
on all 972 keys. Expanding the V tail at fixed aligned sums is also
affine, so both directions preserve degree bounds.

For degree at most four, retain the grid keys of coordinate sum at most
four including the free tail. The reduced Newton products indexed by
these keys evaluate triangularly with nonzero diagonal and have all
the reduced leading monomials through degree four. Vanishing on the
selected points thus forces vanishing on the grid. Compute [direct
ternary ranks](../../rr23/review/check.py) separately on this grid
sample, all residual jets and their union.

| Cut | Grid sample | Residual sites | Measured costs at degrees 0 through 4 |
|---|---:|---:|---|
| 48 | 5,374 | 708 | 1, 7, 18, 29, 36 |
| 51 | 6,632 | 720 | 1, 8, 19, 29, 36 |
| 54 | 8,096 | 2,520 | 1, 9, 28, 56, 84 |

This independently rejects the repeated correction in degree two.
In the product convention $E_{54}=(1+t+t^2)D_{51}-D_{54}$, the
degree-two coefficient is $1+8+19-28=0$. The corresponding
[RR24](../../rr24/README.md) coefficient is two. This test alone
makes no assertion about degrees above four.

## Replay

From the root with the compiled integer ghost binary, compare the
[recorded output](expected.txt). An optional second argument names
an existing directory for the residual trit strings `48.txt`, `51.txt`
and `54.txt`.

```sh
set -eo pipefail
r=research/chapter19/rr25/review
python3 -B "$r/check.py" "$ghost" | diff -u "$r/expected.txt" -
```
