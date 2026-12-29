# RR18 · Residual second moments bound the omissions

Base `d7d4c69cf3b5b85a6b898c829702b8c7ad4ccece`, [forecast](../forecast.md)
`08788a8`. The [check](check.py) uses the full [RR11 residual
projection](../../rr11/review/README.md), so it places no restriction on
the choice of grid completion. These are finite calculations outside Lean.

## Two constant differences

Use the [RR16 groups](../../rr16/groups/README.md), indexed by the sign
$x$, the sector $j=s/x$ and the ratio $h=w/x$. For each scalar test
write $n(x,j,h)$ for the weighted sum of $u^2$ in the indicated group,
with $u=U_{27}$. The check verifies on all 61 projected basis rows that
$$
n(1,j,h)-n(-1,j,h)
$$
is independent of h in each sector. For opposite signs this difference
equals A. The twelve second moments have rank eight. The four independent
equations comparing the differences at $h=1,2$ with that at zero
therefore describe their full linear image before imposing the supports.

For an optimal basis the equal-sign sector has an empty group at
$h=-\kappa$ for each sign. Hence its difference is zero. Write the three
moments together as vectors in the coordinate order A, B, C.
The equal-sign first moment is $m=x(0,0,\kappa+h)$ and the opposite-sign
first moment is $m=-x(0,1,h)$. For a pair missing u value r, zero mass
implies $n=-rm$ by [RR17](../../rr17/formal/README.md).

## What this forces

* At equal signs the two groups for a fixed occupied h have opposite
  nonzero first moments and equal second moments. Their missing u values
  are therefore negatives. If $h\ne0$ the image already forces
  $r=-x(1+\ell)$ by the [RR17 line labels](../../rr17/README.md)
  and the direct intersection check. If $h=0$ is occupied the two
  free choices reduce to one trit.
* At opposite signs each h gives one pair and one triple. For each
  choice on the pair the triple has the same B and C second moments,
  while the A second moment on the triple is its sign x. Thus the
  difference equations leave the three pair choices free. They also
  determine the triple weights by the RR17 recovery formula.

In fact the projection permits every resulting tuple. For any change
of an omission on a complete line, the paired second moments change by
the same vector. At each site the change in weight is the negative of
this change in second moment, since the first moment stays fixed.
The [replay](expected.txt) verifies membership of the sum of the two full
line indicators in the projection for every relevant label. Starting
with the RR17 witness, these shifts give all candidates. On an
opposite-sign triple the nonzero constant A weights remain unchanged.
Simultaneous extension on fourteen grid sites requires the separate
[construction](../README.md).

There are 648 cases per omission parameter. For zero, all 27 physical
tuples survive per case. For each nonzero parameter, 81 of 243 survive.
Thus 122,472 of 332,424 physical tuples pass this bound.

From this directory run

```sh
set -eo pipefail
python3 -B check.py | diff -u expected.txt -
```
