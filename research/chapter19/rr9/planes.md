# RR9 · What all contained planes detect

[Calculation](planes.py) · [Output](planes.txt) · [RR8 target comparison](../rr8/planes.md)

On the 26,376 distinct observations, plane sums span **25,634 of
26,049** independent linear constraints on cubic interpolation. There
are 415 missing dimensions. Here we allow arbitrary functions, including
those that vary inside a depth class.

## Why the calculation splits

A nonconstant affine function on a ternary plane takes all three
values. Hence the two signs are fixed on a contained plane. At those
signs $U_{5832}$ and $U_{6480}$ each take at most two values, separating
32808, 32814 and the mixed histories. On 32808 the further linear
reading $\Delta=U_{6561}-V_{10941}$ never vanishes, splitting its
two spaces at fixed signs. All subscripts here are absolute degrees.
The [RR8 equations](../rr8/image/README.md) identify each resulting
large block with a full affine eight-space.

Thus each plane is confined to one block in the next table. Plane
ranks on disjoint blocks add. In contrast a polynomial of degree at
most three on the entire image must use its coefficients consistently
across blocks.

| Block | Copies | Points per copy | Cubic dimension | Planes | Plane rank | Missing inside copy |
|---|---:|---:|---:|---:|---:|---:|
| 32808, fixed x and Δ | 4 | 6,561 | 157 | 653,373,540 | 6,404 | 0 |
| 32814, fixed x | 2 | 18 | 14 | 2 | 2 | 2 |
| Mixed, fixed equal signs | 2 | 21 | 16 | 5 | 4 | 1 |
| Mixed, fixed opposite signs | 2 | 27 | 22 | 3 | 3 | 2 |

On each small block take triples of points, keep their affine spans
when all nine distinct points occur, and deduplicate. Reduce the
incidence rows and the evaluations of monomials through degree three
separately over the ternary field. No large block enters this search.

## Plane sums characterize cubics on a full ternary affine space

Compose a function passing every plane test with any affine map
from a ternary plane. The nine values sum to zero even for a map
of rank below two, since every value is then repeated a multiple of
three times. Consequently passing all tests is preserved by arbitrary
affine substitutions of the ambient space and by linear combination.

Expand the function in its unique reduced polynomial. Each nonzero
monomial separately passes the tests. Indeed, in one variable substitute
zero to extract the constant part, take half the difference under
sign reversal to extract the linear part, and subtract both parts
to extract the quadratic part. Repeat for every variable.

If a monomial has total degree at least four, set all but a selection
of variables to one. Among the nonzero exponents one can select
$2+2$, $2+1+1$ or $1+1+1+1$. Group those factors into two groups of
degree two, substituting a plane variable for every variable in each
group. This gives $a^2 b^2$, whose plane sum is 1 in the field,
a contradiction. Conversely, every monomial of degree at most three
on a plane has one exponent at most one and hence sum zero.
This proves the claimed characterization and therefore the span
statement by taking annihilators.

In eight variables the cubic dimension is $1+8+36+112=157$.
Counting ordered independent directions, dividing by the number
of ordered bases of a plane and counting translates gives
$$
3^6\frac{(3^8-1)(3^8-3)}{(9-1)(9-3)}
=653373540
$$
planes per large block. Their rank is $6561-157=6404$.

## Accounting for all 415 missing dimensions

The separate cubic dimensions sum to 732. The plane tests leave
742 free dimensions, so ten excess dimensions already arise inside
small blocks. Requiring one cubic per sign sector reduces 732 to
$2(232+22)=508$, costing another 224. Pooling the signs reduces
508 to 327, costing 181. Thus
$$
415=10+224+181.
$$
These are successive dimension differences for nested spaces,
without choosing any preferred complements. At fixed equal signs
the plane defect is 115 per sector. At opposite signs it is two.
The [two RR8 obstructions](../rr8/planes.md) concern only the six
target functions and lie in the final comparison across signs.
