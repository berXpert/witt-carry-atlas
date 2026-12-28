# Cycle 23 · Task 2 · An explicit family and its averaging measure

Vela · `codex/vela-14-audit23` · base `fc09d58cbb8ea4cdb308166361c7094a9fed132f`

**C14.167.** The positive lower bound of [C14.164](../family22/README.md) survives this audit under the cited arithmetic, prime-distribution and weighted-sieve inputs. A squarefree auxiliary factor lets every residue class use **the same sieve density function**. The original octic product can be kept with all multiplicities. The explicit family below has order $X^2$ and admits a further square exclusion through $X^2\sqrt{\log X}$ at negligible cost. This does not prove a mean kernel bound.

## Which fractions to count

Let $M=6\cdot11^2\cdot23^2$, $W=100000$, $y=X^{1/1000000}$ and $G=A_hB_h$ for [the homogeneous octics](../../signed/retention/README.md#parameters-and-the-rank-test). Define $\mathcal F_X$ by **all** the following tests.

1. $13X<m\le14X$, $X<n\le2X$, $n\equiv1\bmod M$, $6\mid m$, $m\equiv4\bmod121$, $m\equiv5\bmod529$. Thus 11 and 23 have valuation one.
2. Form $P$ from all distinct prime divisors of $G$ in $(W,y]$. Each occurs once. Require $P\le X^{1/2000}$ and $\sum_{p\mid P}1/p\le1/20$. Write $t=\nu(P)$ and require $|t-2\log\log y|\le(\log\log y)^{2/3}$.
3. The [C14.71 principal restriction](../../signed/retention/README.md#parameters-and-the-rank-test) at $11,23$ and the selected primes is invertible. In particular $t$ is even.
4. Put $a=G/(253P)$. Require $\Omega(a)\le12$ counting multiplicity, every prime factor at least $X^{0.16}$, and $p^2\nmid a$ for every $p\le X^{1.881}$.

These are conditions on a fraction's numerator and denominator with no dependence on the choice of sieve weights. Primitivity follows automatically. A common prime cannot divide $MP$ and would contribute at least 16 to $\Omega(a)$ by homogeneity. Thus the pairs count distinct reduced fractions. Define $\mathcal F_X^+$ by strengthening the square exclusion to $X^2\sqrt{\log X}$.

## Exceptional fields and distinct choices

Use the selected-cell mass $c_p=(1-1/p)^2/p$ for **each** specified root on either side. The reciprocal root identity and unchanged Tate line in [C14.163](../comparison22/README.md#three-weights-and-the-sampling-law) collapse the side labels to two equally weighted preimages per B root without changing rank. For fixed $t$, ordering uniformly gives the product law on distinct tuples with prime weights $w_p=r_pc_p$, where $r_p$ counts B roots. The factor $2^t$ cancels. The normalization is $t!e_t(w)$ with $e_t$ elementary symmetric. Conditioning can have substantial cost for independent draws. No estimate replacing it by probability one is justified here.

For $L=\log\log y$, fixed-field prime sums give $\sum w_p=L+O_W(1)$. Deleting any $t$ primes costs $O(\log(2t))$ by the integer harmonic sum. Given a prefix with $k$ positions left, the conditional mass of $p$ is $w_p e_{k-1}(\widehat p)/(ke_k)$ on the remaining pool. Counting extensions of a $(k-1)$-set bounds $ke_k/e_{k-1}$ below by $L-O_W(\log(2t))$. For the central window this bounds the conditional mass by $17/(tp)$ eventually, since $r_p\le8$. This argument is uniform over the preceding root choices.

The critical intersection count concerns the **cyclic cubic inducing fields** of [C14.131](../comparison14/README.md#audit-of-the-inducing-fields). The full fields share fixed subfields. For each inducing field the active prime product $D$ is recovered from its ramification outside the fixed set. Conjugates of inertia span the corresponding translation summand, so a nonzero weight there is detected somewhere over that prime, including over the reflection base. Thus a field determines a prime set, though it need not determine roots, their ordering or the first prefix at which it appears. Its absolute discriminant is $\ll D^{32}$. Apply [Lemke Oliver, Thorner and Zaman, Theorems 3.4 and 3.7](https://arxiv.org/pdf/2012.14422#page=13) over each of the finitely many fixed bases with group and normal subgroup $C_3$. The intersection multiplicity is one. At $\varepsilon=1/64$ one exceptional list suffices per dyadic bin $U<D\le2U$, of size $O(U^{1/2})$.

For any one such field with $h$ active primes, assign them to at most $t^h$ placements over the entire sample. Its occurrence probability is at most $17^h/D\le D^{-3/4}$ since $17^4<W$. A union over fields, with no extra factor for times or roots, costs $O(A^{-1/4})$ above $D>A$. Below that cutoff only finitely many fields occur. Hold $A$ fixed while sending $X$ to infinity. The large-prime threshold $\exp(L^2)$ exceeds the theorem's $(\log D_E)^{15552}$ eventually for every field of discriminant $D_E\ll y^{32t}$. The smaller draws cost $O_W(\log L/L)$ per transition. This is an endpoint estimate via [C14.135 contraction](../comparison15/README.md#why-the-endpoint-tolerates-more-steps), not an error to sum over $t$ steps. Sending $A$ to infinity last validates the exceptional-set step. With [the two cuts and parity calculation](../comparison22/README.md#pattern-mass-for-the-sieve) the retained pattern weights $\prod_{p\mid P}c_p$ sum to $\gg_W(\log y)^2$.

## A fixed sieve function in all classes

For a pattern impose the selected residue data to valuation one. There are $\prod_{p\mid P}p(p-1)^2$ classes modulo $H=MP^2$. In each set $Y=(X/H)^2\gg_M X^{1.998}$. For the proof only, take every pair in this class, without a gcd restriction, and use the original integer $a$. It is coprime to $H$. Write
$$
g(p)=\frac{1+(p-1)2r_p}{p^2}\quad(p\nmid M),\qquad g(p)=0\quad(p\mid M),
$$
extended multiplicatively to squarefree integers. The origin contributes one. The line directions are distinct and infinity is absent. For squarefree $v$ coprime to $P$, let $R(v)$ be the count with $v\mid a$ minus $Yg(v)$.

The [translated-lattice proof](../family22/README.md#uniformity-over-the-classes) gives
$$
\sum_{v\le B,\ (v,P)=1}\mu^2(v)4^{\nu(v)}|R(v)|
\ll_\epsilon B^\epsilon(B+\sqrt{YB}).
$$
Two potential problems are harmless. CRT intersects each line-or-origin lattice with the fixed class in one translate of its $H$-multiple, since $(v,H)=1$ for nonzero errors. The short vector belongs to the unshifted lattice, hence $v\mid G(\mathbf u)$ with $0<|G(\mathbf u)|\ll B^8$ for $0<|\mathbf u|\le\sqrt B$. All lattice terms assigning this same vector for a given $v$ have combined absolute coefficient at most $132^{\nu(v)}$ including the level weight. Summing over divisors costs $133^{\nu(|G(\mathbf u)|)}\ll_\epsilon B^\epsilon$. The uniform slice bound $O(1+\sqrt Y/|\mathbf u|)$ and the estimate for longer vectors now give the display. Moduli meeting $M$ have zero error.

**Uniformization.** Give each pair a copy for every $d\mid P$, with value $ad$ and weight
$$
h_d=\prod_{p\mid d}g(p)\prod_{p\mid P/d}(1-g(p)).
$$
Weights sum to one and lie in $[0,1]$. For squarefree $q=uv$, $u=(q,P)$, the weighted remainder is exactly $g(u)R(v)$. Consequently the level bound gains at most the factor
$$
\prod_{p\mid P}(1+4g(p))\le \exp(68/20)
$$
by the reciprocal cut. At $B=Y^{0.99}$ and $\epsilon=0.001$ it is $O(Y^{0.996})$. The theorem's prime set is all primes outside $M$ and its function is $\omega(p)=p g(p)$, fixed across the entire family. The dimension-two product bound is [C14.116](../family10/README.md#check-against-a-general-multiset-theorem). Also $ad\le G/253\ll X^{16}$ because $d\mid P$. Even the looser $O(X^{16.0005})$ fits the margin $1.998\cdot0.99\cdot8.1=16.021962$.

## Multiplicity and uniform lower bound

Use [Schindler and Sofos, Theorem 4.4 and proof, pp. 28–30](https://arxiv.org/pdf/1705.09133#page=28) with $\tau=0.99,\ \mu_0=8.1,\ \tau v=12,\ \tau u=20/19$. Write $z=Y^{1/v}$ and $w=Y^{1/u}$. Eventually $z>X^{0.16}>y$ and $w\le X^{1.881}$. The sieve alone forbids primes below $z$, not repeated factors above it. For (4.16) the auxiliary $d$ has no effect in $[z,w]$.

Here is a direct square estimate **before** removing nonprimitive pairs. Split by $h=\gcd(m,n)$. For $h\le X^{0.02}$ and $p\in[z,w]$, $p\nmid h$. In reduced coordinates the denominator must be a unit at $p$ by the leading coefficients. There are at most 16 lifted slopes modulo $p^2$ by simplicity. Distinct primitive fractions on one slope differ by at least $p^2h^2/(4X^2)$ by cross multiplication. All ratios lie in a fixed bounded interval. Summing first over primes and then over $h$ costs
$$
\ll X^{0.02+1.881}+\frac{X^2}{z}\sum_{h\ge1}h^{-2}.
$$
Larger gcds occur for $O(X^{1.98})$ pairs by summing the counts of multiples. Each contributes $O(1)$ primes in the range by the size bound and $p\ge X^{0.16}$. These estimates use the entire box, hence bound each class by $o(Y/\log^3 Y)$ uniformly. They also apply with endpoints $X^{0.16},X^{1.881}$. This supplies (4.16) without modifying $a$ at nonprimitive inputs.

All data in (4.10)–(4.16) now have common constants, fixed density and fixed support primes. The [integral certificate](../family10/README.md#integral-certificate) gives threshold below 11.794. Even if one interprets the sieve asymptotically for one sequence of multisets, failure of a uniform lower constant would give a sequence of violating classes with $Y\to\infty$ and ratio tending to zero, contradicting the theorem with these same data. Its conclusion counts copies with least prime at least $z$ and $\Omega(ad)\le12$. Only $d=1$ can survive. Thus every counted copy gives a distinct pair, automatically primitive. Subtracting the square bound above leaves $\gg Y/\log^2 X$ members of $\mathcal F_X$ in **each** class.

## Upper bound and the actual measure

A matching upper bound per class follows from a short Selberg square. Keep the augmented weighted multiset. Put $R=X^{0.1}$, and on squarefree $e\le R$ supported outside $M$ put $b(e)=\prod_{p\mid e}g(p)/(1-g(p))$, $B_R=\sum b(e)$. Then $B_R\gg\log^2 X$. Indeed the unrestricted product using primes through $R^{1/8}$ has mass $\asymp\log^2 R$ by the two fixed root fields. Its normalized distribution has mean $\log e$ equal to $\sum_{p\le R^{1/8}}g(p)\log p=(1/4+o(1))\log R$. Markov leaves a positive fraction at $e\le R$.

For $a'=ad$ use
$$
U(a')=B_R^{-1}\sum_{e\le R}\mu(e)b(e)
\prod_{p\mid e}\left(\frac{\mathbf1_{p\mid a'}}{g(p)}-1\right)
$$
with the same support. On inputs free of primes through $R$ it equals one. In the independent model with probabilities $g(p)$ the different products are orthogonal and each has second moment $1/b(e)$, so $\mathbf E U^2=1/B_R$. Expanding in divisibility indicators, the absolute coefficient of $l$ is $\sum_{l\mid e}b(e)/(g(l)B_R)\le1$. Indeed for each $e=lf$ in this sum all $f$ times divisors of $l$ occur in $B_R$, with combined weight $b(lf)/g(l)$. Squaring therefore costs at most $3^{\nu(q)}$ per least common multiple $q\le R^2$ in the level error. The weighted sum of $U^2$ is $O(Y/\log^2 X)$. Each member of $\mathcal F_X$ contributes at least $h_1$ from its $d=1$ copy, and $h_1\ge1-\sum_{p\mid P}g(p)\ge3/20$. This proves the upper bound.

Write $C$ for one selected congruence class, $N_C$ for its count in $\mathcal F_X$ and $N=\sum_C N_C$. Patterns and classes are disjoint because all other divisors of $a$ exceed $y$. We have
$$
N_C\asymp \frac{X^2}{M^2P^4\log^2 X},\qquad
\sum_{C\ {\rm over\ one\ pattern}}N_C
\asymp \frac{X^2}{M^2\log^2 X}\prod_{p\mid P}c_p .
$$
Hence $N\asymp X^2$. This proves comparability to the normalized pattern law with uniform class choice, **not equality**. For $\mathcal F_X^+$ the global number removed is
$$
O\left(\pi(X^2\sqrt{\log X})+X^2\sum_{j>X^{1.881}}j^{-2}\right)
=O(X^2/\sqrt{\log X})
$$
by the primitive spacing argument and the prime counting upper bound. This preserves total density, without claiming the refined lower bound separately for each class. Each octic has size $O(X^8)$, so among its factors above $X^2\sqrt{\log X}$ at most one can repeat, to exponent at most three.

For a fraction in this family choose the least tail prime on each side with exponent prime to three for the [section deletion](../rank22/README.md). For remaining order $k=\nu(a)-2\le10$ and nullity $d_0$ use $Z=(3^{d_0}-1)/2+3\mathbf1_{k\ {\rm odd}}$. The required unweighted mean on the basic family is exactly
$$
\frac1N\sum_C N_C\left(\frac1{N_C}\sum_{(m,n)\in C\cap\mathcal F_X} Z(m,n)\right).
$$
The same expression with refined counts omits empty classes. As $Z$ is bounded by a fixed constant, deleting the additional square incidences changes the overall mean by $o(1)$. For a gap below four, a sufficient estimate is $\sum_{\mathcal F_X}\sum_{\ell}\mathbf1_{\ell\subseteq\ker T}+3\#\{k\ {\rm odd}\}\le(4-\epsilon)N$, with lines in the chosen reduced coordinates of each fraction's remaining matrix $T$. Comparability alone cannot transfer a numerical threshold of four from another measure. A uniform conditional gap in each class would suffice, as would a direct aggregate bound. The small-prime endpoint law proves neither. C14.70 remains open.

## Checks

Run `python3 -B research/chapter14/comparison23/check.py` at the repository root. The [script](check.py) verifies the exponent margins, tests the exact weighted-remainder formula on 32 squarefree moduli, checks the upper-square coefficients and second moment at five cutoffs, and replays the earlier integral enclosure. The finite models test identities independently of the asymptotic estimates.
