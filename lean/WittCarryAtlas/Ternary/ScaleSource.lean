import WittCarryAtlas.Ternary.ScaleSingle
import WittCarryAtlas.Ternary.SixDivides

/-! # Reducing the strict band to three sources without a finite graph -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v : 𝔽} {s n h : ℕ}

variable {m : ℕ}

/-- The strict band forces cancellation directly from the unit scale:
if the parent is deeper than 2m then its second depth would be 3m. -/
theorem Safe.band_cancel (hs : Safe (w++[b])) (hw : unitEnd w) (hb : b ≠ 0)
    (he : secondDepth (w++[b]) = 6*m) (hl : 4*m < depth (w++[b])) :
    depth w = 2*m ∧ tied w ∧ b = trigger w := by
  have hp := (hs.low_Q (by omega)).symm.trans (hs.prefix.scale_unit hb).2
  have hx := hw.scales.1
  have hy : depth w ≤ 2*m := by
    by_contra! h
    have := depth_off_tie (w := w) hb (by unfold tied; omega)
    omega
  have hc : cancelsAt w b := ⟨hb,by omega⟩
  exact ⟨by omega,cancelsAt_iff.mp hc⟩

/-- Drop two positions. The first unit opened a tie, and the last
unit cancelled it. No upper bound on the final depth is needed. -/
theorem Safe.band_parent (hs : Safe w) (he : secondDepth w = 6*m)
    (hl : 4*m < depth w) (hn : ¬3 ∣ m) :
    ∃ z a b, w = z++[a]++[b] ∧ Safe z ∧ ¬unitEnd z ∧ depth z = m ∧ P z = 4*m ∧
      a ≠ 0 ∧ b ≠ 0 ∧ b = trigger (z++[a]) := by
  obtain ⟨z,a,b,rfl,hz,hb,hq⟩ := hs.low_source (by omega)
  have ha : a ≠ 0 := by
    rintro rfl
    obtain ⟨_,hh,hv⟩ := hs.low_zero_unit hb (by omega)
    have := hz.six hh
    omega
  obtain ⟨hd,ht,hc⟩ := hs.band_cancel ⟨z,a,ha,rfl⟩ hb he hl
  have hp : P z = 4*m := by
    have := (hz.scale_unit ha).2.symm.trans (unit_scales z ha).2
    unfold tied at ht
    omega
  have hu : ¬unitEnd z := by
    intro h
    obtain ⟨hx,hy⟩ := h.scales
    have := hz.six (by omega)
    omega
  have := (depth_high (hz.high hu) ha).1
  exact ⟨z,a,b,rfl,hz,hu,by omega,hp,ha,hb,hc⟩

/-- First orders in the three constructions, before any reduction of the ratio. -/
def scaleSource (m n : ℕ) : Prop :=
  (∃ r, Safe r ∧ depth r = m ∧ 4*m < 3*secondDepth r ∧ secondDepth r < 2*m ∧
    n = 3*secondDepth r) ∨
  (∃ v, Safe v ∧ depth v = m ∧ m < secondDepth v ∧ n = 5*m) ∨
  (∃ v, Safe (v++[0]) ∧ depth (v++[0]) = m ∧ depth v < m ∧ n = 2*m+3*depth v)

private theorem small_source (hm : m = 1) (hl : 4*m < n) (hu : n < 6*m) :
    scaleSource m n := by
  have := stateC.initial.high
  have := initial_depth
  exact .inr (.inl ⟨[],safe_nil,by omega,by omega,by omega⟩)

private theorem repeat_forced (hh : 2*depth w < secondDepth w) (ha : a ≠ 0)
    (hc : b = trigger (w++[a])) (hr : 4*depth w < depth (w++[a,a])) : b = a := by
  have := (depth_high hh ha).1
  rw [show w++[a,a] = w++[a]++[a] by simp] at hr
  exact hc.trans (cancelsAt_iff.mp (show cancelsAt (w++[a]) a from ⟨ha,by omega⟩)).2.symm

private theorem from_single (hs : Safe (w++[0])) (hw : unitEnd w)
    (hm : depth (w++[0]) = m) (hh : 4*m < 3*secondDepth w) (ha : a ≠ 0)
    (hc : b = trigger (w++[0]++[a])) (hu : depth (w++[0]++[a]++[b]) < 6*m) :
    scaleSource m (depth (w++[0]++[a]++[b])) := by
  have hd := single_depth hm hh
  obtain ⟨_,_,hx,hy⟩ := hs.prefix.single_repeat hw hm hh ha
  have hp := depth_pos w
  have hr : 4*m < depth (w++[0]++[a,a]) := by
    rcases lt_or_ge (secondDepth w) (2*m) with h|h
    · rw [(hx h).1]; omega
    · have := hy h; omega
  have hb := repeat_forced hs.high_zero ha hc (by omega)
  rw [hb,List.append_assoc _ [a] [a]] at hu ⊢
  have hl := lt_of_not_ge (mt hy hu.not_ge)
  exact .inl ⟨w,hs.prefix,hd,hh,hl,(hx hl).1⟩

private theorem from_double (hs : Safe (w++[0])) (hm : depth (twoZeros w) = m)
    (hn : ¬3 ∣ m) (ha : a ≠ 0) (hc : b = trigger (twoZeros w++[a]))
    (hu : depth (twoZeros w++[a]++[b]) < 6*m) :
    scaleSource m (depth (twoZeros w++[a]++[b])) := by
  have h := hs.double_depth.symm.trans hm
  have hp := depth_pos (w++[0])
  have hl := hs.zero_limit
  obtain ⟨_,_,hx,hy⟩ := hs.double_repeat h rfl ha
  have hr : 4*m < depth (twoZeros w++[a,a]) := by
    rcases lt_or_ge (3*depth w) (4*m) with ht|ht
    · rw [(hx ht).1]; omega
    · have := hy ht; omega
  have he : 2*depth (twoZeros w) < secondDepth (twoZeros w) := hs.zero_again.high_zero
  have hb := repeat_forced he ha hc (by omega)
  rw [hb,List.append_assoc _ [a] [a]] at hu ⊢
  have hd := (hx (lt_of_not_ge (mt hy hu.not_ge))).1
  have hx := zero_min w
  have hf : m < secondDepth w ∨ depth w < m := by
    by_contra! ht
    have hy : secondDepth w = m := by
      by_cases he : depth w = secondDepth w
      · omega
      have := zero_unequal he
      omega
    have := hs.prefix.six (by omega)
    omega
  rcases hf with ht|ht
  · have hd' : depth w = m := by
      have := zero_unequal (w := w) (by omega)
      omega
    exact .inr (.inl ⟨w,hs.prefix,hd',ht,hd.trans (by omega)⟩)
  · exact .inr (.inr ⟨w,hs,h,ht,hd⟩)


theorem Safe.scale_source (hs : Safe w) (he : secondDepth w = 6*m)
    (hl : 4*m < depth w) (hu : depth w < 6*m) (hn : ¬3 ∣ m) :
    scaleSource m (depth w) := by
  obtain ⟨z,a,b,rfl,hz,he',hd,hp,ha,_,hc⟩ := hs.band_parent he hl hn
  rcases z.eq_nil_or_concat with rfl|⟨r,c,hr⟩
  · exact small_source (hd.symm.trans initial_depth) hl hu
  rw [List.concat_eq_append] at hr
  subst z
  have : c = 0 := by
    by_contra hn
    exact he' ⟨r,c,hn,rfl⟩
  subst c
  have hh : 4*m < 3*secondDepth r := by
    rw [(zero_scales r).1] at hp
    omega
  by_cases hw : unitEnd r
  · exact from_single hz hw hd hh ha hc hu
  rcases r.eq_nil_or_concat with rfl|⟨v,c,hv⟩
  · have hx := zeroClass.start.advance.2.1
    exact small_source (hd.symm.trans (hx.trans initial_depth)) hl hu
  rw [List.concat_eq_append] at hv
  subst r
  have : c = 0 := by
    by_contra hn
    exact hw ⟨v,c,hn,rfl⟩
  subst c
  exact from_double hz.prefix hd hn ha hc hu

theorem Safe.rise_six (hs : Safe (w++[0])) (hr : depth w < depth (w++[0])) :
    6 ∣ depth w := by
  have hd : depth w = secondDepth w := by
    by_contra hn
    have := zero_unequal hn
    omega
  have := depth_pos w
  exact hd.symm ▸ hs.prefix.six (by omega)

/-- On the rise branch the residue holds modulo eighteen. -/
theorem scaleSource.residues (hx : scaleSource m n) :
    18 ∣ n ∨ n = 5*m ∨ (n < 5*m ∧ n % 18 = (2*m) % 18) := by
  rcases hx with ⟨r,hr,hd,_,hu,rfl⟩|⟨_,_,_,_,he⟩|⟨v,hv,hm,hl,rfl⟩
  · have := hr.six (by omega)
    left; omega
  · exact .inr (.inl he)
  · have := hv.rise_six (by omega)
    right; right; omega

theorem Safe.band_residue (hs : Safe w) (he : secondDepth w = 6*m)
    (hl : 4*m < depth w) (hu : depth w < 6*m) (hn : ¬3 ∣ m) :
    18 ∣ depth w ∨ depth w % 3 = (2*m) % 3 := by
  rcases (hs.scale_source he hl hu hn).residues with h|h|⟨_,h⟩
  · exact .inl h
  · right; omega
  · right; omega

end WittCarryAtlas.Ternary
