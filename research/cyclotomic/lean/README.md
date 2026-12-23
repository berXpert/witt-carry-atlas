# 13.3 · Quadratic cyclotomic carry certificate

Astra Lean · branch `codex/lean-13-3` · fetched base `150b964d0c77206633adeeed0863145401716ccc`

[Carry.lean](Carry.lean) checks integer arithmetic on triples of coefficients through degree two inclusive. A triple represents a polynomial modulo $T^3$. The certificate uses Lean's `Std` alone and leaves the Atlas Lean project and declaration audit unchanged.

## Result

Write $D$ for a product of $m$ factors $\Phi_{3^n}(1+T)$, with $n\ge1$ and the $n=1$ factor present at most once. Put $M=3^m$. Given $F=R+DU$ with integral coefficients, write $f_j=[T^j]F$ and $r_j=[T^j]R$.

| Product | Hypothesis | Quadratic readout | Lean theorem |
|---|---|---|---|
| All $n\ge2$ | None beyond the integral relation | $f_2\equiv r_2\pmod M$ | `without_first` |
| Includes $n=1$ | $f_0\equiv0\pmod{3M}$ | $f_2\equiv r_2-r_0/3\pmod M$ | `with_first` |

The correction uses exact division because the constant equation forces $M\mid r_0$. Neither result needs $f_1=0$. The stronger BSD interpretation as a *leading* quadratic term additionally needs both lower coefficients to vanish exactly and $f_2\ne0$.

In `layer k` the actual index is $n=k+1$. The initial triple is $(3,3,1)$ from $\Phi_3(1+T)$. The polynomial identity $\Phi_{3^{n+1}}(X)=\Phi_{3^n}(X^3)$ turns each subsequent layer into substitution by $3T+3T^2+T^3$. The resulting triple is $(c_0,3c_1,3c_1+9c_2)$. Lean starts at this recurrence. In `later ks` each list entry $k$ denotes $n=k+2$. The theorem `later_shape` shows that their product has triple $(B,Ba,Bb)$ with $B=3^{|ks|}$ and integers $a,b$. Including $\Phi_3$ changes this to

$$
(3B,\ 3B(a+1),\ B+3B(a+b)).
$$

Only $Bu_0$ can survive from the quadratic convolution modulo $3B$. The constant equation then gives $Bu_0\equiv-r_0/3$.

## Finite precision and failure cases

- **Two odd layers.** `oddTwo_coeffs` computes $(9,90,651)$ for $\Phi_3\Phi_{27}$ with argument $1+T$. `mod_nine` takes the constant congruence modulo 27 and the quadratic congruence modulo 9. It recovers $f_2\bmod9$. `even_two` checks the corresponding product $\Phi_9\Phi_{81}$.
- **E₃₄ specialization.** The supplied representative has triple $(-18,-126,-634)$. The conditional theorem `e34_readout` gives $-634-(-18)/3=-628\equiv2\pmod9$, while $-634\equiv5\pmod9$. This uses the integer triple as input. It assumes the constant congruence and reads the quadratic term of $R+DU$ for any such integral quotient. The local witness `e34_witness` checks that $U=2-6T$ gives $(0,0,128)$ through degree two, so the hypotheses are consistent. Identifying this input and output with the elliptic computation is external.
- **Choosing lifts.** `lift_invariance` proves that changing $r_0$ by $3M x$ and $r_2$ by $M y$ preserves the corrected answer. For integral 3-adic series, take integer lifts modulo $3M$ before applying the finite theorem. The transfer uses compatibility of reduction with finite sums and products. This last interpretation and the identification with cyclotomic polynomials are mathematical arguments outside the Lean certificate.
- **The extra trit is necessary in general.** `precision_sharp` constructs $R=-M$ with a suitable $U$ giving $(f_0,f_1,f_2)=(0,0,M/3)$ when the first layer is present. Compare with the zero input. All coefficients of $R$ agree modulo $M$, yet $f_2$ differs modulo $M$. For `missing_trit` the explicit choice $R=-9$, $U=1-10T$ gives $f_2=-249\equiv3\pmod9$. If $r_0$ is known to be exactly zero by another argument, the correction vanishes.
- **The output cutoff is sharp.** `one_more_digit` checks the effect of adding $DT^2$ to $F$. Even with the same exact $R$ and the same lower coefficients of $F$, $f_2$ can change by $M$.

These results apply to any integral relation with the specified modulus. They do not certify that a given elliptic interpolation input has such a relation, that the quotient is integral or that a BSD prediction holds.

## Replay

From the repository root, use the existing toolchain pin. No Lake build is required.

```sh
(cd lean && lean --version && lean -DwarningAsError=true ../research/cyclotomic/lean/Carry.lean)
```

Verified with Lean 4.30.0, commit `d024af099ca4bf2c86f649261ebf59565dc8c622`. The eleven `#print axioms` reports use at most `propext`, `Classical.choice` and `Quot.sound`. The three closed computations `oddTwo_coeffs`, `e34_witness` and `missing_trit` use no axioms.
