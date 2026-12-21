import WittCarryAtlas.Ternary.EntryDiscrepancy

/-! # Two polynomial returns through a repeated opening -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v i : 𝔽} {s n h : ℕ}
variable {j m k : ℕ}
variable {x y z t : 𝒫} {l : List 𝔽}

abbrev repeatAt (w : List 𝔽) (b : 𝔽) := entryTwo w b b
abbrev turn (w : List 𝔽) (b : 𝔽) := entryOne (repeatAt w b) (-b)
abbrev returnOne (w : List 𝔽) (i c : 𝔽) := turn (w++[i]) c
abbrev returnTwo (w : List 𝔽) (b c : 𝔽) := entryTwo (repeatAt w b) (-b) c

def Pivot (w : List 𝔽) := EntryBase w ∧ 5*secondDepth w = 9*depth w

theorem Crossing.base (hw : Crossing w) : EntryBase w :=
  ⟨hw.1,hw.2.1,by have := hw.2.2; have := depth_pos w; omega⟩

theorem Crossing.pivot (hw : Crossing w) (hi : i ≠ 0) :
    Pivot (w++[i]) ∧ depth (w++[i]) = secondDepth w ∧ secondDepth (w++[i]) = 3*depth w := by
  obtain ⟨ht,hd,he,_⟩ := hw.2.1.regular.band_step hw.trap.2 hi
  have := hw.2.2
  have := depth_pos w
  exact ⟨⟨⟨hw.1.unit hi,ht.1,by omega⟩,by omega⟩,hd,he⟩

theorem EntryBase.repeat_step (hw : EntryBase w) (hb : b ≠ 0)
    (hl : 5*depth w ≤ 3*secondDepth w) (hu : secondDepth w < 2*depth w) :
    EntryBase (repeatAt w b) ∧ depth (repeatAt w b) = 3*secondDepth w ∧
    secondDepth (repeatAt w b) = 6*depth w ∧ secondSign (repeatAt w b) = -b := by
  have hp := depth_pos w
  have hx := hw.1.single_repeat hw.2.1 hw.zero.2.1 (by omega) hb
  rw [show w++[0]++[b,b] = repeatAt w b by simp [repeatAt,entryTwo,entryOne]] at hx
  obtain ⟨he,hs,ha,_⟩ := hx
  have hd := (ha hu).1
  exact ⟨⟨(hw.zero.1.unit hb).unit hb,⟨_,_,hb,rfl⟩,by omega⟩,hd,he,hs⟩

theorem EntryBase.repeat_z (hw : EntryBase w) (hb : b ≠ 0)
    (hl : 5*depth w ≤ 3*secondDepth w) (hu : secondDepth w < 2*depth w) :
    Van (zeroA (repeatAt w b) - (B w^3 + A w^4*B w)) (6*depth w) := by
  have hp := depth_pos w
  obtain ⟨_,_,he,_⟩ := hw.repeat_step hb hl hu
  have hx := hw.1.single_window hw.2.1 hw.zero.2.1 (by omega) hb
  rw [show w++[0]++[b,b] = repeatAt w b by simp [repeatAt,entryTwo,entryOne]] at hx
  have hz : Van (zeroA w - A w) (secondDepth w) := by
    rw [show zeroA w = A w+B w from U_append_zero w,add_sub_cancel_left]
    exact (second_first w).1
  have hc := ((hz.cube.mul (depth_first w).1).mul (second_first w).1).cut (m := 6*depth w) (by omega)
  rw [show zeroA (repeatAt w b) = A (repeatAt w b)+B (repeatAt w b) from U_append_zero _]
  convert (hx.add hc).add ((second_first _).1.cut he.ge) using 1
  unfold zeroA; ring

theorem EntryBase.repeat_B (hw : EntryBase w) (hb : b ≠ 0)
    (hl : 5*depth w ≤ 3*secondDepth w) :
    Van (B (repeatAt w b) - C (-b)*A w^6) (8*depth w) := by
  have hz : Van (zeroA w - A w) (secondDepth w) := by
    rw [show zeroA w = A w+B w from U_append_zero w,add_sub_cancel_left]
    exact (second_first w).1
  have h := ((hz.squares hw.z_van (depth_first w).1).cube.left (C (-b))).cut
    (m := 8*depth w) (by omega)
  have hx := ((hw.second_B hb hb).cut (show 8*depth w ≤ 9*depth w by omega)).add
    ((hw.z_van.pow 8).left (C b))
  unfold repeatAt
  convert hx.add h using 1
  rw [map_neg]; ring

theorem Pivot.source (hw : Pivot w) (hb : b ≠ 0) :
    OneSource (repeatAt w b) ∧ depth (repeatAt w b) = 3*secondDepth w ∧
    secondSign (repeatAt w b) = -b := by
  have := hw.2
  have := depth_pos w
  obtain ⟨hv,hd,he,hs⟩ := hw.1.repeat_step hb (by omega) (by omega)
  exact ⟨⟨hv.1,hv.2.1,by omega⟩,hd,hs⟩

theorem Pivot.result (hw : Pivot w) (hb : b ≠ 0) :
    OppCross (turn w b) ∧ depth (turn w b) = 6*secondDepth w ∧ lowSign (turn w b) = b := by
  obtain ⟨hv,hd,hs⟩ := hw.source hb
  have hn := neg_ne_zero.mpr hb
  obtain ⟨_,hd',_,ha,_⟩ := hv.step hn
  exact ⟨(entryOne_iff hn).mpr ⟨hv,hs.symm⟩,by unfold turn; omega,ha.trans (neg_neg _)⟩

theorem Pivot.window (hw : Pivot w) (hb : b ≠ 0) :
    Van (D (turn w b) - C b*(B w^30 - A w^54 + B w^28*A w^4))
      (27*secondDepth w + 6*depth w) := by
  have he := hw.2
  have hp := depth_pos w
  obtain ⟨hv,hd,_⟩ := hw.source hb
  have h₀ := (hv.disc (neg_ne_zero.mpr hb)).cut
    (m := 27*secondDepth w + 6*depth w) (by omega)
  have hz := hw.1.repeat_z hb (by omega) (by omega)
  have ha := (depth_first w).1
  have hh := (second_first w).1
  have hu : Van (zeroA (repeatAt w b) - B w^3) (4*depth w+secondDepth w) := by
    convert (hz.cut (show 4*depth w+secondDepth w ≤ 6*depth w by omega)).add
      ((ha.pow 4).mul hh) using 1
    ring
  have h₁ := (hw.1.repeat_B hb (by omega)).cube.cube.cut
    (m := 27*secondDepth w+6*depth w) (by omega)
  have h₂ := ((hu.cube.cube.mul hv.base.z_van).left (C b)).cut
    (m := 27*secondDepth w+6*depth w) (by omega)
  have h₃ := (((hh.pow 27).mul hz).left (C b))
  unfold turn
  convert ((h₀.add h₁).add h₂).add h₃ using 1
  rw [mul_pow (C (-b)),cube_const,mul_pow (C (-b)),cube_const,map_neg]
  ring


theorem Van.rewrite_poly (h : Van x n) (he : y = x) : Van y n := he.symm ▸ h

def returnCore (w : List 𝔽) := A w^90 - B w^54

theorem Crossing.return_one (hw : Crossing w) (hi : i ≠ 0) (hc : c ≠ 0) :
    OppCross (returnOne w i c) ∧ depth (returnOne w i c) = 18*depth w ∧
    lowSign (returnOne w i c) = c := by
  obtain ⟨hv,_,he⟩ := hw.pivot hi
  obtain ⟨hx,hd,ha⟩ := hv.result hc
  exact ⟨hx,by unfold returnOne; omega,ha⟩

theorem Crossing.window_one (hw : Crossing w) (hi : i ≠ 0) (hc : c ≠ 0) :
    Van (D (returnOne w i c) - C c*(returnCore w + A w^84*B w^4)) (91*depth w) := by
  obtain ⟨hv,hd,he⟩ := hw.pivot hi
  have hk := hw.2.2
  have hp := hw.2.1.scales.1
  have ha := (depth_first w).1
  have hh := (second_first w).1
  have hF : Van (A (w++[i]) - B w) (2*depth w) := by
    rw [A,U_append_sign w (sq_eq_one_iff.mp (unit_sq hi)),sub_right_comm,sub_self]
    exact (Van.zero _).sub ((ha.pow 2).left _)
  have hH := hw.1.unit_cube (n := 4*depth w) hw.2.1 hi le_rfl (by omega) (by omega)
  have h₀ := (hv.window hc).cut (m := 91*depth w) (by omega)
  have h₁ := ((hH.raise (ha.pow 3) (by omega) 29).left (C c)).cut (m := 91*depth w) (by omega)
  have h₂ := ((hF.raise hh (by omega) 1).cube.cube.cube.left (C c)).cut (m := 91*depth w) (by omega)
  have h₃ := (((hH.raise (ha.pow 3) (by omega) 27).mul
    ((depth_first (w++[i])).1.pow 4)).left (C c)).cut (m := 91*depth w) (by omega)
  have h₄ := (((ha.pow 84).mul (hF.raise hh (by omega) 3)).left (C c)).cut
    (m := 91*depth w) (by omega)
  unfold returnCore returnOne
  apply ((((h₀.add h₁).sub h₂).add h₃).add h₄).rewrite_poly
  ring

theorem Crossing.two_source (hw : Crossing w) (hb : b ≠ 0) :
    TwoSource (repeatAt w b) ∧ depth (repeatAt w b) = 5*depth w ∧
    secondDepth (repeatAt w b) = 6*depth w ∧ secondSign (repeatAt w b) = -b := by
  have := hw.2.2
  have := depth_pos w
  obtain ⟨hv,hd,he,hs⟩ := hw.base.repeat_step hb (by omega) (by omega)
  exact ⟨⟨hv.1,hv.2.1,by omega⟩,by omega,he,hs⟩

theorem Crossing.return_two (hw : Crossing w) (hb : b ≠ 0) (hc : c ≠ 0) :
    OppCross (returnTwo w b c) ∧ depth (returnTwo w b c) = 18*depth w ∧
    lowSign (returnTwo w b c) = -b := by
  obtain ⟨hv,_,he,hs⟩ := hw.two_source hb
  have hn := neg_ne_zero.mpr hb
  obtain ⟨_,hd,_,ha,_⟩ := hv.step hn hc
  exact ⟨(entryTwo_iff hn hc).mpr ⟨hv,hs.symm⟩,by unfold returnTwo; omega,ha.trans hs⟩

theorem Crossing.source_window (hw : Crossing w) (hb : b ≠ 0) :
    Van (sourceDiff (repeatAt w b) (-b) - C (-b)*(A w^30-B w^18)) (32*depth w) := by
  have he := hw.2.2
  have hp := depth_pos w
  have hz := hw.base.repeat_z hb (by omega) (by omega)
  have ha := (depth_first w).1
  have hh := (second_first w).1
  have hu : Van (zeroA (repeatAt w b) - B w^3) (4*depth w+secondDepth w) := by
    convert (hz.cut (show 4*depth w+secondDepth w ≤ 6*depth w by omega)).add
      ((ha.pow 4).mul hh) using 1
    ring
  have h₁ := ((hw.base.repeat_B hb he.ge).raise ((ha.pow 6).left _) (by omega) 4).cut
    (m := 32*depth w) (by omega)
  have h₂ := ((hu.raise (hh.pow 3) (by omega) 1).cube.left (C (-b))).cut
    (m := 32*depth w) (by omega)
  unfold sourceDiff
  convert h₁.sub h₂ using 1
  rw [mul_pow (C (-b)),← map_pow,show ∀ t : 𝔽, t^(4+1) = t by decide]
  ring

theorem Crossing.window_two (hw : Crossing w) (hb : b ≠ 0) (hc : c ≠ 0) :
    Van (D (returnTwo w b c) - C (-b)*returnCore w)
      (if c = -b then 96*depth w else 92*depth w) := by
  obtain ⟨hv,hd,he,_⟩ := hw.two_source hb
  have h₀ : Van (sourceDiff (repeatAt w b) (-b)^3 - C (-b)*returnCore w) (96*depth w) := by
    apply ((hw.source_window hb).cube.cut (show 96*depth w ≤ 3*(32*depth w) by omega)).rewrite_poly
    rw [mul_pow (C (-b)),cube_const,sub_pow_char,returnCore]; ring
  have hn := neg_ne_zero.mpr hb
  unfold returnTwo
  split
  · next h =>
    subst c
    have h₁ := hv.next_term hn
    exact (h₁.1.cut (by omega)).trans h₀
  · exact ((hv.disc hn hc).cut (by omega)).trans (h₀.cut (by omega))

end WittCarryAtlas.Ternary
