# 14.6 · Odd-primary bounds and the scalar on $E_{1513}$

Vela · `codex/vela-1513-unit` · fetched base `e8d3ec12333632d215caee0f56f977004af35f87`

**The only primary subgroup detected through 1000 is the one of order four at 2.** For $E:y^2=x^3-1513^2x$, the [previous 14.6 calculation](../sha1513/README.md) gave a full rational basis, the 2-primary group and the local prefactor $k_E=4$. Combining the three parallel investigations with that result gives
$$
 \bigoplus_{p\le1000}\mathrm{Sha}(E/\mathbf Q)[p^\infty]
 \simeq (\mathbf Z/2)^2.
$$
The primary bounds are computer-assisted research arguments using the theorems cited below, independent of BSD, GRH or finiteness of Sha. They apply to **167 odd primes**. Any remaining primary part starts at 1009 or above. The [2-isogenous curve](../factor1513/README.md) has the same odd-primary groups and trivial 2-primary group. If Sha is finite, its square order by the Cassels–Tate pairing now forces
$$
 \#\mathrm{Sha}(E/\mathbf Q)=4\quad\text{or}\quad
 \#\mathrm{Sha}(E/\mathbf Q)\ge 4\cdot1009^2=4\,072\,324.
$$
This dichotomy uses no leading-coefficient conjecture. Neither finiteness nor a uniform vanishing theorem above the cutoff follows.

| Primes | Certificate | Conclusion |
|---|---|---|
| [17](../at17/README.md) | Ordinary twist $E_{89}$, conductor $17^2$ for the test character, moments $(0,408,3640)$ | Quadratic residue $2\bmod17$, Selmer dimension two |
| [89](../at89/README.md) | Ordinary twist $E_{17}$, conductor $89^2$ for the test character, moments $(0,-13528,-420544)$ | Quadratic residue $70\bmod89$, Selmer dimension two |
| [Good odd primes through 31](../sha1513/README.md#odd-primary-checks) | Eight unit quadratic moments and a certified class group at 5 | All nine vanish |
| [Good primes above 31 through 1000](../good1513/README.md) | 156 unit quadratic moments out of 156, last prime 997 | All 156 vanish |

At each ramified prime $p$, untwisting puts the curve in the ordinary setting of [Bouganis–Venjakob, Corollary 2.6 and Theorem 2.7](https://arxiv.org/pdf/1006.1490#page=8). Both primes over the other odd bad prime have nontrivial quadratic inertia. This matters in identifying the strict Selmer module. The square presentation in each proof bounds the residual dimension $d$ by specializing the characteristic generator. Its valuation is at least $d/(p-1)$ and the primitive moment evaluation gives exactly $2/(p-1)$. Two rational Kummer classes exhaust this bound. A bare characteristic ideal without the presentation would leave a gap.

At the good primes the [Kim–Kurihara inclusion, Theorem 1.14](https://kurihara.math.keio.ac.jp/RefinedConjectures%28KimKuirhara%29.pdf#page=9) supplies a different implication. A nonzero primary subgroup would force the first-layer element into $(T)^2(p,T)$, contradicting a unit quadratic coefficient. The converse fails at 5. The prime cutoff 1000 matches the [earlier $E_{34}$ sweep](../../cyclotomic/primary/README.md) for comparison.

## One projected moment suffices

Use the least real period, generator 4 and the [previous signed coordinates](../factor1513/README.md#independent-27-trit-comparison). Set $l=\log_3(4)/3$. Let $Y$ be the determinant of the Bernardi height matrix on $P,Q$, let $Z$ be the mixed determinant in [height.py](../factor1513/height.py), and write $F\omega=3c\eta$. With $b=Y/9$ and $z=Z/(27c)$,
$$
 l^2 (R^+,R^-)=(2b+6z,2b-2z),\qquad
 l^2(R^++3R^-)=8b.
$$
The projection $(1,3)$ removes the entire mixed term. On a unit disc of the [level-96 lift](../../cyclotomic/independent/README.md#independent-analytic-computation) write $x_i/3+y_i/\alpha$ for the inner moments, $\alpha^2=-3$, and $w_i$ for the coefficients of $\log_3^2(w)/9$ in the local parameter. Define
$$
 S=-\sum_{\text{twist terms and oriented edges}}\chi\,\mathrm{sign}
     \sum_{i\ge0} w_i(x_i+y_i).
$$
Here $w$ is the translated unit argument in [projected.py](projected.py). The twist discriminant is 1513, with $\chi(3)=1$. The first split gives $(-y_i,-x_i/3)$, the twist factor is $1/4$ and the quadratic test contributes $1/2$. The exact double zero removes the linear term. Hence $S=8l^2(A^++3A^-)$.

Since $b$ is a unit, the projected ratio always exists. Under the [vector theorem and height identifications](../unit-tests/README.md#the-height-tie-on-both-samples) it is the common scalar. In particular
$$
 u=\frac{S}{64b},\qquad
 u=16\ \Longleftrightarrow\ S=1024b.
$$
This identity eliminates both the crystalline unit and the generator logarithm from the calculation. The remaining equality compares a modular-symbol moment with a rational-point determinant. The isogeny transports both sides unchanged and supplies no second equation to set the scale.

**Finite result.** The [comparison](comparison.txt) gives $u\equiv16\bmod 3^{70}$. It checks the earlier 27-trit signed values by projection on **each** side before comparing them. This extends one ratio, without claiming separate 70-trit computations of both signed rows.

* [Analytic side](projected.py) uses degree 81 modulo $3^{81}$, and ordinary logs through 162. For degree $j\ge82$, $j-2\lfloor\log_3 j\rfloor\ge74$ by the bound between successive powers of three. Division by nine leaves at least 72 trits. All retained coefficients are computed modulo $3^{81}$ before division. Each packed block is larger than $82(3^{81})^2$. The moment recursion checks stabilization. The [lift](../../cyclotomic/independent/lift.py) has 4353 signed contributions, 173 distinct transformations and 312 distinct input-edge and transformation pairs. We reuse each matrix and compute its action on an input once per step. The cache resets when the data change. The original and optimized lifts agree on all 192 edges at degrees 1, 3, 7 and 14 and give the same projected sum at degree 81.
* [Point side](raw.py) works modulo $3^{74}$ with parameters modulo $3^{148}$, formal indices through 37 and ordinary logs through 148. Omitted degrees $j\ge152$ cost at most $2\lfloor\log_3 j\rfloor$ trits against $j$. The parameter guard covers denominators of all retained terms. Both multiples 4 and 8 and both isogenous bases agree. Division by nine leaves 72 trits.
* [Real side](real.txt) repeats the [Arb proof](../sha1513/README.md#central-derivative-and-error-bound) at 900 bits with 180 duplication steps, Fourier cutoff 310000 and polynomial order 1050. The two analytic remainders sum to less than $10^{-89}$ before period and regulator division. It gives $|L''(E,1)/(2\Omega^+\operatorname{Reg}_\infty)-16|<10^{-88}$.

## What would force equality?

Write
$$
 a_3^*=\frac{u}{16},\quad
 a_\infty^*=\frac{L''(E,1)}{32\Omega^+\operatorname{Reg}_\infty},\quad
 M=3^{70},\quad C=16\cdot10^{88}.
$$
The stars distinguish these normalized ratios from Fourier coefficients. We have $a_3^*-1\in M\mathbf Z_3$ and $|a_\infty^*-1|<1/C$.

**A sufficient algebraic bound.** Suppose the two numbers are realizations of a common algebraic number, possibly via different embeddings. Let $P$ be its primitive irreducible polynomial over the integers and write $P(1+X)=\sum b_j X^j$. It suffices to prove
$$
 \max_{j\ge1}|b_j|\ \le\ (C-1)M.
$$
Indeed $M$ divides $b_0$ by 3-adic evaluation. Real evaluation bounds $|b_0|$ strictly below $(C-1)M\sum_{j\ge1}C^{-j}=M$. Thus $P(1)=0$, so irreducibility forces both ratios to equal one. This needs no degree bound. The existence of such a polynomial, even without the coefficient bound, remains an arithmetic hypothesis.

For a **common rational** $a/b$ in lowest terms, $b>0$, the sharper cutoff is $b\le CM$. Indeed $M\mid a-b$ and $|a-b|<b/C$ force $a=b$ in this range. The first excluded denominator already admits $1+M/(CM+1)$, which meets both precision tests and differs at the next trit. Thus a common rationality statement without a size bound would leave an ambiguity. The [rank-two CM work of Calonge Fabregat](https://arxiv.org/abs/2611.09192) studies a related comparison at ordinary primes $p\equiv1\bmod4$. It does not supply this comparison at 3.

**Conditional square gap.** If Sha is finite and the exact signed BSD formula holds, then $a_3^*=\#\mathrm{Sha}_{\rm odd}=n^2$ with $n$ positive and odd by the Cassels–Tate pairing. Then $n\equiv\pm1\bmod M$ because only one of $n\pm1$ can be divisible by 3. The first possible odd integer above one is $2M-1$, excluded by both 7 and 23. The integer $2M+1$ is coprime to $1000!$. Therefore either $u=16$ or
$$
 \#\mathrm{Sha}_{\rm odd}\ \ge\ (2\cdot3^{70}+1)^2.
$$
The lower bound only constrains a hypothetical nontrivial candidate under those assumptions. The computed primary information supplies no upper bound.

## Why finite interpolation leaves a unit

Here is a precise limitation even if one knows both signed values at **every** nontrivial character through a fixed layer $r\ge1$. Consider common multipliers $H\in\mathbf Z_3[[T]]^\times$ invariant under $1+T\mapsto(1+T)^{-1}$ and equal to one at every such character. Their constants run through exactly $1+3^r\mathbf Z_3$.

Indeed write $X=1+T$ and
$$
 D_r=X^{-(3^r-1)/2}\frac{X^{3^r}-1}{X-1}.
$$
The quotient here is a geometric polynomial. Its factors $\Phi_{3^j}(1+T)$ for $1\le j\le r$ are distinct distinguished Eisenstein polynomials. By power-series division each divides $H-1$ since the remainder vanishes at a primitive character. Successively removing the factors preserves vanishing at the other roots. The product therefore divides $H-1$, so $3^r\mid H(0)-1$. Conversely $1+tD_r$ works for any $t\in\mathbf Z_3$, since $D_r$ is invariant, vanishes at these characters and has constant $3^r$.

Both signed functions vanish to order two at zero. Multiplying both by $H$ leaves their characteristic ideals, reflection laws, specified character values and leading line intact. Applying the same change on the isogenous curve also respects their equality. It scales $u$ by $H(0)$. Even after imposing the 70-trit leading ratio, constants in $1+3^{\max(70,r)}\mathbf Z_3$ survive these particular tests. These are comparison series for limited data. They need not arise from the curve or interpolate untested layers. In particular this argument does not challenge uniqueness from full interpolation.

An exact proof could come from an arithmetic evaluation of $S=1024b$ or a comparison such as the bounded common polynomial above. Further primary exclusions alone cannot normalize a 3-adic generator.

## Replay

From the repository root run the previous [14.6 checks](../sha1513/README.md#reproduce) and the following continuation, or use [the chapter script](../README.md#reproduce) for both.

~~~sh
sh research/signed/unit1513/check.sh "$(command -v gp)"
sh research/signed/unit1513/check.sh "$(command -v gp)" --full
~~~

Use Python 3.10+ with assertions, C++17 and PARI/GP 2.19.1. The short replay runs both ramified-prime implementations, checks the full stored good-prime table with a fresh run through 47, recomputes both Bernardi determinants and checks the stored projection. The full replay also recomputes the entire sweep and PARI controls, the real interval with `python-flint==0.9.0` (set `FLINT_PYTHON` if needed), and the projected sum. Allow several minutes for the full replay. The logical deductions and the exact criteria are outside Lean.
