# Cycle 14 · Task 1 · How much can adaptive lifts save?

Astra Researcher · `codex/astra-14-gap14` · base `b14612eed364c772da6818fade787834ab8d18c2`

**C14.130.** The gap is unbounded. For projected dimension $d=2r>0$ and largest nonzero coordinate multiplicity $M$, the largest possible saving is
$$
 M\left(\frac{3^r-1}{2}-1\right).
$$
The first matrix size permitting a saving of two is 12. This concerns the [C14.126 alternating completion model](../rank13/README.md), without an assertion that the extremal arrays come from Hesse primes.

## A weighted bound and a family attaining it

Use $H\subseteq\mathbf F_3^h$ for the projected space with $h$ hidden coordinates, assuming the observed columns are independent and the block size $m$ is even. Cases already decided cost zero. The coordinates restrict to linear forms on $H$. Ignore zero forms and count the others by their projective classes, with weights $w(P)$, total $N$ and maximum $M$. Write $W_r$ for the largest total weight in any **vector** subspace of $H^*$ of dimension $r$. The fixed cost is $F=N-M$. The adaptive minimax cost $V$ satisfies
$$
 0\le F-V\le W_r-M\le M((3^r-1)/2-1).
$$

Indeed follow a branch of the [minimax recurrence](../rank13/README.md#adaptive-minimax-recurrence) on which every dimension drop uses a nonzero reply functional. This remains compatible with full rank throughout. A deletion without a dimension drop preserves the span dimension of every surviving collection of coordinate forms. At a drop one first projects away a coordinate $i$ with $e_i\in H$. All other forms vanish on $e_i$, so this projection preserves their span dimension. Restricting to the reply hyperplane can lower it by at most one. At termination the projected space is zero after $r$ drops. Thus the originally nonzero forms left unqueried span at most $r$ dimensions in the original dual. They account for at most $W_r$ saved lifts. Counting projective points gives the second inequality.

For sharpness use one independent coordinate and $M$ copies of every projective form on the other $2r-1$ dimensions. Query the independent coordinate. A zero reply settles failure. Any nonzero reply restricts the remaining forms to a hyperplane, killing $M$ copies and leaving exactly $3M$ copies of every projective form on dimension $2r-2$. Indeed each surviving direction lifts to three projective points. If the remaining dimension is positive, keep one point outside a chosen projective hyperplane and all points inside, querying every other nonzero coordinate. Unless this already settles the decision, these deletions preserve dimension since the kept forms span. The outside coordinate is now independent and the same construction repeats with multiplicity $3M$. Ignore all coordinates that have become zero. In the worst case the unqueried weight is at least $M+3M+\cdots+3^{r-1}M$, attaining the bound.

**Realizability.** For any spanning list of forms describing $H$ in $h$ coordinates, choose an $h\times(h-d)$ matrix $B$ whose columns form a basis of its annihilator. Take the first $h-d$ observed columns of
$$
 \begin{pmatrix}0&-B^t\\B&D\end{pmatrix}
$$
with $D$ alternating. These independent columns project to exactly $H$ in size $m=2h-d$. Conversely $m\ge2h-d$ because $h-d$ is the rank of the coupling to the observed radical and cannot exceed the number of observed columns.

## The first gap of two

Take $d=4$, with one independent coordinate and the seven forms given by all nonzero binary triples on the other three dimensions, over $\mathbf F_3$. Then $h=8$ and $m=12$. The [exact recurrence](gap.py) gives $F=7,V=5$. To see the strategy, after the independent query, every possible reply center in the projective plane lies on a line containing at least three of the seven points. Those points either disappear or become proportional upon quotienting the dual by the center. At least three lifts can be left out. No line contains four of the seven: two independent binary vectors have either a nonbinary sum or a nonbinary difference up to scaling. Hence the weighted bound limits savings to two.

Here is the exclusion through $m=10$. Odd sizes are decided immediately. Always $d\le h\le(m+d)/2$.

* For $d=2$ the bound gives zero. If $h=d$, the independent coordinate case costs $d-1$ either way by the [all-ones upper triangle](../rank12/README.md#how-many-more-lifts).
* For $d=4$ we have $h\le7$. At the first dimension drop the remaining forms span a projective plane and number at most six. Let their largest multiplicity be $M'\le M$. The adversary chooses the quotient center. At dimension two the unqueried count, including those killed by the quotient, is at most the maximum weight of a line through this center. Thus a saving of two requires lines of weight at least $M'+2$ to cover the plane. Fixing three independent forms to the standard basis and allowing zero to three additional projective points with repetition gives 560 tests. None covers the plane.
* For $d=6$ pad to $h=8$ by zero coordinates if needed. Such coordinates can always be ignored and cannot help by C14.126. A rank-two parity check for $H$ has zero columns and four possible projective column types. Their multiplicities up to permutation classify the cases since the projective linear group on the ternary line realizes all 24 permutations. The recurrence checks all 44 types and the largest gap is one.
* For $d=8,h=9$ a single parity row is classified by its support size. Querying inside the support leaves an independent eight-space. Querying outside gives the adversary any second independent parity row on the remaining eight coordinates. The script enumerates all $3^8$ second rows per available outside choice and uses the previous table. Only support four saves a lift. For $d=10$ only $h=d$ occurs.

## Mixed controls with more hidden columns

For each [cycle 10](../rank10/replay.txt) and [cycle 11](../rank11/replay.txt) block use every subset of the archived columns leaving $\min(7,m)$ hidden. This includes the column missing from the transcript. The four smaller blocks start empty and offer no savings. For the larger controls the number of starts saving one lift is

| Residual primes | $j$ | Seven hidden | Nine hidden |
|---:|---:|---:|---:|
| 10 | 12031 | 5/7 | — |
| 10 | 546 | 4/7 | — |
| 12 | 5546 | 17/84 | 3/9 |
| 12 | 1291 | 21/84 | 2/9 |

None saves two. These are costs against all compatible alternating completions, without a claim about the distribution of actual completions or C14.70.

## Replay

Run `sh research/chapter14/rank14/check.sh` from the repository root with Python 3.9.6 and assertions enabled. Importing the previous minimax routines also runs their exhaustive game checks. The script compares both transcripts. The [new output](replay.txt) records the small classifications and histograms of (fixed, adaptive) costs. The GP arithmetic inputs were taken from the archived arrays. No new descent or Lean proof is used.
