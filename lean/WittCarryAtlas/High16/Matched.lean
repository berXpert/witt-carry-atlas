import WittCarryAtlas.High16.WordNormal

/-! Matching below 5m forces the delayed order and a common cubic correction. -/
noncomputable section
namespace WittCarryAtlas.High16
open Polynomial Witt
open Ternary hiding P Van
open Transport (Van P win window_agreement)
local notation "𝔽" => ZMod 3
variable {w : List 𝔽} {r : P}

structure Covered (w : List 𝔽) : Prop where
  tie : Tie w (depth w)
  cutoff : 9*depth w ≤ 2*win w 0

theorem covered_clear (hw : clear w) (hu : unitEnd w) (ht : tied w) : Covered w :=
  ⟨tie_of_clear hw hu ht,(clear_cutoffs hw hu ht).1⟩

theorem covered_safe (hs : Safe w) (ht : tied w) : Covered w :=
  ⟨tie_of_safe hs ht,(safe_cutoffs hs ht).1⟩

def matched (w : List 𝔽) (r : P) := Van (5*depth w) (testPoly w r)

theorem represents.diff (hr : represents w r) :
    Van (6*depth w) (testPoly w r - testPoly w (discrepancy w)) := by
  rw [testPoly,testPoly,sub_sub_sub_cancel_left]
  exact hr

theorem Covered.ghost (h : Covered w) :
    Van ((9*depth w+1)/2) (discrepancy w) := by
  let n := (9*depth w+1)/2
  have hp := h.tie.pos
  have h0 := h.cutoff
  have hc := ghost_two_C_of_van w (N:=n-1) (n:=depth w) (m:=2*depth w)
    h.tie.first.ge h.tie.second.ge (by unfold n; omega) (by unfold n; omega)
  have hw := window_agreement w 0 (n-1) (by unfold n; omega)
  have he := hc.unique ((Through.expand_low (Through.start w _)).transfer hw)
  rw [Nat.sub_add_cancel (by unfold n; omega : 1 ≤ n)] at he
  exact he

theorem Covered.delay_bound (h : Covered w) (hr : represents w r) (hd : matched w r) :
    5*depth w ≤ 2*delay w := by
  have vr : Van ((9*depth w+1)/2) r := by
    have x := h.ghost.sub (Van.lower hr (by omega))
    rwa [sub_sub_cancel] at x
  have hv := (Van.lower hd (by omega : (9*depth w+1)/2 ≤ _)).add vr
  rw [testPoly,sub_add_cancel] at hv
  have he : HasOrder (delayedChild w) (delay w) := d_eq_natTrailingDegree _
  have hx := ENat.coe_le_coe.mp (hv.trans (h.tie.first.sq.mul he).le)
  omega

private theorem combine_fast {s d d' e r f q : P} {n : ℕ}
    (hf : Van n (f-(s^2*(d-s^5)+q+s*e*r))) (hz : Van n (s*e*r))
    (hd : Van n (s^2*(d'-d))) :
    Van n (f-(s^2*(d'-s^5)+q)) := by
  convert (hf.add hz).sub hd using 1
  ring

private theorem combine_companion {s d f g q : P} {n : ℕ}
    (hf : Van n (f-(s^2*(d-s^5)+q))) (hg : Van n (g-f-s^7)) :
    Van n (g-(s^2*d+q)) := by
  convert hf.add hg using 1
  ring

theorem Covered.matched_pair (h : Covered w) (hr : represents w r) (hd : matched w r) :
    let s := A w
    let d := testPoly w r
    Van (8*depth w) (fastResponse w - (s^2*(d-s^5) + cubicTerms w)) ∧
    Van (8*depth w) (companionResponse w - (s^2*d + cubicTerms w)) := by
  have hk := h.delay_bound hr hd
  have ve : Van (delay w) (delayedChild w) := (d_eq_natTrailingDegree _).ge
  have vs : Van (depth w) (A w) := h.tie.first.ge
  obtain ⟨hf,hg⟩ := h.tie.word_normal
  have hf' := combine_fast hf (((vs.mul ve).mul h.ghost).lower (by omega))
    (((vs.pow 2).mul hr.diff).lower (by omega))
  have v : Van (5*depth w) (testPoly w (discrepancy w)) := by
    have hv := Transport.Van.sub hd (hr.diff.lower (by omega))
    rwa [sub_sub_cancel] at hv
  have hv := hg.add ((((vs.pow 3).mul v).scale (C (trigger w))).lower (by omega))
  rw [← sub_sub,sub_add_cancel] at hv
  exact ⟨hf',combine_companion hf' hv⟩

theorem Covered.cubic_bound (h : Covered w) (hr : represents w r) (hd : matched w r) :
    Van ((15*depth w+1)/2) (cubicTerms w) := by
  have hk := h.delay_bound hr hd
  have ve : Van (delay w) (delayedChild w) := (d_eq_natTrailingDegree _).ge
  have vs : Van (depth w) (A w) := h.tie.first.ge
  exact ((ve.pow 3).lower (by omega)).add
    ((((vs.pow 5).mul ve).scale _).lower (by omega))

end WittCarryAtlas.High16
