import WittCarryAtlas.Ternary.FourBranches
import WittCarryAtlas.Ternary.ScaleSingle
import WittCarryAtlas.Ternary.SixDivides

/-! # The source before the last zero of a short crossing -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v i : 𝔽} {s n h : ℕ}
variable {j m k : ℕ}
variable {x y z t : 𝒫} {l : List 𝔽}

def OppCross (w : List 𝔽) := Crossing w ∧ secondSign w = -lowSign w

def EntryBase (w : List 𝔽) := Safe w ∧ unitEnd w ∧ depth w < secondDepth w

abbrev entryOne (w : List 𝔽) (b : 𝔽) := w++[0]++[b]
abbrev entryTwo (w : List 𝔽) (b c : 𝔽) := entryOne w b ++ [c]

theorem EntryBase.zero (hw : EntryBase w) :
    Safe (w++[0]) ∧ depth (w++[0]) = depth w ∧
    lowSign (w++[0]) = lowSign w ∧ 3*depth w ≤ secondDepth (w++[0]) := by
  have hd := hw.2.2
  have h : Van (A (w++[0])-A w) (secondDepth w) := by
    rw [A,U_append_zero,add_sub_cancel_left]; exact (second_first w).1
  have hb := hw.1.second_zero_min hw.2.1
  exact ⟨hw.1.zero_of_ne hd.ne,((depth_first w).congr h hd).depth_sign.1,
    ((depth_first w).congr h hd).depth_sign.2,by omega⟩

theorem EntryBase.shift (hw : EntryBase w) (hn : 2*n ≤ 9*secondDepth w+1)
    (hm : n ≤ 9*depth w) : Van (auxC (w++[0]) - B w^3) n := by
  obtain ⟨_,hd,_,he⟩ := hw.zero
  have hp := depth_pos w
  have hq := hw.2.1.scales.2
  have := hw.2.2
  exact (hw.1.shift_aux (n := n-1) (by omega) (by omega) (by omega) (by omega)).cut (by omega)

theorem unit_terms (hb : b ≠ 0) (hn : n ≤ 7*depth w)
    (he : n ≤ 4*depth w + secondDepth w) (hx : n ≤ 2*depth w + 2*secondDepth w) :
    Van (B (w++[b]) - (auxC w + C b*A w^4 + A w^5)) n := by
  have ha := (depth_first w).1
  have hh := (second_first w).1
  have h₁ := (ha.pow 7).cut hn
  have h₂ := ((ha.pow 8).left (C b)).cut (m := n) (by omega)
  have h₃ := (((ha.pow 2).left (C b)).mul (hh.pow 2)).cut hx
  have h₄ := ((ha.pow 4).mul hh).cut he
  rw [B_append_sign w (sq_eq_one_iff.mp (unit_sq hb))]
  convert ((((Van.zero n).sub h₁).sub h₂).add h₃).sub h₄ using 1
  ring

theorem EntryBase.open_window (hw : EntryBase w) (hb : b ≠ 0)
    (hn : 2*n ≤ 9*secondDepth w+1) (hm : n ≤ 7*depth w) :
    Van (B (entryOne w b) - (B w^3 + C b*A (w++[0])^4 + A (w++[0])^5)) n := by
  obtain ⟨_,hd,_,he⟩ := hw.zero
  have hu := unit_terms (w := w++[0]) (n := n) hb (by omega) (by omega) (by omega)
  unfold entryOne
  convert hu.add (hw.shift hn (by omega)) using 1
  ring

theorem EntryBase.open_step (hw : EntryBase w) (hb : b ≠ 0)
    (hl : 3*secondDepth w < 4*depth w) :
    Safe (entryOne w b) ∧ trapped (entryOne w b) ∧
    depth (entryOne w b) = 2*depth w ∧ secondDepth (entryOne w b) = 3*secondDepth w ∧
    lowSign (entryOne w b) = -b ∧ secondSign (entryOne w b) = secondSign w := by
  obtain ⟨hs,hd,_,_⟩ := hw.zero
  have he := hw.2.2
  obtain ⟨ha,hsig⟩ := depth_high hs.high_zero hb
  rw [hd] at ha
  have hz := (depth_first (w++[0])).1
  have hv : Van (B (entryOne w b) - B w^3) (4*depth w) := by
    have h := hw.open_window (n := 4*depth w) hb (by omega) (by omega)
    convert (h.add (((hz.pow 4).left (C b)).cut (by omega))).add
      ((hz.pow 5).cut (by omega)) using 1
    ring
  have hf := ((second_first w).pow 3).congr hv hl
  rw [show ∀ x : 𝔽, x^3 = x by decide] at hf
  obtain ⟨ho,hb'⟩ := hf.second_sign
  refine ⟨hs.unit hb,⟨⟨_,_,hb,rfl⟩,?_⟩,ha,ho,hsig,hb'⟩
  unfold inBand entryOne at *
  constructor <;> omega

theorem entry_source (hs : Safe (entryOne w b)) (hb : b ≠ 0) (ht : trapped (entryOne w b)) :
    EntryBase w ∧ depth (entryOne w b) = 2*depth w ∧
    secondDepth (entryOne w b) = 3*secondDepth w ∧ 3*secondDepth w < 4*depth w := by
  obtain ⟨hu,_,he⟩ := hs.low_zero_unit hb ht.2.2
  have hz : Safe (w++[0]) := hs.prefix
  have hd := (depth_high hz.high_zero hb).1
  obtain ⟨h₁,h₂⟩ := ht.2
  unfold entryOne at h₁ h₂ ⊢
  have hh : depth w ≠ secondDepth w := by have := zero_min w; omega
  have := zero_unequal hh
  exact ⟨⟨hz.prefix,hu,by omega⟩,by omega,he,by omega⟩


def OneSource (w : List 𝔽) := Safe w ∧ unitEnd w ∧ 9*secondDepth w = 10*depth w
def TwoSource (w : List 𝔽) := Safe w ∧ unitEnd w ∧ 5*secondDepth w = 6*depth w

theorem OneSource.base (hw : OneSource w) : EntryBase w :=
  ⟨hw.1,hw.2.1,by have := depth_pos w; have := hw.2.2; omega⟩

theorem TwoSource.base (hw : TwoSource w) : EntryBase w :=
  ⟨hw.1,hw.2.1,by have := depth_pos w; have := hw.2.2; omega⟩

theorem OneSource.step (hw : OneSource w) (hb : b ≠ 0) :
    Crossing (entryOne w b) ∧ depth (entryOne w b) = 2*depth w ∧
    secondDepth (entryOne w b) = 3*secondDepth w ∧ lowSign (entryOne w b) = -b ∧
    secondSign (entryOne w b) = secondSign w := by
  have := depth_pos w
  have := hw.2.2
  obtain ⟨hs,ht,hd,he,h⟩ := hw.base.open_step hb (by omega)
  exact ⟨⟨hs,ht.1,by omega⟩,hd,he,h⟩

theorem TwoSource.step (hw : TwoSource w) (hb : b ≠ 0) (hc : c ≠ 0) :
    Crossing (entryTwo w b c) ∧ depth (entryTwo w b c) = 3*secondDepth w ∧
    secondDepth (entryTwo w b c) = 6*depth w ∧ lowSign (entryTwo w b c) = secondSign w ∧
    secondSign (entryTwo w b c) = -b := by
  have := depth_pos w
  have := hw.2.2
  obtain ⟨hs,ht,hd,he,ha,hh⟩ := hw.base.open_step hb (by omega)
  obtain ⟨ht',hd',he',ha',hh'⟩ := ht.1.regular.band_step ht.2 hc
  unfold entryTwo
  exact ⟨⟨hs.unit hc,ht'.1,by omega⟩,hd'.trans he,by omega,ha'.trans hh,hh'.trans ha⟩

theorem entryOne_iff (hb : b ≠ 0) :
    OppCross (entryOne w b) ↔ OneSource w ∧ b = secondSign w := by
  constructor
  · rintro ⟨hw,hs⟩
    obtain ⟨hh,hd,he,_⟩ := entry_source hw.1 hb hw.trap
    have ho : OneSource w := ⟨hh.1,hh.2.1,by have := hw.2.2; omega⟩
    obtain ⟨_,_,_,ha,hb'⟩ := ho.step hb
    rw [ha,hb',neg_neg] at hs
    exact ⟨ho,hs.symm⟩
  · rintro ⟨ho,rfl⟩
    obtain ⟨hw,_,_,ha,hb'⟩ := ho.step hb
    exact ⟨hw,by rw [ha,hb',neg_neg]⟩

theorem entryTwo_iff (hb : b ≠ 0) (hc : c ≠ 0) :
    OppCross (entryTwo w b c) ↔ TwoSource w ∧ b = secondSign w := by
  constructor
  · rintro ⟨hw,hs⟩
    have hu : unitEnd (entryOne w b) := ⟨_,_,hb,rfl⟩
    have ht := below_from_R hu.regular hc hw.trap.2
    obtain ⟨hh,hd,he,_⟩ := entry_source hw.1.prefix hb ⟨hu,ht⟩
    obtain ⟨_,hd',he',_⟩ := hu.regular.band_step ht hc
    have ho : TwoSource w := by
      have hx := hw.2.2
      unfold entryTwo at hx
      exact ⟨hh.1,hh.2.1,by omega⟩
    obtain ⟨_,_,_,ha,hb'⟩ := ho.step hb hc
    rw [ha,hb',neg_inj] at hs
    exact ⟨ho,hs⟩
  · rintro ⟨ho,rfl⟩
    obtain ⟨hw,_,_,ha,hb'⟩ := ho.step hb hc
    exact ⟨hw,by rw [ha,hb']⟩

private theorem last_zero (hn : ¬unitEnd w) (hb : b ≠ 0) (ht : trapped (w++[b])) :
    ∃ p, w = p++[0] := by
  induction w using List.reverseRec with
  | nil =>
    have he := (stateC.initial.opening hb).2.1
    exact (ht.2.2.ne he).elim
  | append_singleton p a _ =>
    by_cases h : a = 0
    · exact ⟨p,by rw [h]⟩
    exact (hn ⟨_,_,h,rfl⟩).elim

theorem final_one_iff (hn : ¬unitEnd w) (hb : b ≠ 0) :
    OppCross (w++[b]) ↔ ∃ p, w = p++[0] ∧ OneSource p ∧ b = secondSign p := by
  constructor
  · intro h
    obtain ⟨p,rfl⟩ := last_zero hn hb h.1.trap
    exact ⟨p,rfl,(entryOne_iff hb).mp h⟩
  · rintro ⟨p,rfl,h⟩; exact (entryOne_iff hb).mpr h

theorem final_two_iff (hn : ¬unitEnd w) (hb : b ≠ 0) (hc : c ≠ 0) :
    OppCross (unitPair w b c) ↔ ∃ p, w = p++[0] ∧ TwoSource p ∧ b = secondSign p := by
  constructor
  · intro h
    have hu : unitEnd (w++[b]) := ⟨_,_,hb,rfl⟩
    obtain ⟨p,rfl⟩ := last_zero hn hb ⟨hu,below_from_R hu.regular hc h.1.trap.2⟩
    exact ⟨p,rfl,(entryTwo_iff hb hc).mp h⟩
  · rintro ⟨p,rfl,h⟩; exact (entryTwo_iff hb hc).mpr h

theorem strip_pair (hu : unitEnd w) (hi : i ≠ 0) (hc : c ≠ 0) :
    OppCross (unitPair w i c) ↔ OppCross w := by
  constructor
  · rintro ⟨hw,hs⟩
    have hv : unitEnd (w++[i]) := ⟨_,_,hi,rfl⟩
    have ht := below_from_R hv.regular hc hw.trap.2
    obtain ⟨_,hd,he,ha,hb⟩ := hu.regular.band_step (below_from_R hu.regular hi ht) hi
    obtain ⟨_,hd',he',ha',hb'⟩ := hv.regular.band_step ht hc
    have hh := hw.2.2
    unfold unitPair at hs hh
    exact ⟨⟨hw.1.prefix.prefix,hu,by omega⟩,by rwa [ha',hb',ha,hb] at hs⟩
  · rintro ⟨hw,hs⟩
    obtain ⟨hz,_,_,ha,hb⟩ := hw.pair hi hc
    exact ⟨hz,by rw [ha,hb,hs]⟩

end WittCarryAtlas.Ternary
