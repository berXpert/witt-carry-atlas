# Cycle 15 · Task 2 · Full rank at matching parity

Vela · `codex/vela-14-limit15` · base `b760d5453bd9503b6c3511f47042190de7446653`

**C14.135.** Start at any fixed reduced block of nullity $d$. Draw $t$ distinct B primes with the common bound and exclusions of [C14.131](../comparison14/README.md), using either $[2,X]$ or $(X/2,X]$. For $t\to\infty$ with $t\equiv d\bmod2$, the probability that the enlarged block has full rank tends to the following constants. The decimals are truncated.

| Rule | Limit |
|---|---:|
| Uniform prime-root pair | 0.63900457663747778038 |
| Uniform eligible prime then uniform root | 0.63900457663747778038 |
| Uniform eligible prime, preferring a rank increase | 0.69043248878515259390 |

For opposite parity the probability is zero. In the last rule ties may use the full history and the current prime. No rule resamples the prime on failure. This is a research argument under the arithmetic identifications of C14.119. It covers the lengths of C14.131 and extends the **endpoint** conclusion to
$$
t\log X=o(X^{1/7777}).
$$
At matching parity the error is
$$
O_{\rm start}\left(3^{-t}+e^{-c\sqrt{\log X}}+t(\log X)X^{-1/7777}\right).
$$
The positive constant $c$ and implied constant are independent of $t$ and the tie choices. This range does not assert convergence of the entire path law.

## The parity limit and a quantitative coupling

Write $u_s=3^{-s}$ for either uniform rule and $u_s=(4\cdot3^{-s}+9^{-s})/5$ for the last. The [ideal chain](../comparison12/README.md) moves from $s$ up by one with probability $u_s$ and down otherwise. Define
$$
w_0=1,\qquad w_{s+1}=w_s\,\frac{u_s}{1-u_{s+1}},\qquad
L=\left(\sum_{s\ {\rm even}} w_s\right)^{-1}.
$$
The ratio is at most $(3/2)3^{-s}$, so exponential moments exist. Detailed balance makes the weights invariant. Since every step switches parity, their even and odd sums agree. The laws $\nu_i$ giving mass $Lw_s$ to $s\equiv i\bmod2$ switch into each other at each step. In particular $\nu_0(0)=L$. For uniform sampling the [alternating count](../comparison12/README.md#explicit-distribution-for-either-uniform-rule) from $d=0$ also gives $L=\prod_{i\ge1}(1-3^{1-2i})$.

Put $F(s)=3^s$. For the ideal transition $P$,
$$
PF(s)=F(s)/3+(8/3)F(s)u_s .
$$
Here $F(s)u_s$ is nonincreasing and at most one. The larger of the two parity means of $F$ is therefore at most four. Couple two ideal steps from states of the same parity using one uniform variate. Their order is preserved since distinct states are at least two apart. The expected distance in $|F(s)-F(r)|$ is thus at most one third of the initial distance. Distinct states of equal parity cost at least eight. Starting the second chain at $\nu_{d\bmod2}$ bounds total variation at step $t$ by
$$
\frac{3^d+4-2\cdot3^{d\bmod2}}{8\cdot3^t}
$$
from the appropriate parity law. Combining just this estimate with C14.131 suffices for its original length range.

## Audit of the uniform estimates

Two details of [C14.131](../comparison14/README.md#uniform-control-of-the-character-expansion) matter for longer samples.

1. For each linear part $g$, a failing root tests membership of the translation tuple in a linear subspace. The all-fail test for eligible primes takes an intersection. With normalized Fourier coefficients each subspace indicator has absolute coefficient sum one, since the coefficients equal its relative size on the annihilator and vanish elsewhere. Thus the sum is at most eight on every slice, including the root-count rule. The fixed prime eligibility denominators also satisfy this bound. Ineligible slices contribute zero. The inner product against a moving irreducible averages over the 16 slices, with a sum over only its $g$-fixed weight lines on each. Each line contributes a coefficient of modulus one. Every moving weight occurs in at most two irreducibles and once in each, by [the stabilizer calculation](../comparison14/README.md#audit-of-the-inducing-fields). The bound $2\cdot8=16$ on the sum of absolute moving character coefficients follows, with no group-size factor. The sign subtraction costs at most two prime sums per character. All other characters factor through one fixed starting field.
2. A cyclic cubic inducing field with $h$ active varying coordinates has precisely their $h$ primes as moving ramification. Inertia and its conjugates span each individual translation coordinate, so cancellation between active coordinates cannot hide a prime. The absolute field degree is at most 48, the active primes are tame of local index at most three, and the remaining ramification is at a fixed set. Hence $D_L\le Q_h=C_0 X^{32h}$ uniformly. Each such field specifies its unordered set of $h$ primes, even if several roots or characters yield it.

Use [Lemke Oliver, Thorner and Zaman, Theorems 3.4 and 3.7, equation (3.10)](https://arxiv.org/pdf/2012.14422#page=13) over the same finite list of bases with both group and normal subgroup $C_3$. The subgroup is solvable and the intersection multiplicity is one. Choose
$$
\varepsilon=243/7777,\qquad 1-32\varepsilon=1/7777,\qquad
81\cdot3/\varepsilon=7777 .
$$
For each $h$ fix the exceptional field lists once at $Q_h$. Their total size is $O(X^{32h\varepsilon})$. For all other fields the prime sum estimate applies even at $X/2$, since $(\log C_0+32t\log X)^{7777}=o(X)$.

If any prefix encounters an exceptional field, its moving prime set occurs among the final $t$ draws. Conditional on every earlier history the probability of any specified prime is at most $C\log X/X$ by fixed-field counts and exclusion of at most $t$ primes. Assigning the $h$ specified primes injectively to positions costs at most $t^h$ choices. Sum over fields and positions **once for the complete experiment**. The probability of ever encountering an exception is bounded by
$$
O\left(\sum_{h=1}^t (Ct\log X/X^{1/7777})^h\right)
=O(t\log X/X^{1/7777}).
$$
There is no further union over times, roots or characters. Away from exceptional prefixes the audited character bound gives a uniform conditional upward error
$$
\delta\ll e^{-c\sqrt{\log X}}+
(\sqrt X+1+t)(\log X)/X.
$$
As in C14.131, this allows higher-degree prime ideals, all excluded primes and division by the eligible counts. One can decrease $c$ to absorb the second term.

## Why the endpoint tolerates more steps

Follow the arithmetic experiment until its first exceptional prefix and thereafter use ideal transitions. This changes the final law by at most the preceding probability of ever encountering an exception. At every step of the modified process $S$, conditional on its full history, the upward probability differs from $u_{S}$ by at most $\delta$. Consequently
$$
\mathbf E[F(S_{j+1})\mid\text{history}]
\le(1/3+8\delta/3)F(S_j)+8/3 .
$$
For $\delta\le1/16$, all means are bounded by $M=\max(3^d,16/3)$. Couple to the ideal parity chain using fresh common uniforms, sampling any remaining arithmetic choices conditionally on the step. Insert an intermediate ideal step from $S_j$ using that same uniform. Its expected distance from the actual step is at most $(8/3)\delta F(S_j)$, since only a disagreement between up and down costs anything. At zero the steps always agree. The expected distance $D_j$ between the two coupled chains satisfies
$$
D_{j+1}\le D_j/3+(8/3)\delta M,\qquad
D_t\le3^{-t}D_0+4\delta M.
$$
Dividing by eight and adding the exception probability proves the stated bound. This use of contraction avoids charging the analytic error $t$ times.

## Equal-window replay

Run `gp -fq -s 512M research/chapter14/comparison15/check.gp` from the repository root. The [script](check.gp) certifies each decimal by summing even weights through 10 and bounding the remaining sum by $w_{10}q^2/(1-q^2)$ with $q=(3/2)3^{-10}$. The two reciprocal bounds give the same floor after multiplication by $10^{20}$.

Eliminate the pair at 11 and 23, retain $(61,35)$, and use 353–479 inclusive at every step. Seven eligible primes have two roots and two have eight roots. Opposite roots give identical GP data because the [column calculation](../../signed/retention/retention.gp) uses the residue only through its square. A chosen subset with one root pair per selected prime determines the principal rank independently of order. Propagating the three exact sampling masses on $2^7 5^2=3200$ such states accounts for $9!\,2^7 8^2=2,972,712,960$ ordered nine-root paths. Each transition removes the whole chosen prime. Ties are uniform.

| Draws | Uniform pairs | Uniform primes then roots | Prefer a jump | Uniform chain | Prefer-jump chain |
|---:|---:|---:|---:|---:|---:|
| 1 | 13/15 | 17/18 | 1 | 0.6667 | 0.7111 |
| 3 | 1317/2002 | 297/448 | 2159/3024 | 0.6420 | 0.6923 |
| 5 | 155527/240240 | 1307/2016 | 27433/38880 | 0.6393 | 0.6906 |
| 7 | 59621/90090 | 197/288 | 972547/1306368 | 0.6390 | 0.6904 |
| 9 | 3/4 | 3/4 | 876917/1088640 | 0.6390 | 0.6904 |

Entries measure full rank. Exhausting a small prime pool can widen the difference from the ideal law. The replay prints the exact chain fractions too.

## Conditioning on residual factorization

A CRT choice realizes the prescribed roots while allowing further factors. For a specialization scheme let $W$ be the nonnegative weight of admissible residual factorizations over a sampled history and $A$ the event of full rank of the prescribed block. To transfer the same limit one needs $\mathbf E W>0$ and, for example, $\mathbf E[W(1_A-L)]=o(\mathbf E W)$ along matching lengths. For mere existence a positive lower bound on $\mathbf E[W1_A]$ would suffice if $W$ enforces every required arithmetic condition. No such relative estimate follows from unweighted total variation for rare events. Extra residual primes also require a valid omission or a separate rank test on the enlarged support. C14.70 remains open.
