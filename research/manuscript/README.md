# Simultaneous unboundedness of signed analytic Iwasawa invariants at Mordell–Weil rank two

**Witt Carry Atlas · Chapters 13–14 · Working manuscript at $p=3$**

[Prior work and scope](prior-work.md) · [Models](specialization.md) · [Local rank theorem](../signed/localrank/README.md) · [Selmer audit](../signed/boundsreview/README.md) · [Analytic excess](../signed/lowered/README.md) · [Examples](../signed/excess/README.md)

[13B–C theorem section (PDF)](../../output/pdf/13bc.pdf) · [Chapter 13](chapter-13.md) · [Chapter 14](chapter-14.md) · [Claim map and replay](evidence.md) · [Numerical tables](tables.md)

## Abstract

We give an argument that both signed analytic Iwasawa $\lambda$-invariants at 3 can grow arbitrarily large together on non-CM elliptic curves over $\mathbf Q$ of Mordell–Weil rank exactly two. Each curve has good trace-zero reduction and both $\mu$-invariants vanish. Kim previously obtained simultaneous algebraic growth without a rank constraint. We adapt Zywina's rank-two specialization to prescribe the complete set of split multiplicative primes with minimal discriminant valuation divisible by three. A level-lowering argument identifies the excess over their total splitting weight with two indices of a residual modular symbol. We use He–Yan for nonvanishing. Separately, a single-curve Selmer comparison identifies the algebraic excess with an unramified residual dimension.

The companion results concern exact coefficient extraction, sharp precision and reconstruction from primitive characters. On 94 twists of $y^2=x^3-x$ the leading vectors agree with an arithmetic prediction modulo $3^{10}$. The exact BSD scalar remains open. For two Hesse twists we also determine the cubic 3-primary Tate–Shafarevich groups subject to the period input in §4.

This draft gives the statements, connecting arguments and proof locations. The [claim register](../CONJECTURES.md) tracks their different kinds of evidence. The arithmetic proofs still need external mathematical review.

## Reading order

| Section | Question | Main exhibit |
|---|---|---|
| [13A–B](chapter-13.md#13a-a-coefficient-that-changes) | Which coefficient survives a change of representative? | The correction $5\mapsto2\bmod9$ on $E_{34}$ and a sharpness witness |
| [13C](chapter-13.md#13c-from-trace-to-two-series) | When do the signed rows describe a unique pair? | Trace, exact division and coefficientwise limits |
| [13D–E](chapter-13.md#13d-an-arithmetic-prediction) | How much of a leading vector is determined? | The 94-row comparison and the unresolved unit on $E_{34}$ |
| [14A–B](chapter-14.md#14a-equal-valuations-different-delays) | When do equal valuations mask different cancellations? | The three focus curves and the centered quartic |
| [14C](chapter-14.md#14c-common-zeros-and-rank) | How do rank gains appear in the two signs? | The 74 CM towers and a finite Selmer threshold |
| [14D](chapter-14.md#14d-two-curves-with-the-same-signed-degrees) | What can vary even with both degrees and rank fixed? | The cubic layer of the Hesse pair |
| [14E](chapter-14.md#14e-how-long-can-both-signs-vanish) | Which unboundedness assertion follows? | A finite witness, an infinite family and the nonvanishing argument |
| [14F](chapter-14.md#14f-how-close-is-the-lower-bound) | Can both excesses stay bounded? | Two fixed-layer tests and the gap between generic and specialized rank |

Letters mark manuscript sections. Decimal numbers in the [research roadmap](../ROADMAP.md) track the order of discovery. Identifiers such as C14.49 refer to the [claim register](../CONJECTURES.md).

## 1. Periods, rows and interpolation

[Sections 13B–C](chapter-13.md#13b-extraction-and-sharp-precision) give the proofs. The [independent review](proofs/README.md) distinguishes precision with and without exact augmentation. The [period calculation](normalization/README.md) fixes both factors of two on $E_{34}$, and the [Lean audit](lean/README.md) includes a finite extraction theorem for one sign.

Use the positive real generator of the Néron period lattice, paired real symbols $S=2s$, generator 4, $Y=1+T$ and the [Atlas convention](../cyclotomic/vela/README.md#which-series). Layer $n$ has degree $3^n$, primitive characters have conductor $3^{n+1}$ for $n>0$, and $+$ denotes the odd positive layers. In comparisons label the trace condition by the layers it admits. Atlas $+$ admits odd positive levels. For the sign on the local point condition, check the [trace convention](../signed/unbounded/README.md#proof--local-blocks-and-descent) separately.

There is a small domain issue when using [the Lean theorem](../cyclotomic/interpolationformal/README.md) with [the period proof](../signed/nonvanish/README.md). The latter proves integrality at three on $\mathbf Z[1/3]$. Define the input on $\mathbf Q$ by retaining $S$ on that subgroup and setting it to zero elsewhere. Translation by one, $x\mapsto3x$ and all $x\mapsto(x+i)/3$ preserve membership **and** nonmembership. Consequently the extension is periodic and satisfies the integrated $T_3=0$ identity everywhere. The extension changes no row.

The formal implication takes these two symbol laws, exact roots and the specified continuous maps as inputs. For positive $n$, equality at a primitive $\zeta-1$ is equivalent to divisibility of the difference by $\Phi_{3^n}(1+T)$. The quotient formula with opposite factors $B_n$ determines both integral series uniquely, including their augmentation. For the analytic identification one uses the external signed interpolation formula and the Gauss sum at conductor $3^{n+1}$. Generator inversion or scaling by a 3-adic unit preserves first unit indices. [Sharp coefficient precision](../cyclotomic/sharpformal/README.md) applies to compatible representatives. No analytic construction of a curve's $L$-function is asserted in Lean.

## 2. Nonvanishing and prior work

[Kim (2009)](https://homepages.ecs.vuw.ac.nz/~bdkim/Lambda.pdf#page=6) already counts places above a prime in comparing both signed Selmer groups of congruent curves. His construction uses the same Rubin–Silverberg pencil as our Hesse examples. The proof of A uses another family, [Zywina's rank-two model](https://arxiv.org/pdf/2602.10865#page=20). We give the [two changes of variables](specialization.md). Our question is whether one can force both **analytic** degrees to grow while keeping rational rank exactly two. The [comparison with prior results](prior-work.md) distinguishes the synthesis from the local refinements and estimates. We make no priority claim.

For good reduction at 3 and $a_3=0$, both analytic $\mu$-invariants vanish. This case of [Pollack's Conjecture 6.3](https://math.bu.edu/people/rpollack/Papers/On_the_padic_Lfunction_of_a_modular_form_at_a_ss_prime.pdf#page=26) is already covered by [He–Yan, Corollary 3.12 and Conjecture 3.11(2)](https://arxiv.org/pdf/2612.21606#page=40). Their condition at $p=3$ requires no joint distribution conjecture.

The [alternative argument](../signed/nonvanish/README.md) represents a primitive period modulo three by two cusps whose denominator exponents are $k,k+2j$. The prime lemma allows ten generators, avoiding the need to produce a single prescribed primitive root. Taking $k=2,3$ detects the two signs because the units are exhausted by $\pm4^i$. The [320 Hecke checks and two cusp pairs](../signed/nonvanish/replay.txt) illustrate these steps. They do not establish the prime lemma.

## 3. Fixed rank and a second proof via signed Selmer groups

For $s\in\{+,-\}$ let $\mu^s$ be the minimum 3-adic valuation of the coefficients of the signed analytic series and $\lambda^s$ the first index attaining that minimum when the series is nonzero. The first **unit** index coincides with $\lambda^s$ when $\mu^s=0$ and is infinite if no coefficient is a unit.

**Theorem A.** For every $k\ge1$ there are non-CM curves over $\mathbf Q$ of Mordell–Weil rank exactly two and good reduction at 3 with $a_3=0$ satisfying
$$
 \mu^+=\mu^-=0,\qquad 3^k\le\min(\lambda^+,\lambda^-)\le\max(\lambda^+,\lambda^-)<\infty .
$$

**Proof by specialization and level lowering.** Call a prime eligible if it is split multiplicative with $3\mid v_\ell(\Delta_{\min})$. Put $h_\ell=3^{v_3(\ell^2-1)-1}$ and $H_S=\sum_{\ell\in S}h_\ell$. By Dirichlet choose a prime $\ell$ congruent to 1 modulo 40 and to $1+3^{k+1}$ modulo $3^{k+2}$. Then $10$ is square modulo $\ell$ and $h_\ell=3^k$. The [local rank theorem](../signed/localrank/README.md) gives infinitely many distinct $j$ at rational rank two with good trace-zero reduction at 3, split type $I_3$ at $\ell$, and no other eligible prime. Multiplicative reduction excludes CM.

By [Ribet's level lowering and the residual-symbol calculation](../signed/lowered/README.md), the signed analytic reductions are a unit times the corresponding lower-level series multiplied by $1-(1+T)^{-u_\ell}$, where $\ell=\pm4^{u_\ell}$ in $\mathbf Z_3^\times$. This factor has order $h_\ell$. Section 2 supplies $\mu^s=0$, giving Theorem A. This proof uses neither an elliptic partner nor a signed main conjecture.

**Prescribed weights.** More generally, choose distinct primes by the same two congruences for any finite nonempty list of exponents $k_i\ge0$, allowing repetitions. Prescribe split $I_{3d_i}$ at them for any $d_i\ge1$. The same proof gives infinitely many distinct $j$ with this exact eligible set and $\lambda^\pm\ge\sum_i3^{k_i}$. The rank theorem adapts Zywina's proof. Its [two local descent maps](../signed/localrank/README.md#1-fibres-and-the-two-descent-maps) fix the orientation at the two multiplicative fibres explicitly.

### Two Selmer comparisons

The [independent audit](../signed/boundsreview/README.md) treats the two arguments below separately. Both give additional information about Selmer groups. The [prime-triple audit](../signed/localrank/triples.md) retains a second rank construction with explicit examples.

**Proof via finite layers.** In Zywina's family use the [prime triple lemma](../signed/fixedrank/primes.md) and [two-isogeny descent](../signed/fixedrank/README.md#an-infinite-rank-two-family). The prime $\ell$ is fixed before taking the limit in the prime lemma. The constructed curve has split reduction of type $I_3$ there and $h_\ell=3^{v_3(\ell^2-1)-1}\ge3^k$. The [ordinary Selmer lower bound and finite Fitting inclusion](../signed/fixedrank/README.md#a-lower-bound-without-an-old-curve) give both inequalities from below. Section 2 excludes an infinite first unit index on either sign. This proves A. The quantifier ranges over curves, with no assertion about a single twist family or the exact first unit index for each triple.

**Proof via signed Selmer groups.** Retain the same specialization and the nonvanishing input of §2. We replace the finite-layer Fitting argument by a comparison directly on the two signed groups. Write $S_s$ for signed Selmer with $E[3^\infty]$ coefficients at infinity and $X_s=S_s^\vee$. For a finite set of split multiplicative primes $\ell\ne3$ with minimal discriminant valuation divisible by three we have
$$
 \sum_\ell h_\ell\ \le\ \dim_{\mathbf F_3} S_s[3].
$$
Indeed, take $n$ so large that all selected primes have attained their stable number of places. On $E[3]$ over $L_n$ replace the Kummer condition at 3 by the inverse image of the length-$3^n$ submodule of the infinite local signed image. By [local inflation–restriction and the cyclic block calculation](../signed/unbounded/README.md#proof--local-blocks-and-descent) this has dimension $3^n$, equal to the ordinary local dimension. This uses only the trace-zero local theory at 3. At each selected place impose $U+W$ as in [the local change calculation](../signed/generaltransport/README.md#local-change). The Tate parameter valuation makes the representation unramified and the new condition adds one dimension. Keep all other conditions. Subtract the self-dual ordinary Greenberg–Wiles formula as in [the global comparison](../signed/generaltransport/README.md#global-comparison-and-the-early-obstruction). The dimension of the modified group minus that of the group with orthogonal conditions is now $\sum h_\ell$.

Restriction embeds the modified group into $S_s[3]$. There is no global 3-torsion in the tower. At 3 this follows from the definition of the modified condition and local saturation. At each selected place the obstruction modulo $W$ dies in the next unramified cubic step. Elsewhere Kummer classes already satisfy the condition. See [the coefficient comparison](../signed/sha97/README.md#the-signed-specialization-bound). This proves the inequality for either sign without a congruent curve or an ordinary finite-layer Fitting calculation.

For the prime triples we also have
$$
 \dim_{\mathbf F_3} S_s[3]\le\lambda^s<\infty .
$$
Indeed the [full 3-adic image](../signed/fixedrank/README.md#an-infinite-rank-two-family) supplies a determinant-one elementary unipotent with upper entry 1. Its lift fixes the cyclotomic tower and has free rank-one coinvariants, verifying (im) in [Theorem 9.21](https://arxiv.org/pdf/2409.01350#page=84). Thus [Theorem 10.4](https://arxiv.org/pdf/2409.01350#page=87) gives **integral** signed characteristic divisibility. By section 2 there is no factor 3 in the characteristic generator. The structure theorem gives finite generation over $\mathbf Z_3$ of rank at most $\lambda^s$. [Kim's no-finite-submodule theorem, as stated by Kitajima–Otsuki, Theorem 1.1](https://arxiv.org/pdf/1607.03612#page=2) excludes the finite torsion subgroup, so reduction of $X_s$ modulo three has that same dimension. This gives a second path to A. The upper bound uses analytic nonvanishing and cannot by itself establish it.

### What controls excess?

Write $P=\{\ell\ne3:3\mid c_\ell(E)\}$ using rational Tamagawa numbers, and $\kappa_s=\dim S_s[3]$. The [algebraic calculation](../signed/boundsreview/README.md#the-excess-formula) gives
$$
 \kappa_s-H_P=\dim K_s,\qquad
 K_s=\{x\in S_s[3]\subset H^1(L_\infty,E[3]):x\text{ unramified away from }3\}.
$$
Here $L_\infty$ denotes the cyclotomic tower. This formula includes possible additive contributions. For $3^{n-1}\ge\max_{\ell\in P} h_\ell$ the [ordinary dimension](../signed/boundsreview/README.md#ordinary-dimensions-versus-signed-dimensions) lies between $\min(3^{n-1},b_n+\kappa_s)$ and $b_n+\kappa_s$ for the sign admitting $n$, with $b_n=(3^n-2+(-1)^n)/4$. Thus $d_n-b_n$ eventually equals $\kappa_s$ on that parity when finite.

Both excesses admit tests whose layer depends only on the proposed bound $C$.

| Quantity | Test for a value at most $C$ |
|---|---|
| Algebraic $\kappa_s-H_P$ | Over any $L_m$ with $3^m>C$, impose unramified conditions away from 3 and the invariant signed block at 3. Test dimension at most $C$. |
| Analytic $\lambda^s-H_S$ for any eligible set $S$ | At conductor divided by $\prod_{\ell\in S}\ell$, take one [residual row](../signed/lowered/README.md#a-bounded-test-for-bounded-excess) with $3^n-b_n>C$ of the required parity. Test for a nonzero coefficient in degrees $b_n$ through $b_n+C$. |

For $C=0$ each test separately gives simultaneous equality if either sign attains equality. An algebraic upper bound still needs extra input to give an analytic upper bound. The [independent review](../signed/lowerreview/README.md) checks the Hecke normalization and the two precisions underlying the analytic test. One primitive value at layer $n>0$ gives length $2\cdot3^{n-1}-b_n$. Compatibility across layers gives the longer prefix in the table. At levels 526 and 6838 independent Manin calculations agree after transfer on all 11,088 upper edges up to a common unit.

### Why the prime triples miss excess one

On the original prime triples $P=S=\{\ell\}$. The two sections are independent modulo three by [local tests at 2 and 3](../signed/excessone/README.md) and reduce smoothly at the mark. Thus $\kappa_s\ge h_\ell+2$. By [Fricke parity](../signed/excess/README.md#the-parity-obstruction) we have
$$
 \lambda^s-h_\ell\in\{3,5,7,\ldots\}.
$$
The first remaining target on these triples is $(3,3)$. One can test it at the lowered level using the odd row of length 27 and the even row of length 9. The lower level itself can grow. In the wider Zywina family, conductors 602329208 and 232530200 give excesses $(3,3)$ and $(3,7)$ at exact rank two, using the period input of `4.

On the smooth $F_T$ model with good trace zero and full 3-adic image, write $S_*$ for the complete eligible set. [Division of the sections](../signed/sectiondivision/README.md) gives $\lambda^s-H_{S_*}\ge1$ everywhere and at least two when $v_3(T+16)=6$. Outside finitely many parameters, excess one in either sign requires eligible primes $p>5$ dividing $T$ and $T+25$ respectively. The proof applies Siegel's theorem to the four division covers. It leaves open the case with marks from both fibres and $v_3(T+16)\ge10$.

### A comparison family with computable degrees

The [two Hesse sections](../signed/hessepair/README.md) force rank at least two and give equality on simultaneous prime values of two octics. The CM comparison then gives both degrees $3^{2k}+3^{2+4k}$ for $k=v_3(s)$. The seven [prime certificates](../signed/hessepair/replay.txt) include $k=10$. Infinitely many such prime pairs would follow from Schinzel H. The unconditional bounded-rank sieve here leaves the exact rank unidentified. Neither this conjecture nor the prime pairs enter Theorem A.

The [quadratic parameter changes](../signed/excess/README.md#a-reduction-to-unchanged-rank-on-explicit-surfaces) preserve **generic** rank two while every rational fibre has both degrees equal to the full eligible sum and at least $3^k$. One rational fibre retaining rank two for unboundedly many of these changes would suffice. Establishing bounded excess on an infinite sequence of exact-rank-two rational specializations remains open.

A [tame obstruction matrix](../signed/retention/README.md) certifies ten such fibres covering $1\le k\le12$. On each the rational 3-Selmer dimension is two, hence rational 3-primary Sha vanishes. For example $k=12$ gives both degrees $1{,}594{,}328$ with four eligible primes. For every $k$, forcing a nonsingular four-prime minor before sieving gives infinitely many specializations of weight at least $3^k$ with rank in $[2,24]$ on the original line and $[2,41]$ on each marked surface. Thus some fixed rank in $[2,24]$ supports unbounded weight with zero excess. One route to rank two would control the remaining obstruction entries.

## 4. Cubic specialization

**Theorem B, with the period input below.** For the Hesse curves $H_{3,23,d}$ over $L_1=\mathbf Q(\zeta_9)^+$ the full 3-primary Sha is zero for $d=91$ and $(\mathbf Z/3)^2$ for $d=97$.

The [stable rank and residual calculation](../signed/rank97/README.md) supplies finiteness and lower orders 1 and 9. In the [norm-kernel argument](../signed/sha97/README.md) the available lengths 6 and 8 must accommodate two point directions and four local directions before Sha. This leaves 0 and 2, respectively. In this calculation the residual comparison already excludes algebraic $\mu>0$, so divisibility after inverting 3 suffices. The exact lattice rounding invokes [Chi–Liu–Nie, Theorem 1.1, v2](https://arxiv.org/pdf/2610.25672v2#page=2), a preprint input also used for the two numerical Zywina examples in `3. Theorem A is independent of this rounding step. A 3-adic unit normalization alone would leave the complex rounding unjustified. No explicit Cassels–Tate matrix or higher-layer exponent is inferred from the two residual dimensions.

## 5. Proof and review inventory

| Statement | Claim IDs | Remaining audit before submission |
|---|---|---|
| Reconstruction, precision and primitive evaluation | C13.81, C13.87–88, C13.90–95 | The [five-module audit](lean/README.md) and [arithmetic comparison](normalization/README.md) cover different inputs. A curve-specific Lean instantiation remains open. |
| Theorem A | C14.51–52, C14.55–57, C14.60–65 | [Internal audit](../signed/boundsreview/README.md) completed. Check the local specialization and the lower eigenline externally. |
| Sharpness | C14.66–79 | Review the division covers, obstruction matrix, sieve and period lattice. Infinite rank-two retention remains open. |
| Hesse sections | C14.58 | Review the absolute-symbol transfer assumptions separately from the seven GP examples. |
| Theorem B | C14.45–46, C14.49–50, C14.59 | Check the six localizations, support of the dual obstruction and period lattice independently. |
| [94 arithmetic comparisons](../cyclotomic/atlasextension/README.md) | C13.85–86, C13.89 | Retain the finite precisions. The leading scalar and an unconditional BSD identity remain separate issues. |

### Reproduction

Run `sh research/manuscript/check.sh "$(command -v gp)" --full` from the repository root with [these dependencies](../../CHECKS.md#signed-nonvanishing-cubic-sha-and-primitive-interpolation). This regenerates the two Zywina Fourier calculations and the cubic specialization data and checks 115 Lean axiom reports and all 347 declarations of the five manuscript modules. It uses the existing stable-rank interval data. To regenerate those earlier inputs as well use [the prior full cycle](../../CHECKS.md#sections-14915-rank-three-twists-and-signed-reconstruction). See [the handoff](../HANDOFF.md) for bases and branch heads.
