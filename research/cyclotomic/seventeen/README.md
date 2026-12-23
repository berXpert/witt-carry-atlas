# 13.10 · At 17 via the ordinary quadratic branch

Astra Researcher · `codex/astra-sha-seventeen` · base `a80cf82d8279d482973dc569573fae3e38f5813e`

**Research argument.** We obtain $\mathrm{Sha}(E_{34}/\mathbf Q)[17^\infty]=0$ from the commutative two-variable CM main theorem and an exact modular-symbol calculation. The proof uses neither GRH, finiteness of Sha nor a BSD leading-term formula. The new step beyond the [13.9 auxiliary computation](../primary/README.md) is to work in **two variables** until the final evaluation. A square presentation controls the number of residual generators, which a characteristic ideal alone would not do. This is an argument on paper with computer-assisted input, outside Lean.

## Passing to a good curve

Write $p=17$, $K=\mathbf Q(i)$, $B=E_2:y^2=x^3-4x$ and $\delta=(17/\cdot)$ the quadratic character of conductor 17. The target is $B^\delta=E_{34}$. The curve $B$ has CM by $\mathbf Z[i]$, is good away from 2, and has 16 points over $\mathbf F_{17}$, so $a_{17}=2$ and 17 is good ordinary. Put $p=\mathfrak p\bar{\mathfrak p}$ in $K$. Choose the CM Tate character $\psi$ on $T_{\mathfrak p}B$ with cyclotomic inertia at $\mathfrak p$ and unramified at $\bar{\mathfrak p}$. The ordinary connected–étale sequence gives these descriptions, with the conjugate character interchanging the two places.

Set $F=K(B[p^\infty])$, $G=\mathrm{Gal}(F/K)=\Delta\times\Gamma$. In the two Tate characters, $G=(\mathbf Z_p^\times)^2$ since the two inertia images contain the full separate axes. Thus $\Delta$ has order $16^2$ and $\Gamma\simeq\mathbf Z_p^2$. The determinant is cyclotomic, so $\delta$ factors through $\Delta$. Let
$$
 \lambda=\psi\delta,\qquad V=\mathbf F_p(\bar\lambda),\qquad
 \Lambda=\mathbf Z_p[[\Gamma]],\qquad \mathfrak m=(p,X,Y).
$$
Here $\bar\lambda$ denotes reduction. On the two inertia groups its exponents relative to the mod-$p$ cyclotomic character are 9 and 8, respectively. Thus $V$ and $V^*(1)$ have no invariants at either. At the unique prime above 2, $\psi$ acts nontrivially on inertia. Indeed $-1$ as a global unit acts trivially under global reciprocity, and its local components at the two places above $p$ contribute $-1$ and $1$ to $\psi$. All other odd local unit groups act trivially. The inertia image at 2 is prime to $p$ since $\Gamma$ is torsion-free and abelian pro-$p$, while local units at 2 are pro-2. Hence its action on $V$ remains nontrivial.

Let $S$ consist of the primes over $2,p$ and the infinite places. For a discrete module $D$ write
$$
 \mathcal S(D)=\ker\left(H^1(G_{K,S},D)\longrightarrow H^1(K_{\bar{\mathfrak p}},D)\right).
$$
Here $G_{K,S}$ governs extensions unramified outside $S$. We claim
$$
 \mathrm{Sel}_p(E_{34}/\mathbf Q)\hookrightarrow \mathcal S(V).
$$
Restriction to $K$ is injective by corestriction. Projection onto the indicated CM line is injective on the restricted classes since they are fixed by conjugation, which exchanges the lines. Good reduction outside $S$ gives unramified Kummer classes there. At $\bar{\mathfrak p}$ pass to the ramified quadratic extension that removes $\delta$. Restriction is injective since its degree is two. The residue field stays $\mathbf F_{17}$. Every point of $B$ becomes a formal-group point after multiplication by 16, a unit at $p$. The formal-group Kummer image has zero projection onto the étale line. Indeed a division point of a formal-group point can be chosen in the formal group over a finite extension by finite flatness of multiplication on the connected $p$-divisible group, or by Weierstrass preparation of the ordinary formal $[p]$-series. The selected line is étale at this place. This proves the claim without a control theorem for bad reduction.

## A square presentation

Let $A=\mathbf Q_p/\mathbf Z_p(\lambda)$, meaning the divisible group with character $\lambda$, and take $W$ to be locally constant functions $\Gamma\to A$ with
$$
 (g f)(t)=\lambda(g)f(\gamma(g)^{-1}t),\qquad
 ([s] f)(t)=f(ts)\quad(s\in\Gamma).
$$
Here $\gamma$ is the projection to $\Gamma$. These two actions commute and $W[\mathfrak m]=V$. By Shapiro and restriction from $F^\Delta$ to $F$ (degree prime to $p$),
$$
 \mathcal S(W) \simeq
 \mathrm{Hom}_{\rm cont}(\mathfrak X,A)^\Delta,\qquad
 \mathfrak X=\mathrm{Gal}(M/F)
$$
where $M$ is the maximal abelian pro-$p$ extension unramified outside primes over $\mathfrak p$. For clarity, Shapiro gives cohomology over $F^\Delta$, and restriction there identifies the classes with $\Delta$-invariants of homomorphisms over $F$, where $A$ is trivial. This works for the local restriction as well by taking all places above $\bar{\mathfrak p}$ (equivalently take the direct limit over finite layers). There are only finitely many such places in $F$, since inertia gives one full axis and Frobenius in the unramified axis has infinite order by the Weil bound on its complex absolute value. At 2 the local inertia homomorphisms vanish by equivariance. More explicitly, wild inertia is pro-2, the tame inertia quotient is abelian, and an inertia element with nontrivial $\lambda$ in $\Delta$ acts trivially by conjugation on that quotient. At $\bar{\mathfrak p}$ an unramified homomorphism already vanishes locally since tame inertia in $\Delta$ acts trivially on the residue Galois group but nontrivially via $\delta$. Hence the strict condition coincides with imposing unramifiedness there.

Dually $N=\mathcal S(W)^\vee$ is the $\delta$ component of $\mathfrak X\otimes T_{\mathfrak p}B^*$, up to inversion of $\Gamma$. Indeed invariants dualize to coinvariants under $\Delta$, and the contragredient twist is $\psi^{-1}\delta^{-1}$. The extra $\delta$ picks precisely this component. For the free variables, right translation on functions induces the action of a lift on cohomology over $F$ with its coefficient twist, by evaluation at the identity in Shapiro's map. Changing between a transposed and a contragredient action only inverts the variables. Inversion preserves $\mathfrak m$ and permutes the primitive wild characters used below.

Here is the presentation argument in detail. Take the continuous cochain map global to local at $\bar{\mathfrak p}$ with coefficients $W$, form its cone shifted by $-1$, and Pontryagin-dualize degree by degree to a nonnegative chain complex $C$. Its terms are flat over $\Lambda$. Indeed cochains on a profinite set are direct limits over finite clopen partitions of finite sums of $W$, with split transitions by choosing one child of each cell. These Galois groups are countably based, giving a nested cofinal sequence. The discrete terms are thus direct sums of $W$ and the duals products of $\Lambda$, flat over a Noetherian ring. Reduction modulo $\mathfrak m$ gives exactly the dual of the corresponding cone with coefficients $V$, since taking $\mathfrak m$-torsion in the cochains acts pointwise. One can also see this by reducing the products coordinatewise since the ideal is finitely generated.

Both global and local $H^0(W)$ vanish by the nontrivial tame action at $\bar{\mathfrak p}$. Hence $H_0(C)=0$ and $H_1(C)=N$. For $k=\mathbf F_p$ the reduced complex has homology only in degrees 1 and 2, of equal dimension
$$
 d=\dim_k\mathcal S(V).
$$
Indeed local $H^2(V)$ vanishes by Tate duality, the $p$-cohomological dimensions are at most two, and the global and local Euler characteristics are both $-1$ in dimensions (one complex place and a one-dimensional representation of $\mathbf Q_{17}$ respectively). See [Milne, Arithmetic Duality Theorems I §§2,4–5](https://www.jmilne.org/math/Books/ADTnot.pdf#page=74).

The spectral sequence $\mathrm{Tor}_i^\Lambda(k,H_j(C))\Rightarrow H_{i+j}(k\otimes C)$ gives
$$
 \dim_k N/\mathfrak m N=d,\qquad
 \dim_k\mathrm{Tor}_1^\Lambda(k,N)\le d.
$$
No differential meets $(0,1)$ or $(1,1)$ since the zero row vanishes. The commutative main theorem below gives a finitely generated torsion module. Thus a minimal presentation of $N$ has $d$ generators and at most $d$ relations. Over the fraction field it needs at least $d$ relations. Its square matrix has entries in $\mathfrak m$, and the determinant generates the characteristic ideal by localization at each height-one prime. In particular
$$
 \mathrm{char}_\Lambda N=\mathrm{Fitt}_{\Lambda,0}N\ \subseteq\ \mathfrak m^d.
$$
This last inclusion would be unjustified just from an equality up to pseudo-isomorphism.


## The commutative input and its specialization

Use the [Rubin–Yager theorem as stated by Bouganis–Venjakob, Theorem 2.7, with Corollary 2.6](https://arxiv.org/pdf/1006.1490#page=8). This is the commutative theorem attributed there to [Rubin, Theorem 4.1](https://doi.org/10.1007/BF01239508) and Yager, *On two variable p-adic L-functions*, Theorem 1, together with ordinary interpolation. In particular we use the result over $K(B[p^\infty])$ with its **finite part retained**. Here $K$ has class number one, $B/\mathbf Q$ has CM by the full ring of integers, $p\ge5$ splits and the curve has good ordinary reduction. With $D$ the completed unramified coefficient ring at $p$, this input says
$$
 \mathrm{char}_{D[[G]]}(\mathfrak X\otimes T_{\mathfrak p}B^*)=(\mathcal L_{\bar\psi})
$$
after coefficient extension. Take the $\delta$ idempotent, integral since $p\nmid|\Delta|$. Only this commutative equality and ordinary interpolation enter. The standing conjectural localization hypothesis in Bouganis–Venjakob for their noncommutative construction is unnecessary for these independently established inputs. We use no noncommutative descent.

Evaluate at the restriction from $\mathbf Q$ of $\rho=\delta\chi$, where $\chi$ runs through the 16 characters of order 17 and conductor $17^2$. All these characters are even. Corollary 2.6 gives, up to $p$-units and allowing simultaneous inversion of the characters,
$$
 \mathcal L_{\bar\psi}(\bar\rho|_G)\ \sim_p\
 e_p(\bar\rho)\frac{L(B,\rho,1)}{\Omega_B^+}.
$$
Indeed at both places over $p$ the conductor exponent is 2, so both Euler polynomials are 1 and the ordinary root to power $-2$ is a unit. Induction of the CM character gives the twisted $L$-value, and the CM period differs from the least positive real period by a $p$-unit. See the [period comparison and one-dimensional calculation, pp. 12–13](https://arxiv.org/pdf/1006.1490#page=13). Fix compatible complex and $p$-adic embeddings for the algebraic expression.

Here the epsilon factor uses additive conductor zero and volume one on $\mathbf Z_p$, giving an **unnormalized** Gauss sum up to a root of unity by [Tate's local formula](https://www.math.ntu.edu.tw/~mlhsieh/research/OEPL.pdf#page=20). Either character or its inverse has Gauss sum of valuation one, with $v_p(p)=1$. Indeed write a unit as $t(1+17s)$ modulo 289 with $1\le t\le16$, $0\le s\le16$. With a primitive 17th root $\zeta$, the inner sum has the form $\sum_s\zeta^{(h+t)s}$ for some nonzero $h$ modulo 17. It vanishes except at one $t$, where it is 17. Hence we can compute the valuation by the Fourier identity
$$
 \sum_{a\in(\mathbf Z/289)^\times}\bar\rho(a)s(a/289)
 =\tau(\bar\rho)\frac{L(B,\rho,1)}{\Omega_B^+}.
$$
Here $s$ is the real modular symbol of $B$ from infinity normalized by that period. The identity follows by summing the Fourier primitive and pairing opposite residues to remove its imaginary part.

## Exact computation and bound

Use the [level-32 calculation of Chapter 13.3](../vela/README.md#exact-arithmetic-input) with discriminant 8. The formula is
$$
 s(r)=\frac18\sum_{v=1,3,5,7}(8/v) M(r+v/8)
$$
since $\Omega_1/\Omega_B^+=\sqrt2$ and $\tau((8/\cdot))=\sqrt8$. The symbol $M$ has $M(0)=1$. Write $a$ as a Teichmüller lift times $18^{j(a)}$ modulo 289. Thus $j(a)=(1-a^{16})/17\bmod17$. Form
$$
 v_j=\sum_{\substack{1\le a\le144,\ 17\nmid a\\j(a)=j}}8\delta(a)s(a/289).
$$
The half range and scaling multiply the full Fourier sum by 4, a unit. The first three binomial moments $\sum_{j=0}^{16}v_j\binom jk$ are $0,544,4712$. The linear moment is divisible by 17 while the quadratic one is 3 modulo 17. For every $1\le h\le16$, expand $\sum_j v_j\zeta^{hj}$ in $\zeta^h-1$. The quadratic term uniquely has lowest valuation, exactly $2/16$.

At this specialization both variables $X,Y$ evaluate to elements of valuation at least $1/16$, and $p$ has valuation one. The square presentation therefore gives
$$
 d/16\ \le\ v_p(\mathcal L_{\bar\psi}(\bar\rho|_G))=2/16.
$$
The [two rational generators from Chapter 13.8](../scalar/README.md) already supply two independent Kummer classes. Consequently the 17-Selmer dimension is exactly two. Its quotient by the rational Kummer image is zero, which rules out every nontrivial 17-primary class in Sha. This does not bound other primes or fix a 3-adic unit.

## Replay

From the repository root, compare either run with [the recorded output](replay.txt).

```sh
python3 -B research/cyclotomic/seventeen/check.py | diff -u research/cyclotomic/seventeen/replay.txt -
gp -fq research/cyclotomic/seventeen/branch.gp | diff -u research/cyclotomic/seventeen/replay.txt -
```

[Python](check.py) reconstructs the level-32 table, twists and checks all wild exponents. [PARI/GP](branch.gp) uses level 64 directly, Teichmüller representatives and cyclotomic norms. The checks concern conductor 289 only. The deduction for arbitrary 17-power torsion uses the argument above.
