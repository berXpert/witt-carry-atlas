import WittCarryAtlas.Witt.LocalRationals
import WittCarryAtlas.Witt.CarryRows
import WittCarryAtlas.Algebra.OrderBounds

/-! # Additive precision under integral substitution -/

noncomputable section
open Polynomial

namespace WittCarryAtlas.Witt

variable {p : ℕ} [Fact p.Prime]

/-- Lift every coefficient, preserving all zeros simultaneously. -/
def zeroLift (f : (ZMod p)[X]) : ℤ[X] :=
  ∑ i ∈ f.support, monomial i ((f.coeff i).val : ℤ)

theorem coeff_zeroLift (f : (ZMod p)[X]) (i : ℕ) :
    (zeroLift f).coeff i = (f.coeff i).val := by
  rw [zeroLift, finsetSum_coeff, Finset.sum_eq_single i, coeff_monomial_same]
  · exact fun j _ hj => coeff_monomial_of_ne _ (Ne.symm hj)
  · intro hi
    rw [coeff_monomial_same, notMem_support_iff.mp hi]
    simp

theorem reduce_zeroLift (f : (ZMod p)[X]) : reducePoly p (zeroLift f) = f := by
  ext i
  simp [reducePoly, coeff_zeroLift]

/-- The upper cutoff is inclusive. Terms outside the input window vanish exactly,
even if their denominators have arbitrarily large p-parts. -/
theorem AgreeThrough.comp {N M m : ℕ} {f g : ℚ[X]} {u : ℤ[X]}
    (a : AgreeThrough p N f g) (hu : ∀ i < m, u.coeff i = 0) (hM : M < (N+1)*m) :
    AgreeThrough p M (f.comp (rational u)) (g.comp (rational u)) := by
  intro i hi
  rw [← coeff_sub, ← sub_comp, comp_eq_sum_left, sum_def, finsetSum_coeff]
  refine (negligible p).sum_mem fun k _ => ?_
  rw [coeff_C_mul, coeff_sub]
  by_cases hk : k ≤ N
  · rw [← map_pow, rational, coe_mapRingHom, coeff_map, Int.coe_castRingHom]
    exact negligible_mul_integralAt (a k hk) (intCast_mem (integralAt p) _)
  · have h : (m : ℕ∞) ≤ (rational u).trailingDegree := by
      apply le_order_iff.mpr
      intro j hj
      simp [rational, hu j hj]
    rw [le_order_iff.mp (order_pow_ge h k) i
      ((hi.trans_lt hM).trans_le (Nat.mul_le_mul_right m (by omega))), mul_zero]
    exact (negligible p).zero_mem

theorem AgreeThrough.comp_zeroLift {N M m : ℕ} {f g : ℚ[X]} {u : (ZMod p)[X]}
    (a : AgreeThrough p N f g) (hu : (m : ℕ∞) ≤ u.trailingDegree) (hM : M < (N+1)*m) :
    AgreeThrough p M (f.comp (rational (zeroLift u))) (g.comp (rational (zeroLift u))) :=
  a.comp (fun i hi => by simp [coeff_zeroLift, le_order_iff.mp hu i hi]) hM

theorem carryF_comp (p j : ℕ) (b : ℤ) (u : ℤ[X]) :
    (carryF p j (C b) X).comp (rational u) = carryF p j (C b) u := by
  simp only [carryF, scaled, map_sub, map_add, map_pow, rational, coe_mapRingHom,
    map_C, Polynomial.map_X, mul_comp, C_comp, sub_comp, pow_comp, add_comp, X_comp]

end WittCarryAtlas.Witt
