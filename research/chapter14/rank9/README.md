# Cycle 9 · Task 1 · Five B factors from three lifts

Astra Researcher · `codex/astra-14-five9` · base `7372effe6c87ccaac31746e43c591b24042dd3a3`

**C14.110.** After preparing the fixed pair, three variable global lifts and a fourth evaluation row recover the full obstruction rank, including on failures. Four of eight certified supports give exact rational rank two. On the held-out $k=30$ progression, two individual entries vanish in a successful test at full weight 205,891,132,094,660.

## Why deleting two coordinates preserves the full rank

Use the [C14.106 parent conditions](../rank8/README.md#hypotheses-and-criterion), with $A_h=11p$ and $B_h=23b_1b_2b_3b_4b_5$ for eight distinct primes. Write $M$ for the [C14.71 matrix](../../signed/retention/README.md#parameters-and-the-rank-test). In dual bases it is alternating. Delete $p,b_5$ and let $W$ denote the span of the six retained coordinates.

The two section classes belong to the radical. They project onto the two deleted coordinates because $P-Q$ is nonzero at $p$ and zero at $b_5$, and $P+Q$ has the reverse pattern by the [component and tame calculation](../rank2/README.md#c1483--omit-one-prime-from-each-octic). Thus $W+\operatorname{rad}M$ is the whole space, even when the radical has dimension greater than two. In a basis adjoining these two section vectors to $W$, the form is the restriction to $W$ with two zero rows and columns appended. **Its rank is unchanged.** This holds for any B omission. If the five factors have multiplicities, choose an omitted factor whose exponent is prime to three. One exists when $23$ occurs just once by the [single-coordinate contradiction](../rank8/README.md#hypotheses-and-criterion). Only the squarefree case was scanned.

## The four-coordinate test

Let $F=(11,23)$ and $U=M_{FF}$, invertible by the fixed-pair check. Number the four other retained primes by $1,2,3,4$. Eliminating $F$ gives
$$
 S_{ij}=M_{b_i b_j}-M_{b_i F}U^{-1}M_{F b_j},\qquad
 \operatorname{rank} M=2+\operatorname{rank} S.
$$
Independent row and column scalings induce the corresponding scalings on $S$, since the inner scalings cancel with the inverse. Work directly in the GP bases. In particular opposite entries have identical zero status, though their values need not be negatives.

For each $j\le3$ use the [adjusted lift](../rank8/README.md#hypotheses-and-criterion) at $b_j$ and evaluate on all four rows. This gives the first three columns of $S$. Only the four primes and $s$ modulo each are variable inputs after the support has been certified. The fourth prime needs no global lift. No data from $p,b_5$ enter the rank calculation.

1. If the leading three-by-three block vanishes, the only possible edges meet coordinate four. Then $S$ has rank zero for a zero fourth row on the three known columns and rank two otherwise. Indeed a nonzero edge supplies an invertible pair, and the first three columns are all multiples of a single vector.
2. Otherwise choose the lexicographically first pair $i<j\le3$ with $S_{ji}\ne0$, and write $h$ for the remaining index among the first three. Compute in $\mathbf F_3$
$$
 a=S_{4h},\quad b=\frac{S_{4i}S_{jh}}{S_{ji}},\quad
 c=\frac{S_{4j}S_{ih}}{S_{ij}},\qquad z=a-b-c.
$$
Eliminating this second invertible pair leaves a two-by-two block with off-diagonal entry $z$ in row four. It is alternating up to scalings. Thus $\operatorname{rank}S=2+2[ z\ne0 ]$. The three terms acquire the same nonzero factor under independent scalings.

Full obstruction ranks $6,4,2$ give 3-Selmer dimensions $2,4,6$ respectively. Only rank six certifies rational rank two by the section lower bound and C14.71. Lower matrix rank alone does not prove an extra rational point.

## Replay and cancellation controls

For the [C14.106 progression](../rank8/README.md#independent-matrix-comparisons), run all $j$ from zero through each inclusive cutoff below. Screen coprimality, probable primality of $p$ and the partial GP factorization `factor(B_h/23,30000)`. Require five rows of exponent one, probable primality of the last cofactor and eight distinct primes. Check all primes with `isprime`, both products, the weight congruence and the fixed residues. Composite cofactors can hide additional supports. The zero yield at $k=40$ concerns only this screen.

| $k$ | Last $j$ | Coprime | Probable $p$ | Certified supports | Rank six | Entries lost / gained |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 30,000 | 27,694 | 1,284 | 4 | 3 | 7 / 4 |
| 3 | 60,000 | 51,430 | 2,140 | 2 | 0 | 1 / 4 |
| 30 | 100,000 | 63,860 | 1,438 | 2 | 1 | 5 / 1 |
| 40 | 100,000 | 79,926 | 1,304 | 0 | 0 | 0 / 0 |

Development used $k=1$. The same predictor ran on the held-out $k=30,40$ ranges and an additional $k=3$ cancellation check. For each hit [five.gp](five.gp) orders the B factors increasingly, omits the largest and predicts before computing the full eight-by-eight matrix with `obmat`. It verifies the raw and adjusted columns against direct elimination, the full rank and all five deletion ranks. Both paths share the point-field routines. The [transcript](replay.txt) records both four-by-three arrays, the pivot $(i,j,h)$ and the terms $(a,b,c)$.

* The first elimination kills 13 nonzero lower-triangle entries and creates nine out of 48 comparisons. At $k=30,j=11295$ two disappear, but $(a,b,c)=(2,0,0)$ gives rank six. At $j=53386$ three disappear and one appears, yet $(0,0,0)$ gives rank four.
* At $k=3,j=11086,27296$ the final terms are $(1,0,1)$ and $(2,0,2)$ respectively. Both nonzero $a$ entries cancel, leaving rank four.
* No scanned support had full rank two. Separately the code tests all 729 alternating four-by-four matrices over $\mathbf F_3$ under all 256 independent row and column scalings. The unscaled ranks $0,2,4$ occur $1,260,468$ times respectively. These are linear algebra controls, without an arithmetic realization claim.

Run from the repository root with PARI/GP 2.19.1 and a 512 MB stack, replacing the executable path as needed.

```sh
sh research/chapter14/rank9/check.sh /tmp/witt14gp/gp
```

The original retention and new transcripts matched. No Fourier data or Lean proof enters this replay. The [level-32 transfer](../../signed/excess/README.md#a-reduction-to-unchanged-rank-on-explicit-surfaces) supplies both degrees equal to the full weight. Producing the required support and a nonzero final entry at unbounded marks remains open for C14.70.
