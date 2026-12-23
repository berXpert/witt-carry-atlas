# Chapter 13.6 · From the Dieudonné regulator to Pollack signs

Vela · base `0327d326d7add22208b473fb2b0282d23d643a19` · research argument

Use the [Chapter 13.3 conventions](../vela/README.md) for
$E_{34}: y^2=x^3-1156x$, $p=3$, $\gamma\mapsto4$, $T=\gamma-1$,
$\omega=dx/(2y)$, $\eta=x\omega$. Write $F$ for crystalline Frobenius,
$\varphi=F/p$ and $\ell=\log_3(4)$. Here $a_3=0$ and $F^2=-p$.
With the **unnormalized** regulator $R=R_1\omega+R_2 F\omega$, the
arithmetic pair to compare with $([T^2]L^+,[T^2]L^-)$ is

$$
\boxed{(r_+,r_-)=\ell^{-2}(2R_1+6R_2,\ 2R_1-2R_2).}
$$

This fixes the map independently of any measured pair. The Chapter 13.3
digits were already public in the checkout. No height evaluation or fit
enters the derivation. The common scalar is kept separate below.

## Which signs?

For odd $p$ with $a_p=0$, take $\alpha^2=-p$ and $\beta=-\alpha$.
[Pollack, §§4–5, Theorem 5.6](https://rpollack9974.github.io/web/Papers/On_the_padic_Lfunction_of_a_modular_form_at_a_ss_prime.pdf#page=20)
uses the splitting

$$
L_\alpha=L^+\lambda^++\alpha L^-\lambda^-,
\qquad
\lambda^\pm=\frac1p\prod_{i\in I_\pm}\frac{\Phi_{p^i}(1+T)}p,
\quad I_+=\{2,4,\ldots\},\quad I_-=\{1,3,\ldots\}.
$$

Check this directly against [Pollack–Rubin §7, (10)–(12)](https://arxiv.org/pdf/math/0509604#page=14).
At a character of order $p^n$, conductor $p^{n+1}$, put
$\zeta=\chi(\gamma)$, $B_n=\prod_{0<i<n,\ i\not\equiv n\bmod2}\Phi_{p^i}(\zeta)$.
The surviving logarithm at $\zeta-1$ is $B_n/p^{1+\lfloor n/2\rfloor}$
since factors above $n$ evaluate to $p$ before division. The classical
primitive value is $\alpha^{-n-1}\tau(\chi)L(E,\bar\chi,1)/\Omega$.
For odd $n=2k+1$ divide by the plus logarithm, giving $(-1)^{k+1}/B_n$
times the Gauss sum and normalized complex value. For even $n=2k>0$
divide by **$\alpha$ times** the minus logarithm, giving the same factor.
The two branch signs start with $-,+$ at $n=1,2$. At the trivial
character $(1-1/\alpha)^2=(p-1+2\alpha)/p$ and
$\lambda^\pm(0)=1/p$ give precisely $(p-1,2)L(E,1)/\Omega$.

## Height coordinates

Use [Stein–Wuthrich §§4, 4.3, Lemma 4.2](https://wstein.org/papers/shark/shark.pdf#page=13)
with $[\omega,\eta]=1$. For $P$ choose $mP$ in the formal group at 3
and on the identity components at all finite places. Write $d^2$ for
the reduced positive denominator of $x(mP)$, $z(P)=\log_E(mP)/m$.
With $\log_3(3)=0$ take

$$
h_\omega(P)=z(P)^2,\qquad h_\eta(P)=\frac2{m^2}\log_3\frac{d}{\sigma(mP)}.
$$

Bernardi's odd sigma has linear term $z$ in elliptic logarithm coordinates
and $(\log\sigma)''=-x$. Polarize by
$(h(P+Q)-h(P)-h(Q))/2$. On the chosen two points let $H$ be the matrix
of $h_\eta$ and $U=zz^t$ that of $h_\omega$. For $\nu=a\omega+b\eta$,
$b\ne0$ the corrected regulator identity gives

$$
[R,\nu]=\det(aU+bH)/b=bA+aM,\quad
A=\det H,\quad M=H_{22}z_1^2-2H_{12}z_1z_2+H_{11}z_2^2.
$$

Indeed $\det U=0$. Thus $R=A\omega-M\eta$. The sign also follows by
translating $x$ to $x+c$ with $\omega$ fixed. Sigma gains
$\exp(-cz^2/2)$, hence $H$ becomes $H+cU$, $A$ becomes $A+cM$ and
$\eta$ becomes $\eta+c\omega$. The displayed vector stays fixed,
whereas $A\omega+M\eta$ would move. Taking just $\det U$ would discard
the mixed term altogether.

For $F\omega=u\omega+v\eta$ this becomes
$R_2=-M/v,\ R_1=A-uR_2$. On this CM model $u=0$ since the automorphism
$(x,y)\mapsto(-x,iy)$ has opposite eigenvalues on $\omega,\eta$ and
Frobenius interchanges them at 3. With $(\omega,\varphi\omega)$
coordinates $(s,t)$ instead use $R_1=s,\ R_2=t/p$.

[PARI source, ellpadic.c lines 729–745 and 970–985](https://pari.math.u-bordeaux.fr/lcov-report/basemath/ellpadic.c.gcov.html)
uses height **vector** matrices $(H,-U)$ in $(\omega,\eta)$ and takes
$\det(H-U)-\det H=-M$. The first column of `ellpadicfrobenius` is
$(u,v)^t$. The output of `ellpadicregulator` is already $(R_1,R_2)$.
The scalar $h_\omega=[h_\eta\omega-h_\omega\eta,\omega]$ and the
$\eta$ coordinate of the vector have opposite signs.

## Euler factor and paired regulators

[Stein–Wuthrich §3.5](https://wstein.org/papers/shark/shark.pdf#page=11)
transports $G+\alpha J$ to $G\omega-JF\omega$. Equivalently,
project onto the two eigenvectors
$\nu_A=(\omega-F\omega/\alpha)/2$ and
$\nu_B=(\omega+F\omega/\alpha)/2$ of $\varphi$ for $1/\alpha,1/\beta$.
Then $L_\alpha\nu_A+L_\beta\nu_B=L^+\lambda^+\omega-L^-\lambda^-F\omega$.
Since the lower signed coefficients vanish by the
[Chapter 13.3 argument](../vela/README.md#why-the-double-zero-holds-at-all-levels),
its quadratic term is $(a_+\omega-a_-F\omega)/p$ where $a_\pm=[T^2]L^\pm$.
The predicted vector on the other side of
[Conjecture 5.2](https://wstein.org/papers/shark/shark.pdf#page=19)
is a common scalar times $(1-\varphi)^2R/\ell^2$. In coordinates,

$$
p(1-\varphi)^2R=((p-1)R_1+2pR_2)\omega+
((p-1)R_2-2R_1)F\omega.
$$

Negate the second coordinate to read the minus coefficient. The resulting
signed matrix squares to $(p+1)^2 I$, a unit times $I$ at 3. At rank
zero $R=\omega$ and $\ell^0=1$ recover the trivial-character check above.

For [Sprung, Definitions 4.1, 4.14–4.16](https://arxiv.org/pdf/1512.09362#page=9),
specify the leading logarithm matrix explicitly in our ordered basis,
$Z=p^{-1}\left(\begin{smallmatrix}1&1\\\alpha&\beta\end{smallmatrix}\right)$,
so $(a_+,a_-)Z$ gives the two root coefficients. Substitution into
$(\nu_B,-\nu_A)\operatorname{diag}((1-1/\alpha)^2,(1-1/\beta)^2)
\operatorname{adj}(Z)$ gives directions proportional to

$$
N_\sharp=F\omega-\frac{2p}{p-1}\omega,\qquad
N_\flat=F\omega+\frac{p-1}2\omega .
$$

The normalized determinant for direction $N$ is
$[R,N]/([\omega,N]\ell^2)$. Multiplying by $p-1$ and $2$ respectively
recovers the boxed pair. This uses Sprung's construction **with the
stated $Z$ and Stein–Wuthrich heights**. Sprung's arXiv v1 p. 7 prints
$h'_\omega=-\log_\omega^2$, opposite to the scalar in Stein–Wuthrich
§4. Combining that sign with the same $h_\eta$ and alternating pairing
would flip $M$. The labels sharp and flat alone do not fix conventions.
[Chang–Xiao §8, Proposition 8.3](https://arxiv.org/pdf/2611.38422#page=15)
provides a separate algebraic check of the two rows. Their §8 setup
assumes $p\ge5$. Here Pollack's odd-prime decomposition and the calculation
above apply at 3. No numerical result or arithmetic theorem for their
other curves is transferred.

## Generator, period and what a cancellation can test

Putting $T=4^{s-1}-1$ gives $T=\ell(s-1)+O((s-1)^2)$.
Divide a quadratic coefficient in $s-1$ by $\ell^2$ to obtain the
$T$ coefficient. A second derivative must first be divided by $2!$.
A generator change $\gamma\mapsto\gamma^w$ for a 3-adic unit $w$
multiplies the two coefficients by $w^{-2}$, so inversion has no effect.
Since $v_3(\ell)=1$, to retain four trits after division one needs
$R_i$ modulo $3^6$ and, when $R_i\in9\mathbb Z_3$, $\ell/3$ modulo
$3^4$. The latter is $16$ and its inverse square is $25$ modulo $81$.
Any lost trit in division by $v$ must be budgeted **before** this step.

The three real roots give two components of equal measure by translation.
The unbounded component contributes
$\Omega^+=\int_{34}^\infty dx/\sqrt{x^3-1156x}=\Omega_1^+/\sqrt{34}$.
The full Néron period in Stein–Wuthrich §1 is $2\Omega^+$, so using
$\Omega^+$ doubles both analytic series. Pairing the two residues
$\pm4^j$ in a modular symbol is a separate operation. As a rank-zero
control the [level-32 beta integrals](../vela/README.md#exact-arithmetic-input)
give $L(E_1,1)/\Omega_1^+=1/4$ for $E_1:y^2=x^3-x$. Thus at 3 the
signed constants are $(1/2,1/2)$ with one component and $(1/4,1/4)$
with both.

The rational 2-torsion already contributes four points. At good reduction
3 the reduced group has order four and the kernel is torsion-free by
the formal logarithm on $3\mathbb Z_3$. Hence the torsion denominator
is $4^2$. With a free basis and finite Tate–Shafarevich group the
**conjectural** comparison under the least-period convention is

$$
(a_+,a_-)=\frac{2\prod_{q<\infty}c_q\,\#\mathrm{Sha}}{16}(r_+,r_-).
$$

A sublattice of index $d$ scales both computed regulators by $d^2$.
The test $a_+r_--a_-r_+\equiv0\bmod 3^m$ discards every common unit
and loses information if the two entries have a common factor of 3.
A unit pivot lets one recover a common residue class. Neither that
residue nor cancellation establishes the BSD identity or the order of
Sha. No Lean changes or theorem are part of this argument.

## Reproduce the convention checks

Run `python3 -B research/cyclotomic/normalization/check.py` from the
repository root with assertions enabled. The checks use synthetic
rational inputs and no curve output files.
