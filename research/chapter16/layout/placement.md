# A placement theorem for triangular readings

Use a prime field and $n\ge3$. Inputs occupy sites 1 to n in order.
Reading i equals a nonzero constant times digit i plus a function of
earlier digits. Both output blocks carry a leading constant one.
Write $a=\lfloor(n-1)/2\rfloor$ and $b=a+1=\lceil n/2\rceil$.

## Exact costs and directional bounds

For a fixed partition let $R_j,S_j,T_j$ be the ranks across the interval
from j to j+1 with both output indices to its right, both to its left,
or one on each side, respectively. For sites l and r the rank used is
R before l, T from l up to r (exclusive), and S thereafter.
The sum of log ranks is exact. The cut lower bound follows by multiplying
crossing wire dimensions. Successive rank factorizations, grouping
indices at the same site, attain all bounds together by the
[line argument](../cost/README.md). Empty sites can pass the bond
unchanged. The algorithm minimizes the products before taking logs.

Fix the non-final output index at its constant coordinate and select
the last reading on the other index. This leaves the same scalar
matrix at every cut, regardless of assignment. Its rank $s_j$ is
a lower bound. A triangular last reading gives
$$
s_j\le u_j=\min(p^j,1+p^{n-1-j})\quad(0\le j<n),\qquad s_n=u_n=1.
$$
See the [single-square criterion](../late/README.md) for when the
scalar reading attains this bound.

## An upper bound achieved by an early group

Pick any nonempty subset of readings 1 through a as the left block.
Place it at $l\ge\max L$ with $l<b$ and place its complement at b.
The full layout rank at each interval is at most $u_j$.

1. For $j<l$ there are only $p^j$ input rows.
2. For $l\le j<b$ the left output depends only on the prefix.
   For a given prefix its different left-index rows are scalar
   multiples of the row at the constant index. Thus at most
   $p^j$ rows are needed. In both ranges $u_j=p^j$.
3. For $b\le j<n$ both output indices are on the left. The
   early factor can again only multiply each prefix row by a scalar.
   All remaining suffix functions are independent of the last digit
   except for the last reading, which adds a multiple of that digit.
   Functions of the first $n-1-j$ suffix digits plus the last digit
   span at most $p^{n-1-j}+1=u_j$ dimensions.
4. After the last digit the rank is one.

The same bound holds with those blocks together at b, or with a
single augmented vector at b. Thus **if $s_j=u_j$ at every cut**,
these choices attain the global lower bound even against arbitrary
partitions and placements of the specified kind. This applies at
ternary lengths 3 through 10 except seven. At length seven the
last reading gives rank 26 instead of 27 at cut three, so this
particular certificate does not determine optimality there.

A stronger comparison needs no saturation. Start with an augmented
single vector at b. Split off any group as above. Before l the cross
products could in principle raise ranks relative to the single vector.
In contrast, compared with **the same product together at b**, moving
the early block to l can never increase cost. Only intervals from l
through b−1 change. Their new rank is the rank with just the other
factor, by proportionality and the constant index. This is a submatrix
rank of the original unfolding. This comparison holds for any
$l<r$ in place of l and b when all early indices are at most l.

## What placement can change asymptotically

For a fixed tensor, moving a dimension-d index across an interval
changes rank by at most a factor d in either direction. Reshape d
blocks from horizontal to vertical concatenation. Both ranks lie
between the maximum and sum of block ranks. Thus moving the two
indices distances $D_L,D_R$ changes cost by at most
$$
D_L\log_2(1+|L|)+D_R\log_2(1+|R|).
$$
Within the input line and adjacent endpoints this is $O(n\log n)$.
The [Lean inequalities](../neighbors/README.md) concern neighboring
**input** cuts. The output reshaping argument above is a written proof.

More generally each individual reading can be selected by fixing
output coordinates. Hence the original single-vector rank at any
cut is at most n times the layout rank there, by concatenating all
n scalar matrices. The extra interval before digit one only adds
nonnegative cost. The optimal distinct-site cost is therefore at least
the old numeric cost minus $n\log_2 n$. Its upper bound by the early
construction is the sum of $\log_2 u_j$, with leading term
$\lfloor(n-1)^2/4\rfloor\log_2 p$ and a bounded remainder.
If [C16.55](../central/limit.md) holds, the optimal two-site ratio
also tends to one half. This implication leaves the limit itself open.
