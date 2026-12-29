# RR24 · Raw carry charts at 39, 42 and 45

Base `18630e9e95dcf5c1471b2d12c3a88f8fb7226104`. The [checker](check.py)
recomputes integer ghost coefficients for the 56 [RR5 silent
histories](../../rr5/ghost/README.md), through absolute degrees 6606
and 10980. It checks the [RR23 raw hypotheses](../../rr23/carry/README.md)
again and adds nine offsets. This calculation assumes the RR5
selection and ghost implementation. It uses no transformed jet census.

Let $A_j,B_j$ be raw readings at offsets from 6561 and 10935.
Write $U_j,V_j$ for their transforms by
$f=et(1+\alpha t+\beta t^2+\gamma t^3+\eta t^4+\cdots)$ over the
ternary field, $e=\pm1$. Put $x=U_{-2187}$ and $s=V_{-2187}$.

## Substitution through 45

The raw support has only multiples of three. On the residual charts
the two positive parts separately have support on multiples of nine.
On the grid the same is true for their aligned sum. Indeed the raw
sum at 39 and 42 vanishes, and the substitution factors for aligned
terms agree since $(f/t)^{4374}=1$ through 45. All terms at zero
and negative offsets have exponents divisible by 27, so cannot
reach any of 39, 42, 45. These stride statements follow by Frobenius.

Consequently at 39 and 42 each residual pair is zero and the grid
pair sums to zero. The grid pivot at $V_{3+3k}$ is still $-x$ on the
coefficient of $t^k$ in $f/(et)$ for $k=12,13,14$. The offset-three
exponent divided by three is 1 modulo three, and higher positive
terms use only earlier parameters. Thus for each old grid site
the next V coordinate is free. No parameter above 14 can affect
either series through 45.

For a positive part supported at 9, 18, 27, 36 and 45, with raw
entries $(p,q,r,z,y)$, the transformed coefficient at 45 is
$$
y+p\eta+2eq(\gamma+\alpha\beta)+ez\alpha.
$$
Divide exponents by nine. Their residues modulo nine at the first
four positions are 1, 2, 3, 4. For the first two positions take
the fourth coefficient of the parameter unit and the third
coefficient of its square. The cube has no second coefficient,
and the fourth power gives $\alpha$ at first order. Since the
origins are odd, only the even offsets carry the orientation e.

On the grid insert $p=x,q=-B_6,z=-B_{12},y=-B_{15}$ from the
raw checks. The same binomial calculation on B at offsets
3, 6, 9, 12, 15 after dividing exponents by three has
$p=-x,q=B_6,z=B_{12},y=B_{15}$. Thus
$$
U_{45}+V_{45}=-V_{15}.
$$

## A moving direction and a fixed shift

Use $a=-U_{45}$ and $b=U_{45}+V_{45}+V_{15}$. On all residual
charts $V_{15}=0$. Write $w=V_0$ and $D=V_{27}-sxU_{27}$.

| Parents at 42 | Count | Raw condition | a | b |
|---|---:|---|---|---|
| Grid 32808 | 6,377,292 | $A_{45}+B_{45}=-B_{15}$ | free | 0 |
| Opposite 32805 | 108 | $A_{45}+B_{45}=0$ | free | 0 |
| Special 32814 | 108 | $A_{45}=0$ | 0 | free |
| Equal 32805 | 24 | $(A_{45},B_{45})=(D,-D)$ | $-D$ | 0 |
| Mixed $w=0$ | 36 | $(A_{45},B_{45})=(0,0)$ | 0 | 0 |

On the opposite chart the aligned sum vanishes at 9, 18, 36, 45.
On the special chart A vanishes at these four positions. In both
cases $B_9=x$ gives a nonzero pivot on $\eta$ in $V_{45}$.
No earlier residual reading depends on $\eta$. Indeed the first
positive term has offset at least nine with stride at least nine,
and negative terms can use at most the first two parameters.
The last two rows have zero raw coefficients at 9, 18 and 36.
Their readings at 45 are unchanged, as is their label D by
[RR21](../../rr21/carry/README.md). Thus twelve equal-sign parents
acquire a fixed nonzero pair and the other twelve acquire zero.

**The fixed shift cannot be removed by an affine function of the old
readings.** Fix $s=x$ and $U_{27}=0$. Among the last two rows take
$w=0,1$ and $D=0,x$ independently. The old points form a parallelogram.
Only $U_0=-w,V_0=w,V_{27}=D$ vary. The values of a on its four
corners are $0,0,0,-x$, violating the affine parallelogram identity.
In particular the RR23 zero-section hypothesis fails in these
coordinates even though all 60 parents have exactly one lift.

## Counting

At cut c let $m=c/3-1$. The raw labels and old pivots are those
of RR23. For n words of a given label, o distinguishable orientations
and p detected parameters, there are $o3^p$ sites, each with
$n(2/o)3^{m-p}$ trials. Here o is two except on mixed $w=0$, where
it is one. On the grid $p=m$, on the two moving residual charts
p is three through 42 and four at 45, and on the two fixed charts
p is one throughout. This follows from the successive nonzero pivots
above and in RR23. All old sites retain their depth and observed
leading trit by projection.

| Cut | Trials | Grid | Residual | Sites | Fiber loss |
|---|---:|---:|---:|---:|---:|
| 39 | 59,521,392 | 2,125,764 | 276 | 2,126,040 | 57,395,352 |
| 42 | 178,564,176 | 6,377,292 | 276 | 6,377,568 | 172,186,608 |
| 45 | 535,692,528 | 19,131,876 | 708 | 19,132,584 | 516,559,944 |

The [recorded output](expected.txt) gives all multiplicities. Replay
from the repository root with the compiled ghost executable.

```sh
set -eo pipefail
r=research/chapter19/rr24/carry
python3 -B "$r/check.py" "$ghost" | diff -u "$r/expected.txt" -
```
