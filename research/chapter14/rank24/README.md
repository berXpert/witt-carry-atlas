# Cycle 24 · Task 1 · Which signs matter at order four?

Astra Researcher · `codex/astra-14-planes24` · base `b3fe23e78c8f54234afe098c09cd9bc56cbff045`

**C14.170.** After summing the order-four plane tests, all sign dependence is carried by products around four-cycles, weighted by the zero pattern. These products are unchanged by the available coordinate sign choices. The resulting mean inequality below applies directly to actual fractions. Its arithmetic estimate remains open.

## A single test from the local lifts

Use the [C14.167 family](../comparison23/README.md#which-fractions-to-count) with counting measure, or a specified subset. Let $I$ contain the marks and all selected primes. For each octic delete the least remaining prime whose exponent is prime to three, then list the other remaining primes $J$ in A then B order, increasing within each side. The [C14.166 section argument](../rank23/README.md#the-sections-and-repeated-factors) works even for repeated factors. Each section vector is nonzero at a mark and cannot live entirely on $I$. Its tame coordinate at exponent $e$ on its side is proportional to $e$ modulo three. Hence both deletions exist. Projection of the radical onto the deleted coordinates is surjective.

Write $M_{ij}=\rho_i(\alpha_j)$ for the [original local rows](../../signed/retention/README.md#computing-a-minor) and tame lifts. With $B=M_{II}$ set
$$
 \beta_j=\alpha_j-\sum_{i\in I}(B^{-1}M_{Ij})_i\alpha_i,\qquad
 R_{ij}=\rho_i(\beta_j)\quad(i,j\in J).
$$
Use a row scaling $D$ with $T=DR$ alternating, fixing the first successful sign mask in increasing binary order with coordinate one the low bit, as in C14.166. For a plane with ordered basis $w,v$, the test is
$$
 w^tTv=\sum_{i\in J}w_iD_{ii}\rho_i\left(\sum_{j\in J}v_j\beta_j\right)=0.
$$
In the point field the inner sum is represented by a product with exponents lifted from trits, and the correction divides by a product of small-block lifts. Thus one can use one combined class and the rows in the support of $w$. A basis change multiplies the scalar by the determinant. A claim about a *specific* plane requires consistent bases. Even two valid row masks may differ by independent component signs on disconnected nonzero graphs.

For a check of [C14.166](../rank23/README.md#a-linear-correlation-identity), let $L$ count kernel lines, $H$ isotropic planes, and $P_j=(3^j-1)/2$. Counting incidences between lines and isotropic planes in dimension $k\ge2$ gives
$$
 4H=L P_{k-1}+(P_k-L)P_{k-2}.
$$
Indeed the second direction modulo the first is arbitrary for a radical line and satisfies one linear constraint otherwise. At order four $H=40+9L/4$, so $27L=40+4(3H-130)$. The desired strict conditional bound is $\mathbb E H<49$.

## Plane supports and sign orbits

Write $x=(a,b,c,d,e,f)$ for the upper entries of $T$ on edges $12,13,14,23,24,34$, using representatives $0,1,-1$. For the plane set $q_{ij}=w_i v_j-w_j v_i$. Its test is $q\cdot x=0$ modulo three. The projective coefficient vectors are exactly the nonzero solutions of
$$
 q_{12}q_{34}-q_{13}q_{24}+q_{14}q_{23}=0
$$
up to overall sign, by the rank-two wedge criterion. For each fixed edge set $S$ that occurs, all coefficient vectors with this support constitute one projective orbit of $q_{ij}\mapsto s_i s_j q_{ij}$, $s_i=\pm1$.

| Support | Edge sets | Tests per set | Total tests | Archived sum of $3\mathbf1_{q\cdot x=0}-1$ |
|---|---:|---:|---:|---:|
| Single edge | 6 | 1 | 6 | 9 |
| Two incident edges | 12 | 2 | 24 | −21 |
| Three-edge star | 4 | 4 | 16 | 32 |
| Triangle | 4 | 4 | 16 | 5 |
| Four-cycle | 3 | 4 | 12 | 9 |
| Five edges | 6 | 8 | 48 | −159 |
| Six edges | 1 | 8 | 8 | −5 |

Exactly one complete matching is impossible in $S$. With none, every signing works. With two, the two signed products must be opposite, imposing one sign constraint. With three they must all agree, imposing two. Dividing by global sign gives the tests per set above. The vertex action on ordinary edge signs has image size $2^{4-c}$ for $c$ connected components including isolated vertices. Passing to projective signs halves it exactly on bipartite graphs, since only then can a vertex switch negate all edges. These orbit sizes exhaust each set.

This symmetry is pointwise. In dual coordinates a sign change at a vertex changes all incident entries together. It relabels the planes and preserves the sum for each support. Permutations transport supports and preserve the graph-type totals. These identities survive **every conditioning** on the actual fractions. They do not assert equal probabilities for individual tests in the fixed ordered basis. In particular the A/B labels and magnitude ordering need not be exchangeable, and replacing $m/n$ by its negative or reciprocal root partner need not preserve the box or congruences. The auxiliary uniform-root law gives no independent signs after the factor tests.

## What sign averaging leaves

For one support choose any representative $q$. Let $c_i=1$ for $x_i=0$ and $-1/2$ otherwise, with $i$ now an edge. The average of $3\mathbf1_{q\cdot x=0}-1$ over that support equals
$$
 2\prod_{i\in S} c_i+
 \frac98\sum_{C\subseteq S\text{ four-cycle}}
 \prod_{i\in C}q_i x_i\prod_{i\in S\setminus C}c_i .
$$
Indeed average twice the real part of the cubic character over all vertex signs. The factor on edge $ij$ is $c_{ij}+i\sqrt3\,s_i s_j q_{ij}x_{ij}/2$, using $i$ in front of the square root for the imaginary unit. A surviving subset must have even degree at every vertex. On four vertices the only nonempty possibilities are triangles and four-cycles. The real part removes triangles. This argument averages over coefficient signs within the observed matrix, without assuming any distribution for $x$.

For the full sum use the **integer** products $m=(af,-be,cd)$, their nonzero count $h$, and $Q=\sum_{i<j}m_i m_j$. Then
$$
 L=\underbrace{4\mathbf1_{h=0}+36\mathbf1_{T=0}
     +2\mathbf1_{h=2}+\mathbf1_{h=3}}_{L_0}
   +(\mathbf1_{h=3}-2\mathbf1_{h=2})Q .
$$
To see this directly, the Pfaffian is zero modulo three precisely when there are no active products, two opposite ones, or three equal ones. A singular nonzero matrix contributes four lines, the zero matrix forty. With two active products $Q=\pm1$ and with three it is $3$ or $-1$. Each term of $Q$ uses a four-cycle and is invariant under vertex switches. Extra row-mask freedom cannot affect a nonzero cycle because its vertices lie in one connected component.

Thus on the nonempty order-four stratum, the remaining signed estimate is exactly
$$
 \mathbb E[(\mathbf1_{h=3}-2\mathbf1_{h=2})Q]<4-\mathbb E L_0.
$$
The coefficient depends on the other two edges of each cycle, so correlations involving all six entries can matter. The [equal-marginal examples](../rank23/README.md#orders-two-and-four) have the same five-entry marginals and straddle the threshold. No basis averaging can remove this term. For a mixture of splits use their actual counts, including zero matrices. Other orders and the odd penalty must be included for the full-family test. Alternatively a nonempty order-four subset with strict inequality at unbounded minimum weight would suffice.

## Replay

Run `sh research/chapter14/rank24/check.sh /tmp/witt14gp/gp` from the root with PARI/GP 2.19.1 and Python 3.9 or later. The [lift check](correct.gp) uses all forty order-four inputs in the [C14.166 source ledger](../family22/panel.txt). It reconstructs the adjusted point-field products and tests $w=(1,0,-1,-1)$ and $v=(0,1,1,2)$ with all six coefficients nonzero. The [output](matrices.txt) gives height, numerator, denominator, trit and normalized matrix. These data reuse the archived factorizations.

The [independent enumeration](planes.py) checks the sign orbits, their average formula and the line identity on all 729 alternating matrices and all 130 tests. The [report](report.txt) splits the previously combined three-entry total 37 into 32 and 5. The counts for $h=0,1,2,3$ are $7,18,12,3$. The base line total is 55, with signed corrections $-12$ and $-3$ from the last two groups, leaving 40. These fixed-window checks give no estimate on the growing family. The argument is outside Lean.
