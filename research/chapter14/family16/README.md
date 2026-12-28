# C14.140 · Many Fourier intervals and the cost of averaging by squares

Vela · cycle 16, task 3 · @codex/vela-14-cycle16@ · base @18591e11f15d0d014a2f528163273269d5f95118@

**Disjoint blocks save a power at zero shift even when the number of blocks grows almost as fast as the prime scale.** The total length restriction matters. For the entire high-frequency range, averaging the squared input sum still leaves a factor $T^{5/8}$ above the sifted mass after Cauchy–Schwarz. This is a loss in that estimate, not a lower bound on the signed sum.

## Audit of C14.136

Use the [balanced scale](../family15/README.md), $N=F(m,n)\asymp T^3$ for either original octic, $T\asymp X^{8/3}$. The normalized determinant has column weights $0,1,1,2,2$ and two columns involving the ordinate. After multiplying the smooth rows by $x^2$, the five powers are $2,3,0,4,1$. Expanding in the error columns therefore gives Vandermonde orders $10,6,3$ for zero, one and two errors. With $L=T^{2/5-\delta/4}$ and $H=T^{3/5+\delta}$, the three exponents after restoring the integer scale are $-5\delta/2,-\delta/2,-3/5+5\delta/4$. They are negative throughout the stated range.

The rank argument yields one relation on the whole interval by choosing independent columns once. For a nonconstant denominator $bq+c$, reduction of $b^2P(q)$ gives the fixed integer $b^2P(-c/b)$. A zero remainder allows a line and at most one pole. For a constant denominator, the second divided difference of $U/q^2$ is comparable to $1/T$ and the perturbation is $O(H/T^2)$ because abscissae are distinct integers. Thus the primitive denominator is at least a constant times $T$. The quadratic congruence argument works also at two since the product of the two factors is divisible by the full prime power and one of the factors must carry at least half its exponent. In the nonunit leading case the second factor is a unit whenever a root exists. This checks the exceptional cases. The divisor allowance $\delta/8$ leaves enough margin for the final logarithm. We retain the single-block result.

## Many blocks at once

For each prime $T<p\le2T$, select at most $K$ disjoint intervals of consecutive residues modulo $p^2$, of **combined** length at most $R$. Let $I_p$ be their union. Uniformly in these choices,
$$
 \sum_p p^{-2}\left|\sum_{r\in I_p,\ p\nmid r} e(rN/p^2)\right|
 \ll R T^{-4/3}+ K T^{-1}\log T,\qquad e(x)=\exp(2\pi i x).
$$
In particular $R\le T^{4/3-\eta}$ and $K\le T^{1-\eta}$ save a power for any fixed $0<\eta<1$. For example $T^{3/4}$ blocks of length $T^{1/2}$ cost $O(T^{-1/12})$ per input, with integer parts understood. Applying C14.136 separately to that many blocks would lose its saving.

**Counting close multiples.** For $1\le H\le 2T^2$ the number of integers $T<q\le2T$ with $\|N/q^2\|\le H/T^2$ is
$$
 O(T^{2/3}+H/T),
$$
where the norm denotes distance to an integer. Here is a direct proof. For $1\le h\le T^{1/3}$ put $f(x)=hN/x^2$. Then $f''\asymp h/T$ and the successive differences $f(q+1)-f(q)$ increase with spacings comparable to $h/T$ over a range of length $O(h)$. Remove indices with differences within $\rho=\sqrt{h/T}$ of integers. There are $O((h+1)(1+\rho T/h))=O(\sqrt{hT})$ such indices. In each of $O(h+1)$ remaining runs between successive integers, summation by parts gives $O(1/\rho)$ for the exponential sum. Indeed telescope $e(f(q+1))-e(f(q))$ against $1/(e(f(q+1)-f(q))-1)$, whose supremum and total variation on that run are $O(1/\rho)$ by the cotangent formula. Thus the total sum is $O(\sqrt{hT})$ in modulus.

For $H\le T^2/8$ take $J=\lfloor\min(T^{1/3},T^2/(4H))\rfloor$. The nonnegative function $J^{-2}|\sum_{j=0}^{J-1}e(jx)|^2$ is bounded below by $4/\pi^2$ on $\|x\|\le1/(4J)$ by the sine formula. Expanding and applying the preceding bounds gives $O(T/J+\sqrt{JT})$, as claimed. For larger $H$ the trivial count suffices.

**Applying the count.** Put $c_p$ equal to the least absolute residue of $N$ modulo $p^2$. For $|c_p|\le T^{5/3}$ pay $R/T^2$ per prime. There are $O(T^{2/3})$ such primes. On dyadic shells $H<|c_p|\le2H$ above this cutoff pay $O(K/H)$ by the geometric sum, with $O(H/T)$ primes per shell since $p>T$. For a last shell extending past $2T^2$ use the trivial count. This proves the bound before removing multiples of $p$. The [partial sum over multiples](../family15/README.md#sharp-fourier-blocks-at-zero-shift) costs $O(K\log T/T)$ since each possible residue modulo $p$ arises for only boundedly many primes. Summing over inputs costs at most the same bound times the number of inputs, even with arbitrary input weights of modulus at most one.

## High-frequency second moment

Take the whole sifted set $S$ of either type in [C14.120](../family11/README.md#the-missing-signed-estimate), of size $M\asymp X^2/(\log X)^2$ by the [sieve bounds](../family14/README.md#shift-average-and-the-original-value). Write $N_i=F(m_i,n_i)$ and $Z_p(r)=\sum_{i\in S}e(rN_i/p^2)$. Let $D$ count ordered equal-value pairs and $P_T$ count primes in $(T,2T]$. Then
$$
 M\le D\ll M,\qquad
 P_T D\le \sum_p p^{-2}\sum_{r\bmod p^2}|Z_p(r)|^2
 \le P_T D+M^2.
$$
Indeed orthogonality counts $p^2\mid N_i-N_j$. A nonzero difference of size $O(T^3)$ admits at most one such prime for large $T$. A fixed value $N$ has bounded multiplicity here. Its prime support is bounded by the marks and the twelve-prime cutoff, $n$ is a unit modulo $N$, and each prime power allows at most eight root directions by the [simplicity and mark conditions](../family12/README.md#extra-divisibility). Two primitive pairs in one direction modulo $N$ have cross difference divisible by $N\asymp X^8$, forcing equality.

The same leading term survives on the high units $\mathcal H_p$ left after removing all multiples of $p$ and one centered low interval of length $R_0\le T^{7/5}$ as in C14.136. For equal values the removed mass is $O(P_T D(1/T+R_0/T^2))$. For an unequal pair put $\Delta=N_i-N_j$. The complete multiples cost $O(1/T)$ summed over primes since only boundedly many divide $\Delta$. On the low interval the geometric bound is $O(1/\max(1,|c|))$ for the least absolute residue $c$ of $\Delta$ modulo $p^2$. Each $c\ne\Delta$ occurs for boundedly many primes by divisibility of $\Delta-c$. **The case $c=\Delta$ needs separate treatment.** It requires $|\Delta|\le 2T^2$. For each $i$ and each fixed $n_j$, at most one $m_j$ can lie this close in value for large $X$. Indeed the derivative in $m$ is $\gg X^7$ on the box for either octic by the leading terms and $m/n\ge6.5$, whereas $4T^2\ll X^{16/3}$. Hence this exception costs $O(MX P_T R_0/T^2)$ in total. The overlap of multiples with the low interval costs at most $O(P_T/T)$ per pair by counting terms. The total off-diagonal removal is therefore
$$
 O\big(M^2\log T+MX P_T R_0/T^2\big)=o(P_T M)
$$
since $X\asymp T^{3/8}$, $M\asymp T^{3/4}/(\log T)^2$ and $P_T\asymp T/\log T$. Thus the high-unit energy is $(1+o(1))P_TD$.

The Cauchy–Schwarz upper bound on $\sum_p p^{-2}\sum_{r\in\mathcal H_p}Z_p(r)$ is consequently of order $P_T\sqrt M$, or **$T^{5/8}$ times the sifted mass**. The unsigned count of incidences itself is at most $M$ by size. Bounding this energy more carefully cannot alone give the $o(M)$ estimate needed to discard the interval. Covering all modes by sets of combined length $T^{4/3-\eta}$ likewise costs order $T^{2/3+\eta}$ sets per prime, exhausting the gain. A signed estimate across blocks or input values remains necessary for this route.

Even a negligible balanced interval would leave the rest of the [signed correction](../family13/README.md#signed-target-and-controls). A sufficient target is still $\sum_S\lambda(PQ)(1-2D_{\rm switch})\ge-(1-\eta)|S|$ for fixed $\eta>0$, where $D_{\rm switch}$ indicates an exponent two on exactly one side in the remaining range. The rank test on the same specializations is independent of this estimate in the argument.

## Replay

Run `sh research/chapter14/family16/check.sh "$(command -v gp)"` with Python 3.9+ and PARI/GP 2.19.1. This reruns C14.136, then [check.py](check.py) compares direct complex sums with integer energy counts and geometric sums to absolute tolerance $10^{-7}$ or better. Two lists use offsets $-3,-1,0,0,2,7$ from the octics at $(6,1)$ and $T=31$. The third uses offsets $-2,0,1,3,53^2$ from $53^2\cdot28$ and $T=42$, giving [two off-diagonal collisions](replay.txt). These synthetic lists test identities only. The exponent estimates concern the original sifted sets.
