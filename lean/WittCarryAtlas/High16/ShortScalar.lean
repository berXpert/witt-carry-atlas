import WittCarryAtlas.Ternary.ScalarTripling

/-! Precision beyond the first nonzero scalar term in row two. -/
noncomputable section
namespace WittCarryAtlas.High16
open Polynomial Witt Ternary

set_option maxRecDepth 4096 in
set_option maxHeartbeats 1000000 in
theorem row_two {b : ℤ} (hb : b = 1 ∨ b = -1) :
    AgreeThrough 3 35 (triplingDelta 2 b) (C (-1)*X^27) := by
  have h : AgreeThrough 3 27 (triplingDelta 2 b) (C (-1)*X^27) :=
    (tripling_sharp hb 2).1
  intro i hi
  by_cases ht : i ≤ 27
  · exact h i ht
  rw [coeff_C_mul_X_pow,if_neg (by omega),sub_zero]
  by_cases hm : 3 ∣ i
  · obtain ⟨k,rfl⟩ := hm
    rw [triplingDelta,coeff_sub,coeff_expand (by decide : 0 < 3),
      if_pos (dvd_mul_right _ _),Nat.mul_div_cancel_left _ (by decide),
      scalarD_coeff_choose hb _ (by omega),scalarD_coeff_choose hb _ (by omega),
      Nat.choose_eq_fast_choose]
    generalize hx : (_ : ℚ) - _ = x
    refine negligible_iff_multiple.mpr ⟨x/3,⟨_,?_,_,Rat.mul_den_eq_num _⟩,by push_cast; ring⟩
    rw [← hx]
    have hk : k = 10 ∨ k = 11 := by omega
    rcases hk with rfl|rfl <;> rcases hb with rfl|rfl <;> decide +kernel
  exact tripling_off hb hm (by omega)

end WittCarryAtlas.High16
