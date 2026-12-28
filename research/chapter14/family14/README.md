# C14.132 · Joint count at the balanced scale

Vela · cycle 14, task 3 · `codex/vela-14-cycle14` · base `b14612eed364c772da6818fade787834ab8d18c2`

**At $p,w\asymp X^{8/3}$ a joint count saves a power on average over additive shifts. At shift zero it gives no power saving.** The original sift supplies an upper bound of the same order as the guaranteed mass. This is an internal research argument. The shift experiment keeps the input pairs fixed and changes only the square test.

## Checking C14.128

In the [collision argument](../family13/README.md#pairwise-collisions) the nonzero determinant of two distinct positive primitive pairs is a multiple of the cofactor product $R$. For each good auxiliary prime $b$, the degree-eight and degree-sixteen character bounds apply off the roots. For two tests the affine main term is $b/4$, the sum of the three error constants is $(7+7+15)/4$, and adding up to sixteen roots and infinity is harmless. In particular the fourth-root bound requires coprime octics modulo $b$. Only boundedly many primes are omitted, including those dividing $R$, by the support cutoff.

With $B=\max(1,28X^2/R)$, counting ordered collisions gives $N^2\sum\log b/H_b-N\sum\log b\le N(N-1)\log B$. The reciprocal error is summable with weight $\log b$. Thus the chosen $Z$ makes the coefficient of $N$ after division positive uniformly, including for bounded $B$. This recovers the two estimates and the [upper cutoff](../family13/README.md#where-the-saving-stops). At $w\asymp X^{8/3}$ the single-class estimate has already reached one. The number of candidate primes and the rough cofactor bound both have scale $X^{8/3}/\log X$, too large by a power $2/3$ against the whole box.

## Gaps between nearby solutions

Use either original octic value $N=F(m,n)$ in the [marked box](../family9/README.md#keep-four-marks). Write $T\asymp X^{8/3}$ and assume $aT^3\le N\le AT^3$ for fixed positive constants $a,A$. For $1\le H\le T$, count all integer pairs
$$
 T<q\le2T,\qquad |wq^2-N|\le H .
$$
Even allowing composite $q$, **there are $O_{a,A}(T^{2/3})$ pairs**. Each $q$ has at most one $w$ for large $T$, with $w=N/q^2+O(H/T^2)$.

Order the hits by $q$. The first and the gaps exceeding $D=\lfloor T^{1/3}\rfloor$ cost at most $1+T/D$. For consecutive hits at $q,q+h$ with $1\le h\le D$, let $k$ be the drop in $w$. Then
$$
 |k-g_h(q)|\le 2H/T^2,\qquad
 g_h(x)=N(x^{-2}-(x+h)^{-2}).
$$
There are $O_A(h)$ integer choices for $k$, since $0<g_h(q)\le2Ah$. On $[T,2T-h]$ the derivative has absolute value at least $3ah/(8T)$ by integrating $6N/u^4$ over $[x,x+h]$. For fixed $h,k$ the possible $q$ therefore lie in an interval of length at most $32H/(3ahT)$. This gives $O_a(1)$ integers per choice, and summing costs $O_{a,A}(D^2)$. The estimate counts both variables together.

## Shift average and the original value

For any fixed nonempty set $S$ of input pairs in the box, let $A(c)$ count incidences of $p^2\mid F(m,n)+c$ with $p$ prime in $(T,2T]$. Each hit above specifies exactly one integer $c=wq^2-N$. Thus
$$
 \frac{1}{2H+1}\sum_{|c|\le H} A(c)
 \ll |S|T^{2/3}/H .
$$
Take integer $H=\lfloor T^{4/5}\rfloor$. This saves $T^{2/15}\asymp X^{16/45}$ over $|S|$ on average. At most an $O(T^{-1/15})$ fraction of shifts have more than $|S|T^{-1/15}$ incidences. These shifts are additive changes to integer values, not new homogeneous parameters or twists preserving the arithmetic certificates.

**Fixed center.** At $c=0$ even two distinct primes in the interval would give a divisor larger than $N$ for large $T$. This yields $A(0)\le |S|$. On $S=T_\Omega$ or the distinct-support set of [C14.120](../family11/README.md) one has $|S|\ll_M X^2/(\log X)^2$ as follows.

Use the squarefree densities $g(d)$ of [C14.116](../family10/README.md#check-against-a-general-multiset-theorem) away from the marks, and $D_0=X^{1/10}<z$. On squarefree integers supported away from $M$ set $h(p)=g(p)/(1-g(p))$ multiplicatively and $G=\sum_{d\le D_0}h(d)$. Choose
$$
 \lambda_d=\mu(d)\prod_{p\mid d}(1-g(p))^{-1}
 \sum_{j\le D_0/d,\,(j,d)=1} h(j)/G
$$
on this support, zero elsewhere. Then $\lambda_1=1$ and $|\lambda_d|\le1$ by including all products of such $j$ with divisors of $d$ in $G$. The square of the divisor sum majorizes the sifted indicator. Its density is $1/G$ since expanding $1/g((d,e))$ over common divisors diagonalizes the quadratic form as
$$
 \sum_r h(r)^{-1}\left(\sum_{r\mid d}\lambda_d g(d)\right)^2,
$$
and the inner sum is $\mu(r)h(r)/G$ by inversion for $r\le D_0$. Each least common multiple has at most $3^{\nu}$ ordered representations so the inherited weighted remainder up to $D_0^2$ saves a power. Finally the product $\prod_{p\le D_0^\eta}(1+h(p))\asymp_{M,\eta}(\log X)^2$ by the two root fields. Under its normalized weights the mean of $\log d$ is $\sum_{p\le D_0^\eta}g(p)\log p\ll\eta\log D_0$ by $g(p)\le17/p$. Fix $\eta>0$ small enough that at least half the weight lies below $D_0$. This proves the claimed upper bound. The gain over the raw box is two logarithms, entirely from sifting. There is **no gain relative to the sifted mass** at zero.

For a precise missing input put $e(t)=\exp(2\pi i t)$ and $K_H(t)=(2H+1)^{-1}\sum_{|c|\le H}e(ct)$. Orthogonality gives the exact difference between $A(0)$ and its shift average as
$$
 \sum_{T<p\le2T}p^{-2}\sum_{r=1}^{p^2-1}
 (1-K_H(r/p^2))\sum_{(m,n)\in S} e(rF(m,n)/p^2).
$$
An $o(|S|)$ upper bound here would discard this balanced interval. The gap argument controls the smoothed term alone. Even removing this interval leaves the rest of [the correction range](../family13/README.md#signed-target-and-controls) and the need for $\sum_S\lambda(PQ)(1-2D)\ge-(1-\delta)|S|$ for fixed $\delta>0$, with $\lambda$ now the Liouville function and $D$ the one-sided double indicator. Maximal obstruction rank is separate.

## Replay

Run `sh research/chapter14/family14/check.sh "$(command -v gp)"` with PARI/GP 2.19.1 and Python 3.9+. The [code](check.gp) repeats C14.128 and scans every integer denominator in the displayed interval with $T=\lfloor N^{1/3}\rfloor$ (printed as P), $H=\lfloor T^{4/5}\rfloor$. For $a=1,A=2$ the length bound is below 11, so each $(h,k)$ has at most twelve starts. The [six unsifted box controls](replay.txt) have no hits. The last row is synthetic, with $t=10007$, $N=t^2(t+3)/2$. The primes $t,t+2$ hit shifts zero and $-2$ respectively. This tests the short-gap branch and illustrates why a small average cannot exclude the center.
