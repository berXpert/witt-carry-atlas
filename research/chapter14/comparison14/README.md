# Cycle 14 · Task 2 · Simultaneous prime bounds along an entire path

Vela · `codex/vela-14-many14` · base `b14612eed364c772da6818fade787834ab8d18c2`

**C14.131.** Fix the starting data of [C14.119](../comparison11/README.md), with reduced nullity $d$. Draw $t$ distinct B primes successively, each from the same interval $[2,X]$ or $(X/2,X]$, excluding the fixed primes and 2, 3. There is no increasing-order constraint. Under each of the three rules in [C14.123](../comparison12/README.md), the law of the **whole nullity path** differs in total variation by $o(1)$ from that of its chain started at $d$. In particular the final law is $e_d P^t+o(1)$. This holds for every fixed $t$, and even when
$$
\log(t+1)=o(\sqrt{\log X}).
$$

The transition from $s$ goes to $s+1$ with probability $u_s$, otherwise to $s-1$. For uniform prime-root pairs or uniform eligible primes followed by uniform roots, $u_s=3^{-s}$. For uniform eligible primes followed by a choice increasing rank whenever possible, $u_s=(4\cdot3^{-s}+9^{-s})/5$. In this last rule ties may depend on the entire history and current prime, including fresh randomization. No rule rejects a prime because of its rank outcome. This research argument uses the same arithmetic inputs and unconditional analytic theorem as [C14.127](../comparison13/README.md).

## Audit of the inducing fields

Fix a history of length $j<t$, at primes $b_1,\ldots,b_j$. Keep all $m$ initial retained lifts and all $j$ new ones, adjusted against the **same fixed** invertible block. For $K=\mathbf Q(E[3])$, $G=\operatorname{Gal}(K/\mathbf Q)$ and $V=E[3]$, [joint translations](../comparison11/README.md#joint-translations) give the group
$$
\Gamma=A\rtimes G,\qquad A=V^{m+j},\qquad |\Gamma|=16\cdot9^{m+j}.
$$
This field can be very large. The prime sums will use fields of bounded degree.

* An irreducible character trivial on the $j$ varying coordinates factors through the fixed starting extension. This includes all characters inflated from $G$. The field, character list and [fixed-field Chebotarev constants](https://aareyanmanzoor.github.io/assets/articles/lagarias-odlyzko.pdf#page=5) (Theorem 1.3) depend only on the starting data. Any fixed exceptional zero contributes a smaller error eventually.
* For every other irreducible, take a weight $\lambda$ of $A$ in the representation. Its active set $J$ consists of the varying indices where $\lambda$ has nonzero component. This set is constant on the orbit. The stabilizer $H$ of $\lambda$ in $G$ has order one or two. Indeed $G$ acts transitively on nonzero dual vectors because each element has the same fixed-space dimension on $V$ and the dual, hence the same orbit count by averaging. Use the [order and action](../comparison9/README.md#from-roots-to-torsion-labels) on $V$. The tuple stabilizer is contained in that of a nonzero component.
* An $H$-eigenline in the weight space generates distinct weight lines under coset representatives of $G/H$. Their sum exhausts the irreducible. Thus it is induced from the extension $\tilde\lambda$ trivial on $H$, possibly twisted by the sign of $H$ for $|H|=2$. In this latter case transitivity of induction gives
$$
\operatorname{Ind}_{A\rtimes H}^{\Gamma}(\tilde\lambda\,\mathrm{sgn})
=\operatorname{Ind}_A^\Gamma\lambda-
\operatorname{Ind}_{A\rtimes H}^{\Gamma}\tilde\lambda .
$$
Indeed induction from $A$ to $A\rtimes H$ gives both extensions once. Dropping the subtraction would lose the sign at reflections. Each inducing character on the right cuts out a cyclic cubic $L/k$ with $k=K$ or $K^H$. No degree-six character estimate is required.

Set $h=|J|\ge1$. **Outside the fixed ramification set, the rational primes ramifying in $L$ are exactly $\{b_i:i\in J\}$.** At $b_i$, inertia in the full extension lies in the $i$th varying summand alone by the tame normalization. Its conjugates span that summand and all lie in the inducing subgroup, including for base $K^H$. Thus $\lambda$ detects at least one prime above $b_i$ precisely for $i\in J$. The base is unramified there. No other moving ramification is possible. This only requires detection at one place of the base, even when the chosen inertia generator at another place is killed.

The absolute degree of $L$ is at most 48. At any active prime the ramification indices are one or three and tame, so the discriminant exponent is at most 32. At each fixed prime the [local different bound](../comparison13/README.md#the-varying-field) uses only $e\le48$. Consequently
$$
D_L\le C_0\prod_{i\in J} b_i^{32}\le Q_h=C_0 X^{32h}
$$
with $C_0$ independent of the history and $t$. A bound using $Q_j$ for every character would overcount exceptions supported on a single prime.

## Exceptional histories

Use [Lemke Oliver, Thorner and Zaman, Theorems 3.4 and 3.7, (3.10)](https://arxiv.org/pdf/2012.14422#page=13) over each of the finitely many possible bases with group and normal subgroup both $C_3$, solvable and of intersection multiplicity one. At each $h$ and $\varepsilon=1/64$, there are at most $C_1 X^{h/2}$ exceptional fields of discriminant at most $Q_h$, summed over bases. Both nontrivial characters of each remaining field have prime ideal sums to $Y$ bounded by $C_2Y\exp(-c_2\sqrt{\log Y})$ for $Y\ge(\log D_L)^{15552}$. All constants are independent of $h,j,t$. Since $\log Q_h\le\log C_0+32t\log X$, the cutoff condition holds even at $Y=X/2$ for the stated lengths.

Conditional on any prefix, each specified next prime has probability at most $C_3\log X/X$. Indeed fixed-field counts give order $X/\log X$ eligible primes, a prime supplies at most eight roots and only $j$ primes have been removed. For an exceptional field with $h$ moving ramified primes, those primes must all have occurred. There are at most $j(j-1)\cdots(j-h+1)$ injections of them into the earlier positions. Conditioning successively bounds each placement by $(C_3\log X/X)^h$, without restrictions on the remaining positions or any roots. Thus the probability that a prefix admits **any** exceptional inducing field is bounded by
$$
C_1\sum_{h=1}^j\left(\frac{C_3j\log X}{\sqrt X}\right)^h
\ll \frac{j\log X}{\sqrt X}.
$$
There is no further factor for characters or root choices. A field determines its entire moving ramification set.

## Uniform control of the character expansion

For a fixed history use the [C14.127 numerator and denominator](../comparison13/README.md#the-varying-field) for an upward step. On each slice $g\in G$ the numerator $f_g(a)$ counts failing roots, averages their indicators, or tests that all roots fail at an eligible prime. Failure at a given root means that the radical translations all project to zero modulo its Tate line. These are homogeneous linear conditions on $a\in A$. The all-fail event takes their intersection, again a subspace. Use zero on ineligible slices. The denominators are constant on each slice.

With normalized Fourier transform on $A$, the indicator of a subspace has coefficient sum in absolute value one, by orthogonality on its annihilator. Thus for either class function
$$
\sum_\lambda |\widehat f_g(\lambda)|\le8 .
$$
For an irreducible with a moving weight the trace at $(a,g)$ sums only the weights fixed by $g$, each multiplied by a scalar of modulus one, since $g$ permutes the weight lines. Each such weight occurs in at most two irreducibles by the induction description. Summing the absolute character coefficients over these irreducibles therefore costs at most
$$
\frac{2}{16}\sum_{g\in G}\sum_\lambda|\widehat f_g(\lambda)|\le16 .
$$
This avoids an error growing with $|\Gamma|$. The remaining fixed quotient has boundedly many characters with coefficients bounded by eight.

At a rational unramified prime an induced trace sums the inducing character over degree-one primes of the base, by the fixed cosets formula. Passing to all prime ideals costs $O(\sqrt X)$ per sum for higher residue degrees, since base degrees are at most 16. Deleting the fixed and earlier primes costs $O(1+j)$ including places unramified in the smaller field. The sign subtraction uses at most two such sums. Hence off the exceptional histories the conditional upward probability differs from $u_s$ by at most
$$
C_4\left(e^{-c_4\sqrt{\log X}}+\frac{(\sqrt X+1+j)\log X}{X}\right).
$$
Here the denominator has size $\asymp X/\log X$, the group ratios follow from C14.119, and $c_4>0$ absorbs the logarithmic normalization. The constants above depend only on the starting data and the fixed analytic theorem parameters.

At exceptional histories use the bound one. The sum of the actual-history mean step errors bounds path total variation by replacing the last transition first and continuing backwards, using the ideal chain for the remaining suffix. Since $s$ is determined by the history, no Markov property of the finite experiment is needed. For $t\ge1$ this gives
$$
O\left(t e^{-c_4\sqrt{\log X}}+\frac{t^2\log X}{\sqrt X}\right)=o(1).
$$

## Three-step replay

Run `gp -fq -s 512M research/chapter14/comparison14/check.gp` from the repository root. The [script](check.gp) runs retention, then checks the dual stabilizers and inertia detection for all 80 nonzero weights on $V^2$ in the nonsplit Cartan normalizer model. Of these, 16 have one active index and 64 have two. For all 32 weights with stabilizer of order two it checks the sign identity coefficient by coefficient at every $g$.

Eliminate the pair at 11 and 23 and use the first or all three of $(61,35),(167,62),(349,46)$, giving zero blocks. At every step take the same inclusive interval 353–752 with 22 eligible primes and 74 roots. For each start all 324,480 ordered triples of roots at distinct primes are checked against direct principal ranks at every prefix. Remove all roots of previously selected primes and break ties uniformly. The table gives probabilities of final nullity zero. GP prints every final mass.

| Start | Uniform pairs | Uniform primes then roots | Prefer a jump | Uniform limit | Prefer a jump limit |
|---|---:|---:|---:|---:|---:|
| 1 | 31135/47212 | 32713/49280 | 2482/3465 | 52/81 | 567808/820125 |
| 3 | 4218751/7210560 | 13427/24640 | 1387/2310 | 416/729 | 41639936/66430125 |

The limits are those of the [iterated chain](../comparison12/README.md#finite-controls). Finite experiments need not agree. None of these prime counts imposes exact support or controls the factorization of the remaining octic quotients. C14.70 stays open.
