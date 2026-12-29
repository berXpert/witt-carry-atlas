# RR9 · The dimension formula on the fifteen-unit image

[Chapter 19](../README.md) · [Forecast](forecast.md) ·
[Residual calculation](residual/README.md) · [Independent review](review/README.md) ·
[Plane ranks](planes.md) · [Lean](formal/README.md) · [Replay](replay.sh)

Base `7ffdc2cdfb7a083115427b62363dfc325aa179c4`. Forecast and rank
budget `4ad1764` preceded extension of the RR8 degree cutoff.

**One formula gives the dimension of polynomial readings at every
degree on the 26,376 distinct RR8 observations.** The four affine
spaces contribute a product term. The other 132 points contribute
a polynomial of degree six. The two parts reach full rank at degrees
18 and 6 respectively.

## 1. The result

For a finite set S of observations let $C_d(S)$ be the restrictions
of ternary polynomials of total degree at most d in the jet coordinates.
Write $H_S(d)=\dim C_d(S)$, zero at negative degrees. On the full
[RR8 image](../rr8/image/README.md) X the generating polynomial for
the **successive increases** is
$$
\boxed{\displaystyle
\sum_{d\ge0}\big(H_X(d)-H_X(d-1)\big)t^d
=(1+t)^2(1+t+t^2)^8
+6t+24t^2+41t^3+37t^4+19t^5+5t^6.}
$$

Thus add coefficients through d to get $H_X(d)$. For example the
dimension of cubic readings is $256+71=327$. At degree 17 exactly
one constraint remains. Degree 18 is the first allowing arbitrary
values on X. The 734,832 trials are used to construct X. Repeated
observations do not add dimensions.

| Degree | Four spaces | Extra from residual | Total | Independent sign sectors | Cost of pooling |
|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 0 | 1 | 4 | 3 |
| 1 | 11 | 6 | 17 | 42 | 25 |
| 2 | 64 | 30 | 94 | 170 | 76 |
| 3 | 256 | 71 | 327 | 508 | 181 |
| 4 | 782 | 108 | 890 | 1,286 | 396 |
| 5 | 1,930 | 127 | 2,057 | 2,832 | 775 |
| 6 | 3,988 | 132 | 4,120 | 5,408 | 1,288 |
| 8 | 10,999 | 132 | 11,131 | 13,254 | 2,123 |
| 9 | 15,245 | 132 | 15,377 | 17,500 | 2,123 |
| 17 | 26,243 | 132 | 26,375 | 26,376 | 1 |
| 18 | 26,244 | 132 | 26,376 | 26,376 | 0 |

[Every degree](dimensions.txt) · [Assembly and RR8 cross-check](dimensions.py)

## 2. Why the two contributions add

Write X as the disjoint union of G, the 26,244 points at depth
32808, and R, the 132 remaining points. Use absolute indices.
The [equations of the four spaces](../rr8/image/README.md#an-explicit-description-at-depth-32808)
give linear coordinates on G with a linear inverse:
$$
x=U_{4374},\quad \Delta=U_{6561}-V_{10941},\quad
z=(V_{10941},V_{10944},\ldots,V_{10962}).
$$
Here $x,\Delta\in\{1,-1\}$ independently and $z\in\mathbf F_3^8$
is free. Each choice of the two units specifies one affine space.
In these coordinates, reduce the unit exponents to at most one and
the other exponents to at most two. Reduction preserves the degree
bound. Repeated univariate interpolation proves independence. Counting
the resulting monomials gives the product term. Multiplying the
single-space count by four would incorrectly give four constants
at degree zero.

Let $K_d$ consist of restrictions to R of degree-at-most-d polynomials
vanishing on G. Restriction onto G is surjective by definition. Its
kernel identifies with $K_d$ by restriction to R. Hence
$$
0\longrightarrow K_d\longrightarrow C_d(X)
\longrightarrow C_d(G)\longrightarrow0,\qquad
H_X(d)=H_G(d)+r(d),\quad r(d)=\dim K_d.
$$

| Degree | 0 | 1 | 2 | 3 | 4 | 5 | ≥6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| $H_R(d)$ on R alone | 1 | 11 | 39 | 79 | 112 | 128 | 132 |
| $r(d)$ with zero values on G | 0 | 6 | 30 | 71 | 108 | 127 | 132 |
| Difference | 1 | 5 | 9 | 8 | 4 | 1 | 0 |

The distinction matters. At degree three, assigning values on G
leaves 71 independent choices on R even though 79 would be available
on R alone. The [first calculation](residual/README.md) restricts
generators of the grid ideal and their degree-bounded multiples to R.
The [second calculation](review/README.md) uses a Newton interpolation
set on G together with all of R. Both give the ranks above. Full
rank at six and monotonicity settle all remaining degrees.

## 3. Complementary degrees and an explicit dual

The maximum reduced monomial degree on G is $2+2\cdot8=18$.
Complement each exponent in its allowed range to obtain
$H_G(d)+H_G(17-d)=26244$. Consequently, for every integer d,
$$
\boxed{H_X(d)+H_X(17-d)=26376+r\big(\min(d,17-d)\big).}
$$
Indeed the larger argument is at least nine, so its residual rank
is 132. This explains why an uncorrected symmetry fails. At degree
three, $327+26120=26376+71$.

The identity also has a direct obstruction test. Use the ordinary
sum pairing on distinct points. On G the entire annihilator is
$$
 C_d(G)^\perp=x\Delta\, C_{17-d}(G).
$$
In a product of two monomials of combined degree at most 17, a
nonzero weighted sum would require a positive odd exponent on both
unit variables and a positive even exponent on each ternary variable.
That costs at least 18. The dimension equality proves the converse.

For any grid function a, let E a be its unique reduced grid polynomial
evaluated at the same linear coordinates on R. Concretely, x and z
select a grid fiber. For nonzero Δ use that entry. At Δ zero use
the negative sum of the two entries at Δ equal to 1 and −1, by
linear interpolation over the ternary field. If $a\in C_d(G)$ its
extension still has degree at most d. A prescription $(a,b)$ on
$(G,R)$ is therefore readable exactly when
$$
 a\in C_d(G),\qquad b-Ea\in K_d.
$$
Equivalently the full supported dual on X is
$$
 C_d(X)^\perp=
 \{(x\Delta q-E^\top\mu,\mu):
     q\in C_{17-d}(G),\ \mu\in K_d^\perp\}.
$$
Pairing against $(a,Ea+k)$ proves both directions by varying a and
k independently. For $d\ge6$ there is no residual dual term. In
particular the unique constraint at degree 17 is the weighted sum
with weight $x\Delta$ on G and zero on R.

This is a dimension formula for this arithmetic image. The
[general finite duality](../README.md#2-a-complementary-degree-formula)
uses the ambient ternary cube. The smaller complementary index 17
here comes from the grid coordinates and the explicit residual term.

## 4. Sign sectors and planes

At either fixed equal-sign sector the series of increases is
$$
 (1+t)(1+t+t^2)^8+5t+12t^2+13t^3+7t^4+2t^5.
$$
At either opposite-sign sector it is $1+5t+8t^2+8t^3+4t^4+t^5$.
Allowing four separate polynomials adds the four cumulative ranks.
The largest difference from a single polynomial is 2,123 dimensions
at degrees eight and nine. Separate sectors reach full rank at 17.

The [independent review](review/README.md) gives a further symmetry.
Negating every jet exchanges the two halves cut out by x. Write
$X_+$ for the half with $x=1$. Then
$H_X(d)=H_{X_+}(d)+H_{X_+}(d-1)$. Indeed the two parities of
polynomials give independent subspaces on the paired points.
On $X_+$ multiplication by x preserves values, so one can pad
monomials to the desired parity. The same argument works with s.
From degree five on, supplying either one sign gives the same
dimension as supplying both.

For arbitrary readings, [all contained plane sums](planes.md) span
25,634 of the 26,049 cubic constraints. Of the 415 missing dimensions,
ten arise within individual small blocks, 224 from requiring one
polynomial across blocks within each sector, and 181 from pooling
the signs. This extends the [RR8 comparison](../rr8/planes.md)
on just six targets.

## 5. Verification boundary

[Lean](formal/README.md) verifies the counting symmetry, weighted
monomial vanishing and corrected identity with the rank hypotheses
supplied. The underlying arithmetic image, residual ranks, plane span
and their interpretation as polynomial evaluation spaces are external
research results. The conclusions apply to the RR8 joint cut on the
56 silent fifteen-unit histories.
