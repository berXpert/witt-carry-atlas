# RR30 · Generators for actual offset 45

Base `813ca3a230755ceab122114280c7c08ae98f09ab`.
Use the 42 → 45 transition, absolute cutoffs 6603 and 10977
on the parent and 6606 and 10980 on the child. The [RR29 list](../../rr29/README.md)
covers 972 minimum supports. In each slice $a=-U_{45}$, project
onto the distinct parents S. Work in the homogeneous parent algebra
$A=\mathbf F_3[Z,U_i,V_i]/(I_G+I_R)$, with the parent grid G,
all 276 residual sites R and homogenizer Z. The kernel under study is

$$
J(S)=(I_G+I_S)/(I_G+I_R)\ \subset A.
$$

Put $X=U_0,\ Y=U_9,\ U=U_{27},\ V=U_{18},\ W=U_{36}$.
For a forced half with sign $\sigma=U_{-2187}V_0=\pm1$, set
$L_\sigma=X-\sigma Y$. This represents the RR29 linear form
since $V_0$ vanishes on G.

| Slice | Number of occurrences | Minimal generators | Dimensions in degrees 1 through 4 |
|---|---:|---|---|
| Either nonzero value | 1,944 together | $Y,XU,XZ$ | 1, 4, 3, 1 |
| Zero with 70 parents | 324 | $XU$ | 0, 1, 1, 0 |
| Zero with 66 parents | 324 | $XU,YU$ | 0, 2, 3, 1 |
| Zero with 64 parents | 162 per sign | $L_\sigma,XU$ | 1, 3, 3, 1 |

## Multiplication in the parent kernel

By [RR29 slicing](../../rr29/formal/README.md) every $J(S)$ lies in
the parent-to-O kernel H for the opposite-sign chart O. Its Hilbert
series, computed by subtracting the chart series in [RR24](../../rr24/README.md),
is $2t+4t^2+3t^3+t^4$. The [checker](check.py) finds that X and Y
lie in H. The following ten products are independent in their
respective degrees and hence exhaust H.

| Degree | X products | Y products |
|---|---|---|
| 1 | $X$ | $Y$ |
| 2 | $XU,XZ$ | $YU,YZ$ |
| 3 | $XUZ$ | $YU^2,YUZ$ |
| 4 | | $YU^2Z$ |

The degree-one basis of A is $X,Y,U,V,W,Z$. Each of $X,Y,V,W$
annihilates both X and Y. Also $XZ^2=YZ^2=XU^2=YU^3=0$. These
checked relations and the independent products give a decomposition
as graded $\mathbf F_3[U,Z]$-modules, with generators of degree one,

$$
H=X\cdot\mathbf F_3[U,Z]/(U^2,Z^2)
\oplus Y\cdot\mathbf F_3[U,Z]/(U^3,Z^2).
$$

## Why no cubic generators occur

At 64 parents the only degree-one generator gives $L_\sigma U$
and $L_\sigma Z$ in degree two. The third dimension needs $XU$.
This supplies $YU$ by subtraction, hence $YU^2$ and $YUZ$, while
$XUZ$ follows by multiplying $XU$ by Z. The two signs therefore give
identical kernels from degree three onward. In degree two the
common part is exactly the span of $XU,YU$, with the sign detected
by $L_\sigma Z$. The 66-parent ideal is the intersection of the
two 64-parent ideals. The 70-parent ideal lies inside it.

On a nonzero slice, Y supplies just $YU,YZ$ at degree two.
Both $XU$ and $XZ$ are needed to reach four dimensions. Although
Z evaluates to one on affine representatives, multiplication by Z
raises homogeneous degree. Thus $XZ$ can lie in a kernel whose
linear part excludes X.

## Verification

Use the [RR28 regenerated cuts](../../rr28/census.py) directory.
From this directory run `python3 -B check.py "$cuts" | diff -u expected.txt -`
with pipefail enabled. In the [output](expected.txt), key 1 combines
the nonzero slices, signed 64 distinguishes the two signs, and
L and R stand for $X-Y$ and $X+Y$.

The calculation shares the census, the [RR24 grid equations](../../rr24/verify.py)
and the [RR29 mixed and equal choices](../../rr29/review/shifted.txt).
It implements independent ternary elimination with three bits per trit.
It grows all grid-vanishing readings by multiplication, retaining the
homogeneous degree at every step. For each proposed ideal it tests
independence of the new classes modulo products of earlier generators.
Only U and Z need multiplying by the relations above. The checker
then reconstructs all 972 minima and tests each projected slice.
It verifies membership of each generator modulo restricted grid readings
and computes the kernel dimension on H by restricting its displayed
basis. The dimensions match those of the generated ideals, proving
equality. This finite calculation uses the RR29 upper bound H and is
external to Lean.
