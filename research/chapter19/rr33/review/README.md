# RR33 · Fixed-coordinate comparison

**No 64-parent module is graded-isomorphic to a 66-parent module
over the fixed homogenized child ring.** These profiles have identical
[RR32 dimensions](../../rr32/README.md). Even within each profile,
the forced sign and the equal/mixed choice matter.

Base `40e9188a5f321f4e6a77f140d7f9ae5a27cd3a9a`. This finite
comparison covers all 972 [RR29 minima](../../rr29/README.md) at
actual offset 45 with the same 56 histories through degrees 6561+45
and 10935+45. The checker rebuilds the opposite chart choices and
uses the [three small choices](../../rr29/review/shifted.txt) in file
order. It uses RR28 row operations independently of the RR33
presentation calculation.

## Multiplication tests

Write $x=U_{-2187}, s=V_{-2187}, X=U_0, c=V_0, h=U_{45}=-a$ and
let Z be the homogenizer. For a linear form t take the rank of
multiplication by t from degree one to degree two of the cokernel.
A graded isomorphism over the fixed ring intertwines each such map.

In RR32 notation a degree-one basis G consists of $h^j r$ for
$j=1,2$ and $r=x,c,s$. Indeed each r is a grid reading and h is
constant on a slice. The six readings are independent modulo child
linears and exhaust the known dimension. Products with t stay local
grid readings in degree two. Their rank in the cokernel is therefore
the increase in dimension on adjoining tG to the child quadratic
readings, evaluating Z as one.

| Zero slice | Ranks for $x+Z,s+Z$ | Ranks for $X+h,X-h$ |
|---|---|---|
| 64 | 4,4 | 3,3 |
| 66 | 3,4 if A=1, else 4,3 | 2,3 if $A=\sigma$, else 3,2 |

Here $\sigma=xc$ on the compulsory half and $h=Ax$ on the six
extra sites of the complete pair of lines. At 64 the rank for
$x+h+c$ is two when $\sigma=1$ and three otherwise. At both 64
and 66 the ranks for $U_{27},V_{27}$ are respectively (4,4),
(3,4), (4,3) on the three small choices.

The [output](expected.txt) orders the seven tests as the four table
columns of ranks followed by $U_{27},V_{27},x+h+c$. It yields at
least six isomorphism classes at 64, twelve at 66 and twenty at 70.
Equal signatures need not imply isomorphism. The comparison allows
basis changes in the module and leaves all variables fixed. It does
not settle equivalence under a change of coordinates.

With the regenerated RR28 cuts, run from this directory

```sh
set -o pipefail
python3 -B check.py /tmp/wca-rr28 | diff -u expected.txt -
```
