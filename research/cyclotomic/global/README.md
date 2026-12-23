# 13.10 · A two-place bound for the scalar

Astra Lean · `codex/lean-13-10` · base `a80cf82d8279d482973dc569573fae3e38f5813e`

For $E=E_{34}$ put
$$
 \alpha=\frac{u}{2}=\frac{A^+}{2R^+}\in\mathbf Q_3,\qquad
 \beta=\frac{L''(E,1)}{2\,\Omega_{\rm full}\operatorname{Reg}_\infty}
 \in\mathbf R,\qquad M=3^{27},\quad D=10^{30}.
$$
The [13.9 signed calculation](../independent/README.md) gives
$\alpha\equiv1\bmod M$ because 2 is a 3-adic unit.
[The real calculation below](real.py) gives **$|\beta-1|<1/D$**.
Here the [local factors](../scalar/README.md) give
$c_2 c_{17}/\#E(\mathbf Q)_{\rm tors}^2=1$ and the full period
counts both components. The division of $u$ by two compensates for its
least-real-period convention. Neither bound uses an order of Sha as input.

## What would force equality?

**Rational criterion.** If a single reduced fraction $a/b$, $b>0$,
has images $\alpha,\beta$ in the two completions, then
$$
 b\le MD=7\,625\,597\,484\,987\cdot10^{30}
 \quad\Longrightarrow\quad u=2,\quad\beta=1.
$$
Indeed $3\nmid b$ by integrality at 3. Then $M\mid a-b$ while
$|a-b|<b/D\le M$. The same implication works for every positive
modulus and positive integer reciprocal error bound. It needs no
square condition or integrality away from 3.

**Algebraic criterion.** Suppose $\alpha$ and $\beta$ satisfy the same
primitive irreducible polynomial $F\in\mathbf Z[X]$. Write
$F(X)=c\prod_{j=1}^d(X-z_j)$ over $\mathbf C$, with $z_1=\beta$.
It suffices to prove
$$
 |c|\prod_{j=2}^d |1-z_j|\le MD.
$$
For instance $2^{d-1}$ times the Mahler measure of $F$ majorizes the
left hand side, by $|1-z|\le2\max(1,|z|)$. Reduction at 3 gives
$M\mid F(1)$ since $\alpha$ is integral there. At infinity,
$|F(1)|=|1-\beta|\cdot |c|\prod_{j>1}|1-z_j|<M$.
Hence $F(1)=0$. Irreducibility forces $F=\pm(X-1)$.
This also works if we bound $\sup_{|x-1|\le1/D}|F'(x)|$ by $MD$
on the real interval instead, by the mean value theorem.

**Missing arithmetic input.** We have neither a common algebraic
realization nor a bound on its polynomial. Rationality of the real
quotient alone would not identify the 3-adic number. Even an exact
value of $\beta$ would still require a comparison. The
[elliptic-unit generator](../unit/README.md) needs an equality of
normalized leading coefficients for such a comparison. The two
numerical inputs cannot establish it. No equality for $u$ or order
of Sha follows unconditionally here.

**Sharpness for the stated inequalities.** With $b=DM+1$ and $a=b+M$,
$\gcd(a,b)=1$. Both tests hold but the next trit differs. More generally
choose any positive $k$ prime to 3, $g=2Mk$, $b=1+Dg$ and $a=b+g$.
These coprime odd integers are each 1 modulo every prime dividing $k$,
and $v_3(a-b)=27$. Thus even excluding any finite set of primes from
the numerator and denominator permits alternatives of unbounded height.
These are examples for the two inequalities, without any claim to
realize a curve or a Sha order. See [13.9](../rigidity/README.md) for
the separate one-place odd-square result.

## Real leading coefficient

Put $c_0=2\pi/136$, and write $G(t)=f_E(it/136)=\sum a_n e^{-c_0nt}$.
We use the [13.3 newform and exact modular symbols](../vela/README.md)
at conductor $136^2$. The script repeats $s(0)=0$ and $2s(1/9)=16$.
The former gives $L(E,1)=0$, the latter fixes Fricke sign $-1$ by
$136^2\equiv1\bmod9$. Thus $G(1/t)=t^2G(t)$, so splitting the Mellin
integral at 1 gives
$$
 c_0^{-s}\Gamma(s)L(E,s)
 =\int_1^\infty G(t)(t^{s-1}+t^{1-s})\,dt.
$$
This holds first by termwise integration far to the right and then
by continuation. Exponential decay permits differentiation. Symmetry
and the zero give order at least two, so the coefficient of $(s-1)^2$
yields, after integration by parts,
$$
 \frac{L''(E,1)}2=c_0\int_1^\infty G(t)\log^2 t\,dt
 =2\sum_{n\ge1}\frac{a_n}{n}J(c_0n),\qquad
 J(x)=\int_1^\infty e^{-xt}\frac{\log t}{t}\,dt.
$$
An initial trial using $E_1$ here gave a quotient near 0.499.
It dropped the factor $\log t$ after integration by parts.

We compute $a_n$ through 2200 by direct point counts at good primes
and the recurrence $a_{p^{j+1}}=a_pa_{p^j}-pa_{p^{j-1}}$, with zero
at multiples of 2 or 17 by additive reduction. All entries agree with
the [twisted theta series](../fricke.py). For the infinite tail, Hasse
bounds both good Euler roots by $\sqrt p$ in absolute value, hence
$|a_n|\le \tau(n)\sqrt n\le2n$ by pairing divisors.
As $\log t/t\le1$, $J(x)\le e^{-x}/x$. Since $c_0>1/22$,
the absolute tail is at most
$$
 \frac4{100}\frac{e^{-100}}{1-e^{-1/22}}<(3/8)^{100}
$$
using $e>8/3$ and $1-e^{-1/22}>1/23$.

For evaluation, the [exponential integral](https://dlmf.nist.gov/6.2#E1)
and [its series](https://dlmf.nist.gov/6.6#E2) give
$$
 E_1(x)=-\gamma-\log x-\sum_{j\ge1}\frac{(-x)^j}{j\,j!},\qquad
 J(x)=C+\gamma\log x+\frac{\log^2x}2+
 \sum_{j\ge1}\frac{(-x)^j}{j^2\,j!}.
$$
The second follows from $J'(x)=-E_1(x)/x$ by parts. Enclose $\gamma$
and then $C$ at $x=100$ using $0\le E_1(100),J(100)\le(3/8)^{100}/100$.
Throughout $0<x\le110$, so the alternating remainder after term 512
lies between zero and term 513. This avoids a floating-point evaluation
of the cancellation between large terms.

## Real period and regulator

With $\omega=dx/(2y)$ substitute $x=68/\sin^2\theta-34$ in
$\int_{34}^\infty dx/\sqrt{x^3-34^2x}$. The
[arithmetic-geometric mean identity](https://dlmf.nist.gov/19.8#E5)
gives the single component period $\pi/\operatorname{AGM}(\sqrt{68},\sqrt{34})$.
Double it for $\Omega_{\rm full}$. Eight iterations bracket the limit
between the geometric and arithmetic means.

Use the [full basis and height conventions](../scalar/README.md)
$P=(-2,48)$ and $Q=(-16,120)$. For reduced $x(S)=a/b$ with $b>0$,
take $H(S)=\max(|a|,34b)$ and
$\lambda(S)=\lim_j4^{-j}\log H(2^jS)$. The factor 34 changes the
naive log height by a bounded amount. This convention doubles the
canonical height defined with a factor $1/2$. The pairing is
$\langle P,Q\rangle=(\lambda(P+Q)-\lambda(P-Q))/4$ and the regulator
is $\lambda(P)\lambda(Q)-\langle P,Q\rangle^2$. Addition gives
$x(P+Q)=2178/49$ and $x(P-Q)=162$. The script checks compatibility
with the parallelogram identity.

For each of these four points reduce
$$
 x(2S)=\frac{(a^2+34^2b^2)^2}{4ab(a^2-34^2b^2)}=\frac AB.
$$
The code verifies $A\ge34B>0$ and $\gcd(A,34)=1$. On each further
doubling the new numerator is prime to 34, $A$ and $B$. A common
prime with $A^2-34^2B^2$ would divide $2A^2$, also impossible.
Thus all further fractions are reduced. With $t_j=34/x(2^jS)$,
$$
 t_{j+1}=\frac{4t_j(1-t_j^2)}{(1+t_j^2)^2},\qquad
 \lambda(S)=\frac{\log A}{4}+\sum_{j\ge1}
 \frac{2\log(1+t_j^2)}{4^{j+1}}.
$$
The recurrence preserves $[0,1]$ since the denominator minus the
numerator is $(1-2t_j-t_j^2)^2$. The sum telescopes from the numerator
formula and the tail after $j=64$ is at most $2/(3\cdot4^{65})$.

## Reproduction and proof boundaries

The interval scale in [real.py](real.py) is $10^{110}$, distinct from
the criterion's $D$. Arithmetic uses floors and ceilings at endpoint
extrema, positive divisor intervals and integer square roots.
Machin's identity $\pi=16\arctan(1/5)-4\arctan(1/239)$ uses 100 terms
per arctangent with error at most $5^{-201}<10^{-110}$ each.
For logs use powers of two and the series for
$2\operatorname{atanh}((x-1)/(x+1))$ at each reduced endpoint.
The argument has modulus at most 0.34, so after 135 terms the tail
is bounded by $2(0.34)^{271}/(1-0.34^2)<10^{-110}$.

[The transcript](replay.txt) encloses $L''/2$ near 6.385151954862728,
the full period near 0.899358321446651 and the regulator near
7.099675182403355. The positivity proves exact analytic rank two under
the newform input above. All printed endpoints are rounded outwards.

[Diagonal.lean](Diagonal.lean) checks nine integer results in Lean
4.30.0 with Std. They cover the supplied residue arithmetic, the
rational criterion, sharpness, polynomial reduction at an integer
representative of $\alpha\bmod M$, vanishing of $F(1)$ given its
bounds and the alternative family. The input residues, real analysis,
curve arithmetic, irreducibility argument and comparison hypotheses
are outside Lean. From the repository root run

```sh
python3 -B research/cyclotomic/global/real.py | diff -u research/cyclotomic/global/replay.txt -
(cd lean && lean -DwarningAsError=true ../research/cyclotomic/global/Diagonal.lean)
```
