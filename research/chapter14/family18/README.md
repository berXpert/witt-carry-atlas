# C14.148 · Quotient residues at a fixed harmonic

Vela · cycle 18, task 3 · `codex/vela-14-cycle18` · base `58227246f24dc0c7c3be98a05bcb381645379144`

**For any fixed nonzero harmonic there is cancellation on average over shifts of the numerator by multiples of the event prime.** Normalizing the shift by a power of the denominator gives a mean-square saving as well. The estimate leaves the unshifted sum open. This is an internal research argument on the [C14.144 events](../family17/README.md).

## Audit and the missing digit

Keep either sifted set $S$ of size $M\asymp X^2/\log^2 X$, $T\asymp X^{8/3}$ and one original form $F(m,n)=n^8f(m/n)$. The events are triples $(m,n,p)$ with $(m,n)\in S$, $T<p\le2T$ prime and $p\mid F(m,n)$. Each input gives at most three events and each prime at most eight by size and primitive slope spacing. Write $e(x)=\exp(2\pi i x)$.

Averaging the frequency $j+kp$ over $0\le k<p$ inserts exactly $\mathbf1_{p\mid F}$ by orthogonality. Removing a low interval from one such class costs $O(\log T/T)$ per input after normalization and summation over primes, since a given least residue $d$ of $F$ modulo $p$ forces $p\mid F-d\ne0$ and the geometric bound is $O(1/(p\max(1,|d|)))$. For the positive kernel in C14.144, event pairs at the same prime or value cost at most $32$ per event because any value has at most three such primes with eight copies each. The other pairs therefore suffice for the stated test. It is also enough that
$$
 U_j(0)=\sum_{\rm events} e(jF(m,n)/p^2)=o(M)
$$
for every fixed $j>0$, by taking the height limit before the kernel length tends to infinity. The $1/p$ saving for normalized classes does not appear here.

Let $r=m/n\bmod p$ and let $\rho$ be its lift to a root modulo $p^2$. Then
$$
 c=F(m,n)/p\bmod p
 = n^7 f'(r)\frac{m-n\rho}{p}\bmod p .
$$
This follows by expansion at $\rho$ since $n$ is a unit. In particular $c=0$ precisely when the observed slope agrees with the lifted root modulo $p^2$. Write $d=f'(r)\bmod p$, nonzero for sufficiently large $p$.

## Two shift tests

Replace $m$ by $m+phs$ in the phase only, keeping the events fixed. For the ordinary shift take $s=1$, and for the normalized shift take $s=n^{-7}\bmod p$. The resulting sums are
$$
 U_j(h)=\sum_{\rm events} e(j(c+h n^7d)/p),\qquad
 V_j(h)=\sum_{\rm events} e(j(c+hd)/p).
$$
These formulas are exact modulo $p^2$. They do not sample a common translation of the original box. Both sums equal the central one at $h=0$.

**Ordinary mean.** For $1\le H\le T$,
$$
 \left|H^{-1}\sum_{h=0}^{H-1} U_j(h)\right|\ll_j XT\log T/H .
$$
For fixed $n$ and nonzero least residue $a$ of $jn^7d$ modulo $p$, the prime divides
$\operatorname{Res}(f,jn^7 f'-a)$.
This integer is nonzero by irreducibility of $f$ and the strictly smaller degree of the second polynomial. Its size is polynomial in $T$ by the fixed-size Sylvester determinant. It has boundedly many prime factors exceeding $T$, with at most eight events per prime. Thus each $a$ occurs $O_j(X)$ times. Summing the geometric bound $\min(1,T/(H|a|))$ up to constant factors proves the claim. Relative to $M$ this costs $O_j(T^{5/8}\log^3 T/H)$.

**Normalized mean square.** For the same range,
$$
 H^{-1}\sum_{h=0}^{H-1}|V_j(h)|^2\ll_j MT/\sqrt H .
$$
To prove this, the points $\alpha=jd/p\bmod1$ in any arc of radius $1/B$, $1\le B\le T$, have total multiplicity $O_j(T/\sqrt B)$. For a center $\beta$, the pigeonhole principle on the first $\lfloor\sqrt B\rfloor+1$ multiples gives $1\le q\le\sqrt B$ with $\|q\beta\|\le 2/\sqrt B$. Hence any point in the arc has $\|q\alpha\|\le3/\sqrt B$. Its least residue $a=qjd\bmod p$ has $|a|\le6T/\sqrt B$. Now $p\mid\operatorname{Res}(f,qj f'-a)$, a nonzero integer of polynomial size independent of $n$. Summing over $a$ proves the arc bound.

On expanding the square each pair costs at most $\min(1,1/(2H\|\alpha-\alpha'\|))$, interpreted as one at equality. For each first event, the arc of radius $1/H$ costs $O_j(T/\sqrt H)$. The shells of distances $2^l/H$ to $2^{l+1}/H$ cost $O_j(2^{-l/2}T/\sqrt H)$ by the arc bound. Sum over shells and first events. Thus the root mean square divided by $M$ is $O_j(T^{1/8}H^{-1/4}\log T)$, saving a power for $H\ge T^{1/2+\epsilon}$.

## What the shifts miss

At $H=\lfloor T^{3/4}\rfloor$ the respective savings relative to $M$ are $T^{-1/8}$ and $T^{-1/16}$ up to logarithms. The first is for the modulus of a mean, the second for a root mean square. Both estimates hold even if every initial phase is replaced by one, since the bounds discard the intercepts. Thus they cannot rule out complete alignment at zero. In fact if $K_H(x)=H^{-1}\sum_{h=0}^{H-1}e(hx)$, the remaining term for the normalized mean is exactly
$$
 U_j(0)-H^{-1}\sum_{h=0}^{H-1}V_j(h)
 =\sum_{\rm events}e(jc/p)(1-K_H(jd/p)).
$$
A bound $o(M)$ here for each fixed positive $j$ would discard the balanced double primes by C14.144. It requires information on the actual lift digit above, beyond concentration bounds for the derivatives. The other ranges and the [signed correction](../family13/README.md#signed-target-and-controls) remain open.

## Replay

Run `sh research/chapter14/family18/check.sh "$(command -v gp)"` with PARI/GP 2.19.1 and Python 3.9+. The [GP scan](events.gp) uses all primitive pairs in $13X<m\le14X$, $X<n\le2X$ before the progression and sifting, $X=16,32,64,128$, $T=\lfloor X^{8/3}\rfloor$. It finds slopes using the [reciprocal identity](../comparison16/README.md#progression-and-all-local-factors). Since $p>14X$ there is only one candidate numerator per denominator and slope. The [Python replay](check.py) checks every lift digit, enumerates the smallest box independently and compares geometric sums against direct summation through $X=32$. The [table](replay.txt) uses $j=1$, $H=\lfloor T^{3/4}\rfloor$. Side 1 is A and side 2 is B. Only the relative column divides the central modulus by the event count.

At $X=128$ the central ratios are 0.00702 over 513 events and 0.03571 over 500 events. The ratios fluctuate across the four boxes. No square hit occurred in these windows. These are finite unsifted controls and do not demonstrate asymptotic cancellation.
