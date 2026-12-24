# 13B–C · Normalization of the signed pair on $E_{34}$

Vela · independent review · `codex/vela-13bc-period` · fetched base `9fba8c5a6219760303123c3d2a2ce391f744de02`

**Proposition.** Let $E:y^2=x^3-1156x$. Use the trivial tame branch, the generator $4$ of $1+3\mathbf Z_3$, and $Y=1+T$. Orient the real period positively. The pair reconstructed in 13C from the paired symbol below satisfies
$$
 (F^+,F^-)=2\big(L_3^+(E,T),L_3^-(E,T)\big)
$$
when the right side uses the period in [Pollack, section 5.2.1, pp. 541–542](https://rpollack9974.github.io/web/Papers/On_the_padic_Lfunction_of_a_modular_form_at_a_ss_prime.pdf#page=19). With the least positive real period on both sides, the factor becomes one. This comparison uses Pollack's analytic construction and integrality theorem. The abstract reconstruction has a [separate Lean proof](../../cyclotomic/interpolationformal/README.md).

## The real period and the paired symbol

The [model is minimal](../../cyclotomic/scalar/README.md#local-factors-from-the-equation), with invariant differential $\omega=dx/(2y)$ and conductor $N=18496=136^2$. The three real roots give two real components. Going out and back on the identity component gives the primitive positive real cycle. Its period is
$$
 \Omega=\int_{34}^{\infty}\frac{dx}{\sqrt{x^3-1156x}}
 =\frac{\mathrm B(1/4,1/2)}{2\sqrt{34}}.
$$
The substitution is $t=(34/x)^2$. Translation to the other component preserves the absolute differential. Pollack doubles the primitive invariant homology period in the disconnected case, so $\Omega_{\rm P}^+=2\Omega$.

For the normalized weight-two form $g$ of $E$, write
$$
 I(x)=2\pi i\int_{i\infty}^{x}g(z)\,dz,\qquad
 s(x)=\operatorname{Re} I(x)/\Omega,\qquad f(x)=2s(x).
$$
By the reality of the Fourier coefficients, $I(-x)=\overline{I(x)}$. Pollack's [positive modular symbol, section 2.2](https://rpollack9974.github.io/web/Papers/On_the_padic_Lfunction_of_a_modular_form_at_a_ss_prime.pdf#page=7) averages these two values before dividing by his period. Thus $[x]^+_{\rm P}=s(x)/2=f(x)/4$. This plus refers to complex conjugation. Both supersingular signs below use this same real symbol.

The group of units modulo $b=3^{n+1}$ consists of $\pm4^j$, $0\le j<3^n$, since $v_3(4^{3^i}-1)=i+1$. Put
$$
 \Theta_n(Y)=\sum_{j<3^n} f(4^j/b)Y^j .
$$
The two units per exponent account for the factor two in $f$. The independent choice of real period accounts for the factor two in the proposition.

## From the Hecke equation to the Lean input

Reduction modulo three gives the three affine points with $y=0$ and the point at infinity, so $a_3=0$. The weight-two Hecke equation is
$$
 3g(3z)+\tfrac13\sum_{j=0}^{2}g((z+j)/3)=0 .
$$
Integrating from infinity and using decay at the cusps yields the exact identity
$$
 f(3x)+\sum_{j=0}^2 f((x+j)/3)=0 .
$$
Fourier periodicity gives $f(x+1)=f(x)$. The [level-32 Manin calculation and twist identity](../../cyclotomic/vela/README.md#exact-arithmetic-input) give $4f(x)\in\mathbf Z$ on all rational cusps. In particular $f$ takes values in $\mathbf Z_3$.

One may instead use [Pollack, Remarks 5.4–5.5](https://rpollack9974.github.io/web/Papers/On_the_padic_Lfunction_of_a_modular_form_at_a_ss_prime.pdf#page=20) for integrality on the required nonintegral ternary cusps alone. The equation at zero and evenness give $f(0)=-f(1/3)$. Extend the restriction to $\mathbf Z[1/3]$ by zero elsewhere in $\mathbf Q$. Each substitution in the two symbol laws preserves both subsets. This supplies the same rows to `SignedInterpolation.Symbol` even if integrality at other denominators is unavailable.

In [Interpolation.lean](../../cyclotomic/interpolationformal/Interpolation.lean), `Symbol.fiberTrace` applies the Hecke equation to the three lifts. At $n=k+1$ the Lean root index is $k$ and the symbol denominator is $3^{k+2}$. One may take $S=\mathcal O_{\mathbf C_3}$, $K=\mathbf C_3$ with their usual topologies and the natural inclusions, and choose roots of order $3^{k+1}$ independently for each $k$. The specialization to these rings is mathematical. The formal theorem quantifies over supplied rings, maps and roots.

## Primitive interpolation and signs

Let $n>0$, $\chi(4)=\zeta$ of order $3^n$ and $\chi(-1)=1$. Its conductor is $b$, one power larger than the order. Let $\alpha^2=-3$. The distribution in [Pollack, sections 2.2–2.3, pp. 530–531](https://rpollack9974.github.io/web/Papers/On_the_padic_Lfunction_of_a_modular_form_at_a_ss_prime.pdf#page=8) assigns to $a+b\mathbf Z_3$ the mass
$$
 \alpha^{-n-1}[a/b]^+_{\rm P}
 -\alpha^{-n-2}[3a/b]^+_{\rm P}.
$$
The second summand is constant on each fiber modulo $b/3$, where $\chi$ sums to zero by primitivity. Summing the first over $\pm4^j$ therefore gives
$$
 2L_3(E,\alpha,\zeta-1)=\alpha^{-n-1}\Theta_n(\zeta).
$$
This computation fixes the character direction directly. In the complex formula of Proposition 2.11 the same numerator is $\Theta_n(\zeta)=\tau_b(\chi)L(E,\bar\chi,1)/\Omega$, using $\tau_b(\chi)\tau_b(\bar\chi)=b$ for even $\chi$ and matching algebraic embeddings. Here $\tau_b(\chi)=\sum_{a\bmod b}\chi(a)e^{2\pi ia/b}$. Using a Gauss sum at $3^n$ would fail because $\chi$ does not factor through that modulus.

By [Pollack, Lemma 4.1](https://rpollack9974.github.io/web/Papers/On_the_padic_Lfunction_of_a_modular_form_at_a_ss_prime.pdf#page=14) and [Theorem 5.6](https://rpollack9974.github.io/web/Papers/On_the_padic_Lfunction_of_a_modular_form_at_a_ss_prime.pdf#page=20),
$$
 L_3(E,\alpha,T)=L_3^+\ell^++\alpha L_3^-\ell^-,
 \qquad
 \ell^\pm=\tfrac13\prod_{i\in I_\pm}\frac{\Phi_{3^i}(Y)}3 ,
$$
where $I_+$ consists of positive even indices, $I_-$ of positive odd indices and both $L_3^\pm$ are integral. At $\zeta$ the factor of index $n$ kills one logarithm. Higher factors equal three before division. The surviving logarithm has value $B_n(\zeta)/3^{1+\lfloor n/2\rfloor}$ for
$$
 B_n(Y)=\prod_{\substack{1\le i<n\\i\not\equiv n\bmod2}}\Phi_{3^i}(Y).
$$
For $n=2h+1$ the plus coefficient is multiplied by this logarithm alone. For $n=2h>0$ the minus coefficient is multiplied by $\alpha$ times this logarithm. In both cases the multiplier to recover the signed value from the row, apart from $B_n^{-1}$, is $3^{h+1}/\alpha^{2h+2}=(-1)^{h+1}$. Consequently
$$
 2L_3^{s(n)}(E,\zeta-1)
 =(-1)^{\lfloor n/2\rfloor+1}\frac{\Theta_n(\zeta)}{B_n(\zeta)},
 \qquad s(2h+1)=+,\quad s(2h)=- .
$$
This agrees with the parity and exponents in [Pollack–Rubin, section 7, (10)–(11)](https://arxiv.org/pdf/math/0509604#page=14) after fixing the period and conductor explicitly. It is exactly the pair of primitive equations in `Symbol.field_interpolation`, with branch indices $0,1$ respectively. Uniqueness proves the proposition.

As a check at augmentation, the Hecke equation at $0$ and $1/3$ gives $\Theta_0(1)=\Theta_1(1)=-2s(0)$. The signs at levels zero and one are both negative, so $F^+(0)=F^-(0)=2s(0)$. This matches [Pollack–Rubin (12)](https://arxiv.org/pdf/math/0509604#page=14) for $p=3$ in the least-period convention. Since $s(0)=0$ on this curve, this check alone cannot detect a common scaling error.

## Independent finite check by direct Fourier expansion

[check.py](check.py) works on the level-$18496$ form itself. It uses PARI only for reduction data, root number and the integer coefficients $a_m$ from `ellan`. It uses no modular-symbol implementation, twist translation, heights or signed target digits to evaluate the cusps. The exact rational grid $4f\in\mathbf Z$ comes from the earlier Manin argument. Without that input the calculation gives rigorous enclosures only.

For $a$ prime to $b$, take $k\equiv-(Na)^{-1}\bmod b$. Choose $A$ so $Ab-Nka=1$. The product of the matrix with rows $(A,a),(Nk,b)$ and the Fricke matrix sends $z$ to
$$
 \frac ab-\frac1{Nb^2(z-k/b)}.
$$
It maps infinity to $a/b$ and the point over $k/b$ of height $y=1/(b\sqrt N)$ to the point over $a/b$ of the same height. The root number is $+1$, hence the weight-two Fricke eigenvalue is $-1$. Reversing the second path then adds the two Fourier primitives. With $\rho=e^{-2\pi y}$,
$$
 f(a/b)=\frac2{\Omega}\sum_{m\ge1}\frac{a_m\rho^m}{m}
 \big(\cos(2\pi ma/b)+\cos(2\pi mk/b)\big).
$$
The local Hasse bounds and Euler recurrence imply $|a_m|\le d(m)\sqrt m\le2m$, where $d(m)$ counts divisors. At $M=8b\sqrt N$ the absolute truncation error is at most $8\rho^{M+1}/((1-\rho)\Omega)$. The script uses 160-bit Arb arithmetic, includes this error, checks radius below $10^{-14}$ and isolates a unique point of the quarter-integer grid. Every observed paired symbol is integral. It checks level zero and all **1,092** positive-level symbols through $n=6$ ($b=2187$, $M=2\,379\,456$ at the endpoint), then compares with the [exact archive](../../cyclotomic/vela/theta.json).

A rank-zero control avoids the vanishing central value of $E_{34}$. On $E_1:y^2=x^3-x$ the Fricke eigenvalue is $-1$ and the conductor is 32. At $x=0$ both halves of the path use $\rho=\exp(-2\pi/\sqrt{32})$. Truncating each at 128 terms with the same geometric bound places $L(E_1,1)/\Omega_1$ within $10^{-35}$ of $1/4$ and the full-period ratio within $10^{-35}$ of $1/8$. The [beta-integral argument](../../cyclotomic/vela/README.md#exact-arithmetic-input) gives the exact control value.

The [transcript](replay.txt) gives the six signed residues. Exact polynomial division checks the opposite product, the trace and the vanishing of the lower distribution term at primitive characters. For the unreduced signed quotient $P$, $P(1)=0$ and $D_n'(1)$ is divisible by $D_n(1)$, so $P''(1)/2$ gives the corrected residue under the [double-zero argument](../../cyclotomic/vela/README.md#why-the-double-zero-holds-at-all-levels). At level three reducing first modulo $D_3$ gives $(-18,-126,-634)$ in degrees zero through two. The corrected residue is $2\bmod9$.

| Check | Outcome |
|---|---|
| Least-period pair at levels five and six | $(20,15)\bmod27$ |
| Full-period pair at the same cutoff | $(10,21)\bmod27$ |
| Invert the generator | The quadratic residues are unchanged. At level three the coefficient of $Y$ in the row changes from $8$ to $2$. |
| Swap the parity products in the denominator | The product would contain $\Phi_{3^n}$ and vanish at the interpolation point. |

Run with PARI/GP 2.19.1 and Python 3.10+ with `python-flint==0.9.0`, setting `FLINT_PYTHON` if needed.

~~~sh
sh research/manuscript/normalization/check.sh "$(command -v gp)"
~~~

The comparison establishes the normalization under the indicated modularity and analytic theorems. The finite replay checks a separate numerical route to the rows. Neither step identifies a BSD scalar or a different signed basis.
