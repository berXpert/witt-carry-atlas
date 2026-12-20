import WittCarryAtlas.Ternary.CarryZeros
import WittCarryAtlas.Ternary.Children

/-! # Signed orders within a run of nonzero ternary digits -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v : 𝔽} {s n h : ℕ}

abbrev tied (w : List 𝔽) := secondDepth w = 2*depth w
def trigger (w : List 𝔽) := (B w).coeff (2*depth w)
def lowSign (w : List 𝔽) := (A w).coeff (depth w)

/-- The event is specified by the genuine increase of order. -/
abbrev cancelsAt (w : List 𝔽) (b : 𝔽) := b ≠ 0 ∧ 2*depth w < depth (w++[b])

theorem tied.trigger_ne (ht : tied w) : trigger w ≠ 0 := by
  rw [trigger,← ht]
  exact coeff_natTrailingDegree_ne_zero.mpr (B_ne_zero w)

private theorem sign (hb : b ≠ 0) : IsSign b :=
  sq_eq_one_iff.mp (unit_sq hb)

theorem depth_off_tie (hb : b ≠ 0) (ht : ¬tied w) :
    depth (w++[b]) = min (secondDepth w) (2*depth w) := by
  have h2 : 2*d w = ↑(2*depth w : ℕ) := by rw [d_eq_natTrailingDegree,Nat.cast_mul]; rfl
  have hh := d_append_sign_of_ne (w := w) (sign hb) (by
    rw [h2,e_eq_natTrailingDegree,ne_eq,ENat.coe_inj]; exact ht)
  rw [d_eq_natTrailingDegree,h2,e_eq_natTrailingDegree] at hh
  exact ENat.coe_inj.mp (hh.trans (by simp only [min_def,ENat.coe_le_coe]; split <;> rfl))

theorem cancelsAt_iff : cancelsAt w b ↔ tied w ∧ b = trigger w := by
  have hc (ht : tied w) (hb : b ≠ 0) :
      2*depth w < depth (w++[b]) ↔ b = trigger w := by
    have he : e w = ↑(2*depth w : ℕ) := by rw [← ht]; exact e_eq_natTrailingDegree w
    have hh := d_append_sign_gt_iff (d_eq_natTrailingDegree w) he (sign hb)
    rw [d_eq_natTrailingDegree,ENat.coe_lt_coe] at hh
    exact hh
  constructor
  · rintro ⟨hb,hh⟩
    by_cases ht : tied w
    · exact ⟨ht,(hc ht hb).mp hh⟩
    rw [depth_off_tie hb ht] at hh
    omega
  · rintro ⟨ht,rfl⟩
    exact ⟨ht.trigger_ne,(hc ht ht.trigger_ne).mpr rfl⟩

theorem depth_decline (ht : tied w) (hb : b ≠ 0) (hn : b ≠ trigger w) :
    depth (w++[b]) = 2*depth w ∧ lowSign (w++[b]) = -trigger w := by
  have he : e w = ↑(2*depth w : ℕ) := by rw [← ht]; exact e_eq_natTrailingDegree w
  have hh := d_append_other_sign (d_eq_natTrailingDegree w) he (sign hb) hn
  rw [d_eq_natTrailingDegree,ENat.coe_inj] at hh
  change depth (w++[b]) = 2*depth w at hh
  have hc : HasOrder (A w) (depth w) := d_eq_natTrailingDegree w
  refine ⟨hh,?_⟩
  rw [lowSign, hh, A, U_append_sign w (sign hb), coeff_sub, coeff_C_mul,
    hc.coeff_sq,unit_sq hc.coeff_ne_zero,mul_one]
  exact (show ∀ x y : 𝔽, x ≠ 0 → y ≠ 0 → y ≠ x → x-y = -x by decide)
    (trigger w) b ht.trigger_ne hb hn

theorem depth_high (hu : 2*depth w < secondDepth w) (hb : b ≠ 0) :
    depth (w++[b]) = 2*depth w ∧ lowSign (w++[b]) = -b := by
  obtain ⟨hd,hs⟩ := first_of_square_lt (d_eq_natTrailingDegree w)
    (by rw [e_eq_natTrailingDegree,ENat.coe_lt_coe]; exact hu) (sign hb)
  rw [d_eq_natTrailingDegree,ENat.coe_inj] at hd
  change depth (w++[b]) = 2*depth w at hd
  exact ⟨hd,by rw [lowSign,hd]; exact hs⟩

theorem unit_depth_ge (hb : b ≠ 0) :
    min (secondDepth w) (2*depth w) ≤ depth (w++[b]) := by
  by_cases ht : tied w
  · by_cases h : b = trigger w
    · exact (min_le_right _ _).trans ((cancelsAt_iff.mpr ⟨ht,h⟩).2.le)
    · exact (min_le_right _ _).trans (depth_decline ht hb h).1.ge
  · exact (depth_off_tie hb ht).ge

theorem depth_below (hb : b ≠ 0) (hl : secondDepth w < 2*depth w) :
    depth (w++[b]) = secondDepth w := (depth_off_tie hb hl.ne).trans (min_eq_left hl.le)

/-- In the whole upper range, the old A sign survives in the new B. -/
theorem stateR.reset (hr : stateR w) (hb : b ≠ 0) (hy : 3*depth w ≤ 2*secondDepth w) :
    secondDepth (w++[b]) = 3*depth w ∧
      (B (w++[b])).coeff (3*depth w) = lowSign w := by
  have hp := depth_pos w
  have hd := unit_depth_ge (w := w) hb
  have he := hr.invariants.1
  rw [if_pos hy] at he
  obtain ⟨z,hz,hm⟩ := he
  have h0 := hm 0 le_rfl
  rw [pow_zero,mul_one] at h0
  have hs : lowSign w = z := (row_zero_iff.mp h0).2
  have h1 := hm 1 (by decide)
  rw [pow_one,mul_comm] at h1
  have h2 := (unit_odd_cost w hb 0 le_rfl).lower (n := 3*depth w) (by simp; omega)
  have h3 := (h1.sub h2).congr (wordGhost_append w b 1 _)
  rw [sub_zero] at h3
  obtain ⟨hv,hc⟩ := (row_one_iff (by omega : 3*depth w < 3*depth (w++[b]))).mp h3
  have hf : First (B (w++[b])) (3*depth w) z := ⟨hv,hc,hz⟩
  exact ⟨ENat.coe_inj.mp ((e_eq_natTrailingDegree _).symm.trans hf.order),hc.trans hs.symm⟩

theorem stateR.below_three_halves (hr : stateR w) (hb : b ≠ 0) (hy : 2*secondDepth w < 3*depth w) :
    depth (w++[b]) = secondDepth w ∧ 2*depth (w++[b]) < secondDepth (w++[b]) := by
  have he := hr.invariants.1
  rw [if_neg hy.not_ge] at he
  have hd := depth_below hb (w := w) (by omega)
  refine ⟨hd,above.second_gt ?_⟩
  rw [hd]
  exact (odd_update w b).high (he.tail.next.cut (by omega)) ((odd_aligned w hb).low (by omega))


theorem stateR.three_halves (hr : stateR w) (hb : b ≠ 0)
    (hy : 2*secondDepth w = 3*depth w) :
    depth (w++[b]) = secondDepth w ∧ tied (w++[b]) ∧ trigger (w++[b]) = lowSign w := by
  have hp := depth_pos w
  have hd := depth_below hb (w := w) (by omega)
  obtain ⟨he,hs⟩ := hr.reset hb hy.ge
  exact ⟨hd,by unfold tied; omega,by rw [trigger,hd,hy,hs]⟩

theorem stateR.middle (hr : stateR w) (hb : b ≠ 0)
    (hl : 3*depth w < 2*secondDepth w) (hu : secondDepth w < 2*depth w) :
    depth (w++[b]) = secondDepth w ∧ secondDepth (w++[b]) = 3*depth w ∧
    3*depth (w++[b]) < 2*secondDepth (w++[b]) ∧ secondDepth (w++[b]) < 2*depth (w++[b]) := by
  have hd := depth_below hb hu
  have he := (hr.reset hb hl.le).1
  exact ⟨hd,he,by omega,by omega⟩

theorem stateR.at_tie (hr : stateR w) (hb : b ≠ 0) (ht : tied w) :
    secondDepth (w++[b]) = 3*depth w ∧
    if b = trigger w then
      2*depth w < depth (w++[b]) ∧ 2*secondDepth (w++[b]) < 3*depth (w++[b])
    else depth (w++[b]) = 2*depth w ∧ 2*secondDepth (w++[b]) = 3*depth (w++[b]) ∧
      lowSign (w++[b]) = -trigger w := by
  have he := (hr.reset hb (by rw [ht]; omega)).1
  refine ⟨he,?_⟩
  split
  · rename_i h
    have hd := (cancelsAt_iff.mpr ⟨ht,h⟩).2
    exact ⟨hd,by omega⟩
  · rename_i h
    obtain ⟨hd,hs⟩ := depth_decline ht hb h
    exact ⟨hd,by omega,hs⟩

theorem stateR.above_double (hr : stateR w) (hb : b ≠ 0) (hu : 2*depth w < secondDepth w) :
    depth (w++[b]) = 2*depth w ∧ 2*secondDepth (w++[b]) = 3*depth (w++[b]) ∧
    lowSign (w++[b]) = -b := by
  obtain ⟨hd,hs⟩ := depth_high hu hb
  have he := (hr.reset hb (by omega)).1
  exact ⟨hd,by omega,hs⟩

/-- The five rows in reading order, with both branches at a tie. -/
def unitTable (w : List 𝔽) (b : 𝔽) : Prop :=
  let x := depth w
  let y := secondDepth w
  let z := w++[b]
  (3*x ≤ 2*y → secondDepth z = 3*x ∧ (B z).coeff (3*x) = lowSign w) ∧
  (2*y < 3*x → depth z = y ∧ 2*depth z < secondDepth z) ∧
  (2*y = 3*x → depth z = y ∧ tied z ∧ trigger z = lowSign w) ∧
  (3*x < 2*y → y < 2*x → depth z = y ∧ secondDepth z = 3*x ∧
    3*depth z < 2*secondDepth z ∧ secondDepth z < 2*depth z) ∧
  (tied w → secondDepth z = 3*x ∧
    if b = trigger w then 2*x < depth z ∧ 2*secondDepth z < 3*depth z
    else depth z = 2*x ∧ 2*secondDepth z = 3*depth z ∧ lowSign z = -trigger w) ∧
  (2*x < y → depth z = 2*x ∧ 2*secondDepth z = 3*depth z ∧ lowSign z = -b)

theorem stateR.table (hr : stateR w) (hb : b ≠ 0) : unitTable w b :=
  ⟨hr.reset hb,hr.below_three_halves hb,hr.three_halves hb,hr.middle hb,hr.at_tie hb,
    hr.above_double hb⟩

theorem run_table (w : List 𝔽) (ha : a ≠ 0) (hb : b ≠ 0) : unitTable (w++[a]) b :=
  (after_unit w ha).table hb

end WittCarryAtlas.Ternary
