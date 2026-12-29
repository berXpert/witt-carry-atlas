# RR31 · Classes lost on every slice but retained jointly

[Scope](plan.md) · [Parent embedding](bounds/README.md) · [Full child kernel](review/README.md) · [Interpolation tests](verify.py) · [Output](expected.txt) · [Lean](formal/README.md) · [Replay](replay.sh)

**At actual offset 45 every minimum support loses the quadratic
$U_0U_{27}$ on each slice separately, yet retains it jointly.**
Its multiple by the homogenizer also survives jointly. Those two
classes span the entire parent obstruction common to all 972 minima.
At 36 and in the zero-shift control some minima retain all parent
classes on the zero slice alone.

Base `05d4b38460ddf8556bffed4414b15704ed580d18`. Keep the
[RR29](../rr29/README.md) 56 histories, common substitutions, fixed
grids and distinct keys through absolute degrees $6561+c,10935+c$.
At $c=45$ the control resets the final pair on the equal-sign chart.
The parent cutoff is $c-3$.

## The complete parent answer

In the [RR30 parent algebra](../rr30/README.md) A put $X=U_0$,
$Y=U_9$, $v=U_{27}$ and $L_\sigma=X-\sigma Y$. Here Z homogenizes
the readings and $\sigma=U_{-2187}V_0$ labels the compulsory half
before taking the quotient. For a minimum F let $J_r$ be the kernel
on the parents selected at $a=-U_c=r$. Define $H=J_0\cap J_1\cap J_2$.
A zero class on a slice means that a grid equation of the given
degree agrees with its readings there. Its values need not be zero.

The [embedding proof](bounds/README.md) gives an injection from A
into the child compatibility quotient B. Restriction to F preserves
B. Thus the desired parent classes are **exactly the nonzero elements
of H**. Parentheses below denote homogeneous ideals in A. Dimensions
are listed in degrees one through four, with zero elsewhere.

| Case | Slice sizes | Minima | H | Dimensions | Total |
|---|---|---:|---|---|---:|
| 36 | 38, 18, 18 | 126 | 0 | 0, 0, 0, 0 | 0 |
| 36 | 32, 21, 21 | 252 | $(L_\sigma)$ | 1, 2, 2, 1 | 6 |
| 45 | 70, 57, 57 | 324 | $(Xv)$ | 0, 1, 1, 0 | 2 |
| 45 | 66, 59, 59 | 324 | $(Xv,Yv)$ | 0, 2, 3, 1 | 6 |
| 45 | 64, 60, 60 | 324 | $(Xv,Yv,ZL_\sigma)$ | 0, 3, 3, 1 | 7 |
| 45 control | 74, 54, 54 | 378 | 0 | 0, 0, 0, 0 | 0 |
| 45 control | 68, 57, 57 | 756 | $(L_\sigma)$ | 1, 2, 2, 1 | 6 |

Each signed row divides equally between signs. In total 1,980 of
2,484 supports have a nonzero H. Counts include the control as a
separate experiment.

At 36 and in the control both nonzero slices kill $N=(X,Y)$, which
contains the zero-slice kernel. At actual 45 they kill $(Y,Xv,XZ)$,
containing all of N from degree two onward. Intersecting therefore
deletes just the linear part of the zero-slice kernel. In the 64-parent
case $vL_\sigma$ is already in $(Xv,Yv)$ and the independent signed
quadratic $ZL_\sigma$ remains. Both signs agree from degree three.
In particular the displacement moves the first sign distinction in H
from degree one to degree two.

## Exactly how much degree is missing?

Suppose a nonzero homogeneous class f of degree d belongs to H.
The least extra degree for one child grid equation to match f on
all of F is

$$
\boxed{\min\{j: Z^jf=0\} =
\begin{cases}1 & f\in ZA,\\2 & f\notin ZA.\end{cases}}
$$

Homogenization converts joint agreement at degree $d+j$ into vanishing
of $Z^jf$ in B. The parent embeds, and the RR30 basis gives
$\ker(Z:A\to A)=ZA$ and $Z^2=0$. Divisibility is tested in A.
For example $ZL_\sigma$ at 64 is divisible by Z even though
$L_\sigma$ lies outside H. At every actual-45 minimum, $Xv$ needs
two extra degrees and $ZXv$ needs one.

There is a stronger interpolation test. Let $K_i$ consist of parent
grid readings of degree at most i, zero for negative i. On selected
sites the transverse coordinate b vanishes. A joint grid reading
has form $g_0+ag_1+a^2g_2$. At degree d its coefficients must lie in
$K_d,K_{d-1},K_{d-2}$ respectively. Independent degree-d matches
permit all three coefficients in $K_d$. This costs at most two
additional degrees by ternary interpolation. The [exhaustive check](expected.txt)
also finds that the intermediate caps $K_d,K_d,K_{d-1}$ suffice
for exactly $H\cap ZA$. Thus even when the three local matches must
still have degree at most d, suitable choices attain the same minimum.

The [checker](verify.py) tests every ternary combination in the
graded pieces of N on every support. It uses representatives
$X-V_0$ and $Y+U_{-2187}+V_3$ that vanish on the compulsory half
of O. This changes each representative by a grid reading. Since that
half occurs on all three slices, each interpolation coefficient must
vanish there too. Elimination with those sites last gives precisely
these supported grid spaces. The checker intersects the three
local tests and solves the joint systems with both sets of caps.

## Allowing the new coordinate

If the reading itself can involve a, write $Q=A/N$ using its RR30
monomial representatives. In B one has $a^3=aY=0$ and $aX=-Xv$
at actual 45, with $aX=0$ in the other two cases. The [full answer](review/README.md)
as a graded vector space is

$$
\ker\left(B\longrightarrow\prod_{r=0}^2 A/J_r\right)
=H\oplus aZQ\oplus a^2Q .
$$

Indeed substituting $a=rZ$ kills the square term, and adding and
subtracting the two nonzero restrictions isolates the constant and
linear terms. The last two summands add 27 dimensions at 36 and 81
at either 45 case, even when H is zero. These dimensions are summed
over degrees.

Run `bash research/chapter19/rr31/replay.sh` from the repository root.
[Lean](formal/README.md) proves the abstract interpolation tests,
the obstruction criterion and the conditional injection. The concrete
embedding, charts, intersections and exact degree costs are finite
research results. The obstruction measures failure to combine grid
equations under a degree bound. A general cohomological interpretation
remains open.
