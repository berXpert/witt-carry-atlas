import Mathlib.Tactic.Positivity
import Mathlib.Data.List.Induction
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.Ring

/-! # Maximal nonzero runs in reading order -/

namespace WittCarryAtlas.Ternary

def H : ℕ → ℕ
  | 0 => 1
  | 1 => 2
  | 2 => 4
  | n + 3 => 3 * H (n+1)

theorem H_odd (s : ℕ) : H (2*s+1) = 2*3^s := by
  induction s with
  | zero => rfl
  | succ s ih =>
    rw [show 2*(s+1)+1 = 2*s+3 by omega, H, ih, pow_succ]
    ring

theorem H_even (s : ℕ) : H (2*s+2) = 4*3^s := by
  induction s with
  | zero => rfl
  | succ s ih =>
    rw [show 2*(s+1)+2 = (2*s+1)+3 by omega, H, ih, pow_succ]
    ring

theorem H_pos (n : ℕ) : 0 < H n := by
  induction n using H.induct with
  | case4 n ih => rw [H]; exact Nat.mul_pos (by decide) ih
  | _ => decide

private theorem parity (n : ℕ) : ∃ k, n = 2*k ∨ n = 2*k+1 := ⟨n/2, by omega⟩

theorem H_split (a b : ℕ) :
    H (a+b) ≤ H a * H b ∧
    (H (a+b) = H a * H b ↔ a = 0 ∨ b = 0 ∨ a%2 = 1 ∧ b%2 = 1) := by
  cases a with
  | zero => simp [H]
  | succ a =>
    cases b with
    | zero => simp [H]
    | succ b =>
      obtain ⟨s,hs⟩ := parity a
      obtain ⟨t,ht⟩ := parity b
      have h : 0 < 3^s * 3^t := by positivity
      rcases hs with rfl|rfl <;> rcases ht with rfl|rfl
      · rw [show 2*s+1+(2*t+1) = 2*(s+t)+2 by omega, H_even, H_odd, H_odd, pow_add]
        have : (2*s+1)%2 = 1 ∧ (2*t+1)%2 = 1 := by omega
        simp [this.1, this.2]; ring_nf; simp
      · rw [show 2*s+1+(2*t+1+1) = 2*(s+t+1)+1 by omega, H_odd, H_odd, H_even,
          pow_succ, pow_add]
        ring_nf at *; omega
      · rw [show 2*s+1+1+(2*t+1) = 2*(s+t+1)+1 by omega, H_odd, H_even, H_odd,
          pow_succ, pow_add]
        ring_nf at *; omega
      · rw [show 2*s+1+1+(2*t+1+1) = 2*(s+t+1)+2 by omega, H_even, H_even, H_even,
          pow_succ, pow_add]
        ring_nf at *; omega

theorem H_step (a : ℕ) : H a < H (a+1) := by
  cases a with
  | zero => decide
  | succ a =>
    obtain ⟨s,hs⟩ := parity a
    have h : 0 < 3^s := by positivity
    rcases hs with rfl|rfl
    · rw [H_odd, H_even]; omega
    · rw [show 2*s+1+1+1 = 2*(s+1)+1 by omega, H_even, H_odd, pow_succ]; omega

theorem H_gap (a b : ℕ) : H a * H b < H (a+b+1) := by
  cases a with
  | zero => simpa [H] using H_step b
  | succ a =>
    cases b with
    | zero => simpa [H] using H_step (a+1)
    | succ b =>
      obtain ⟨s,hs⟩ := parity a
      obtain ⟨t,ht⟩ := parity b
      have h : 0 < 3^s * 3^t := by positivity
      rcases hs with rfl|rfl <;> rcases ht with rfl|rfl
      · rw [show 2*s+1+(2*t+1)+1 = 2*(s+t+1)+1 by omega, H_odd, H_odd, H_odd,
          pow_succ, pow_add]
        ring_nf at *; omega
      · rw [show 2*s+1+(2*t+1+1)+1 = 2*(s+t+1)+2 by omega, H_odd, H_even, H_even,
          pow_succ, pow_add]
        ring_nf at *; omega
      · rw [show 2*s+1+1+(2*t+1)+1 = 2*(s+t+1)+2 by omega, H_even, H_odd, H_even,
          pow_succ, pow_add]
        ring_nf at *; omega
      · rw [show 2*s+1+1+(2*t+1+1)+1 = 2*(s+t+2)+1 by omega, H_even, H_even, H_odd,
          pow_succ, pow_succ, pow_add]
        ring_nf at *; omega

theorem H_lt_pow (j : ℕ) (hj : 0 < j) : H j < 3^j := by
  induction j with
  | zero => omega
  | succ j ih =>
    have h := (H_split j 1).1
    rw [show H 1 = 2 by rfl] at h
    rw [pow_succ]
    suffices H j ≤ 3^j by have := H_pos j; omega
    by_cases hj : j = 0
    · subst j; decide
    · exact (ih (by omega)).le


private def scan (w : List (ZMod 3)) :=
  w.foldl (fun (p : List (List (ZMod 3)) × List (ZMod 3)) b =>
    if b = 0 then (p.1 ++ (if p.2 = [] then [] else [p.2]), [])
    else (p.1, p.2 ++ [b])) ([], [])

def closedRuns (w : List (ZMod 3)) := (scan w).1
def activeRun (w : List (ZMod 3)) := (scan w).2

/-- Close the pending run at the end of the input, ignoring empty runs. -/
def runs (w : List (ZMod 3)) :=
  closedRuns w ++ (if activeRun w = [] then [] else [activeRun w])

theorem scan_zero (w : List (ZMod 3)) :
    closedRuns (w ++ [0]) = runs w ∧ activeRun (w ++ [0]) = [] := by
  simp [closedRuns, activeRun, runs, scan, List.foldl_append]

theorem scan_unit (w : List (ZMod 3)) {b : ZMod 3} (hb : b ≠ 0) :
    closedRuns (w ++ [b]) = closedRuns w ∧ activeRun (w ++ [b]) = activeRun w ++ [b] := by
  simp [closedRuns, activeRun, scan, List.foldl_append, hb]

theorem activeRun_units (w : List (ZMod 3)) : 0 ∉ activeRun w := by
  induction w using List.reverseRec with
  | nil => simp [activeRun, scan]
  | append_singleton w b ih =>
    by_cases h : b = 0
    · subst b; simp [(scan_zero w).2]
    · simp [(scan_unit w h).2, ih, Ne.symm h]

theorem scan_run (v R : List (ZMod 3)) (hR : 0 ∉ R) :
    closedRuns (v ++ R) = closedRuns v ∧ activeRun (v ++ R) = activeRun v ++ R := by
  induction R using List.reverseRec with
  | nil => simp
  | append_singleton R b ih =>
    simp only [List.mem_append, List.mem_singleton, not_or] at hR
    obtain ⟨hc, ha⟩ := ih hR.1
    rw [← List.append_assoc]
    have h := scan_unit (v ++ R) (Ne.symm hR.2)
    rw [h.1, h.2, hc, ha, List.append_assoc]; exact ⟨rfl,rfl⟩

theorem runs_units (w : List (ZMod 3)) :
    ∀ R ∈ runs w, R ≠ [] ∧ 0 ∉ R := by
  have hc : ∀ R ∈ closedRuns w, R ≠ [] ∧ 0 ∉ R := by
    induction w using List.reverseRec with
    | nil => simp [closedRuns, scan]
    | append_singleton w b ih =>
      by_cases h : b = 0
      · subst b
        rw [(scan_zero w).1, runs]
        split
        · simpa using ih
        · simp_all [or_imp, forall_and, activeRun_units]
      · rw [(scan_unit w h).1]; exact ih
  rw [runs]
  split
  · simpa using hc
  · simp_all [or_imp, forall_and, activeRun_units]

def closedWeight (w : List (ZMod 3)) :=
  ((closedRuns w).map fun R => H R.length).prod

def W (w : List (ZMod 3)) := closedWeight w * H (activeRun w).length

theorem W_prod (w : List (ZMod 3)) : W w = ((runs w).map fun R => H R.length).prod := by
  rw [W, closedWeight, runs]
  split <;> simp_all [H]

theorem closedWeight_pos (w : List (ZMod 3)) : 0 < closedWeight w := by
  unfold closedWeight
  generalize closedRuns w = l
  induction l with
  | nil => decide
  | cons a l ih => simpa using Nat.mul_pos (H_pos a.length) ih

theorem W_pos (w : List (ZMod 3)) : 0 < W w :=
  Nat.mul_pos (closedWeight_pos w) (H_pos _)

theorem W_zero (w : List (ZMod 3)) : W (w ++ [0]) = W w := by
  rw [W, closedWeight, (scan_zero w).1, (scan_zero w).2, W_prod]
  simp [H]

theorem W_run (v R : List (ZMod 3)) (hv : activeRun v = []) (hR : 0 ∉ R) :
    W (v ++ R) = W v * H R.length := by
  simp [W, closedWeight, (scan_run v R hR).1, (scan_run v R hR).2, hv, H]

private theorem suffix_cost (v u : List (ZMod 3)) :
    W (v ++ u) ≤ closedWeight v * H ((activeRun v).length + u.length) ∧
    (0 ∈ u → W (v ++ u) < closedWeight v * H ((activeRun v).length + u.length)) := by
  induction u generalizing v with
  | nil => simp [W]
  | cons b u ih =>
    rw [← List.singleton_append, ← List.append_assoc]
    specialize ih (v ++ [b])
    by_cases hb : b = 0
    · subst b
      have he : closedWeight (v ++ [0]) = W v := by rw [closedWeight, (scan_zero v).1, W_prod]
      rw [he, (scan_zero v).2, List.length_nil, zero_add, show W v = closedWeight v * H (activeRun v).length by rfl, mul_assoc] at ih
      have ht := ih.1.trans_lt (Nat.mul_lt_mul_of_pos_left (H_gap _ _) (closedWeight_pos v))
      rw [List.length_append, List.length_singleton, add_comm 1, ← add_assoc]
      exact ⟨ht.le, fun _ => ht⟩
    · have he : closedWeight (v ++ [b]) = closedWeight v := by
        rw [closedWeight, (scan_unit v hb).1]; rfl
      rw [he, (scan_unit v hb).2, List.length_append, add_assoc] at ih
      simp only [List.length_append, List.mem_append, List.mem_singleton, Ne.symm hb,
        false_or]
      exact ih

theorem W_suffix (v u : List (ZMod 3)) :
    W (v ++ u) ≤ W v * H u.length ∧ (0 ∈ u → W (v ++ u) < W v * H u.length) := by
  rw [show W v = closedWeight v * H (activeRun v).length by rfl, mul_assoc]
  have h := Nat.mul_le_mul_left (closedWeight v) (H_split (activeRun v).length u.length).1
  exact ⟨(suffix_cost v u).1.trans h, fun hu => ((suffix_cost v u).2 hu).trans_le h⟩

theorem W_le_H (w : List (ZMod 3)) : W w ≤ H w.length ∧ (0 ∈ w → W w < H w.length) := by
  simpa [show W [] = 1 by rfl] using W_suffix [] w

/-- One-based even positions. Appending at an even position adds exactly that digit. -/
def evenSum (R : List (ZMod 3)) : ZMod 3 :=
  R.reverseRec 0 (fun l b a => a + if l.length % 2 = 1 then b else 0)

theorem evenSum_append (R : List (ZMod 3)) (b : ZMod 3) :
    evenSum (R ++ [b]) = evenSum R + if R.length % 2 = 1 then b else 0 := by
  simp [evenSum]

def mu (R : List (ZMod 3)) : ZMod 3 :=
  if R.length % 2 = 1 then -R.headD 0 else R.headD 0 - evenSum R


theorem runs_zero (w : List (ZMod 3)) : runs (w ++ [0]) = runs w := by
  rw [runs, (scan_zero w).1, (scan_zero w).2]
  simp

theorem activeRun_eq_nil_iff (w : List (ZMod 3)) :
    activeRun w = [] ↔ w = [] ∨ ∃ v, w = v ++ [0] := by
  induction w using List.reverseRec with
  | nil => simp [show activeRun [] = [] by rfl]
  | append_singleton w b _ =>
    by_cases hb : b = 0
    · subst b; exact iff_of_true (scan_zero w).2 (Or.inr ⟨w,rfl⟩)
    · rw [(scan_unit w hb).2]
      simp [hb]

theorem runs_run (v R : List (ZMod 3)) (hv : activeRun v = []) (hne : R ≠ [])
    (hR : 0 ∉ R) : runs (v ++ R) = runs v ++ [R] := by
  simp [runs, (scan_run v R hR).1, (scan_run v R hR).2, hv, hne]

theorem runs_all_zero (n : ℕ) : runs (List.replicate n 0) = [] := by
  induction n with
  | zero => rfl
  | succ n ih => rw [List.replicate_succ', runs_zero, ih]

theorem W_all_zero (n : ℕ) : W (List.replicate n 0) = 1 := by
  rw [W_prod, runs_all_zero]; rfl

/-- Apply the signed multiplier once per maximal run. -/
def runSign (rs : List (List (ZMod 3))) : ZMod 3 :=
  rs.foldl (fun c R => mu R * c^2) (-1)

theorem runSign_append (rs : List (List (ZMod 3))) (R : List (ZMod 3)) :
    runSign (rs ++ [R]) = mu R * runSign rs ^ 2 := by
  simp [runSign, List.foldl_append]

theorem runSign_sq (rs : List (List (ZMod 3))) :
    runSign rs ^ 2 = (rs.map fun R => mu R ^ 2).prod := by
  induction rs using List.reverseRec with
  | nil => decide
  | append_singleton rs R ih =>
    have h : ∀ c : ZMod 3, (c^2)^2 = c^2 := by decide
    rw [runSign_append, mul_pow, h, ih, List.map_append, List.prod_append,
      List.map_singleton, List.prod_singleton, mul_comm]

end WittCarryAtlas.Ternary
