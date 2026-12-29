# RR14 · The fourteen grid points occupy six cells

Base `c4539d6c32496af15fc23b728f7596782e4f4574`, [forecast](../forecast.md)
`e18f4ab`. This is a research proof using the
[RR12 moment checks](../../rr12/bounds/README.md#grid-cost) and
[RR13 split](../../rr13/bounds/README.md). No search is needed.
Replay the finite inputs from the repository root with
`bash research/chapter19/rr12/replay.sh` and
`bash research/chapter19/rr13/replay.sh`.

Normalize the tests to quotient directions 100, 010, 001 and record
the three weights at each occupied site as one nonzero column. Denote
the standard column vectors by $e_A,e_B,e_C$. On the grid use
$x=U_{-2187}$, $D=U_0-V_6$, $q=U_9$, $u=U_{27}$. A half fixes $x$,
a block fixes $(x,D)$ and a cell fixes $(x,D,q)$. Both $x,D$ are signs.
All moments below are vector sums with these weights.

## Equations

For each cell write $l,m,n$ for its moments of $1,u,u^2$. Sum over
all cells unless the sum has a subscript specifying a block or half.
The RR12 equations give

$$
\sum_{x,D} l=\sum_{x,D} ql=0,\qquad
\sum_{x,D} q^2l=xD K,\qquad
\sum_{x,D} m=-D e_C,
$$

where the subscript $x,D$ means **hold both fixed**, and $K$ is
one common vector. Indeed the four block quadratic moments are
orthogonal to $1,x,D$ on the sign square. We also have

$$
\sum_x qm=e_B,\qquad
\sum Dqm=\sum q^2m=0,\qquad
\sum qn=-e_A .
$$

Here $\sum_x$ holds $x$ fixed. The two half moments of $qu$ coincide
because the residual $xqu$ moment vanishes. Their sum is $-e_B$,
giving $e_B$ per half in the ternary field. The other equations
follow from cubic cancellation, using the zero residual moments of
$Dqu,q^2u$ and the definition of A.

## Every cell has zero mass

In each block the mass equations force the three cell masses to be
equal, namely $-xD K$. If $K$ is nonzero, all twelve cells are
occupied. With only fourteen sites at least two blocks consist of
three singleton cells. Their nonzero block first moments imply
$K$ is parallel to $e_C$. Each half must then have a nonsingleton
cell to supply the B component of $qu$. This leaves exactly one
double in each half. The A component is zero on every singleton,
so on each double its mass and first moment vanish. Its second
moment vanishes there too, since $u^2=(i+j)u-ij$ on any two
values $i,j$. This contradicts the A component of $\sum qn$.
Hence $K=0$.

## Exactly two triples and four pairs

Every occupied cell now needs at least two sites. Both blocks in
each half are occupied by the block first moments. A half with
only two cells would have all first moments parallel to $e_C$,
contradicting its $qu$ moment. Thus each half has at least three
cells and together they have at most seven.

Consider only the A component of $m$. A half with three cells has
one block with a single cell, where that component vanishes. On
the other block the sum and the $q$ moment of that component
vanish. The two cell values of $q$ are distinct, so the component
vanishes in each cell. There is at least one such three-cell half.

If the other half has four cells, its A components have zero
$q$ and $Dq$ moments, hence zero $q$ moment in each block.
A block with at most two cells again has zero A component in
each. For a three-cell block the other block is a singleton.
The global $q^2m$ equation then gives zero A component of the
second $q$ moment on this three-cell block. Interpolation at
all three ternary values of $q$ forces the A components of $m$
to vanish individually here as well.

Consequently only cells with at least three sites can have a
nonzero A component of $n$. At least two such cells are needed.
Indeed $\sum xn=0$ by testing $U_{-729}u^2$, supported on the
grid with $U_{-729}=-x$ there, whereas $\sum qn=-e_A$.
Fourteen sites therefore force exactly six cells with two triples
and four pairs.

Each half has a single cell in one block and two cells in the other.
In the single cell $m$ is a nonzero multiple of $e_C$. In the split
block the B components of the two first moments sum to zero
and their $q$ moment equals one, so both are nonzero. Thus each
pair uses distinct $u$ values and has zero A weights by its mass
and first moment. Each triple must use all three $u$ values to
give a nonzero A second moment. Zero mass and first moment
make its three A weights equal and nonzero. In particular the
A test uses exactly six grid sites in every optimum.
