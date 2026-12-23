# 13.11 · An exact reduction to one local derivative of elliptic units

Astra Researcher · `codex/astra-reciprocity` · base `fd73ce16bab64571479b93ccfae3dc4944597161`

**Research argument.** The supersingular generalized Rubin formula gives the divided pairing as a sum of two heights against a single global point in the 3-adic completion. It also gives a criterion for computing the missing multiplier directly on twisted elliptic units. At precision $3^n$ this uses the $n$th cyclotomic layer **and** the local $3^n$-torsion field, with a cohomology class as test. The [odd point tower](../points/README.md) uses only points and has a different layer bound. The new criterion still needs an exact evaluation of the unit against that cohomology class. It does not prove $u=2$.

## One global derivative

Write $F_n$ for the completion of the degree-$3^n$ cyclotomic layer of $\mathbf Q$ at 3, $T=\gamma-1$ with $\gamma$ of cyclotomic value 4, $\ell=\log_3(4)$, $z=\log_E$, and $\Omega$ for the **least** positive period. Identify $I^j/I^{j+1}$ by the coefficient of $T^j$. Use the notation of [Burns–Kurihara–Sano (BKS)](https://kurihara.math.keio.ac.jp/bks4.pdf) with $S=\{2,3,17,\infty\}$. Their §1.4 takes an odd prime. Here 3 is good supersingular with $a_3=0$. The degree-eight orbit in the [3-descent](../selmer/README.md) implies irreducibility, so Remark 2.3 applies. The [basis](../scalar/README.md) and the vanishing 3-primary part of Sha give the other two clauses of Hypothesis 2.2. Neither full finiteness of Sha nor a non-CM image hypothesis is needed for Theorems 5.6 and 6.2.

Choose BKS auxiliary integers $c,d$ as in §2.1, also both $2\bmod3$ by CRT. Thus $t_{c,d}=cd(c-\sigma_c)(d-\sigma_d)$ is an Iwasawa unit. Choose their integral modular symbol with period $\Omega_\xi$ as in (2.1.3–4). Its ratio to $\Omega$ is a 3-adic unit by irreducibility. Normalize the Kato system by
$$
 Z=(\Omega_\xi/\Omega)t_{c,d}^{-1}{}_{c,d}z_\infty=T W,\qquad
 k=W_0,\qquad b=R_\omega^{\rm Boc}.
$$
Here BKS [Proposition 4.4, Definition 4.5](https://kurihara.math.keio.ac.jp/bks4.pdf#page=25) and [Lemma 6.12](https://kurihara.math.keio.ac.jp/bks4.pdf#page=48) give the division and $k=(\Omega_\xi/\Omega)\kappa_\infty$. Only $t_{c,d}(0)$ enters the derivative. Both $k$ and the Bockstein regulator $b$ of Definition 4.10 are in $E(\mathbf Q)\otimes\mathbf Q_3$ via (2.2.1). In fact $k$ is integral. The Kato class is integral, and the global Kummer image is saturated here. Indeed locally the quotient by the completed points injects into the torsion-free Tate module of $H^1(\mathbf Q_v,E)$, and globally the analogous Selmer quotient vanishes by the 3-descent.

For $a^2=-3$ let $H_a$ denote the BKS height for the root $a$ and put $e_a=1-1/a$. Write $L_a^{[2]}$ for the coefficient of $T^2$ of their series rescaled to period $\Omega$. At 2 and 17 the Euler factors are 1. At 3 the nontrivial characters are ramified, and the trivial value is zero. Thus the [signed decomposition](../normalization/README.md) gives $3L_a^{[2]}=A^++a A^-$. In particular the Taylor factorial is already included. BKS [Theorem 6.2(i)](https://kurihara.math.keio.ac.jp/bks4.pdf#page=42) gives
$$
 H_a(X,k)=(e_{-a}/e_a)\, z(X)L_a^{[2]}.
$$
Summing over the two roots gives an exact height expression for [the divided pairing](../points/README.md) in the specified period convention.
$$
 C(X)=\sum_{a^2=-3}(e_a/e_{-a})H_a(X,k)=\tfrac23 z(X)A^+.
$$
The rightmost equality uses signed interpolation and explicit reciprocity. The middle expression has no $L$-value input in its definition.

**Coefficient field caution at 3.** In BKS (6.3.1) the trace of the cyclotomic kernel must be taken on the cyclotomic factor with coefficient scalars fixed. Indeed $L=\mathbf Q_3(a)=\mathbf Q_3(\mu_3)$, so the literal trace of composita there would miss the tame summation. Work instead with $\mathbf Q_3(\mu_{3^{n+1}})\otimes_{\mathbf Q_3} L$ over $F_n\otimes L$. In the second expression in (6.3.1) sum the terms for $\zeta$ and $\zeta^{-1}$ with $a,-a$ held fixed. At $n=0$ the scalar is $(-3+2(-a)/(-a-1))/a=e_a/e_{-a}$. At conductor $3^m$ the primitive sum is $\tau(\chi)/a^m$, since each lower term is killed and the two tame representatives exhaust the lifts at that layer. Tracing one layer down kills the top roots and triples the rest, giving compatibility by $a(-a)=3$. These are exactly (6.3.2) and the initial value used in Lemma 6.14. Exponentials, pairings and traces in this calculation are over $F_n$ extended by scalars to $L$. In particular the kernel is characterized by its character values. This convention avoids assuming linear disjointness.

## From the Bockstein to the Bernardi matrix

Write $B$ for the [Bernardi matrix](../heights/README.md), $v=(z(P),z(Q))^t$, $F\omega=3f\eta$ as in [13.6](../normalization/README.md), and
$$
 M=v^t\operatorname{adj}(B)v,\qquad R_1=\det B,\qquad R_2=-M/(3f).
$$
The height comparison used below is
$$
 H_a=\pm\ell^{-1}\big(B+a vv^t/(3f)\big).
$$
We detail the inputs since the normalization of a projective line does not suffice.

* BKS §5.1.2 and Remark 5.4 identify the height with Nekovář's for the complement generated by $\varphi\omega-a^{-1}\omega=f\eta-a^{-1}\omega$. Normalize to $\eta+q\omega$ with $q=a/(3f)$. Passing from the augmentation coordinate to the logarithmic cyclotomic character sends $T$ to $\ell$, up to the sign of reciprocity.
* Use [Besser, Theorem 1.1](https://arxiv.org/pdf/math/0209006#page=1) for Nekovář and Coleman–Gross with the same splitting and character, extended to the coefficient field. Here the curve has good reduction at 3. The one-dimensional complement is isotropic. Scalar extension in the comparison amounts to extending the projection to the chosen complement linearly over $L$.
* In [Balakrishnan–Besser, Theorem 4.1 and Corollary 4.3](https://arxiv.org/pdf/1201.6016#page=8), the dual differential with their cup order is $-(x+q)\omega$. Thus the local height in the logarithm variable has second derivative $2(x+q)$. Symmetry and the normalized tangent fix the local expression as $-2\log_3\sigma+qz^2$, with $\sigma$ the unshifted Bernardi sigma. Adding $2\log_3 d$ for the denominator gives precisely the displayed matrix after dividing by the square of the point multiplier. Apply to multiples in the formal group and smooth at the bad fibers. The ordinary-only Corollary 4.2 is unnecessary. A common sign on all heights cancels in rank-two determinants and in the squared local test below.

By [BKS Theorem 5.6 and §5.2.3](https://kurihara.math.keio.ac.jp/bks4.pdf#page=33), $H_a(X,b)=z(X)\det H_a$. Here
$$
 \det H_a=(R_1-aR_2)/\ell^2,\qquad
 e_a^2\det H_a=(R^++aR^-)/3.
$$
The latter follows by expanding $e_a^2=(2+2a)/3$. Both heights are nonsingular since $R^+$ is a unit and $R^-$ integral. Consequently $k$ is the scalar multiple $(e_{-a}/e_a)L_a^{[2]}b/\det H_a$. The multiplier is independent of the root since $k,b$ are rational over $\mathbf Q_3$ and $b\ne0$. Comparing coefficients and using $e_a e_{-a}=4/3$ gives
$$
 k=\tfrac43 u b,\qquad b=\operatorname{adj}(H_a)v
 =\pm\operatorname{adj}(B)v/\ell .
$$
In the last equality the adjugate of the rank-one update kills $v$. This argument gives the signed line as well as the scale in terms of a global derivative. It uses no equality of characteristic ideals.

The [strict-height check](../precision/README.md#the-projective-argument) gives $v_3(M)=3$ and $v_3(z(P))=v_3(\ell)=1$. Thus $v_3(z(b))=2$. The localization of $b$ is nonzero and
$$
 u=2 \quad\Longleftrightarrow\quad z(k)=\tfrac83 z(b).
$$

## A finite local test from the unit itself

Let $N=3^n$ with $n\ge1$, and use Tate duality with the Weil pairing, valued in $\mathbf Z/N$ after multiplying the invariant by $N$. Here $\mathbf Z/N$ denotes $\mathbf Z/N\mathbf Z$, with $j/N\bmod 1$ sent to $j\bmod N$. Order the factors compatibly with the dual exponential in BKS §6.3. Pick
$$
 h_n\in H^1(F_n,E[N]),\quad
 \langle h_n,\operatorname{res}_n P\rangle_n=1,\qquad
 D_n=-\sum_{j=0}^{N-1} j\gamma^j.
$$
Points in a pairing mean their Kummer classes. Such a dual exists by [local duality](https://www.jmilne.org/math/Books/ADTnot.pdf#page=48). Indeed $P$ generates the local completion at 3, and restriction is injective by inflation–restriction since $E(F_n)[3]=0$ by the [local degree-eight argument](../selmer/README.md#2-the-point-field-and-the-cohomological-injection). In the group ring $D_nT=\sum_j\gamma^j-N$. Hence
$$
 D_n Z_n=\operatorname{res}_n k\bmod N,\qquad
 t_n:=\langle D_n^\# h_n,Z_n\rangle_n=z(k)/z(P)\bmod N ,
$$
where $\#$ inverts group elements and $Z_n$ is localized. This uses restriction of corestriction on $W_n$. Thus $t_n$ is independent of the chosen dual. Choosing $h_n$ from Kummer **points** fails, since they annihilate one another.

The same $t_n$ can be defined using just the normalized Pollack–Rubin elliptic unit and local cohomology. Use $K=\mathbf Q(i)$, $K_3=\mathbf Q_3(i)$ and $\mathcal O=\mathbf Z_3[i]$. Here 3 is inert, $E$ has CM by $\mathbf Z[i]$ and the hypotheses of [Pollack–Rubin (PR) §1](https://arxiv.org/pdf/math/0509604#page=4) hold. Normalize their Theorem 5.1 generator to period $\Omega$ and call it $\epsilon$. For $h\in H^1(F_n,E[N])$ form $U_n(h)$ as follows.

1. Restrict $h$ to $J=K_3 F_n(E[N])$. It becomes a homomorphism from the absolute Galois group to $E[N]$.
2. Evaluate on the local Artin images of the $J$-components of a norm-compatible lift of $\epsilon$. More precisely write the lift as a sum of $u\otimes\lambda$ as in PR Definition 1.1, with $\lambda:E[3^\infty]\to K_3/\mathcal O$ an $\mathcal O$-linear functional. Sum $\lambda(h(\operatorname{rec}_J u_J))$ and identify $N^{-1}\mathcal O/\mathcal O$ with $\mathcal O/N$ by multiplication by $N$. Use PR's Artin convention.

The inverse twist and equivariance of the restricted cocycle ensure descent to the coinvariants defining $\epsilon$. Norm compatibility and functoriality of Artin maps make this unchanged if $J$ is enlarged within the torsion tower, including enlarging the cyclotomic layer and restricting $h$. The field $J$ is in that tower by the Weil pairing. We claim
$$
 U_n(h)=\langle h,Z_n\rangle_n\quad\text{in }\mathcal O/N.
$$

**Proof on points.** Write $\exp^* Z_n=A_n\omega$. For each character $\chi$ of the local layer group $G_n$, the Fourier sum of the integral Tate evaluations at $X^\sigma$ for $\sigma\in G_n$ with weights $\chi(\sigma)$ is
$$
 \left(\sum_\sigma\chi(\sigma)\sigma z(X)\right)
 \left(\sum_\tau\chi^{-1}(\tau)\tau A_n\right).
$$
This is the field trace pairing of the logarithm and dual exponential, expanded before reduction. The second parenthesis equals $L(E,\bar\chi,1)/\Omega$ for $\chi\ne1$ by [BKS (6.3.2) and Theorem 6.10](https://kurihara.math.keio.ac.jp/bks4.pdf#page=45). Indeed evaluating their Coleman map multiplies this parenthesis by the nonzero $\tau(\chi)/a^m$ at conductor $3^m$, which cancels the same factor in interpolation. At the trivial character both sides of the comparison vanish by $L(E,1)=0$. [PR Theorem 5.1](https://arxiv.org/pdf/math/0509604#page=10) applied with $\chi^{-1}$ gives the identical Fourier sum for their pairing. Take compatible evaluations for every denominator before Fourier inversion in characteristic zero, then reduce modulo $N$. This also fixes any duality sign if opposite Artin conventions are used. No factor two occurs, since we restrict a class to $K_3 F_n$ for evaluation on units, without taking a second Tate invariant over that field.

**Extension to arbitrary cohomology.** Every $h$ becomes Kummer after restriction to some $F_m$. To see this, the obstruction lies in $H^1(F_n,E)[N]$, dual to $E(F_n)/N$. Its restriction is dual to trace on points. These traces eventually vanish modulo fixed $N$.

* The residue group has order four. On the formal group $v_3([3]t)\ge\min(1+v_3(t),9v_3(t))$ by supersingularity. Starting with $v_3(t)\ge3^{-m}$, after $\lceil m/2\rceil$ iterates the valuation is at least 1. The formal logarithm then has valuation at least 1, so before iteration its valuation is at least $1-\lceil m/2\rceil$.
* The trace of integers from $F_m$ to $F_n$ is in $3^{m-n}\mathcal O_{F_n}$ by tracing powers of the primitive root in the full cyclotomic extensions (the tame involution commutes with trace). Thus logarithms of traces have valuation at least $1-\lceil m/2\rceil+m-n$, tending to infinity. The log on the fixed formal group is injective by absence of 3-torsion and has open image. This proves the required divisibility.

Now apply the point comparison at the higher layer and descend by norm compatibility on units and the projection formula on Tate pairings. The assertion follows. In particular the argument requires no identification of the two **global** Euler systems.

## What remains to prove

Substituting $h=D_n^\# h_n$ yields a local Artin evaluation with the following arithmetic target
$$
 u=2 \quad\Longleftrightarrow\quad
 U_n(D_n^\#h_n)^2\equiv
 \left(\frac{8 M}{3\ell z(P)}\right)^2\bmod 3^n
 \quad\text{for every } n\ge1.
$$
Indeed the target is a unit, and the two sides differ multiplicatively by $u^2/4$. Squaring removes height sign conventions and the known $u\equiv2\bmod3$ excludes $-2$. Even one congruence at level $n$ is equivalent to $u\equiv2\bmod3^n$. This transfers the question to a single weighted local reciprocity value per precision. The auxiliary torsion field can be large, and no claim of computational speedup is made.

An ideal calculation cannot supply this value. Even with the main conjecture, [BKS Theorem 7.3](https://kurihara.math.keio.ac.jp/bks4.pdf#page=55) supplies the class relation only up to units, and their Conjecture 4.15 includes the full order of Sha. Likewise the [rank-two CM preprint of Calonge Fabregat](https://arxiv.org/abs/2611.09192) assumes a split prime. Replacing the normalized generator by a unit multiple rescales all $t_n$. We still lack a computation of the specified Artin action from the rational-point regulator without the interpolation substitution.

## Reproduce

From the repository root with Python 3.10+ run

```sh
python3 -B research/cyclotomic/reciprocity/check.py | diff -u research/cyclotomic/reciprocity/replay.txt -
```

The check verifies the root factors on a basis over $\mathbf Q(\sqrt{-3})$ and all cyclic coefficients through $n=10$. It computes the **right side only** from the [formal heights](../heights/README.md) through ten trits and separately from the [denominator heights](../unit/README.md) through seven. The inputs for $M$ at precision $3^{14}$ allow division by 27 with eleven trits left. Neither elliptic units nor Kato classes are computed in this script. The comparisons and the cohomological argument are outside Lean.
