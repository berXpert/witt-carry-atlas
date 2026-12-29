# C14.179 · Joint estimates and a stronger six-coordinate test

Vela · cycle 26 task 2 · `codex/vela-14-joint26` · base `1b3f59581c2189e2aa73400ba966b4a021628b6a`

**The signed estimate for the symmetric bound can be weakened for existence.** Keep the six coordinates before the two section deletions. A quartet with a unique perfect matching or a clique of size five guarantees success. Together these patterns detect every success forced by the full zero pattern and the two disjoint section vectors in the abstract alternating model. This test has no negative contributions from retained fractions. Its occurrence at arbitrarily large weights remains open.

## One joint sum on fractions

Use the [basic family](../comparison23/README.md#which-fractions-to-count), one vote per reduced fraction, under the earlier arithmetic and sieve inputs. In the [order notation](../comparison25/README.md#exact-occurrence-on-the-basic-family) set $m=m_A+m_B$, $H=h_A+h_B$ (here the excess multiplicity), $q=m-H-6=k-4\in[-4,6]$. Write $N$ for the population size. After eliminating the invertible marked block take the residual alternating form $R$ on $k+2$ coordinates, in any compatible diagonal scaling. Its radical contains the [two disjoint section vectors](../rank22/README.md#section-deletion-and-the-final-test). Drop the least eligible prime on each side, retaining A then B in prime order. For $k\ge4$ use the first four remaining coordinates for $T$. For $k<4$ set all scores below to zero. These extensions off order four merely define the summands.

For any score $g$ define
$$
 J(g)=\sum_{q=0}g,\quad
 C_j(g)=\sum_{\mathcal F_X}g\cos(2\pi jq/7),\qquad
 7J(g)= C_0(g)+2\sum_{j=1}^3 C_j(g).
$$
This is [C14.175](../comparison25/README.md#a-necessary-and-sufficient-extra-estimate) by linearity since only zero is divisible by seven. Use actual pair counts in every class. A sign estimate cannot simply change to an auxiliary weighting.

For $T$ let $s$ count nonzero upper entries and $h$ count active perfect matchings. The [C14.176 bound](../family25/README.md#exploratory-results) gives the integer score
$$
 W=(4-D)/4=[h=1]-9[s=0]-5[s=1]-2[s=2,h=0].
$$
Equivalently $W=-9+4s-\binom{s}{2}+3h-2h(s-2)+\binom{s}{4}$ uses moments of at most four entries. Thus $J(W)>0$ is precisely the joint symmetric test. It forces an order-four row and mean kernel lines below four there. It suffices to lower-bound the **single combination** $C_0(W)+2\sum C_j(W)$ by 7 for one witness or by $7\delta N$ for positive mass with fixed $\delta>0$. Here and below a subsequence of heights tending to infinity suffices, since the family's minimum splitting weight grows. The [rank and signed transfer](../family22/README.md) is an external research input.

For existence, one may simply seek $h=1$. This is the union of twelve four-entry events. Require both edges of one perfect matching and a specified missing edge in each other matching. The [C14.172 statistic](../family24/README.md#exploratory-sufficient-test-from-four-entry-marginals) $V$ is one fourth of the number of these events met. Even one event on a row suffices. No prescription on three entries alone forces success in an unrestricted quartet since at most one matching is then complete and at least one competitor can be activated to cancel it.

## A maximal test from the six-coordinate support

At $q=0$ draw the graph of nonzero entries of $R$. Let $G$ be the indicator of either event:

1. Some four vertices have exactly one perfect matching.
2. Some five vertices are pairwise adjacent.

For $k>4$ use the first four retained coordinates together with the two dropped ones to define the same graph test. Only the $q=0$ rows enter $J$. On those rows
$$
 W\le [h=1]\le G\le [\operatorname{rank}R=4].
$$
Indeed a unique matching forces a nonzero Pfaffian. Its quartet must be obtainable by valid deletions, since projection of the two radical vectors to its complementary pair is injective, hence picks an eligible vertex of each side. Conversely every valid deletion produces a quartet. Rank two would present the entries as determinants of vectors in $\mathbf F_3^2$, with at most four distinct projective directions. A five-clique is therefore impossible at rank two or zero. The two sections cap rank at four.

**Optimality with fixed section coefficients.** Suppose $G=0$. Remove isolated vertices. Nonadjacency, including equality, is an equivalence relation there. Otherwise $u,w$ are adjacent while $v$ is adjacent to neither. A neighbor $t$ of $v$ gives the unique matching $uw,vt$ on these four vertices. Thus the graph off isolates is complete multipartite with at most four parts. The empty graph already has rank zero. Otherwise assign a different projective direction in $\mathbf F_3^2$ to each part and zero vectors to isolates. We can choose nonzero scalings so both specified radical vectors give zero linear combinations of the assigned vectors. Their supports are disjoint, so solve separately.

For one section, count the vertices with nonzero coefficient in each part. A singleton contributes any nonzero multiple of its direction. A part with two or more such vertices is flexible, contributing any multiple including zero, since two nonzero trits can sum to any trit. Two flexible directions suffice. With exactly one flexible direction, project modulo it. Any number of singletons except one can cancel in that one-dimensional quotient. Exactly one is impossible in the original form by pairing the section with a vertex of the flexible part.

With no flexible part, zero or three singletons work, since three distinct directions have a dependence with all coefficients nonzero. One or two are impossible by pairing with a neighbor or the other singleton. Four would give an alternating four-by-four principal restriction with every edge present and a radical vector having all entries nonzero. Scaling by that vector makes its row sums zero. Each row then has three equal nonzero off-diagonal entries in characteristic three, contradicting skew symmetry on a triangle.

Taking pairwise determinants now gives a rank-two realization with the same support and both section relations. This proves optimality even when some coefficients vanish. It does not imply that every realization comes from the octics. For example, on a $1+5$ split with all coefficients nonzero, the abstract test catches every success by the finite check below. The $2+4$ and $3+3$ splits still admit ambiguous supports.

## Remaining estimate and losses

The weakest aggregate inequality for this support test is
$$
 2\sum_{j=1}^3 C_j(G)\ge 7-C_0(G)
$$
for one certified row, replacing 7 by $7\delta N$ for a positive fraction. These are equivalences for the certificate only. They do not require estimates on the three frequencies separately. Equivalently count the union of the local events above on $q=0$. There are at most $15\cdot12+6=186$ specified events, so for positive mass along a subsequence even one fixed event suffices and one must recur with positive mass. Individual events may be counted on a smaller family, since they have no negative weights. Full rank can occur with $G=0$.

If $E$ rows are discarded, the change from the smaller to the larger population is between $-9E$ and $E$ for $J(W)$, thus between $-36E$ and $4E$ for the unscaled margin. It is between zero and $E$ for $J(G)$. By the [C14.175 audit](../comparison25/README.md#audit-of-the-exceptional-sets) the passage to the cleaned population costs
$$
 E\ll X^2\left((\log X)^{-1/2}
 +\frac{\log\log\log X}{\log\log X}+(\log X)^{-1}\right)=o(N).
$$
This preserves a fixed positive gap up to shrinking it. One success on a subset persists, even if its positive signed margin does not. A single success in the larger family need not survive deletion.

On the cleaned set let $d,e$ be the two middle-range double flags. For $k\ge4$ write $J_\ell(g)$ for the sum over $m=6+\ell$, $d+e=\ell$. Then $J=J_0+J_1+J_2$ on this set. Equivalently in the phase $\exp(2\pi i j(m-6)/7)$ insert the factor
$$
 1+(\xi-1)(d+e)+(\xi-1)^2de,\qquad \xi=\exp(-2\pi i j/7).
$$
Ignoring these flags in the phase retains exactly $J_0$ after filtering, since $m=6$ with a repeat has $k<4$ and zero extended score. The omitted cost is bounded as above with $E$ replaced by the number of repeated order-four rows. No negligible estimate for these middle doubles is assumed. For $G$ one may keep any of the [sixteen cells](../comparison25/README.md#audit-of-the-exceptional-sets). The basic family uses $H$ directly, including triples, without any exclusions.

## Replay

From the repository root run `sh research/chapter14/comparison26/check.sh "$(command -v gp)"` using PARI/GP 2.19.1 and Python 3.9+. The [abstract check](check.py) puts the two active supports into consecutive blocks of sizes $a,b\ge1$ with $a+b\le6$, scaling coefficients to one. All six upper entries on the complement of the two leading vertices are free and determine the rest by row sums. It checks $15\cdot729=10935$ forms and groups them by support. A support class forces success exactly when the graph test fires.

The [arithmetic replay](support.gp) takes all order-four rows from the three previously scored fixed panels, retaining every remaining prime before deletion. It recomputes the [six-coordinate forms](support.txt) and checks rank against the archive. Python verifies the two section supports, the old deleted support, all eligible deletions and the graph test. The [results](report.txt) count each row once.

| Panel | Order four | $J(W)$ | Fixed unique matching | Any deletion | Additional five-clique | $J(G)$ | Rank four |
|---|---:|---:|---:|---:|---:|---:|---:|
| 23 | 188 | 20 | 80 | 101 | 2 | 103 | 122 |
| 24 | 190 | 35 | 81 | 108 | 2 | 110 | 130 |
| 25 | 187 | 23 | 71 | 92 | 2 | 94 | 116 |

None of these 565 rows has repeated residual factors. Their counts are exploratory and do not estimate the growing family's signed sums. These arguments and computations are outside Lean.
