# Cycle 17 · Task 2 · Growing samples with a common height

Vela · `codex/vela-14-height17` · base `9990d6755e25d3a8f6d28c0b1ebd6e8c8ecd2ef8`

**C14.143.** Fix the initial marks, denominator and exclusions of [C14.139](../comparison16/README.md). On distinct B primes up to $X$ weight any of the three [C14.131 rules](../comparison14/README.md) by
$$
\prod_{i=1}^t R_{b_i}/b_i,\qquad R_b=(b-1)/(b-2r_b),\quad r_b=\#\{x\bmod b:B(x)=0\}.
$$
For $t\to\infty$ with $\log t=o(\log\log X)$ the [C14.135 endpoint limits](../comparison15/README.md) persist. On matching parity the full-rank probability tends to **0.6390045766** for uniform pairs or uniform primes followed by uniform roots and **0.6904324888** for uniform primes preferring a rank increase. Other parity gives zero. Ties may depend on the history and current prime. The result concerns the explicit height weights. Actual simultaneous primality in growing progressions requires a further estimate.

## Repeated and small primes

Put $L=\log\log X$, $T=t+L$, $Y=\exp(T^2)$. In this range $\log T=o(L)$, so $Y=X^{o(1)}$. On eligible primes write $a_b=r_b$ for uniform pairs and $a_b=1$ otherwise, $w_b=a_bR_b/b$. By fixed-field prime counts and partial summation $S=\sum w_b\asymp L$, since $R_b=1+O(1/b)$. The reweighted law differs from independent prime draws proportional to $w_b$ **conditioned on distinctness** by a relative $1+O(t^2\log X/X)$ uniformly. Indeed at step $j$ the original denominator $\sum a_b$ loses at most $8(j-1)$ from a total of order $X/\log X$. Multiply these bounds and normalize. The conditional root kernels are unchanged. The event of distinctness itself need not be likely.

Here is a uniform bound valid at every prefix under the conditioned law. With $k$ draws remaining, write $e_i$ for elementary symmetric sums of the remaining weights. The probability of drawing $b$ next is
$$
q_b=\frac{w_b e_{k-1}(\widehat b)}{k e_k}.
$$
The hat excludes $b$. The total weight of any $t$ primes is $O(\log(2t))$ by comparison with reciprocal integers. Expanding $k e_k$ by first selecting $k-1$ elements and then adding one gives
$$
(S-O(\log(2t))) e_{k-1}\le k e_k\le S e_{k-1}.
$$
Thus $q_b\ll 1/(bL)$, and $e_{k-1}(\widehat b)/e_{k-1}=1-O(t/(bL))$ by applying the same inequality to the omitted terms containing $b$ (exactly one for the ratio when $k=1$). Small draws $b\le Y$ therefore have conditional mass $O(\log T/L)$ by the reciprocal prime sum. On $b>Y$ the remaining prime probabilities are proportional to $w_b$ up to relative $O(t/(YL))$. This controls the current step even after many earlier small draws.

## Earlier small primes in the cubic fields

One cannot just discard histories containing small primes. Use the [C14.131 character expansion](../comparison14/README.md#uniform-control-of-the-character-expansion) at each prefix. Its moving coefficients cost at most 16 in absolute sum and each character uses at most two cyclic cubic sums over fixed bases. Write $P$ for the product of the active earlier primes in an inducing field $E$. Exactly these primes ramify outside the fixed set and $D_E\ll P^{32}$.

* For $\log P\le T^{3/2}$ use [Thorner and Zaman, Theorem 1.4](https://arxiv.org/pdf/1803.02823#page=3) on $E$ over its fixed base with subgroup the whole cubic group. The conductor norm is bounded by the discriminant by conductor-discriminant. For $x\ge Y$ the theorem's polynomial lower threshold holds. The sole possible exceptional real character is trivial, so its secondary term cancels when summed against either nontrivial character. The resulting error relative to $\operatorname{Li}(x)$ is $O(\exp(-c\sqrt T))$, since $\log x/\log(2D_E)\gg\sqrt T$.
* For $\log P>T^{3/2}$ group by $U<P\le2U$ with dyadic $U$. Use [Lemke Oliver, Thorner and Zaman, Theorems 3.4 and 3.7](https://arxiv.org/pdf/2012.14422#page=13) over the same bases for group and normal subgroup $C_3$, with multiplicity one, discriminant cap $C(2U)^{32}$ and $\varepsilon=1/64$. The cutoff $(\log D_E)^{15552}$ is below $Y$ eventually since $\log D_E\ll 1+t\log X$ and $T^2\gg L+\log t$ with ratio tending to infinity. Off $O(U^{1/2})$ exceptional fields the character bound is $O(x\exp(-c\sqrt{\log x}))$.
* Each exceptional field specifies its moving ramified primes. With $h\le t$ of them, the chance they all occur somewhere in the sample is at most $(Ct/L)^h/P$ by the conditional probability bound and injection into positions. Summing once over fields and dyadic intervals bounds the probability of **any** exceptional prefix by
$$
\ll (1+Ct)^t \sum_{2U>\exp(T^{3/2})}U^{-1/2}\ll \exp(-c' T^{3/2})
$$
where the sum is dyadic. This treatment includes characters supported only on small primes.

Fixed quotient character estimates use only the starting data. Partial summation on $(Y,X]$ with weight $1/b$ preserves the relative error $O(\exp(-c\sqrt T))$ since the main reciprocal sum is of order $L$. Higher-degree prime ideals contribute $O(Y^{-1/2})$ by summing integer prime powers of exponent at least two. Omitting fixed and previously sampled primes costs $O((1+t)/Y)$ and replacing $R_b$ by one costs relative $O(1/Y)$. Thus outside exceptional prefixes the conditional upward probability differs from the ideal $u_s$ at current nullity $s$ by $O(\log T/L+\exp(-c\sqrt T))$, allowing all small draws at this step as errors.

Switch to the ideal process on the first exceptional prefix. The [contracting coupling](../comparison15/README.md#why-the-endpoint-tolerates-more-steps) applies with this uniform step error. It uses bounded mean $3^s$ after switching and contracts distances in $3^s$ by a factor of three. Including the error of the original reweighting, the distance from the appropriate parity law is
$$
O_{\rm start}\left(3^{-t}+\frac{\log T}{L}+\exp(-c\sqrt T)+\frac{t^2\log X}{X}\right).
$$
No claim about the entire path at these lengths is required.

## Progression modulus and the missing estimate

With fixed $n$ and fixed initial step $D_0$, each history has step $D=D_0\prod b_i\le D_0 X^t$. A sufficient scale for comparing the conjectural main terms is $t\log X=o(\log M)$ as the numerator bound $M$ grows. Then $D=M^{o(1)}$, the number of progression entries is $M/D+O(1)$ and on $M/\log^3 M\le m\le M$ the logarithms of both residual octics are uniformly $(8+o(1))\log M$. The earlier interval contains $o(M/(D\log^2 M))$ entries. Hence the log-weighted main term is uniformly asymptotic to
$$
\frac{\mathfrak S_0 M}{64 D_0\log^2 M}\prod_i R_{b_i}/b_i,
$$
using [the local factor identity](../comparison16/README.md#progression-and-all-local-factors). This compares deterministic main terms only. To pass to counts, a sufficient input is that the initial sampling mean of the absolute errors in actual exact-support prime counts be little-oh of the mean main term. Fixed-progression Bateman–Horn alone supplies no such moving estimate. The sampling law counts histories with their weights. A different convention counting distinct numerators needs separate overlap control.

## Finite simultaneous-prime counts

Run `gp -fq -s 512M research/chapter14/comparison17/check.gp` from the repository root. To repeat the longer window, start `gp -fq -s 512M` there and enter `H17=20000000000; read("research/chapter14/comparison17/check.gp")`.

Use the [exact lift](../comparison8/README.md#a-prescribed-weight-on-the-quotient) with $k=1$, $n=13$, residues 4 at 11 and 5 at 23. Take **each unordered pair** $47\le b<c\le167$ of distinct B primes and every pair of roots once. This counts progressions equally before weighting, independently of sequential sampling probabilities. For each of 196 histories compute the principal obstruction rank on $(11,23,b,c)$ and scan all $78\le m\le M$ in the progression of step $6\cdot11\cdot23bc$. The trials column counts history-input pairs before removing nonprimitive inputs, which cannot give simultaneous primes. For the hits GP proves primality of $p=A_h/11$ and $q=B_h/(23bc)$ after probable-prime screens, checks $p\ne q$ and $p,q>167$, and rejects duplicate numerators by a map. Since $q>167$, the two sampled primes are uniquely recoverable from $B_h/23$ and the roots from $m/13$. Thus the hit counts also count distinct numerators.

| Inclusive $M$ | Prescribed rank | Histories | Trials | Simultaneous primes |
|---:|---:|---:|---:|---:|
| 3,000,000,000 | 2 | 60 | 23,024 | 53 |
| 3,000,000,000 | 4 | 136 | 47,371 | 75 |
| 20,000,000,000 | 2 | 60 | 153,509 | 248 |
| 20,000,000,000 | 4 | 136 | 315,868 | 458 |

The two windows are nested. The rank-four share is $136/196$ before weighting, $0.662114$ after weighting by $R_bR_c/(bc)$, and $75/128$ or $458/706$ among actual hits in the two windows. GP also prints a diagnostic column of first-quotient probable-prime counts. The rank here is that of the prescribed matrix, and rank four certifies rational rank two under [C14.71](../../signed/retention/README.md#parameters-and-the-rank-test). Failure of this certificate alone need not imply higher rational rank. The finite comparisons do not establish the required asymptotic. C14.70 remains open.
