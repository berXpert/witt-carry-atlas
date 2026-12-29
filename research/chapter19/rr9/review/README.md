# RR9 review · Sampling by degree and the price of one sign

Base `7ffdc2cdfb7a083115427b62363dfc325aa179c4` ·
[Forecast](../forecast.md) `4ad1764` · [Check](check.py) · [Rank lists](expected.txt)

**Knowing either x or s gives the same dimension in every degree.**
From degree five on, either one gives as much freedom as knowing both.
Knowing just their product adds no freedom from degree six on.
These conclusions concern dimensions of spaces of readings on the
[RR8 image](../../rr8/image/README.md). They do not identify individual
readings in different spaces.

## Why the two signs give identical gains

Write $H_X(d)$ for the rank of evaluation through total degree d on
a set X of distinct observations, zero for negative d. The replay
checks that the 26,376-point image is closed under negating all thirty
coordinates. Only the point set is used here. Labels and multiplicities
need no symmetry.

**Parity identity.** For any such ternary set, if z is a linear
coordinate taking values $\pm1$, let $X_+$ denote its positive half.
Then
$$
H_X(d)=H_{X_+}(d)+H_{X_+}(d-1).
$$

Indeed a degree-at-most-d reading decomposes into its even and odd
parts by adding or subtracting its pullback under negation and dividing
by two. Their intersection vanishes. Each part is determined by
restriction to $X_+$. The part with parity d gives all readings through
degree d on that half, since multiplying a monomial of the other parity
by z preserves its value there. The remaining part similarly gives
every reading through degree $d-1$. This proves the identity.

Apply this with $z=x$ or $z=s$. The recurrence determines the same
half ranks from $H_X$ in either case. The gain from using separate
polynomials on the two halves is exactly the first difference
$H_{X_+}(d)-H_{X_+}(d-1)$. The same identity holds within each sign
type $xs=1$ and $xs=-1$ separately. The replay checks all these
identities against direct calculations.

## Independent dimension calculation

Inside each subset below split the points into G at depth 32808
and the remainder R. On G use the affine coordinates
$x,\Delta=U_0-V_6,V_6,V_9,\ldots,V_{27}$ in the
[RR8 offset convention](../../rr8/image/README.md), omitting x when
fixed. The replay reconstructs every grid point in all 30 coordinates
and checks membership and cardinality. Both maps are affine, so degree
is preserved. With b free binary coordinates and eight ternary ones
the graded dimensions are the coefficients of
$(1+t)^b(1+t+t^2)^8$. Empty G contributes zero.

**Newton sample.** Order the binary values as 1,2 and the ternary
values as 0,1,2. Give a point its vector of zero-based indices.
Take all grid points of index sum at most six. This retains the full
rank information through degree six even for the union with R.

To see this, for index i in a single coordinate take the product of
the i linear factors vanishing at the preceding values. Their tensor
products are monic with degree equal to the index sum. Products of
index sum at most d span all grid readings through degree d by
univariate reduction and triangular change of basis. On the matching
sample their evaluation matrix is triangular in increasing index sum,
with nonzero diagonal. Consequently a reading through degree six
vanishing on the sample also vanishes on G. Retaining R in full
therefore preserves the kernel of evaluation on the union.

On the pooled image the largest elimination uses 3,988 grid points
plus 132 residual points. The script evaluates ordinary monomials in
the 30 original coordinates and streams them into elimination using
two bit sets per vector. It keeps only monomials independent of earlier
ones in graded lexicographic order. An omitted monomial is a combination
of earlier ones. Multiplying this relation by a variable preserves the
ordering, so no multiple can be needed later. Exponents above two
reduce by $z^3=z$. The largest pivot basis has $4120^2$ field entries,
below the 50 million budget.

## Results through saturation

The last column lists $H_{G\cup R}(d)-H_G(d)$ for $d=0,\ldots,6$.
Each fixed choice was calculated separately. The two opposite-sign
sectors have no large grid. Multiplicities play no role.

| Subset | b | R size | Additional ranks |
|---|---:|---:|---|
| One equal-sign sector | 1 | 39 | 0, 5, 17, 30, 37, 39, 39 |
| One opposite-sign sector | — | 27 | 1, 6, 14, 22, 26, 27, 27 |
| One x or one s | 1 | 66 | 0, 6, 24, 47, 61, 66, 66 |
| Equal signs together | 2 | 78 | 0, 5, 22, 47, 67, 76, 78 |
| Opposite signs together | — | 54 | 1, 7, 20, 36, 48, 53, 54 |
| All signs together | 2 | 132 | 0, 6, 30, 71, 108, 127, 132 |

The extra dimensions count readings supported on R by restriction
to G. Once they reach $|R|$, all such functions remain available at
every higher degree. Thus the known grid series gives every remaining
rank up to saturation. For example the pooled rank at degree five
is $1930+127=2057$. Considering R alone gives rank 128 in that
degree, so adding independent dimensions for G and R would overcount.

The [output](expected.txt) includes all ranks and the gain from each
choice of supplied signs. Both signs together give the largest gain
of 2,123 dimensions at degrees eight and nine. This gain persists
at one dimension in degree 17 and disappears in degree 18.

Run from this directory with Python 3 and assertions enabled.

~~~sh
python3 -B check.py | diff -u expected.txt -
~~~
