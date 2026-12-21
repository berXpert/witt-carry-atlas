import WittCarryAtlas.Ternary.Reduction17

/-! # Re-entering 17/9 from 18/17 without the 10/9 lower bound -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v i : 𝔽} {s n h : ℕ}
variable {j m k : ℕ}
variable {x y z t : 𝒫} {l : List 𝔽}

theorem EntryBase.weak_A (hw : EntryBase w) (hb : b ≠ 0) (hc : c ≠ 0) :
    Van (A (entryTwo w b c) - B w^3) (4*depth w) := by
  have he := hw.2.2
  have hz := hw.z_van
  have ht := hw.open_window (n := 4*depth w) hb (by omega) (by omega)
  have ha := hw.first_A hb
  have hv := ha.perturb ((hz.pow 2).left (-(C b))) (by omega)
  rw [entryTwo,A,U_append_sign _ (sq_eq_one_iff.mp (unit_sq hc))]
  apply (((ht.add ((hz.pow 4).left (C b))).add ((hz.pow 5).cut (by omega))).sub
    (((hv.pow 2).left (C c)).cut (by omega))).rewrite_poly
  unfold zeroA
  ring

theorem EntryBase.weak_B (hw : EntryBase w) (hb : b ≠ 0) (hc : c ≠ 0) :
    Van (B (entryTwo w b c) - C (-b)*zeroA w^6) (8*depth w) := by
  apply (((hw.second_B hb hc).cut (show 8*depth w ≤ 9*depth w by omega)).add
    ((hw.z_van.pow 8).left (C c))).rewrite_poly
  rw [map_neg]; ring

theorem EntryBase.enter17 (hw : EntryBase w) (he : 17*secondDepth w = 18*depth w)
    (hb : b ≠ 0) (hc : c ≠ 0) :
    At17 (entryTwo w b c) ∧ depth (entryTwo w b c) = 3*secondDepth w ∧
    secondDepth (entryTwo w b c) = 6*depth w ∧ lowSign (entryTwo w b c) = secondSign w ∧
    secondSign (entryTwo w b c) = -b := by
  have hp := depth_pos w
  obtain ⟨hs,ht,hd,hj,ha,hk⟩ := hw.open_step hb (by omega)
  obtain ⟨hu,hd',hj',ha',hk'⟩ := ht.1.regular.band_step ht.2 hc
  unfold entryTwo
  exact ⟨⟨⟨hs.unit hc,hu.1,by omega⟩,by omega⟩,by omega,by omega,ha'.trans hk,hk'.trans ha⟩

theorem EntryBase.pivot_R (hw : EntryBase w) (he : 17*secondDepth w = 18*depth w)
    (hb : b ≠ 0) (hc : c ≠ 0) :
    Van (R (entryTwo w b c) - (C (-b)*A w^54 - B w^51)) (48*secondDepth w+4*depth w) := by
  have hx := (hw.weak_A hb hc).raise ((second_first w).1.pow 3) (by omega) 16
  have hy := (hw.weak_B hb hc).cube.cube
  rw [mul_pow,cube_const,mul_pow,cube_const] at hy
  have hz : Van (zeroA w-A w) (secondDepth w) := by
    rw [zeroA,A,U_append_zero,add_sub_cancel_left]; exact (second_first w).1
  have ht := ((hz.squares hw.z_van (depth_first w).1).cube.cube.cube).left (C (-b))
  unfold R
  apply (((hy.cut (show 48*secondDepth w+4*depth w ≤ 3*(3*(8*depth w)) by omega)).add
    (ht.cut (by omega))).sub (hx.cut (by omega))).rewrite_poly
  ring

end WittCarryAtlas.Ternary
