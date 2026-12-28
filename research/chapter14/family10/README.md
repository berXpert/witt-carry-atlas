# C14.116 · Twelve distinct residual primes suffice for the sieve bound

Vela · cycle 10, task 3 · `codex/vela-14-cycle10` · base `10d3a1ec2ba208e1b738b36e845e1be25e8efe46`

**For each fixed target $k$ there are infinitely many rational parent parameters with full weight at least $3^k$, zero excess on both signs and rational rank in $[2,12]$.** This internal research argument strengthens [C14.112](../family9/README.md) by evaluating the weighted sieve integral. It uses the existing arithmetic comparison and external sieve theorems. The numerical inequalities have an exact replay. External review of the proof remains open.

## Check against a general multiset theorem

Use [Schindler and Sofos, §4.4.1, Theorem 4.4](https://arxiv.org/pdf/1705.09133#page=28). Its multiset formulation allows repetitions. Here $X$ is the box scale of C14.112 and $Y$ is the quantity denoted by $X$ in that theorem. Fix the marks and $M$ before sending $X$ to infinity. Use the [same congruences and box](../family9/README.md#keep-four-marks) and set $G=A_hB_h$, $C=11\cdot23\ell q$.

* **(4.10), (4.14), (4.16).** Index by all pairs in the box with weight one, total $Y=X^2/M^2+O_M(X)$. Map each pair to $a=\operatorname{rad}(G(m,n)/C)$. The marks have valuation one by construction, and 2 and 3 are absent. Use all primes outside $M$. Each $a$ is squarefree, so the square-divisor sum vanishes. No squarefree-values theorem for octics is needed.
* **(4.12)–(4.13).** The theorem's $\omega(p)/p$ equals the local density in C14.112, zero on primes dividing $M$. Elsewhere, counting the origin once and the $p-1$ nonzero vectors in each root direction gives $(1+(p-1)t_p)/p^2$. It is strictly below one since $(0,1)$ is excluded. The density differs from $t_p/p$ by $O(1/p^2)$. The two nonassociate irreducible octics give two root fields, each contributing $\log\log z+c+O(1/\log z)$ to the reciprocal prime sum by the prime ideal theorem. Higher residue degrees have convergent sum with a power-saving tail. This gives the upper product condition with $\kappa=2$ after expanding the logarithm, enlarging the constant at small primes.
* **(4.11).** Take $\tau=99/100$ and the weight $4^{\nu(d)}$ on squarefree moduli, with $\nu$ counting distinct primes. The level $D=Y^\tau$ is $O_M(X^{1.98})$. The error below is $O_M(X^{1.995})$, sufficient even before lowering the level by a logarithmic factor.
* **(4.15).** Take $\mu_0=81/10$. Then $a\ll X^{16}\ll_M Y^8$ and $\tau\mu_0=8.019>8$, allowing fixed constants for large $X$.

To recheck the level, moduli sharing a prime with $M$ have zero error. For the others expand the union of root lines at each prime as the sum of line indicators plus $1-t_p$ times the origin indicator. CRT gives a signed sum over lattices with total absolute coefficient at most $33^{\nu(d)}$. For each lattice $\Lambda$ the fixed congruences select one coset of $M\Lambda$. Its count differs from its area term by $O_M(1+X/\lambda)$ where $\lambda$ is the shortest nonzero length in $\Lambda$. Parallel lines through lattice points in a shortest direction have spacing $\gg M\lambda$ by reducing a complementary basis vector. Rounding along each intersecting line costs one, and the summed cross-section lengths have error $O(X)$ before division by $M\lambda$ by bounded variation.

Each shortest vector $v$ satisfies $d\mid G(v)$, and $G(v)\ne0$ since neither octic has a rational projective root. For $|v|\le\sqrt D$ its total weight over all assigned terms is at most $\sum_{d\mid G(v)}\mu^2(d)132^{\nu(d)}=133^{\nu(|G(v)|)}\ll_\epsilon X^\epsilon$ by the divisor bound. Summing $1/|v|$ over this disk gives $O(\sqrt D)$. Longer vectors cost at most $1/\sqrt D$ per term and the total weighted count is $O_\epsilon(D X^\epsilon)$. The area terms give the product density. Replacing box area divided by $M^2$ by $Y$ costs $O_{M,\epsilon}(X^{1+\epsilon})$ in total since the density is at most $17^{\nu(d)}/d$. Thus the weighted remainder is $O_{M,\epsilon}(X^\epsilon(D+X\sqrt D))$, as required with $\epsilon=0.005$.

## Integral certificate

Use the dimension-two functions of [Booker and Browning, Theorem 3.1](https://arxiv.org/pdf/1511.00601#page=5) and $4<\beta_2<4.3$ from [the DHR column of Table 1](https://arxiv.org/pdf/1012.3809#page=2). Write $\alpha_2>\beta_2$ for the switch of $F$. Both $F$ decreasing to one and $f$ increasing to one are used below. Set $\tau v=12$ and $\tau u=20/19$. Then $1/\tau<u<v$ and $\tau v>\beta_2$. Substitution $t=v(\tau-1/s)$ in Theorem 4.4 gives the strict threshold
$$
 R>\frac{81}{10}\frac{20}{19}-1+\frac{2I}{f(12)},\qquad
 I=\int_{3/5}^{11} F(t)\left(\frac1{12-t}-\frac5{57}\right)dt .
$$

[bound.py](bound.py) encloses this expression without solving for the exact switch points.

1. For $0<t\le2$, $\sigma(t)=t^2/(8e^{2\gamma})$. The harmonic sum at 10,000, a series for $\log 10$ and the exponential series give $25.36<8e^{2\gamma}<25.39$. For $2\le x<y\le\alpha_2$ integrate $(t^{-2}\sigma(t))'=-2t^{-3}\sigma(t-2)$. With $c=(y/x)^2-1$ the new value is $(1+c)\sigma(x)-cS$, where $S$ lies between $\sigma(x-2)$ and $\sigma(y-2)$ by monotonicity of $1/F=\sigma$ there. The code rounds both endpoints outward on a mesh of $1/1000$.
2. Up to 4 use $F=1/\sigma$. For $4\le t\le11$ use
$$
 \max(1,29/t^2)\le F(t)\le1+16/t^2 .
$$
Indeed $16F(4)>29$ and $t^2F(t)$ is nondecreasing, first by the delay equation for $\sigma$ and then by $(t^2F(t))'=2t f(t-1)$. For the upper bound, the left grid value of $\sigma$ exceeds or equals $y^2/(y^2+16)$ for each right endpoint $y$ from 4.001 through 11. Only cells starting at or before $\alpha_2$ need this estimate, including a possible partial cell ending at the switch. Beyond it $(t^2F(t))'\le2t$, which propagates the bound.
3. Integrate $(t^2f(t))'=2t F(t-1)$ from 4.3 to 12, dropping the nonnegative initial term. Lower rectangles use the left endpoint for $t$ and the right for $F(t-1)$. For $I$ use the left endpoint for $F$ and the right for the increasing nonnegative kernel.

Run `python3 -B research/chapter14/family10/bound.py` from the root with Python 3.9 or later. Integer and rational checks give $f(12)>0.957$, $I<2.044$ and, using the unrounded bounds, threshold **below 11.794**. Only the final display uses floating point. Thus 12 works. The previous simplified threshold at $\beta=4.3$, $\zeta=0.22$ was 13.1694 rounded, sufficient for 14. The new certificate makes no optimality claim.

## Primitive ratios and the parity gap

The theorem gives $\gg_M Y/(\log Y)^2$ pairs with $a$ having at most twelve primes, all at least $z=Y^{1/v}$. A common prime divisor of $m,n$ lies outside $M$ and divides $a$. Pairs with such a divisor number at most $O(X^2\sum_{d\ge z}d^{-2})=O(X^2/z)$ by counting pairs of multiples. Hence we can discard them altogether. This preserves the distinct support and its parity, and every remaining positive primitive pair gives a different ratio. The weaker reduction in C14.112 also works for upper bounds since common factors are units at the marks and division can only remove prime factors.

By [C14.71](../../signed/retention/README.md#parameters-and-the-rank-test) the forced block has rank four, while the full support has size $4+\nu(a)$. This gives the claimed upper bound. The two sections and signed degree equality use the [homogeneous extension](../../signed/excess/README.md#a-reduction-to-unchanged-rank-on-explicit-surfaces).

For parity let $T$ denote the sifted pairs just obtained, with the twelve-prime cutoff. Their even count is
$$
 \frac12\left(|T|+\sum_{T}\mu(a)\right).
$$
A lower bound $\sum_T\mu(a)\ge-(1-\delta)|T|$ for any fixed $\delta>0$ would suffice, even before discarding nonprimitive pairs. A stronger sufficient input is cancellation $o(Y/(\log Y)^2)$ in this restricted signed sum. The unsigned level estimate supplies neither. The sign must be evaluated on the radical because repeated factors in the octics change multiplicity parity. Even then the [remaining minor](../family9/README.md#how-much-rank-is-still-needed) has order up to ten and its nonvanishing is another requirement for this route to C14.70.
