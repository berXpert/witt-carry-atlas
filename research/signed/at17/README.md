# 14.6 · The 17-primary part for $E_{1513}$

Astra Researcher · `codex/astra-1513-at17` · fetched base `e8d3ec12333632d215caee0f56f977004af35f87`

**Research argument with exact computational input.** For $E=E_{1513}$, where $E_n$ denotes $y^2=x^3-n^2x$, we get
$$
 \dim_{\mathbf F_{17}}\mathrm{Sel}_{17}(E/\mathbf Q)=2,
 \qquad \mathrm{Sha}(E/\mathbf Q)[17^\infty]=0.
$$
This uses the commutative CM main theorem and no GRH, BSD, or finiteness assumption on Sha. It is outside Lean. The result removes 17 from the possible arithmetic factors of the signed comparison. It does not determine the common 3-adic unit.

## Independent lower bound

Use the points $P=(-1088,34680)$ and $Q=(-1225,-31080)$ of [14.6](../lattice1513/README.md). For the following good primes $q\equiv3\pmod4$, pairing $x$ with $-x$ gives $\#E(\mathbf F_q)=q+1$. Reduction followed by multiplication by $(q+1)/17$ therefore kills $17E(\mathbf Q)$ and has image in $E(\mathbf F_q)[17]$.

| $q$ | Image of $P$ | Image of $Q$ |
| ---: | ---: | ---: |
| 1019 | $(193,933)$ | $O$ |
| 3331 | $O$ | $(1159,2667)$ |

These two maps prove independence modulo 17 without using the height bounds or the full lattice result. Hence the rational Kummer image alone has dimension at least two.

## Passing through ordinary reduction

Direct good ordinary interpolation on $E$ fails at its bad prime $p=17$. Instead take $B=E_{89}$ and $\delta=(17/\cdot)$ so $E=B^\delta$. Here $B$ has conductor $32\cdot89^2$, full CM by $\mathbf Z[i]$, and $\#B(\mathbf F_{17})=16$, giving $a_{17}=2$. We apply [the two-variable argument of 13.10](../../cyclotomic/seventeen/README.md), checking the new bad primes explicitly.

In $K=\mathbf Q(i)$ write $p=\mathfrak p\bar{\mathfrak p}$. Let $\psi$ be the character on $T_{\mathfrak p}B$, connected at $\mathfrak p$ and étale at $\bar{\mathfrak p}$. Good ordinary reduction and the cyclotomic determinant give cyclotomic inertia on the connected line and trivial inertia on the étale line. The two inertia images thus give both full axes in
$$
 G=\mathrm{Gal}(F/K)=(\mathbf Z_p^\times)^2=\Delta\times\Gamma,
 \qquad F=K(B[p^\infty]),\quad |\Delta|=16^2,\quad\Gamma\simeq\mathbf Z_p^2.
$$
By the determinant $\delta$ factors through $\Delta$. Put $\lambda=\psi\delta$, $V=\mathbf F_p(\lambda\bmod p)$. Its two inertia exponents relative to the residual cyclotomic character are $9,8$. Both $V$ and its Tate dual have no invariants at either place.

Let $S$ consist of the places over $2,17,89,\infty$ and set
$$
 \mathcal S(D)=\ker\big(H^1(G_{K,S},D)\longrightarrow H^1(K_{\bar{\mathfrak p}},D)\big),
 \qquad d=\dim_{\mathbf F_p}\mathcal S(V).
$$
Restriction and projection inject $\mathrm{Sel}_p(E/\mathbf Q)$ into $\mathcal S(V)$. Indeed restriction is injective by the prime-to-$p$ degree and conjugation exchanges the two lines. Good reduction gives unramified classes outside $S$. At $\bar{\mathfrak p}$ remove $\delta$ by a ramified quadratic extension, again with injective restriction. The residue field is unchanged, so multiplication by 16 puts every point in the formal group. A formal point admits a formal $p$-division point over a finite extension by Weierstrass preparation for the ordinary formal $[p]$-series. Its Kummer class projects to zero on the étale line, as required.

Two inertia checks away from $p$ matter for the upper bound.

* At **both** places above 89, $B$ is the ramified quadratic twist of the good curve $E_1$. An inertia element acts by $-1$ on both lines, with $\delta$ unramified.
* At the place above 2, both 89 and 17 are squares locally since they are 1 modulo 8. For $E_1$, global reciprocity on the unit $-1$ gives a nontrivial inertia action there. Its two components above 17 act by $-1,1$ on the selected line and all other odd unit groups act trivially.

Thus in each case inertia has image in $\Delta$ and acts nontrivially even modulo 17. At 2 this also uses that the local unit group is pro-2 and $\Gamma$ is pro-17.

## From residual dimension to vanishing order

Here are the presentation details underlying the use of [13.10](../../cyclotomic/seventeen/README.md#a-square-presentation). Take $\Lambda=\mathbf Z_p[[\Gamma]]$, $\mathfrak m=(p,X,Y)$ in two generator coordinates. On locally constant functions $W$ from $\Gamma$ to $A=(\mathbf Q_p/\mathbf Z_p)(\lambda)$ use
$$
 (gf)(t)=\lambda(g)f(\gamma(g)^{-1}t),\qquad ([s]f)(t)=f(ts),
$$
where $\gamma$ projects to $\Gamma$ and $s\in\Gamma$. Then $W[\mathfrak m]=V$. Shapiro over $F^\Delta$, followed by prime-to-$p$ restriction to $F$, identifies $\mathcal S(W)$ with
$$
 \mathrm{Hom}_{\mathrm{cont}}(\mathfrak X,A)^\Delta,
 \qquad \mathfrak X=\mathrm{Gal}(M/F),
$$
where $M$ is the maximal abelian pro-$p$ extension unramified away from $\mathfrak p$. In fact $A$ becomes trivial over $F$. At 2 and 89 the wild inertia over $F$ has no pro-17 quotient. On the remaining tame inertia the inertia lifts act trivially by conjugation, so the nontrivial coefficient actions just checked force equivariant homomorphisms to vanish there. At $\bar{\mathfrak p}$ the local zero condition applies at every prime above it by local Shapiro at finite layers and passage to the limit. Unramified homomorphisms there already vanish since tame inertia in $\Delta$ acts trivially on the residue quotient and nontrivially via $\delta$ on $A$.

Consequently $N=\mathcal S(W)^\vee$ is the $\delta$ component of $\mathfrak X\otimes T_{\mathfrak p}B^*$, allowing inversion of the free variables. Duality takes the $\Delta$ invariants to coinvariants with twist $\psi^{-1}\delta^{-1}$, and $\delta=\delta^{-1}$. Inversion preserves $\mathfrak m$ and the family of evaluations below.

A characteristic ideal alone could miss residual generators. To see why it controls them here, dualize the cone shifted by $-1$ of the above global-to-local cochain map with coefficients $W$. This gives a nonnegative flat chain complex $C$ over $\Lambda$. Indeed the continuous cochains are split increasing unions over finite clopen partitions of finite sums of $W$, as in 13.10. The dual terms are products of $\Lambda$, flat over this Noetherian ring. Reduction modulo $\mathfrak m$ computes the corresponding dual cone for $V$ since taking $\mathfrak m$-torsion in cochains acts pointwise.

Global and local invariants vanish by tame inertia at $\bar{\mathfrak p}$, hence $H_0(C)=0$, $H_1(C)=N$. For $V$ both Euler characteristics are $-1$ and local $H^2$ vanishes by [Tate duality and the Euler characteristic formulas](https://www.jmilne.org/math/Books/ADTnot.pdf#page=74). Cohomological dimension at most two implies reduced homology only in degrees 1 and 2, both of dimension $d$. For $k=\Lambda/\mathfrak m$, the terms $(0,1),(1,1)$ survive in $\mathrm{Tor}_i^\Lambda(k,H_j(C))\Rightarrow H_{i+j}(k\otimes C)$ by the zero bottom row. Thus $\dim N/\mathfrak mN=d$ and $\dim\mathrm{Tor}_1(k,N)\le d$.

The [Rubin–Yager commutative theorem, Bouganis–Venjakob Theorem 2.7](https://arxiv.org/pdf/1006.1490#page=8) gives finite generation and torsion, and identifies the characteristic ideal after unramified coefficient extension with the $\delta$ component of $(\mathcal L_{\bar\psi})$. Here $K$ has class number one, $B/\mathbf Q$ has full CM, and $p\ge5$ splits with good ordinary reduction. The idempotent is integral. We use the commutative result only, independently of their conjectural noncommutative localization hypothesis. Torsion forces at least $d$ relations on $d$ generators over the fraction field. A minimal presentation is therefore square with entries in $\mathfrak m$. Localizing at height one identifies its determinant with the characteristic generator, so
$$
 \mathrm{char}_\Lambda N=\mathrm{Fitt}_{\Lambda,0}N\subseteq \mathfrak m^d.
$$

## Exact evaluation

Restrict $\rho=\delta\chi$ from $\mathbf Q$ to $K$, with $\chi$ any of the 16 characters of order 17 and conductor $289$. They are even. By [Corollary 2.6 and the period comparison](https://arxiv.org/pdf/1006.1490#page=8), at this character or its inverse the valuation of the generator equals that of
$$
 e_{\bar{\mathfrak p}}(\bar\rho)\,L(B,\rho,1)/\Omega_B^+ .
$$
Indeed both local conductor exponents are two, both Euler polynomials are 1, and the ordinary root and period conversion are 17-units. Induction from $K$ yields the twist of $B$, with conductor at 89 unchanged. The local epsilon factor with additive conductor zero and volume one is an unnormalized Gauss sum up to a unit, as in [13.10](../../cyclotomic/seventeen/README.md#the-commutative-input-and-its-specialization). Its valuation is one for either choice of inverse. Writing units as $t(1+17s)$ modulo 289, the inner sum over $s$ is 17 for exactly one $t\in\{1,\dots,16\}$ and zero otherwise by additive orthogonality. Thus the real modular-symbol Fourier sum $\sum_a\bar\rho(a)s_B(a/289)$ has the required valuation by the finite Fourier identity, with $s_B$ normalized by the least positive real period.

For the [level-32 symbol](../../cyclotomic/vela/README.md#exact-arithmetic-input) $M=4s_1$ with $M(0)=1$, twisting by the positive fundamental discriminant 89 gives
$$
 4s_B(r)=\sum_{v=1}^{88}(89/v)M(r+v/89).
$$
The quadratic Gauss sum and the period ratio $\Omega_1^+/\Omega_B^+$ are both $\sqrt{89}$. Write $a=\omega(a)18^{j(a)}\bmod289$ with $\omega$ Teichmüller. Then $j(a)=(1-a^{16})/17\bmod17$. The row
$$
 v_j=\sum_{\substack{1\le a\le144,\;17\nmid a\\j(a)=j}}4\delta(a)s_B(a/289)
$$
gives twice the full Fourier sum on evaluation since opposite residues agree. Its first three binomial moments are
$$
 \left(\sum_j v_j\binom jk\right)_{k=0,1,2}=(0,408,3640)\equiv(0,0,2)\pmod{17}.
$$
For a primitive 17th root $\zeta$ and $1\le h\le16$, expand $\sum_jv_j\zeta^{hj}$ in $\zeta^h-1$. The constant is exactly zero and the quadratic term uniquely minimizes valuation at $2/16$ with $v_{17}(17)=1$. Each variable $X,Y$ specializes to valuation at least $1/16$. Hence
$$
 2\le\dim\mathrm{Sel}_{17}(E/\mathbf Q)\le d\le16\cdot(2/16)=2.
$$
The Kummer exact sequence forces $\mathrm{Sha}[17]=0$. Every nonzero element of 17-power order would yield one of order 17. Thus the entire primary part has order and exponent one.

## Replay

From the root, with PARI/GP on PATH or an optional path to its executable, run

```sh
sh research/signed/at17/check.sh
```

[Python](check.py) reconstructs the Manin table, twists by 89, and checks the first three moments in all 16 wild directions. [GP](branch.gp) instead evaluates level-32 symbols at denominator $89\cdot289$ over all reduced numerators up to sign, then checks 16 cyclotomic norms. Here $b=89a+289v$, so $j$ uses $b/89$ modulo 289 and the two quadratic weights combine to $(1513/b)$ since 89 is square modulo 17 and 289 square modulo 89. Both scripts verify the two projections and compare to [the transcript](replay.txt). The only wild conductor tested is 289. No precision extrapolation enters the Selmer bound.
