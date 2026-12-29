# C14.183 · Forcing a matching before the last two factors

Vela · cycle 27 task 2 · `codex/vela-14-event27` · base `3bc6334a686215a8505cfefe8f3bcd5664e1ae1f`

**Research result under the C14.71, C14.131, C14.163 and C14.167 inputs.** On a positive proportion of actual fractions in the congruence boxes, one can prescribe a unique matching after elimination on four primes of size $X^{0.16}$ to $X^{0.168}$, while making the remaining two octic quotients free of primes below $X^{0.28}$. This is **before** the twelve-factor cap. The missing estimate for this route is one simultaneous prime pair in those quotients at arbitrarily large heights. No further estimate on matrix entries is needed for such a pair.

## The event

Use the [C14.167 boxes, fixed marks, window and cuts](../comparison23/README.md#which-fractions-to-count) through step 3. Write $P$ for the window product and $U$ for the invertible restriction on its primes and 11, 23. Divide the two octics by their respective marks and window factors to obtain $a_A,a_B$. Put $b_i=(160+2i)/1000$ for $0\le i\le4$. Require simple factors

$$
 X^{b_{i-1}}<q_i\le X^{b_i},\qquad
 q_1q_2\mid a_A,\qquad q_3q_4\mid a_B.
$$

Let $Q=\prod_i q_i$, $c_A=a_A/(q_1q_2)$ and $c_B=a_B/(q_3q_4)$. Require every prime of $c_Ac_B$ to be at least $X^{0.28}$, with no square divisor $p^2$ for $p\le X^{1.881}$. Use primitive pairs only. The four factors are then uniquely specified. The tails satisfy $X^{7.66}<c_i\ll X^{7.68}$ eventually by the product cut and the box. This family has growing minimum splitting weight since $\nu(P)$ tends to infinity.

In the [C14.71 matrix](../../signed/retention/README.md#parameters-and-the-rank-test), let $F$ index $U$ and $I=(q_1,q_2,q_3,q_4)$. Impose

$$
 S=M_{II}-M_{IF}U^{-1}M_{FI},\qquad
 S_{21}\ne0,\quad S_{31}=S_{32}=0,\quad S_{43}\ne0. \tag{1}
$$

These four tests depend only on the chosen primes and roots. In the [point-field description](../../signed/retention/README.md#computing-a-minor), write $w_j$ for the adjusted element in column $j$. Set $w'_j=w_j\prod_{\ell\in F}w_\ell^{-(U^{-1}M_{Fj})_\ell}$ with arbitrary integer exponent lifts. At $q_i$ reduce at the Tate prime selected by the root, of residue size $N_i$. Test $(w'_j)^{(N_i-1)/3}=1$ for a zero, inequality for a nonzero. For distinct indices these are units at the test prime. This works in the independent scalings of the replay. In alternating scalings only the $12,34$ Pfaffian term survives, so the enlarged restriction is invertible. Entries 14 and 24 are free.

If $c_A,c_B$ are prime, the fraction belongs to the full basic family with split $3+3$. Delete the largest prime on each side, both of exponent one. By [section deletion](../rank22/README.md#section-deletion-and-the-final-test), (1) gives Selmer dimension two and hence rational rank two, with zero excess by the signed comparison. For general tails (1) only certifies a principal restriction.

## Mass of the prescribed roots

Take **all** small patterns passing steps 1–3, initially imposing the selected window primes to valuation one. Enforce absence of unselected window primes by the sieve below. Their [C14.163 mass](../comparison22/README.md#pattern-mass-for-the-sieve) is $\asymp_W(\log y)^2$ with weight $\prod_{p\mid P}(1-1/p)^2/p$ per root tuple. For each new band independently give each specified root weight $1/q_i$ on its prescribed side. Each band's total tends to $\log(b_i/b_{i-1})>0$ by the fixed root-field prime sums. The [reciprocal map](../comparison22/README.md#three-weights-and-the-sampling-law) permits B labels throughout. The fraction of this product mass passing (1) tends to

$$
 (2/3)(1/9)(2/3)=4/81.
$$

Here are the uniformity details needed beyond a fixed-history calculation.

* For each new prime count roots with the required tests on earlier corrected lifts $\beta_j=\alpha_j-\alpha_F U^{-1}M_{Fj}$. Work in the joint field of the **uncorrected** lifts at the two marks, the window and the earlier band primes. By [joint translations](../comparison11/README.md#joint-translations), distinct tame coordinates give the full translation product. For fixed history the corrections are linear with the identity on the earlier band coordinates. At a fixed available root, projecting them to the quotient by the Tate line gives independent uniform trits in the group average. The tests are invariant under common sign and transported roots. A nonzero test subtracts a subspace indicator from one. The two-zero test is a single subspace indicator. Thus the [C14.131 Fourier bound](../comparison14/README.md#uniform-control-of-the-character-expansion) costs at most a constant factor even though $U$ moves.
* Charge exceptional cubic inducing fields **before** conditioning on the cuts, rank or earlier successes. Conditional on a central small count, a prescribed set of small primes with product $D_0$ occurs with probability at most $D_0^{-3/4}$ by [C14.167](../comparison23/README.md#exceptional-fields-and-distinct-choices). A prescribed earlier band prime has probability at most $C/q\le q^{-3/4}$ eventually, with disjoint bands and independent choices. Hence for moving ramified product $D$ the same $D^{-3/4}$ bound holds. Use [C14.131 inducing fields](../comparison14/README.md#audit-of-the-inducing-fields) with the fixed marks only in the starting data. Their moving ramification sets are exact, discriminants $\ll D^{32}$. The cited exceptional-field theorem gives $O(T^{1/2})$ exceptions for $T<D\le2T$. Summing above $D>A$ costs $O(A^{-1/4})$ across all four steps. Small successful patterns have a fixed positive share of the original mass, so this remains negligible in the iterated limit.
* At each step $\log D\ll (1+\nu(P))\log X$ even before the product cut. Every band starts above the required power of log discriminant eventually. For nonexceptional fields use the prime ideal estimate of C14.131 and partial summation with $1/q$. Errors are $o(1)$ since each band has bounded reciprocal mass and the relative prime-sum errors tend uniformly to zero there. Fixed fields and the finitely many fields with $D\le A$ use fixed-field estimates. Take $X$ to infinity first and then $A$ to infinity. Multiplying each conditional step by the indicator of the earlier successes and integrating costs at most its unconditional mean error. This proves the displayed product without assuming independence of the final arithmetic factors.

## Counting actual fractions

We apply the [Schindler–Sofos multiset theorem, §4.4.1](https://arxiv.org/pdf/1705.09133#page=28) **once to the aggregate**. For a fixed small pattern and one of its classes modulo $H=MP^2$ in C14.167, write $Y=(X/H)^2\gg_M X^{1.998}$. For each admissible choice of band roots satisfying (1), impose the four lines $m\equiv s_i n\bmod q_i$ with the specified slopes, including origins for now. They have index $Q$. Thus the sieve main parameter is

$$
 Y_*=\sum_{\text{patterns, classes, admissible band roots}}Y/Q
 \asymp_W X^2(\log y)^2.
$$

Indeed the number of small classes per pattern is $\prod_{p\mid P}p(p-1)^2$, giving exactly the small weights above after division by $H^2$, up to $M^{-2}$. No product law on surviving fractions is used.

For every such tuple and box pair, let $a'$ be the radical of $A_hB_h$ with **all** primes of $253PQ$ removed. For each $d\mid PQ$ include the value $a'd$ with weight $\prod_{p\mid d}g(p)\prod_{p\mid PQ/d}(1-g(p))$, where $g(p)=(1+(p-1)2r_p)/p^2$ off $M$, zero on $M$, and $r_p$ counts B roots. These weights lie in $[0,1]$ and sum to one. The copies are squarefree and at most $O(X^{16})$. For a squarefree modulus $l=uv$ with $u=(l,PQ)$, the weighted divisibility indicator is $g(u)[v\mid A_hB_h]$. Its predicted mass per tuple is $g(l)Y/Q$.

**Level check.** Use $l\le Y_*^{5/8}\le X^{1.26}$ eventually. Summing the $4^{\nu(l)}$-weighted absolute errors over $u$ costs at most $\prod_{p\mid PQ}(1+4g(p))=O(1)$ by the reciprocal cut. For each small class, sum over $v$ coprime to $MPQ$ and over the band choices together. Moduli meeting $M$ have zero error. The combined squarefree modulus $b=Qv$ satisfies

$$
 b\le B=X^{1.26+4(0.168)}=X^{1.932}.
$$

For each prime of $b$ either assign it to $v$ and expand its root lines and origin as in [C14.167](../comparison23/README.md#a-fixed-sieve-function-in-all-classes), costing at most $4\cdot33$ in absolute coefficient, or assign it to its one possible band, costing at most eight slopes. Dropping forbidden combinations in this absolute bound is harmless. Thus the total cost for fixed $b$ is at most $140^{\nu(b)}$. CRT with the small class gives one translate of the $H$-multiple of each lattice, with count error $O(1+\sqrt Y/\lambda)$ for shortest unscaled length $\lambda$. Each corresponding short vector $\mathbf v$ has $b\mid A_h(\mathbf v)B_h(\mathbf v)\ne0$. For $\lambda\le\sqrt B$, summing assigned coefficients at that vector costs at most $141^{\nu(|A_h(\mathbf v)B_h(\mathbf v)|)}\ll X^{0.003}$ by the divisor bound. Sum inverse lengths in the disk and use $\sum_{b\le B}140^{\nu(b)}\ll BX^{0.003}$ for the remaining terms. The error per small class is

$$
 \ll X^{0.003}(B+\sqrt{YB})\ll Y X^{-0.02}.
$$

The sum of $Y$ over small classes alone is $\asymp Y_*$ by the aggregate root mass, so (4.11) follows, including the total-weight check at modulus one.

**Sifting.** The [C14.116 product bound](../family10/README.md#check-against-a-general-multiset-theorem) gives dimension two for $\omega(p)=pg(p)$ and primes outside $M$. Take $\tau=5/8,\mu_0=13,u=2,v=7$ in the theorem, now using $u,v$ for the sieve parameters. Then $2\tau\mu_0>16$, $1/\tau<u<v$, and $\tau v=35/8>4.3>\beta_2$ by the [cited sieve limit](../family10/README.md#integral-certificate). Squarefreeness gives (4.16). Take any fixed integer above the finite threshold in Theorem 4.4, discarding its factor-count conclusion. We obtain $\gg Y_*/(\log X)^2\gg_W X^2$ copies with least factor at least $Y_*^{1/7}>X^{0.28}$. Only $d=1$ survives.

**Removing multiplicity.** On survivors every prime of $A_hB_h$ below $X^{0.28}$ is among $253PQ$. Thus $P$ and $Q$ are determined by the pair, the small class is unique and at most $8^4$ band-root tuples can occur even at origins. A common prime outside $Q$ must exceed $X^{0.28}$ or equal the endpoint, since the small classes forbid common factors at $MP$. Such pairs cost $O(X^2/X^{0.28})$ by counting multiples. Common primes in the bands cost $O(X^2/X^{0.16})$ by the same argument. For primitive pairs the [C14.167 slope bound](../comparison23/README.md#multiplicity-and-uniform-lower-bound) excludes all squares with $X^{0.16}\le p\le X^{1.881}$ at cost $O(X^{1.881}+X^{2-0.16})$. This makes the four band factors simple. After removal every slope is unique. This proves the claimed positive mass on reduced fractions.

## The remaining correlation

Call the resulting explicit set (with cutoff $X^{0.28}$) $\mathcal T_X$. For $i=A,B$ let $E_i$ be the event that $c_i$ has a prime factor in $[X^{0.28},X^{3.841}]$. The size bounds make $E_i$ equivalent to compositeness. The exact requirement for the prime-pair route is

$$
 |\mathcal T_X|-|E_A|-|E_B|+|E_A\cap E_B|\ge1
$$

along unbounded $X$, counting events inside $\mathcal T_X$. On the subset after [C14.175 cleaning](../comparison25/README.md#audit-of-the-exceptional-sets), joint primality is equivalent to order four. Indeed each tail would then be a single prime power and the only possible repeat, a middle double, is too small by $X^6\log^2 X<X^{7.66}$. The cleaning costs $o(X^2)$ here as its bounds apply globally to primitive pairs. On the uncleaned set order four could include prime powers and a single witness might be lost by cleaning. See the [fixed-window comparison](../family27/README.md) for a separate finite diagnostic.

The lower bound above does not give this inequality or even membership in the twelve-factor cap. Extending the roughness cutoff to $X^{3.841}$ in the same sieve would give level-to-cutoff log ratio at most $1.26/3.841$, far below the dimension-two sieving limit. The small-prime rank and four-entry conditions have already been imposed before this remaining factor-count problem.

Run `python3 -B research/chapter14/comparison27/check.py` with Python 3.9+ from the repository root. The [checker](check.py) verifies the finite matching count, sample local densities, copy identity and power margins. It does not prove the prime estimates, arithmetic transfer or sieve theorem.
