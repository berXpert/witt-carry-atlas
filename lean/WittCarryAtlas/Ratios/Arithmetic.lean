import WittCarryAtlas.Ratios.Realization

/-! # Arithmetic of realized ratios

The first three results give representatives without identifying a
search algorithm. The last result gives a specific suffix on the
admissible domain, using only the block and zero-tail laws.
-/
noncomputable section
namespace WittCarryAtlas.Ratios
open Witt Ternary
local notation "𝔽" => ZMod 3
variable {w u v : List 𝔽} {k h n g : ℕ} {x y r s : ℚ}
set_option maxHeartbeats 1200000

theorem realize_sum (hu : 1 ≤ ratio u) (hv : 1 ≤ ratio v) :
    ∃ w : List 𝔽, ratio w = ratio u + ratio v :=
  realize _ (by linarith)

theorem realize_product (hu : 1 ≤ ratio u) (hv : 1 ≤ ratio v) :
    ∃ w : List 𝔽, ratio w = ratio u * ratio v :=
  realize _ (one_le_mul_of_one_le_of_one_le hu hv)

/-- Only the quotient needs to be at least one. -/
theorem realize_quotient (hq : 1 ≤ ratio u / ratio v) :
    ∃ w : List 𝔽, ratio w = ratio u / ratio v :=
  realize _ hq

theorem Admissible.ratio_F_one (hw : Admissible w) :
    ratio (F w 1) = 8/9 + ratio w / 3 := by
  have h := hw.scaled_F 0
  norm_num [Descent.forward,Descent.offset] at h
  linarith

theorem Admissible.bounds (hw : Admissible w) :
    4/3 < ratio w ∧ ratio w ≤ 2 := by
  have hl : 4 * (depth w : ℚ) < 3 * secondDepth w := by exact_mod_cast hw.2.1
  have hu : (secondDepth w : ℚ) ≤ 2 * depth w := by exact_mod_cast hw.2.2.1
  exact ⟨ratio_gt_iff.mpr (by linarith),(div_le_iff₀ (by exact_mod_cast depth_pos w)).mpr hu⟩

theorem Admissible.fixed_addition (hw : Admissible w) (g : ℕ) :
    ratio (gap (F w 1) (2+g)) = ratio w + 8/3 + 2*g := by
  have hf := hw.ratio_F_one
  obtain ⟨hl,hu⟩ := hw.bounds
  rw [gap_ratio (hw.blockF le_rfl).2.2.1 (by linarith) (by linarith),hf]
  ring

theorem Admissible.add_suffix (hw : Admissible w) :
    ratio (w++[0,1,0,1,1,0,1,0,1,1,0,0]) = ratio w + 8/3 := by
  simpa [gap_eq,F_word,headBlock] using hw.fixed_addition 0

end WittCarryAtlas.Ratios
