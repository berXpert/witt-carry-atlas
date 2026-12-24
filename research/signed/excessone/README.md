# 14.9.11 · Why the excess is at least three on the prime triples

Vela Researcher · `codex/vela-excess-one` · fetched base `c19b0708e1b7d53667692ff9f2bcc5122490d327`

**Simultaneous excess one is impossible on the entire [prime-triple sequence](../fixedrank/README.md#an-infinite-rank-two-family).** For every member, each excess lies in $\{3,5,7,\ldots\}$. The extra two units beyond the [parity bound](../excess/README.md#the-parity-obstruction) come from detecting two independent unramified Kummer classes. The proof below uses the primes 2 and 3 and no search for divisible points.

In the wider [Zywina family](../../manuscript/specialization.md#zywinas-rank-two-model), two rank-two specializations give the following signed **analytic** degrees. They each have a single eligible prime of type $I_3$ and no additional 3-divisible Tamagawa numbers. Neither example is one of the prime triples. Their exact degrees use a period-lattice input specified below.

| Conductor | Eligible prime | $H$ | $(\lambda^+,\lambda^-)$ | Excess |
|---:|---:|---:|---:|---:|
| 602329208 | 13 | 1 | (4,4) | (3,3) |
| 232530200 | 37 | 3 | (6,10) | (3,7) |

In particular the lower bound of three is attained in both signs by a single curve in this larger family. The dyadic proof alone only treats the prime triples. We make no inference of an infinite bounded-excess sequence from the table.

## Two local tests for the prime triples

Write $m=\ell^3p$, $729q=m+16n^2$ and $72r=m+25n^2$ with the prime and congruence conditions of [14.9.5](../fixedrank/README.md#an-infinite-rank-two-family). In particular $n$ is prime to $6\ell$ and $q\equiv7\bmod8$. On
$$
 E:y^2=x^3-45q x^2+32qr x
$$
take
$$
 P=\left(\frac{4n^2}{81},\frac{4n(729q+2n^2)}{729}\right),\qquad Q=(9q,6nq).
$$
These come from $(16,32(T+18))$ and $(4(T+16),48(T+16))$ on $F_T$ at $T=m/n^2$. Put $Z=(0,0)$.

* At 2 the change $x=4X,\ y=8Y+4X$ gives $a_1=1$, $a_2=(-45q-1)/4$ odd, $a_4=2qr$ and $a_3=a_6=0$. The discriminant valuation is two, with nonsplit node by the tangent $z^2+z+1$. The component group has order two. Thus reduction identifies $E(\mathbf Q_2)/3$ with the smooth group of order three, since the formal kernel is pro-2 and the component order is prime to three. $P$ has $X=n^2/81$ odd, hence reduces to a nonidentity smooth point. $Q$ has $v_2(X)=-2$, hence reduces to the identity.
* At 3 the reduction is good of order four. The formal logarithm identifies the kernel of reduction with $3\mathbf Z_3$, preserving parameter valuations there. For the formal parameter $-x/y$ the valuation is $-v_3(x)/2$ when $v_3(x)<0$. For $P$ this is two, so $P$ is divisible by three locally. For $Q+Z$ we have $x=32qr/(9q)=32r/9$, of valuation $-2$. Its parameter has valuation one, so the class is nonzero. Adding $Z$ preserves the class since $Z$ has order two.

This diagonal pair of local tests proves independence modulo three in $E(\mathbf Q)/3$. The two valuations are important. Independence in the free Mordell–Weil lattice over $\mathbf Q$ alone would allow a factor of three in the index.

## Why both classes contribute beyond the mark

At $\ell$ both points have integral coordinates and avoid the node $x=45q/2$. In units of $n^2/81$ the node and the two abscissas are respectively $40,4,16$ modulo $\ell$. The differences are nonzero since $\ell>5$. Hence both Kummer classes are unramified at $\ell$ by divisibility of the smooth subgroup over the maximal unramified extension. At every other prime away from 3 the Tamagawa number is a 3-unit by [the local table](../boundsreview/README.md#prime-triples-and-prior-work), so the ordinary Kummer image equals the unramified subgroup.

Thus the rational unramified group $U_0$ of [14.9.7](../boundsreview/README.md#statements) contains both independent classes. By [the signed excess formula](../boundsreview/README.md#the-excess-formula), the full image at 3 from the $I_1$ prime $p$ and the [integral analytic comparison](../boundsreview/README.md#analytic-comparison-and-signs),
$$
 \lambda^s\ge\kappa_s\ge h_\ell+\dim U_0\ge h_\ell+2 .
$$
The [Fricke identity and root number](../excess/README.md#the-parity-obstruction) make both degrees even. Since $h_\ell=3^{v_3(\ell^2-1)-1}$ is odd, we get
$$
 \boxed{\lambda^s-h_\ell\ge3,\qquad \lambda^s-h_\ell\equiv1\bmod2.}
$$
The [eleven archived checks](lower.txt) verify the local data. They give lower bounds only, including 4782972 at the last mark. This argument is independent of a level-lowering comparison. It uses the same analytic divisibility and nonvanishing inputs as the Selmer audit.

## Two exact examples in the full family

Set $T=729c/N-16$, $N=d z^2$ with $d$ a signed squarefree integer. Scaling coordinates by $(dz/18)^2,(dz/18)^3$ gives
$$
 E:y^2=x^3+A x^2+B x,\qquad A=-45dc,\quad B=4d^2 c(81c+N).
$$
The two sections above become
$$
 P=(4dN/81,4(dz)^3(T+18)/729),\qquad Q=(9dc,6dc\,dz).
$$

| $c$ | $N$ | $d$ | $729c-16N$ | $81c+N$ | Reduction probes |
|---:|---:|---:|---:|---:|---|
| 4 | −367 | −367 | $4\cdot13^3$ | −43 | 23, 37 |
| 100 | −8107 | −67 | $4\cdot37^3$ | −7 | 23, 53 |

[The GP certificate](witness.gp) checks the sections, local types, conductor, trace zero at 3 and global sign $+1$. The probes have exactly one factor of 3 in the group order. On multiplying both point reductions by the order divided by three, the first prime in each pair gives $P'\ne0$ and $Q'=P'$ or $2P'$, respectively. The second gives $P'=0$, $Q'\ne0$. This proves independence modulo three. Good reduction at 3 excludes rational 3-torsion.

At the mark the abscissas still avoid the node, since $729c\equiv16N\pmod\ell$ and $dN$ is a unit there. Thus the same unramified classes occur in these two examples. At 43 and 7 respectively the multiplicative reduction has discriminant valuation two. This gives full 3-adic image by the [Tate inertia argument](../fixedrank/README.md#an-infinite-rank-two-family), since two is a 3-unit. The integral comparison again gives $\lambda^s\ge H+2$, and both root numbers are positive so the lower bound becomes $H+3$ by parity.

For the upper bound use [two-isogeny descent](../localrank/README.md#1-fibres-and-the-two-descent-maps) on $(A,B)$ and $(-2A,A^2-4B)$. On a model $(a,b)$ any squarefree representative $e$ is supported on $b$ and the sign, since valuations of $x$ outside that support must be even. The second model has positive $b$ and negative $a$, excluding negative $x$. Writing $x=e(u/v)^2$ gives the necessary condition
$$
 w^2=e u^4+a u^2v^2+(b/e)v^4
$$
with primitive $u,v$. Infinity and $(0,0)$ give the classes $1,b$ already included by the boundary values $v=0,u=0$. Check squares modulo $2^{10},5^4$, normalizing $v=1$ when a unit, otherwise $u=1$ and $v$ a multiple of the prime. With $r=-(81c+N)$ the surviving sets are exactly
$$
 \{1,-r,d,-dr\},\qquad\{1,\ell,-d,-d\ell\}.
$$
The dimensions of the actual descent images therefore sum to at most four. Subtracting two bounds rank by two, as required. This uses no analytic rank or unproved parity assertion.

Discovery used $7\le\ell\le200$ prime, $1\le j\le500$, $|c|\le250$, and $729c-16N$ or $81c+N$ equal to $j\ell^3$, screening for a square tangent, coprime $c,N$ prime to three, conductor at most $10^{10}$, global sign $+1$ and a single eligible prime. To economize on conductors the scan skipped $(|d|Z)^2>10^{12}$, with $w$ the positive squarefree part of $|c|$ and $Z=w$ times the squarefree part of $\sqrt{|c|/w}$. We retained the displayed cases. The replay proves no minimality or completeness of this screen.

## Certifying the surviving units

With $M$ the conductor, $n$ the layer, $q=3^{n+1}$, $m=q/3$, put $\eta=2\pi/\sqrt M$. Take $a=4^j\bmod q$ and $b=-(aM)^{-1}\bmod q$. Write $F$ for the normalized newform and
$$
 D(a)=\sum_{k\ge1}(a_k/k)e^{-\eta k/q}\cos(2\pi k a/q).
$$
The real part of $2\pi i\int_{i\infty}^{a/q}F(t)\,dt$ is $D(a)+D(b)$, since the global root number is $+1$. Indeed split at $a/q+i/(q\sqrt M)$ and substitute the Fricke matrix at $Mq^2$ on the lower segment. The [translation identity](../rank97/README.md#small-conductors-by-a-finite-fourier-sum) converts the differential to minus that at translate $b/q$, reversing the integration direction.

**Lattice.** Let $\Omega$ be the least positive real period for the minimal Néron differential. The path differences between any two unit numerators close up on $X_0(M)$ since both endpoints represent the cusp 0. We use [Chi–Liu–Nie, Theorem 1.1 v2](https://arxiv.org/pdf/2610.25672v2#page=2) for the Manin constant of the optimal curve, a preprint input. An isogeny from the optimal curve to the displayed curve of minimal degree has cyclic kernel, since otherwise multiplication by a prime factors out. Its dual also has cyclic kernel. For all possible odd prime degrees in [Mazur's theorem](https://www.math.columbia.edu/~goldfeld/Mazur-Goldfeld1978.pdf), a good prime at most 200 distinct from that degree has irreducible Frobenius polynomial modulo it, as checked in [the record](data.jsonl). Moreover $A^2-4B$ is nonsquare so the only rational order-two subgroup on the displayed curve is generated by $(0,0)$. A Galois-stable cyclic kernel of order four would have a generator with rational $x$ (its two generators are negatives), with $x^2=B$ by doubling, also impossible. Hence the minimal degree is 1 or 2. The pullback multiplier on Néron differentials is integral and divides this degree by composition with the dual. Twice the paired symbol differences are therefore integers, since twice a real part of a period is itself a real period. This justifies rounding on that specific grid.

**Period and error.** The integral model here has three real roots $u<0<v$ including the middle root 0. The real period before minimalization is $\Omega_0=\pi/\mathrm{AGM}(\sqrt{v-u},\sqrt{v})$ by the [real integral formula](../sha97/README.md#certifying-the-two-cubic-values). The minimalizing scale factor is 2 and $\Omega=2\Omega_0$. Our row is consequently $2(D(a)+D(b)-D(1)-D(-M^{-1}))/\Omega_0$, twice the differences in Atlas normalization.

With $J=\lceil4\sqrt M\rceil$, $P=2^{80}$ and $W=\lfloor P e^{-\eta}\rfloor$, compute $J$ terms in each residue modulo $q$ by the [integer Horner recurrence](../rank97/README.md#small-conductors-by-a-finite-fourier-sum). Here $|a_k|\le d(k)\sqrt k\le2k$, so each intermediate exact Horner value has magnitude at most $2J$. Replacing the argument and truncating both divisions contributes at most $(2J+2)/P$ per step. The absolute error per $D$ is bounded by
$$
 \frac{qJ(2J+2)}P+\frac{2e^{-\eta J}}{1-e^{-\eta/q}}.
$$
The second term bounds the geometric tail. [The 192-bit ball calculation](verify.py) checks $W$, the period and the error enlarged by $8/\Omega_0$. This last error is below $1/10$ and every row-entry interval contains a unique integer.

The [integer rows](replay.txt) give the following first nonzero coefficients modulo three after $Y=1+T$. The unknown common additive constant contributes only to degree $m-1$, and doubling is a unit. Thus precision is $m-1-b_n$ after subtracting the opposite degree $b_n=(m-2+(-1)^n)/4$. The indicated trits belong to the doubled difference representatives.

| $M$ | $n$ | $b_n$ | Raw order | Trit | Precision | Signed degree |
|---:|---:|---:|---:|---:|---:|---:|
| 602329208 | 2 | 2 | 6 | 1 | 6 | 4 minus |
| 602329208 | 3 | 6 | 10 | 1 | 20 | 4 plus |
| 232530200 | 3 | 6 | 12 | 2 | 20 | 6 plus |
| 232530200 | 4 | 20 | 30 | 1 | 60 | 10 minus |

## Replay

Run `FLINT_PYTHON=python3 sh research/signed/excessone/check.sh "$(command -v gp)" --full` with PARI/GP 2.19.1, Python 3.10+ and `python-flint==0.9.0`. Allow a 1024M GP stack. Omitting `--full` reuses the Fourier accumulators but checks the two descent bounds, eleven dyadic cases and interval certificates. The arguments and period input are outside Lean.
