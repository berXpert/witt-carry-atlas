# RR39 · The joint offset 57 changes the defect in both directions

The cubic compatibility cost falls from **56 to 55**. Three old
conditions disappear and two new ones enter. The grid triples while
each of the 2,520 residual observations has exactly one lift. Even
a bijection on residual sites can therefore change the defect.

[Plan](plan.md) · [Frozen prediction](freeze.md) · [All degrees](forecast.txt) ·
[Carry equations](carry/README.md) · [Independent census](review/README.md) ·
[Lean boundary](formal/README.md) · [Chapter assessment](../ASSESSMENT.md)

## What the carry equations predict

Start from the RR25 joint measurement on the 56 silent fifteen-unit
histories at base SHA 8dbe651e0d8c6e6cc7f5a35f93fd3d0a8e28f4b1.
Extend both heads through absolute degrees 6618 and 10992 under the
same invertible ternary substitution. Put $x=U_{-2187}$, $s=V_{-2187}$,
$v=U_{27}$, $p=U_{51}$, $q=V_{51}$ and $h=U_{54}$.

On the grid the eighteenth parameter enters $V_{57}$ with unit
coefficient $-x$ and cancels in the sum. On the residual only slot
51 feeds 57 from below. Its multiplier $\alpha^2-\beta$ also shifts
slot 27. Eliminating it using the [raw identities](carry/README.md)
gives the new coordinates on the residual

$$
a=U_{57}=p^2(U_{45}-v),\qquad b=U_{57}+V_{57}=x(p+q)v.
$$

Here $a$ is supported on the equal chart and $b$ on mixed zero.
Thus $ab=0$. On the grid $a$ is free and $b=0$.

## A transition rule independent of the offset

Suppose a ternary parent grid extends by the full line $(a,0)$,
and the residual extends by a graph $(a,b)$ with $ab=0$ there.
Identify residual sites by projection. Let $C_d$ be the span of
degree at most d readings on the old residual and $K_d$ the readings
there of polynomials of that degree vanishing on the old grid.
Use zero spaces in negative degrees. For the child,

$$
\begin{aligned}
C'_d &= C_d+aC_{d-1}+a^2C_{d-2}+bC_{d-1}+b^2C_{d-2},\\
K'_d &= K_d+aK_{d-1}+a^2K_{d-2}+bC_{d-1}+b^2C_{d-2}.
\end{aligned}
$$

Indeed mixed powers vanish and each cube reduces to its variable
on both charts. On the grid the b terms vanish. The remaining three
coefficients must vanish separately by interpolation along every
full line. Conversely each displayed summand has a polynomial lift
with the required degree and vanishing properties.

The cost is the dimension of $C_d/K_d$ since two local readings
glue exactly when their residual difference after lifting the grid
reading belongs to $K_d$. The natural map to $C'_d/K'_d$ has kernel
$(C_d\cap K'_d)/K_d$ and cokernel $C'_d/(C_d+K'_d)$. Denote their
dimension series by L and N. [Lean](formal/README.md) proves the
underlying exactness under the equation inclusion hypothesis.
The chart argument and the finite dimensions are external.

[The predictor](predict.py) multiplies in the old RR25 parameter
boxes and reduces these sums before any transformed child census.
For $B=1+t+t^2$ it gives

$$
L=t^2(1+t)^2B,\quad N=t(1+t)B,\qquad
\boxed{D_{57}=D_{54}+t(1+t)B(1-t-t^2)}.
$$

The coefficients from degree zero are
$(1,10,29,55,81,97,96,75,45,20,6,1)$, then zero.
Both invariance and the full product $BD_{54}$ fail. They would
predict cubic costs 56 and 93 respectively. The chapter formula is

$$
H_X(d)=[t^d]\frac{(1+t)^2 B^{18}}{1-t}+\dim C'_d-[t^d]D_{57}.
$$

All three inputs use local means of computation. The joint rank
serves as a test through degree four.

| Degree | Grid | Residual | Old cost | Lost | Gained | New cost | Joint |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 21 | 21 | 9 | 0 | 1 | 10 | 32 |
| 2 | 229 | 115 | 28 | 1 | 2 | 29 | 315 |
| 3 | 1,711 | 350 | 56 | 3 | 2 | 55 | 2,006 |
| 4 | 9,787 | 740 | 84 | 4 | 1 | 81 | 10,446 |

## What disappears and what enters

These representatives were found **after** the freeze. With Z the
homogenizing variable, [direct elimination](verify.py) certifies bases

$$
\begin{array}{ll}
\text{kernel}&g Z^i v^j h^k,\quad g=U_9 v,\quad i,j=0,1,\ k=0,1,2,\\
\text{cokernel}&a Z^i h^k,\quad i=0,1,\ k=0,1,2.
\end{array}
$$

In particular the lost cubics are $gZ,gv,gh$ and the gains are
$aZh,ah^2$. To see why g dies put $F=U_{-729}+x$. On the residual

$$
g+F(x-U_{-243}+v-U_{45}+a)-(p+q)V_{57}+(s-x)U_{45}=0.
$$

Here $F,p+q,s-x$ vanish on the grid. On special sites $v=-x$
cancels the first x. On equal sites $a=U_{45}-v$ and
$U_{45}\in\{0,x\}$ with $s=x$ and $p+q=0$.
On opposite sites $U_9=-x$ and $s=-x$ cancel the v and
$U_{45}$ terms respectively. On mixed zero sites $U_{45}=0$
and $qV_{57}=xv$. Thus the expression gives a child grid equation
reading g on the residual. Independence modulo the old equations
and completeness of both lists are checked in each degree.

## Test and scope

The audit code at b748c6a preceded the forecast at 020ba91.
The subsequent compressed census accounts for 43,391,094,768
labeled substitutions, 1,549,684,476 sites and fiber loss
41,841,410,292. Every multiplicity agrees. It uses the same integer
ghost generator and history selection, with separate transformation
and Newton rank calculations. For higher degrees the verifier builds
the grid ideal on the regenerated residual keys in each width,
using RR25 grid equations plus the new linear sum. It compares the
paired spaces, every forecast column and saturation at degree 38.
The residual spaces both fill by degree 12. No full billion-row
matrix is required. The graph criterion applies under its stated
hypotheses. Whether later carries satisfy them remains open.

Run from the repository root

~~~sh
bash research/chapter19/rr39/replay.sh
~~~
