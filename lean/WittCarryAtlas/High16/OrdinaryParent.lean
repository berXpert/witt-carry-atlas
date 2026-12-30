import WittCarryAtlas.High16.Ordinary

/-! Recover the two preceding depths from an above-tie ordinary prefix. -/
noncomputable section
namespace WittCarryAtlas.High16.Ordinary
open Polynomial Witt
open Ternary hiding Van P
open Transport (Van P)
local notation "𝔽" => ZMod 3
variable {z v f : List 𝔽} {a b i q : 𝔽}

theorem peel (h : Ordinary z a b) :
    ∃ v i q, z = v++[i]++[q] ∧ i ≠ 0 ∧ q ≠ 0 := by
  obtain ⟨f,q,hq,he⟩ := h.unit
  have hu : unitEnd f := by
    by_contra hn
    exact h.long ⟨_,_,he,hq,hn⟩
  obtain ⟨v,i,hi,rfl⟩ := hu
  exact ⟨_,_,_,he,hi,hq⟩

theorem upstream (hu : unitEnd f) (hq : q ≠ 0) (he : 2*depth (f++[q]) ≤ secondDepth (f++[q])) :
    secondDepth f = depth (f++[q]) ∧ 2*depth (f++[q]) ≤ 3*depth f := by
  have := depth_pos f
  have h : 2*secondDepth f ≤ 3*depth f := by
    by_contra! hn
    have := (hu.regular.reset hq hn.le).1
    have := unit_depth_ge (w:=f) hq
    omega
  have := depth_below (w:=f) hq (by omega)
  omega

theorem preceding (hu : unitEnd v) (hi : i ≠ 0) (hq : q ≠ 0)
    (he : 2*depth (v++[i]++[q]) ≤ secondDepth (v++[i]++[q])) :
    depth (v++[i]++[q]) = 3*depth v ∧ 2*depth v ≤ secondDepth v := by
  obtain ⟨hf,hg⟩ := upstream ⟨v,i,hi,rfl⟩ hq he
  have := depth_pos (v++[i])
  rcases lt_or_ge (2*secondDepth v) (3*depth v) with hl|hl
  · have := (hu.regular.below_three_halves hi hl).2
    omega
  have := (hu.regular.reset hi hl).1
  by_cases h : secondDepth v < 2*depth v
  · have := depth_below hi h
    omega
  omega

theorem before_three (hs : Safe f) (hu : unitEnd f) (hq : q ≠ 0)
    (he : 2*depth (f++[q]) ≤ secondDepth (f++[q]))
    (hl : secondDepth (f++[q]) < 3*depth (f++[q])) :
    secondDepth (f++[q]) = 3*depth f ∧ secondSign (f++[q]) = lowSign f := by
  obtain ⟨hf,hg⟩ := upstream hu hq he
  have := hu.scales.1
  have := depth_pos f
  have hv : Van (min (4*depth f) (3*depth (f++[q]))) (B (f++[q])-A f^3) :=
    hs.unit_cube hu hq (by omega) (by omega) (by omega)
  have hd : depth f < depth (f++[q]) := by
    by_contra! h
    have ht := hv.add ((Transport.Van.pow (depth_first f).1 3).lower (by omega))
    rw [sub_add_cancel] at ht
    have := ENat.coe_le_coe.mp (ht.trans (e_eq_natTrailingDegree _).le)
    change min (4*depth f) (3*depth (f++[q])) ≤ secondDepth (f++[q]) at this
    omega
  have ht := ((depth_first f).pow 3).congr hv (by omega)
  rw [show ∀ x : 𝔽, x^3 = x by decide] at ht
  exact ht.second_sign

theorem precursor (hs : Safe v) (hu : unitEnd v) (hi : i ≠ 0) (hq : q ≠ 0)
    (he : 2*depth (v++[i]++[q]) < secondDepth (v++[i]++[q]))
    (hl : secondDepth (v++[i]++[q]) < 3*depth (v++[i]++[q])) :
    tied v ∧ i = trigger v ∧ depth (v++[i]++[q]) = 3*depth v ∧
    secondDepth (v++[i]++[q]) = 3*delay v := by
  have hd := (preceding hu hi hq he.le).1
  have hf := (before_three (hs.unit hi) ⟨v,i,hi,rfl⟩ hq he.le hl).1
  obtain ⟨ht,hh⟩ := cancelsAt_iff.mp (show cancelsAt v i from ⟨hi,by omega⟩)
  exact ⟨ht,hh,hd,by rw [delay,← hh]; exact hf⟩

theorem cube_before (hs : Safe f) (hu : unitEnd f) (hq : q ≠ 0)
    (he : 9*depth (f++[q]) ≤ 4*secondDepth (f++[q]))
    (hl : secondDepth (f++[q]) < 3*depth (f++[q])) :
    Van (3*depth (f++[q])) (B (f++[q])-A f^3) := by
  obtain ⟨hf,hg⟩ := upstream hu hq (by omega)
  have := (before_three hs hu hq (by omega) hl).1
  have := hu.scales.1
  exact hs.unit_cube hu hq (by omega) (by omega) (by omega)

end WittCarryAtlas.High16.Ordinary
