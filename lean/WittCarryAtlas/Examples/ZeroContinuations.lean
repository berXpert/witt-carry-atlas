import WittCarryAtlas.Examples.PairedBranches
import WittCarryAtlas.Examples.ZeroCertificates
import WittCarryAtlas.Ternary.ZeroPrediction

/-! # The two zero continuations exchange first orders -/

open Polynomial

namespace WittCarryAtlas.Examples

open Witt Ternary

local notation "p₂" => ([1, 0, 2, 2] : List (ZMod 3))
local notation "z₁" => ([1, 0, 1, 1, 0] : List (ZMod 3))
local notation "z₂" => ([1, 0, 2, 2, 0] : List (ZMod 3))

/-- The two first coefficients at 12 are opposite. The auxiliary
coordinate contributes at 36, before the product of order 37. -/
theorem witness_10110 :
    d z₁ = 13 ∧ e z₁ = 36 ∧ (A z₁).coeff 13 = -1 ∧ (B z₁).coeff 36 = 1 := by
  obtain ⟨hd, he, ha, hb⟩ := witness_1011
  have hr := (d_append_zero_gt_iff (n := 12) hd he).mpr (by rw [ha, hb, neg_neg])
  have h₁ : HasOrder (A z₁) 13 := by
    refine hasOrder_iff.mpr ⟨fun i hi => lt_order_iff.mp hr i (by omega), ?_⟩
    rw [next_10110]
    decide
  obtain ⟨he', hc⟩ := zero_second_of_rise (n := 12) hd he hr aux_1011.1
  exact ⟨h₁, he', next_10110, hc.trans aux_1011.2⟩

/-- The second response at 12 survives in the sum. The product at 37
wins because the auxiliary coordinate first appears at 39. -/
theorem witness_10220 :
    d z₂ = 12 ∧ e z₂ = 37 ∧ (A z₂).coeff 12 = 1 ∧ (B z₂).coeff 37 = 1 := by
  obtain ⟨hd, he, ha, hb⟩ := witness_1022
  have bound : ((13 + 2 * 12 : ℕ) : ℕ∞) < (auxC p₂).trailingDegree := by
    rw [aux_1022.1]
    exact ENat.coe_lt_coe.mpr (by decide)
  have h := (zero_first_of_gt (n := 13) (m := 12) hd he (by decide)).2
  obtain ⟨hd', he', hc⟩ := zero_of_aux_gt hd he (by decide) bound
  rw [ha, neg_neg] at hc
  exact ⟨hd', he', h.trans hb, hc⟩

end WittCarryAtlas.Examples
