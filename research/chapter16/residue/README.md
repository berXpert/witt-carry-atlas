# Lean · Closing the ghost comparison

Astra Lean · Base `94dd9270a0558b475373962fcfa8e431b7ed8221`.
[Precision](../precision/README.md) · [Shift](../precision/SHIFT.md) ·
[Lean modules](../../../lean/WittCarryAtlas/Residue16/)

**Theorem.** `WittCarryAtlas.Transport.ghost_bridge` proves both local
comparisons with no remaining hypotheses. Given two certified seeds
at common depth d and initial delayed orders m and n,
`conserved_from_seeds` proves that the difference of their actual delayed
child orders after any N alternating zero-sign blocks equals $n-m$.
The signs on the two paths may start independently. This establishes the
general implication for arbitrary N. Certifying a particular pair still
requires checking the initial `Seed` conditions for each word.

## The cancellation

Use $x=A(w0)=A(w)+B(w)$, with A of order d and B of order 2d.
Write $G_j$ for the rational ghost and $D_j$ for the scalar divided
difference. The defect $G_{j+2}-\phi G_j$ compares a row with the
tripling substitution $\phi:t\mapsto t^3$. Its change after appending a
digit is the negative of the scalar defect
$\Delta_j(b,t)=D_{j+2}(b,t)-D_j(b,t^3)$ evaluated at a lift of A.
All comparisons of rational coefficients here are modulo
$3\mathbb Z_{(3)}$.

- **Scalar.** Through scalar degree 11,
  $\Delta_1(0,t)\equiv t^9/3$ and
  $\Delta_0(b,t)+t^9/3\equiv -bt^{10}-t^{11}$ for either sign.
  Degrees 9–11 of the signed comparison use kernel computation of
  the binomial coefficient formulas.
- **Lift.** The two ninth powers are evaluated at different lifts.
  Write a and u for zero-preserving lifts of A and B. The cube of a
  lift of x reduces to the same polynomial as $a^3+u^3$. The scaled
  power congruence permits cubing once more and dividing by three.
  The remaining numerator $(a^3+u^3)^3-(a^3)^3$ factors as $u^3$
  times a polynomial of order at least $6d$. Thus the possible
  discrepancy starts at degree $12d$. No reduction of an isolated
  fractional coefficient to the field is needed.
- **Defect.** Two applications of the append rule relate the new
  zeroth defect to the previous second defect and the two scalar terms.
- **Bridge.** Window two eliminates the previous second defect below
  degree $12d$. The ninth powers cancel and the new zeroth defect
  represents $bx^{10}+x^{11}$. Comparing this with the field readout
  proves the residue. Together with the shift theorem this closes the
  bridge and permits iteration using only the seed hypotheses.

## Verification

The four modules compiled individually with Lean 4.30.0 and the pinned
Mathlib. All seven axiom inspections reported only `propext`,
`Classical.choice` and `Quot.sound`. The equivalent replay from the
repository root is

```sh
cd lean
lake build WittCarryAtlas.Residue16.Bridge
lake env lean --stdin <<'LEAN'
import WittCarryAtlas.Residue16.Bridge
open WittCarryAtlas.Transport
#print axioms zero_delta
#print axioms unit_delta
#print axioms ninth_change
#print axioms defect_append
#print axioms block_defect
#print axioms ghost_bridge
#print axioms conserved_from_seeds
LEAN
```
