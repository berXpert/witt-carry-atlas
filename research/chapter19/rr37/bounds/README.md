# RR37 · Pointwise grid equivalence of the site sets

Base `5f5272671e145471465749373d6f5ab81301afa7`. Use the 56 histories
at actual offset 45 through 6606 and 10980. Assume the
[RR29 selections](../../rr29/README.md), [carry charts](../../rr34/review/README.md)
and [grid equations](../../rr36/review/README.md).

**The 972 supports have 108 site orbits**, 36 each at 64, 66 and
70 parents. Here the coordinate change fixes Z and every grid site,
and must send the entire selected set to the target. This last
condition is stronger than equivalence of the graded modules.

## A shear fixing the grid pointwise

Write $x=U_{-2187},s=V_{-2187},w=V_0,v=U_{27},t=U_{45}$.
On the opposite chart O take the full half H with $w=\sigma x$.
On the other half take T with $U_{18}=Jx,U_{36}=Kx$, six sites
with $t=Ax$ and two with $t=Cx,v=Bx$, where $C\ne A$.
On the equal chart E, layout i takes $t=\delta x,v=(\delta-i)x$
and $V_{27}=(-\delta-i)x$ for $\delta=0,1$. On the selected mixed
chart M we have $s=-x,w=t=0$ and $V_{27}=-v$ with v free.

Let $X=U_{-27},Y=-U_{-27}-V_{-27}$. Both vanish on the grid.
On the selected sites $X=x$ and $Y=x1_E$. Change only two jets

$$
U'_{27}=U_{27}-B(X-Y)+iY,\qquad
V'_{27}=V_{27}+B(X-Y)+iY.
$$

Negating B and i gives the inverse. This sends the pair on T to
$v'=0$ while permuting each free v fiber on H, the six on T and M.
On E the two new values are $\delta x,-\delta x$. Thus the
parameters B and i can always be set to zero. Since $x,s,w,t$
are fixed, pullback preserves the six degree-one readings
$t^j(x,s,w)$ for $j=1,2$. By [RR35](../../rr35/README.md) this
also gives a module equivalence.

## Why a site map preserves the other five parameters

On either support the grid linear equations restrict to exactly
the span of the three labels $(x,s,w)$. This is the [RR36 restriction
test](../../rr36/review/README.md). An invertible pointwise grid
symmetry preserves the grid linears, so the target labels are an
invertible linear function of the source labels. Moreover every
coordinate changes by a grid linear equation, hence by a linear
function of these labels on the support.

The numbers of sites with a given label are 81 on H, 4 on T, 2
on E and 3 on M. The four parts are therefore preserved separately.
The labels on E span the plane $s=x$. Together H and T span the
plane $s=-x$, containing the M line $s=-x,w=0$. Their intersection
as planes is the w axis, preserved by the label map.

* The coordinates $U_9,U_{18},U_{36}$ vanish on E and M. Their
  changes vanish on labels spanning the full label space. Thus all
  three are unchanged. Since $U_9=-x$ on O, x stays fixed there,
  and J and K are determined on T.
* On O the change of $U_0$ equals the change of w. On E it is its
  negative. By linearity these equalities extend to the two planes,
  forcing the change of w to vanish on their intersection in
  characteristic three. It also vanishes on M. These two lines
  span the O plane, so w stays fixed on O and so does $\sigma$.
* On M the change of t vanishes. For a label on E the two t
  values $\{0,x\}$ must translate to $\{0,x'\}$. The translation
  is unique because a two-element subset of the ternary field has
  no nonzero translation symmetry. At fixed x on E, the value of
  $x'$ is independent of w because the w axis is preserved.
  Hence the translation is also independent of w, so its linear
  form kills the w axis. Together with M this forces zero change
  on O. For each T label the three occurrences of A and one of C
  in $t/x$ determine A and C separately.

Thus the exact site key is $(\sigma,J,K,A,C)$. Each profile has
two choices for $\sigma$, nine for $(J,K)$ and two for $(A,C)$.
Each key has nine choices of $(B,i)$. The argument uses actual site
fibers and cannot rule out additional module identifications.

## Replay

The [checker](check.py) verifies the shear and inverse on ambient
axes, the label spaces and fiber identities on all 972 supports,
and the exact image of each support. From this directory with
regenerated RR28 cuts, run

~~~sh
set -o pipefail
python3 -B check.py /tmp/wca-rr28 | diff -u expected.txt -
~~~
