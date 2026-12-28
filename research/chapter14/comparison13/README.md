# Cycle 13 · Task 2 · Two primes with simultaneous bounds

Vela · `codex/vela-14-primes13` · base `3e2ae8daccc42037eb7194a9ca3a145a31d41815`

**C14.127.** In the setting of [C14.123](../comparison12/README.md), take two successive distinct B primes with bounds $X,Y$, excluding the fixed primes and 2, 3. Use any one of its three sampling rules, with no increasing-order constraint. The nullity law tends to $e_dP^2$ **including at $X=Y$**, unconditionally in the analytic estimates below. It suffices that $X\to\infty$ and $Y\ge(\log X)^{16000}$ eventually. Both intervals may instead be the respective upper halves. This is a research argument using the arithmetic inputs of [C14.119](../comparison11/README.md) and an almost-all-fields theorem.

More precisely, for each first history $(b,r)$ let $s$ be the new nullity and $p_{b,r}(Y)$ the conditional probability that it rises to $s+1$ next. It suffices that the first-sample mean of $|p_{b,r}(Y)-u_s|$ tend to zero, since the first step uses a fixed field. We obtain a bound
$$
O\left(\frac{\log X}{\sqrt X}+\exp(-c\sqrt{\log Y})\right)
$$
for this mean, with constants depending on the starting data. The same argument permits arbitrary tie breaking using only the history and current prime. All three rules assign mass $O(\log X/X)$ to each first prime by fixed-field Chebotarev.

## The varying field

Let $K=\mathbf Q(E[3])$, $V=E[3]$ and $G=\operatorname{Gal}(K/\mathbf Q)$ of order 16. Use **all** $m$ retained adjusted classes of the initial block and one new adjusted class at $(b,r)$, removing the same fixed invertible block throughout. By [the inertia argument](../comparison11/README.md#joint-translations) their field $M$ has group
$$
\Gamma=A\rtimes G,\qquad A=V^{m+1},\qquad n=[M:\mathbf Q]=16\cdot9^{m+1}.
$$
Keeping just the radical classes instead would give degree $16\cdot9^s$. Keeping all classes makes forgetting the last translation a fixed quotient. The next probability is a ratio of prime sums of bounded class functions on $\Gamma$. In the numerator use the number of failing roots, their fraction, or the indicator of eligibility with every root failing, respectively. Use zero for ineligible primes. Denominators count roots for the first rule and eligible primes otherwise, with positive group means $1$ and $5/16$. The functions use the kernel of the current matrix as in C14.119. Their group ratios are $u_s$.

The lifts are unramified outside the fixed set and $b$ by [the tame coordinates](../../signed/retention/README.md#parameters-and-the-rank-test). Inertia at $b$ has order three, supported in the last copy of $V$, and its conjugates span that copy. Hence $D_M\ll b^{2n/3}$ for absolute discriminants. Indeed the tame exponent is $2n/3$, and at each fixed prime $p$ the exponent is at most $n(1+v_p(n))$. For the latter bound, pass locally to the maximal unramified subextension and differentiate an Eisenstein polynomial of a uniformizer. Its leading derivative term has valuation $e-1+e v_p(e)$ in ramification degree $e$, and the nonzero derivative terms have distinct valuations modulo $e$. Summing the resulting different bounds with residue degrees gives the claim.

## Reduction to cyclic cubic fields over fixed bases

Expand each class function in irreducible complex characters. The group is fixed and coefficients are bounded. Characters trivial on the last copy of $V$ use a fixed field, so contribute their usual means with [fixed-field Chebotarev errors](https://aareyanmanzoor.github.io/assets/articles/lagarias-odlyzko.pdf#page=5) (Theorem 1.3, where any fixed exceptional zero is harmless). For every other irreducible character proceed as follows.

1. Restrict to $A$ and choose a weight $\lambda$ nontrivial on the last coordinate. Its stabilizer $H$ in $G$ has order one or two. Indeed each nonzero dual vector has stabilizer of size two by the [root action](../comparison9/README.md#from-roots-to-torsion-labels), since the dual has the same fixed-space dimensions and hence the same orbit count as $V$. Stabilizing a tuple can only shrink it.
2. Extend $\lambda$ trivially across $H$ to $A\rtimes H$. The original representation is induced from this extension or its sign twist. To see this, choose an $H$-eigenline in the weight space. Its translates over cosets of $H$ have distinct weights, so their direct sum is invariant and exhausts the irreducible representation. For $|H|=2$ the induction of the sign twist equals, as a virtual character, induction of $\lambda$ from $A$ minus induction of the trivial extension from $A\rtimes H$. This subtraction keeps the reflection contribution with its correct sign.
3. Each remaining inducing character thus cuts out a cyclic cubic extension $L/k$ with $k=K$ or $K^H$. For a rational unramified prime the induced trace sums the character values at degree-one primes above it, by the fixed cosets in the induction formula. Replacing that sum up to $Y$ by all prime ideals of norm at most $Y$ costs $O(\sqrt Y+1)$, including the bounded omitted ramified set.
4. Some inertia group over $b$ maps nontrivially under $\lambda$ because the conjugates span the last coordinate. All these inertia groups lie in $A$, so $b$ ramifies in $L$ even for the smaller base. No other varying prime ramifies. Thus **$L$ determines $b$** outside the fixed set. Since $[L:\mathbf Q]\le48$ and each local index at $b$ is one or three, $D_L\ll b^{32}$. At the fixed primes use the preceding local bound with $v_p(e)\le\log_p48$.

## Averaging and pointwise alternatives

Apply [Lemke Oliver, Thorner and Zaman, Theorems 3.4 and 3.7, equation (3.10)](https://arxiv.org/pdf/2012.14422#page=13) separately over the finitely many fixed bases $k$. Use their group and normal subgroup both equal to $C_3$. The subgroup is solvable and is the unique minimal nontrivial normal subgroup, so the intersection multiplicity in (3.4) is one. This use of the theorem avoids any claim of small multiplicity for the full fields $M$ sharing a large fixed subfield.

Take $Q=C X^{32}$ bounding $D_L$ and $\varepsilon=1/64$. Apart from $O(Q^\varepsilon)=O(\sqrt X)$ fields, both nontrivial characters have prime sums $O(Y\exp(-c\sqrt{\log Y}))$ once $Y\ge(\log D_L)^{81\cdot3/\varepsilon}$. The exponent is 15552, so the asserted range suffices for large $X$. Every exceptional field costs at most one first prime. On all other histories divide by denominators of size $\asymp Y/\log Y$, decreasing $c$ to absorb logarithms. On exceptional histories bound the probability error by one. This proves the mean estimate, including for equal windows, by subtraction at the two endpoints. Excluding $b$ changes the second counts by at most eight.

* **Every first history, separated bounds.** [Thorner and Zaman, Theorem 1.4](https://arxiv.org/pdf/1803.02823#page=3) on each $L/k$ with abelian subgroup the full cubic group gives normalized error $O(\exp(-c\log Y/\log(2X))+\exp(-c\sqrt{\log Y}))$ when $\log X=o(\log Y)$. The base is fixed and the maximum conductor norm is at most $D_L$ by conductor-discriminant. The only possible exceptional real character is trivial, so its secondary term cancels in the nontrivial character sum. This proves uniform convergence without discarding any first prime.
* **Every first history under GRH.** Assuming GRH for the varying Dedekind zeta functions of $M$, [Lagarias and Odlyzko, Theorem 1.1](https://aareyanmanzoor.github.io/assets/articles/lagarias-odlyzko.pdf#page=4) gives normalized second-step error $O(Y^{-1/2}\log Y\log(2XY))$ by summing over boundedly many classes. This gives pointwise control at equal cutoffs. The unconditional averaged statement above needs no such assumption.

## Equal-window controls

Run `gp -fq -s 512M research/chapter14/comparison13/check.gp` from the repository root. After the retention controls the [script](check.gp) eliminates the pair at 11 and 23 and starts with one or both of $(61,35),(167,62)$, giving zero blocks of sizes one and two. At both steps use 353 through 1102 inclusive, with 36 eligible primes and 120 roots. For each start all 13,776 ordered root pairs at distinct primes are checked against direct principal ranks. The second denominator excludes all roots of the first prime. Ties use uniform choices.

| Event | Uniform pairs | Uniform prime then root | Prefer a jump | Uniform limit | Prefer a jump limit |
|---|---:|---:|---:|---:|---:|
| $1\to3$ | 3943/198240 | 13/1008 | 1/140 | $1/27$ | $u_1u_2$ |
| $2\to0$ | 20311/33040 | 151/240 | 73/105 | $16/27$ | $(1-u_2)(1-u_1)$ |

In the last column $u_j=(4\cdot3^{-j}+9^{-j})/5$. The finite probabilities can differ appreciably from their limits. These calculations concern prescribed roots before imposing exact support. They give no simultaneous primality of the remaining quotients and leave C14.70 open.
