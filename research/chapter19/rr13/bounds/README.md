# RR13 · Where the 37 sites must lie

Base `a433a1efb1637fab52a91579076d24e4f9c9cc73`. The [forecast](../forecast.md)
was committed as `99c3a2b`. This argument uses the
[RR12 bounds](../../rr12/bounds/README.md) on the RR8 arithmetic image.

## The separate cost of direction 100

Use RR12 coordinates and weighted sums. For $A=1$ and $B=C=0$,
the first moments of $u$ vanish in all six residual groups with $s=-x$.
The RR12 identity for $q=U_9$ holds for **every** ternary $\alpha$.
After multiplication by $u^2$ and summation over R, its first two
terms vanish independently of $\alpha$. Thus
$$
  1=A=\sum_{s=-x,\ w=-\alpha x} \lambda_p x u^2,
$$
where $\lambda_p$ is the weight at p. For each $\alpha$ one of the
two indicated groups has nonzero second moment despite zero mass
and first moment. This takes at least three sites. The three choices
of $\alpha$ use disjoint pairs of groups. Hence at least **nine
residual sites** are needed.

On G the sum of $qu^2$ is $-1$ by cubic cancellation, so the grid
support is nonempty. Multiply the weights by $a=U_{-729}$, which
vanishes on R and is a unit on G. The resulting grid weights
annihilate all quadratics. The evaluations of affine functions
on these n grid sites form a totally isotropic subspace for the
nondegenerate diagonal bilinear form with these modified weights,
since products of affine functions are quadratic or lower. If
the affine hull has dimension r, this subspace has dimension $r+1$.
It lies in its orthogonal complement, giving $n\ge 2(r+1)$.
Since $n\le 3^r$, this excludes $r=0,1$ and forces **six grid sites**.

## Counting the joint support

Independent quotient images identify the span with ternary triples.
At each occupied site evaluation is a nonzero linear functional
with nine nonzero projective evaluations among thirteen. Apply
this count separately to the two pieces. The direction counts in
the table include only normalized triples.

| Condition | Directions | R minimum per row | G minimum per row |
|---|---:|---:|---:|
| A alone | 1 | 9 | 6 |
| C zero, B nonzero | 3 | 12 | 8 |
| C nonzero, A zero | 3 | 16 | 8 |
| A and C nonzero | 6 | 19 | 11 |

Thus $9|R_{\rm used}|\ge207$ and $9|G_{\rm used}|\ge120$.
Every optimal 37-site union must use exactly **23 residual and
14 grid sites**. Every one of its thirteen tests attains the
residual minimum. The grid costs have six excess incidences in total.

## Necessary conditions on those six excess incidences

On any projective line, the four directions come from a two-dimensional
subspace. A site contributes zero or three incidences on this line.
The four grid costs therefore sum to a multiple of three at most 42.
The [check](check.py) enumerates the $\binom{18}{6}=18564$ allocations
of the six excess incidences among the thirteen directions. It uses
no candidate triples. Only 31 allocations pass all thirteen line tests.

| Positive excesses in decreasing order | Allocations passing |
|---|---:|
| 4, 1, 1 | 5 |
| 3, 1, 1, 1 | 19 |
| 2, 1, 1, 1, 1 | 7 |

Thus at least three and at most five directions exceed their individual
minima in any optimum. Arithmetic realizability of every surviving
allocation is open. These are research arguments and a finite
[calculation](expected.txt) external to Lean. Replay from this directory
with `python3 -B check.py | diff -u expected.txt -`.
