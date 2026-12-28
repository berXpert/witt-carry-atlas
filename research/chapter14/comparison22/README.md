# Cycle 22 · Task 2 · Reciprocal prime weights and the two-sided census

Vela · `codex/vela-14-law22` · base `b26ef9ed8012ea1964fbdef601babbfbf11aa1c9`

**C14.163.** The small-prime pattern claim in §2.1 of the supplied *C14.70 | Counting rational inputs with a large invertible block* holds under the [C14.71 arithmetic inputs](../../signed/retention/README.md#parameters-and-the-rank-test) and [C14.131 cubic reduction](../comparison14/README.md). The limiting invertible mass is
$$
\frac12\prod_{i\ge1}(1-3^{1-2i})=0.3195022883\ldots
$$
before the product cutoff. The same argument works **directly with the residue-class mass** in §2.3. The passage to actual fractions uses the [separate uniform sieve lower bound](../family22/README.md). The finite §3 census agrees with the proposal.

## Three weights and the sampling law

Set $W=100000$, $y=X^{1/1000000}$ and $L=\log\log y$. For each $W<p\le y$ there are $r_p$ roots of either octic and $h_p=2r_p\le16$ disjoint combined roots. Put weight 1 on no choice and $a_p$ on each specified root, independently at different primes. The following three choices all work for the asymptotic argument.

| Convention | $a_p$ |
|---|---|
| Fixed-denominator odds in the proposal | $(p-1)/(p(p-h_p))$ |
| Primitive binary odds of one simple mark against no root | $(p-1)/(p(p+1-h_p))$ |
| Selected residue-class mass | $(1-1/p)^2/p$ |

For the second row there are $p(p-1)^2$ cells modulo $p^2$ for one specified simple mark of valuation one. Choose $n$ a unit, then all but one of the $p$ lifts of $m$ work. The $p+1-h_p$ remaining projective directions give $p^2(p-1)(p+1-h_p)$ primitive no-root cells. The third row divides the selected cell count by $p^4$. It does not divide by the no-root probability, since the sieve is to handle all unselected primes separately.

The [reciprocal identity](../rank19/README.md#nine-simultaneous-conditions) sends an A root $x$ to the B root $u=1/(3x)$. The value $(1-3x^2)^2/(12x^2)$ is unchanged, so the Tate line, the allowed tame coordinate and its unique corrected lift are unchanged up to scaling. This preserves all principal ranks even when different coordinates change sides. Each B root now has exactly two equally weighted preimages. The side choices conditionally give independent fair bits.

Fix the size $t$ and order the selected primes by a uniform random permutation. The prime tuple has probability proportional to $\prod w_p$ on distinct tuples with $w_p=r_pa_p$. The factor $2^t$ cancels. At the selected primes the B labels are uniform independently. **The reciprocal factor is essential.** The ordinary equal-cutoff distribution alone does not supply this law. For the first weight it is exactly the conditioned product law in [C14.143](../comparison17/README.md#repeated-and-small-primes). That result starts by comparing with the sequential experiment reweighted by $\prod a_p$. The difference is relative $1+O(t^2\log y/y)$ because the original uniform-pair denominators lose at most eight roots per preceding draw. Here one can start with the conditioned product law directly, avoiding any approximation through independent draws with possible repetitions.

## Uniform endpoint check in the required window

The following audit specializes the argument to $|t-2L|\le L^{2/3}$ and gives a separate treatment of exceptional fields. It uses only $a_p=p^{-1}(1+O(p^{-1}))$ for the three displayed choices, with the indicated fixed cutoff.

**Conditioning.** Fixed-field Chebotarev and [the transitive action](../comparison9/README.md#from-roots-to-torsion-labels) give $\sum w_p=L+O_W(1)$ and $\sum w_p\log p=(1+o(1))\log y$ by partial summation. A fixed omission up to $W$ alters the constants. At any prefix with $k$ positions left, let $e_i$ be elementary symmetric sums on the remaining primes. Then
$$
q_p=\Pr(\text{next prime}=p\mid\text{prefix})=
\frac{w_pe_{k-1}(\widehat p)}{k e_k}.
$$
The mass of any $t$ removed primes is $O(\log(2t))$ by comparison with reciprocal integers. Expanding $ke_k$ by adjoining a new prime to a $(k-1)$-subset bounds $ke_k/e_{k-1}$ between $L-O_W(\log(2t))$ and $L+O_W(1)$. Thus $q_p\ll1/(pL)$. The ratio $e_{k-1}(\widehat p)/e_{k-1}$ differs from one by $O(t/(pL))$ by the same bound on inclusion for $k-1$ draws. This holds for every earlier root history, since the future weights do not use the rank.

**Exceptional supports.** Use the [induced cyclic cubic characters](../comparison14/README.md#audit-of-the-inducing-fields). Each moving field $E$ over one of finitely many fixed bases has absolute discriminant at most $C P_E^{32}$, where $P_E$ is the product of exactly its moving ramified primes. Each must occur in the sample if the character is encountered. For $h$ such primes, assign them injectively to positions, condition successively and sum over at most $t^h$ assignments. For large $y$ this gives
$$
\Pr(\text{all active primes occur})\le\prod_{p\mid P_E}\frac{17}{p}
\le P_E^{-3/4}.
$$
Indeed $t q_p\le17/p$ eventually since $t/L\to2$, $r_p\le8$ and $pa_p\le1+15/(W-16)$. The last inequality uses $17^4<W$. No claim that the probability of repeated independent draws tends to zero is needed.

Group by $U<P_E\le2U$ dyadically. Apply [Lemke Oliver, Thorner and Zaman, Theorems 3.4 and 3.7](https://arxiv.org/pdf/2012.14422#page=13) with group and normal subgroup both cyclic of order three, intersection multiplicity one, discriminant cap $C(2U)^{32}$ and $\varepsilon=1/64$. There are $O(U^{1/2})$ exceptional fields per interval. For any fixed large $A$, the probability of encountering any such exception with $P_E>A$ is $O(A^{-1/4})$ by summing the dyadic series once over the whole sample. This estimate does not charge each time or each character separately. For $P_E\le A$ the fields are a finite list by bounded degree and discriminant, so ordinary fixed-field Chebotarev applies including to exceptional fields. Take $y\to\infty$ first and $A\to\infty$ last. This argument avoids needing a uniform small-conductor estimate.

**Transition.** Put $Y=\exp(L^2)$. The current draw has prime at most $Y$ with probability $O_W(\log L/L)$ uniformly at each prefix. Previous small draws remain in the field analysis. For $p>Y$ the conditional mass is proportional to $r_p/p$ up to relative $O(1/Y)$ on unused primes. Since $\log D_E\ll1+t\log y$, we have $(\log D_E)^{15552}<Y$ eventually. Thus for all nonexceptional large fields the prime ideal sum estimate applies throughout $[Y,y]$. For $P_E\le A$ the fixed-field errors are uniform for fixed $A$. Partial summation with $1/p$ gives errors $o_A(L)$ relative to a total root mass $L+o(L)$. Higher residue degrees cost $O(Y^{-1/2})$ and earlier excluded primes cost $O(t/Y)$ per sum. The [uniform character bound](../comparison14/README.md#uniform-control-of-the-character-expansion) costs at most 16 in moving coefficients and at most two inducing sums per character. The number of characters growing with the history therefore causes no extra error. The resulting conditional probability of increasing nullity from $s$ to $s+1$ is $3^{-s}+o_A(1)$ off exceptional prefixes. This uses the **number of failing roots** in the numerator and root count in the denominator.

Switch to ideal transitions upon first encountering a large exceptional field. By the [C14.135 contraction](../comparison15/README.md#why-the-endpoint-tolerates-more-steps) in distance $|3^s-3^{s'}|$, the modified endpoint differs from the parity law by $O(3^{-t})+o_A(1)$. The original endpoint incurs a further $O(A^{-1/4})$. This proves the uniform endpoint assertion in the stated central window for all three weights. A sum of the per-step errors over $t$ steps would not suffice.

## Pattern mass for the sieve

Normalize by $Z=\prod_{W<p\le y}(1+h_p a_p)$. The fixed-field sums and summable quadratic errors give $Z\asymp_W(\log y)^2$. Write $\theta_p=h_pa_p/(1+h_pa_p)$. The independent inclusion count has mean $2L+O_W(1)$ and variance at most its mean. Chebyshev discards $o(1)$ outside the window. The parity bias is $\prod(1-2\theta_p)=o(1)$ since $\sum\theta_p\to\infty$ and $\theta_p<1/2$. The initial pair is invertible. Thus only even lengths can give full rank, with conditional limit $\prod_{i\ge1}(1-3^{1-2i})$ by [C14.135](../comparison15/README.md#the-parity-limit-and-a-quantitative-coupling). This gives the claimed mass.

For the product $P$ of selected primes, $\mathbf E\log P=(2+o(1))\log y$ by partial summation. As $X^{1/2000}=y^{500}$, Markov costs at most $0.004+o(1)$, improving the proposed $0.064$. The reciprocal-sum cut costs at most $32/(W/20)=0.0064$ by $\theta_p\le32/p$. With the first weight the proposal's factor comparison on this cut is valid. With the **third weight** one can omit the reciprocal-sum cut for this comparison since the summed cell mass is already exactly $\prod_{p\mid P}a_p$. Even retaining both cuts leaves more than $0.30 Z$ in the central window with an invertible restriction for sufficiently large $X$. This is weighted pattern mass before applying any sieve.

## Independent finite replay

The supplied §3 test permits all compatible denominators, unlike the single class in §2. In $13X<m\le14X$, $X<n\le2X$, require $\gcd(m,n)=1$, $6\mid m$, the two residues 4 and 5 at 11 and 23, and valuation one there. Require exactly two distinct divisors in 47–167 of the octic product, each of valuation one. Other primes are unrestricted.

| $X$ | Eligible | Two marks | Full | BB full/total | Mixed full/total | AA full/total |
|---:|---:|---:|---:|---:|---:|---:|
| 10000 | 15318 | 1419 | 951 | 220/333 | 490/730 | 241/356 |
| 30000 | 137752 | 12732 | 8471 | 2088/3185 | 4266/6393 | 2117/3154 |
| 60000 | 550692 | 50642 | 33495 | 8390/12635 | 16691/25288 | 8414/12719 |

Over all 196 two-prime histories the full-rank shares from exact rational weights are 0.662577718 for primitive binary odds and 0.662113605 for fixed-denominator odds, matching the proposal using the [C14.151 labels](../comparison19/roots.csv). Using just selected-cell mass gives 0.673429435. That last quantity omits the no-root normalization and is not the two-mark census prediction.

The [GP replay](labels.gp) computes all 196 ranks for **each of four side assignments**, using the retained descent code. The [Python census](check.py) checks both archive denominator panels against these labels, enumerates both root sets, the reciprocal abscissas, excluded lifts and local cell counts, then scans the boxes by the progression for $m/6$ modulo 253. It needs no companion archive. From the repository root run

```sh
dir=research/chapter14/comparison22
gp -fq -s 512M "$dir/labels.gp" | sed -n 's/^LABEL,//p' | diff - "$dir/labels.csv"
python3 -B "$dir/check.py"
```

These counts check a four-coordinate restriction. They impose no bound on the remaining support or exact rational rank. C14.70 remains open.
