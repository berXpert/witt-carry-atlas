# 13.8 · What forces signed cancellation for $E_{34}$?

[3-descent](../selmer/README.md) · [Arithmetic scalar and basis](../scalar/README.md) · [Formal carry criterion](../transport/README.md) · [Numerical replay](results.txt)

For $E:y^2=x^3-1156x$ at $p=3$, separate three questions.

1. **What is the 3-primary part of Sha?** The independent descent gives $\dim_{\mathbf F_3}\operatorname{Sel}_3(E/\mathbf Q)=2$, exhausted by rational points. Thus $\mathrm{Sha}(E/\mathbf Q)[3^\infty]=0$. This uses a certified number field computation and no analytic input. The [2-descent and height enumeration](../scalar/README.md) also give $\mathrm{Sha}[2^\infty]=0$ and a basis $P=(-2,48), Q=(-16,120)$ modulo torsion.
2. **Why should the two signed pairs be proportional?** Below we derive the projective comparison from a vector leading-term theorem and Kato's common multiplier, with the signed interpolation and height identifications made explicit. This is a research argument using external theorems. The [Lean result](../transport/Carry.lean) independently characterizes the required carry at every step. An explicit family shows why local transport and reflection alone cannot supply that carry.
3. **Is the exact scalar 2?** The arithmetic prefactor is 2 in the least-period convention. The measured scalar agrees modulo $3^{24}$. A common 3-adic unit remains undetermined in the theorem. Neither the scalar's exact value nor finiteness or triviality of the whole of Sha follows.

## The projective argument

Write $T=\gamma-1$ with cyclotomic value $4$, $\ell=\log_3(4)$, $\omega=dx/(2y)$, $\eta=x\omega$, and $\varphi=F/3$, where $F$ is crystalline Frobenius. The model is minimal, 3 is good and the four points of the reduction give $a_3=0$. In particular $\varphi^2=-1/3$. We work on the trivial tame branch throughout.

**Two external inputs.** We give numbering for the [Perrin-Riou preprint](https://arxiv.org/pdf/math/0109227), which differs from the published numbering. Let $f(T)$ generate the arithmetic vector module and let $\mathcal L(T)$ be the analytic Dieudonné-valued series.

* [Theorem 2.2.1, p. 6](https://arxiv.org/pdf/math/0109227#page=6) gives order at least the compact Selmer rank, with equality for nondegenerate strict height. In that case the leading vector after removing the Euler operator spans the regulator line. Crucially, [the notation immediately before §1.3](https://arxiv.org/pdf/math/0109227#page=4) requires **one scalar on the vector**. See also [Castella, Lemma 2.3.2 and Theorem 2.4.1](https://web.math.ucsb.edu/~castella/Coates.pdf#page=6) for the corrected determinant normalization and odd-prime hypotheses. Two separate comparisons of signed valuations would be insufficient.
* [Theorem 3.1.2, pp. 10–11](https://arxiv.org/pdf/math/0109227#page=11) gives $3^e\mathcal L=g f$ with a scalar Iwasawa series $g$. Only this weaker version is needed. Equivalently, the vector definition with Kato's class in [Castella, Definition 2.2.2 and Remark 3.2.2](https://web.math.ucsb.edu/~castella/Coates.pdf#page=5) places both root functions over the same scalar quotient. We require neither surjectivity of the CM representation nor equality of characteristic ideals.

**Strict height.** Write $z=(l,t)=(\log_E P,\log_E Q)$, and let $B$ be the polarized Bernardi matrix of [13.6](../heights/README.md). The [short check](check.py) recomputes
$$
(l,t,B_{11},B_{12},B_{22})\equiv (6,6,0,3,3)\pmod 9.
$$
The compact 3-Selmer group is the completed Mordell–Weil group by the descent. The logarithm identifies the local completion with $3\mathbf Z_3$ since the group of the reduction has order four. The kernel of localization has basis $w=(t,-l)/3$. Then $B(w,w)\equiv6\bmod9$. Indeed $w\equiv(2,1)\bmod3$ and $3\mid B$. This proves nondegeneracy on the strict line. The check needs only the lowest digits of the arithmetic calculation. No derivative or proportionality test enters.

**Height convention.** Use the Bernardi height dictionary of [Stein–Wuthrich §4, Lemmas 4.2–4.3 and the note after Theorem 6.2](https://wstein.org/papers/shark/shark.pdf#page=16) as in [13.6](../normalization/README.md). Their non-CM and large-prime divisibility results play no role here. For $\nu=a\omega+b\eta$ the matrix is $azz^t+bB$ (view $z$ as a column), with $B$ from $2\log_3(d/\sigma)/m^2$. The alternating pairing satisfies $[\omega,\eta]=1$. The rank-two regulator $r$ is specified by
$$
[r,\nu]=\det(azz^t+bB)/b,\qquad
r=(\det B)\omega-9 B(w,w)\eta.
$$
Here $b\ne0$. Division by $b$ is essential. The mixed term is exactly the strict-height computation above.

Perrin-Riou §1.3 prints $h_\omega=-\log_E^2$. When using that sign, the Bernardi formula must use the corresponding overall sign. To check the relative sign, translate $x$ to $x+c$ for integral $c$. Then $\eta$ becomes $\eta+c\omega$, the reduced denominator is unchanged, and $(\log\sigma)''=-x$ gives $\sigma_c=\sigma\exp(-cz^2/2)$ in logarithm coordinates. Thus $2\log(d/\sigma_c)/m^2$ adds $c\log_E^2$. Linearity in $\nu$ forces the same sign on both heights. Simultaneous negation leaves a rank-two determinant unchanged. Polarizing without the half multiplies it by four, also irrelevant to the line. This argument uses the Bernardi identification for translated models. Flipping only $h_\omega$ while retaining $B$ would change the line.

**Analytic convention.** The [13.3 interpolation and Fricke argument](../vela/README.md) gives $L^\pm\in T^2\mathbf Z_3[[T]]$ and $A^\pm=[T^2]L^\pm$, with $A^+\equiv2\bmod3$. In the [Pollack convention of 13.6](../normalization/README.md), $\mathcal L$ is, up to a common period factor,
$$
 L^+\lambda^+\omega-L^-\lambda^-F\omega,\qquad \lambda^\pm(0)=1/3.
$$
Indeed the primitive-character specialization in [Perrin-Riou §1.2](https://arxiv.org/pdf/math/0109227#page=3) kills the imprimitive sum, leaving $\varphi^{n+1}\omega$ times the normalized character sum at conductor $3^{n+1}$. Its projections onto the two eigenlines give the powers $\alpha^{-n-1},\beta^{-n-1}$ used in the signed splitting. The common real period factor and inversion of the generator do not affect the quadratic line. Thus $\mathcal L$ has order exactly two.

Here the character comparison uses **growth**. For clarity, take the Gauss norm at $\rho_n=3^{-1/3^n}$. Each projected Perrin-Riou series has norm $O(3^{n/2})$ by the order-$1/2$ distribution bound of §1.2. Equivalently coefficients $O((j+1)^{1/2})$ give this estimate by maximizing $(j+1)^{1/2}\rho_n^j$. On the signed side the bounded series have norm at most one. For $i\le n$, $\Phi_{3^i}(1+T)/3$ has norm at most 3, and for $i>n$ its norm is one since the roots have absolute value $3^{-1/(2\cdot 3^{i-1})}>\rho_n$. Each logarithm therefore also has norm $O(3^{n/2})$, since it uses only one parity. If the difference of corresponding projections after period matching were nonzero, write $bT^k$ for its first term. It vanishes at the primitive roots minus one through level $n$, so on this disc divide by
$$
 U_n=\prod_{i=1}^n\Phi_{3^i}(1+T).
$$
All these roots are simple and inside the disc. The quotient has first term $(b/3^n)T^k$. Multiplicativity of the Gauss norm and $\|U_n\|_{\rho_n}=\rho_n^{3^n-1}$ give a lower bound $|b|_3\,3^n\rho_n^{k+3^n-1}$ for the difference, contradicting the upper bound. Thus the character comparison identifies the series. Without a growth restriction one could add a multiple of $\log(1+T)$ undetected by finite-order characters.

**Conclusion.** Put $\pi(u\omega+vF\omega)=(3u,-3v)$. The leading vector theorem gives
$$
[T^2]f\ \in\ \mathbf Q_3^\times(1-\varphi)^2r/\ell^2 .
$$
Indeed $1-3^{-1}\varphi^{-1}=1+\varphi$ and $(1-\varphi)(1+\varphi)=4/3$. This converts the operator of Theorem 2.2.1 to $(1-\varphi)^2$ up to a common scalar. Both vector orders are two, so comparison in $3^e\mathcal L=gf$ forces $g(0)\ne0$. Apply $\pi$ to both leading vectors. The analytic one gives the line of $A$, and the arithmetic one gives the line of
$$
 R=\pi((1-\varphi)^2r)/\ell^2.
$$
The [arithmetic computation](../heights/README.md) gives $R^+\equiv1\bmod3$ and $R^-\equiv0\bmod3$. Therefore, with these external identifications,
$$
 A=uR,\qquad u=A^+/R^+\in\mathbf Z_3^\times,\qquad
 \Delta=A^+R^--A^-R^+=0\quad\text{in }\mathbf Z_3.
$$
This is a deduction from the vector theorems with the above comparison conventions, independent of the 24-trit test. The vector theorems and the comparison of heights remain outside Lean. The argument leaves $g(0)$ undetermined.

## From the vector to a carry at every layer

At precision $n\ge1$, take the signed representatives $P_{2n-1},P_{2n}$ of [13.3](../vela/README.md). They obey $P_{s+2}-P_s=T D_s H_s$ for integral $H_s$ with $D_s$ the product of same-parity cyclotomic factors through $s$. Since $D_s(0)=3^n$ and $D'_s(0)/3^n=\sum_{i=s,s-2,\ldots>0}3^{i-1}$,
$$
 \frac{[T^2]\left(P_{s+2}-P_s\right)}{3^n}
 =H_s'(0)+H_s(0)\sum_{i=s,s-2,\ldots>0}3^{i-1}.
$$
This gives coherent integer lifts for the archived integral rows, or one can take the canonical residues of the quadratic coefficients at every level. For a general 3-integral representative, reducing before the digit step requires keeping the old quotient. The next canonical digit is the displayed expression **plus** $([T^2]P_s-\text{old residue})/3^n$, reduced modulo 3. This supplies the analytic half of the stream independently of any regulator.

Write $(a,b,x,y)$ for the canonical reductions of $(A^+,A^-,R^+,R^-)$ modulo $m=3^n$. Denote the next digits by $(i,j,k,l)$ respectively. The common multiplier supplies **explicit carry witnesses**
$$
 e_n^+=(a-ux)/m,\quad e_n^-=(b-uy)/m,\qquad
 C_n=e_n^+y-e_n^-x .
$$
The two errors are 3-integral because of the vector comparison. The combination equals the rational number $(ay-bx)/m$, whose denominator is a power of 3. Hence $C_n$ is an ordinary integer. Substitution of $3e_{n+1}^+=e_n^++i-uk$ and $3e_{n+1}^-=e_n^-+j-ul$ cancels $u$ and yields
$$
 3C_{n+1}= C_n+iy+al-jx-bk+m(il-jk).
$$
The first trits are $(2,0,1,0)$ and $C_1=0$. Thus **at every step** $j\equiv C_n+2l\bmod3$. Conversely this one-trit condition suffices at every step by [the Lean induction](../transport/README.md) and $\bigcap_n3^n\mathbf Z_3=0$. This form predicts the minus digit without evaluating a minus derivative. For example $C_4=-11$ and $l=1$ predict $j=0$ at the fifth trit. Omitting $m(il-jk)$ in the update first gives an incorrect predicted minus digit at the sixth trit. The formal result concerns integer streams, with their connection to the curve supplied here.

## A limitation even with reflection and trace

Fix any cutoff $N\ge1$. Here $Y=1+T$ and $h\in\mathbf Z_3$ satisfies $4^h=18496^{-1}$, so reflection at level $s$ sends an exponent $j$ to $h-j\bmod 3^s$. Let $d=\sum_{i=2,4,\ldots,2N}3^{i-1}$. Perturb only the minus series by
$$
 K(Y)=Y^{h/2+1/8-d}\, D_{2N}(Y)\,(Y+Y^{-1}-2).
$$
The binomial power is integral. The constant and linear terms vanish and $[T^2]K=3^N$. Add to every **even** row $s=2r$ the element
$$
 \delta\Theta_s=(-1)^{r+1}B_s K\bmod (Y^{3^s}-1)
$$
where $B_s$ is the product of odd factors below $s$. Exponents in the cyclic ring are reduced modulo $3^s$, including the 3-adic exponent. Leave odd rows unchanged.

* Through $s=2N$ the change is zero. The factors $B_s D_{2N}$ include every level through $s$, and $Y+Y^{-1}-2=T^2/Y$ supplies $T$.
* The augmentation stays zero. The trace to level $s-1$ equals $-\Phi_{3^{s-1}}(Y)\delta\Theta_{s-2}$ there, by $B_s=\Phi_{3^{s-1}}B_{s-2}$ and the sign change. A difference modulo $Y^{3^{s-2}}-1$ is killed by that multiplier. The initial change at level 2 vanishes.
* Each cyclotomic factor is reciprocal with half-degree $3^{i-1}$. The total reflection exponent of the product including the shift is $h+1/4+2(9^r-1)/8=h+3^s/4\equiv h\bmod 3^s$. Thus Fricke reflection also holds.
* Dividing the row congruence by $B_s$ recovers $K$ modulo $TD_s$. Hence the next analytic minus digit changes by one. With fixed regulators the determinant changes by $-3^N R^+$, nonzero modulo $3^{N+1}$.

These synthetic rows obey the stated relations. They need not come from a modular form. This refutes the inference from any finite prefix plus those relations alone. [check.py](check.py) tests the construction against the original rows for $N=1,2,3$ through the first changed layer in each case.

## Testing the scalar further

[extend.gp](extend.gp) repeats the [13.7 normalization](../regulators/README.md) on the same PARI backend at working precisions 32 and 40. The factor 4 in the derivative denominator accounts for the Taylor factorial and the twist correction. The two runs agree at the requested 24 absolute trits after all divisions. For $M=3^{24}=282429536481$ the [archived result](extended.json) in plus, minus order is

| Pair | Plus | Minus |
|---|---:|---:|
| $A$ | 134448320414 | 277857357900 |
| $R$ | 67224160207 | 138928678950 |

The unique scalar modulo $M$ is 2. The two working precisions check stability within one implementation. Independent exact modular symbols still stop at five trits and the independent Bernardi regulator replay at ten. This finite experiment does not settle the common unit. In particular $A'=(2+M)R$ gives the same residues and exact cancellation for a different scalar.

With **both** finite Sha and the exact supersingular 3-adic BSD formula, the [odd-square argument](../scalar/README.md) would now give
$$
 \#\mathrm{Sha}=1\quad\text{or}\quad
 \#\mathrm{Sha}\ge (2M-1)^2=319065772306360321307521 .
$$
This is a conditional lower bound on a nontrivial candidate, never an upper bound on Sha. The next arithmetic question is whether the common multiplier can be normalized independently of the measured leading term. Any argument unchanged under rescaling by $1+3^{24}$ cannot decide that question.

## Reproduce

From the repository root with Python 3.10+, the pinned Lean toolchain and optionally PARI/GP 2.19.1, run

```sh
sh research/cyclotomic/precision/check.sh
sh research/cyclotomic/precision/check.sh --gp "$(command -v gp)"
```

The first run uses archived 24-trit values and checks the elementary descent witnesses, scalar, strict height, Lean criterion and transport. The second additionally recomputes the class group certification required for the 3-descent and both extended derivative and regulator runs. For earlier independent inputs see the [13.7 full replay](../regulators/README.md#reproduction).

Base [fbad094](https://github.com/berXpert/witt-carry-atlas/commit/fbad094348bf6ee1baacd4371e45fe3d5f1919c1). See the [handoff](../../HANDOFF.md) for assignment heads.
