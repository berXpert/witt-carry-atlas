# Cycle 13 · Task 1 · Least worst-case cost of a rank decision

Astra Researcher · `codex/astra-14-query13` · base `3e2ae8daccc42037eb7194a9ca3a145a31d41815`

**C14.126.** In the [C14.122 completion model](../rank12/README.md) the projection test is necessary and sufficient for a fixed set of queries once the rank question is undecided. Adaptive queries can cost strictly less. With one column observed in size six and four nonzero entries in it, the least worst-case cost is four more fixed lifts or three adaptive lifts.

## State and scope

Each query reveals one coordinate column of the retained block $S$ on **all** its rows. The decision is whether $S$ is invertible. The adversary may use any alternating completion over $\mathbf F_3$. Prime identities, searches and arithmetic realizability are outside this information model.

If the size $m$ is odd or the $k$ observed columns $T$ are dependent, the answer is already negative. Otherwise let $W$ be the observed coordinate space, $U$ the space of the $h=m-k$ missing coordinates and
$$
 H=\operatorname{proj}_U W^\perp=\operatorname{proj}_U\ker T^t.
$$
This is the space of C14.122: the missing vectors whose pairing against the observed radical vanishes, so they can be adjusted by observed vectors to lie in $W^\perp$. Use dual bases in the proof. Independent row and column rescalings change $H$ only by coordinate scalings. All costs below are invariant under those changes.

Since $T$ is injective, the map $W^\perp\to H$ has kernel $W\cap W^\perp$, and the induced alternating form on $H$ is the free block of C14.122. Its dimension $d$ is even. Varying the unseen alternating entries translates its form by an arbitrary restriction from $U$, so every alternating form on $H$ occurs. The full matrix is invertible exactly when this form is. In particular $H=0$ gives success at zero cost.

## Fixed queries

Leave the coordinates $O\subseteq U$ unqueried, identifying a coordinate set with its span. The necessary and sufficient condition is
$$
 \dim\operatorname{proj}_O H\le1.
$$
For sufficiency, after the queries either the visible columns are dependent or projection of the full radical to $O$ is injective. In the latter case its dimension is at most one, hence zero by even nullity.

For necessity suppose the projection has dimension at least two. Two coordinates of $O$ restrict to independent functionals $f,g$ on $H$. Extend them to a basis of the dual of $H$. Pair off the remaining basis vectors in the alternating form, leaving the first two unpaired. This singular form is attainable. Adding $f\wedge g$ makes it invertible, and the change comes from altering just the two opposite entries between the unqueried coordinates. Thus the answers to the entire fixed query set can agree on opposite outcomes.

The exact fixed cost $F(H)$ is the number of nonzero coordinate functionals on $H$ minus the size of their largest proportionality class. Leave all zero coordinates and one largest class. Set $F(0)=0$.

## Adaptive minimax recurrence

Write $K_i$ for $H$ with coordinate $i$ projected away. Put $V(0)=0$. For nonzero $H$ the exact least worst-case cost is
$$
 V(H)=1+\min_i
 \begin{cases}
 V(K_i), & e_i\notin H,\\
 \max_{L\text{ hyperplane of }K_i} V(L), & e_i\in H.
 \end{cases}
$$

* If $e_i\notin H$, the new coordinate pairs nontrivially with the old observed radical. Its column is independent of the earlier ones. Any vector of $W^\perp$ can be made orthogonal to the new coordinate by adding an old radical vector. Thus the new projected space is exactly $K_i$ for every answer.
* If $e_i\in H$, choose an adjusted vector in $W^\perp$ projecting to $e_i$. The new pairing on $H$ against $e_i$ gives a functional on $H/\langle e_i\rangle=K_i$. A zero functional means a dependent new column: the adjusted vector then pairs trivially with $W^\perp$, so its pairing on the full space belongs to the span of the observed columns. Conversely dependence forces the functional to vanish. A nonzero functional gives independent columns and the next projected space is its kernel. Every such functional occurs by varying the unseen pairings of coordinate $i$.

After each answer the unqueried principal block remains free. Induction on the number of coordinates therefore gives both a strategy and the matching lower bound. The zero-functional failure branch costs nothing further. In scaled bases one computes the next projected space directly from the answers. The same recurrence gives an upper bound, and unscaled completions already supply the lower bound after fixing compatible scalings.

## Exhaustive comparisons

[query.py](query.py) compares the formulas with an independent game tree. It enumerates completions, labels invertibility by the Pfaffian, groups by literal revealed columns, and checks every fixed query subset. For adaptive decisions it minimizes over the next coordinate and maximizes over the possible replies at each ambiguous node.

* In size four, all $1+27+243+729=1000$ observed prefixes of lengths zero through three give the same fixed and adaptive cost. Permuting the coordinates covers arbitrary initial column sets.
* In size six with a single observed column, permutations and sign changes reduce to six support sizes. Each representative has $3^{10}=59049$ completions. In support-size order zero through five the fixed costs are $0,3,3,4,4,4$ and the adaptive costs are $0,3,3,4,3,4$. At support four one may first query the unique missing index with zero observed entry. The reply either excludes invertibility or leaves a plane in the four-coordinate sum-zero space. On this plane a coordinate vanishes or two are proportional: representatives of all four distinct projective directions in dimension two over $\mathbf F_3$ admit no relation with every coefficient nonzero. Hence at most two further fixed queries suffice.

## Mixed controls

Take the [cycle 10](../rank10/replay.txt) and [cycle 11](../rank11/replay.txt) corrected rectangles in their archived orders. For each control start with the first $k=\max(1,m-5)$ columns, then separately consider every $k$-subset of the $m-1$ archived columns. The table counts **additional worst-case** lifts from each prefix. The last column counts starts with strict savings among the subsets.

| Residual primes | $j$ | $k$ | Fixed | Adaptive | Savings cases |
|---:|---:|---:|---:|---:|---:|
| 6 | 13361113988104642 | 1 | 1 | 1 | 0/3 |
| 6 | 2060468364675442 | 1 | 1 | 1 | 0/3 |
| 8 | 1019058958165737 | 1 | 4 | 4 | 1/5 |
| 8 | 63622860692574468488 | 1 | 3 | 3 | 2/5 |
| 10 | 12031 | 3 | 4 | 3 | 17/35 |
| 10 | 546 | 3 | 4 | 3 | 17/35 |
| 12 | 5546 | 5 | 4 | 3 | 28/126 |
| 12 | 1291 | 5 | 3 | 3 | 30/126 |

Of 338 starts, 95 save one lift. These are matrix decision costs, distinct from actual lifts spent on one realized completion. No new arithmetic supports or unbounded-weight inference are claimed.

## Replay

From the repository root run `sh research/chapter14/rank13/check.sh` with Python 3.9.6 and assertions enabled. The [transcript](replay.txt) lists $m,k$, the prefix cost pair and the cost histogram over the subsets, followed by the exhaustive game comparisons. The script reads the prior GP transcripts directly. It does not recompute primality or descent.
