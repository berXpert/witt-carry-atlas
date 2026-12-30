# Chapter 16 · One deficient triple on a regular hexagon

**Proposed resolution of [C16.98](../../chapter16/loss/polygon.md).**
For six ternary digits in natural cyclic order on a regular unit hexagon
and one numerical output at its center, the exact cost of both $[2,19]$
and $[2,20]$ is **six** in units of $\log_2 3$. Finite networks may
have auxiliary sites and cycles simultaneously. The shortest contiguous
window retaining this cost and identifying every word has width **ten**.

This is a written argument plus finite rank checks, subject to review.
It uses the [exact wire model](../../chapter16/geometry.md) over $\mathbb F_3$
with pairwise wires of **integer** dimension, free local linear maps,
and one copy of the output. It makes no assertion about asymptotic
rates, approximation, bundled copies or a clustered placement.

## The finite inputs

The columns below are the ranks of each triple against the remaining
digits and the output degrees. Coordinates are unaugmented. The first
row is a control beyond the argument's scope.

| Inclusive window | Distinct words' transcripts | 123 | 234 | 345 | 456 | 561 | 612 |
|---|---:|---:|---:|---:|---:|---:|---:|
| $[2,18]$ | 352 | 27 | 27 | 27 | 27 | 26 | 25 |
| $[2,19]$ | 365 | 27 | 27 | 27 | 27 | 27 | 25 |
| $[2,20]$ | 393 | 27 | 27 | 27 | 27 | 27 | 26 |
| $[172,181]$ | 729 | 27 | 27 | 27 | 25 | 27 | 27 |

The [replay](hexagon.py) uses Chapter 15 integer ghosts and direct
elimination, separate from the [polygon](../../chapter16/loss/polygon.txt)
and [window](../../chapter16/compress/planes.txt) tables. It checks all
2,179 width-nine windows inside degrees $0,\ldots,2186$. Each has a
collision. A shorter identifying interval would extend to an identifying
nine, so the last row proves minimality once its cost is known.

## A correction to the integrated cut bound

Suppose five cyclic triples have rank 27 and the sixth has rank at
least 25. Rotate so the exceptional triple is centered on unit vector
$u_1$. Take normals $u_2,u_3$ at 60 and 120 degrees from $u_1$, so
$u_1=u_2-u_3$. For almost every line orthogonal to one of these,
the side away from the output has $k=0,1$ or $3$ digits. Its rank
is $3^k$ except possibly for the exceptional triple in direction 1.
Each singleton lies in a full triple, hence has full rank.

For each cut let $P$ be the product of dimensions of crossing wires.
Its rank cannot exceed $P$. Set
$$
h(P)=v_5(P)+v_{13}(P),\qquad \delta=\tfrac12\log_3(27/25).
$$
This counts factors with multiplicity, so it adds across wires.
The inequalities needed in the three directions are
$$
\log_3 P\ \ge\
\begin{cases}
 k-\delta h(P) & (u_1),\\
 k+\delta h(P) & (u_2,u_3).
\end{cases}
$$

* In direction 1 the only exceptions to $P\ge 3^k$ are $P=25,26$
  for the exceptional triple. At 25 the penalty is exactly $2\delta$.
  At 26 one factor of 13 suffices since $26^2\ge25\cdot27$.
* For a full cut, $h=0$ is immediate. If $h=1$ the product is
  divisible by 5 or 13. For $k=0,1,2,3$ it is at least $5,5,10,30$
  respectively, hence $P/3^k\ge10/9>3^\delta$. If $h=2$, then
  $P\ge25$ and, for $k=3$, $P\ge50$ since it must be a multiple
  of 25, 65 or 169 above 26. These suffice for $3^{2\delta}=27/25$.
  For $h\ge3$, $P\ge5^h\ge27\cdot3^{h\delta}$.

Integrate over all signed offsets and sum the directions. A wire with
displacement $e$ and dimension $D$ contributes correction
$$
\delta h(D)\bigl(|u_2\cdot e|+|u_3\cdot e|-|u_1\cdot e|\bigr)\ge0
$$
by the triangle inequality. Thus the discounted cuts cannot lower
the total bound. The integral of $k$ summed over directions is 12,
since each vertex contributes $1+1/2+1/2$. The sum of a wire's three
absolute projections is at most $2\|e\|$, by maximizing the norm of
the eight signed sums of normals. Therefore twice the cost is at least
12. Six dimension-three spokes attain six.

[Next test](../../chapter16/compress/README.md) · At $[2,18]$ two
directions may need a discount for the same factor 13. The argument
above does not pay for both. Seek a different lower bound or an explicit
network costing less than six. This is independent of the joint width
question for four or five vertices.
