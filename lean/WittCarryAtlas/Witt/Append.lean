import WittCarryAtlas.Witt.Experiment

/-! # Appending one digit to a normalized Witt word -/

open Polynomial WittVector

namespace WittCarryAtlas.Witt

variable {p : ℕ} [Fact p.Prime]

/-- The appended digit occupies exactly the old terminal position. -/
theorem input_append_digit (w : List (ZMod p)) (b : ZMod p) :
    input (w ++ [b]) = input w + verschiebung^[w.length + 1] (teichmuller p (C b)) := by
  let y := teichmuller p (C b)
  have hd : ∀ i, (input w).coeff i = 0 ∨ (verschiebung^[w.length + 1] y).coeff i = 0 := by
    intro i
    by_cases hi : i < w.length + 1
    · exact Or.inr (iterate_verschiebung_coeff_eq_zero y hi)
    · obtain _ | i := i
      · simp at hi
      exact Or.inl (input_padding w (by omega))
  apply WittVector.ext
  intro i
  rw [coeff_add_of_disjoint i _ _ hd]
  by_cases hi : i < w.length + 1
  · rw [iterate_verschiebung_coeff_eq_zero _ hi, add_zero]
    cases i with
    | zero => rfl
    | succ j => simp [input, List.getElem?_append_left (Nat.lt_of_succ_lt_succ hi)]
  · obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le (le_of_not_gt hi)
    rw [Nat.add_comm (w.length + 1) k, iterate_verschiebung_coeff]
    cases k with
    | zero => simp [input, y]
    | succ k =>
      rw [teichmuller_coeff_pos _ _ _ (Nat.succ_pos k), add_zero]
      rw [show k.succ + (w.length + 1) = w.length + k.succ + 1 by omega]
      rw [input_padding _ (by simp), input_padding _ (by omega)]

/-- The zero continuation has no extra carry. -/
theorem U_append_zero (w : List (ZMod p)) : U (w ++ [0]) = A w + B w := by
  rw [B, add_sub_cancel]

/-- For every prime the change relative to the zero continuation is a
single carry from adding two Teichmüller vectors. -/
theorem U_append_digit (w : List (ZMod p)) (b : ZMod p) :
    U (w ++ [b]) = U (w ++ [0]) + response (teichmuller p (A w)) (C b) 1 := by
  let s := input w + teichmuller p X
  let n := w.length + 1
  have h : response (s.shift n) (C b) 1 = response (teichmuller p (A w)) (C b) 1 := by
    apply response_congr
    intro i hi
    obtain rfl : i = 0 := by omega
    rw [shift_coeff, Nat.add_zero, teichmuller_coeff_zero, A, U_eq_coeff]
  rw [← h, response, shift_coeff, U_eq_coeff, U_eq_coeff, input_append_digit,
    input_append_zero, add_right_comm, List.length_append, List.length_append]
  change (s + verschiebung^[n] (teichmuller p (C b))).coeff (n + 1) =
    s.coeff (n + 1) + ((s.shift n + teichmuller p (C b)).coeff 1 - s.coeff (n + 1))
  rw [coeff_add_verschiebung_iterate, add_sub_cancel]

end WittCarryAtlas.Witt
