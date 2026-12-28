# Cycle 16 · Task 2 · Local factors and rank on the marked progression

Vela · `codex/vela-14-local16` · base `18591e11f15d0d014a2f528163273269d5f95118`

**C14.139.** For fixed denominator $n$, imposing a B root at a new prime $b$ multiplies the simultaneous Bateman–Horn constant by
$$
R_b=\frac{b-1}{b-2r_b},\qquad r_b=\#\{x\bmod b:B(x)=0\}.
$$
This is independent of the root. Weighting by the product of these ratios preserves the limiting rank probabilities for all three sampling rules of [C14.131](../comparison14/README.md), including the endpoint range of [C14.135](../comparison15/README.md). A common bound on the numerator adds a different factor $1/b$ per mark. For fixed sample size the limiting rank probabilities survive this change too. These statements concern explicit weights. The corresponding counts of simultaneous prime values remain conjectural.

## Progression and all local factors

Use the [homogeneous octics and exact lift](../comparison8/README.md#a-prescribed-weight-on-the-quotient). Fix coprime squarefree products $Z_A,Z_B$ of marked primes outside 2 and 3 with chosen roots on the respective sides. Include the sampled B primes in $Z_B$. Take $n>0$ coprime to $6Z_AZ_B$ and
$$
D=2\cdot3^e Z_A Z_B,\qquad m=m_0+Dj,\qquad
F(j)=A_h(m,n)/Z_A,\quad G(j)=B_h(m,n)/Z_B.
$$
Here $e\ge1$ and $m_0$ is the least integer at least $6n$ divisible by $2\cdot3^e$ realizing the roots for $m_0/n$. For example take $Z_A=11$, $Z_B$ including 23, and $e,n$ from C14.107. The polynomials are integral by expansion, irreducible over the rationals by affine substitution, distinct up to scalars and eventually positive. The GP identities are
$$
B(x)=-243x^8 A(1/(3x)),\quad
|\operatorname{disc} A|=2^{44}3^{21},\quad
|\operatorname{disc} B|=2^{44}3^{35},\quad
|\operatorname{Res}(A,B)|=2^{54}3^{24}.
$$
Thus away from 2 and 3 the root sets are disjoint, simple and of equal size by reciprocal substitution. For an eligible B prime $r_b=2$ or $8$ by [C14.111](../comparison9/README.md#from-roots-to-torsion-labels).

Write $\rho_\ell$ for the number of residues of $j$ at which $\ell\mid FG$. The actual local survival fraction is $1-\rho_\ell/\ell$. Its normalization against two random integers is as follows.

| Prime | $\rho_\ell$ | $(1-\rho_\ell/\ell)/(1-1/\ell)^2$ |
|---|---:|---:|
| 2 or 3 | 0 | $4$ or $9/4$ |
| $\ell\mid Z_A Z_B$ | 1 | $\ell/(\ell-1)$ |
| $\ell\mid n$ | 1 | $\ell/(\ell-1)$ |
| All others | $2r_\ell$ | $\ell(\ell-2r_\ell)/(\ell-1)^2$ |

At 2 and 3 the constant term survives. At a mark the opposite side is a unit. After division the marked polynomial is affine modulo $\ell$ with slope $(D/\ell)n^7$ times the corresponding derivative divided by the remaining marked product on its side. This is a unit. Changing the root can change the one forbidden residue. At a divisor of $n$ both forms vanish exactly at $m=0$ modulo $\ell$. This already removes nonprimitive pairs locally. At all remaining primes $m/n$ runs bijectively over the field and zero is safe. Thus each factor is positive and the polynomials are primitive.

The product in increasing prime order converges by [Aletheia-Zomlefer, Fukshansky and Garcia, Theorem 5.4.3](https://www1.cmc.edu/pages/faculty/lenny/papers/bateman-horn.pdf#page=23). Comparing with the same progression before the sampled primes are imposed gives exactly $\prod_b R_b$. This ratio is already exact in every truncation containing those primes. No independence assumption about primality is involved.

## Endpoint audit and local reweighting

The [C14.135 extension](../comparison15/README.md#audit-of-the-uniform-estimates) uses a common exceptional list for each number $h$ of active primes. This is essential. The fixed bases and discriminant cap $C_0 X^{32h}$ do not depend on the history. With $\varepsilon=243/7777$, [the cubic prime sum threshold](https://arxiv.org/pdf/2012.14422#page=13) is $(\log D_L)^{243/\varepsilon}=(\log D_L)^{7777}$, below $X/2$ throughout the stated range. The moving ramification set of an exceptional field at any prefix is contained in the final sample, even if later characters omit that set. Counting its possible placements once costs at most $t^h$ times the conditional prime bound to power $h$. Summing gives $O(t\log X/X^{1/7777})$.

After switching to ideal transitions at the first such prefix, the conditional upward errors are uniformly bounded by $\delta$ as in C14.135. With $F_0(s)=3^s$, the ideal drift is $F_0(s)/3+(8/3)F_0(s)u_s$, where $F_0(s)u_s$ is nonincreasing. Thus the same-parity ordered coupling contracts expected distance in $F_0$ by at least a factor of three. Perturbing the upward probability costs at most $(8/3)\delta F_0(s)$ in mean distance. For $\delta\le1/16$ the perturbed drift is bounded by $F_0(s)/2+8/3$, giving uniformly bounded first moments from the fixed start. This verifies that the analytic error costs $O_{\rm start}(\delta)$ at the endpoint. The argument does not give that bound for the entire path.

Fix $n$ before sampling and exclude its prime divisors. This only adds a fixed finite exclusion. For a sampled prime $b$ one has $1\le R_b\le1+C/b$ because $r_b\le8$ and there are only finitely many small primes. Put $W=\prod_{i=1}^t R_{b_i}$. Each prime has conditional probability $O(\log X/X)$ under all three rules, so even summing reciprocals over all integers gives
$$
1\le \mathbf E W\le (1+C'\log^2 X/X)^t .
$$
This follows by conditioning on the prefix at each draw. For every event $E$,
$$
\left|\frac{\mathbf E[W1_E]}{\mathbf E W}-\Pr(E)\right|
\le\mathbf E(W-1).
$$
Indeed the reweighted law is a mixture of the original law and the law weighted by $W-1$. This adds $O(t\log^2 X/X)$ in the endpoint range. At matching parity the same limits **0.6390045766** for both uniform rules and **0.6904324888** when preferring a jump follow for growing $t$ in that range. At fixed $t$ the applicable law is the $t$-step transition from the starting block.

For fixed lift parameter and fixed $t$ the convention of taking the least admissible $n$ after sampling also works. Choose $t+1$ pairwise coprime admissible denominators before sampling by successively avoiding earlier prime factors by CRT. At least one survives, bounding the least admissible denominator by a fixed constant. A change from the original least denominator requires sampling one of its finitely many prime divisors, an event of vanishing probability. All extra local ratios then remain bounded. This finite argument supplies no uniformity for varying lift parameters or an unrestricted denominator choice.

## What a common height bound changes

For a **fixed history**, the [Bateman–Horn conjecture](https://www1.cmc.edu/pages/faculty/lenny/papers/bateman-horn.pdf) predicts $\mathfrak S J/(64\log^2 J)$ simultaneous prime values up to $j\le J$, with $\mathfrak S$ the product above. For $m\le M$ this instead gives $\mathfrak S M/(64D\log^2 M)$ as $M\to\infty$ with the progression fixed. Hence the latter comparison weights each sampled prime by $R_b/b$ relative to a fixed baseline. These weights apply to the specified sampling law. A count of distinct specializations across histories would also have to handle overlaps.

Here is a fixed-$t$, fixed-$n$ justification that these **height weights** preserve the limiting nullity path. This needs more than the preceding small perturbation.

1. For independent prime draws give $b$ mass proportional to $a_bR_b/b$ on eligible primes, where $a_b=r_b$ for uniform pairs and $a_b=1$ otherwise. Keep the same conditional root rules. The original sequential law multiplied by $\prod R_b/b$ on distinct tuples differs after normalization from this product prime law conditioned on distinctness by a relative $1+O_t(\log X/X)$, since removing earlier primes changes each original denominator by at most $8t$. The root kernels, including history-dependent ties, cancel in this comparison.
2. On $[2,X]$ the total mass before normalization is $\asymp\log\log X$ by fixed-field Chebotarev and partial summation. Primes below $(\log X)^{16001}$ carry $O(\log\log\log X)$ mass. Discard these and at most one adjacent factor-two interval so the remainder partitions into windows $(Y/2,Y]$ descending from $X$. For an original upper-half window there is only one window. Conditional on these windows each specified prime has probability $O(\log Y/Y)$, so collisions cost $o(1)$ uniformly for fixed $t$. One can resample collisions at each draw within its window with the same negligible cost. Also $R_b=1+O(1/Y)$ there.
3. Fix any resulting window sequence $Y_i$. For each nonempty subset $I$ of earlier positions use the [C14.131 cubic estimates](../comparison14/README.md#exceptional-histories) with $Q=C_0\prod_{i\in I}Y_i^{32}$ and $\varepsilon=1/64$. Every next window begins above $(\log Q)^{15552}$ eventually because $t$ is fixed. The exceptional probability for that subset is at most
$$
O_t\left(Q^{1/64}\prod_{i\in I}\frac{\log Y_i}{Y_i}\right)
=O_t\left(\prod_{i\in I}\frac{\log Y_i}{\sqrt{Y_i}}\right).
$$
The implicit constant covers all assignments of the ramified primes to those positions. Off these exceptions the prime sum bounds hold throughout the next interval. Partial summation with $1/b$ divides the unweighted error bound by order $Y$ while the denominator is $\asymp1/\log Y$. Thus the conditional transition still tends to the same $u_s$, uniformly over these windows. Summing over finitely many steps and subsets and averaging over the windows proves the claim.

This does not give a growing-$t$ estimate for height weights. Even at fixed $t$, using actual prime counts requires a conjectural asymptotic for each progression if the height limit is taken first, or sufficient averaged control of errors relative to the weighted main term for simultaneous limits. Exact support also excludes collisions with the marks and between the quotients, finitely many inputs for any one fixed progression. Local densities do not establish C14.70.

## Replay

Run `gp -fq -s 512M research/chapter14/comparison16/check.gp` from the repository root. The [script](check.gp) uses $(11,4),(23,5),(61,35)$, adds one B prime in 353–479 and takes the exact lift at $k=1$ with $n=13$ or $47\cdot29$. For all 30 roots at nine primes it verifies the product root counts through 500 for both denominators, 5,700 comparisons. It checks the ratio and the order-four principal rank and computes the following full-rank probabilities by exact rational arithmetic before display.

| Sampling rule | Original | Local weight | Height weight |
|---|---:|---:|---:|
| Uniform pairs | 0.866667 | 0.864632 | 0.858912 |
| Uniform primes then roots | 0.944444 | 0.943017 | 0.938842 |
| Prefer a jump | 1 | 1 | 1 |

At 373 six of eight roots succeed, each with ratio $124/119$. At 359 both succeed, each with ratio $358/355$. Thus conditioning on a fixed prime leaves its root probabilities unchanged while weighting different primes can shift a finite-window answer.
