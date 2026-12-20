import WittCarryAtlas.Ternary.Coverage15

/-! # Excluding small second orders with the inclusive degree-15 certificate -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v : 𝔽} {s n h : ℕ}

set_option maxRecDepth 4096 in
set_option maxHeartbeats 4000000 in
private theorem labels_ok :
    Rows.block (fun i => let t := (Rows.label Rows.table15 i).2
      decide ((4 ≤ t ∧ 2 ∣ t) ∨ 15 ≤ t)) 0 490 = true := by
  decide +kernel

/-- Only the second label is used. In particular, overflow of the
first order does not truncate the argument. -/
theorem second_allowed (w : List 𝔽) :
    (4 ≤ secondDepth w ∧ 2 ∣ secondDepth w) ∨ 15 ≤ secondDepth w := by
  obtain ⟨i,hi,he⟩ := Rows.coverage15.word w
  have h := Rows.block_iff.mp labels_ok i (by omega) hi
  dsimp only at h
  rw [decide_eq_true_eq,he] at h
  dsimp only [cappedPair] at h
  omega

end WittCarryAtlas.Ternary
