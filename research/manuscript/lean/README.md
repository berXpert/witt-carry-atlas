# Chapters 13B–C · Lean audit and finite interpolation

Astra Lean · `codex/lean-13bc-audit` · fetched base `9fba8c5a6219760303123c3d2a2ce391f744de02`

**One exact character value at each of the first $m$ positive levels of one parity suffices to recover the indicated coefficient modulo $3^m$**, given the symbol laws, lower zeros and representative precision below. The new [finite theorem](Prefix.lean) combines the two sections. The four prior modules supply the general algebra and the separate infinite reconstruction theorem.

## Finite statement

Let $A=\mathbf Z_3[[X]]$, $Y=1+X$ and $\phi_n=1+Y^{3^{n-1}}+Y^{2\cdot3^{n-1}}$ for $n>0$. Write $D_n$ for the product of the $\phi_\ell$ of the same parity as $n$ through $n$ and $B_n$ for the other factors. Use $\epsilon_n=(-1)^{\lfloor n/2\rfloor+1}$. Take $a=0$ for plus or $a=1$ for minus, $i\ge0$, $m=i+1$, $n=a+1+2i$ and $e=2\cdot3^a$.

| Sign | `a` | Factor indices `k` | Positive levels $k+1$ | $e$ | First two $\epsilon_n$ |
|---|---:|---|---|---:|---|
| Plus | 0 | $0,2,\ldots,2i$ | $1,3,\ldots,2i+1$ | 2 | $-1,+1$ |
| Minus | 1 | $1,3,\ldots,2i+1$ | $2,4,\ldots,2i+2$ | 6 | $+1,-1$ |

The argument to `layer` and `ExactRoot` is $k$, whereas `branch` starts at level $a+1$. A root at level $\ell=k+1$ has order $3^\ell$. The denominator in the symbol is $3^{\ell+1}$. Level zero belongs to the even reconstruction and requires no primitive input.

Supply a periodic symbol $f:\mathbf Q\to\mathbf Z_3$ of period one with $\sum_{t=0}^2 f((x+t)/3)=-f(3x)$ for every rational $x$. Put
$$
 \Theta_\ell=\sum_{j<3^\ell}f(4^j/3^{\ell+1})Y^j,
 \qquad P_n=\epsilon_n\Theta_n/B_n .
$$
The evaluation domain $S$ is a complete Hausdorff commutative integral domain with a linear ring topology and the additive uniformity. Supply continuous unital ring maps $\mathbf Z_3\to S\hookrightarrow K$, the second injective, where $K$ is a field with a Hausdorff topology. All series evaluations use sums at $\zeta-1$ in $S$ mapped to $K$.

**`Manuscript13.carry_from_prefix`.** Let $F\in A$ have zero coefficients below $r$. For each $\ell=a+1+2j$ with $0\le j\le i$, assume there exists a root $\zeta\in S$ of exact order $3^\ell$ with
$$
 F(\zeta-1)=\epsilon_\ell\,\Theta_\ell(\zeta-1)/B_\ell(\zeta-1)
 \quad\text{in }K .
$$
Here the polynomials are series in $X$, so $Y$ evaluates to $\zeta$. The roots need no compatibility. Let $P,R\in A$ satisfy
$$
 D_n\mid P-P_n,\qquad
 3^{m+\lfloor(r-t)/e\rfloor}\mid [X^t]\big(R-P\big)\quad(0\le t\le r).
$$
Then all $r$ lower divisions on $R$ succeed and
$$
 [X^r]F\equiv\operatorname{carry}(D_n,R,r)\pmod{3^m}.
$$

**Proof dependencies.** `Symbol.fiberTrace` and `trace_of_fibers` give trace. At each chosen level `field_at_iff` and `interpolatesAt_iff` give divisibility of $F-P_\ell$ by $\phi_\ell$. The induction `finite_join` transports earlier divisibility by quotient compatibility and applies `join_layers`, which uses saturation at three. Thus $D_n\mid F-P_n$, hence $D_n\mid F-P$. The induction `branch_cost` bounds the cost of $D_n$ by multiplying the factor bounds. Finally `budget_extract` applies `weighted_lift` and `SharpCarry.compare` to transfer success and the output from $P$ to $R$.

For $a=0,i=1,r=2$ the levels are 1 and 3. The coefficient budgets at $t=0,1,2$ are $3,2,2$ trits for two output trits. The theorem assumes the field equalities **exactly**. Its error budget concerns the series representative. Finitely many values do not determine the entire series.

## Theorem map

| Component | Declarations and scope |
|---|---|
| [Universal](../../cyclotomic/universalformal/Universal.lean) | `extract_iff`, `lift_value` and `attainable` use a commutative integral domain and a divisor with nonzero constant term. They give success, the lifted coefficient and its full coset. `exactDiv` uses classical choice. This is a specification of exact division. |
| [Sharp](../../cyclotomic/sharpformal/Sharp.lean) | Over $\mathbf Z_3$, `weighted` gives sufficiency. For a nonempty list of distinct indices with specified minimum $k$, `sharp_iff` gives the least uniform precision $m+\lfloor r/(2\cdot3^k)\rfloor$ among successful inputs. `prefix_iff` uses that same expression for success through the first $r+1$ divisions. `empty_prefix` covers zero divisions. No coordinatewise optimality is claimed. |
| [Quotient](../../cyclotomic/quotientformal/Quotient.lean) | `compatible` preserves the factor $XD_n$. `strong_iff_limit` and `matches_iff_limit` characterize coefficientwise convergence for rows satisfying trace. `signed_pair_iff` equates trace with unique reconstruction at **all** levels including zero. |
| [Interpolation](../../cyclotomic/interpolationformal/Interpolation.lean) | `eval_iff` gives the evaluation kernel for one root in $S$. `field_eval_iff` transports it to $K$. `at_B` proves the denominator is nonzero. `Symbol.field_interpolation` and `Symbol.field_pair_iff` use one root per positive level, the symbol laws and both signs. |
| [Prefix](Prefix.lean) | `carry_from_prefix` requires roots only at the indicated finite set of levels of a single sign. It uses neither an assumed infinite interpolant identity nor any assertion about the other sign. |

The curve-specific symbol, period, Hecke law, agreement of an analytic candidate with the field identities, and vanishing below $r$ remain arithmetic inputs. This audit does not establish BSD, scalar identities or a family-wide nonvanishing claim.

## Replay and scope

Use the [pinned setup](../../cyclotomic/universalformal/README.md#reproduce), including `Mathlib.RingTheory.PowerSeries.PiTopology` and `Mathlib.RingTheory.PowerSeries.Evaluation` in the cache. Run from the repository root.

~~~sh
sh research/manuscript/lean/check.sh
~~~

`LEAN_PROJECT` may point to an absolute populated Lean project with identical `lean-toolchain`, `lakefile.toml` and `lake-manifest.json`. The [driver](check.sh) compares these pins, compiles all five source files in a fresh temporary directory with warnings as errors, and compares the four archived sets of reports and the [new reports](axioms.txt). [Audit.lean](Audit.lean) then enumerates kernel declarations from each imported module's environment data. It rejects new axioms directly and rejects dependencies beyond `propext`, `Classical.choice` and `Quot.sound` via `Lean.collectAxioms`. This covers auxiliary declarations as well as the selected named reports. A proof placeholder would introduce `sorryAx`.

The replay passed on Lean 4.30.0 with Mathlib at `c5ea00351c28e24afc9f0f84379aa41082b1188f`. The [declaration totals](declarations.txt) include generated theorems.

| Module | Selected reports | Kernel declarations | Of which theorem declarations |
|---|---:|---:|---:|
| Universal | 17 | 82 | 62 |
| Sharp | 19 | 52 | 47 |
| Quotient | 36 | 111 | 86 |
| Interpolation | 39 | 88 | 69 |
| Prefix | 4 | 14 | 13 |
| **Total** | **115** | **347** | **277** |

A separate negative control replaced the temporary `Prefix` module with an import of `Interpolation` and a fresh axiom named `arbitrary`. The audit rejected the unreported addition. These checks use the pinned Lean environment and its imported dependencies. They are separate from the [Atlas library audit](../../../lean/STATUS.md#verification).
