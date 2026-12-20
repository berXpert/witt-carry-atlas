import WittCarryAtlas.Ternary.CarryStates

/-! # Zero transitions, including unrestricted rises, and the prefix induction -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {b a : 𝔽} {N k i j s t h n m : ℕ}

abbrev secondDepth (w : List 𝔽) := (B w).natTrailingDegree

theorem aligned.second_eq (ho : aligned (oddRows w) 0 h) (hh : h < 3*depth w) :
    secondDepth w = h := by
  obtain ⟨_,hf⟩ := ho.B_first hh
  exact ENat.coe_inj.mp ((e_eq_natTrailingDegree w).symm.trans hf.order)

theorem above.second_gt (ho : above (oddRows w) 0 (6*depth w)) :
    2*depth w < secondDepth w := by
  have hp := depth_pos w
  by_contra! he
  exact (coeff_natTrailingDegree_ne_zero.mpr (B_ne_zero w))
    (ho.B_zero (i := secondDepth w) (by omega) (by omega))

private theorem ordinary_zero {r u : ℕ}
    (ho : above (oddRows w) 0 (4*depth w)) (hw : windows w s r u) (hs : s ≤ 2)
    (hr : 12*depth w ≤ u) (hu : 24*depth w ≤ 4*r)
    (ho' : above (nextRow (evenRows w)) 0 (8*depth w)) :
    depth (w++[0]) = depth w ∧ stateC (w++[0]) := by
  have hp := depth_pos w
  have hd := zero_depth_eq (ho 0 le_rfl _ (by simp; omega))
  refine ⟨hd,?_⟩
  rw [stateC,hd]
  exact ⟨(even_update w 0).high ho.tail (zero_even_cost (by omega)),
    (odd_update w 0).high ho' (zero_odd_cost (by omega)),
    hw.shift hs le_rfl hr hu (by omega) (by omega)⟩

theorem stateC.zero (hc : stateC w) :
    depth (w++[0]) = depth w ∧ stateC (w++[0]) := by
  obtain ⟨he,ho,hw⟩ := hc
  apply ordinary_zero (ho.cut (by omega)) hw <;> first | omega | exact he.next.cut (by omega)

theorem stateR.zero (hr : stateR w) :
    if 2*secondDepth w < 3*depth w then stateE (w++[0]) (secondDepth w)
    else depth (w++[0]) = depth w ∧ stateC (w++[0]) := by
  have hp := depth_pos w
  rcases hr with ⟨y,hy,he,ho,hw⟩|⟨y,hl,hu,he,ho,hw⟩|⟨he,ho,hw⟩
  · have hl := he.depth_lt
    rw [ho.second_eq (by omega), if_pos hl]
    refine ⟨hy,(even_update w 0).left ho.tail (zero_even_cost (by omega)),
      (odd_update w 0).high (he.tail.next.cut (by omega)) (zero_odd_cost (by omega)),?_⟩
    apply hw.shift <;> omega
  · rw [ho.second_eq (by omega),if_neg (by omega)]
    apply ordinary_zero (ho.low (by omega)) hw <;>
      first | omega | exact he.tail.next.low (by omega)
  · have := ho.second_gt
    rw [if_neg (by omega)]
    apply ordinary_zero (ho.cut (by omega)) hw <;>
      first | omega | exact he.tail.next.low (by omega)

theorem stateE.zero (hs : stateE w h) :
    if depth w ≤ h then depth (w++[0]) = depth w ∧ stateC (w++[0])
    else stateO (w++[0]) h := by
  obtain ⟨hp,he,ho,hw⟩ := hs
  have hx := depth_pos w
  split
  · apply ordinary_zero (ho.cut (by omega)) hw <;>
      first | omega | exact he.next.low (by omega)
  · have hd : h < depth (w++[0]) := zero_depth_gt (ho 0 le_rfl _ (by simp; omega)) (by omega)
    refine ⟨hp,hd,(even_update w 0).high ho.tail (zero_even_cost (by omega)),
      (odd_update w 0).left he.next (zero_odd_cost (by omega)),?_,?_⟩
    · apply hw.shift <;> omega
    · intro hq
      have hh : depth w ≤ 2*h := by
        by_contra! hn
        have := zero_depth_gt (ho 0 le_rfl (2*h) (by simp; omega)) hn
        omega
      have heq := zero_depth_eq (ho 0 le_rfl _ (by simp; omega))
      exact hw.to_wideOdd (by omega)

theorem stateO.zero (hs : stateO w h) :
    if depth w ≤ 2*h then depth (w++[0]) = depth w ∧ stateC (w++[0])
    else stateE (w++[0]) (3*h) := by
  obtain ⟨hp,hx,he,ho,hw,_⟩ := hs
  split
  · apply ordinary_zero (ho.low (by omega)) hw <;>
      first | omega | exact he.next.cut (by omega)
  · refine ⟨by omega,(even_update w 0).left ho.tail (zero_even_cost (by omega)),
      (odd_update w 0).high (he.next.cut (by omega)) (zero_odd_cost (by omega)),?_⟩
    apply hw.shift <;> omega

theorem carryState.unit (hs : carryState w) (hb : b ≠ 0) : stateR (w++[b]) := by
  rcases hs with hr|hc|⟨_,he⟩|⟨_,ho⟩
  · exact hr.unit hb
  · exact hc.unit hb
  · exact he.unit hb
  · exact ho.unit hb

theorem carryState.zero (hs : carryState w) :
    stateC (w++[0]) ∨ (∃ h, stateE (w++[0]) h) ∨ ∃ h, stateO (w++[0]) h := by
  rcases hs with hr|hc|⟨h,he⟩|⟨h,ho⟩
  · have hh := hr.zero
    split at hh
    · exact .inr (.inl ⟨_,hh⟩)
    · exact .inl hh.2
  · exact .inl hc.zero.2
  · have hh := he.zero
    split at hh
    · exact .inl hh.2
    · exact .inr (.inr ⟨_,hh⟩)
  · have hh := ho.zero
    split at hh
    · exact .inl hh.2
    · exact .inr (.inl ⟨_,hh⟩)

theorem carry_cases (w : List 𝔽) : carryState w := by
  induction w using List.reverseRec with
  | nil => exact .inr (.inl stateC.initial)
  | append_singleton w b ih =>
    by_cases hb : b = 0
    · subst b; exact .inr ih.zero
    · exact .inl (ih.unit hb)

theorem after_unit (w : List 𝔽) (hb : b ≠ 0) : stateR (w++[b]) := (carry_cases w).unit hb

theorem after_zero (w : List 𝔽) :
    stateC (w++[0]) ∨ (∃ h, stateE (w++[0]) h) ∨ ∃ h, stateO (w++[0]) h :=
  (carry_cases w).zero

theorem carry_prefix (w : List 𝔽) (n : ℕ) : carryState (w.take n) := carry_cases _


/-- R in terms of the genuine orders. Only comparisons through 2d are
used to replace the order of the first odd row by the order of B. -/
theorem stateR.invariants (hr : stateR w) :
    let x := depth w
    let y := secondDepth w
    (if 3*x ≤ 2*y then aligned (evenRows w) 0 x else above (evenRows w) 0 (2*y)) ∧
    (if y ≤ 2*x then aligned (oddRows w) 0 y else above (oddRows w) 0 (6*x)) ∧
    windows w 2 (3*min (3*x) (2*y)) (12*min y (2*x)) := by
  dsimp only
  have hp := depth_pos w
  rcases hr with ⟨y,_,he,ho,hw⟩|⟨y,hl,hu,he,ho,hw⟩|⟨he,ho,hw⟩
  · have ht := he.depth_lt
    rw [ho.second_eq (by omega),if_neg (by omega),if_pos (by omega),
      min_eq_right (by omega),min_eq_left (by omega),show 3*(2*y) = 6*y by omega]
    exact ⟨he,ho,hw⟩
  · rw [ho.second_eq (by omega),if_pos hl,if_pos hu,min_eq_left hl,min_eq_left hu,
      show 3*(3*depth w) = 9*depth w by omega]
    exact ⟨he,ho,hw⟩
  · have ht := ho.second_gt
    rw [if_pos (by omega),if_neg (by omega),min_eq_left (by omega),min_eq_right ht.le,
      show 3*(3*depth w) = 9*depth w by omega,show 12*(2*depth w) = 24*depth w by omega]
    exact ⟨he,ho,hw⟩


/-- On entry to O the even comparison already starts at k = 1. This
retains the normalized 8h/3 cutoff there, without a special-order test. -/
theorem stateE.zero_windows (hs : stateE w h) (hx : h < depth w) :
    windows (w++[0]) 1 (24*h) (48*h) := by
  apply hs.2.2.2.shift <;> omega

end WittCarryAtlas.Ternary
