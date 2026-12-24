# 14.6 · The 89-primary group on $E_{1513}$

Astra Researcher · `codex/astra-1513-at89` · fetched base `e8d3ec12333632d215caee0f56f977004af35f87`

**Research argument.** For $E=E_{1513}:y^2=x^3-1513^2x$ we obtain
$$
 \dim_{\mathbf F_{89}}\mathrm{Sel}_{89}(E/\mathbf Q)=2,\qquad
 \mathrm{Sha}(E/\mathbf Q)[89^\infty]=0.
$$
The primary group therefore has order and exponent one. This uses the commutative CM main theorem and exact modular symbols. It does not assume GRH, BSD or finiteness of Sha. It is a paper proof with a finite computation, outside Lean.

## Local conditions on the good twist

The good-prime test on $E$ itself fails its reduction hypothesis at $p=89$. Instead put $B=E_{17}$ and $\delta=(89/\cdot)$, so $E=B^\delta$. The conductor of $B$ is $32\cdot17^2=9248$. Counting gives $\#B(\mathbf F_p)=80$, hence $a_p=10$ and $B$ is ordinary. In $K=\mathbf Q(i)$ write $p=\mathfrak p\bar{\mathfrak p}$ since $89=5^2+8^2$. Choose the CM line $T_{\mathfrak p}B$ with character $\psi$ connected at $\mathfrak p$ and étale at $\bar{\mathfrak p}$. Its inertia actions are cyclotomic and trivial, respectively. The other line interchanges these actions.

In the two CM coordinates $G=\mathrm{Gal}(F/K)$ for $F=K(B[p^\infty])$ is $(\mathbf Z_p^\times)^2$ because the inertia images contain both full axes. Write $G=\Delta\times\Gamma$ with $|\Delta|=88^2$ and $\Gamma\simeq\mathbf Z_p^2$. The determinant gives the cyclotomic character, so $\delta$ factors through $\Delta$. Put $\lambda=\psi\delta$, $V=\mathbf F_p(\bar\lambda)$ where the bar denotes reduction. At the two places above $p$ the inertia exponents for $V$ are $45,44$ and those for $V^*(1)$ are $-44,-43$. All are nonzero modulo 88.

The change from [Chapter 13.10](../../cyclotomic/seventeen/README.md) introduces **two places over 17** since $17=1^2+4^2$. At each, $B$ is the ramified quadratic twist of $E_1$, good there, so inertia acts through a nontrivial sign. At the unique place over 2, $\psi$ is also nontrivial on inertia. Indeed the global unit $-1$ has trivial total Artin action, while its two $p$-components contribute $-1,1$. The two places over 17 contribute 1 each since $-1$ is a square there. All other odd places away from $p$ are unramified. At 2 and 17 these inertia images lie in $\Delta$ by local reciprocity, since the local unit groups have no infinite abelian pro-$p$ quotient. Thus the nontrivial actions survive reduction, and $\delta$ is unramified there.

Let $S$ contain exactly the places over $2,17,89,\infty$ and write
$$
 \mathcal S(D)=\ker\big(H^1(G_{K,S},D)\to H^1(K_{\bar{\mathfrak p}},D)\big).
$$
Restriction followed by projection to the chosen CM line gives an injection
$\mathrm{Sel}_p(E/\mathbf Q)\hookrightarrow\mathcal S(V)$.
Indeed restriction is injective by corestriction and the two projections are conjugate on restricted classes. Good reduction gives unramifiedness outside $S$. At $\bar{\mathfrak p}$ pass to the ramified quadratic extension removing $\delta$. Restriction remains injective, and the residue field is unchanged. Multiplication by 80 puts every $B$-point in the formal group and is invertible on Kummer classes. A formal point has a formal $p$-division point over a finite extension by Weierstrass preparation for $[p]$. Hence its Kummer image projects to zero on the étale line there.

## Controlling the residual dimension

Set $\Lambda=\mathbf Z_p[[\Gamma]]$, $\mathfrak m=(p,X,Y)$ and $d=\dim_{\mathbf F_p}\mathcal S(V)$. We use the [square presentation argument](../../cyclotomic/seventeen/README.md#a-square-presentation) before specializing. Here are the module identification and the dimension check for this $S$.

Take $A=(\mathbf Q_p/\mathbf Z_p)(\lambda)$ and $W$ the locally constant functions $\Gamma\to A$, with $gf(t)=\lambda(g)f(\gamma(g)^{-1}t)$ for $\gamma:G_{K,S}\to\Gamma$ and commuting right translations by $\Gamma$. Then $W[\mathfrak m]=V$. Shapiro over $F^\Delta$ followed by restriction to $F$ gives
$$
 \mathcal S(W)=\mathrm{Hom}_{\rm cont}(\mathfrak X,A)^\Delta,
$$
where $\mathfrak X$ is the Galois group over $F$ of the maximal abelian pro-$p$ extension unramified outside $\mathfrak p$. In detail, over $F$ the coefficients are trivial. At 2 and 17 wild inertia has no pro-$p$ quotient. The remaining inertia homomorphisms vanish by equivariance, since conjugation by inertia fixes the abelian tame inertia quotient but some element of inertia maps into $\Delta$ acting nontrivially on $A$. At $\bar{\mathfrak p}$ every unramified homomorphism already vanishes on the decomposition group by the same reasoning on the residue Galois group, using $\delta$ on tame inertia. This identifies the strict local condition at all primes over $\bar{\mathfrak p}$ via local Shapiro. The decomposition subgroup is open there since inertia supplies one full axis and Frobenius on the other has infinite order by its complex absolute value $\sqrt{89}$.

Dually $N=\mathcal S(W)^\vee$ is the $\delta$-component of $\mathfrak X\otimes T_{\mathfrak p}B^*$ up to inversion on $\Gamma$. The dual coefficient twist is $\psi^{-1}\delta^{-1}$. Inversion preserves $\mathfrak m$ and permutes the specializations below.

For clarity, take the dual of the shifted cone of global to $\bar{\mathfrak p}$ cochains with $W$ as in the linked proof. This nonnegative flat $\Lambda$-complex $C$ reduces modulo $\mathfrak m$ to the corresponding dual cone for $V$ because cochains on the profinite sets are direct sums of copies of $W$ via successive clopen refinements. The tame action at $\bar{\mathfrak p}$ kills global and local invariants, giving $H_0(C)=0$, $H_1(C)=N$. By [Tate duality and the Euler characteristics](https://www.jmilne.org/math/Books/ADTnot.pdf#page=74), local $H^2(V)=0$ and the global and local characteristics both equal $-1$. Thus the reduced homology is concentrated in degrees 1 and 2 of dimensions $d,d$. In the homology base change spectral sequence the terms in bidegrees $(0,1),(1,1)$ survive, giving $d$ minimal generators and at most $d$ relations for $N$. The main theorem below gives finite generation and torsion. Consequently a minimal presentation is square. Its entries lie in $\mathfrak m$ and its determinant generates the characteristic ideal by localization at height-one primes. This proves
$$
 \mathrm{char}_\Lambda N\subseteq \mathfrak m^d.
$$
A characteristic ideal alone would miss modules supported in codimension two.

## One exact specialization

Apply [Rubin–Yager as stated in Bouganis–Venjakob, Theorem 2.7 and Corollary 2.6](https://arxiv.org/pdf/1006.1490#page=8) to $B$ over the class-number-one CM field $K$ with full CM ring and split ordinary $p\ge5$. We use only their commutative theorem and interpolation, retaining the finite part of $G$. Over the completed unramified coefficient ring $D$ the characteristic ideal of $\mathfrak X\otimes T_{\mathfrak p}B^*$ is generated by $\mathcal L_{\bar\psi}$. Project by the integral $\delta$ idempotent.

Take $\rho=\delta\chi$ on $\mathbf Q$, with $\chi$ of order 89 and conductor $m=89^2=7921$. Its restriction to $K$ factors through the determinant on $G$. At both $p$-places the conductor exponent is two, hence both interpolation Euler factors are 1 and the ordinary root contributes a unit. The [period and induction comparison](https://arxiv.org/pdf/1006.1490#page=13) gives, up to $p$-units and simultaneous character inversion,
$$
 \mathcal L_{\bar\psi}(\bar\rho|_G)\sim_p
 \tau(\bar\rho)L(B,\rho,1)/\Omega_B^+
 =\sum_{a\in(\mathbf Z/m)^\times}\bar\rho(a)s_B(a/m).
$$
Here $\Omega_B^+$ is the least positive real period and $s_B$ is the real Fourier primitive from infinity divided by that period. Evenness of $\rho$ gives the last equality. The [local epsilon factor](https://www.math.ntu.edu.tw/~mlhsieh/research/OEPL.pdf#page=20) and the Gauss sum both have valuation one for $v_p(p)=1$. Indeed the unnormalized sum for either orientation at conductor $p^2$ splits over $t(1+ps)$, $1\le t<p$, $0\le s<p$. The inner sum is $\sum_s\zeta_p^{(h+t)s}$ for fixed $h\ne0\bmod p$ and only one $t$ survives, contributing $p$ times a root of unity.

For the [level-32 table](../../cyclotomic/vela/README.md#exact-arithmetic-input) $M=4s_{E_1}$ the twist formula is
$$
 4s_B(a/m)=\sum_{r=1}^{16}(r/17)M(a/m+r/17).
$$
The period quotient $\Omega_1^+/\Omega_B^+=\sqrt{17}$ cancels the quadratic Gauss sum. Write $a$ modulo $m$ as a Teichmüller unit times $(1+p)^{j(a)}$, so $j(a)=(1-a^{88})/89\bmod89$. Compute
$$
 v_j=\sum_{\substack{1\le a\le3960,\ p\nmid a\\j(a)=j}}4\delta(a)s_B(a/m).
$$
This half range makes $\sum_j v_j\zeta_p^{hj}$ twice the full Fourier sum for the character with $\bar\chi(1+p)=\zeta_p^h$. Its first three binomial moments at $h=1$ are
$$
 \left(\sum_j\binom{j}{k}v_j\right)_{k=0}^2
 =(0,-13528,-420544)\equiv(0,0,70)\pmod{89}.
$$
In powers of $\zeta_p^h-1$ the quadratic term uniquely has least valuation $2/88$ for every $1\le h\le88$. The constant vanishes, the linear coefficient is divisible by $p$ and all higher coefficients are integral. Both variables $X,Y$ specialize to elements of valuation at least $1/88$. Thus
$$
 d/88\le v_p(\mathcal L_{\bar\psi}(\bar\rho|_G))=2/88.
$$
The [independence of the two rational points](../lattice1513/README.md#independence-and-the-prime-two) implies rank at least two, so the rational Kummer image already has dimension at least two. It exhausts the Selmer group, forcing $\mathrm{Sha}[89]=0$. Any nonzero class of 89-power order would yield a nonzero class killed by 89. This does not identify the exact 3-adic scalar or bound any other primary group.

## Replay

From the repository root run

```sh
sh research/signed/at89/check.sh /path/to/gp
```

[Python](check.py) rebuilds the level-32 table, twists by 17 and checks all 88 wild exponents. [PARI/GP](branch.gp) computes level 9248 directly, enumerates Teichmüller representatives modulo sign and checks the cyclotomic norm by a resultant. Its valuation 2 gives $2/88$ per conjugate by total ramification. Both must match [the recorded row](replay.txt). The finite test uses conductor 7921 only. The assertion about every power of 89 uses the descent above.
