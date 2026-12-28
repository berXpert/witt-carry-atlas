# C14.136 · Which frequencies can detect the central square?

Vela · cycle 15, task 3 · `codex/vela-14-cycle15` · base `b760d5453bd9503b6c3511f47042190de7446653`

**For each fixed $0<\delta\le1/5$, any one interval of at most $T^{7/5-\delta}$ consecutive Fourier modes per prime contributes $O_\delta(T^{-\delta/2})$ per input value.** This holds at zero shift for the balanced scale $T\asymp X^{8/3}$. The interval may vary with the prime. The remaining high frequencies are uncontrolled as a whole. This is an internal research argument using a determinant for nearby multiples.

## From gaps to a shorter interval

Use $N=F(m,n)$ for either original octic in the [box](../family9/README.md#keep-four-marks), so $aT^3\le N\le AT^3$ for fixed $0<a<A$. Constants can depend on these bounds. The [C14.132 gap estimate](../family14/README.md#gaps-between-nearby-solutions) checks out. The derivative of the drop over $h$ is at least $3ah/(8T)$ in modulus, the integer drop has $O_A(h)$ choices and a fixed drop costs $O_a(1)$ starts for shifts up to $T$. The total $O(T/D+D^2)$ balances at $D\asymp T^{1/3}$. With the Fourier argument below that already permits blocks of length $T^{4/3-\delta}$.

We improve the nearby count. Put
$$
 H=T^{3/5+\delta},\qquad L=T^{2/5-\delta/4}.
$$
For every real $U\asymp T^3$ in fixed positive bounds, the number of integer pairs
$$
 T<q\le2T,\qquad |wq^2-U|\le H
$$
is $O_\delta(T^{3/5+\delta/2})$. This includes composite $q$. There is at most one $w$ per $q$.

### A five-column determinant

Restrict $q$ to an interval of length $L$. Take any five hits and form the integer rows
$$
 (1,q,w,q^2,qw).
$$
Set $x=q/T$, $y=w/T$, $u=L/T$, $v=H/T^3$. The determinant is $T^6$ times the one with normalized entries, where $y=(U/T^3)x^{-2}+O(v)$. Expand in the two columns containing $y$. With no error, multiplying each row by $x^2$ leaves a scaled and permuted Vandermonde of degrees zero through four. With one or two error columns expand along them. Each remaining smooth minor of size $k$ is $O(u^{k(k-1)/2})$ since multiplying by $x^2$ gives bounded-degree monomials whose alternating determinant is divisible by the Vandermonde. Thus the integer determinant is
$$
 O(T^6(u^{10}+vu^6+v^2u^3))
 =O(T^{-5\delta/2}+T^{-\delta/2}+T^{-3/5+5\delta/4})=o(1).
$$
All such determinants vanish. Unless there are fewer than five hits there is a common nonzero relation
$$
 (bq+c)w=P(q),\qquad \deg P\le2,
$$
with integer coefficients of polynomial size in $T$. Take a maximal independent set of columns, express one more in it on independent rows and clear denominators by minors. It remains to count points on the relation.

### Exceptional relations

Any three distinct hits have second divided difference in $w$ comparable to $1/T$ and positive. Indeed the main term $U/q^2$ contributes half its second derivative at an intermediate point, and the perturbation contributes $O(H/T^2)=o(1/T)$ since integer abscissae have separation at least one. Hence no line contains three hits.

* If $b\ne0$, then $bq+c$ divides the integer $b^2P(-c/b)$ whenever the denominator is nonzero. A nonzero integer here gives $O_\epsilon(T^\epsilon)$ possibilities by the divisor bound. If it vanishes, polynomial division leaves a line and at most one exceptional abscissa.
* If $b=c=0$, at most two abscissae occur. Otherwise for $b=0$ write $w=(A_2q^2+A_1q+A_0)/Q$ in primitive integral coefficients with $Q>0$. With three hits the second divided difference gives $A_2/Q\asymp1/T$, so $Q\gg T$ and $Q$ is polynomially bounded.
* For each prime power $\ell^e\parallel Q$, the numerator roots occupy at most two classes modulo $\ell^{\lceil e/2\rceil}$. Fix one root $s$ if any. For any other root $q$ the product $(q-s)(A_2(q+s)+A_1)$ vanishes modulo $\ell^e$. If $A_2$ is a unit, one factor must vanish modulo the smaller power, giving two classes even at two. Otherwise $A_1$ must be a unit by primitivity and existence of a root, so only the first factor can vanish. CRT gives at most $2^{\nu(Q)}$ classes modulo a modulus at least $\sqrt Q>L$ for large $T$. Each class contributes at most one hit.

Thus each interval costs $O_\epsilon(T^\epsilon)$. Summing over $O(T/L)$ intervals with $\epsilon=\delta/4$ proves the count.

## Sharp Fourier blocks at zero shift

Write $e(x)=\exp(2\pi i x)$ and $c_p$ for the least absolute residue of $-N$ modulo $p^2$. For each prime $T<p\le2T$ choose any block $I_p$ of at most $R=T^{7/5-\delta}$ consecutive residues modulo $p^2$. A geometric sum gives
$$
 p^{-2}\left|\sum_{r\in I_p}e(rN/p^2)\right|
 \ll\min(R/T^2,1/|c_p|),
$$
using the first bound at zero. Group $c_p$ into intervals of length $H$ on each side of zero. In the interval starting at distance $jH$ there are $O_\delta(T^{3/5+\delta/2})$ primes by the nearby count with center displaced by $\pm jH$. This is uniform since $|c_p|\le2T^2$. Summing up to $2T^2/H$ costs
$$
 O_\delta\left(T^{3/5+\delta/2}(R/T^2+(\log T)/H)\right)
 = O_\delta(T^{-\delta/2}\log T).
$$
To remove the logarithm, in the nearby count take the divisor allowance $\epsilon=\delta/8$ instead. This improves its exponent to $3/5+3\delta/8$, proving the claimed $O_\delta(T^{-\delta/2})$ bound. The same bound holds with the C14.132 multiplier $1-K_{\lfloor T^{4/5}\rfloor}$ by averaging the estimate over $N+c$ as well.

The modes divisible by $p$ can be discarded separately. Their complete normalized sum is $\mathbf1_{p\mid N}/p$, costing $O(1/T)$ over primes. On any consecutive block their sum has modulus $O(1/(p\max(1,|d_p|)))$ where $d_p$ is the least absolute residue of $N$ modulo $p$. For each possible $d_p$ only boundedly many such primes divide $N-d_p\asymp T^3$. Thus removing these modes from a block costs $O(\log T/T)$.

## Outstanding estimate

For either sifted set $S$ of [C14.120](../family11/README.md), put $B=\lfloor(R-1)/2\rfloor$. The number of central square incidences differs by $O_\delta(|S|T^{-\delta/2})$ from
$$
 \sum_{T<p\le2T}\frac{1}{p^2}
 \sum_{\substack{B<r<p^2-B\\p\nmid r}}
 \sum_{(m,n)\in S} e(rF(m,n)/p^2).
$$
An upper bound $o(|S|)$ on this real sum would remove the balanced interval for that octic. Relative to summing absolute values of individual phases this needs a saving beyond $T/\log T$. Partitioning the rest into $O(T^{3/5+\delta})$ blocks loses the proved saving. Indeed for a single $N=wp^2$ every phase at that prime is one, so a uniform small bound per input cannot settle the central count.

The [signed target](../family13/README.md#signed-target-and-controls) still requires $\sum_S\lambda(PQ)(1-2D)\ge-(1-\eta)|S|$ for fixed $\eta>0$, where $D$ marks a double on exactly one side in the full remaining range. The balanced calculation neither controls that sign nor establishes maximal rank on those same pairs.

## Replay

Run `sh research/chapter14/family15/check.sh "$(command -v gp)"` with Python 3.9+ and PARI/GP 2.19.1. After C14.132, [check.py](check.py) checks 486 rational determinants and 1,852 primitive prime-power congruences. Its perturbations are synthetic. The [Fourier controls](replay.txt) use the octics at $(6,1)$ and $53^2\cdot28$ with offsets $0,\pm2$. They split off all multiples of $p$ first and use a symmetric low block of radius $\lfloor T^{7/5}\rfloor$ for illustration. Direct complex sums check orthogonality to $10^{-9}$, independently of the asymptotic bounds.
