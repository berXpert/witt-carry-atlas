import WittCarryAtlas.Precision16.Shift

noncomputable section
open Polynomial
namespace WittCarryAtlas.Transport
open Witt Ternary

def ninth : ℚ[X] := C (3:ℚ)⁻¹ * X^9

theorem zero_delta : AgreeThrough 3 11 (triplingDelta 1 0) ninth := by
  intro i hi
  rw [triplingDelta, coeff_sub, coeff_expand (by decide : 0 < 3), scalarD_zero_digit,
    scalarD_zero_digit, coeff_sub, coeff_C_mul_X_pow, coeff_C_mul_X_pow,
    ninth, coeff_C_mul_X_pow]
  simp only [coeff_sub,coeff_C_mul_X_pow]
  split_ifs <;> first | omega | norm_num

theorem unit_delta {c : ℤ} (hc : c = 1 ∨ c = -1) :
    AgreeThrough 3 11 (triplingDelta 0 c + ninth) (-(C (c:ℚ)*X^10 + X^11)) := by
  intro i hi
  rw [coeff_add, triplingDelta, coeff_sub, ninth, coeff_C_mul_X_pow, coeff_neg,
      coeff_add, coeff_C_mul_X_pow, coeff_X_pow]
  by_cases hl : i < 9
  · rw [if_neg (by omega), if_neg (by omega), if_neg (by omega)]
    simpa using (scalar_tripling (j := 0) hc hl i le_rfl)
  rw [coeff_expand (by decide : 0 < 3), scalarD_coeff_choose hc _ (by omega),
    scalarD_coeff_choose hc _ (by omega), Nat.choose_eq_fast_choose]
  have test (x : ℚ) (h : ¬3 ∣ (x/3).den) : x ∈ negligible 3 :=
    negligible_iff_multiple.mpr ⟨x/3,⟨_,h,_,Rat.mul_den_eq_num _⟩,by push_cast; ring⟩
  rcases hc with rfl|rfl <;> interval_cases i <;> apply test <;> decide +kernel

end WittCarryAtlas.Transport
