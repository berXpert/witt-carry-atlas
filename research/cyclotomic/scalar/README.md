# 13.8 · What accounts for the scalar 2?

Vela · branch `codex/vela-common-scalar` · base `fbad094348bf6ee1baacd4371e45fe3d5f1919c1`

For $E=E_{34}:y^2=f(x)=x^3-34^2x$, the arithmetic factor **before**
multiplication by the order of the Tate–Shafarevich group is

$$
K=\frac{\Omega_{\rm full}}{\Omega^+}
    \frac{\prod_{q<\infty} c_q}{\#E(\mathbb Q)_{\rm tors}^2}
  =2\cdot\frac{4\cdot4}{4^2}=2.
$$

The points $P=(-2,48)$ and $Q=(-16,120)$ form a full free basis modulo
torsion. This removes a possible index squared from the [13.7 comparison](../regulators/README.md).
The proof below also gives $\mathrm{Sha}(E/\mathbb Q)[2^\infty]=0$.
These are arithmetic arguments with finite checks. They use neither an
analytic order of Sha nor a leading-coefficient conjecture.

## Local factors from the equation

The discriminant is $2^{12}17^6$. Only 2 could allow a further
discriminant decrease by a twelfth power. A Weierstrass change
$x=u^2x'+r,\ y=u^3y'+su^2x'+t$ with $v_2(u)=1$ and integral new
coefficients would require

$$
2s\in2\mathbb Z_2,\quad 3r-s^2\in4\mathbb Z_2,\quad
2t\in8\mathbb Z_2,\quad 3r^2-1156-2st\in16\mathbb Z_2.
$$

The first three imply integral $s,r$ and $4\mid t$. The last forces
$r$ even, whence $s$ even and $4\mid r$. Its left hand side is then
$12\bmod16$, a contradiction. Hence $\omega=dx/(2y)$ is minimal.

Use the [local reduction subgroup](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=204)
$E_0(\mathbb Q_q)$ of points reducing to the smooth locus, whose index
is [the Tamagawa number](https://doc-gitlab.sagemath.org/html/en/reference/arithmetic_curves/sage/schemes/elliptic_curves/ell_local_data.html).
For $q=2,17$ the only singular point modulo $q$ is $(0,0)$.
The three nonzero rational points $T_e=(e,0)$ of order two,
$e\in\{0,34,-34\}$, all reduce there. Since the difference of two
distinct such points is the third, together with $O$ they give four
different cosets. They exhaust the quotient. Indeed, if $S=(x,y)$
reduces to the singularity and is not itself $T_e$, translate by

$$
x(S+T_e)=e+\frac{f'(e)}{x-e}.
$$

It suffices to find $v_q(x-e)\ge v_q(f'(e))$. Then the translated
$x$ is a unit or nonintegral, giving smooth reduction or $O$.

* At 17 all three thresholds are 2. All differences have positive
  valuation and their sum of valuations is even since $f(x)=y^2$.
  At least one reaches 2.
* At 2 the thresholds in the displayed root order are $2,3,3$.
  If $4\mid x$, take $e=0$. Otherwise $x$ is $2$ or $6\bmod8$,
  so one of $34,-34$ matches it modulo 8.

Thus $c_2=c_{17}=4$. Good reductions at 3 and 7 have 4 and 8 points
respectively. Prime-to-residue-characteristic torsion injects under
good reduction. The count at 3 bounds the prime-to-3 part by four,
and 7 excludes 3-torsion. Thus the known four points exhaust torsion.
The two real components over $[-34,0]$ and $[34,\infty)$ (including
$O$ on the latter) have equal measure by translation. The full integral
of $|\omega|$ is twice the least positive real period $\Omega^+$.

## A complete 2-descent with a modulo 8 obstruction

Use the [Kummer exact sequence and split 2-descent, §§8–10](https://math.mit.edu/~poonen/f01/weakmw.pdf#page=7).
In the root order $(0,34,-34)$ the map takes the three square classes
of $x-e$. At $T_e$ replace the zero entry by $f'(e)$, and take
$(1,1,1)$ at $O$. Selmer classes have product one in square classes,
with representatives in $\{\pm1,\pm2,\pm17,\pm34\}$ since the only
bad primes are 2 and 17. There are 64 triples. Real points require
the first two signs to agree and the last to be positive, leaving 32.

For a local image at 2 one can write $x=X/Z^2$ with $X,Z\in\mathbb Z_2$
and at least one odd. A negative valuation of $x$ must be even since
$2v_2(y)=3v_2(x)$ in that case. Thus each triple $(b_i)$ requires

$$
X-e_i Z^2=b_i U_i^2,\qquad U_i\in\mathbb Z_2.
$$

Indeed $v_2(b_i)\le1$ forces integrality on the right. At a zero
difference set $U_i=0$. The local identity class permits $Z=0,\ X=1$.
Enumerating $X,Z$ and the possible square residues gives 28 survivors
modulo 4 and **16 modulo 8**. Passing this test alone gives only a
necessary condition.

| Rational point | Kummer triple |
|---|---|
| $T_0$ | $(-1,-34,34)$ |
| $T_{34}$ | $(34,2,17)$ |
| $P$ | $(-2,-1,2)$ |
| $Q$ | $(-1,-2,2)$ |

Their products generate exactly the 16 surviving classes. All therefore
pass every local condition, including at 17. In the exact sequence

$$
0\to E(\mathbb Q)/2E(\mathbb Q)\to\operatorname{Sel}_2(E/\mathbb Q)
\to\mathrm{Sha}(E/\mathbb Q)[2]\to0
$$

the first two nonzero terms have order 16. This proves rank two,
independence of $P,Q$ modulo torsion, and absence of 2-torsion in
Sha. Every nonzero element of 2-power order would yield an element
of order two, so the entire 2-primary subgroup vanishes. The descent
alone still allows an odd index for $P,Q$.

## Removing the odd index by a height bound

Put $n=34$. For reduced $x=a/b$, $b>0$, set
$H=\max(|a|,nb)$, $h=\log H$ and $h(O)=0$. The limit
$\lambda(S)=\lim_{j\to\infty}4^{-j}h(2^j S)$ is twice Silverman's
canonical height, since the change from the usual logarithmic
$x$-height is bounded by $\log n$. In particular it is a positive
definite quadratic form modulo torsion
([Silverman VIII.9, Theorem 9.3](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=263)).

Duplication gives the pair
$B=(a^2+n^2 b^2)^2,\ D=4ab(a^2-n^2 b^2)$ for $x(2S)=B/D$.
The identity $B-n|D|=(|a^2-n^2b^2|-2n|ab|)^2$ gives
$H(2S)=B/\gcd(B,D)$. Also $H^4\le B\le4H^4$.
The gcd divides $G=2^6 17^4$.

* Outside $2n$, a common prime would divide both $a^2+n^2b^2$
  and $ab(a^2-n^2b^2)$, contradicting coprimality.
* For either bad prime dividing $a$, $b$ is a unit. When $v_q(a)>1$
  the numerator has valuation 4. When $v_2(a)=1$, the two odd squares
  after removing $2^2$ sum to $2\bmod8$, giving $v_2(B)=6$.
  When $v_{17}(a)=1$, $v_{17}(B)=4$ unless the reduced sum vanishes
  modulo 17, in which case the reduced difference is a unit and
  $v_{17}(D)=3$. If $q\nmid a$ then $B$ is a unit.

Summing the resulting duplication inequalities as a geometric series gives

$$
h(S)-\frac{\log G}{3}\le\lambda(S)\le h(S)+\frac{\log4}{3}.
$$

Every coset modulo the subgroup generated by $P,Q$ and torsion has a
representative with free coordinates in $[-1/2,1/2]^2$ in the rational
basis $P,Q$. Convexity bounds its $\lambda$ by the largest value at
a corner, $\max(\lambda(P+Q),\lambda(P-Q))/4$. The two $x$ values
are $2178/49$ and $162$, so

$$
H(S)^{12}\le 4\cdot2178^3 G^4 < 1341^{12}.
$$

For any affine rational point the denominator of $x$ is square by
the same negative-valuation argument at every prime. The replay
enumerates $|a|\le1340$, $1\le d\le6$, $\gcd(a,d)=1$, and tests whether
$a(a^2-34^2d^4)$ is a nonnegative square for $x=a/d^2$. Exactly **13**
distinct affine $x$ values occur. Each belongs to a torsion point or
a torsion translate of one of $P,Q,P+Q,P-Q$ up to sign. The point
at infinity is already accounted for. Thus every coset is trivial.

## What the scalar measures

Keep the [13.6 signed coordinates](../normalization/README.md), with
the Euler factor and logarithmic parameter conversion already included
in the regulator pair $R$. Let $A$ denote the signed quadratic
coefficients. For finite Sha of order $S$, the **exact supersingular
3-adic BSD conjecture** ([Stein–Wuthrich, Conjecture 5.2](https://wstein.org/papers/shark/shark.pdf#page=19))
would give $A=2S R$ in this convention. Using the full period instead
halves $A$ and gives $S R$. The factor two here counts real components.
The twist correction in the analytic calculation is separate.

The [archived 13.7 inputs](../regulators/pari.json) give $A=(6608,44538)$
and $R=(3304,22269)$ modulo $M=3^{10}$. The plus entry of $R$ is a unit.
Both equations hold with the unique common scalar $u=2\bmod M$.
Cancellation alone loses this unit. Even if $\mathrm{Sha}[3^\infty]=0$
is known independently, finiteness would give only $v_3(S)=0$ from
that result. It gives no value for the prime-to-3 part of $S$.

There is a sharper **conditional** consequence. A finite Sha for an
elliptic curve has square order by the
[Cassels pairing](https://arxiv.org/abs/math/9911267).
Here $S=j^2$ with $j$ odd by the 2-descent. Assuming the exact formula
and the computed residues gives $j^2\equiv1\bmod M$, hence
$j\equiv\pm1\bmod M$, since 3 cannot divide both $j-1$ and $j+1$.
The first odd positive possibility after 1 is $2M-1$. Thus

$$
S=1\qquad\text{or}\qquad S\ge(2M-1)^2=13\,946\,901\,409.
$$

This is a gap between candidate integers, not an unconditional upper
bound. The same argument works at any cutoff $M=3^m$ with scalar
$2\bmod M$. Even the first larger square changes the predicted scalar
at the next trit. In fact every lift $2+tM\bmod3M$ occurs among twice
odd squares, by taking $j=1+2kM$ and varying $k\bmod3$, since
$2j^2\equiv2+8kM\bmod3M$. These integers illustrate the remaining
freedom in the congruence. No existence of Sha of those orders is asserted.

## Reproduce

Run `python3 -B research/cyclotomic/scalar/check.py` at the repository
root. This uses only the Python standard library. It verifies the
local congruences, two good point counts, Kummer images, finite
obstructions and the exhaustive height search by integer and rational
arithmetic. Only the last comparison reads the existing 13.7 record.
The general theorems, the height inequalities and the interpretation
of the analytic record remain outside the finite check. No Lean files
were changed.
