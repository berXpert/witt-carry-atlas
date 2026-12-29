# RR23 · Two new offsets from raw carries

Base `7cf8c712253acf3ecacb0788761f920e387ae3fd`.
The [checker](check.py) recomputes raw coefficients through absolute
degrees 6597 and 10971 from integer ghosts on the 56 [RR5 silent
histories](../../rr5/ghost/README.md). It verifies the previous support
and chart conditions again and uses no transformed census. The
derivation assumes the RR5 selection and the ghost implementation.

Use offsets relative to 6561 and 10935. Denote raw coefficients by
$A_j,B_j$, transformed ones by $U_j,V_j$ and signs by
$x=U_{-2187},s=V_{-2187}$. Work over the ternary field and write
$f=et(1+\alpha t+\beta t^2+\gamma t^3+\cdots)$, $e=\pm1$.

## The new readings

At both cuts all supported exponents are multiples of three. Raw offsets
31, 32, 34 and 35 vanish and stay zero. The earlier negative and zero
terms have exponents divisible by 27 and cannot reach 33 or 36.

On the grid the aligned positive sum of the two series has support
only at 9, 18, 27 and 36. The raw coefficients there are
$(x,-B_6,-B_9-x,-B_{12})$. The exponent difference 4374 is even and
divisible by 2187. Consequently $(f/t)^{4374}=1$ through this cut,
so one can transform the aligned positive sum as a single series.
Its exponents are multiples of nine, giving $U_{33}+V_{33}=0$.
On each residual chart the same stride applies to each positive
part separately, giving $U_{33}=V_{33}=0$.

For such a positive part with raw entries $(p,q,r,z)$ at
$(9,18,27,36)$, the transformed coefficient at 36 is
$$
ez+p\gamma+eq(\alpha^2-\beta).
$$
Indeed after dividing exponents by nine, the first two exponents
are 1 and 2 modulo nine. Frobenius leaves the cubic coefficient of
the parameter unit for the first, and the quadratic coefficient of
its square for the second. The term at 27 has stride at least 27.
The orientation factor is e on the even offsets and one on odd ones,
since both origins are odd. For the grid sum this gives
$$
U_{36}+V_{36}=-eB_{12}+x\gamma-eB_6(\alpha^2-\beta)=-V_{12}.
$$
The last equality follows by applying the same calculation at offsets
3, 6, 9 and 12 of B, dividing by three instead of nine, with $B_3=-x$.
As in [RR22](../../rr22/carry/README.md), the coefficient of $t^k$
in $f/(et)$ has pivot $-x$ on grid coordinate $V_{3+3k}$, now
through $k=11$. Later factors cannot affect these jets.

## Which fibers grow?

Write $a=-U_{36}$ and $b=U_{36}+V_{36}+V_{12}$. This invertible
linear change uses one old coordinate. On every residual point
$V_{12}=0$. Each line below describes the lifts of **every** old
point in the indicated chart from offset 33 to 36.

| Chart | Raw condition at 36 | a | b |
|---|---|---|---|
| Grid 32808 | $A_{36}+B_{36}=-B_{12}$ | free | 0 |
| Opposite 32805 | $A_{36}+B_{36}=0$ | free | 0 |
| Special 32814 | $A_{36}=0$ | 0 | free |
| Equal 32805 or mixed $V_0=0$ | $A_{36}=B_{36}=0$ | 0 | 0 |

On opposite 32805, the raw pairs at 9 and 18 sum to zero and
$B_9=x$. Thus the sum at 36 vanishes and $V_{36}$ has pivot x in
$\gamma$. On 32814, $A_9=A_{18}=0$ and $B_9=x$, so $U_{36}=0$
and again $V_{36}$ has pivot x. Earlier residual readings depend
only on orientation and $\alpha,\beta$ by [RR21](../../rr21/carry/README.md).
The third parameter therefore varies freely in both rows. In the
last row both series vanish at 9 and 18, which forces both new
readings to vanish.

## Multiplicities

The [raw counts](expected.txt) use the labels of [RR22](../../rr22/carry/README.md)
including signs and, where needed, $D=B_{27}-sxA_{27}$. The grid
has $m=c/3-1$ free parameters at offset c. The special and opposite
charts have two free parameters at 33 and three at 36. The final
row has one at either cut. If there are n words per label, p free
parameters and o visible orientations (one for mixed $V_0=0$ and
two otherwise), the label gives $o3^p$ sites with
$n(2/o)3^{m-p}$ trials each. The chart equations and successive
nonzero pivots show why all words with that label cover the same
sites uniformly.

| Cut | Grid | Residual | Sites | Trials | Fiber loss |
|---|---:|---:|---:|---:|---:|
| 33 | 236,196 | 132 | 236,328 | 6,613,488 | 6,377,160 |
| 36 | 708,588 | 276 | 708,864 | 19,840,464 | 19,131,600 |

The 72 old points on the two active residual charts give 216 sites.
The other 60 retain their old coordinates with zero appended.
The [RR6 decoder](../../rr6/decoder/README.md) still reads both targets.

Run from the repository root with the ghost executable compiled as in RR22.

```sh
set -eo pipefail
r=research/chapter19/rr23/carry
python3 -B "$r/check.py" "$ghost" | diff -u "$r/expected.txt" -
```
