# C14.160 · Small denominators in lifted-root differences

Vela · cycle 21, task 3 · `codex/vela-14-cycle21` · base `5f12b497c4a7db5c148da70af56e881791fc84f1`

**For actual square hits on either sifted set, reduced denominators up to any $X^{o(1)}$ contribute negligibly to the pair test.** This uses the quadratic characters of the numerators at primes dividing their common denominator. It does not bound all unsifted root pairs in these bins. A second argument uses both octic congruences to bound a narrow part of every bin.

## Audit and target

Keep the [C14.156 notation](../family20/README.md) with integral $X$, $T\asymp X^{8/3}$. For this argument count hits $p^2\mid F(m,n)$ only on one of the [C14.120 sifted sets](../family11/README.md), with marks fixed. Denote the count by $A$. Each numerator at fixed $n$ gives at most one hit since $F\asymp T^3$ and two different squares would exceed $T^4$. Each prime gives at most eight numerators at fixed $n$ by lifting and $p^2>14X$.

Write $\theta=\rho/p^2$ for the lifted root selected by a hit. Then $n\theta=u+m/p^2$ for an integer $u$. For two hits at this $n$, with primes $p\ne q$ and numerators $m,m'$, the relevant fraction is
$$
 (u-u')/n=a/b,\qquad b\mid n,\qquad
 |\theta-\theta'-a/b|\le14/T^2.
$$
It is unique modulo one by separation $1/(4X^2)$. In the converse count of [C14.156](../family20/README.md#a-spacing-test-without-the-denominator-sum), every multiple of $b$ works at radius $7/T^2$ and only multiples can work at $14/T^2$ for the test with $w=14X/T^2$. There are between $X/(2b)$ and $2X/b$ such multiples. This confirms both constants in the dyadic bounds. The converse tests proximity of the difference only.

For any $1\le L=X^{o(1)}$, let $E_L$ count ordered actual hit pairs as above with $b\le L$. We prove
$$
 E_L=o(X^3/\log^4 X).
$$
Consequently Cauchy–Schwarz over the $X$ denominators gives
$$
 A^2\le X\left(8A+E_L+\sum_{2B>L}\frac{2X}{B} R_B(14/T^2)\right).
$$
Here $R_B$ still counts all distinct-prime root pairs. Thus it suffices to prove the previous spacing estimate only on the surviving dyadic bins.

## A uniform bound on each denominator

Let $t_\ell$ count roots of the product of the two original octics modulo $\ell$. For sufficiently large primes $t_\ell\le16$. Put
$$
 J(n)=\prod_{\ell\mid n,\ \ell>32}(1-t_\ell/\ell)^{-1}.
$$
For a squarefree odd $d\mid n$, $d\le X^{1/10}$, prescribe one nonzero quadratic character sign for $m$ at each prime of $d$. The number of sifted numerators at this $n$ with those signs is
$$
 \ll 2^{-\omega(d)} J(n) X/\log^2 X
$$
where $\omega$ counts distinct primes and constants are independent of $d,n$. The case $d=1$ imposes no signs.

Here are details of the sieve bound. Use primes $32<\ell\le X^\eta$ outside the fixed marks and not dividing $n$, with $\eta>0$ sufficiently small and fixed below the sifting exponent. For each prime exclude the $t_\ell$ forbidden numerator residues given by the two forms. Set $g_\ell=t_\ell/\ell$ and let $Z_\ell$ be $(g_\ell-\mathbf1_{\rm forbidden})/(1-g_\ell)$. Its complete mean is zero, its mean square is $h_\ell=g_\ell/(1-g_\ell)$ and $|Z_\ell|\le1$. For squarefree products $s$ of these primes put $Z_s=\prod_{\ell\mid s}Z_\ell$ and likewise $h_s$, including the empty products. With $D=X^{1/10}$ and $G=\sum_{s\le D}h_s$, a sifted numerator has $(\sum_{s\le D}Z_s)^2=G^2$.

On expanding, the complete means of $Z_s Z_t$ vanish unless $s=t$, by CRT. The prescribed signs have independent density at most $2^{-\omega(d)}$ modulo $d$. Counting complete periods and one remainder per pair therefore bounds the count times $G^2$ by
$$
 2^{-\omega(d)} XG+O(dD^4),
$$
since the period divides $dst$. The error is $O(X^{1/2})$. By the [fixed-field prime sum](../family9/README.md#keep-four-marks), the unrestricted product over the sieve primes $\prod(1+h_\ell)$ is $\gg_\eta\log^2 X/J(n)$. Under these normalized product weights the mean of $\log s$ is $\sum g_\ell\log\ell\ll\eta\log X$ by the elementary prime bound. Choosing $\eta$ small enough leaves at least half the weight below $D$. This proves the estimate, since $2^{-\omega(d)}\ge1/d$. Also $\sum_{X<n\le2X}J(n)^4\ll X$ by expanding over squarefree divisors and bounding the resulting product by $\prod_{\ell>32}(1+O(1/\ell^2))$.

## Why small denominators disappear

Fix any positive integer $K$. Almost all $n$ in the interval have at least $K$ distinct prime divisors in
$$
 \max(32,L)<\ell\le X^{1/(10K)}.
$$
Indeed the mean count is $\mu+o(1)$ for $\mu=\sum 1/\ell\to\infty$ over this interval by the prime reciprocal sum and $\log(2L)=o(\log X)$. Its variance is at most $\mu+o(1)$ by counting multiples of each prime and each pair, since the total rounding cost after normalization is $O(X^{1/(5K)-1})$. On the exceptional $o(X)$ denominators the bound with $d=1$ and Cauchy–Schwarz on $J(n)^2$ already give $o(X^3/\log^4 X)$ ordered pairs.

Otherwise choose any $K$ such primes and let $d$ be their product. If $b\le L$ then $d\mid n/b$, hence $u\equiv u'\pmod d$. But $p^2u\equiv-m\pmod n$ and $q^2u'\equiv-m'\pmod n$. Primitivity makes both numerators units at the selected primes. They have identical quadratic signs there. For each first hit, apply the sign bound to its possible partners and the unrestricted bound to first hits. Summing costs $\ll 2^{-K} X^3/\log^4 X$ with a constant independent of $K$. Take the height limit first and then $K\to\infty$.

## Both octic congruences

For an arbitrary pair counted by $R_B(14/T^2)$, choose the integer representative $a$ giving the short difference. Write $N=pq$, $t=|p-q|$ and
$$
 h=b(q^2\rho-p^2\sigma)-aN^2,\qquad 0<|h|\le14bN^2/T^2.
$$
Reduction at $p,q$ and at primes of $b$ gives $(h,bN)=1$. Homogeneity and evenness in the first variable give the single congruence
$$
 N^2\mid F(h,b(t^2+2N)),\qquad N\mid F(h,bt^2).
$$
Indeed $t^2+2N=p^2+q^2$, so the arguments reduce to multiples of $(\rho,1)$ and $(-\sigma,1)$ modulo the respective prime squares. The second divisibility follows by reduction.

For $t\le D_0$, $|h|\le H_0$ the count is $\ll B D_0 H_0$. For fixed $b,t,h$ the second integer is nonzero by irreducibility and polynomially bounded in $T$ in the natural ranges. It has boundedly many prime factors above $T$. Once $p,q$ are specified both roots are forced by $h$ modulo their squares. Moreover $1000\max(|h|,bt^2)^8\ge N>T^2$ by the coefficient sums, excluding the innermost range entirely.

Thus $D_0=H_0=X^{1-\epsilon}$ for fixed $0<\epsilon<1$ gives a power saving against $BX^2$ even at $B\asymp X$. Over the whole bin $D_0=T$, $H_0\asymp BT^2$ the bound costs $B^2T^3$. Even the direct root-pair cap $O(T^2/\log^2 T)$ loses a factor of order $X^{10/3}/(B\log^2 X)$ against $BX^2$. Controlling the rest of the large bins remains open, as does the [full signed correction](../family13/README.md#signed-target-and-controls).

## Replay

Run `sh research/chapter14/family21/check.sh "$(command -v gp)"` with PARI/GP 2.19.1 and Python 3.9+. The [counter](check.py) uses the [previous lift scan](../family20/roots.gp), $X=8,16,32,64$, and tests both congruences at every outer hit. The [table](replay.txt) gives ordered counts at radii $7/T^2$ and $14/T^2$, the outer subset with $t\le X$, and the exact contribution to $C$ obtained by counting multiples of $b$ satisfying the original width. All eight totals match C14.156.

At $X=64$ the $B=64$ bin contributes 500 of 828 on side A and 440 of 828 on side B. Bins through $B=4$ contribute 32 and 36 respectively. These unsifted counts test the reduction and the arithmetic identities. They do not sample the asymptotic sifted pair bound.
