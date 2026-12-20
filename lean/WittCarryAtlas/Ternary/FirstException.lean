import WittCarryAtlas.Ternary.SixDivides

/-! # Entrance to a first exceptional zero and persistent absolute bounds -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v : 𝔽} {s n h : ℕ}

def firstExceptional (w : List 𝔽) := Safe w ∧ exceptionalStep w

theorem firstExceptional.fails (hf : firstExceptional w) : ¬Safe (w++[0]) :=
  fun hs => (safe_zero.mp hs).2 hf.2

theorem safe_or_first (w : List 𝔽) :
    Safe w ∨ ∃ p l, firstExceptional p ∧ w = p++[0]++l := by
  induction w using List.reverseRec with
  | nil => exact .inl safe_nil
  | append_singleton p b ih =>
    rcases ih with hp|⟨v,l,hv,rfl⟩
    · by_cases hb : b = 0
      · subst b
        by_cases he : exceptionalStep p
        · exact .inr ⟨p,[],⟨hp,he⟩,by rw [List.append_nil]⟩
        · exact .inl (safe_zero.mpr ⟨hp,he⟩)
      · exact .inl (hp.unit hb)
    · exact .inr ⟨v,l++[b],hv,List.append_assoc _ _ _⟩

theorem Safe.strict_scale (hs : Safe w) :
    min (2*depth w) (secondDepth w) < P w := by
  have hp := depth_pos w
  rcases hs.cases with hw|⟨_,he,_⟩|⟨_,_,hl,he,_⟩|⟨_,_,_,he,_⟩
  · have := hw.scales.1
    have hy : 0 < secondDepth w := by
      have h := (e_bounds w).1
      rw [e_eq_natTrailingDegree,show (1 : ℕ∞) = ↑(1 : ℕ) by rfl,ENat.coe_le_coe] at h
      exact h
    omega
  all_goals omega

/-- Even a weak descent e′ ≤ d′ forces a jump from a unit-ending tie. -/
theorem Safe.descent (hs : Safe (w++[b])) (hb : b ≠ 0)
    (hl : secondDepth (w++[b]) ≤ depth (w++[b])) :
    unitEnd w ∧ tied w ∧ cancelsAt w b ∧ 2 ∣ depth w ∧ secondDepth (w++[b]) = 3*depth w := by
  have hw := hs.prefix
  have hp := depth_pos (w++[b])
  have he := (hs.low_Q (by omega)).symm.trans (hw.scale_unit hb).2
  have ht : tied w := by
    by_contra hn
    have := hw.strict_scale
    rw [depth_off_tie hb hn] at hl
    omega
  have hu := hw.low_end ht.le
  have hy := (hu.regular.at_tie hb ht).1
  have hx := depth_pos w
  unfold tied at ht
  exact ⟨hu,ht,⟨hb,by omega⟩,hw.even_depth hu (by omega),hy⟩

theorem Safe.equal_parent (hs : Safe w) (he : depth w = secondDepth w) :
    ∃ p b, w = p++[b] ∧ Safe p ∧ unitEnd p ∧ tied p ∧ cancelsAt p b ∧
      2 ∣ depth p ∧ depth w = 3*depth p := by
  obtain ⟨p,b,hb,rfl⟩ := hs.low_end (by omega)
  obtain ⟨hu,ht,hc,hp,hy⟩ := hs.descent hb he.ge
  exact ⟨p,b,rfl,hs.prefix,hu,ht,hc,hp,he.trans hy⟩

theorem firstExceptional.shape (hf : firstExceptional w) :
    ∃ p b, w = p++[b] ∧ Safe p ∧ unitEnd p ∧ tied p ∧ cancelsAt p b ∧
      2 ∣ depth p ∧ depth w = 3*depth p ∧ secondDepth w = 3*depth p ∧
      9*depth p ≤ 2*depth (w++[0]) := by
  obtain ⟨hu,he,hz⟩ := hf.2
  obtain ⟨p,b,hp,hs,hv,ht,hc,hd,hx⟩ := hf.1.equal_parent he
  exact ⟨p,b,hp,hs,hv,ht,hc,hd,hx,he.symm.trans hx,by omega⟩


/-- The parameter is an absolute degree, with no parity normalization. -/
def rowFloor (w : List 𝔽) (m : ℕ) :=
  m ≤ 2*depth w ∧ ∀ j : ℕ, 0 < j → ∀ i < m, AtWeight (wordGhost w j) i 0

variable {m i j : ℕ}

theorem rowFloor.second (hf : rowFloor w m) : m ≤ secondDepth w := by
  by_contra! hl
  have := hf.1
  exact (second_first w).2.2 ((row_one_iff (by omega)).mp (hf.2 1 (by decide) _ hl)).2

private theorem cost_floor (w : List 𝔽) (b : 𝔽) (hj : 0 < j) (hi : i < 2*depth w) :
    AtWeight (delta w b j) i 0 := by
  by_cases hb : b = 0
  · subst b
    have hp := Nat.pow_le_pow_right (by decide : 0 < 3) hj
    have := Nat.mul_le_mul_left (depth w) hp
    exact zero_cost_low (by norm_num at *; omega)
  rcases (show ∃ k, j = 2*k ∨ j = 2*k+1 from ⟨j/2,by omega⟩) with ⟨k,rfl|rfl⟩
  · exact (unit_even_cost w hb k (by omega)).lower
      (hi.trans_le (Nat.le_mul_of_pos_right _ (by positivity)))
  · exact (unit_odd_cost w hb k (by omega)).lower
      ((show i < 4*depth w by omega).trans_le (Nat.le_mul_of_pos_right _ (by positivity)))

theorem rowFloor.step (hf : rowFloor w m) (b : 𝔽) : rowFloor (w++[b]) m := by
  have hd := hf.1
  have he := hf.second
  constructor
  · by_cases hb : b = 0
    · subst b
      have := zero_min w
      omega
    · have := unit_depth_ge (w := w) hb
      omega
  · intro j hj i hi
    have hh := hf.2 (j+1) (by omega) i hi
    have hz := cost_floor w b hj (hi.trans_le hd)
    simpa only [sub_zero] using (hh.sub hz).congr (wordGhost_append w b j i)

theorem rowFloor.suffix (hf : rowFloor w m) (l : List 𝔽) : rowFloor (w++l) m := by
  induction l using List.reverseRec with
  | nil => simpa using hf
  | append_singleton l b ih => rw [← List.append_assoc]; exact ih.step b

theorem firstExceptional.entry (hf : firstExceptional w) :
    rowFloor (w++[0]) (3*depth w) := by
  obtain ⟨hu,he,hz⟩ := hf.2
  have hp := depth_pos w
  have hh := (hu.regular.low_zero (by omega)).1
  rw [← he] at hh
  refine ⟨hz,fun j hj i hi => ?_⟩
  by_cases hj' : j = 1
  · subst j
    exact hf.1.first_row_zero hu (by omega)
  rcases (show ∃ k, j = 2*k ∨ j = 2*k+1 from ⟨j/2,by omega⟩) with ⟨k,rfl|rfl⟩
  · obtain ⟨_,_,hm⟩ := hh.2.1
    have ha := Nat.pow_le_pow_right (by decide : 0 < 3) (show 1 ≤ k by omega)
    have := Nat.mul_le_mul_left (depth w) ha
    exact (hm k (by omega)).lower (by norm_num at this; omega)
  · have ha := Nat.pow_le_pow_right (by decide : 0 < 3) (show 1 ≤ k by omega)
    have := Nat.mul_le_mul_left (6*depth w) ha
    exact hh.2.2.1 k (by omega) i (by norm_num at this; omega)

theorem firstExceptional.persistent (hf : firstExceptional w) (l : List 𝔽) :
    let z := w++[0]++l
    3*depth w ≤ 2*depth z ∧ 3*depth w ≤ secondDepth z ∧ rowFloor z (3*depth w) := by
  have h := hf.entry.suffix l
  exact ⟨h.1,h.second,h⟩

theorem firstExceptional.six (hf : firstExceptional w) : 6 ∣ depth w := by
  obtain ⟨_,_,_,_,_,_,_,he,hd,_⟩ := hf.shape
  omega

/-- The absolute entry bound is attained by row two with the original B sign. -/
theorem firstExceptional.entry_mark (hf : firstExceptional w) :
    AtWeight (wordGhost (w++[0]) 2) (3*depth w) (secondSign w) ∧ secondSign w ≠ 0 := by
  have hp := depth_pos w
  have he := hf.2.2.1
  have hh := (hf.2.1.regular.low_zero (by omega)).2 1 le_rfl
  rw [pow_one,← he,mul_comm] at hh
  exact ⟨hh,(second_first w).2.2⟩

/-- A failure of divisibility supplies a first exceptional stem with a bounded order. -/
theorem exception_of_failure (hl : secondDepth w < 2*depth w) (hn : ¬6 ∣ secondDepth w) :
    ∃ p l, firstExceptional p ∧ w = p++[0]++l ∧ 3*depth p < secondDepth w := by
  rcases safe_or_first w with hs|⟨p,l,hp,rfl⟩
  · exact (hn (hs.six hl)).elim
  · have := (hp.persistent l).2.1
    have := hp.six
    exact ⟨p,l,hp,rfl,by omega⟩

/-- No parity assumption on the proposed lower bound h is necessary. -/
theorem six_through (hh : ∀ v, firstExceptional v → h ≤ depth v)
    (hl : secondDepth w < 2*depth w) (he : secondDepth w ≤ 3*h) : 6 ∣ secondDepth w := by
  by_contra hn
  obtain ⟨p,_,hp,_,hx⟩ := exception_of_failure hl hn
  have := hh p hp
  omega

theorem six_below (hh : ∀ v, firstExceptional v → h ≤ depth v)
    (hl : secondDepth w < 2*depth w) (he : secondDepth w < 3*h) : 6 ∣ secondDepth w :=
  six_through hh hl he.le

end WittCarryAtlas.Ternary
