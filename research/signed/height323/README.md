# 14.7 follow-up · The exact height line for $E_{323}$

Astra Researcher · `codex/astra-height-323` · fetched base `fe3a7c66b73fd8cc888bc183885af80be556eb6c`

**The height tie follows from the vector leading-term theorem.** Use $E:y^2=x^3-323^2x$, generator 4, the least real period and the [Atlas Pollack signs](../../cyclotomic/normalization/README.md#which-signs). Let $A=[T^2]\left(F^+,F^-\right)$ and $R$ be the signed point regulator on the two rational points below. With the [13.8 interpolation and height identifications](../../cyclotomic/precision/README.md#the-projective-argument) we obtain
$$
 A=uR,\qquad u\in\mathbf Z_3^\times,\qquad
 \delta=A^+R^- - A^-R^+=0.
$$
This is an argument from external theorems, outside Lean. The independent finite comparison gives $u\equiv4\bmod 3^{26}$. **Equality $u=4$ remains open.** The signed ideals alone cannot give the line, as they allow separate unit multiples.

## Why equality of orders is enough

The model is minimal since the discriminant $64\cdot323^6$ has all valuations below 12. At 3 the curve is good, has four points and is supersingular with $a_3=0$. Use the trivial tame branch. Two independent points are
$$
 P_0=(7225/16,429165/64),\qquad S_0=(8993/16,697935/64).
$$
See [the reduction test below](#descent-from-the-cubic-field). Both signed series vanish through degree one by [finite central sums and reflection](../atlas/README.md#how-finite-layers-detect-the-first-unit). The exact [finite layers](../contact/jets.txt) give $A\equiv(18,6)\bmod27$. In particular the minimum order of the signed pair over $\mathbf Q_3$ is two, even though the first unit degrees modulo three are six and four.

Put $\ell=\log_3 4$, $\omega=dx/(2y)$, $\eta=x\omega$, $F$ crystalline Frobenius and $\varphi=F/3$, so $\varphi^2=-1/3$. In the basis $(\omega,F\omega)$ use $\pi(a,b)=(3a,-3b)$. The analytic vector $\mathcal L$ is, up to a common period factor,
$$
 F^+\lambda^+\omega-F^-\lambda^-F\omega,\qquad
 \lambda^+(0)=\lambda^-(0)=1/3.
$$
This uses the [order-half uniqueness and character comparison](../../cyclotomic/precision/README.md#the-projective-argument) with the same prime and trace. The nonzero constant terms of the logarithms show $\operatorname{ord}_T\mathcal L=2$ and $\pi([T^2]\mathcal L)$ spans the line of $A$.

Write $f$ for a generator of the arithmetic vector module. We use the preprint numbering of Perrin-Riou. [Theorem 3.1.2 and Proposition 3.2.1](https://arxiv.org/pdf/math/0109227#page=11) give $3^e\mathcal L=g f$ for **one** scalar Iwasawa series $g$ and the order inequalities below. This divisibility only needs the version allowing $3^e$. The [compact Selmer sequence and Theorem 2.2.1](https://arxiv.org/pdf/math/0109227#page=6) now give
$$
 2\le\operatorname{rank}E(\mathbf Q)
 \le\operatorname{rank}_{\mathbf Z_3}\check S_3(E)
 \le\operatorname{ord}_T f
 \le\operatorname{ord}_T\mathcal L=2 .
$$
Thus $g(0)\ne0$, the compact Selmer rank is two, and strict nondegeneracy follows from the equality case. The Tate module of Sha vanishes, so the 3-primary part is finite by cofiniteness of Selmer. There is no need to assume that all of Sha is finite. We also give separate checks of strict nondegeneracy and triviality of the 3-primary part below.

In [Castella, Lemma 2.3.2 and Theorem 2.4.1](https://web.math.ucsb.edu/~castella/Coates.pdf#page=6), applicable at odd supersingular primes, the arithmetic leading vector spans
$$
 \ell^{-2}(1-\varphi)^2\operatorname{Reg}^{\rm PR}.
$$
Equivalently $1-3^{-1}\varphi^{-1}=1+\varphi$ and $(1-\varphi)(1+\varphi)=4/3$ convert the earlier Euler operator up to a scalar. The [notation preceding §1.3](https://arxiv.org/pdf/math/0109227#page=4) specifies a **single** unit for the two vectors. Applying $\pi$ to both leading terms gives the claimed tie since $R=\ell^{-2}\pi((1-\varphi)^2\operatorname{Reg}^{\rm PR})$ up to the common choice of pairing and lattice. In the Atlas conventions this is the matrix $\left(\begin{smallmatrix}2&6\\2&-2\end{smallmatrix}\right)$ on the raw $(\omega,F\omega)$ coordinates divided by $\ell^2$. The valuations of both $A$ and $R$ are $(2,1)$, so $u$ is a unit and the minus coordinate after division by three is the more precise pivot.

Consequently the [remaining height root](../contact/README.md#two-determinants-and-the-remaining-height-test) is exactly zero. With $W=T^2/(1+T)$ and the centered pair $C$, one has $[C,A]=u[C,R]$. Invoking the separate cubic factorization therefore gives $([C,R])=(3W^2(W+3))$.

## Descent from the cubic field

This argument uses the [14.7 cubic rank and Selmer conclusions](../cubic/README.md#two-arithmetic-consequences), independently of the leading-vector theorem. Put $K=\mathbf Q(\zeta_9)^+$, $G=\langle\sigma\rangle=\operatorname{Gal}(K/\mathbf Q)$ and use the two [cubic points](../cubic/README.md#two-independent-orbits) $P,Q$ there. In [descent.gp](descent.gp) the rational points $P_0,S_0$ are called `A,B`. We find
$$
 \operatorname{Tr}P=P_0-S_0,\qquad
 \operatorname{Tr}Q=-P_0+(0,0).
$$
There is no rational 3-torsion by reduction at 7 (order 8), hence none over $K$ since a nonzero $\mathbf F_3[G]$-module has a nonzero invariant vector. In fact $(\sigma-1)^3=0$. Multiplying the reductions at 11 and 23 by their group orders divided by three gives

| Prime | Multiplier | $P_0$ | $S_0$ |
|---:|---:|---|---|
| 11 | 4 | $O$ | $(5,10)$ |
| 23 | 8 | $(2,12)$ | $O$ |

Both maps kill triples. This proves independence modulo three and, by rank two, a basis of $E(\mathbf Q)/3$. In particular the lattice index is prime to three. Rational classes inject into $E(K)/3$, as a third of a rational point in $E(K)$ is unique if it exists.

The orbit map $\mathbf F_3[G]^2\to E(K)/3$ sending the generators to $P,Q$ is injective on invariants by the two trace identities. Any nonzero kernel would have invariants. It is therefore an isomorphism by rank six. All invariant classes lift to rational points. The cohomology sequence of multiplication by three on $E(K)$ gives $H^1(G,E(K))[3]=0$. Inflation-restriction now makes restriction injective on 3-primary Sha. The vanishing over $K$ proved in 14.7 implies
$$
 \Sha(E/\mathbf Q)[3^\infty]=0 .
$$

## Independent strict height

Use [Stein–Wuthrich §4](https://wstein.org/papers/shark/shark.pdf#page=14) and the [13.6 Bernardi calculation](../../cyclotomic/heights/README.md). Put $z=(l,t)=(\log_E P_0,\log_E S_0)$, and let $B$ be the polarized matrix of $2\log_3(e/\sigma)/m^2$. For $\nu=a\omega+b\eta$ the height matrix is $azz^\top+bB$ with $z$ viewed as a column. In the convention $h_\omega=-\log_E^2$ use the simultaneous negative of both forms, which preserves the rank-two determinant. As in 13.8, translating $x$ by $c$ multiplies $\sigma$ by $\exp(-c\log_E^2/2)$ on the formal group and adds $c\log_E^2$ to the Bernardi form. This fixes their relative sign. Polarizing without the half also only scales the line.

[height.py](height.py) gives $(l,t,B_{11},B_{12},B_{22})\equiv(54,33,45,27,36)\bmod81$. The local completion maps onto $3\mathbf Z_3$ by the formal logarithm since reduction has order four. Hence $w=(t,-l)/3$ generates the strict line integrally and $B(w,w)\equiv18\bmod27$. Only $l,t\bmod81$ and $B\bmod27$ are needed. Dividing the determinant by $[\omega,\nu]=b$ gives the regulator
$$
 (\det B)\omega-9 B(w,w)\eta.
$$
Each coordinate has valuation four. Changing just the relative sign would give $(351,516)\bmod729$ after conversion, producing $\delta\equiv54\bmod81$ instead of zero.

The [point transcript](points.txt) uses multiples 2 and 4 on $P_0,S_0,P_0\pm S_0$, checking the denominators and avoiding the singular points $(1,0)$ at 2 and $(0,0)$ at 17 and 19. The [27-trit precision bounds](../../cyclotomic/independent/README.md#arithmetic-calculation-and-replication) apply with $A_{\rm curve}=-323^2$ and Frobenius binomial base $323^2/4$, a 3-adic unit. Formal sums through index 16 and logs through 62 suffice modulo $3^{31}$. The ratio giving $F\omega=3c\eta$ uses indices 13 and 14 with unit factorials in blocks of $3^9$.

## Finite check of the scalar

[analytic.py](analytic.py) uses the [contracting moment calculation](../../cyclotomic/independent/README.md#independent-analytic-computation), with moments to degree 36 modulo $3^{36}$ and log sums through 72. Here the twist has discriminant 1292, so the period correction is still 2, but $\psi(3)=-1$. On depth $r$ substitution $u'=3^{-r}u\bmod1292$ contributes $\psi(3)^r$, and the imprimitive subtraction uses depth $r-1$. Thus the root for the twist is $-\alpha$ for base root $\alpha^2=-3$. The integral in the base basis equals $A^+/3+A^-/\alpha$, so after the first digit split the moment pair $x/3+y/\alpha$ contributes $(-y,x/3)$ to the coefficients. [compare.gp](compare.gp) checks the calculation via a PARI root derivative and point regulator at working precisions 38 and 43.

| Pair modulo $3^{27}$ | Plus | Minus |
|---|---:|---:|
| $A$ | 3081212030178 | 2623703352 |
| $R$ | 4583101750038 | 655925838 |

The [two implementations](comparison.txt) agree. This checks $\delta\equiv0\bmod3^{28}$ since both vectors are divisible by three. Division gives $A^+/R^+\equiv4\bmod3^{25}$ and $A^-/R^-\equiv4\bmod3^{26}$. The same precision would permit replacing $4$ by $4+3^{26}$ throughout. The exact line proof cannot distinguish these units.

From the repository root with Python 3.10+ and PARI/GP 2.19.1, run

```sh
sh research/signed/height323/check.sh /path/to/gp
sh research/signed/height323/check.sh /path/to/gp --full
```

The short replay checks the descent, recomputes the point regulator and compares both transcripts. The full replay additionally recomputes the moment lift and PARI comparison.
