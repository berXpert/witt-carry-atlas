import WittCarryAtlas.Ratios.Drift

/-! # The cancellation one stage before the first repetition -/
noncomputable section
open Polynomial
namespace WittCarryAtlas.Ratios
open Witt Ternary
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {b a : 𝔽} {m n k r N : ℕ}
variable {x y z u v j h t : 𝒫}
set_option maxHeartbeats 1200000

theorem Admissible.endpoint_K (hw : Admissible w) (he : secondDepth w = 2*depth w) :
    First (K (Z w)) (4*depth w) 1 := by
  obtain ⟨hr,_,hs⟩ := hw.2.2.2 he
  have hp := depth_pos w
  have hc := hr.aux_cube (by omega) (by omega)
  have hf := depth_first w
  have hg := second_first w
  have h := ((hf.mul hg).mul (depth_first (Z w))).negate
  obtain ⟨hd,hz⟩ := zero_keeps (w := w) (by omega)
  change lowSign (Z w) = lowSign w at hz
  change First _ _ (-(lowSign w*secondSign w*lowSign (Z w))) at h
  rw [hz,hs,show -(lowSign w*(-1)*lowSign w) = 1 by
    rw [show -(lowSign w*(-1)*lowSign w) = lowSign w^2 by ring]
    exact unit_sq hf.2.2,hw.range.start.1,he,show depth w+2*depth w+depth w = 4*depth w by omega] at h
  apply h.congr (m := 4*depth w+1) _ (by omega)
  rw [K,show A (Z w) = A w+B w from U_append_zero w,Z,B_append_zero,add_pow_char]
  apply (hc.sub ((hg.1.pow 3).cut (by omega))).rewrite_poly
  ring

theorem Admissible.endpoint_pair (hw : Admissible w) (he : secondDepth w = 2*depth w) :
    6*depth w < depth (S w) := by
  have hp := depth_pos w
  have hu := zero_aux hw.1 (by omega) he.le
  rw [he,show 3*(2*depth w) = 6*depth w by omega,(hw.2.2.2 he).2.2] at hu
  have hk := hw.endpoint_K he
  have hd := hw.range.start.1
  have ht : d (Z w) = ↑(depth w) := (d_eq_natTrailingDegree _).trans (congrArg Nat.cast hd)
  have h := (repeat_gt_iff (z := Z w) (b := 1) (Or.inl rfl) hp ht
    (by rw [e_eq_natTrailingDegree]; apply ENat.coe_le_coe.mpr; change 3*depth w ≤ secondDepth (Z w); have := hw.range.start.2.1; omega) hu.1).mpr
      ⟨hk.1,by rw [hu.2.1,hk.2.1]; decide⟩
  rw [show Z w++[1,1] = S w by simp [S,I],d_eq_natTrailingDegree,ENat.coe_lt_coe] at h
  exact h

theorem Admissible.initial_Y (hw : Admissible w) :
    depth (Z (S w)) = 3*secondDepth w := by
  have hs := hw.range.second.2.1
  rcases hw.2.2.1.eq_or_lt with he|he
  · have ha := hw.endpoint_pair he
    exact (zero_unequal (w := S w) (by omega)).trans (by omega)
  have ha := (short_A hw.1 (by have := hw.2.1; omega) he).depth_sign.1
  exact (zero_unequal (w := S w) (by omega)).trans (by omega)

end WittCarryAtlas.Ratios
