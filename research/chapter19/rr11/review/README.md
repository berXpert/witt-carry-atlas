# RR11 · The three readings missed by all twelve-point tests

Independent finite review on `e6f3a5cf1ae3bc6560a15e4d6c58812438909f2f`
with [forecast](../forecast.md) `94b8d80`. Run
`python3 -B research/chapter19/rr11/review/check.py` from the repository root.
This uses the RR8 observations and the old RR10 basis only. It needs
neither the new basis nor a search through the large affine spaces.
The claims concern this image over the ternary field. They are research
arguments with finite checks, outside Lean.

Write $G$ for depth 32808, $R$ for the remaining 132 observations,
$x=U_{-2187}$, $s=V_{-2187}$, $a=U_{-729}$, $u=U_{27}$ and
$D=U_0-V_6$ in [RR8 offsets](../../rr8/image/README.md).
On $G$, $a=-x$ and $D$ is a unit. On $R$, $a=V_6=0$.
We consider weights killing all polynomials of degree at most three.

## The grid contributes 372

By [RR9](../../rr9/planes.md), passing plane tests on $G$ gives
four reduced cubics in $z=(V_6,\ldots,V_{27})$, one for each $(x,D)$.
Each has 157 coefficients. A joint cubic requires the 112 homogeneous
cubic coefficients to agree across blocks and each of the 36 quadratic
coefficients to have zero $xD$ component. There are no other constraints
since lower terms can use both signs. Thus the extra rank is
$3\cdot112+36=372$.

Each condition follows from twelve-point tests. For two blocks differing
in one sign take the difference between their sums along $z=t b+c$
and subtract the same comparison along $z=t b$, with independent
$b,c$. This kills joint cubics by degree. On each block the line-sum
difference extracts minus the $t^2 q$ coefficient of the cubic part
at $t b+q c$. Coordinate pairs give every repeated-index coefficient.
Taking $b=e_i+e_j$ and $c=e_k$ for distinct indices then gives each
square-free coefficient. Once cubic terms agree, the alternating sum
over all four blocks of line sums at $z=t b$ compares quadratic
coefficients by polarization. These are again twelve-point tests.

## Projecting every other possibility to R

The [RR10 support classification](../../rr10/review/README.md) gives
four parallel complete lines, two with each sign, whose signed sum of
representatives vanishes modulo the common direction. Conversely this
condition gives a difference of planes sharing their midpoint line.
Every complete line has constant $x$ and then constant $a$, hence stays
in one piece. The signed sums of $x$ and $a$ vanish **on representatives**,
so the signed $x$ sum vanishes separately in each piece. A mixed test
therefore splits two and two.

For each direction on $R$ the replay groups unordered pairs of lines
by their midpoint modulo direction. A contained midpoint gives a plane.
Two different pairs at the same midpoint give a residual twelve-point
test. The 224 lines in 19 directions yield 1,492 unordered parallel pairs
and 1,521 comparisons. Plane rank is 18 and combined rank is 53.

For a mixed test the common direction must be a grid motion at fixed
$x,D$. For residual representatives $p,q$ the relative weight must be
$k=-x(p)x(q)$. The vector $p+kq$ must be a grid motion allowing $D$
to vary with $x$ fixed. This is necessary even modulo direction since
the direction itself is such a motion. It suffices as well. Choose grid
representatives with the respective signs of $p,q$ and weights $-1,-k$.
The free $z$ coordinates realize the prescribed combination and a
combination of two units realizes any prescribed $D$. Coincident grid
lines would require $k=-1$ and coincident residual lines, excluded.
Four directions qualify with 24, 12, 12 and 12 residual lines. The 126
projections have rank 24 and raise the combined rank to 58.

The kernel of restriction to $R$ consists of tests on $G$ alone. Plane
tests separate by piece. Hence twelve-point tests modulo planes have
rank **372 + 58 − 18 = 412**. The 215 twelve-point rows in the old
RR10 basis are one independent subset. They already give rank two
on the five RR8 depth indicators and observed trit, the same as all
cubic tests. The replay subtracts the constant grid values before
computing these pairings.

## Separating readings

Extend the following by zero off $R$.

$$
A=U_9u^2,\qquad B=U_9u,\qquad C=U_0u.
$$

All three kill the 58 projected dimensions. Their pairings with
[RR10 rows](../../rr10/rows.txt) 413–415, in that order, are
$(2,0,0),(0,1,1),(0,1,2)$. Thus the three readings are independent
modulo cubics. The projected full rank is 61 by the RR10 basis.
An alternative dual basis has just six nonzero sites per reading.
Index the sorted residual keys starting at zero. Each row below pairs
to 1 on its named test and zero on the others and all short tests.

| RR10 test | Value 1 | Value −1 |
|---|---|---|
| 413 | 21,22,23 | 84,85,86 |
| 414 | 42,45,48 | 43,46,49 |
| 415 | 57,60,63 | 58,61,64 |

## Lower bounds for arbitrary cubic tests

Bucket $R$ by $(x,s,V_0)$, using $(x,0,0)$ instead at depth 32814.
For a test let mass mean total weight and moment mean weighted sum.
The replay projects the full rank-61 space. All fourteen masses vanish.
The fourteen $u$ moments together with the pairings on $B,C$ form a
code of dimension three. Checking all 27 words gives antisymmetry
under bucket negation. A nonzero pairing on $C$ forces eight nonzero
moments. A nonzero pairing on $B$ forces at least six. Each such
bucket costs at least two points because its mass vanishes.

**Detecting C costs at least 24.** On $G$ all four $(x,D)$ masses are
zero by testing $a$ times $1,x,D,xD$. The four $u$ moments are
orthogonal to $x,1,xD$ by testing $au$ times $1,x,D$. Thus they are
proportional to $D$. The global $Du$ moment is zero and its residual
part is the pairing on $C$, so all four grid moments are nonzero.
This costs at least eight grid points in addition to sixteen residual
points.

**Detecting B costs at least 20.** The reading $U_9$ is constant per
bucket and odd under bucket negation. Thus the residual $U_9u$ moments
in the two $x$ halves are equal, both nonzero. Testing $U_9u$ and
$xU_9u$ gives nonzero grid moments in both halves as well. On each
grid half the mass and first moments vanish by testing $a$ times
$1,x$ times each affine reading. The $U_9^2$ moment vanishes by
testing $U_9^2,xU_9^2$ globally and using zero residual bucket masses.
Consequently the matrix of second moments on $(U_9,u)$ has rank two
in each grid half. With at most three points and zero mass and first
moments the sites are affinely dependent, hence collinear. Translating
one to zero preserves second moments and gives rank at most one.
Each grid half therefore costs four or more points, in addition to
at least twelve residual points.
