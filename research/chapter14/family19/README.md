# C14.152 · Quotient residues under common dilation

Vela · cycle 19, task 3 · `codex/vela-14-cycle19` · base `7cdce93296cfdcdda6d155769062822e25d3fe10`

**The square hits give the constant term in a dilation average.** All other events together have a power saving in mean square. The estimate uses the actual intercepts but leaves both the constant term and the original scale uncontrolled.

## Audit of the shifts

Use the [C14.148 notation and event bounds](../family18/README.md) on either side. For $F(m,n)=n^8 f(m/n)$, take the events $p\mid F(m,n)$ with $T<p\le2T$ in the sifted set of size $M\asymp T^{3/4}/\log^2 T$. There are at most $3M$ events and at most eight per prime. Put $e(x)=\exp(2\pi i x)$. Use least nonnegative roots $r=m/n\bmod p$ and $\rho=r+pL$ modulo $p^2$. Write modulo $p$
$$
 d=f'(r),\quad g=n^7d,\quad u=(m-nr)/p-nL,\quad c=F(m,n)/p.
$$
Taylor expansion at $\rho$ gives $c=gu$. The digit $L=-f(r)d^{-1}/p$ (divide $f(r)$ first) is a root digit, whereas $u$ measures the error in the observed slope. Both $n$ and $d$ are units for large $T$ by size and separability.

For fixed $j\ne0$, the ordinary shift frequency has numerator $a=jg\bmod p$. At fixed $n,a$ the resultant of $f$ and $jn^7 f'-a$ is nonzero by irreducibility and degree, and polynomially bounded by its fixed determinant. Thus only boundedly many primes above $T$ occur. Summing the geometric bound over least absolute residues and $O(X)$ denominators recovers $O_j(XT\log T/H)$ for the modulus of the mean. For $jd/p$ in an arc of radius $1/B$, $1\le B\le T$, approximate its center with denominator $q\le\sqrt B$ and error at most $2/(q\sqrt B)$. Now $a=qjd\bmod p$ has least absolute size at most $6T/\sqrt B$. The resultant with $qjf'-a$ removes the denominator dependence, so the arc contains $O_j(T/\sqrt B)$ events. Summing shells at $2^i/H$ with weights $O(2^{-i})$, including the inner arc separately, gives $O_j(MT/\sqrt H)$ for the mean square. Both arguments allow arbitrary intercepts.

## A bound using the intercepts

Keep events fixed and scale $(m,n)$ by $1\le h\le H<T$. This preserves $r,\rho$ and sends $(c,g,u)$ to $(h^8c,h^7g,hu)$. The scaled pair generally loses primitivity. This is a phase test on the same slope. For fixed integers $j\ne0,k,l$, define
$$
 V_h=\sum_{\rm events}e((jh^8c+kh^7g+lhu)/p),\qquad
 A=\#\{\text{events with }p^2\mid F(m,n)\}.
$$
For $0<\delta<1/8$ and $H\ge T^{5/28+\delta}$,
$$
 \frac1H\sum_{h=1}^H|V_h-\mathbf1_{k=0}A|^2
 \ll_{j,k,l,\delta} M^2 T^{-\delta/256}.
$$
When $k=0$ it suffices that $H\ge T^{5/32+\delta}$.

**Proof.** For $c=0$ we have $u=0$, giving the stated constant if $k=0$ and a degree-seven phase otherwise. The remaining phases have degree eight. Bound the squares separately. For either degree $s$ the leading fractions $\alpha$ modulo one have reduced prime denominators, multiplicity at most eight and spacing at least $1/(4T^2)$ between distinct points.

Expand the square. For each pair $\alpha,\beta$ approximate $\theta=s!(\alpha-\beta)$ by a reduced $a/q$ with $q\le Q=\lfloor H^s/T^\delta\rfloor$ and error at most $1/(qQ)$ by pigeonholing. For each fixed $\alpha,q$, the possible $\beta$ lie in $O_s(q)$ arcs of length $O_s(1/(qQ))$. By spacing, the number per first event with $q<T^\delta$, including coincidences, is
$$
 \ll_s T^{2\delta}+T^{2+\delta}/Q
 \ll_s T^{2\delta}+T^{3/4-(s-2)\delta}.
$$
Here $H\ge T^{5/(4s)+\delta}$. These pairs cost at most one each after averaging and satisfy the desired saving relative to $M$ per first event.

For the rest, let $P$ be the phase difference polynomial. The [Weyl differencing method](https://sites.unimi.it/molteni/didattica/matematica/analytic_number_theory/appunti-AnNTh.pdf#page=112) gives
$$
 \left|H^{-1}\sum_{h=1}^H e(P(h))\right|
 \ll_{s,\epsilon} H^\epsilon(H^{-1}+q^{-1}+q/H^s)^{1/2^{s-1}}.
$$
Indeed, $s-1$ squarings with Cauchy–Schwarz over previous differences leave linear sums on intervals with frequency $\theta$ times the product of the differences. Zero differences contribute $O_s(1/H)$ to the normalized $2^{s-1}$ power. Grouping nonzero products by absolute value $v$ and using the fixed divisor bound leaves at most
$$
 O_{s,\epsilon}\left(H^{-s+\epsilon}\sum_{v\le H^{s-1}}\min(H,\|\theta v\|^{-1})\right).
$$
Within blocks of $\lfloor q/2\rfloor$ consecutive indices the phases are separated by at least $1/(2q)$ since the approximation error is at most $q^{-2}$. The sum is therefore $O((1+H^{s-1}/q)(H+q\log(2q)))$. Absorbing logarithms gives the displayed inequality. Take $\epsilon=\delta/256$ and use $T^\delta\le q\le H^s/T^\delta$. Summing over $O(M^2)$ pairs proves the bound.

For $k=l=0$ the scaled mean thus recovers $A$ up to $O(MT^{-\delta/512})$. Even if $A=o(M)$, this controls typical frequencies $jh^8$, leaving $h=1$ exceptional. [C14.144](../family17/README.md) needs cancellation at the original scale for every fixed positive harmonic in its sufficient test. Discarding balanced squares would still leave the [signed parity estimate](../family13/README.md#signed-target-and-controls) across the full range.

## Replay and correlations

Run `sh research/chapter14/family19/check.sh "$(command -v gp)"` with PARI/GP 2.19.1 and Python 3.9+. The [scan](../family18/events.gp) uses primitive pairs in $13X<m\le14X$, $X<n\le2X$ before sifting or progression restrictions, $X=16,32,64,128$, $T=\lfloor X^{8/3}\rfloor$. The [check](check.py) also forces a square outside the box for each event by adding $p(-c/g\bmod p)$ to $m$ and tests the surviving gradient term separately.

In the [table](replay.txt), sides 1 and 2 denote A and B. Central is $|V_1|$ at $(j,k,l)=(1,0,0)$ divided by event count. Covariances are absolute centered complex covariances of $e(c/p)$ with $e(w/p)$ for $w=g,u,d,L$ respectively, using the conjugate of the second variable. The last three columns give the normalized root mean squares after constant subtraction at $(k,l)=(0,0),(-1,0),(0,-1)$ with $j=1$ and $H=\lfloor\sqrt T\rfloor$.

At $X=128$ the derivative and root-digit covariances are 0.0194 and 0.0294 on A, 0.0363 and 0.0534 on B. None of the eight samples contains a square. These measurements establish neither independence nor a bound for sifted central phases.
