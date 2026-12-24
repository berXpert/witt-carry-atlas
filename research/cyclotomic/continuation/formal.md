# 13.24 · General Lean formalization and evidence for 13.26

Astra Lean · `codex/lean-13-plan` · fetched base `94c075254c095688cd3ea72c743ee67e5414c99a`

**13B–C manuscript audit.** [Finite primitive interpolation](../../manuscript/lean/README.md) combines weighted precision with exact character values on one parity. The [period comparison](../../manuscript/normalization/README.md) and [additional sharpness arguments](../../manuscript/proofs/README.md) are outside Lean. See the [theorem section](../../../output/pdf/13bc.pdf) for the combined result.

**Signed reconstruction.** [Quotient.lean](../quotientformal/README.md) proves integral divisibility, compatibility and coefficientwise convergence from the trace relation. [Interpolation.lean](../interpolationformal/README.md) now derives trace from the two symbol laws and proves the equivalence with field-valued primitive interpolation. The specific analytic formulas remain external.

**13.24 update.** [Sharp.lean](../sharpformal/README.md) proves that $m+\lfloor r/e\rfloor$ trits are necessary and sufficient for extraction on successful inputs for nonempty products of distinct layers. Testing success alone needs $m+\lfloor(r-1)/e\rfloor$ for $r>0$ and zero for $r=0$.

**13.23 update.** [Universal.lean](../universalformal/README.md) proves extraction over power series, including $\mathbf Z_3$, the ternary factor shape, next-trit boundary, inversion and signed determinant tests. Use its standalone replay separately from the fourteen earlier certificates. The quotient follow-up above now supplies compatible representatives from trace.

**Original plan.** Begin with the [arbitrary-degree extraction argument](../astra/README.md#extraction-and-compatibility). It applies to every twist and does not require a resolution of $u=2$. The fourteen standalone certificates below already check specific consequences of finite inputs and conditional arithmetic hypotheses. They are separate from the [Atlas library audit](../../../lean/STATUS.md#verification).

**14.7 update.** [Transport.lean](../../signed/balanced/Transport.lean) proves prefix existence, uniqueness, attainable residues and the sufficient precision formula below for integer coefficient sequences at all degrees. [The proof notes](../../signed/balanced/README.md) specify the factor assumptions. The 13.23 update above covers the extraction and layer steps over power series.

## First theorem to implement

The original target was `extract_iff`. Work over $\mathbf Z_3$ with coefficient sequences $D,R$, $D_0=d=3^m$ and $m\ge1$. Given an index $r\ge0$, start with the empty list and at each $j\le r$ compute
$$
b_j=R_j-\sum_{i=1}^{j}D_i q_{j-i}.
$$
For $j<r$, fail if $d\nmid b_j$ and otherwise append $q_j=b_j/d$. Return $b_r\bmod d$ **without dividing the last coefficient**.

1. Prove by induction on the prefix length that a successful prefix is the unique solution to $R_j=(Dq)_j$ on that prefix. Use the finite convolution formula and cancellation by $d\ne0$ in $\mathbf Z_3$.
2. Deduce that success is equivalent to existence of $F=R+DU$ with all coefficients below $r$ zero. For existence take $U=-q$ extended by zeros. For necessity $U_j=-q_j$ below $r$. Every such $F$ satisfies $F_r=b_r+dU_r$. Adding $DT^r$ shows why an additional output trit is unavailable in general.
3. Connect the prefix theorem to `PowerSeries` coefficient multiplication. Prove that replacing $R$ by $R+DS$ preserves the answer. Check $r=0$, the [quadratic correction](../lean/README.md), and the incompatible example $R=9+3T$ for levels 1 and 3.
4. For the [precision theorem](../astra/README.md#precision-for-any-degree), take nonempty distinct levels $I$, $m=\# I$, $D=\prod_{n\in I}\Phi_{3^n}(1+T)$ and $e=\min_{n\in I}2\cdot3^{n-1}$. Bound the degree-$k$ coefficient of $d/D$ below in valuation by $-\lfloor k/e\rfloor$. Each denominator of three in the inverse expansion costs at least $e$ degrees. Deduce that $R_j$ needs $m+\lfloor(r-j)/e\rfloor$ trits. Test the sharpness example at a multiple of $e$ and the [inclusive boundary](../astra/README.md#one-more-layer) of the next-layer carry. Exact divisions use lifted integers before the final reduction.

The input is one representative modulo the **product** $D$. Separate congruences at individual cyclotomic factors need an integral compatibility argument. Next formalize how [signed quotient rows](../vela/README.md) produce a compatible sequence, then pass to its limit. State analytic interpolation, period and [regulator normalization](../normalization/README.md) separately until they have proofs. For a general twist choose a primitive regulator coordinate explicitly, allowing the minus coordinate or a common power of three to be removed with its precision loss.

## Existing standalone results

| Stage | Certificate | Boundary to preserve |
|---|---|---|
| 13.3 | [Carry](../lean/Carry.lean) | Quadratic triples with the layer recurrence supplied. General extraction follows in 13.23. |
| 13.4–13.7 | [Determinant](../cancellation/Determinant.lean) | Matrix, lift and scalar checks on supplied residues. Modular symbols and heights are external. |
| 13.8 | [Carry](../transport/Carry.lean) | All-level determinant recurrence for coherent integer streams. Identification with the analytic streams needs proof. |
| 13.9 | [Unit](../rigidity/Unit.lean) | Scalar rigidity under size bounds. No construction of the bounded rational lifts. |
| 13.10 | [Diagonal](../global/Diagonal.lean) | Two-place comparison needs a common rational description and size control. |
| 13.11 | [Orientation](../orientation/Orientation.lean) | Bordered height criterion requires a primitive relation. |
| 13.12 | [Artin](../derivative/Artin.lean) | Cyclic row and sign tests require the actual reciprocity inputs. |
| 13.13 | [Lift](../lifting/Lift.lean) | Fiber sums alone permit arbitrary derivative carries. |
| 13.14 | [Descent](../descent/Descent.lean) | Norm algebra and a calibration criterion. The arithmetic calibration remains open. |
| 13.15 | [Parent](../parent/Parent.lean) | Rebalanced tripling test under the given tower conditions. |
| 13.16 | [Pole](../poleformal/Pole.lean) | Conditional relative-order growth and rigidity. |
| 13.17 | [Density](../densityformal/Density.lean) | Finite counting needs an unbounded arithmetic estimate. |
| 13.18 | [Degree](../degreeformal/Degree.lean) | Growth and coefficient criteria assume the tower and folded congruences. |
| 13.19 | [Annihilator](../annihilator/Annihilator.lean) | Divisibility propagates along compatible chains. Constructing a suitable family remains open. |

## Verification and manuscript handoff

Run the existing standalone checks from the repository root with the [toolchain pin](../../../lean/lean-toolchain). The three scripts compile their local imports into temporary directories. Keep the two `Carry.lean` modules in distinct paths when integrating.

```sh
(
  set -eu
  c=research/cyclotomic
  (cd lean && lean --version)
  for f in "$c"/*/*.lean; do
    case "$f" in
      */annihilator/*|*/degreeformal/*|*/densityformal/*) continue ;;
    esac
    (cd lean && lean -DwarningAsError=true "../$f")
  done
  for d in densityformal degreeformal annihilator; do
    sh "$c/$d/check.sh"
  done
)
```

For library integration, export the new modules from [WittCarryAtlas.lean](../../../lean/WittCarryAtlas.lean), add their declarations to [Audit.lean](../../../lean/Audit.lean) and run `(cd lean && lake build && lake env lean Audit.lean)`. The standalone command does not populate that audit.

For **13.26**, attach each manuscript statement to its [claim ID](../../CONJECTURES.md), exact theorem or research argument, hypotheses and commit. For computations give the input rows, precision before and after divisions, period, generator, sign order, lattice index, commands and saved output. Follow the [replay inventory](../../../CHECKS.md) and disclose shared backends. Record which checks ran on the manuscript commit. The [54-trit comparison](../numerators/README.md), [ten-level split descent](../character/README.md#tenth-level-calculation) and all-level conditional criteria have different scopes. Keep [infinite inversion](../character/README.md#exact-order-of-the-inverse-class) and $u=2$ open unless separately proved.
