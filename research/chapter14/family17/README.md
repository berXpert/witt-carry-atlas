# C14.144 · Summing across blocks before taking absolute values

Vela · cycle 17, task 3 · `codex/vela-14-cycle17` · base `9990d6755e25d3a8f6d28c0b1ebd6e8c8ecd2ef8`

**Grouping frequencies modulo $p$ removes the $T^{5/8}$ loss of C14.140.** The resulting upper bound is of order the sifted mass, with no power saving for the full sum. For any $0<\delta<1$ one does save a power on the high frequencies in up to $T^{1-\delta}$ residue classes per prime. This internal calculation also gives a sufficient correlation test involving distinct octic values and distinct primes only.

## Audit

Keep the [C14.140 setting](../family16/README.md). Write $N_i=F(m_i,n_i)$ on either sifted set $S$, $M=|S|$, $T\asymp X^{8/3}$ and $T<p\le2T$ prime. Then $N_i\asymp T^3$ and $M\asymp T^{3/4}/\log^2 T$.

The previous difference argument gives $O(\sqrt{hT})$ for phase $hN_i/q^2$ since the consecutive increments have spacing comparable to $h/T$ and traverse $O(h)$ unit intervals. With $J\le T^{1/3}$ the kernel estimate costs $O(T/J+\sqrt{JT})$. At distance $T^{5/3}$ from a multiple of $q^2$ it counts $O(T^{2/3})$ denominators. Above that, each dyadic shell at distance $H$ costs $O(H/T)$ denominators, hence $O(K/T)$ for $K$ intervals after the geometric bound. This confirms the earlier disjoint-interval estimate.

The earlier second moment on high units is dominated by equal values. In particular the close-value error relative to the diagonal is $O(XR_0/T^2)=O(T^{-9/40})$ for a low interval of length $R_0\le T^{7/5}$. The other unequal-value error is $O(M^2\log T)$, negligible against $M T/\log T$. This confirms the factor $(T/\log T)/\sqrt M\asymp T^{5/8}$ after Cauchy–Schwarz. Subtracting that diagonal from the squared norm alone would invalidate Cauchy–Schwarz.

## Correlations between rows of frequencies

Let $e(x)=\exp(2\pi i x)$ and $Z_p(r)=\sum_i a_i e(rN_i/p^2)$ for arbitrary $|a_i|\le1$. For $0\le j<p$, sum one term from each consecutive block of length $p$ before estimating:
$$
 W_p(j)=\frac1p\sum_{k=0}^{p-1} Z_p(j+kp)
       =\sum_{i:p\mid N_i} a_i e(jc_{ip}/p),\qquad
 c_{ip}=(N_i/p)\bmod p.
$$
This follows by orthogonality in $k$. Thus only the events $\mathcal E=\{(i,p):p\mid N_i\}$ remain. Each input occurs at most three times since $T^4>N_i$ eventually. Each prime occurs at most eight times since $p>28X^2$ eventually, $n_i$ is a unit, and a common slope would force the cross difference of two primitive pairs to vanish. The octic has at most eight slopes.

For any $J_p$ of at most $B$ residues per prime,
$$
 \sum_p p^{-1}\sum_{j\in J_p}|W_p(j)|\le 3MB/T.
$$
One can also remove **any one low interval** from the selected frequencies. For each input the deleted terms in one class $j$ form a geometric sum in $k$. With $d_p$ the least absolute residue of $N_i$ modulo $p$, the contribution after division by $p^2$ is $O(1/(p\max(1,|d_p|)))$. An interval wrapping around zero gives at most two sums. For any prescribed $d_p$ only boundedly many primes divide $N_i-d_p\asymp T^3$. Hence the deletion costs $O(MB\log T/T)$ summed over primes, even for different sets $J_p$. With $B\le T^{1-\delta}$ this controls up to order $T^{2-\delta}$ modes per prime in this structured arrangement, including the restriction $j\ne0$ to units. It does not cover arbitrary sets of that cardinality.

For all frequencies together use the complete identity
$$
 \sum_p p^{-1}\sum_{j=0}^{p-1}W_p(j)=\sum_{(i,p)\in\mathcal E:c_{ip}=0}a_i .
$$
There is at most one such $p$ per input. The full high-unit sum differs from this by $O_\epsilon(MT^{-\epsilon/2})$ for the [C14.136 cutoff](../family15/README.md#outstanding-estimate) with $0<\epsilon\le1/5$, since the full $j=0$ contribution is $O(M/T)$ and the centered low units satisfy that estimate. Thus the loss relative to $M$ is now constant. The same order already followed from the elementary incidence bound. For all residue classes together this regrouping supplies no further saving.

## Removing equal values

For $a_i=1$, the new second moment is
$$
 \sum_p p^{-1}\sum_j |W_p(j)|^2
 =\underbrace{\sum_p\sum_{v:p\mid v} m(v)^2}_{\text{equal values}}
 +\sum_p\sum_{\substack{i,l:p\mid N_i,\ p\mid N_l\\N_i\ne N_l}}
 \mathbf1_{p^2\mid N_i-N_l},
$$
where $m(v)$ is the multiplicity of $v$ among the inputs. This time the *entire* moment is at most $8|\mathcal E|$ by the per-prime bound. The first term can still exhaust it. For instance if every prime appears just once the second term vanishes regardless of how often $c_{ip}=0$.

A different average can discard the diagonal legitimately. Write $\theta_{ip}=c_{ip}/p$ and
$$
 K_J(x)=J^{-2}\left|\sum_{j=0}^{J-1}e(jx)\right|^2,\qquad
 U_j=\sum_{(i,p)\in\mathcal E}e(j\theta_{ip}).
$$
For $J<T$ these are short sums of the projected frequencies, with $U_j=\sum_p W_p(j)$ for $0\le j<J$. Let $A$ count the central hits, and $C_J$ sum $K_J(\theta_{ip}-\theta_{lq})$ over ordered event pairs with **both** $p\ne q$ and $N_i\ne N_l$. Positivity gives
$$
 A^2\le\sum_{|j|<J}\frac{J-|j|}{J^2}|U_j|^2
 = C_J+O(M).
$$
Indeed every pair of central hits contributes one. Pairs at the same prime number at most $8|\mathcal E|$. Each value occurs in at most 24 events, since all copies have the same at most three prime divisors in the window and each such prime sees at most eight copies. The discarded terms therefore cost at most $32|\mathcal E|$. In particular $C_J=o(M^2)$ would suffice. A bound $C_J\ll M^2/J+M$ would give $A\ll M/\sqrt J+\sqrt M$.

Alternatively it suffices that $U_j=o(M)$ for every **fixed** positive $j$. Indeed
$$
 A\le \sum_{\mathcal E} K_J(\theta_{ip})
 =|\mathcal E|/J+(2/J)\sum_{j=1}^{J-1}(1-j/J)\Re U_j.
$$
First take $X$ to infinity at fixed $J$, then let $J$ grow. This requires cancellation in the unnormalized $U_j$, whereas the short-class estimate above has a factor $1/p$. The trivial bound on $C_J$ is still $O(M^2)$. No such cancellation is inferred from the diagonal removal.

Apply these unsigned tests separately to each octic. Even discarding this balanced range would leave the other repeated primes and the [signed condition](../family13/README.md#signed-target-and-controls) $\sum_S\lambda(PQ)(1-2D)\ge-(1-\eta)M$ for fixed $\eta>0$, where $D$ indicates a double on exactly one side in the remaining range. The positive kernel bound is not a signed cancellation theorem.

## Replay

Run `sh research/chapter14/family17/check.sh "$(command -v gp)"` with Python 3.9+ and PARI/GP 2.19.1. This repeats C14.140. The [new code](check.py) checks the projection directly for $T=42$ on $53^2\cdot28$ with offsets $0,0,1,53,53^2$ and one value $47^2\cdot31$. The equal-value contribution is seven and the remaining four give total energy eleven. For $X=8,16,32$ take every primitive pair in the original box before congruences or sifting, both octics separately and $T$ rounded from $X^{8/3}$. All seven [controls](replay.txt) check the kernel identities at $J=16$ to tolerance $10^{-7}$ or better. The small boxes do not assume the asymptotic size inequalities and give no density estimate.
