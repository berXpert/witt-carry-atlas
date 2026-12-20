import WittCarryAtlas.Ternary.RowPrecision
import WittCarryAtlas.Ternary.RunPhase

/-! # Signed run law for normalized ternary Witt words -/

noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt

private theorem read_head (w : List (ZMod 3)) {a : ZMod 3}
    (h : AtWeight (wordGhost w 0) (W w) a) :
    (W w : ℕ∞) ≤ d w ∧ (A w).coeff (W w) = a := by
  have he := (atWeight_rational _).mp (h.congr (wordGhost_zero w _).symm)
  rw [reduce_zeroLift] at he
  exact he

/-- Simultaneously control every normalized difference ghost. The last run
is provisionally extended by j positions for the weight and parity only. -/
theorem wordGhost_at (w : List (ZMod 3)) (j : ℕ) :
    AtWeight (wordGhost w j) (closedWeight w * H ((activeRun w).length+j))
      (runPhase (activeRun w) (runSign (closedRuns w)) j) := by
  induction w using List.reverseRec generalizing j with
  | nil =>
    have h := (scalar_zero_at j).sub
      ((scalar_unit_at (b := 1) (by decide) j).lower (H_step j))
    rw [sub_zero, show digitLift 1 = 1 by decide] at h
    rw [wordGhost_empty, show closedWeight [] = 1 by rfl, one_mul,
      show activeRun [] = [] by rfl, List.length_nil, zero_add]
    exact h
  | append_singleton w b ih =>
    have h0 := ih 0
    rw [add_zero] at h0
    obtain ⟨hd,ha⟩ := read_head w h0
    apply AtWeight.congr _ (wordGhost_append w b j _)
    by_cases hb : b = 0
    · subst b
      have hc : closedWeight (w ++ [0]) = W w := by
        rw [closedWeight, (scan_zero w).1, W_prod]
      rw [hc, (scan_zero w).1, (scan_zero w).2, List.length_nil, zero_add,
        show digitLift 0 = 0 by rfl]
      have hlt : W w * H j < closedWeight w * H ((activeRun w).length+(j+1)) := by
        rw [W, mul_assoc, ← add_assoc]
        exact Nat.mul_lt_mul_of_pos_left (H_gap _ _) (closedWeight_pos _)
      have h := ((ih (j+1)).lower hlt).sub ((scalar_zero_at j).comp hd (W_pos _))
      rw [ha, runPhase_zero] at h
      cases j with
      | zero => simpa [H, runPhase] using h
      | succ j => simpa [runPhase] using h
    · have hc : closedWeight (w ++ [b]) = closedWeight w := by
        rw [closedWeight, (scan_unit w hb).1]; rfl
      rw [hc, (scan_unit w hb).1, (scan_unit w hb).2, List.length_append,
        List.length_singleton, add_assoc, add_comm 1 j, runPhase_append _ (activeRun_units w)]
      apply (ih (j+1)).sub
      have h := (scalar_unit_at hb j).comp hd (W_pos _)
      rw [ha, pow_H, W, mul_assoc] at h
      split
      · rename_i he; rw [he]; exact h
      · rename_i he
        exact h.lower (Nat.mul_lt_mul_of_pos_left
          (lt_of_le_of_ne (H_split _ _).1 he) (closedWeight_pos w))

theorem run_law (w : List (ZMod 3)) :
    (W w : ℕ∞) ≤ d w ∧ (A w).coeff (W w) = runSign (runs w) := by
  have h := wordGhost_at w 0
  rw [runPhase_zero, add_zero] at h
  exact read_head w h


theorem A_below_W (w : List (ZMod 3)) : ∀ i < W w, (A w).coeff i = 0 :=
  le_order_iff.mp (run_law w).1

theorem coeff_W_zero (w : List (ZMod 3)) :
    (A (w ++ [0])).coeff (W (w ++ [0])) = (A w).coeff (W w) := by
  rw [(run_law _).2, runs_zero, (run_law _).2]

theorem coeff_W_run (v R : List (ZMod 3)) (hv : activeRun v = []) (hne : R ≠ [])
    (hR : 0 ∉ R) :
    (A (v ++ R)).coeff (W (v ++ R)) = mu R * (A v).coeff (W v) ^ 2 := by
  rw [(run_law _).2, runs_run v R hv hne hR, runSign_append, (run_law v).2]

theorem coeff_W_sq (w : List (ZMod 3)) :
    (A w).coeff (W w) ^ 2 = ((runs w).map fun R => mu R ^ 2).prod := by
  rw [(run_law w).2, runSign_sq]

theorem coeff_W_all_zero (n : ℕ) :
    (A (List.replicate n (0 : ZMod 3))).coeff 1 = -1 := by
  have h := (run_law (List.replicate n 0)).2
  rw [W_all_zero, runs_all_zero] at h
  exact h

private theorem sign_zero (rs : List (List (ZMod 3))) :
    runSign rs = 0 ↔ ∃ R ∈ rs, mu R = 0 := by
  induction rs using List.reverseRec with
  | nil => simp [runSign]
  | append_singleton rs R ih =>
    rw [runSign_append, mul_eq_zero, sq_eq_zero_iff, ih]
    simp [or_and_right, exists_or, or_comm]

private theorem cancel_iff {R : List (ZMod 3)} (hne : R ≠ []) (hu : 0 ∉ R) :
    mu R = 0 ↔ R.length%2 = 0 ∧ R.headD 0 = evenSum R := by
  have hh : R.headD 0 ≠ 0 := by
    cases R with
    | nil => contradiction
    | cons b l => simpa [List.headD] using (show b ≠ 0 by intro he; subst b; simp at hu)
  rw [mu]
  split
  · simp only [neg_eq_zero, hh, show R.length%2 ≠ 0 by omega, false_and]
  · simp [sub_eq_zero, show R.length%2 = 0 by omega]

theorem d_gt_W_iff (w : List (ZMod 3)) :
    (W w : ℕ∞) < d w ↔
      ∃ R ∈ runs w, R.length%2 = 0 ∧ R.headD 0 = evenSum R := by
  have hc : (W w : ℕ∞) < d w ↔ (A w).coeff (W w) = 0 := by
    rw [d, lt_order_iff]
    exact ⟨fun h => h _ le_rfl, fun h i hi =>
      hi.eq_or_lt.elim (fun he => he.symm ▸ h) (A_below_W w i)⟩
  rw [hc, (run_law w).2, sign_zero]
  exact exists_congr fun R => and_congr_right fun hR =>
    cancel_iff (runs_units w R hR).1 (runs_units w R hR).2

theorem d_eq_W_iff (w : List (ZMod 3)) :
    d w = (W w : ℕ∞) ↔
      ∀ R ∈ runs w, R.length%2 = 0 → R.headD 0 ≠ evenSum R := by
  rw [le_antisymm_iff, and_iff_left (run_law w).1, ← not_lt, d_gt_W_iff]
  simp

end WittCarryAtlas.Ternary
