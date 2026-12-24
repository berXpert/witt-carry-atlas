# Simultaneous unboundedness of signed analytic Iwasawa invariants at Mordell–Weil rank two

**Witt Carry Atlas · Chapters 13–14 · Working manuscript at $p=3$**

[Prior work and scope](prior-work.md) · [Known families and specialization](specialization.md)

[13B–C theorem section (PDF)](../../output/pdf/13bc.pdf) · [Chapter 13](chapter-13.md) · [Chapter 14](chapter-14.md) · [Claim map and replay](evidence.md) · [Numerical tables](tables.md)

## Abstract

We give an argument that both signed analytic Iwasawa $\lambda$-invariants at 3 can grow arbitrarily large together on non-CM elliptic curves over $\mathbf Q$ of Mordell–Weil rank exactly two. Each curve has good trace-zero reduction and both $\mu$-invariants vanish. Kim previously obtained simultaneous algebraic growth without a rank constraint. We specialize Zywina's rank-two family with a split multiplicative prime that has many places above it in the cyclotomic tower. Two Selmer comparisons on a single curve relate that count to both analytic degrees. We use He–Yan for nonvanishing.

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

Letters mark manuscript sections. Decimal numbers in the [research roadmap](../ROADMAP.md) track the order of discovery. Identifiers such as C14.49 refer to the [claim register](../CONJECTURES.md).

## 1. Periods, rows and interpolation

[Sections 13B–C](chapter-13.md#13b-extraction-and-sharp-precision) give the proofs. The [independent review](proofs/README.md) distinguishes precision with and without exact augmentation. The [period calculation](normalization/README.md) fixes both factors of two on $E_{34}$, and the [Lean audit](lean/README.md) includes a finite extraction theorem for one sign.

Use the positive real generator of the Néron period lattice, paired real symbols $S=2s$, generator 4, $Y=1+T$ and the [Atlas convention](../cyclotomic/vela/README.md#which-series). Layer $n$ has degree $3^n$, primitive characters have conductor $3^{n+1}$ for $n>0$, and $+$ denotes the odd positive layers. In comparisons label the trace condition by the layers it admits. Atlas $+$ admits odd positive levels. For the sign on the local point condition, check the [trace convention](../signed/unbounded/README.md#proof--local-blocks-and-descent) separately.

There is a small domain issue when using [the Lean theorem](../cyclotomic/interpolationformal/README.md) with [the period proof](../signed/nonvanish/README.md). The latter proves integrality at three on $\mathbf Z[1/3]$. Define the input on $\mathbf Q$ by retaining $S$ on that subgroup and setting it to zero elsewhere. Translation by one, $x\mapsto3x$ and all $x\mapsto(x+i)/3$ preserve membership **and** nonmembership. Consequently the extension is periodic and satisfies the integrated $T_3=0$ identity everywhere. The extension changes no row.

The formal implication takes these two symbol laws, exact roots and the specified continuous maps as inputs. For positive $n$, equality at a primitive $\zeta-1$ is equivalent to divisibility of the difference by $\Phi_{3^n}(1+T)$. The quotient formula with opposite factors $B_n$ determines both integral series uniquely, including their augmentation. For the analytic identification one uses the external signed interpolation formula and the Gauss sum at conductor $3^{n+1}$. Generator inversion or scaling by a 3-adic unit preserves first unit indices. [Sharp coefficient precision](../cyclotomic/sharpformal/README.md) applies to compatible representatives. No analytic construction of a curve's $L$-function is asserted in Lean.

## 2. Nonvanishing and prior work

[Kim (2009)](https://homepages.ecs.vuw.ac.nz/~bdkim/Lambda.pdf#page=6) already counts places above a prime in comparing both signed Selmer groups of congruent curves. His construction uses the same Rubin–Silverberg pencil as our Hesse examples. The proof of A uses a different family, [Zywina's rank-two model](https://arxiv.org/pdf/2602.10865#page=20). We give the [two changes of variables](specialization.md). Our question is whether one can force both **analytic** degrees to grow while keeping rational rank exactly two. The [comparison with prior results](prior-work.md) identifies the hypotheses that still need checking for a direct deduction from the literature. We make no priority claim.

For good reduction at 3 and $a_3=0$, both analytic $\mu$-invariants vanish. This case of [Pollack's Conjecture 6.3](https://math.bu.edu/people/rpollack/Papers/On_the_padic_Lfunction_of_a_modular_form_at_a_ss_prime.pdf#page=26) is already covered by [He–Yan, Corollary 3.12 and Conjecture 3.11(2)](https://arxiv.org/pdf/2612.21606#page=40). Their condition at $p=3$ requires no joint distribution conjecture.

The [alternative argument](../signed/nonvanish/README.md) represents a primitive period modulo three by two cusps whose denominator exponents are $k,k+2j$. The prime lemma allows ten generators, avoiding the need to produce a single prescribed primitive root. Taking $k=2,3$ detects the two signs because the units are exhausted by $\pm4^i$. The [320 Hecke checks and two cusp pairs](../signed/nonvanish/replay.txt) illustrate these steps. They do not establish the prime lemma.

## 3. Fixed rank and a second proof via signed Selmer groups

For $s\in\{+,-\}$ let $\mu^s$ be the minimum 3-adic valuation of the coefficients of the signed analytic series and $\lambda^s$ the first index attaining that minimum when the series is nonzero. The first **unit** index coincides with $\lambda^s$ when $\mu^s=0$ and is infinite if no coefficient is a unit.

**Theorem A.** For every $k\ge1$ there are non-CM curves over $\mathbf Q$ of Mordell–Weil rank exactly two and good reduction at 3 with $a_3=0$ satisfying
$$
 \mu^+=\mu^-=0,\qquad 3^k\le\min(\lambda^+,\lambda^-)\le\max(\lambda^+,\lambda^-)<\infty .
$$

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

### A comparison family with computable degrees

The [two Hesse sections](../signed/hessepair/README.md) force rank at least two and give equality on simultaneous prime values of two octics. The CM comparison then gives both degrees $3^{2k}+3^{2+4k}$ for $k=v_3(s)$. The seven [prime certificates](../signed/hessepair/replay.txt) include $k=10$. Infinitely many such prime pairs would follow from Schinzel H. The unconditional bounded-rank sieve here leaves the exact rank unidentified. Neither this conjecture nor the prime pairs enter Theorem A.

## 4. Cubic specialization

**Theorem B, with the period input below.** For the Hesse curves $H_{3,23,d}$ over $L_1=\mathbf Q(\zeta_9)^+$ the full 3-primary Sha is zero for $d=91$ and $(\mathbf Z/3)^2$ for $d=97$.

The [stable rank and residual calculation](../signed/rank97/README.md) supplies finiteness and lower orders 1 and 9. In the [norm-kernel argument](../signed/sha97/README.md) the available lengths 6 and 8 must accommodate two point directions and four local directions before Sha. This leaves 0 and 2, respectively. In this calculation the residual comparison already excludes algebraic $\mu>0$, so divisibility after inverting 3 suffices. The exact lattice rounding invokes [Chi–Liu–Nie, Theorem 1.1, v2](https://arxiv.org/pdf/2610.25672v2#page=2), a preprint input confined here to B. A 3-adic unit normalization alone would leave the complex rounding unjustified. No explicit Cassels–Tate matrix or higher-layer exponent is inferred from the two residual dimensions.

## 5. Proof and review inventory

| Statement | Claim IDs | Remaining audit before submission |
|---|---|---|
| Reconstruction, precision and primitive evaluation | C13.81, C13.87–88, C13.90–95 | The [five-module audit](lean/README.md) and [arithmetic comparison](normalization/README.md) cover different inputs. A curve-specific Lean instantiation remains open. |
| Theorem A | C14.51–52, C14.55–57 | Audit the [two single-curve bounds](prior-work.md) and the prime correlations and descent. Test the [local refinement of specialization](specialization.md) separately. |
| Hesse sections | C14.58 | Review the absolute-symbol transfer assumptions separately from the seven GP examples. |
| Theorem B | C14.45–46, C14.49–50, C14.59 | Check the six localizations, support of the dual obstruction and period lattice independently. |
| [94 arithmetic comparisons](../cyclotomic/atlasextension/README.md) | C13.85–86, C13.89 | Retain the finite precisions. The leading scalar and an unconditional BSD identity remain separate issues. |

### Reproduction

Run `sh research/manuscript/check.sh "$(command -v gp)" --full` from the repository root with [these dependencies](../../CHECKS.md#signed-nonvanishing-cubic-sha-and-primitive-interpolation). This regenerates the cubic specialization data and checks 115 Lean axiom reports and all 347 declarations of the five manuscript modules. It uses the existing stable-rank interval data. To regenerate those earlier inputs as well use [the prior full cycle](../../CHECKS.md#sections-14915-rank-three-twists-and-signed-reconstruction). See [the handoff](../HANDOFF.md) for bases and branch heads.
