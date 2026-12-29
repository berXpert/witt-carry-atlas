# RR30 · Linear and quadratic generators suffice for every RR29 kernel

[Scope](plan.md) · [Unshifted cases](bounds/README.md) · [Actual 45](review/README.md) · [Joint check](verify.py) · [Output](expected.txt) · [Lean](formal/README.md) · [Replay](replay.sh)

**The sign-dependent linear form generates the split zero-slice kernel
at 36 and in the zero-shift control. At actual 45 it needs one additional
quadratic. No kernel requires a new generator in degree three or above.**

Base `813ca3a230755ceab122114280c7c08ae98f09ab`. Use all 2,484
[RR29 minimum supports](../rr29/README.md) from the 56 silent histories
through absolute degrees $6561+c$ and $10935+c$. Slice by $a=-U_c$
and project to the parent at $c-3$. The control resets the offset-45
pair on the equal-sign chart. Each minimum contributes three slice
occurrences. The counts include repeated projections.

## Minimal generating sets

At the parent let G be the fixed grid, R all residual sites and S the
projected slice. Work in the homogeneous compatibility algebra
$A=\mathbf F_3[Z,U_i,V_i]/(I_G+I_R)$ with homogenizer Z. The kernel
of restriction from the parent to the slice is the graded ideal
$J(S)=(I_G+I_S)/(I_G+I_R)$ in A. The lists are minimal **in A**.

Put $X=U_0$, $Y=U_9$, $v=U_{27}$ and $L_\sigma=X-\sigma Y$.
The compulsory half has sign $\sigma=U_{-2187}V_0=\pm1$ on its
sites. This is a parameter fixed before passing to A. The RR29 linear
form has class $L_\sigma$ because $V_0$ is a grid equation.

| Case | Slice sizes in order 0, 1, 2 | Minima | Zero-slice generators | Generators at either nonzero value |
|---|---|---:|---|---|
| 36 | 38, 18, 18 | 126 | none | $X,Y$ |
| 36 | 32, 21, 21 | 252 | $L_\sigma$ | $X,Y$ |
| 45 | 70, 57, 57 | 324 | $Xv$ | $Y,Xv,XZ$ |
| 45 | 66, 59, 59 | 324 | $Xv,Yv$ | $Y,Xv,XZ$ |
| 45 | 64, 60, 60 | 324 | $L_\sigma,Xv$ | $Y,Xv,XZ$ |
| 45 control | 74, 54, 54 | 378 | none | $X,Y$ |
| 45 control | 68, 57, 57 | 756 | $L_\sigma$ | $X,Y$ |

In each signed row the signs divide the count equally. In the
[output](expected.txt) `+` and `-` mean $X-Y$ and $X+Y$ respectively.

## The common algebra behind the seven profiles

Write $u=U_{18}$ and $w=U_{36}$, omitting w at parent 33. The two
parent algebras have the following presentation, with every variable
in degree one and all terms involving w omitted at 33.

$$
A \simeq \frac{\mathbf F_3[Z,X,Y,v,u,w]}
{(Z^2,v^3,u^3,w^3,X^2,XY,Y^2,Xu,Yu,Xw,Yw,Xv^2)}.
$$

The [calculation](verify.py) checks that each relation is a grid
reading on R in its own degree. The remaining monomials are independent
modulo grid readings and span each degree through ten, where the
monomial list is empty and the readings of grid equations fill all
functions. This proves the presentation for these cutoffs.

Let N be the kernel of restriction to the opposite-sign chart O.
The restrictions of X and Y vanish in that quotient. Their ideal
has the full dimension difference $2t+4t^2+3t^3+t^4$. Thus N is
a square-zero ideal common to both parents. As a graded module,

$$
T=\mathbf F_3[Z,v]/(Z^2,v^3),\qquad
N=X\cdot(T/(v^2))\oplus Y\cdot T .
$$

RR29 gives $J(S)\subseteq N$. The second map, from the slice quotient
to the chart quotient, has kernel $N/J(S)$ in $A/J(S)$. Its minimal
generators are the surviving independent linear classes of X and Y.
Use both if J has no linear part, X alone if the linear part is
spanned by Y or $L_\sigma$, and none if both are killed.

## Why the quadratic terms are necessary

For each degree d the number of new generators equals
$\dim J_d/(A_1J_{d-1})$. In the unshifted split cases the projection
of $L_\sigma$ to the Y summand makes its ideal free over T. Its
dimensions $1,2,2,1$ exhaust the kernel in degrees one through four.

At actual 45 with 64 zero-slice parents, the linear generator supplies
$L_\sigma Z$ and $L_\sigma v$ in degree two. The third dimension
requires $Xv$. Together these also supply $Yv$. In particular the
two signed ideals intersect in the 66-parent ideal $(Xv,Yv)$.
The 70-parent ideal $(Xv)$ lies inside it. In the two unshifted
split cases the sign ideals instead intersect in $(Yv^2)$.
In all three split cases the two signs agree from degree three onward.

On actual nonzero slices the linear generator Y gives $YZ,Yv$.
Both $Xv$ and $XZ$ are needed to reach dimension four. Although
Z evaluates to one in the affine chart, multiplying by Z raises
degree. The class X survives on this slice while XZ vanishes.
All higher products follow from the displayed module basis.

## Verification and scope

Run `bash research/chapter19/rr30/replay.sh` from the repository root.
The replay rebuilds the integer ghost census and the RR28 and RR29
support tests. It checks generator membership on all 7,452 occurrences
by restriction modulo grid readings. For each proposed ideal it
checks independence modulo earlier products and compares its full
graded dimension with the restriction loss. Beyond degree four
the parent and O dimensions agree, so the kernels vanish.
A [second implementation](review/check.py) independently performs
ternary elimination on the 2,916 actual-45 occurrences using the
same census and RR29 charts.

[Astra Lean](formal/README.md) proves the abstract generation and
irredundancy criteria. The presentations, numerical ranks and
generator lists are finite research results outside Lean.
