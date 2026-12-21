import WittCarryAtlas.Ratios.UpperRange

/-! # Universal rational realization by genuine ternary Witt words

The required ratio is oriented. The two polynomial orders may have a
common multiplier even for a reduced fraction.
-/
noncomputable section
namespace WittCarryAtlas.Ratios
open Witt Ternary
local notation "𝔽" => ZMod 3
variable {w u v : List 𝔽} {k h n g : ℕ} {x y r s : ℚ}
set_option maxHeartbeats 1200000

/-- Every rational at least one occurs as the second order divided by the first. -/
theorem realize (r : ℚ) (hr : 1 ≤ r) : ∃ w : List 𝔽, ratio w = r := by
  rcases lt_or_ge r 3 with h|h
  · obtain ⟨w,_,hw⟩ := unit_realization hr h
    exact ⟨w,hw⟩
  obtain ⟨w,_,n,_,hw⟩ := upper_realization h
  exact ⟨gap w n,hw⟩

theorem ratio_fraction_iff {a b : ℕ} (hb : 0 < b) :
    ratio w = (a : ℚ)/b ↔ b * secondDepth w = a * depth w := by
  have hd : (0:ℚ) < depth w := by exact_mod_cast depth_pos w
  have ht : (0:ℚ) < b := by exact_mod_cast hb
  rw [ratio,div_eq_div_iff hd.ne' ht.ne',mul_comm (secondDepth w : ℚ)]
  norm_cast

/-- Positive natural orders at the requested ratio, with no coprimality requirement. -/
theorem realize_nat (a b : ℕ) (hb : 0 < b) (hab : b ≤ a) :
    ∃ w : List 𝔽, 0 < depth w ∧ 0 < secondDepth w ∧ b * secondDepth w = a * depth w := by
  have ht : (0:ℚ) < b := by exact_mod_cast hb
  have hr : (1:ℚ) ≤ a / (b:ℚ) :=
    (le_div_iff₀ ht).mpr (by rw [one_mul]; exact_mod_cast hab)
  obtain ⟨w,hw⟩ := realize _ hr
  exact ⟨w,depth_pos w,secondDepth_pos w,(ratio_fraction_iff hb).mp hw⟩

/-- The same identity for the actual orders, explicitly excluding infinity. -/
theorem realize_orders (a b : ℕ) (hb : 0 < b) (hab : b ≤ a) :
    ∃ w : List 𝔽, 0 < d w ∧ d w < ⊤ ∧ 0 < e w ∧ e w < ⊤ ∧
      (b : ℕ∞) * e w = (a : ℕ∞) * d w := by
  obtain ⟨w,_,_,he⟩ := realize_nat a b hb hab
  obtain ⟨h₁,h₂,h₃,h₄⟩ := positive_orders w
  refine ⟨w,h₁,h₂,h₃,h₄,?_⟩
  rw [d_eq_natTrailingDegree,e_eq_natTrailingDegree,← Nat.cast_mul,← Nat.cast_mul]
  exact congrArg Nat.cast he

end WittCarryAtlas.Ratios
