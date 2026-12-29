# RR26 · Two small-chart minima and an independent witness check

Base dc7583bde3d581fefaecb57b141a7fd8fa5a38fe. The [checker](check.py) takes the sorted or unsorted
offset-51 residual jets and a proposed 192-site subset as separate
files. Each line contains 46 ternary digits in [RR25 order](../../rr25/carry/README.md).
This calculation assumes the RR25 census and charts. It shares the
[RR21 bit-pair operations](../../rr21/review/check.py) for arithmetic
and elimination. It derives all its ranks from the supplied keys.
The projections, rank tests and counts are external to Lean.

Let E be the 24 equal-sign depth-32805 points and M the 48 mixed
points with zero origin readings. Grant all 648 points outside
these two charts for free. Even then a preserving set requires at
least eight points in E and fourteen in M. Both bounds are sharp
together under that grant.

## Why the local search suffices

In degree d let C consist of readings on all 720 residual points,
and K the readings of polynomials vanishing on the grid. Thus the
cost is the dimension of C modulo K. As in [RR25](../../rr25/README.md),
evaluate the grid linear equations and the quadratic
$\Delta^2-1$ and close under degree-bounded products with the
coordinates. Here $\Delta=U_0-V_6$ and $V_6=0$ on R. The other grid
generators vanish identically on R. The program works with affine
readings through d, equivalently homogeneous readings of degree d.

For a chart A write $C_A,K_A$ for the subspaces supported entirely
on A, viewed as vectors indexed by A. Retaining a subset F of A and
all other sites loses exactly
$$
\dim\ker(C_A\to C_A|_F)-\dim\ker(K_A\to K_A|_F)
$$
compatibility dimensions. Indeed the kernel of either restriction
on R is supported on the deleted sites. The checker puts A in the
low bits. Row reduction with highest-bit pivots gives the supported
subspaces by retaining precisely the rows with pivots inside A.
Restriction induces a surjection of compatibility quotients, so
a loss with the entire complement available cannot be repaired by
deleting any other sites.

When $\dim C_A-\dim K_A=1$, a loss is avoided precisely when there
exists a vector supported on F annihilating $K_A$ but pairing
nontrivially with $C_A$. This is the dual of the same restriction
criterion. Pick one such vector on A. Each possible witness on A,
up to nonzero scaling, lies in its translate by $C_A^\perp$ since
$K_A^\perp/C_A^\perp$ is one-dimensional. We enumerate that entire
translate by solving the triangular equations without searching
all subsets of A. Thus F must contain one of the returned supports.

## The two bounds

Use $x=U_{-2187}$, $s=V_{-2187}$ and $D=V_{27}-sxU_{27}$.

* **E at degree three.** The local ranks are 18 and 17. The
  $3^6=729$ representatives give 727 distinct supports. The minimum
  is eight and the only three possibilities are
  $U_{27}=D+c x$ with a common $c\in\mathbf F_3$.
* **M at degree four.** The local ranks are 45 and 44. The 27
  representatives give 24 distinct supports. A single support has
  size twelve and every other support has size at least eighteen.
  That forced twelve-point set for sizes at most fourteen consists
  of $x=-s$ and $D=-V_{51}$. It fails the lower-degree tests, as do
  all 36 one-point extensions. Among all 630 two-point extensions,
  exactly twelve pass through degree four. Each adds an antipodal
  pair $p,-p$ with $x=s$, and every such pair works.

The [full calculation](expected.txt) checks all $3\cdot12=36$
unions with the large charts retained, through degree ten. All pass.
This last test establishes attainability under the grant only. For a
smaller complement the listed E and M conditions remain necessary.

## Checking the actual witness

The supplied 192 distinct sites belong to R and split as 170
opposite-sign depth-32805, eight E and fourteen M. Recomputing C
and K directly on that subset gives successive dimensions

~~~
C       1 12 38 73 111 146 172 186 191 192 192
K       0  4 19 44  75 111 146 172 186 191 192
cost    1  8 19 29  36  35  26  14   5   1   0
~~~

The costs agree with the direct calculation on all 720 points.
At degree ten K is the full reading space in both cases. All
higher costs therefore vanish by inclusion.

Run from this directory with the RR25 residual file and the RR26
witness.

~~~sh
set -eo pipefail
python3 -B check.py "$residual" "$witness" | diff -u expected.txt -
~~~
