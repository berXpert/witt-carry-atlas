# 13.24 · Signed quotient compatibility and reconstruction

Astra Lean · `codex/lean-quotient-compat` · fetched base `03ee2f7d911dc697013311dc94ff2c8f24119bba`

**Follow-up.** [Primitive interpolation](../interpolationformal/README.md) derives the trace law from a periodic symbol satisfying $T_3=0$ and identifies the unique reconstructed pair by its character values.

**A sequence of integral rows satisfies the trace congruence if and only if a unique pair of integral power series reconstructs all the rows.** [Quotient.lean](Quotient.lean) proves this in $\mathbf Z_3[[X]]$ as `SignedQuotient.signed_pair_iff`. The signed quotients converge coefficientwise. Their compatibility even preserves augmentation. The proof follows [the quotient construction](../vela/README.md#why-the-double-zero-holds-at-all-levels) and uses the [13.23 extraction](../universalformal/README.md) and [13.24 coefficient bounds](../sharpformal/README.md).

## Rows and signs

Write $Y=1+X$, $\omega_n=Y^{3^n}-1$, $\phi_{k+1}=1+Y^{3^k}+Y^{2\cdot3^k}$. Lean calls $\phi_{k+1}$ `layer k`. The same-parity product $D_n$ includes $\phi_i$ with $1\le i\le n$, $i\equiv n\bmod 2$. The opposite product $B_n$ includes the remaining factors. In particular $B_0=D_0=B_1=1$. Write $e_n=(-1)^{\lfloor n/2\rfloor+1}$.

One may start from row entries $a_{n,j}\in\mathbf Z_3$ and $\Theta_n=\sum_{j<3^n}a_{n,j}Y^j$. For $m=3^{n+1}$, assume
$$
 a_{n+2,i}+a_{n+2,m+i}+a_{n+2,2m+i}=-a_{n,i\bmod 3^n}\qquad (0\le i<m).
$$
`trace_of_fibers` folds the three consecutive blocks modulo $Y^m-1$ and identifies the repeated lower block. This gives the trace hypothesis below. Alternatively one may start from arbitrary series $\Theta_n$ satisfying this hypothesis, including arbitrary choices of lifts of group-ring rows.

$$
 \omega_{n+1}\mid \Theta_{n+2}+\phi_{n+1}\Theta_n\qquad(n\ge0).
$$

Since $\omega_{n+1}=B_{n+2}XD_n$ and $B_{n+2}=B_n\phi_{n+1}$, induction proves $B_n\mid\Theta_n$. With $P_n=e_n\Theta_n/B_n$, exact division is thus justified. Changing a lift by a multiple of $\omega_n$ changes $P_n$ by a multiple of $XD_n$. Cancellation and $e_{n+2}=-e_n$ give
$$
 P_{n+2}\equiv P_n\pmod{XD_n}.
$$

| Lean result | Statement |
|---|---|
| `opposite_dvd`, `quotient_spec`, `compatible` | Integral quotient and two-level congruence for every $n$. |
| `strong_iff_limit`, `matches_iff_limit`, `signed_limit` | On $n=s+2i$ for fixed $s\ge0$ the unique limit $F$ is characterized by $D_n\mid F-P_n$ at every such level. Equivalently $XD_n\mid F-P_n$ throughout. |
| `primitive_iff`, `both_signs` | On the whole odd or positive even branch, the single-factor conditions $\phi_n\mid F-P_n$ for all levels are also equivalent and uniquely solvable. |
| `change_trace`, `change_quotient`, `change_limit` | The choice of lifts modulo $\omega_n$ does not affect trace, signed residues or the limit. |
| `signed_pair_iff` | Trace is equivalent to existence of a unique pair $(F^+,F^-)$ with $\Theta_n\equiv e_n B_n F^{\pm}\bmod\omega_n$ at all $n$, using plus at odd levels and minus at even levels including zero. |
| `augmentation`, `extract` | $F(0)=P_n(0)$. If $F$ vanishes below degree $r$, every representative $R$ modulo $D_n$ of $P_n$ succeeds in the carry test through the prefix and gives $[X^r]F\equiv\operatorname{carry}(D_n,R,r)\bmod 3^{\lceil n/2\rceil}$. |

`branch Θ s` starts at level $s$. For the primitive test `Primitive Θ s`, $s=0,1$ is the first **factor index** in Lean, so the starting level is $s+1$.

## Why the limit still satisfies every congruence

For any chain of nonzero moduli $M_i$ adjoining one ternary factor per step, a multiple of $M_i$ has degree-$j$ coefficient divisible by $3^b$ whenever $b+\lfloor j/2\rfloor\le i$. This follows from `SharpCarry.cost_product` with minimum factor degree bounded below by two. Coefficients of any compatible sequence are therefore Cauchy and have limits in $\mathbf Z_3$. These limits give a power series under Mathlib's coefficientwise topology.

For fixed $m$, the integral quotients $(P_{i+m}-P_m)/M_m$ themselves form a compatible sequence for $M_{i+m}/M_m$. The same argument gives an integral limit of the quotients. Continuity of multiplication gives $M_m\mid F-P_m$. This step establishes divisibility of the entire series. The coefficient bound also forces uniqueness. Applying the proof with $M_i=XD_{s+2i}$ retains the augmentation.

For the primitive test, $D_n$ is saturated at three, meaning $D_n\mid 3U$ implies $D_n\mid U$. Each factor reduces to a power of $X$ modulo three, so divisibility by three of its product with a series forces the series to be divisible by three coefficientwise. Iteration and cancellation prove saturation. Also $\phi_{n+2}\equiv3\bmod D_n$. If $V=\phi_{n+2}U$ and $D_n\mid V$, then $D_n\mid3U$ and hence $D_{n+2}\mid V$. Induction uses compatibility to supply the older divisibility. This argument does not assert arbitrary residues at distinct factors admit a common integral lift.

Finally the two limits give the row formula after multiplication by $B_n$, with the even chain starting at zero. Conversely the reconstructed series rows satisfy the trace relation with equality to zero, and changing their lifts preserves trace. Uniqueness follows by canceling the signs and opposite factors and using the coefficient bound on both branches.

The fiber equation or trace is an input. Modular-symbol integrality, primitive-character interpolation and the identification with analytic signed series remain external. In particular `Primitive` is a formal divisibility condition. Passage from equality of values at roots of unity to this divisibility still requires proof. Neither vanishing below a specified degree nor any arithmetic scalar is inferred from trace.

## Replay

Use the [pinned Lean 4.30.0 and Mathlib setup](../universalformal/README.md#reproduce). If needed, include `Mathlib.RingTheory.PowerSeries.PiTopology` in the Mathlib cache request. From the repository root run

~~~sh
sh research/cyclotomic/quotientformal/check.sh
~~~

`LEAN_PROJECT` may point to an absolute populated `lean` directory with matching configuration, manifest and toolchain. The script checks those pins, rebuilds both predecessor modules and the new module in a temporary directory, treats warnings as errors and compares all 17, 19 and [36 new axiom reports](axioms.txt). Only `propext`, `Classical.choice` and `Quot.sound` occur. This is a standalone certificate outside the Atlas library audit.
