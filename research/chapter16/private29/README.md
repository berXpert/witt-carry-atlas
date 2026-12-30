# The regular hexagon already costs six at [2,14]

Cycle 29 · Base `3ab0fc8c66effa88267fb48eab5a14f7fac682cc`.
Written proof with [exact finite checks](check.py) and [results](results.txt).

Take the [same model](../neighbors28/README.md). Six ternary digits
in order lie on the unit circle and the output at the center consists
of coefficients in $[2,K]$. Allow arbitrary finite auxiliary sites
and cycles with integer-dimensional pairwise wires. For one copy
over the ternary field, **the minimum is six units of $\log_2 3$ for
all $K\ge14$**. Every optimum has the geometry of the six spokes.
This includes the open case at fifteen. The proof only needs ranks
and incidence of cuts, so it also gives a second argument at sixteen.

The star attains six. Projection at the center reduces the lower
bound to $K=14$. Use the three axes through opposite vertices as
unit normals. The triple cuts on each are listed by the side away
from the output.

| Axis | Triples | Ranks |
|---|---|---|
| A | 561, 234 | 22, 27 |
| B | 612, 345 | 23, 27 |
| C | 456, 123 | 26, 27 |

Every singleton and adjacent pair has full rank. All cyclic blocks
of length four or five have rank at least 28. For a triple on A
and a triple on B their union has rank at least 33, and for
561 and 612 it is 37. The checker obtains these bounds from the
[integer response calculation](../../chapter15/review/check.py).

## How much of two cuts can coincide?

Use cuts away from sites. The product of the dimensions crossing
any cut is at least the rank of the indicated input flattening,
by factoring through the crossing indices. For two triple cuts on
different axes partition sites into four classes. Write $I$ for
membership in both selected sides, $J$ for the first only, $K'$
for the second only, $O$ for neither. Let $x,y,z,w,t,l$ be the
products of dimensions joining $IK',IJ,JO,K'O,IO,JK'$ respectively.
Thus the two products and the part they share are
$$
 a=xztl,\qquad b=ywtl,\qquad \text{shared}=tl.
$$
If the rank for $I$ is $r\in\{3,9\}$ and the union has rank at
least $u$, four more cuts imply
$$
 xyt\ge r,\quad zwt\ge u,\quad yzl\ge27/r,\quad xwl\ge27/r.
$$
Indeed the intersection and the two differences are singletons or
adjacent pairs. Use one factor for each prime occurrence in a wire
dimension. The same occurrence on the same wire is what it means
to share a factor.

The [checker](check.py) enumerates divisors $tl$ of both products,
then $t$ dividing $tl$, $x$ dividing $a/(tl)$ and $y$ dividing
$b/(tl)$. This exhausts every possible sextuple. Three consequences
will be used below.

1. For $a=b=24$ the only triples possible are 561 and 612.
   With $r=9,u=37$, sharing a two forces
   $(x,y,z,w,t,l)=(2,3,6,4,2,1)$ or $(3,2,4,6,2,1)$.
2. For $a=24$ and $b=22,26,28,32$, one has $y\ge2$ and $w\ge3$
   using $u=28$. In particular $y=1$ would give $a\ge27$.
   If $w\le2$ then $zt\ge14$, forcing $xl=1$ and contradicting
   $xwl\ge3$.
3. Products 25 and 25 cannot share a five, nor 26 and 26 a
   thirteen, nor 22 and 33 an eleven. Two 28s on A and B cannot
   share a seven, using $u=33$. We allow a shared seven involving C.

## Private factors of two

Each product-24 cut on A or B contains exactly three twos. Mark a
two for its axis if it crosses a product-24 cut there and **no**
product-24 cut on the other axis. Each product-24 cut has at least
two such private marks.

To see this, fix one cut of product 24. All opposite-axis cuts of
product 24 select nested sets, since they isolate the same triple
on parallel lines. Among those sharing a two with the fixed cut,
consequence 1 says that exactly one prime occurrence crossing the
fixed cut has both endpoints in the second set (product $x$).
Exactly two occurrences have at least one endpoint there
(product $xtl$). Both collections of occurrences are nested
separately, and each has constant cardinality. Their difference
is therefore the **same single occurrence** for all those cuts.
Only this one two can fail to be private.

Conversely, fix a triple cut with $b=22,26,28,32$ on another axis
and count marks from one family of product-24 cuts. If this family
is nonempty, take $y$ at its smallest selected set and $w$ at its
largest. The former wires are inside every set and the latter
outside every set. They are disjoint, cross the fixed cut and carry
no marks from this family. Consequence 2 gives at least two
unmarked factors, and at least three for a power of two.
Thus at $22,26,28,32$ the maximum number of twos marked by that
family is respectively **zero, zero, one, two**.

## Charges for each wire

Give each prime occurrence a triple of integers $q_A,q_B,q_C$.
The labels depend on the entire realization and remain fixed while
integrating. Entries not assigned below are zero.

| Factor | Trigger on one or more axes | Charges |
|---|---|---|
| 2 | Private mark | $-27$ there, $38$ on the other of A and B, $19$ on C |
| 5 | Crosses a product-25 triple cut | $-18$ there, $9$ on the other of A and B, $28$ on C |
| 7 | Crosses a product-28 triple cut | $-23$ on every such axis, $80$ on the others |
| 11 | Crosses a product-22 triple cut | $-95$ there, $95$ on the others |
| 13 | Crosses a product-26 triple cut | $-18$ there, $18$ on the others |
| 23 | Crosses a product-23 triple cut | $-75$ there, $75$ on the others |

Consequence 3 ensures that the triggers for five and thirteen use
at most one axis each. A seven triggers on at most two axes.
Only A admits 22. Products 23 on A and B cannot share a factor
by the same divisor test (included in the checker).

For an axial cut with product $P$ and $k=0,1,3$ digits on the far
side, let $Q$ be the sum of charges for that axis across the cut.
We claim
$$
 \log_3 P\ \ge\ k+Q/500.
$$
For triple cuts the following are upper bounds on $Q$.

| $P$ | 22 | 23 | 24 | 25 | 26 | 28 | 30 | 32 | 33 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Bound | −95 | −75 | −54 | −36 | −18 | 15 | 47 | 76 | 0 |

At 24 use at least two private marks and no marks for the other axis.
At 22 and 26 there are no positive charges on twos. At 28 one
other family can charge at most 38 on A or B, and two can charge
at most $2\cdot19$ on C. Subtract 23 for the seven. At 32 the
analogous bounds are $2\cdot38$ and $4\cdot19$. At 30 the
sum is at most $38+9$ or $19+28$. At 33 use consequence 3.
In particular a five at 30 **can** be shared with a 25 in the
integer cut constraints. For $a=25,b=30,r=9,u=28$ the tuple
$(1,2,5,3,5,1)$ works. This is why the price on the other of
A and B is smaller.

For all other cases use the largest charge per prime, irrespective
of marking. For $P<125$ the checker raises the inequalities to
integer powers. Above that range $Q/500\le(\log_3 P)/4$ factor by
factor and $125^3>27^4$.

## Integrate

After moving the charges to the left, integrate over all offsets.
For a prime $p$ and unit displacement $e$ the required bound is
$$
 \sum_i (1-hq_i)|u_i\cdot e|\le2,
 \qquad h=1/(500\log_3 p),
$$
where $u_i$ are the three unit normals. Uncharged factors and
charges $(-a,a,a)$ up to permutation follow from the [three-axis
triangle inequality](../polygon26/README.md#paying-for-two-deficient-directions).
The same argument covers a seven marked on just one axis.

For the remaining cases the three positive weights $d_i=1-hq_i$
have largest value $d_1$ after relabeling. The largest signed sum
of the weighted normals has squared norm
$$
 (d_1+(d_2+d_3)/2)^2+3(d_2-d_3)^2/4.
$$
Indeed the absolute values maximize over signs. Orient the other
two normals at angles $\pm60$ degrees from the largest. This puts
the negative cross term on the smallest pair product. The other
sign choices either switch that pair or make all three negative.
The following expansions are at most four since $h<1/250$ for
two and $h<1/500$ for five and seven.

| Ordered charges | Squared norm |
|---|---|
| $(-27,38,19)$ | $4-6h+273h^2$ |
| $(-18,9,28)$ | $4-2h+271h^2$ |
| $(-23,-23,80)$ | $4-22h+7987h^2$ |

Thus the left side after integration is at most twice the wire cost.
Each vertex contributes two to the right side, giving the lower
bound six. In equality all axial products are powers of three almost
everywhere, since their logarithms are rational. Every nontrivial
positive-length wire thus has dimension a power of three. The
[all-directions argument](../neighbors28/README.md#equality-determines-the-wires)
now applies verbatim. All contiguous blocks of sizes one to three have
rank strictly greater than $3^{k-1}$ and antipodal pairs have rank
nine. Hence the star is forced up to coincident sites, subdivisions
and trivial wires.

At thirteen a third axis can have a product-24 cut and A can have
product 21. The present private marking argument stops at fourteen.

## Replay

Use Python 3 with assertions from the repository root.

```bash
set -eo pipefail
D=research/chapter16/private29
python3 -B "$D/check.py" | diff -u "$D/results.txt" -
```
