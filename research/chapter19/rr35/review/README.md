# RR35 · Separating the profiles by degree-one multiplication

Base aa4e54ddb8c085d00ba480fd78ec25f694aa4f33. The audit covers the
972 [RR29 minima](../../rr29/README.md) at actual 45 for the 56 histories
through absolute degrees 6606 and 10980. We use the [RR32](../../rr32/README.md)
description and generation of the graded cokernel M.

## An invariant before degree three

Let S be the ternary child polynomial ring with 43 variables including
Z. For each of the 364 projective lines $[u]$ of $M_1$ record

$$
\rho([u])=\dim S_1 u.
$$

An invertible linear substitution on $S_1$ and an intertwining graded
isomorphism on M carry this image onto the image for the transformed
line. Hence the histogram is invariant even if Z moves. The count at
rank three alone separates all three profiles.

| Zero parents | Minima | Rank 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 64 | 324 | 4 | 9 | **6** | 30 | 0 | 81 | 234 |
| 66 | 324 | 4 | 3 | **12** | 30 | 0 | 81 | 234 |
| 70 | 324 | 4 | 9 | **27** | 9 | 0 | 81 | 234 |

The [checker](check.py) computes these numbers separately on every
minimum, without reading RR33 action tables or using the orbit
normalizations. Put $x=U_{-2187},s=V_{-2187},w=V_0,v=U_{27},t=U_{45}$.
The six readings $t^j r$ with $j=1,2$ and $r=x,w,s$ are a basis of
$M_1$. Indeed each r is a grid reading, t is constant on each slice,
and the six readings are independent modulo ordinary linear readings,
exhausting the RR32 dimension. The checker verifies membership for r
and independence for the six products. It spans ordinary child
linears, multiplies them by these six readings and reduces modulo
child quadratics. A fixed descending pivot order makes reduction
linear. For every normalized combination with last nonzero coefficient
one, the remaining column rank is $\rho$. No larger ranks occur.

## An explicit involution on the full variable space

The two nonzero slope signs can be interchanged without changing the
small layout. Negating t alone would violate the equal-chart condition
$t/x\in\{0,1\}$. Instead take
$$
x'=-s,\qquad s'=-x,\qquad v'=-v,\qquad
V_{27}'=-V_{27}-U_9,\qquad (t',V_{45}')=(-t,-V_{45}).
$$
For the repeated negative coordinates add $-s-x$ to
$U_{-243},U_{-27},V_{-81},V_{-27}$ and subtract it from $V_{-729}$.
Keep all other variables, including w and Z, fixed. Applying this
map twice gives the identity on the raw space.

On the [selected charts](../../rr34/review/README.md), x and s stay
fixed on O and M, and both change sign on E. The pair $v,V_{27}$
is negated on E and M, preserving the small layout. On O the correction
to $V_{27}$ restores $V_{27}'=-x-v'$. Thus
$(A,B,C)\mapsto(-A,-B,-C)$ while $\sigma,J,K$ and the small index
are fixed. The checker tests this on every support and tests the
involution on the coordinate basis.

Pullback preserves ordinary child readings in every degree by linear
substitution. It permutes the six displayed generators up to signs.
Their products by ordinary readings generate the whole cokernel, so
the support bijection gives an intertwining isomorphism. Together
with the [other normalizations](../bounds/README.md) and the three
distinct histograms this settles the orbit count.

## Replay

With regenerated RR28 cuts, run from this directory

```sh
set -o pipefail
python3 -B check.py /tmp/wca-rr28 | diff -u expected.txt -
```
