# RR30 · The two unshifted cases

Base `813ca3a230755ceab122114280c7c08ae98f09ab`. Use the 56 silent
histories of [RR29](../../rr29/README.md), absolute degrees through
$6561+c$ and $10935+c$, with $c=36$ or the zero-shift control at
$c=45$. Work in the homogeneous parent compatibility algebra
$A=S/(I_G+I_R)$ at $c-3$, keeping the grid fixed. The kernels here
are those of the maps from A to the projected slice quotients.

## Generators

Write $X=U_0$, $Y=U_9$, $v=U_{27}$, and Z for the homogenizer.
The class of $V_0$ is zero by the grid equations. Thus the linear
form $U_0+V_0+2\sigma U_9$ from RR29 represents
$L_\sigma=X-\sigma Y$ for the sign $\sigma=U_{-2187}V_0$ on the
compulsory half of the opposite chart O. This sign is a parameter
of the selected sites, evaluated before taking the quotient.

| Cut | Slice sizes | Kernel at zero | Kernel at either nonzero value |
|---|---|---|---|
| 36 | 38, 18, 18 | 0 | $(X,Y)$ |
| 36 | 32, 21, 21 | $(L_\sigma)$ | $(X,Y)$ |
| 45 control | 74, 54, 54 | 0 | $(X,Y)$ |
| 45 control | 68, 57, 57 | $(L_\sigma)$ | $(X,Y)$ |

All listed generators are minimal. The kernels have no constants,
and their degree-one dimensions equal the number of generators.

## Parent-to-O algebra

Let N denote the kernel of the map from A to the grid-versus-O
quotient. At both parents there is a graded module decomposition
with generators X and Y in degree one

$$
T=\mathbf F_3[Z,v]/(Z^2,v^3),\qquad
N=X\cdot(T/(v^2))\oplus Y\cdot T .
$$

The [checker](check.py) computes ternary ranks on the parent
observations with the [RR28 operations](../../rr28/ops.py).
It represents a degree-d polynomial by its reading at Z equal to
one and reduces modulo readings of grid equations **in degree d**.
For instance Z squared has constant reading one and is zero in
degree two. The same reading in degree zero is nonzero.

Both $L_\sigma$ vanish modulo grid readings on O, so X and Y
belong to N. The checks give $Z^2=v^3=0$ in A and $Xv^2=0$.
On X and Y every jet coordinate except $U_{27},V_{27}$ acts by
zero, while $V_{27}$ acts by $-v$. This reduces all products to
the ten displayed module monomials. Their ranks in degrees one
through four are $2,4,3,1$, equal to their respective counts
and the full dimensions of N by subtraction. The higher differences
vanish through saturation. This proves the decomposition and
$N=(X,Y)$, including the action of all variables.

## Passing to the slices

Each nonzero slice in the two unshifted cases projects into O,
and its defect equals the O polynomial by RR29. Hence its kernel
is exactly N. For the first row of each case the zero slice retains
the full parent dimensions, giving zero kernel.

In the other rows the zero slice lies in the compulsory O half
together with the equal and mixed charts. On this union the raw
form $U_0+V_0+2\sigma U_9$ vanishes pointwise. Its ideal is free
on $L_\sigma$ over T, since the projection onto the Y summand
multiplies by the unit $-\sigma$. Thus its dimensions are
$1,2,2,1$ in degrees one through four, exactly the kernel dimensions
from RR29. No higher generator is needed. In particular the two
sign ideals intersect in the common span of $Yv^2$ and $ZYv^2$,
since a multiple agreeing for opposite signs must have zero
X component.

From this directory run
`python3 -B check.py /path/to/cuts | diff -u expected.txt -`
with pipefail enabled on the regenerated RR28 keys. This finite
calculation uses the RR29 classification for the slice dimensions.
