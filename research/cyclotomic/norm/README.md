# 13.12 · A local basis from two auxiliary curves

Vela · `codex/vela-derivative-norm` · fetched `ad8625069fdb78314b89516a20814e008f89e357`

**Research result.** Two normalized elliptic-unit systems from $E_1$ and $E_{58}$ determine a basis of local cyclotomic cohomology after dividing their difference by $T$. This uses no leading coefficient or height of $E_{34}$. In that basis the [13.11 Artin test](../reciprocity/README.md) has a fixed dual, and its quotient by an auxiliary Artin test has an exact signed determinant formula. The regulator comparison holds modulo $81$ in this calculation **via interpolation**. A direct proof of the required norm at every precision is open.

## Local coordinates

Write $E_D:y^2=x^3-D^2x$, $E=E_{34}$, $\omega_D=dx/(2y)$ and $s_D=L(E_D,1)/\Omega_D$ with least real period. Use $D=1,10,58$ as auxiliaries. Their $s_D$ are $1/4,2,2$ respectively by the computation below. Each $34/D$ has a square root $\delta_D\equiv1\bmod3$ in $\mathbf Z_3$. Locally $\iota_D:E\to E_D$ given by $(x/\delta_D^2,y/\delta_D^3)$ has $\iota_D^*\omega_D=\delta_D\omega_{34}$ and preserves the Weil pairing.

Take $F_n$ of degree $3^n$ over $\mathbf Q_3$ as in [13.11](../reciprocity/README.md), $\gamma\mapsto4$, $T=\gamma-1$, $\Lambda=\mathbf Z_3[[T]]$, $V=T_3E$ and $\mathcal H=\varprojlim H^1(F_n,V)$ under corestriction. Put $G_n=\operatorname{Gal}(F_n/\mathbf Q_3)$. The integral local Tate pairing $[\, ,\,]_n$ using the Weil pairing is symmetric (both cup and coefficient switches contribute a minus). Fix order and sign so a Kummer point against a class gives the trace of logarithm times dual exponential.

Here $\mathcal H$ is free of rank two, with reduction by $\gamma^{3^n}-1$ giving exactly $H^1(F_n,V)$. Indeed $E(F_n)[3]=0$ by the [degree-eight orbit](../selmer/README.md#2-the-point-field-and-the-cohomological-injection). By [local Tate duality and Euler characteristic](https://www.jmilne.org/math/Books/ADTnot.pdf#page=48), $H^2(F_n,V)=0$, $H^1(F_n,V)$ is torsion-free and reduces mod 3 to the self-dual $H^1(F_n,E[3])$ of dimension $2\cdot3^n$. Restriction identifies the latter's invariants with base cohomology by inflation–restriction. Dually corestriction identifies the coinvariants with the base. The same argument between successive layers gives surjective corestriction integrally by Nakayama. Two compatible lifts of a base basis generate at every layer over the local ring $\mathbf Z_3[G_n]$ by Nakayama. The $\mathbf Z_3$-ranks agree, proving freeness and the limit description.

For $h\in\mathcal H$ let $\Phi_\pm(h)$ be the odd and even [Honda coordinates](../divided/README.md#an-even-lift-and-a-single-test-for-both-signs) of the functional $x\mapsto[x,h_n]_n$. These are $\Lambda$-linear by invariance of the pairing and restriction–corestriction. Both have constant term $[d_0,h_0]_0$ since the base point is shared. Hence
$$
 \mathcal C(h)=\binom{\Phi_+(h)}{(\Phi_-(h)-\Phi_+(h))/T}
$$
is an integral map to $\Lambda^2$. We will prove it is an isomorphism using only auxiliary twists.

## Canonical dual from a central value

Take the Kato system of $E_D$ with its own bad primes and 3 in the Euler set, normalized as in [13.11](../reciprocity/README.md#one-global-derivative) to period $\Omega_D$. Let $Z^D$ be its localization transported back to $E$ by $\iota_D^{-1}$, and define $X_D=Z^D/(4s_D\delta_D)$. These denominators are units. The residual representations are irreducible by the local isomorphism and the degree-eight orbit. One may take the auxiliary integers $c,d$ congruent to 1 modulo the conductor and 2 modulo 3. Only [BKS §2.1 and Theorem 6.10](https://kurihara.math.keio.ac.jp/bks4.pdf#page=45) are needed here for the Kato interpolation, without the positive-rank hypothesis of their generalized Rubin formula.

More explicitly, the normalized Pollack–Rubin elliptic unit defines the same local class by Tate duality. Match the two evaluations on Kummer points at **nontrivial** characters by [PR Theorem 5.1](https://arxiv.org/pdf/math/0509604#page=10) and the [Fourier calculation in 13.11](../reciprocity/README.md#a-finite-local-test-from-the-unit-itself), with coefficients extended on the cyclotomic factor at 3. This suffices. Any difference of the compatible integral evaluations on points would be invariant at every layer by Fourier inversion. On the Honda points of $E_D$ the trace gives
$$
 3^n f(d_n)=3^{\lfloor n/2\rfloor} f(d_0).
$$
Integrality forces $f(d_0)=0$, hence $f$ vanishes on all points by invariance and trace to the base. The extension to arbitrary cohomology follows by the same trace bound as in 13.11. Namely for fixed $n$ and modulus $3^j$ each class over $F_n$ becomes Kummer after restriction far enough up the tower, since point traces eventually vanish mod $3^j$. Thus the Artin functional gives $Z^D$ after transport, with the stated Tate convention.

There is an Euler factor at the trivial character that was invisible for $E_{34}$. For the auxiliary curve before transport the base evaluation on a point $S$ is $(4s_D/3)\log_{E_D} S$ by [BKS (6.3.2)](https://kurihara.math.keio.ac.jp/bks4.pdf#page=45), dividing the trivial interpolation factor $(1-1/a)^2$ by $(1-1/a)/(1+1/a)$ for $a^2=-3$. Equivalently the odd signed row has augmentation $-2s_D$ as shown below, and $\log d_0=-3/2$. Using $s_D$ alone in the trivial specialization would fail the integral trace test. Consequently
$$
 [S,X_{D,0}]_0=e(S)=\log_E(S)/3 .
$$

Each $X_D$ is isotropic against all its translates. Indeed the two classes on the auxiliary curve come from global classes on the same number field. Global reciprocity for the cup product gives a zero sum of the local pairings. At primes away from 3 the integral pairings vanish since $H^1(L_v,T_3E_D)$ is torsion for any finite local extension there, by the local Euler formula and finiteness of local point torsion. The archimedean contributions vanish and there is just one place above 3. Transport and constant scaling preserve zero. In particular the $X_{D,0}$ all coincide. Their differences annihilate local points, so lie in the Kummer line by local duality. Adding $cP$ to $X_{1,0}$ changes its self-pairing by $2c e(P)$, with $e(P)$ a unit. Thus $c=0$.

## A basis before looking at the target curve

Now $Y_D=(X_D-X_1)/T$ is uniquely defined in $\mathcal H$. Write $p_D^\pm=L_D^\pm/(2s_D)$, so $p_D^\pm(0)=1$. The signed interpolation and Honda comparison give
$$
 \Phi_\pm(X_D)=-p_D^\pm/2.
$$
Indeed the Honda logs are multiplied by $\delta_D$ on transport, canceled by the scaling of $X_D$. Character values determine the bounded series by divisibility by arbitrarily long products of the appropriate cyclotomic factors.

Put $\Delta_D(T)=(p_1^+p_D^--p_1^-p_D^+)/T^2$. Expanding the determinant gives
$$
 \det(\mathcal C(X_1),\mathcal C(Y_D))=\Delta_D(T)/4 .
$$
This proves integrality, including the double zero in the numerator. The [replay](replay.txt) gives $\Delta_{10}(0)\equiv60$ and $\Delta_{58}(0)\equiv52\bmod81$. The first guess $D=10$ fails to give a basis. The second determinant is a unit, so both $\mathcal C$ and the map carrying the standard basis to $X_1,Y_{58}$ are isomorphisms by their determinants. In particular the two signed coordinates together have exactly the single compatibility condition at augmentation. The basis is built from two auxiliary curves and requires no derivative comparison on $E_{34}$.

## Cross pairing and the missing norm

Write $Z=Z^{34}=TW$ for the unscaled normalized system in [13.11](../reciprocity/README.md), $k=W_0$ locally. Put
$$
 \mathscr B(h)=\varprojlim_n\sum_{\sigma\in G_n}[\sigma h_n,X_{1,n}]_n\,\sigma^{-1}.
$$
Compatibility follows by summing over the kernel and applying the projection formula. This functional is $\Lambda$-linear and annihilates $X_1$ by global reciprocity. Also $\mathscr B(Y_{58})$ is a unit since $X_{1,0},Y_{58,0}$ are a basis and the base pairing is perfect with isotropic $X_{1,0}$. Taking the second coordinate in this basis therefore gives the exact identity
$$
 \frac{\mathscr B(W)}{\mathscr B(Y_{58})}
   =\frac{2(p_1^+L_{34}^--p_1^-L_{34}^+)}{T^2\Delta_{58}(T)} .
$$
Unlike a characteristic-ideal statement this fixes the ratio, including its unit. At augmentation the right side is $2(A^--A^+)/\Delta_{58}(0)$.

There is a direct finite version. Let $N=3^n$, $D_n=-\sum_{j=0}^{N-1}j\gamma^j$, and let $\#$ invert group elements. For any $h\in\mathcal H$,
$$
 [D_n T h_n,X_{1,n}]_n\equiv \mathscr B(h)(0)\pmod N
$$
by $D_n T=\sum_\sigma\sigma-N$. For $h=W$ the left side equals $U_n(D_n^\# X_{1,n})$ of 13.11 by symmetry. Thus the auxiliary unit itself supplies the dual (divide it by $e(P)$ for the normalization there). For $h=Y_{58}$ the same rule uses the difference of the two scaled auxiliary units. The ratio at augmentation compares these two Artin derivatives.

As $k$ is Kummer, $\mathscr B(W)(0)=e(k)$. With the [height comparison of 13.11](../numerators/README.md#one-vector-in-all-three-calculations), the coefficient of $a$ gives $e(k)=\pm\lambda f(A^--A^+)/2$ and hence
$$
 \mathscr B(Y_{58})(0)^2=(\lambda f\Delta_{58}(0)/4)^2,\qquad
 u=2\ \Longleftrightarrow\ \mathscr B(W)(0)^2=(8q/\lambda)^2 .
$$
The first identity uses $A^--A^+$ a unit by the known first trit. The second uses the known sign modulo 3. The normalization of the auxiliary square used here thus still depends on the root-height comparison. The tensor coefficient factor and height sign are as in 13.11.

The same-twist isotropy argument fails for the mixed product. Over $\mathbf Q(\sqrt{34})$ the twisting isomorphism is global, but 3 splits there, and the conjugate local contribution changes sign. Reciprocity cancels those contributions for every value of the first one. Likewise multiplying $Z$ by $1+3^j$ preserves the isotropy, rank-zero basis and the tests through $j$ trits, while changing the cross norm. The exact interpolation is changed by such a rescaling. This identifies where an independent evaluation must go beyond these constraints. Neither [Castella's ordinary CM theorem](https://arxiv.org/abs/2204.09608) nor the [split-prime CM quotient study](https://arxiv.org/abs/2611.09192) applies at this inert prime.

## Finite verification

Use the [level-32 Manin solver and twist calculation](../vela/README.md#exact-arithmetic-input). For $D=10,34,58$ the fundamental discriminants are $4D$ and the factor for the least period is $1/8$. At 2 the even twists have additive reduction (the reduced cubic is cuspidal). To lower the discriminant valuation 12 one would need integral change parameters $r,s,t$ with $3r-s^2\equiv t\equiv0\bmod4$ and $3r^2-D^2-2st\equiv0\bmod16$. The last forces $r$ even, then $4\mid r$ by the first, contradicting the last modulo 8. At odd primes dividing $D$ the discriminant valuation is 6. Hence the displayed models are minimal and their least periods are $\Omega_1/\sqrt D$. The script computes the central symbols first. For $s_D\ne0$ use rows $s_D(4^j/3^{n+1})/s_D$ with the numerator denoting the real symbol, so the signed quotient yields $p_D^\pm$. The Hecke equation gives odd initial row sum $-1$ and even level-zero sum $-1$. The three-lift relation multiplies these by $-3$ every two levels. Thus the signed quotient has constant 1. It agrees with the limit modulo $T$ times the product of the matching cyclotomic factors through $n$ by primitive interpolation and equality of constants. Through degree two this keeps $\lceil n/2\rceil$ digits, since each factor has both constant and linear coefficient divisible by 3.

Run with Python 3.10+ and assertions enabled from the repository root.

```sh
python3 -B research/cyclotomic/norm/check.py | diff -u research/cyclotomic/norm/replay.txt -
```

The [code](check.py) computes all eight layers per curve through conductor $3^9$, checks the lower projections from layer three and stabilization, then compares the cross derivative quotient with the [rational denominator calculation](../unit/README.md#a-denominator-formula-with-a-precision-bound). Modulo 81 the quotient is 32, the auxiliary square is 4 and the target square is 46. Thus $4\cdot32^2\equiv46\bmod81$. This finite comparison uses interpolation. The script does not compute Artin symbols in the torsion fields or establish $u=2$. All general arguments are outside Lean.
