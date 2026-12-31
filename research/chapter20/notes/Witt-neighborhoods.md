# Witt Carry Atlas · Neighborhoods and a doubling tree

[Chapter 20](../README.md) · [Current checks and coverage](../CHECKS.md) · Historical research note

Research note · 30 December 2026

**Evidence.** Exhaustive Hamming-distance censuses for 21 field/length combinations, an exploratory clustering algorithm, and a proposed mathematical proof for an infinite ternary family. The new proof has not been formalized in Lean.

## 1. What separates

For $0≤x<p^n$, take the ordinary base-$p$ digits in low-to-high order, padded to exactly $n$ digits. Form $A_x=((1,w,0)+[t])_{n+1}$, as in [Chapter 15](https://github.com/berXpert/witt-carry-atlas/blob/main/research/chapter15/README.md). Changing the width changes the response. Compare the $p^{n+1}$ monomial coefficients over the prime field by Hamming distance $D$. A sibling family fixes the residue modulo $p^{n-1}$. Define the gap as the least distance across families minus the largest distance within one family.

| Field | Digits | Pairs | Within | Least outside | Gap |
|---|---:|---:|---:|---:|---:|
| 2 | 6 | 2,016 | 22–34 | 34 | 0 |
| 2 | 7 | 8,128 | 48–72 | 74 | 2 |
| 2 | 11 | 2,096,128 | 930–1,094 | 1,408 | 314 |
| 3 | 3 | 351 | 30–44 | 33 | −11 |
| 3 | 4 | 3,240 | 87–117 | 120 | 3 |
| 3 | 5 | 29,403 | 290–340 | 385 | 45 |
| 3 | 6 | 265,356 | 901–1,027 | 1,220 | 193 |
| 3 | 7 | 2,390,391 | 2,789–3,011 | 3,735 | 724 |
| 3 | 8 | 21,520,080 | 8,476–8,946 | 11,396 | 2,450 |
| 5 | 2 | 300 | 62–82 | 76 | −6 |
| 5 | 3 | 7,750 | 372–421 | 436 | 15 |
| 5 | 4 | 195,000 | 1,928–2,053 | 2,298 | 245 |
| 5 | 5 | 4,881,250 | 9,828–10,141 | 11,759 | 1,618 |

All 32,087,311 unordered pairs across the tested widths are included in the census. At seven ternary digits the extreme pairs are (573,1302) within and (1840,2083) across. A positive gap makes every leaf's first $p-1$ neighbors exactly its siblings. This conclusion is invariant under arbitrary renaming of the leaves. The threshold first becomes positive at 7, 4 and 3 digits for bases 2, 3 and 5 respectively and stays positive through the tested endpoints. Eventual separation for every prime is a conjecture.

## 2. Which tree can we recover?

The tree in question groups leaves by congruence modulo $p^j$ for all $j$. A direct Hamming threshold cannot generally do everything. In the four-digit ternary example the ranges at divisibility exactly 9 and exactly 3 overlap. The next experiments distinguish three different information models.

**Unlabeled Hamming matrix, no catalog.** The exploratory procedure reads only a shuffled distance matrix and the branching factor. At each stage form the cross sums over all pairs of leaves in two clusters, retaining the diagonal sums. For matrix $M$ with $m$ rows center the scores by $m M_{ij}-M_{i+}-M_{+j}$. Include each cluster in its own group. If the $p$ nearest lists form a partition, merge those lists. Otherwise take the list with greatest margin to its first excluded neighbor, remove it and repeat. For the final nine ternary clusters enumerate the 280 partitions into triples. Minimize first the sum of the three smallest internal edge scores (one per triple), then the sum of all nine internal scores. This last rule was selected during exploration through seven digits. Score the output against the hidden labels only after grouping. Replay seed 35.

| Field and width | Wrong groups at each step, leaves upward |
|---|---|
| 3, 4 | 0, 2, 3 |
| 3, 5 | 0, 0, 2, 2 |
| 3, 6 | 0, 0, 0, 5, 3 |
| 3, 7 | 0, 0, 0, 0, 0, 0 |
| 3, 8 | 0, 0, 0, 0, 0, 0, 2 |
| 5, 4 | 0, 0, 0 |
| 5, 5 | 0, 0, 0, 0 |
| 2, 11 | 0, 0, 0, 0, 0, 2, 0, 6, 4, 2 |

A wrong group mixes residues. The root itself is automatic. The extra eight-digit test recovered all nine modulo-9 groups but joined two of the three modulo-3 groups incorrectly. Failure of this heuristic is no impossibility result.

**With a labeled reference.** Two integers per leaf suffice in every ternary and base-five census and at binary widths 5 through 11. Store the sum of distances and the sum of squared distances to all leaves. These pairs are distinct at each such width. For example the first sum alone gives 2,029 distinct values at ternary width seven, while the pair gives 2,187. A permutation preserves these pairs, so matching to a labeled catalog recovers every label and the entire tree. Even without labels their uniqueness proves the distance matrix has no nonidentity isometry. It does not by itself tell us which groups are arithmetic siblings.

**Contact at infinity.** If a different polynomial distance is allowed, [C15.1](https://github.com/berXpert/witt-carry-atlas/blob/main/research/chapter15/README.md#151-reconstruction-at-infinity) solves the full tree at every prime and length. For distinct leaves put $i=1+v_p(x-y)$. The number of equal high coefficients before the first disagreement is
$$
R=p^i-1+(p-1)(n+1-i).
$$
Its successive increments are $(p-1)(p^i-1)>0$. Thus $R$ uniquely determines the shared low-digit count. Thresholding $R$ reconstructs each partition, up to branch labels. The Hamming count discards the positions of disagreements, so this reconstruction uses additional information.

## 3. Why doubling occurs

Let $A$ be a parent response and $Z$ the child obtained by appending a high zero. The Witt ghost equation gives for a new digit $b$
$$
A_b=Z-\sum_{k=1}^{p-1}\frac{\binom pk}{p} b^{p-k} A^k.
$$
Divide in the integers before reduction. In base three the two nonzero children are exactly $Z-A-A^2$ and $Z-A+A^2$. At a point with $e=\operatorname{ord}Z>0$, both have order $2e$ exactly when $\operatorname{ord}(Z-A)>2e$. Indeed if the difference has smaller order than $e$, its order wins. If it has order $e$, the linear difference wins. If it has greater order than $e$, the parent also has order $e$ and a tie at $2e$ cancels for exactly one sign.

The same criterion holds for **all** nonzero children together for odd primes. If $A$ is a unit at the point, the displayed correction as a polynomial in $b$ cannot vanish for all nonzero $b$ since it has a nonzero leading coefficient and vanishes at zero. Otherwise the linear term is $A$ and the quadratic coefficient runs through all nonzero elements as $b$ varies. Higher powers have strictly larger order. For binary the sole nonzero child equals $Z-A$, so equality at $2e$ is required. Points with $e=0$ require a separate nonvanishing check.

For primes at least five the [existing Atlas theorem](https://github.com/berXpert/witt-carry-atlas/blob/main/foundations/witt-response-proof.md) already gives order $2^k$ at zero for $k$ nonzero digits. Full profiles at all field points are a stronger test. At five base-five digits all 625 families double at zero, 254 double componentwise allowing zero entries, and only 5 do so with every entry positive. At eleven binary digits 296 of 1,024 double at both points. At ternary widths 4 through 8 the corresponding counts are 8/27, 25/81, 84/243, 265/729 and 811/2,187, all with positive orders.

For the four-digit family of 8 the difference orders at $0,-1,1$ are $(15,15,12)$, above twice $(5,5,4)$. At width five for the family of 35 they are $(18,18,16)$ against thresholds $(20,20,16)$. This predicts that the first two orders drop to 18 and a tie breaks the symmetry at 1. The two profiles are $(18,18,30)$ and $(18,18,16)$. At width six the difference orders rise to $(30,30,24)$ and both children double.

## 4. A binary tree of exact ternary doublings

**Proposed theorem.** For arbitrary choices $b_i$ in $\{1,2\}$ put
$$
x_k=8+\sum_{i=1}^{k} b_i3^{2i+1}.
$$
At width $2k+2$, the three orders at $0,-1,1$ are exactly $2^k(5,5,4)$. The same profile holds after padding with one further high zero. The low-to-high word starts with 22 and appends the block $0b$ at every step. This asserts an infinite subfamily, not doubling for arbitrary words.

### Proof

Work locally in $\mathbb F_3[[s]]$ at each point, and write $v$ for order in $s$. Use the [Atlas residual identity](https://github.com/berXpert/witt-carry-atlas/blob/main/exploration/residuals.md). For the zero-padded Witt output suffix $y$ starting at the readout, set $r=y-Vy$, $A=r_0=y_0$. With $S$ dropping the first coordinate, appending $b$ sends
$$
r\longmapsto Sr+D_b(A),\qquad
D_b(X)=S([X]+[b])+[X+b]-[b].
$$
The sum is Witt addition. In particular $D_0(X)=[X]$. For nonzero $b$ use an integer lift $b=±1$. Define $L_{2h}=2·3^h$ and $L_{2h+1}=4·3^h$ for $h≥0$.

**Scalar bound.** Coordinate $j$ of $D_b(X)$ has order at least $L_j$ in $X$ modulo 3. At coordinate zero it is exactly $-bX^2$. To see the general bound, lift over the integers. Its normalized ghost at $j$ is
$$
H_j=F_j-F_{j+1}+X^{3^{j+1}}/3^{j+1},\qquad
F_j=((X+b)^{3^j}-b^{3^j})/3^j.
$$
For $1≤k<L_j$, the coefficient in $F_j$ is
$$
\frac{b^{1-k}(-1)^{k-1}}{k}\prod_{i=1}^{k-1}(1-3^j/i).
$$
The formula also gives zero past the degree. The linear terms cancel. For $k≥2$ in this range the difference of the products, divided by $k$, has 3-adic valuation at least $j-\lfloor\log_3(k-1)\rfloor-v_3(k)$. Indeed all factors are integral at 3 and one can telescope. This bound is at least one for even $j=2h$ (if $k=3^h$, the logarithm is smaller), and for odd $j=2h+1$ except $k=3^{h+1}$. In that case the two exceptional factors with $i=3^h,2·3^h$ together are $1$ modulo $3^{h+2}$, by expanding $(1-u)(1-u/2)$ with $u=3^{h+1}$. The other factors satisfy that congruence individually, as do the next product's factors. This gives the missing power of three.

To pass from normalized ghosts to coordinates, subtract the earlier coordinate powers $D_{b,i}^{3^{j-i}}/3^{j-i}$. By induction write each polynomial as a multiple of $X^{L_i}$ plus a multiple of 3. Raising to $3^{j-i}$ preserves congruence modulo $3^{j-i+1}$, and $3^{j-i}L_i≥L_j$. Thus no lower coefficient survives. This proves the bound.

**Order bookkeeping.** If two Witt vectors satisfy coordinate bounds $v(z_j)≥c_j$ with $c_{j+1}≤3c_j$, their sum and negatives satisfy the same bounds. Witt coordinate polynomials are homogeneous with weights $3^i$ at coordinate $i$. We use this observation also with smaller common bounds on the summands.

**Seed.** At 0 write $t=s$. For the empty word $y=S([1]+[s])$, so $r=D_1(s)-[s]$. Hence $v(r_0)=1$ and the higher bounds are $\min(L_j,3^j)$. After the first digit $-1$ the bounds are $L_j$ for every $j$, with first order exactly 2 by the scalar formula. The same holds at $-1$ because $V y=[1]+[t]-[1+t]$ is invariant under $t\mapsto-1-t$.

At 1 put $t=1+s$ and $T(s)=S([1]+[s])$. Then $y=[1]+Y$ with $Y=-T(s)-T(-s)$. Indeed $Vy=[1]+[1+s]+[1-s]$ and $3[1]=V[1]$ here. After the first digit $-1$, the suffix is $SY$. Write $R=Y-VY=-D_1(s)-D_1(-s)$, using $[s]+[-s]=0$. Thus $v(R_j)≥L_j$ and $Y_0=2s^2$. The new residual is $SR+[Y_0]$, hence again has bounds $L_j$ and first order exactly 2.

After the second digit $-1$, the bounds at all three points are $L_{j+1}$ since $2L_j≥L_{j+1}$. Its actual first orders are $(5,5,4)$ by direct expansion of the two-digit response (also verified in the replay). Denote the applicable first order by $d$. Appending a zero leaves this order unchanged since $L_2=6>d$. For $j≥1$ the new residual orders are at least $3L_j=L_{j+2}$ by the shift and the fact that $3^j d≥3L_j$. This establishes the induction state after 220.

**Induction.** Suppose $v(r_0)=d≥4$ and $v(r_j)≥c L_j$ for $j≥1$, initially $c=3$, with $d≥4c/3$. Appending either sign gives first order exactly $2d$ because $4c>2d$ (maintain $4/3≤d/c≤5/3$). At $j≥1$ the shifted and scalar terms give bounds
$$
\min(cL_{j+1},dL_j).
$$
These bounds are compatible with the first order by weighted homogeneity. At $j=1$ the bound exceeds $2d$, so appending a zero preserves $2d$. For higher coordinates the shift now gives at least $\min(3cL_j,dL_{j+1})≥2cL_j$ because $L_{j+1}/L_j≥3/2$. The added Teichmüller term has first order $2d$ and $3^j·2d≥2cL_j$ for $j≥1$. Thus the state repeats with $(d,c)$ replaced by $(2d,2c)$, preserving the ratio. This proves the claim.

### Replay notes

The original experiment used a generator, census, clustering procedure and local order checks. The generator uses the integral ghost recursion reduced modulo $p^{n+2}$ before coordinate divisions. A coordinate at index $i$ is kept modulo $p^{n+2-i}$, sufficient for its weighted powers. Constant coordinates are the input digits. GMP packs convolution coefficients into 64-bit slots with a checked upper bound. Distances are counted directly. The independent exact-integer reference is extracted from the [Atlas checker](https://github.com/berXpert/witt-carry-atlas/blob/main/research/chapter15/baseline/check_reconstruction.py), Git blob 19a52c1c66ff8608d6d4a6070c612280268ff561. All 138 rows at widths (2,5), (3,4), (5,2) agree. Local translations use the base-$p$ binomial factorization. A sample of pairs per width checks the highest disagreement formula. The finite checks support the induction but do not replace its proof.
