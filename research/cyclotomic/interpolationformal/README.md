# 13.24 / 14.10 · Primitive interpolation and the ternary Hecke law

Astra Lean · `codex/lean-interpolation` · fetched base `ac7180f19f032c77b6f7b92916e32b6fa40b685b`

**One primitive value at each positive level determines the signed pair.** [Interpolation.lean](Interpolation.lean) proves this in `SignedInterpolation`, starting from a periodic integral symbol satisfying the $T_3=0$ relation. It converts actual convergent sums to the [formal reconstruction theorem](../quotientformal/README.md) and recovers the augmentation as well.

## Evaluation kernel

Let $A=\mathbf Z_3[[X]]$, $Y=1+X$, $n=k+1>0$ and
$$
P=\Phi_{3^n}(1+X)=1+Y^{3^k}+Y^{2\cdot3^k}.
$$
Lean names this explicit polynomial in $A$ `layer k`. Supply a continuous ring map from $\mathbf Z_3$ to a complete Hausdorff linearly topologized integral domain $S$ with the additive uniformity. In $S$, assume $\zeta^{3^n}=1$ and $\zeta^{3^{n-1}}\ne1$. The latter two powers define `ExactRoot`, and `ExactRoot.dvd` verifies the order condition for every exponent.

Then `eval_iff` proves for every $F,G\in A$
$$
 F(\zeta-1)=G(\zeta-1)\quad\Longleftrightarrow\quad P\mid F-G\quad\text{in } A .
$$
`shift_eval` proves topological nilpotence from $3\mid(\zeta-1)^{3^n}$ and continuity. `value_sum` proves convergence to the evaluation homomorphism. With a continuous injective ring map $S\to K$ to a Hausdorff topological field, `field_eval_iff` expresses the same equivalence directly using the two infinite sums in $K$. This formulation allows a linearly topologized ring of integers and a separate field for division.

The kernel argument works more generally for any homomorphism $\varepsilon:A\to S$ with $\varepsilon(X)\ne0$ and any $P$ with $P(0)=3$, $\varepsilon(P)=0$. If $\varepsilon(H)=0$ then $H$ cannot be a unit. Thus $H(0)=3u$, so $H=Pu+XH_1$ with $\varepsilon(H_1)=0$. Repeating gives quotients to every $X$-adic order. Since $P(0)\ne0$, these quotients agree on each common prefix. `dvd_of_prefixes` assembles them coefficientwise, giving `kernel_iff`. No division by a nonunit in the coefficient ring is required.

## From the symbol to the signed pair

`Symbol` takes $f:\mathbf Q\to\mathbf Z_3$ with
$$
f(x+1)=f(x),\qquad f(x/3)+f((x+1)/3)+f((x+2)/3)=-f(3x).
$$
Use $f=2s$ for the [paired symbol convention](../vela/README.md#which-series). Define $a_{n,j}=f(4^j/3^{n+1})$. The lemma `generator` proves $4^{3^n}\equiv1+3^{n+1}\bmod 3^{n+2}$. Together with periodicity it identifies the three lifts and the reduced index. `Symbol.fiberTrace` deduces for $m=3^{n+1}$ and $0\le i<m$
$$
 a_{n+2,i}+a_{n+2,m+i}+a_{n+2,2m+i}=-a_{n,i\bmod 3^n}.
$$

For each $n>0$ supply one root $\zeta_n\in S$ of exact order $3^n$. There is no compatibility hypothesis between roots. Set $B_n(Y)=\prod_{1\le i<n,\ i\not\equiv n\bmod 2}\Phi_{3^i}(Y)$ and $e_n=(-1)^{\lfloor n/2\rfloor+1}$. In $K$, `Symbol.field_interpolation` proves existence and uniqueness of $(F^+,F^-)\in A^2$ satisfying
$$
 F^\pm(\zeta_n-1)=\frac{e_n\sum_{j<3^n}a_{n,j}\zeta_n^j}{B_n(\zeta_n)}
 \qquad(+\text{ for odd }n,\ -\text{ for even }n).
$$
Here the order is $3^n$ and the symbol denominator is $3^{n+1}$. `at_B` proves the denominator is nonzero. `field_at_iff` converts the field equality to the cross-multiplied equation in $S$. `interpolatesAt_iff` turns that equation into divisibility by `layer k` for the difference from the normalized quotient. These steps also apply directly to any rows satisfying the fiber law.

| Lean result | Consequence |
|---|---|
| `interpolates_limit` | Primitive interpolation for either sign is equivalent to the coefficientwise quotient limit. |
| `pair_iff`, `Symbol.field_pair_iff` | Both sets of values are equivalent to reconstruction of all rows modulo $Y^{3^n}-1$, including $n=0$. |
| `Symbol.identify` | Integral candidates satisfying the values coincide with any reconstructed pair. |
| `Symbol.carry_from_values` | With vanishing below $r$, any signed quotient representative modulo $D_n$ yields the degree-$r$ coefficient modulo $3^{\lceil n/2\rceil}$ at the corresponding positive level. |
| `unit_nonvanishing`, `character_nonvanishing` | A unit coefficient at any $j<2\cdot3^{n-1}$ forces nonzero evaluation and, under interpolation, a nonzero finite character sum. This follows by reducing $P$ modulo three. |

**Scope.** Theorems are conditional on the indicated maps, roots and symbol laws. For a specific curve one still needs integrality and normalization of its paired symbol, the Hecke identity, and the interpolation formula for its analytic signed series in those conventions. This certificate does not construct those analytic series independently, instantiate a completed algebraic closure, prove lower-coefficient vanishing, or establish residual nonvanishing for any family.

## Replay

Use the [pinned Lean 4.30.0 and Mathlib setup](../universalformal/README.md#reproduce). Include `Mathlib.RingTheory.PowerSeries.PiTopology` and `Mathlib.RingTheory.PowerSeries.Evaluation` in the cache request if needed. From the repository root run

~~~sh
sh research/cyclotomic/interpolationformal/check.sh
~~~

`LEAN_PROJECT` can point to an absolute populated `lean` directory with matching toolchain, Lake configuration and manifest. The script compares the pins, rebuilds all four modules in a temporary directory with warnings as errors and diffs 17, 19, 36 and [39 new axiom reports](axioms.txt). The only dependencies reported are `propext`, `Classical.choice` and `Quot.sound`. This standalone certificate is outside the Atlas library audit.
