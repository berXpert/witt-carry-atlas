# Chapter 13 · Cyclotomic carries on the rank-two curve $E_{34}$

[Claim register](../CONJECTURES.md) · [General proof](astra/README.md) · [Exact calculation](vela/README.md) · [Lean certificate](lean/README.md) · [Independent replay](#independent-replay)

**13.24 / 14.10 · Primitive interpolation.** [Interpolation.lean](interpolationformal/README.md) proves the evaluation kernel, derives trace from the symbol laws and determines the signed pair from primitive values. See the [13.26 manuscript](../manuscript/README.md).

**13B–C.** [Theorem section](../../output/pdf/13bc.pdf) · [Independent review](../manuscript/proofs/README.md) · [Period convention](../manuscript/normalization/README.md) · [Finite interpolation and Lean audit](../manuscript/lean/README.md)

**Signed reconstruction and rank three.** [Quotient.lean](quotientformal/README.md) identifies the trace law with reconstruction by a unique pair of signed power series. [Six new twists](atlasextension/README.md) extend the arithmetic atlas to 94 curves.

**13.22 and 13.24.** The [arithmetic twist atlas](twistatlas/README.md) verifies 88 vector predictions modulo $3^{10}$. The [Lean precision theorem](sharpformal/README.md) determines the cost of extracting a coefficient even when compatibility is promised.

**Resume with [13.20–13.26](continuation/README.md).** The [Chapter 14 experiments](../signed/README.md) extend the signed calculations across twists. The [seven rank controls](rankcontrols/README.md) include [two generator proofs and the descent on 82](controlproof/README.md). [Universal carry laws in Lean](universalformal/README.md) and [six further twist tests](universal/README.md) separate coefficient extraction from arithmetic proportionality.

**13.19 result.** The [tenth-level calculation](character/README.md) gives $k_{10}=43036$, $j_{10}=34034\bmod59049$. The [local Hilbert measure](vanishing/README.md), [integral annihilator chains](annihilator/README.md) and [two direction sums](directionsums/README.md) give exact tests for the discrepancy. Its infinite vanishing remains open.

**13.18 result.** The [split calculation](ninth/README.md) gives $k_9=16013$ and $j_9=5332\bmod19683$. The Kummer degree stays one or eventually triples at every step. The [local conductor](rootdegree/README.md), [direction polynomials](sublinear/README.md) and [Lean coefficient test](degreeformal/README.md) isolate possible approaches. The little-o bound along unbounded levels remains open.

**13.17 result.** [Finite descent](density/README.md) gives $j_8=1229\bmod6561$ and a lower bound on the scaled mean success density. The [pole multiplicity calculation](complement/README.md) and [corrected symbol](polecarry/README.md) distinguish the action of one selected factor from the action of the complementary integer. The [Lean counting criterion](densityformal/README.md) still needs an unbounded arithmetic estimate.

**13.16 result.** The [pole product descends globally](pole/README.md) to the strict-orthogonal point line. Under the comparison hypotheses the [inert tests](inert/README.md) give $j_6=500\bmod729$ and $j_7=958\bmod2187$. The [split computation](onesided/README.md) verifies both point coefficients through 729. The [Lean criterion](poleformal/README.md) and [prime density formula](inert/README.md#exact-density-of-successful-tests) leave the unbounded comparison open.

**13.15 result.** The [direct local lift](compatibility/README.md) gives $229\bmod243$ and normalized square $124$. The [odd Robert quotient](robertnorm/README.md) gives $218$, with $20\cdot218\equiv229\bmod243$. Both agree with the [rational prediction](triplication/README.md). The [formal tripling criterion](parent/README.md) isolates the cube condition needed for each corrected norm transition. Proving it for every level remains open.

**13.14 result.** The [direct Hilbert 90 norm](hilbert/README.md) and [inverse Witt transfer](inverse/README.md) agree with the [strict-height prediction](strictnorm/README.md) at the three lifts through 81. The [tower argument](inverse/tower.md) gives the first nonzero depth $3N^2+7N+1$ for every $N=3^n$, $n\ge1$. The [Lean results](descent/README.md) cover the norm algebra and calibration criterion. Proving the top digit uniformly remains open.

**13.13 result.** The [one-digit lift](pivot/README.md) combines [Robert distribution](distribution/README.md) with a [Witt transfer formula](witt/README.md). The direct power test gives $j_4=14$ and square $43\bmod81$. The [Lean criterion](lifting/README.md) identifies the missing arithmetic condition for $u=2$.

**13.12 result.** The [direct Artin calculation](local/README.md) gives normalized squares $1,7,16$ modulo $3,9,27$, agreeing with the rational regulator. It uses an [explicit elliptic unit](artin/README.md). An [auxiliary basis](norm/README.md) and [Lean certificates](derivative/README.md) give further tests. An all-precision proof of $u=2$ remains open.

**13.11 result.** The [point construction](divided/README.md) and [Kato derivative](reciprocity/README.md) give a [single height identity](numerators/README.md) equivalent to $u=2$ under the stated comparisons. The arithmetic prediction and two analytic methods agree modulo $3^{54}$. The [Lean criterion](orientation/README.md) needs a primitive null relation at arbitrarily high precisions. Exact equality remains open.

**13.10 result.** [Rational-point evaluation and global bounds](comparison/README.md) give $h_2\equiv2140\bmod3^7$ by reciprocal symbols and transport the existing 27-trit calculation. The [ordinary CM](seventeen/README.md) and [unit index](class17/README.md) arguments remove GRH at 17. All primary parts through 1000 vanish. The exact identity $u=2$ still needs a normalized comparison.

**13.9 result.** [Independent calculation](independent/README.md) gives $A\equiv 2R\bmod3^{27}$. The exact unit remains open. The [good-prime sweep](primary/README.md) and earlier descents leave only 17 unresolved through 1000. At 17 the [CM bound](five/README.md) is unconditional on dimension, conditional on GRH for vanishing. [Lean](rigidity/README.md) separates sufficient height bounds from finite-digit evidence.

**13.8 result.** [Independent 3-descent](selmer/README.md) and [2-descent](scalar/README.md) give trivial 3- and 2-primary parts of Sha. [Signed cancellation](precision/README.md) follows under the stated vector and height identifications. [Lean](transport/README.md) proves the all-precision carry criterion for integer streams. The arithmetic prefactor is 2, and the numerical scalar agrees through 24 trits. Its exact value remains open.

**13.6–13.7 result.** The [independent regulator comparison](regulators/README.md) gives $A\equiv2R\bmod 3^{10}$ with vanishing signed determinant at that precision. A second exact modular-symbol backend checked the first five trits. The ten-trit calculation uses overconvergent derivatives. The [Lean certificate](cancellation/README.md) treats the residues as inputs.

**13.3 result.** For $y^2=x^3-1156x$ at $p=3$, the quadratic coefficients of the two signed series are **47 and 69 modulo 81**, in plus and minus order, with the conventions below. The plus coefficient is a 3-adic unit. The minus coefficient is divisible by 3 exactly once. One layer would have hidden that distinction.

| Trit precision | Character orders for the new layers $(+,-)$ | Modulus | Plus | Minus |
|---:|---:|---:|---:|---:|
| 1 | $3,9$ | 3 | 2 | 0 |
| 2 | $27,81$ | 9 | 2 | 6 |
| 3 | $243,729$ | 27 | 20 | 15 |
| 4 | $2187,6561$ | 81 | 47 | 69 |

These are exact calculations on signed modular-symbol representatives. Interpreting them as coefficients of the signed 3-adic L-functions uses the [interpolation and period conventions](vela/README.md). The standalone Lean certificate covers coefficient arithmetic. The analytic input, the general precision proof and the link to the curve remain outside that certificate. This study does not establish either BSD leading-coefficient formula.

## What carries

The [Atlas residual calculations](../../exploration/residuals.md) track how an earlier term can survive a later division. Here the analogous operation is reduction by a product of cyclotomic polynomials. Its inputs are modular symbols. No equality with a Witt word or its ghost coordinates is assumed.

Write $C_i=\Phi_{3^i}(1+T)$ and take $D=\prod_{i\in I} C_i$ with $m$ distinct positive levels and $d=3^m$. Suppose $F=R+DU$ with all series integral over $\mathbb Z_3$ and $F$ vanishing to order at least $r$. In $V=dR/D$, every coefficient below $r$ must be divisible by $d$ and $[T^r]V$ gives $[T^r]F\bmod d$. Indeed $V=dF/D-dU$ and $D(0)=d$. The [general proof](astra/README.md) gives a converse, the sharp uniform input precision $m+\lfloor r/\min_{i\in I}\deg C_i\rfloor$ trits and the correction at a new layer's degree. Extending the precision requires fresh interpolation data.

At degree two, with $R_j=[T^j]R$,

$$
[T^2]F\equiv R_2-\mathbf 1_{1\in I}R_0/3\pmod{3^m}.
$$

The constant term needs one extra trit when the first layer occurs. With an integral quotient even $F(0)\equiv0\bmod 3^{m+1}$ suffices for this readout, independently of the linear term. Calling it a **leading** coefficient requires more, namely exact vanishing of both lower terms and a nonzero readout.

**An actual failure of direct extraction.** At plus level 3, $D=C_1C_3=9+90T+651T^2+\cdots$. The unique polynomial remainder of degree below 20 starts $(-18,-126,-634)$. Its raw quadratic term gives $5\bmod9$. The correction gives

$$
-634-(-18)/3=-628\equiv2\pmod9.
$$

Using the signed quotient before taking this remainder gives a zero constant and quadratic term $668\equiv2\bmod9$. The correction removes the dependence on the representative. At minus level 4 the first layer is absent and the raw quadratic term already gives $6\bmod9$. See [all eight comparisons](trits.txt).

## Arithmetic input

[LMFDB 18496.j3](https://www.lmfdb.org/EllipticCurve/Q/18496/) records the curve, conductor $N=136^2$, rank two and generators $(-2,48),(-16,120)$. At 3 the reduced curve is $y^2=x^3-x$ with four points including infinity, hence $a_3=0$. We use the [Pollack–Rubin interpolation formulas (10)–(12)](https://rpollack9974.github.io/web/Papers/Main_conjecture_for_CM_elliptic_curves_at_ss_primes.pdf#page=14), $Y=1+T$, cyclotomic generator 4 and least positive real period. Layer $n$ uses characters of order $3^n$, conductor $3^{n+1}$. Plus uses odd $n$ and minus even $n$. Both use the **real plus modular symbol**. Changing generator, period or signed basis can change coefficients. In particular, a comparison with [Sprung's paired regulators](https://arxiv.org/abs/1512.09362) requires an explicit convention conversion.

[verify.py](verify.py) starts from the [exact rows](vela/theta.json) rather than recorded residues. It recomputes each canonical triple by division through degree two and subtracts the top monomial coefficient times the monic product. It compares the general recurrence, the quadratic shortcut, the six digit extensions and the unreduced signed quotient. Vela's [exact code](vela/symbols.py) performs the full polynomial divisions.

## Independent replay

[fricke.py](fricke.py) recomputes every row without using the level-32 Manin table. It forms the level-32 coefficients from the product of the two Jacobi series

$$
\left(\sum_{x>0,\ x\ {\rm odd}}(-1)^{(x-1)/2}xq^{x^2}\right)
\left(\sum_{v\in\mathbb Z}(-1)^v q^{4v^2}\right)
=\eta(4z)^2\eta(8z)^2,\qquad q=e^{2\pi iz}.
$$

This is the [level-32 form](https://www.lmfdb.org/EllipticCurve/Q/32/a/). Twist each coefficient by the quadratic character of discriminant 136. For $b=3^{n+1}$ set $t=1/(136b)$, $a=4^j\bmod b$, $c=(Na)^{-1}\bmod b$ and $P(z)=\sum a_k e^{2\pi ikz}/k$ for the twisted coefficients. The Fricke eigenvalue is $-1$. The matrix with rows $(Na,(Nac-1)/b)$ and $(Nb,Nc)$ has determinant $N$ and sends $-c/b+it$ to $a/b+it$. Splitting the path there gives

$$
\Theta_n[j]=2\operatorname{Re}\big(P(a/b+it)+P(-c/b+it)\big)/\Omega^+,
\qquad \Omega^+=\pi/\operatorname{AGM}(\sqrt{68},\sqrt{34}).
$$

The minus in the second argument drops out of its real part. See also the [numerical modular symbol convention](https://doc.sagemath.org/html/en/reference/arithmetic_curves/sage/schemes/elliptic_curves/mod_sym_num.html). The cutoff is $1000b$ inclusive, at most 19,683,000. Each value was within $10^{-8}$ of an integer. The program rounds before opening the comparison file. All 9,840 entries agree. This is a floating-point check without a certified rounding bound.

For a second extraction let $M_i=\sum_j\binom ji\Theta_n[j]$, $J=\{n-1,n-3,\ldots\}\cap\mathbb Z_{>0}$. Here $M_0=0$. Expanding the reciprocal of the opposite parity factors through first order gives the unreduced quadratic term

$$
(-1)^{\lfloor n/2\rfloor+1}
\left(M_2-M_1\sum_{i\in J}3^{i-1}\right)/3^{|J|}.
$$

[Replay output](replay.txt) records the two moments, this integer and its residue. The two paths share the curve conventions and interpolation theorem, so agreement cannot independently validate those assumptions.

## Research program

| Stage | Goal | Decision or deliverable |
|---|---|---|
| 13.1 | Cartier geometry | Separate pilot on `codex/vela-elliptic` at `153a4ee`. Prove or refute strict separation. Independent of 13.3. |
| 13.2 | Twist controls | Check period and generator conventions on ranks zero and one alongside $E_{34}$. |
| 13.3 | Cyclotomic carries | General extraction, precision bounds, two signed calculations and a standalone quadratic certificate here. |
| 13.4–13.5 | Modular symbols and digit transport | [PARI replay](regulators/inputs.gp) matched 9,840 archived entries and extended to layers 9 and 10. |
| 13.6–13.7 | Independent heights | [Heights](heights/README.md), [normalization](normalization/README.md) and [signed comparison](regulators/README.md) agree through ten trits. |
| 13.8 | Common scalar | [Independent descents, signed carry criterion and common unit](precision/README.md). Audit the vector comparison and bound the remaining arithmetic factor. |
| 13.9 | Exact unit and Sha | [Independent calculations and limits](independent/README.md). Evaluate the normalized elliptic-unit coordinate and address the residual prime 17. |
| 13.10 | Points and arithmetic bounds | [Divided pairing, two proofs at 17 and a conditional global criterion](comparison/README.md). |
| 13.11 | Divided pairing | [Regulator prediction, norm criterion and 54-trit replay](numerators/README.md). Prove the norm independently of interpolation. |
| 13.12 | Local Artin evaluation | [Direct power tests through 27](local/README.md), explicit unit and rank-zero auxiliary basis. Establish the power criterion at unbounded levels. |
| 13.13 | Inductive lift | [One digit per level and a direct check modulo 81](pivot/README.md). Compare the descended norm with the strict height uniformly. |
| 13.14 | Descended norm | [Two evaluations and an all-level error formula](inverse/README.md). Prove that the top coordinate agrees with the strict height. |
| 13.15 | Corrected norm transitions | [Lift through 243 and single denominator criterion](compatibility/README.md). Prove the denominator action agrees with the torsion exponent at unbounded levels. |
| 13.16 | One-sided reciprocity | [Global reduction and auxiliary tests through 2187](inert/README.md). Prove the residue identity at unbounded orders. |
| 13.17 | Complementary action | [Cubic correction and density comparison](polecarry/README.md). Bound the Kummer degree by a sublinear function of the modulus along an unbounded sequence. |
| 13.18 | Root degree growth | [Ninth level and infinite descent](ninth/README.md). Rule out a first nontrivial degree using the actual Robert product. |
| 13.19 | Discrepancy character | [Inversion and primitive sums](character/README.md). Seek the integral relation for the corrected measure at unbounded levels. |
| 13.20 | Cartier geometry | [Resume the strict separation pilot](continuation/cartier.md). |
| 13.21 | Reference curves | [Rank-zero, one and two controls](rankcontrols/README.md). |
| 13.22 | Quadratic twists | [Point lattices, 2-primary Sha and signed comparisons for 88 curves](twistatlas/README.md) and [six rank-three additions](atlasextension/README.md). |
| 13.23 | Universal identities | [Lean power series and signed tests](universalformal/README.md) · [Arithmetic predictions](universal/README.md). |
| 13.24 | Lean formalization | [Sharp power-series precision](sharpformal/README.md) and [signed quotient compatibility](quotientformal/README.md). |
| 13.25 | Hilbert-measure inversion | [Test cross-twist constraints on the actual divisor](continuation/README.md#how-to-resume). |
| 13.26 | Research manuscript | [Assemble statements, proofs, evidence and remaining hypotheses](continuation/formal.md#verification-and-manuscript-handoff). |

**Reproduce 13.3** from the repository root with Python 3.10+ and the pinned Lean toolchain. The original replay needs no Sage, PARI or Mathlib build. [13.6–13.7 replay options](regulators/README.md#reproduction) include a separate full GP check.

```sh
sh research/cyclotomic/check.sh
```

The three 13.3 investigations and their integration replay started from fetched `150b964d0c77206633adeeed0863145401716ccc`. See the [handoff](../HANDOFF.md) for ownership and commits for all cycles.
