# 13.6–13.7 · The signed determinant for $E_{34}$ at 3

[Chapter 13](../README.md) · [Normalization](../normalization/README.md) · [Independent heights](../heights/README.md) · [Lean scope](../cancellation/README.md) · [Replay](results.txt)

For $E:y^2=x^3-1156x$ and the points $P=(-2,48)$ and $Q=(-16,120)$, we obtain the **signed 3-adic regulators**
$$
R=(R^+,R^-)\equiv(3304,22269)\pmod{59049}.
$$
The signed quadratic L-coefficients $A$ agree with $2R$ at the same precision. The determinant $\Delta=A^+R^--A^-R^+$ therefore vanishes modulo $3^{10}$. The plus regulator is a unit, so the scalar $A^+/R^+$ is uniquely determined modulo this power. Both minus entries have valuation one.

| Evidence for $A$ | Modulus | $A$ | $R$ | $\Delta$ modulo the indicated power |
|---|---:|---:|---:|---:|
| [13.3 exact layers 1–8](../vela/README.md) | 81 | (47, 69) | (64, 75) | 0 |
| Independent exact symbol backend through layer 10 | 243 | (47, 69) | (145, 156) | 0 |
| Overconvergent derivatives at two working precisions | 59,049 | (6,608, 44,538) | (3,304, 22,269) | 0 |

The last row is a finite PARI/GP computation. Only the first five trits were cross-checked with exact finite layers. The normalized pairs are inputs to the [Lean certificate](../cancellation/Determinant.lean). It proves the modular statements for the supplied four- and ten-trit data and their lifts. It does not verify the heights, interpolation, software or a 3-adic identity at infinite precision.

## Independent normalization

The generator is $4$ in $1+3\mathbb Z_3$. The period is the least positive real period of $\omega=dx/(2y)$, one real component. We use [Pollack–Rubin (10)–(12)](https://arxiv.org/pdf/math/0509604#page=14), plus first, with odd character layers feeding plus. The two components are in this specific basis. Labels alone do not identify them with a different signed basis.

Let $F$ be crystalline Frobenius and $r=(r_1,r_2)^t$ the height regulator in $(\omega,F\omega)$. In this basis $F=\left(\begin{smallmatrix}0&-3\\1&0\end{smallmatrix}\right)$. For $\ell=\log_3(4)$,
$$
 R=\operatorname{diag}(3,-3)(I-F/3)^2 r/\ell^2
  =\begin{pmatrix}2&6\\2&-2\end{pmatrix}
    \frac{r/9}{(\ell/3)^2}.
$$
The minus sign converts the second Frobenius coordinate to Pollack's minus coordinate. The [derivation](../normalization/README.md) checks primitive characters, the rank-zero specialization and translation of the height basis. Its matrix was derived before comparing height outputs. The pre-existing 13.3 coefficients were visible in the base checkout. No parameter or sign was selected by minimizing $\Delta$.

**Arithmetic route.** [Bernardi series](../heights/bernardi.py) compute the two height matrices on $P,Q$ from the equation alone, using $mP,mQ,m(P\pm Q)$ for $m=2,4,8$. The transcript records the height matrices and the mixed determinant in $(\omega,x\omega)$ at absolute precision 14. With $F\omega=3c\,x\omega$, the unit $c$ is computed separately by a binomial limit. The divisions by 9 and 27 leave at least eleven trits before the ten-trit cutoff for $c$. The module and lattice choices are those of [LMFDB 18496.j3](https://www.lmfdb.org/EllipticCurve/Q/18496/). Interpreting the lattice regulator as the full regulator uses the reported Mordell–Weil basis. A change of index scales both components by its square.

| Input | Residue | Modulus |
|---|---:|---:|
| Regulator in $(\omega,x\omega)$ | (2,093,814, 4,377,105) | $3^{14}$ |
| $c$ | 16,598 | $3^{10}$ |
| $r/9$ | (55,499, 29,456) | $3^{10}$ |
| $\ell/3$, $(\ell/3)^{-2}$ | 42,217 and 4,237 | $3^{10}$ |

[compare.py](compare.py) sums $\ell/3=\sum_{j\ge1}(-3)^{j-1}/j$ through $j=24$ inclusive. For $j\ge25$, $j-1-v_3(j)\ge(j-1)/2\ge12$. It applies the signed matrix before reading the analytic values. [crosscheck.gp](crosscheck.gp) independently checks the matrices, Frobenius, basis change and regulator against [PARI's height routines](https://pari.math.u-bordeaux.fr/dochtml/ref-stable/Elliptic_curves.html#ellpadicregulator). The analytic calculation uses no height input. Neither route uses `ellpadicbsd` to generate a prediction.

## Period control and independent analytic input

**A factor of two matters even though the determinant cannot detect it.** For the base curve $E_1$ the normalized real symbol at zero is $1/4$. With fundamental discriminant $D=136$ the real Gauss sum of the twisting character is $\sqrt{136}$. The period of $E_{34}$ is $\Omega_1^+/\sqrt{34}$. Thus the translated sum of normalized base symbols is **twice** the normalized symbol of $E_{34}$, since $\sqrt{136}/\sqrt{34}=2$. The evaluations at opposite cusps supply a separate factor of two in each coefficient of $\Theta_n$. These factors cancel in [inputs.gp](inputs.gp).

For the overconvergent calculation the raw twisted distribution retains the Gauss-sum scaling. We tested this with a different curve, $E_{10}$, with the same ratio $\sqrt{40}/\sqrt{10}=2$ and the same twist character value $+1$ at 3. Its exact translated sum at zero is 4. The raw twisted GP value after Euler removal gives $(4,0)$ modulo $3^{10}$, while a numerical complex-period check gives $L(E_{10},1)/\Omega_{10}^+=2$ within $10^{-25}$. The base-curve control gives $(1/4,0)$ after Euler removal. For $E_{34}$, missing the twist divisor would give $(13,57)$ modulo 81 rather than the independently archived $(47,69)$. The sign-independent normalization is therefore tested outside the determinant calculation.

1. **Exact symbols.** PARI `msfromell` and `mseval` at level 32 replace the Python Hecke linear solve in 13.3. Direct twisted cusp sums for $n=1,\ldots,10$ use $3^n$ entries each, conductor $3^{n+1}$ up to 177,147. All 9,840 archived entries agree. The 78,732 new entries have [row digests](results.txt). Both backends use the same twist identity. The Python replay verifies all reflections, three-lift relations and exact divisions, then compares the general carry formula with the ordinary moment and the full polynomial calculation.
2. **Overconvergent derivative.** Write $D_2$ for `ellpadicL(E1,3,n,0,2,136)` in $(\omega,F\omega)$. The two lower derivatives vanish to the tested precision. The exact double-zero argument is [separate](../vela/README.md#why-the-double-zero-holds-at-all-levels). Use
$$
 A=\operatorname{diag}(3,-3)D_2/(2!\cdot 2\ell^2).
$$
The first divisor converts the second derivative to a Taylor coefficient, the second corrects the twist period. The change from the logarithmic parameter to $T$ costs two trits. The Euler factor is already present in $D_2$. The calculation also extracts $[T^2]$ via `mspadicseries` at generator 4. This tests parameter conversion with the same underlying overconvergent software. Both routes run at GP working precisions 18 and 26 and require at least ten absolute trits after transformation. See the [GP derivative convention](https://pari.math.u-bordeaux.fr/dochtml/ref-stable/Elliptic_curves.html#ellpadicL) and [moment construction](https://pari.math.u-bordeaux.fr/dochtml/ref-stable/Modular_symbols.html#mspadicmoments).

## What the comparison can detect

With just the four-trit representatives the integer cross product is $-891=-11\cdot81$. At five trits it becomes $-2673=-11\cdot243$. The ten-trit representatives happen to give the integer zero. These integers are representative-dependent. The conclusion at the highest precision is $v_3(\Delta)\ge10$. Changing the minus regulator by $3^{10}$ leaves every input trit unchanged and can break the next congruence. Reversing its sign already fails modulo 9 and exchanging the two regulators fails modulo 3.

The scalar 2 is consistent with two real components, finite Tamagawa product 16 and torsion order 4 in the least-period convention, if the remaining arithmetic factor is 1. This does not determine the order of the Tate–Shafarevich group. Neither the full 3-adic nor classical BSD leading-coefficient formula is proved. An independent arithmetic bound on that factor is a separate 13.8 question.

## Reproduction

From the repository root with Python 3.10+ and pinned Lean 4.30.0, the first replay uses the [stored GP result](pari.json) and the earlier eight exact rows. The second additionally recomputes both GP paths, including the two new exact layers, and checks the output byte for byte. It was run with PARI/GP 2.19.1, stack 192M, without a curve database.

```sh
sh research/cyclotomic/regulators/check.sh
sh research/cyclotomic/regulators/check.sh --gp "$(command -v gp)"
```

The GP record contains the arithmetic tuple (upper triangles of $H,W$, regulator in $(\omega,x\omega)$, $c$, $r/9$, signed regulator), followed by the signed analytic pair. For an installation outside PATH pass the full path to GP. The test requires no external network.

All work started from published `0327d326d7add22208b473fb2b0282d23d643a19`. The [handoff](../../HANDOFF.md) records the three parallel assignments.
