# Theorem A in the literature

[Manuscript](README.md) · [Family calculations](specialization.md) · [Chapter 14](chapter-14.md) · [Research priorities](../ROADMAP.md)

## What needs to hold on the same curve?

Fix the cyclotomic extension of $\mathbf Q$ at 3. Given $k\ge1$, we seek a non-CM elliptic curve with good reduction, $a_3=0$, **Mordell–Weil rank exactly two over $\mathbf Q$**, and
$$
\mu^+=\mu^-=0,\qquad 3^k\le\lambda^s<\infty\quad(s=+,-)
$$
for the two **analytic** series. The curve may depend on $k$. The rank condition does not prescribe analytic rank or rank over the tower. The two degrees need not be equal.

We found no statement in the works compared below that combines all these conditions. That observation leaves open how much of the conclusion follows by combining existing proofs. We give the dependencies explicitly and reserve judgment on priority.

## The three closest inputs

**Kim and the size of a local contribution.** In [B. D. Kim, *The Iwasawa invariants of the plus/minus Selmer groups* (2009), author copy, Corollary 2.15, Lemma 2.16(3) and final construction](https://homepages.ecs.vuw.ac.nz/~bdkim/Lambda.pdf#page=6), a comparison of congruent curves passes through Selmer groups with local conditions removed. When the old curve has good reduction with trivial residual Frobenius and the new one has bad reduction, the local difference in the indicated case is at least the number of places above the prime. Kim uses the Rubin–Silverberg family at 3 to make both **algebraic** signed invariants large together, with no rank-two constraint.

This already accounts for both the splitting weight and the pencil used in [C14.40](../signed/degree30/README.md). Indeed $h_\ell=3^{v_3(\ell^2-1)-1}$ is the index of the Frobenius subgroup in the cyclotomic $\mathbf Z_3$-extension. After removing the sign of $\ell$, the 3-adic logarithm identifies this index with the index of $\log(\ell^2)$ in $3\mathbf Z_3$. One prime with many places above it can contribute as much as many primes with one place apiece. The [Hesse sections](../signed/hessepair/README.md) address rank and exact degrees within this established pencil.

**Zywina and rank two.** The [rank-two construction](https://arxiv.org/pdf/2502.01957) and [general specialization method, Theorem 4.1 and §6.3](https://arxiv.org/pdf/2602.10865#page=20) give the underlying family used in [C14.52](../signed/fixedrank/README.md). The [change of variables](specialization.md) identifies the models over $\mathbf Q$. The extra requirement here is to retain exact rank while imposing a split $I_3$ fibre at a prime with arbitrarily large $h_\ell$, good trace-zero reduction at 3 and sufficient Galois image for analytic comparison. The explicit prime triples supply these together. How much of that construction can be omitted by adapting the proof of Theorem 4.1 remains under review.

**He–Yan and finiteness.** [He–Yan, *Cusp Distribution and ℓ-Divisibility of Cyclotomic L-Values*, Corollary 3.12 with Conjecture 3.11(2)](https://arxiv.org/pdf/2612.21606#page=40) supply simultaneous analytic $\mu=0$ in the good supersingular trace-zero case at 3. The joint distribution conjecture is unnecessary here. The real Néron period conventions differ at most by a factor of two, a unit at 3. Inverting the cyclotomic generator also preserves the first unit degree, since the substitution has unit linear term. Interchanging signs leaves the simultaneous assertion unchanged. We use this preprint for finiteness. The [Atlas cusp argument](../signed/nonvanish/README.md) is an alternative proof to review separately.

## Where a separate argument enters

The marked primes $S$ are split multiplicative with $3\mid v_\ell(\Delta_{\min})$. Write $H_S=\sum_{\ell\in S}h_\ell$. The Tate parameter gives unramified residual action there. This alone does not supply a congruent old curve with trivial Frobenius. For example, when $\ell\equiv-1\bmod3$ the residual determinant already precludes trivial Frobenius. There are two proposed ways to pass from $H_S$ to the analytic degrees of **one curve**.

| Route | Lower bound to check | Input for the analytic conclusion |
|---|---|---|
| [C14.51](../signed/fixedrank/README.md#a-lower-bound-without-an-old-curve) | For $n\ge1$ and $3^{n-1}\ge\max_{\ell\in S}h_\ell$, the ordinary finite-layer 3-Selmer dimension is at least $\min(3^{n-1},b_n+H_S)$, where $b_n=(3^n-2+(-1)^n)/4$. | Under surjectivity of the 3-adic representation, the weak Fitting inclusion at large layers of both parities gives a lower bound on the first unit index, possibly infinite. |
| [C14.57](README.md#3-fixed-rank-and-a-second-proof-via-signed-selmer-groups) | For each sign, changing the local conditions and restricting to infinity should give $H_S\le\dim_{\mathbf F_3}S_s[3]$. | For the prime triples, integral signed characteristic divisibility, analytic $\mu=0$ and exclusion of finite submodules give $\dim S_s[3]\le\lambda^s$. |

Both routes use local and global Selmer arguments. Agreement does not constitute independent verification of their common inputs. The second route needs the **integral** divisibility to exclude a hidden power of three. Neither route provides a uniform upper bound on $\lambda^s-H_S$. A direct derivation of either row from existing results would change the attribution and could shorten the paper.

## Further comparisons

[Greenberg–Vatsal](https://arxiv.org/pdf/math/9906215) compare Iwasawa invariants in the ordinary setting. [Matsuno (2007)](https://doi.org/10.1007/s00229-006-0068-9) constructs curves with arbitrarily large Iwasawa invariants for several small primes including 3. For the fixed-rank question one must track the supersingular signs and the rank constraint throughout the comparison.

| Reference | Scope relevant to the comparison |
|---|---|
| [Kundu–Ray, Lemma 6.3](https://arxiv.org/pdf/2106.12095#page=18) | An ordinary Selmer generator bound uses Tamagawa primes and an anomalous term under rational torsion and finiteness hypotheses. Compare the local change before transferring any bound to signed groups. |
| [Corpuz–Lei, Theorems A–C](https://arxiv.org/pdf/2508.09733#page=3) | Congruences compare signed analytic and algebraic invariants for nonordinary modular forms. A deduction by this route must exhibit the partner and verify the level, residual and nonvanishing hypotheses. |
| [Ray, Theorem 1.1](https://hexagonmath.org/pdf/2610.00209v1#page=3) | Level raising controls signed changes together for congruent modular forms at $p\ge5$. The rank of a rational elliptic curve at 3 is a further constraint. |
| [Adachi](https://arxiv.org/pdf/2607.05305) | A quadratic-twist comparison for signed analytic invariants at 2 has different local and $\mu$ hypotheses. |
| [Wu–Zhu](https://arxiv.org/pdf/2611.29541) | Rank-two twists of the Fermat cubic with prescribed rational 3-primary Sha address fixed rank and another arithmetic invariant. |

These comparisons concern Theorem A. The [cubic Sha calculation](../signed/sha97/README.md), [coefficient theorems](chapter-13.md) and the open exact BSD scalar have separate dependencies.
