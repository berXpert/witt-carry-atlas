# Why the plane test returns

[Recompute](planes.py) · [Eleven planes](planes.txt) · [Lean scope](formal/README.md)

Use the [RR5 census](../rr5/ghost/rows.txt) at all 21,760 ties. Multiply
the slots by x. Both choices of x give the same set of (point, depth)
at fixed sign product $r=xs$. Merge depths seen at a common point,
transitively. A function of depth descends to the image precisely when
it is constant on each resulting class.

## A tree of equalities

Each certificate row gives the trits of the class counts modulo three,
then three actual points a, b, c. Its nine points are
$a+i(b-a)+j(c-a)$ for ternary i and j. The search completes pairs of
parallel lines by their negative sum, using the [RR5 counts](../rr5/budget.txt)
at seven pairs. It checks all nine points are distinct and reachable.
Among the resulting rows, take independent ones, preferring fewer
nonzero entries. **Every selected row is a difference.** For example,
the first equal-sign row 000210000 equates the values at 32724 and
32778.

A cubic restricted to such a plane sums to zero. Each monomial has
one exponent at most one, and summing over that coordinate kills it.
Draw an edge between the two classes of each row. With classes numbered
in the order printed, starting at zero, the edges are

| Signs | Tree on the classes after depth 30618 |
|---|---|
| Equal | 3–4, 2–7, 2–6, 2–4, 1–8, 1–7, 1–5 |
| Opposite | 2–3, 1–5, 1–4, 1–3 |

Thus every later value must agree. Conversely, for normalized first
pair $(a,b)$, the [first graph row](../../chapter18/support/check.py)
is $z=r+a+rb$. The replay checks that it is nonzero exactly at depth
30618. The quadratic $q+(p-q)z^2$ supplies any initial value p and
common later value q. With m classes this leaves exactly two free values,
so the $m-2$ plane rows are minimal.

## Why one basis per sign suffices

Every shorter prefix coarsens the classes, leaving 30618 alone. Pull
a readable function back to the full cut. The tree forces its later
values to agree. Equivalently project the planes with multiplicities.
An affine projection either gives nine distinct points or every
multiplicity is divisible by three. The latter contributes zero. The
replay checks ranks 0, 1, 2, 7, 7, 7, 7 and 0, 1, 2, 4, 4, 4, 4 at
prefixes one through seven. This argument only treats functions of
depth. General functions on the reachable points need separate tests.
