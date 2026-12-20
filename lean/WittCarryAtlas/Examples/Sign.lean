import WittCarryAtlas.Ternary.Sign

/-! Two polynomial examples. Neither asserts that the inputs arise from a Witt word. -/

open Polynomial

namespace WittCarryAtlas.Examples

open Ternary

local notation "t" => (X : (ZMod 3)[X])

theorem one_step_rise :
    HasOrder ((t ^ 4 + t ^ 5) - C 1 * (t ^ 2) ^ 2) 5 ∧
    HasOrder ((t ^ 4 + t ^ 5) - C (-1) * (t ^ 2) ^ 2) 4 := by
  have hA : HasOrder (t ^ 2) 2 := trailingDegree_X_pow 2
  have h4 : HasOrder (t ^ 4) 4 := trailingDegree_X_pow 4
  have h5 : HasOrder (-(t ^ 5)) 5 := by rw [HasOrder, trailingDegree_neg, trailingDegree_X_pow]
  have hB : HasOrder (t ^ 4 + t ^ 5) (2 * 2) := by
    simpa only [sub_neg_eq_add] using h4.sub_of_ne h5 (by decide)
  constructor
  · rw [map_one, one_mul, ← pow_mul, show 2 * 2 = (4 : ℕ) by rfl, add_sub_cancel_left]
    exact trailingDegree_X_pow 5
  · apply order_of_other_sign hA hB (Or.inr rfl)
    rw [coeff_add, coeff_X_pow, coeff_X_pow]
    decide

theorem complete_cancellation :
    t ^ 4 - C 1 * (t ^ 2) ^ 2 = 0 ∧
    (t ^ 4 - C 1 * (t ^ 2) ^ 2).trailingDegree = ⊤ ∧
    HasOrder (t ^ 4 - C (-1) * (t ^ 2) ^ 2) 4 := by
  have h : t ^ 4 - C 1 * (t ^ 2) ^ 2 = 0 := by
    rw [map_one, one_mul, ← pow_mul, show 2 * 2 = (4 : ℕ) by rfl, sub_self]
  refine ⟨h, trailingDegree_eq_top.mpr h, ?_⟩
  have hA : HasOrder (t ^ 2) 2 := trailingDegree_X_pow 2
  have hB : HasOrder (t ^ 4) (2 * 2) := trailingDegree_X_pow 4
  apply order_of_other_sign hA hB (Or.inr rfl)
  rw [coeff_X_pow]
  decide

end WittCarryAtlas.Examples
