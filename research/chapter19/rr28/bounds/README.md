# RR28 · Sharp bounds on the opposite-sign chart O

Base `c2b89475cdd9ddca209b1dd1464c5c4483367ac1`. For each cutoff c use
the common RR28 keys through absolute degrees $6561+c,10935+c$.
The [checker](check.py) uses the [shared operations](../ops.py).
These are finite research results. All sites outside O are granted
for these bounds. The last row uses the [RR24 control](../../rr24/README.md)
with both offset-45 coordinates reset to zero on the equal-sign
depth-32805 chart E, changing twelve points.

| Cut | Size of O | Forced half | Extra sites | Minimum on O |
|---|---:|---:|---:|---:|
| 33 | 36 | 18 | 6 | 24 |
| 36 | 108 | 54 | 6 | 60 |
| 42 | 108 | 54 | 6 | 60 |
| 45 | 324 | 162 | 8 | 170 |
| 45 control | 324 | 162 | 6 | 168 |

## A full half is compulsory

Let C be readings of polynomials of degree at most d on the full
residual set, K those coming from grid equations. When testing a
block with the rest granted, use $C',K'$ consisting of readings
supported on the block, restricted to it. Indeed any class lost on
restriction has a representative agreeing with a K reading on the
selected sites. Subtract that K reading to get a representative
supported on the omitted sites. Granting more sites preserves
success by surjectivity of the restriction maps.

Use $x=U_{-2187},w=V_0$ on O and the first k trits of
$(u,v,c_0,h)=(U_{18},U_{27},U_{36},U_{45})$, with k equal to
2, 3, 3, 4 at the successive cuts. For the block O in degree $2k+1$
the checker verifies by ranks and pairings

$$
(C')^\perp=\langle xw\rangle,\qquad
(K')^\perp=\langle xw,1\rangle .
$$

To retain the one-dimensional quotient, some functional on the
selected coordinates must annihilate $K'$ and detect $C'$.
Extend by zero to O. Its weights have form $a+b xw$ with $a\ne0$.
Thus all points of at least one half $xw=\pm1$ are necessary.

## Six buckets and the extra two points at 45

Let P be the other half. Grant everything outside P. Multiplying
the supported spaces by x coordinatewise commutes with restriction.
The checker verifies the following bases for both choices of P.
Use reduced monomials in x and the k trits, with x exponent at most
one and trit exponents at most two. The third column lists terms
deleted from $xC'$ to give $xK'$. The final column adds further
deletions only for actual 45.

| d | $xC'$ | Delete at every cut | Also delete at 45 |
|---|---|---|---|
| 2 | linear monomials | $v$ | $h$ |
| 3 | degree at most two | $v,v^2$ | $h$ |
| 4 | degree at most three | $v^2$ | |

The degree-four quotient reads the coefficient of $v^2$. If a set
suffices, this functional is a weighted sum of evaluations at its
sites. On functions of $(x,v)$ alone the sum over all six pairs
extracts precisely this coefficient in $\mathbf F_3$. Those six
monomials $1,x,v,xv,v^2,xv^2$ interpolate every function of the pair.
Thus the weights in each $(x,v)$ bucket must sum to one. At least
six points are necessary.

At 45 suppose six or seven points suffice. Let H be the weighted sum
of h in each bucket. For every quadratic-or-lower f in $(x,v)$,
the reading $hf$ has zero $v^2$ coefficient. Hence H annihilates
$1,x,v,xv,v^2$ under the ordinary pairing on the six pairs. Their
annihilator is spanned by x, so $H=\lambda x$. Every singleton
bucket has $h=\lambda x$. Choose $x_0$ as the sign at the only
possible double bucket, or either sign if none. The polynomial

$$
(x-x_0)(h-\lambda x)
$$

vanishes on all selected points, yet its h coefficient is $-x_0$
and survives in the degree-three quotient. This contradiction forces
eight points. In the control the h coefficient is absent from that
quotient, so the argument stops at six.

## Attainment and reproduction

On P keep $u=0$, $c_0=0$ and $h=0$ where present, with x and v
free. At actual 45 also take $u=c_0=0$, $h=v=-x$. With all other
sites granted the checker compares the entire profiles through
degree ten, when K fills all functions. To test supported bases it
places the block at low indices, keeps echelon rows with pivots
there and checks ranks of the proposed bases and their unions
with the computed rows. From this directory run

```sh
set -eo pipefail
python3 -B check.py "$cuts" | diff -u expected.txt -
```

Here `$cuts` contains the four files produced by [the census](../census.py).
