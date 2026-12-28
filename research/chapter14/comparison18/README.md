# Cycle 18 · Task 2 · Progression logarithms and prime hits by rank

Vela · `codex/vela-14-logs18` · base `58227246f24dc0c7c3be98a05bcb381645379144`

**C14.147.** In the unordered experiment of [C14.143](../comparison17/README.md#finite-simultaneous-prime-counts), the progression-specific logarithms change the locally weighted rank-four share by less than **0.00017** in all four windows below. The local factors change it by about **0.011**. The prime-hit shares vary more. Under the growing-length hypotheses of C14.143 the explicit logarithmic weights have the same endpoint limit as the height weights. This is a result about deterministic weights and a finite comparison of prime counts.

## What was counted

Fix $(11,4),(23,5)$, take every unordered pair $47\le b<c\le167$ of eligible B primes, and take every pair of roots once. This gives 196 histories, 60 with prescribed obstruction rank two and 136 with rank four. Use the [exact lift](../comparison8/README.md#a-prescribed-weight-on-the-quotient) at $(k,n)=(1,13),(2,103)$. The first progression uses $6\mid m$ and the second $18\mid m$. Each history imposes its four residues on $m/n$ with $6n\le m\le M$. Define
$$
p=A_h(m,n)/11,\quad q=B_h(m,n)/(23bc),\qquad
f(m)=\frac1{\log p\log q},\qquad w=R_bR_c
$$
with $R_b=(b-1)/(b-2r_b)$ from [C14.139](../comparison16/README.md#progression-and-all-local-factors). Both quotients exceed 167 throughout the replay. All trial weights are included before primality or coprimality screens because the local factors already account for forbidden residues. We sum over the actual discrete progressions, with natural logarithms.

| $n$ | $M$ in billions | Rank 2 trials | Rank 4 trials | Rank 2 hits | Rank 4 hits | Distinct trial numerators | In multiple histories |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 13 | 3 | 23,024 | 47,371 | 53 | 75 | 62,229 | 3,878 |
| 13 | 20 | 153,509 | 315,868 | 248 | 458 | 415,203 | 25,636 |
| 103 | 3 | 7,677 | 15,797 | 21 | 26 | 20,747 | 1,303 |
| 103 | 20 | 51,175 | 105,304 | 71 | 148 | 138,319 | 8,619 |

The first two rows reproduce the archived counts. Windows at a fixed denominator are nested. A trial numerator can occur up to ten times here. We count its incidences separately because each history divides out a different marked product. No hit occurs twice. For a prime $q>167$ the only two eligible primes in the sampled range dividing $B_h/23$ are $b,c$, and $m/n$ fixes the residues. GP checks uniqueness of hit numerators within each denominator and of reduced fractions across both. The ranks describe the four-coordinate minor. Under [C14.71](../../signed/retention/README.md#parameters-and-the-rank-test), rank four certifies rational rank two at these hits. The other cases give no higher-rank conclusion.

## Separating finite-size and local effects

The table gives rank-four mass divided by total mass. Each column labels the weight **per trial**. The unspecified common Bateman–Horn factor cancels within a row. The last column uses the indicator of simultaneous primality.

| $n$ | $M$ in billions | $1$ | $w$ | $f$ | $wf$ | Hits |
|---:|---:|---:|---:|---:|---:|---:|
| 13 | 3 | 0.672931 | 0.662082 | 0.673032 | 0.662196 | 0.585938 |
| 13 | 20 | 0.672952 | 0.662106 | 0.673081 | 0.662247 | 0.648725 |
| 103 | 3 | 0.672957 | 0.662114 | 0.673000 | 0.662159 | 0.553191 |
| 103 | 20 | 0.672959 | 0.662116 | 0.673078 | 0.662245 | 0.675799 |

The share is $136/196\simeq0.693878$ for equal history weights. Replacing it by the leading progression length $1/(bc)$ gives $0.672958$, and using $w/(bc)$ gives $0.662114$. Thus one can compare the leading lengths with the first two trial columns to isolate rounding at the cutoffs. Comparing $w$ with $wf$ isolates logarithms at the same finite numerators. At 20 billion the observed hit shares lie on opposite sides of their respective $wf$ shares. Four nested or related counts do not provide an independence test.

## First correction and uniformity

For fixed starting marks and denominator let $Z_A,Z_B$ be the marked products after adding $t$ B primes, and $D$ the resulting CRT step. Use $p=A_h/Z_A$, $q=B_h/Z_B$, and assign zero logarithmic weight if either integer is below two. Write $H=\log M$, $U=1+t\log X$, $\alpha=\log(27/Z_A)$ and $\beta=\log(243/Z_B)$. For $U=o(H)$,
$$
\sum_{m\ {\rm in\ progression}} f(m)
=\frac{M}{64 D H^2}
\left(1+\frac{2-(\alpha+\beta)/8}{H}
+O_{\rm start}\left(\frac{U^2}{H^2}\right)\right).
$$
Indeed $D=M^{o(1)}$. Below $\sqrt M$ the bounded weights contribute $O(\sqrt M/D+1)$, negligible even at the displayed precision. Above it the two logarithms are $8H+8\log(m/M)+\alpha$ and $8H+8\log(m/M)+\beta$ up to $O_n(m^{-2})$. Each is bounded below by $3H$ eventually. Expanding the reciprocal product after extracting $1/(64H^2)$ costs $O((U^2+\log^2(m/M))/H^2)$. For powers zero, one and two of $-\log(m/M)$ the progression sums normalized by $M/D$ equal $1,1,2$ respectively up to $O((D/M+M^{-1/2})H^2)$ by monotone integral comparison. This proves the uniform formula.

For the fixed two-prime experiment let $\mu$ weight histories proportionally to $w/(bc)$ and let $I$ indicate rank four. The coefficient of $1/H$ in the normalized $wf$ share is
$$
\operatorname{Cov}_\mu(I,\log(bc))/8 \simeq 0.003275596.
$$
The two conditional means of $\log(bc)$ are approximately 8.404259 at rank two and 8.521392 at rank four. The first correction therefore has positive sign. The table uses direct sums, avoiding reliance on the size of the asymptotic remainder at these heights.

## Audit of the growing-length transfer

The [earlier argument](../comparison17/README.md#repeated-and-small-primes) requires $\log t=o(L)$ with $L=\log\log X$, fixed denominator and fixed exclusions. Three uniformity checks are important.

* The harmonic prime law conditioned on distinctness has remaining probabilities $w_b e_{k-1}(\widehat b)/(k e_k)$ in the notation of C14.143. Here $w_b=a_bR_b/b$ is a single-prime weight. The discarded mass of any $t$ primes is $O(\log(2t))=o(L)$. This controls the remaining denominator even when unconditioned distinctness is rare. The original sequential normalization differs by relative $O(t^2\log X/X)$ over a whole history.
* With $T=t+L$ the small-draw mass through $\exp(T^2)$ is $O(\log T/L)$ conditionally at **each** prefix. It need not be small summed over the path. In the [cubic argument](../comparison17/README.md#earlier-small-primes-in-the-cubic-fields), small earlier primes remain in the ramification product $P$. For $\log P\le T^{3/2}$ the log cutoff divided by the log conductor is at least a constant times $\sqrt T$. Above this range the large-field threshold is met since $15552\log(1+t\log X)=o(T^2)$. Summing exceptional support placements once costs at most $\exp(O(t\log(2t))-T^{3/2}/2)$ up to constants. The [endpoint coupling](../comparison15/README.md#why-the-endpoint-tolerates-more-steps) handles the remaining uniform step error without a factor $t$.
* The uniform expansion above perturbs normalized height weights by $O_{\rm start}(U/H)$ in total variation. This transfers the endpoint result to the actual discrete log weights for $t\log X=o(\log M)$. It does not transfer it to prime indicators. One still needs averaged prime-count errors small compared with the total weighted main term. C14.70 remains open.

## Replay

From the repository root run `gp -fq -s 512M research/chapter14/comparison18/check.gp`. The [script](check.gp) reconstructs each progression by solving for its index in the common 11, 23 progression, compares every principal rank to its two-coordinate Schur test, and checks primality using `isprime` after a small-factor and probable-prime screen. It verifies $v_3(p-1)=k+1$ at every hit. Counts and local weights are exact. The logarithmic sums use GP floating-point arithmetic and displayed decimals are rounded. For each window the final vector lists rank-four shares for equal histories, $1/(bc)$, $w/(bc)$, and then the five trial columns above.
