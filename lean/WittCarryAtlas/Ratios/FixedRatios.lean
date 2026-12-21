import WittCarryAtlas.Ratios.Arithmetic

/-! # The long blocks as affine maps on ratios -/
noncomputable section
namespace WittCarryAtlas.Ratios
open Witt Ternary
local notation "𝔽" => ZMod 3
variable {w u v : List 𝔽} {k h n g : ℕ} {x y r s : ℚ}
set_option maxHeartbeats 1200000

theorem Admissible.ratio_E_one (hw : Admissible w) :
    ratio (E w 1) = 14/9 + ratio w / 6 := by
  have h := hw.scaled_E (k := 1) le_rfl
  norm_num [Descent.forward,Descent.offset] at h
  linarith

theorem Admissible.F_linear (hw : Admissible w) (hk : 1 ≤ k) :
    9*(2:ℚ)^k * ratio (F w k) = 6*ratio w + 16*((2:ℚ)^k-1) := by
  cases k with
  | zero => omega
  | succ k =>
    have h := hw.scaled_F k
    norm_num [Descent.forward,Descent.offset] at h
    field_simp at h
    rw [pow_succ]
    linarith

theorem Admissible.E_linear (hw : Admissible w) (hk : 1 ≤ k) :
    9*(2:ℚ)^k * ratio (E w k) = 3*ratio w + 18*(2:ℚ)^k-8 := by
  have h := hw.scaled_E hk
  norm_num [Descent.forward,Descent.offset] at h
  field_simp at h
  linarith

def fixedF (k : ℕ) : ℚ := 16*(2^k-1)/(9*2^k-6)
def fixedE (k : ℕ) : ℚ := (18*2^k-8)/(9*2^k-3)

theorem Admissible.F_fixed_iff (hw : Admissible w) (hk : 1 ≤ k) :
    ratio (F w k) = ratio w ↔ ratio w = fixedF k := by
  have hs : (1:ℚ) ≤ 2^k := one_le_pow₀ (by norm_num)
  have ht := hw.F_linear hk
  rw [fixedF,eq_div_iff (by linarith : 9*(2:ℚ)^k-6 ≠ 0)]
  constructor
  · intro h; rw [h] at ht; linarith
  · intro h
    apply mul_left_cancel₀ (by positivity : 9*(2:ℚ)^k ≠ 0)
    linarith

theorem Admissible.E_fixed_iff (hw : Admissible w) (hk : 1 ≤ k) :
    ratio (E w k) = ratio w ↔ ratio w = fixedE k := by
  have hs : (1:ℚ) ≤ 2^k := one_le_pow₀ (by norm_num)
  have ht := hw.E_linear hk
  rw [fixedE,eq_div_iff (by linarith : 9*(2:ℚ)^k-3 ≠ 0)]
  constructor
  · intro h; rw [h] at ht; linarith
  · intro h
    apply mul_left_cancel₀ (by positivity : 9*(2:ℚ)^k ≠ 0)
    linarith

theorem fixedF_interior (hk : 2 ≤ k) : 4/3 < fixedF k ∧ fixedF k < 2 := by
  have hs : (2:ℚ)^2 ≤ 2^k := pow_le_pow_right₀ (by norm_num) hk
  have hp : 0 < 9*(2:ℚ)^k-6 := by linarith
  rw [fixedF,lt_div_iff₀ hp,div_lt_iff₀ hp]
  constructor <;> linarith

theorem fixedE_interior (hk : 1 ≤ k) : 4/3 < fixedE k ∧ fixedE k < 2 := by
  have hs : (2:ℚ)^1 ≤ 2^k := pow_le_pow_right₀ (by norm_num) hk
  have hp : 0 < 9*(2:ℚ)^k-3 := by linarith
  rw [fixedE,lt_div_iff₀ hp,div_lt_iff₀ hp]
  constructor <;> linarith

theorem Admissible.F_one_ne (hw : Admissible w) : ratio (F w 1) ≠ ratio w := by
  rw [Ne,hw.F_fixed_iff le_rfl,show fixedF 1 = 4/3 by norm_num [fixedF]]
  exact hw.bounds.1.ne'

end WittCarryAtlas.Ratios
