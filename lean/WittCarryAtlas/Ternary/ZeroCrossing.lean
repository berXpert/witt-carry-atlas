import WittCarryAtlas.Ternary.ZeroBounds

/-! # Signed crossing at 5/3 and the sharp criterion for continued progression -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v : 𝔽} {s n h : ℕ}
variable {j i m k : ℕ}

theorem stateR.two_below (hr : stateR w) (hy : 3*depth w ≤ 2*secondDepth w)
    (hl : 3*secondDepth w < 5*depth w) :
    secondDepth (twoZeros w) = 3*secondDepth w ∧ secondSign (twoZeros w) = secondSign w := by
  have ht := hr.two_mark hy hl.le (hr.third_mark (by omega))
  rw [if_neg hl.ne,sub_zero] at ht
  exact error_first ht (second_first w).2.2

theorem stateR.cross_coeff (hr : stateR w) (hx : 3*secondDepth w = 5*depth w) :
    Van (B (twoZeros w)) (5*depth w) ∧
      (B (twoZeros w)).coeff (5*depth w) = secondSign w - lowSign w := by
  have ht := hr.third_mark (by omega)
  rw [hx] at ht
  have hc := hr.two_mark (by omega) le_rfl ht
  rw [if_pos rfl] at hc
  exact error_read hc

theorem stateR.two_equal (hr : stateR w) (hx : 3*secondDepth w = 5*depth w) :
    (secondSign w ≠ lowSign w → secondDepth (twoZeros w) = 5*depth w ∧
      secondSign (twoZeros w) = lowSign w) ∧
    (secondSign w = lowSign w → 5*depth w < secondDepth (twoZeros w)) := by
  obtain ⟨hv,hc⟩ := hr.cross_coeff hx
  have ha : lowSign w ≠ 0 := (depth_first w).2.2
  have hb : secondSign w ≠ 0 := (second_first w).2.2
  constructor
  · intro hn
    have he := (by decide : ∀ a b : 𝔽, a ≠ 0 → b ≠ 0 → b ≠ a → b-a = a) _ _ ha hb hn
    exact (show First (B (twoZeros w)) (5*depth w) (lowSign w) from
      ⟨hv,hc.trans he,ha⟩).second_sign
  · intro he
    rw [he,sub_self] at hc
    have hl : 5*depth w ≤ secondDepth (twoZeros w) :=
      ENat.coe_le_coe.mp (le_trans hv (e_eq_natTrailingDegree _).le)
    exact lt_of_le_of_ne hl (fun h => (second_first _).2.2 (by rw [secondSign,← h,hc]))

/-- Exactly one obstruction to a second order at most 5d. -/
theorem stateR.two_rise_iff (hr : stateR w) (hy : 3*depth w ≤ 2*secondDepth w) :
    5*depth w < secondDepth (twoZeros w) ↔
      3*secondDepth w = 5*depth w ∧ secondSign w = lowSign w := by
  constructor
  · intro hrise
    rcases lt_trichotomy (3*secondDepth w) (5*depth w) with h|h|h
    · have := (hr.two_below hy h).1
      omega
    · refine ⟨h,?_⟩
      by_contra hn
      exact hrise.ne ((hr.two_equal h).1 hn).1.symm
    · exact (hrise.ne (hr.two_above h).1.symm).elim
  · exact fun h => (hr.two_equal h.1).2 h.2

theorem stateR.two_high (hr : stateR w) (hy : 3*depth w ≤ 2*secondDepth w) :
    depth (twoZeros w) < secondDepth (twoZeros w) := by
  have hp := depth_pos w
  rw [(hr.two_keeps hy).1]
  rcases lt_trichotomy (3*secondDepth w) (5*depth w) with h|h|h
  · rw [(hr.two_below hy h).1]; omega
  · have hh : 5*depth w ≤ secondDepth (twoZeros w) :=
      ENat.coe_le_coe.mp (le_trans (hr.cross_coeff h).1 (e_eq_natTrailingDegree _).le)
    omega
  · rw [(hr.two_above h).1]; omega

/-- All four cases for a unit-ending stem. No assumption about exceptional zeros. -/
theorem unitEnd.signed_crossing (hw : unitEnd w) (hy : 3*depth w ≤ 2*secondDepth w) :
    let z := twoZeros w
    (secondDepth (w++[0]) = 3*depth w ∧ secondSign (w++[0]) = lowSign w) ∧
    (5*depth w < 3*secondDepth w →
      secondDepth z = 5*depth w ∧ secondSign z = -lowSign w) ∧
    (3*secondDepth w < 5*depth w →
      secondDepth z = 3*secondDepth w ∧ secondSign z = secondSign w) ∧
    (3*secondDepth w = 5*depth w →
      (secondSign w ≠ lowSign w → secondDepth z = 5*depth w ∧ secondSign z = lowSign w) ∧
      (secondSign w = lowSign w → 5*depth w < secondDepth z)) :=
  ⟨hw.regular.zero_signed hy,hw.regular.two_above,hw.regular.two_below hy,hw.regular.two_equal⟩

theorem stateR.after_two (hr : stateR w) (hy : 3*depth w ≤ 2*secondDepth w)
    (hl : secondDepth (twoZeros w) < 7*depth w) (g : ℕ) :
    depth (gap w (2+g)) = depth w ∧ lowSign (gap w (2+g)) = lowSign w ∧
    secondDepth (gap w (2+g)) = secondDepth (twoZeros w)+2*g*depth w ∧
    secondSign (gap w (2+g)) = (-1)^g * secondSign (twoZeros w) := by
  have hz : zeroTail (twoZeros w) := ⟨hr.two_high hy,hr.two_late hy hl⟩
  obtain ⟨hd,ha,he,hb,_⟩ := hz.iterate g
  rw [gap_add,show gap w 2 = twoZeros w from rfl,hd,ha,he,hb,
    (hr.two_keeps hy).1,(hr.two_keeps hy).2]
  exact ⟨rfl,rfl,rfl,rfl⟩

theorem unitEnd.crossing_gap (hw : unitEnd w) (hy : 3*depth w ≤ 2*secondDepth w)
    (hl : secondDepth (twoZeros w) ≤ 5*depth w) (g : ℕ) :
    secondDepth (gap w (2+g)) = secondDepth (twoZeros w)+2*g*depth w ∧
    secondSign (gap w (2+g)) = (-1)^g * secondSign (twoZeros w) :=
  (hw.regular.after_two hy (by have := depth_pos w; omega) g).2.2


/-- The threshold for the strict tail is also necessary for even
one more step with both the predicted degree and the predicted sign. -/
theorem stateR.next_signed_iff (hr : stateR w) (hy : 3*depth w ≤ 2*secondDepth w) :
    let z := twoZeros w
    (secondDepth (z++[0]) = secondDepth z + 2*depth w ∧
     secondSign (z++[0]) = -secondSign z) ↔ secondDepth z < 7*depth w := by
  dsimp only
  have hd := (hr.two_keeps hy).1
  constructor
  · rintro ⟨he,hb⟩
    by_contra! h
    have hz := zeroChange_first (hr.two_high hy) 1
    rw [hd,show (3:ℕ)^1-1 = 2 by decide] at hz
    have ha : lowSign w ≠ 0 := (depth_first w).2.2
    rcases h.eq_or_lt with hh|hh
    · rw [← hh,show 7*depth w+2*depth w = 9*depth w by omega] at hz
      have hx := (error_read (((hr.two_sharp hy).sub hz).congr
        (error_zero (twoZeros w) 1 _))).2
      rw [secondSign,he,← hh,show 7*depth w+2*depth w = 9*depth w by omega,hx] at hb
      exact ha (by linear_combination hb)
    · have hx := ((hr.two_sharp hy).sub (hz.lower (by omega))).congr
        (error_zero (twoZeros w) 1 _)
      rw [sub_zero] at hx
      have := (error_first hx ha).1
      omega
  · intro h
    have hz : zeroTail (twoZeros w) := ⟨hr.two_high hy,hr.two_late hy h⟩
    exact ⟨by rw [hz.step.1,hd],hz.step.2.1⟩

end WittCarryAtlas.Ternary
