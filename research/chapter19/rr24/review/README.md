# RR24 · Independent audit by triangular compression

Base `18630e9e95dcf5c1471b2d12c3a88f8fb7226104`. The [checker](check.py)
was prepared at `5e1d4a3`. The first transformed census ran after the
[forecast](../forecast.txt) freeze `13dac0f`. The generation and
interpolation procedures do not read the forecast. They share RR5's
silent histories, integer ghost implementation and depth labels.

## Exact generation

Regenerate both raw series through degrees 6606 and 10980. Check every
omitted coefficient in these ranges. Use orientations $e=1,2$, replacing
the leading label by $e^h L$. Compose the elementary changes
$t\mapsto t(1+c_k t^k)$ for $k=1,\ldots,14$ with all three choices of
$c_k$. At step k this selects the next coefficient of $f/(et)$ uniquely.
Compute the integer binomial factors in the absolute exponents by
recurrence, using the unmodified input vector for each step. Verify
that every nonzero contribution stays in the retained positions.
Later factors are immaterial. For positive offsets the first shift
at $k\ge15$ is at least 45 by Frobenius, at zero the exponent is
divisible by 2187, and at offset $-d$ the shift is at least $15d$.

Run the first four steps on every labeled jet. Continue on all
residual states through step fourteen, pooling equal jets and keeping
their total multiplicities. On the grid keep the low coordinates
through 15 and the aligned sums $U_j+V_j$ from 18 through 45. Represent
each class by moving all upper V entries into U and setting them
to zero in V.

For each step from five through fourteen the code checks that the
representative maps back to its own class. By linearity it suffices
to test the discarded directions on their ten unit vectors. Each maps
to a vector that compresses to zero. This check establishes closure
for arbitrary tails. For step k the code also inspects the exact action
on V through $3+3k$. The only update is the addition of $c_k V_3$
at the final position, with $V_3$ nonzero. Thus each parameter prefix
produces every possible V tail exactly once, and the compressed count
is the multiplicity of **each** full point in the class. A class
represents $3^{10}$ points at 45. At 42 and 39 it represents $3^9$
and $3^8$ points respectively.

## Projections

Dropping the last pair deletes one free trit from each grid class.
Check that distinct compressed grid classes have distinct parents.
On residual jets sum multiplicities over children then divide by
three, since the last parameter acts trivially at the shorter cut.
Siblings have equal multiplicity in every fiber. Continue to offset
27 and compare every labeled multiplicity with [RR8](../../rr8/image/README.md).
The code also checks uniqueness of target labels and disjointness of
residual jets from grid classes at all three new cuts.

The [first census](expected.txt) found twelve nonzero singleton lifts
on equal-sign 32805 at 45. After this run we added explicit comparisons
with every predicted lift shape. On equal-sign 32805 the actual pair
must equal $(D,-D)$ for $D=V_{27}-U_{27}$ at the parent. On the grid
we compare every appended sum with $-V_{15}$ at cut 45 and zero at
the earlier cuts. These additional checks leave the census unchanged.

## Independent dimensions

For the grid representatives use the two shifted signs and
$V_6,V_9,V_{12},V_{15}$ as keys. Test bijectivity and fit all
coordinates affinely from zero and the six axes. Check the fit on
all 324 keys. Appending arbitrary V tails while preserving each sum
is affine. Thus the full embedding and the parameter recovery both
preserve the degree bound.

Through degree four use all product keys of coordinate sum at most
four. The reduced Newton products indexed by these keys have
triangular evaluation with nonzero diagonal, and their leading
monomials exhaust the reduced monomials in the degree bound.
Consequently this sample detects every grid reading through four.
Run [direct elimination](../../rr23/review/check.py) on the grid
sample, all residual jets and the union separately. The measured
costs from the local ranks less the pooled rank are 1, 6, 13, 16, 14
at 39 and 42, and 1, 7, 18, 29, 36 at 45.

After recording the actual ranks we also set both offset-45
coordinates to zero on the 24 equal-sign 32805 jets and repeated
the Newton evaluation. This intervention removes 2, 4 and 3 dimensions
at degrees two, three and four from both residual and joint readings.
The compatibility cost stays fixed through degree four. The control
only changes the evaluation sample and leaves the measured census
and its projections intact.

From the repository root, with the compiled ghost executable, run

```sh
set -eo pipefail
r=research/chapter19/rr24/review
python3 -B "$r/check.py" "$ghost" | diff -u "$r/expected.txt" -
```

An optional second argument names an existing scratch directory
to receive sorted residual trit keys in `39.txt`, `42.txt` and `45.txt`.
