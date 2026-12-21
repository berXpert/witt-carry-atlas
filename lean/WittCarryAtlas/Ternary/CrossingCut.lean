import WittCarryAtlas.Ternary.FourBranches

/-! # The signed first cut, uniqueness, reset and continuation -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v i : 𝔽} {s n h : ℕ}
variable {j m k : ℕ}

private theorem rise_cube (w : List 𝔽) :
    First (risePoly w^3) (3*riseOrder w) (riseSign w) := by
  simpa only [show ∀ x : 𝔽, x^3 = x by decide] using (second_first (twoZeros w)).pow 3

theorem Crossing.below (hw : Crossing w) (hi : i ≠ 0) (hc : c ≠ 0)
    (hl : 9*riseOrder w < 46*depth w) :
    riseOrder (unitPair w i c) = 3*riseOrder w ∧ riseSign (unitPair w i c) = riseSign w := by
  have := hw.2.2
  exact ((rise_cube w).congr (hw.correction hi hc).1 (by omega)).second_sign

theorem Crossing.reset (hw : Crossing w) (hi : i ≠ 0) (hc : c ≠ 0)
    (hh : 46*depth w < 9*riseOrder w) :
    9*riseOrder (unitPair w i c) = 46*depth (unitPair w i c) ∧
    riseSign (unitPair w i c) = -c := by
  have := hw.2.2
  have hd := (hw.pair hi hc).2.1
  have hv : Van (risePoly (unitPair w i c) -
      (risePoly (unitPair w i c) - risePoly w^3)) (3*riseOrder w) := by
    rw [sub_sub_cancel]; exact (rise_cube w).1
  obtain ⟨he,hs⟩ := ((hw.correction hi hc).congr hv (by omega)).second_sign
  exact ⟨by unfold riseOrder; omega,hs⟩

theorem Crossing.boundary (hw : Crossing w) (hi : i ≠ 0) (hc : c ≠ 0)
    (ht : 9*riseOrder w = 46*depth w) :
    (c ≠ riseSign w → 9*riseOrder (unitPair w i c) = 46*depth (unitPair w i c) ∧
      riseSign (unitPair w i c) = riseSign w-c) ∧
    (c = riseSign w → 46*depth (unitPair w i c) < 9*riseOrder (unitPair w i c)) := by
  have := hw.2.2
  have hd := (hw.pair hi hc).2.1
  have hf := hw.correction hi hc
  rw [show 12*depth w + 2*secondDepth w = 3*riseOrder w by omega] at hf
  have hv : Van (risePoly (unitPair w i c)) (3*riseOrder w) := by
    simpa using hf.1.add (rise_cube w).1
  have he := hf.2.1
  rw [coeff_sub,(rise_cube w).2.1,sub_eq_iff_eq_add,add_comm,← sub_eq_add_neg] at he
  constructor
  · intro hn
    have h : First (risePoly (unitPair w i c)) (3*riseOrder w) (riseSign w-c) :=
      ⟨hv,he,sub_ne_zero.mpr (Ne.symm hn)⟩
    have ho : riseOrder (unitPair w i c) = 3*riseOrder w := h.second_sign.1
    exact ⟨by omega,h.second_sign.2⟩
  · intro hy
    rw [← hy,sub_self] at he
    have hl : 3*riseOrder w ≤ riseOrder (unitPair w i c) :=
      ENat.coe_le_coe.mp (le_trans hv (e_eq_natTrailingDegree _).le)
    have hn : 3*riseOrder w ≠ riseOrder (unitPair w i c) := by
      intro hh
      rw [hh] at he
      exact (second_first (twoZeros (unitPair w i c))).2.2 he
    omega

def longRise (w : List 𝔽) := 47*depth w < 9*riseOrder w

theorem Crossing.long_source (hw : Crossing w) (hi : i ≠ 0) (hc : c ≠ 0)
    (hl : longRise (unitPair w i c)) : 9*riseOrder w = 46*depth w ∧ c = riseSign w := by
  unfold longRise at hl
  have hd := (hw.pair hi hc).2.1
  rcases lt_trichotomy (9*riseOrder w) (46*depth w) with ht|ht|ht
  · have := (hw.below hi hc ht).1; omega
  · exact ⟨ht,by by_contra hn; have := ((hw.boundary hi hc ht).1 hn).1; omega⟩
  · have := (hw.reset hi hc ht).1; omega

theorem Crossing.long_unique (hw : Crossing w) (hi : i ≠ 0) (hc : c ≠ 0)
    (ha : a ≠ 0) (hb : b ≠ 0) (hl : longRise (unitPair w i c))
    (hr : longRise (unitPair w a b)) : i = a ∧ c = b := by
  have hcb := (hw.long_source hi hc hl).2.trans (hw.long_source ha hb hr).2.symm
  subst b
  have he := hw.2.2
  have key : ∀ t : 𝔽, t ≠ 0 → longRise (unitPair w t c) →
      (sharedRise w c).coeff (14*depth w + secondDepth w) = t*c*secondSign w := by
    intro t ht h
    unfold longRise riseOrder at h
    have hd := (hw.pair ht hc).2.1
    have hx := (hw.endpoint ht hc).2.1
    rw [coeff_sub,le_order_iff.mp (second_first (twoZeros (unitPair w t c))).1 _
      (by omega),zero_sub,neg_inj] at hx
    exact hx
  exact ⟨mul_right_cancel₀ (mul_ne_zero hc (second_first w).2.2)
    (by rw [← mul_assoc,← mul_assoc]; exact (key i hi hl).symm.trans (key a ha hr)),rfl⟩

def signedTail (w : List 𝔽) := ∀ g : ℕ,
    depth (gap w (2+g)) = depth w ∧ lowSign (gap w (2+g)) = lowSign w ∧
    secondDepth (gap w (2+g)) = riseOrder w + 2*g*depth w ∧
    secondSign (gap w (2+g)) = (-1)^g * riseSign w

theorem Crossing.tail (hw : Crossing w) (hl : ¬longRise w) : signedTail w := by
  unfold longRise riseOrder at hl
  have := depth_pos w
  exact hw.2.1.regular.after_two hw.trap.2.1.le (by omega)

end WittCarryAtlas.Ternary
