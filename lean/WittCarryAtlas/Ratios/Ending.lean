import WittCarryAtlas.Ratios.Blocks

/-! # Signed finishing rules -/
noncomputable section
open Polynomial
namespace WittCarryAtlas.Ratios
open Witt Ternary
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {b a : 𝔽} {m n k r N : ℕ}
variable {x y z u v j h t : 𝒫}
set_option maxHeartbeats 1200000

theorem Interior.finish (hw : Interior w) (hb : b ≠ 0) :
    depth (S w++[b]) = 6*depth w ∧ secondDepth (S w++[b]) = 9*secondDepth w ∧
    secondSign (S w++[b]) = secondSign w := by
  have hl := hw.2.1
  have hu := hw.2.2
  obtain ⟨hd,he⟩ := finish_pair hw.1 (by omega) hu
  refine ⟨(depth_below hb (by omega)).trans he,?_⟩
  have hc : Van (auxC (S w)-A (S w)^3) (9*secondDepth w+1) :=
    hw.admitBlock.range.unit_cube one_ne_zero (by omega) (by omega)
      (by change _ < 9*depth (S w); omega) (by change _ < 3*secondDepth (S w); omega)
  have ht := unit_terms (w := S w) (n := 9*secondDepth w+1) hb (by omega) (by omega) (by omega)
  have ha := (depth_first (S w)).1
  have hv : Van (B (S w++[b]) - A (S w)^3) (9*secondDepth w+1) := by
    apply (((ht.add hc).add (((ha.pow 4).left (C b)).cut (by omega))).add
      ((ha.pow 5).cut (by omega))).rewrite_poly
    ring
  have hf := (((short_A hw.1 (by omega) hu).pow 3).congr hv (by omega)).second_sign
  rw [show 3*(3*secondDepth w) = 9*secondDepth w by omega,
    show secondSign w ^ 3 = secondSign w by
      rw [pow_succ,unit_sq (show secondSign w ≠ 0 from (second_first w).2.2),one_mul]] at hf
  exact hf

theorem finish_triple (hw : Interior w) :
    depth (w++[0,1,1,1]) = 6*depth w ∧ secondDepth (w++[0,1,1,1]) = 9*secondDepth w := by
  have h := hw.finish one_ne_zero
  rw [show w++[0,1,1,1] = S w++[1] by simp [S,I,Z]]
  exact ⟨h.1,h.2.1⟩

end WittCarryAtlas.Ratios
