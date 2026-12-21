import WittCarryAtlas.Ternary.CollisionAux

/-! # The middle pair and its signed polynomial windows -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v i : 𝔽} {s n h : ℕ}
variable {j m k : ℕ}
variable {x y z t : 𝒫} {l : List 𝔽}
variable {N : ℕ} {g : 𝒫}

theorem At17.z_first (hw : At17 w) : First (A (zz w)) (depth w) (lowSign w) := by
  have h := depth_first (zz w)
  change First _ _ (lowSign (zz w)) at h
  rw [hw.zeros.2.1,hw.zeros.2.2.1] at h
  exact h

theorem At17.j_van (hw : At17 w) : Van (B (zz w)) (5*depth w) :=
  (second_first _).1.cut hw.zeros.2.2.2.ge

theorem start_A (w : List 𝔽) (hb : b ≠ 0) :
    A (start17 w b) = C b*A (zz w)^2+B (zz w) := by
  rw [start17,A,U_append_sign _ (sq_eq_one_iff.mp (unit_sq (neg_ne_zero.mpr hb))),map_neg]
  ring

theorem At17.mid_A (hw : At17 w) (hb : b ≠ 0) :
    let z := A (zz w)
    Van (A (mid17 w b) - (C b*z^4 + z^5 + z^2*B (zz w) - z^7)) (8*depth w) := by
  have hz := hw.z_first.1
  have hj := hw.j_van
  have h₀ := hw.aux_zero.cut (show 8*depth w ≤ 9*depth w by omega)
  have h₁ := (hz.pow 8).left (C b)
  have h₂ := (((hz.pow 2).left (C b)).mul (hj.pow 2)).cut (m := 8*depth w) (by omega)
  have h₃ := ((hz.pow 4).mul hj).cut (m := 8*depth w) (by omega)
  have h₄ := ((hj.pow 2).left (C b)).cut (m := 8*depth w) (by omega)
  have ha : A (mid17 w b) = B (start17 w b)-C b*A (start17 w b)^2 :=
    U_append_sign _ (sq_eq_one_iff.mp (unit_sq hb))
  dsimp only
  rw [ha,start_A w hb,start17,B_append_sign _ (sq_eq_one_iff.mp
    (unit_sq (neg_ne_zero.mpr hb))),map_neg]
  apply ((((h₀.add h₁).sub h₂).sub h₃).sub h₄).rewrite_poly
  have h := const_sq hb
  grind only

theorem At17.mid_B (hw : At17 w) (hb : b ≠ 0) :
    let z := A (zz w)
    Van (B (mid17 w b) - (C b*z^6 + C b*z^8 + z^11 + B (zz w)*z^6)) (12*depth w) := by
  obtain ⟨_,hd,he⟩ := hw.first_unit hb
  have h₀ := unit_terms (w := start17 w b) (n := 12*depth w) hb (by omega) (by omega) (by omega)
  have hx : Van (A (start17 w b) - C b*A (zz w)^2) (5*depth w) := by
    rw [start_A w hb,add_sub_cancel_left]; exact hw.j_van
  have h₁ := (hx.cube.mul (depth_first (start17 w b)).1).left (C b)
  have h₂ := hx.raise ((hw.z_first.1.pow 2).left _) (by omega) 4
  unfold mid17
  apply (((h₀.add (hw.aux_start hb)).add (h₁.cut (by omega))).add (h₂.cut (by omega))).rewrite_poly
  rw [start_A w hb]
  have h := const_sq hb
  grind only

theorem At17.middle (hw : At17 w) (hb : b ≠ 0) :
    Safe (mid17 w b) ∧ depth (mid17 w b) = 4*depth w ∧
    secondDepth (mid17 w b) = 6*depth w := by
  obtain ⟨hs,hd,he⟩ := hw.first_unit hb
  have hp := depth_pos w
  have hu : unitEnd (start17 w b) := ⟨_,_,neg_ne_zero.mpr hb,rfl⟩
  have hy := (hu.regular.reset hb (by omega)).1
  have hz := hw.z_first
  have h₀ : Van (A (mid17 w b) - C b*A (zz w)^4) (5*depth w) := by
    apply ((((hw.mid_A hb).cut (show 5*depth w ≤ 8*depth w by omega)).add
      (hz.1.pow 5)).add (((hz.1.pow 2).mul hw.j_van).cut (by omega)) |>.sub
        ((hz.1.pow 7).cut (by omega))).rewrite_poly
    ring
  exact ⟨hs.unit hb,(((hz.pow 4).scale hb).congr h₀ (by omega)).depth_sign.1,by unfold mid17; omega⟩

/-- Three-halves inputs give the same pair comparison at every depth. -/
theorem half_pair (hs : Safe w) (hu : unitEnd w) (he : 2*secondDepth w = 3*depth w)
    (hb : b ≠ 0) :
    Van (A (w++[b,b]) - (A w^3-C b*B w^2-A w^2*B w)) (3*secondDepth w) ∧
    Van (B (w++[b,b]) - (B w-C b*A w^2)^3) (6*depth w) := by
  have hp := hu.scales.1
  obtain ⟨hd,ht,_⟩ := hu.regular.three_halves hb he
  have hv : unitEnd (w++[b]) := ⟨_,_,hb,rfl⟩
  have hp' := hv.scales.1
  unfold tied at ht
  constructor
  · have h₀ := hs.aux_window (n := 3*secondDepth w) hu (by omega) le_rfl
    have ha := (depth_first w).1
    have hh := (second_first w).1
    have h₁ := (ha.pow 5).cut (m := 3*secondDepth w) (by omega)
    have h₂ := (ha.pow 7).cut (m := 3*secondDepth w) (by omega)
    have h₃ := ((ha.pow 8).left (C b)).cut (m := 3*secondDepth w) (by omega)
    have h₄ := (((ha.pow 2).left (C b)).mul (hh.pow 2)).cut (m := 3*secondDepth w) (by omega)
    have h₅ := ((ha.pow 4).mul hh).cut (m := 3*secondDepth w) (by omega)
    rw [A_repeat_sign _ (sq_eq_one_iff.mp (unit_sq hb)),K]
    apply (((((h₀.add h₁).sub h₂).sub h₃).add h₄).sub h₅).rewrite_poly
    ring
  · have hh := (hs.unit hb).unit_cube (n := 6*depth w) hv hb (by omega) (by omega) (by omega)
    rwa [show A (w++[b]) = B w-C b*A w^2 from U_append_sign w (sq_eq_one_iff.mp (unit_sq hb)),
      List.append_assoc,List.singleton_append] at hh

end WittCarryAtlas.Ternary
