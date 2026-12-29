# RR15 · A common direction in all thirty coordinates

Base `9a4fdc68cf50079063fcb0c783dcc0de724ccb2e`, [forecast](../forecast.md)
`715b4ab`. This research proof needs no search. Its inputs are the
[RR14 cell theorem](../../rr14/grid/README.md) and the grid selector
verified in the [RR11 image check](../../rr11/review/check.py).
Replay the earlier finite calculations from the repository root with
`bash research/chapter19/rr14/replay.sh` and
`python3 -B research/chapter19/rr11/review/check.py`.

**Theorem.** On every optimal 37-site union there is a single vector
$v$ in the ambient ternary 30-space with $U_{27}(v)=1$ such that each
occupied grid cell $i$ lies on a line $b_i+t v$. Both triples fill
their lines. The four pairs each occupy two points of theirs.

## What the cell theorem supplies

Normalize the three tests to quotient coordinates 100, 010, 001.
At a site $p$ let $W(p)$ be the column of their three weights.
The vector sum of $W(p)f(p)$ over the full image is zero for every
polynomial $f$ of total degree at most three.

Use $x=U_{-2187}$, $a=U_{-729}$, $D=U_0-V_6$, $q=U_9$ and $u=U_{27}$.
On the grid $x,D$ are signs and $a=-x$. On the residual set $a=0$.
A cell fixes $(x,D,q)$. By RR14 each half $x=h$ has three occupied
cells. Of the six cells in total, two are triples and four are pairs.
Within each cell the $u$ values are distinct. The A weights vanish on
pairs and are constant and nonzero on each triple.

For $m_i=\sum_{p\in i} W(p)u(p)$ we have
$$
\sum_{p\in i}W(p)=0,\qquad
\sum_{i:(x_i,D_i)=(h,d)}m_i=-d e_C,\qquad
\sum_{i:x_i=h}q_i m_i=e_B,
$$
where $e_B,e_C$ are the second and third coordinate vectors.

## Each triple is collinear

Fix any coordinate $y$ of the observation and write
$Y_i=\sum_{p\in i}W(p)y(p)$. Test $a y$ times each of $1,x,D,q$.
All four products have degree at most three and vanish off the grid.
Consequently
$$
\sum_i x_i f_i Y_i=0 \quad(f=1,x,D,q).
$$
In the A component only the two triples can contribute. Write their
contributions for $f=1$ as $z_1,z_2$. We have $z_1+z_2=0$.
The two cell labels differ in at least one coordinate $f$ among
$x,D,q$. Then $f_1z_1+f_2z_2=0$ forces both contributions to vanish.
The common A weight on each triple is a unit, so its three $y$
values sum to zero.

For $u=0,1,2$ the zero sum gives $y(2)=2y(1)-y(0)$ over the ternary
field. Thus $y$ is affine in $u$ on each triple. On a pair the same
conclusion follows by interpolation at two distinct values. Write
$y=b_{i,y}+s_i u$ on each cell. Zero mass now gives $Y_i=s_i m_i$.

## The slopes agree

Using $f=1,x$ gives both the difference and sum of the two half
totals of $Y_i$ equal to zero. Since two is a unit, each half total
vanishes. Thus for each sign $h$,
$$
\sum_{i:x_i=h} s_i m_i=0.
$$
The three columns $m_i$ in this half sum to zero by the two block
equations. They span at least two dimensions because their span
contains both $e_C$ and $e_B$. The kernel of the three-column matrix
is therefore exactly the span of $(1,1,1)$. The three slopes agree,
say with value $s_h$.

Finally $f=q$ gives
$$
0=\sum_i x_i q_i Y_i=(s_{+1}-s_{-1})e_B .
$$
The two half slopes agree as well. Taking their common value for
each coordinate $y$ gives $v_y$, with $v_u=1$. The intercepts at
$u=0$ give the six $b_i$. The labels $x,D,q$ stay constant along
each line, so distinct cells give distinct lines.

The argument uses no choice of excess allocation. It applies equally
to IDs 01, 18 and 26. Its direction is uniquely normalized within
a given union by any occupied pair. The argument alone does not
compare the directions of different unions.
