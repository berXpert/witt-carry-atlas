# Two neighboring cuts force full cost at [2,16]

Cycle 28 · Base `a1c86cb4ac6fd8a155f387da746fe0c1adb42bba`.
Written argument with an [exact finite check](check.py).

The regular hexagon costs **six** for every $[2,K]$ with $K\ge16$,
including the [open case at 17](../polygon27/README.md).
Use six ternary digits in order on the unit circle, the numerical
output at the center, one copy, arbitrary finite sites and cycles,
and [exact pairwise wires](../geometry.md). The unit of cost is
$\log_2 3$. Projection at the output reduces the lower bound to
$K=16$. One ternary wire per digit gives the upper bound.

At 16 the ranks of consecutive triples starting at digits 1 through
6 are $27,27,27,27,24,24$. Every adjacent pair has rank nine, every
singleton three. We first show that the two deficient triples **cannot
both have cuts of product at most 25** in one realizing network.
Next we mark individual binary factors of wires using a nested
family of cuts. This is the information missing from a test of
[isolated crossing products](../polygon27/README.md).

## Contract four regions

Suppose cuts isolating 561 and 612 have products $a,b\le25$.
Each cut selects the side away from the output. Group all sites
by membership in the two selected sets, obtaining four regions.

| Region | Digits | Membership |
|---|---|---|
| $I$ | 1,6 | Both |
| $J$ | 5 | First only |
| $K$ | 2 | Second only |
| $O$ | 3,4 and the output | Neither |

Write $x,y,z,w,t,l$ for the products joining $IK,IJ,JO,KO,IO,JK$
respectively. An empty product is one. The $I$ and $IJK$ cuts have
products $xyt$ and $zwt$, with ranks 9 and 43. Multiplying gives
$ab\ge9\cdot43\,l^2$, hence $l=1$.

Contract each region internally. With vector spaces denoted by
their dimensions, the input map at $I$ is an injection
$W:9\to x\otimes y\otimes t$. The maps at $J,K$ have types
$M:y\otimes 3\to z$ and $N:x\otimes 3\to w$ respectively. This
orientation of indices uses only the pairwise contractions. Rank
nine forces injectivity. Also $x,y\ge2$. For example, if $y=1$,
multiplying the products around $I$ and $J$ gives $a\ge9\cdot3$.
The other case follows by exchanging $J,K$.

The first flattening factors through
$(1_{x\otimes t}\otimes M)(W\otimes1_3)$ after reordering factors.
It has rank 24 and $a=xtz\le25$. A loss of even one dimension
in $M$ costs at least $xt\ge2$, so $M$ is onto. Similarly $N$ is
onto. Their kernel dimensions are $3y-z$ and $3x-w$.

## Two planes

Let $L_J,L_K$ be the two actual three-dimensional flattening kernels,
in $I\otimes J$ and $I\otimes K$ respectively, now using region names
for the spaces of their input digits. The [checker](check.py) verifies
the following facts. The digit order on $I$ is 1,6.

* Each $L_D$ lies in $U_D\otimes D$ for a plane $U_D\subset I$.
  With $e_{ij}$ the basis of $I$, put
  $h=e_{11}+e_{12}-e_{21}-e_{22}$.
  The planes are spanned by $h$ and respectively
  $e_{11}-e_{21}$ or $e_{11}+e_{12}$.
* Each kernel contains $h\otimes v_D$ for some nonzero $v_D$.
  Neither kernel contains its whole plane tensored with any
  nonzero vector.
* The only endomorphisms $P$ of $U_D$ with
  $(P\otimes1)L_D\subseteq L_D$ are scalars.

## Excluding product 25

If $b=25$, then $ywt=25$. We have $y\ge2$ and $w>1$ by the union
cut, so $y=w=5,t=1$. Thus $5z\ge43$ and $xz\le25$ force $x=2$.
Here $\ker N$ has dimension one. The intermediate kernel on the
second cut maps under $W\otimes1$ into $y\otimes\ker N$, and
contains at least two independent vectors since the input has
dimension 27. Those vectors belong to $L_K$.

A generator of $\ker N\subseteq x\otimes K$ has matrix rank at most
two. If that rank is two, its products with the two independent
$y$ vectors require four dimensions of support inside $W(U_K)$,
which has only two. If the rank is one, both preimages have the
same $K$ factor, forcing $U_K$ tensored with that factor into
$L_K$. This too is excluded. The argument for $a=25$ is symmetric.

## Excluding two products of 24

Now the intermediate kernels equal $L_J,L_K$, since both final
ranks are already 24. Consider all contractions $F:U_J\to y$ of
$W|_{U_J}$ against linear forms on $x\otimes t$. Then
$(F\otimes1)L_J\subseteq\ker M$. Some $F$ has rank two.
Indeed, a linear space of maps of rank at most one has a common
image line or a common kernel hyperplane. This follows by writing
a nonzero map as a simple tensor and adding any other map. If
neither factor is fixed up to scale some sum has rank two.
A common kernel contradicts injectivity of $W$. A common image line
would place $W(U_J)$ in that line tensored with $x\otimes t$.
The product relation at $h$ would then kill all of $U_J\otimes v_J$,
also impossible. Thus $\dim\ker M\ge3$.

If equality holds, $\ker M=(F\otimes1)L_J$. The first-factor
support of $L_J$ is the full plane, since a smaller support would
allow a nonscalar endomorphism preserving it. Hence every contraction
$G$ has image in $F(U_J)$. By the endomorphism check $F^{-1}G$ is
scalar. Consequently $W(u)=F(u)\otimes v$ on $U_J$, with fixed
$v\in x\otimes t$. The relation at $h$ for $L_K$ now
kills $U_J\otimes v_K$ on the second cut. This would force
$U_J\subseteq U_K$, contrary to the distinct planes. By symmetry
$3y-z,3x-w\ge4$.

Since $w/x\ge43/25$ and $z/y\ge43/25$ by the union cut, both
$x,y$ must be at least four. This contradicts
$xyt\le ab/43<16$.

## Mark the wires

Take the three axes through opposite vertex pairs. If neither
deficient triple has an axial cut of product 24, the preceding
argument gives bounds at least 25 on one axis and 26 on the other.
The [Cycle 26 prices](../polygon26/README.md) apply after relabeling.

Otherwise call the axis with product 24 the third axis. The other
deficient axis is first and the remaining one second. Their triple
bounds in order are $26,27,24$. Take all third-axis cuts of product
24 isolating its deficient triple. Their selected site sets are
nested, since they are parallel cuts on the same side. **Mark every
factor two** in the dimension of each wire crossing at least one
of these cuts. Mark each occurrence only once.

On either other axis consider a cut isolating any triple. It meets
the marked family’s triple in one or two digits. In the four-region
notation with the family cut first, $y>1$ since otherwise the $I,J$
cut products multiply to 24 and their ranks multiply to 27. Also
$w>1$, since otherwise the union product $zwt$ is at most 24,
whereas all relevant four- and five-digit unions have rank at least
34. These unions are cyclic intervals.

Use $y$ for the **smallest** selected set and $w$ for the **largest**.
The first group of wires lies inside every selected set, the second
outside every set. These disjoint groups cross the other cut and
each contributes at least one unmarked prime factor. Hence products
26, 28 and 32 on the other two axes have respectively at most
zero, one and three marked factors two.

## Pay for the cuts

For a crossing product $P$ let $m$ count its marked twos and let
$y,z,w$ now denote its valuations at 5, 7 and 13. On each axis the
checker verifies $\log_3 P\ge k+q/125$ for $k=0,1,3$ digits on the
far side. Use the marked bounds above and $m=3$ at product 24 on
the third axis.

| Axis | $q$ |
|---|---|
| First | $5m+5y-z-5w$ |
| Second | $5m+5y-z+20w$ |
| Third | $-5m-5y+4z-5w$ |

For $P<125$ the tests use integer powers. Beyond that range the
surcharge is at most a quarter of the logarithm, and $125^3>27^4$.
Move the corrections to the left and integrate over offsets. The
[three-normal norm calculation](../polygon26/README.md#paying-for-two-deficient-directions)
applies factor by factor. Marked twos and fives use the triangle
inequality, unmarked twos pay their usual price. For 7 and 13 the
relative weights are permutations of $(1+s,1+s,1-4s)$ with
$s=1/(125\log_3 7)$ or $1/(25\log_3 13)$, both below $1/25$.
Thus each wire pays at most twice its cost. Each vertex contributes
two, proving the result. Marking uses the whole network and so lies
outside the [fixed-charge obstruction](../polygon27/README.md).

## Equality determines the wires

There is a further consequence for every $K\ge16$. Up to contracting
coincident sites, ignoring dimension-one wires and subdividing
straight segments, **every minimum network is the six-spoke star**.
This statement concerns the geometry and dimensions. Local maps need
not be unique.

It suffices to consider $K=16$ by projection. For cost six every
axial cut inequality used in the proof must be tight almost everywhere,
since the integrated slacks are nonnegative. In both price tables
a tight crossing product has rational $\log_3 P$. For an integer
product, unique factorization then gives a power of three. Each
positive-length wire crosses a positive measure of offsets on at
least one axis, so its own dimension is a power of three. Count a
wire of dimension $3^s$ with multiplicity $s$.

Now take **all** line directions. A side away from the center contains
at most three consecutive digits. Its nonempty rank is strictly greater
than $3^{k-1}$. Hence at least $k$ wires cross, which is exactly the
star count. Integrating over offsets and then over a half-circle
multiplies the total length by two in both networks. Equality of costs
forces equality of crossing counts almost everywhere.

For completeness, choose a generic normal $n$ with distinct
projections of all distinct sites, and with equality at almost every
offset. The two crossing counts are step functions. At each site the
jump on sweeping the offset upward is
$\sum_d \operatorname{sgn}(n\cdot d)$ over all outgoing displacement
vectors $d$, with multiplicity. Compare it to the star, including
all sites of either drawing. Take normals immediately to either side
of the perpendicular to a fixed incident line. Only the two directions
on that line change sign. Thus at the site the two opposite ray counts
have the same difference as in the star.

On any one line, that difference is the jump in segment multiplicity
along the line. Both drawings have multiplicity zero sufficiently far
out. Their segment multiplicities therefore agree everywhere between
endpoints. This gives exactly one ternary wire along each radius,
with no other nontrivial segments. If a diameter bypassed the output
site with a single uninterrupted connection, its two antipodal
digits would form an isolated component, forcing rank one on that
pair. The checker gives rank nine for each antipodal pair. Every
radius must therefore terminate at the center.


## Replay

Use Python 3 with assertions enabled from the root.

```bash
set -o pipefail
D=research/chapter16/neighbors28
python3 -B "$D/check.py" | diff -u "$D/results.txt" -
```

The next endpoint [2,15] has cyclic triple ranks 27,27,27,27,22,23.
Both kernel dimensions change. The plane argument above does not
establish the cost there.
