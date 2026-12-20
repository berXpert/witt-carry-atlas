import WittCarryAtlas.Witt.Append
import Mathlib.Tactic.Ring

/-! # Suffix and difference-row dynamics, before dividing ghosts -/

noncomputable section

open Polynomial WittVector

namespace WittCarryAtlas.Witt

variable {p : ℕ} [Fact p.Prime] {R : Type*} [CommRing R]

/-- Difference of a suffix and its Verschiebung. -/
def row (y : WittVector p R) := y - verschiebung y

/-- Definitionally the existing differenceRow at p = 3. -/
def wordRow (w : List (ZMod p)) := row ((input w + teichmuller p X).shift (w.length+1))

/-- Add a digit at the current head and advance the readout. -/
def advance (y : WittVector p R) (b : R) := (y + teichmuller p b).shift 1

theorem shift_add_digit (y : WittVector p R) (n : ℕ) (b : R) :
    (y + verschiebung^[n] (teichmuller p b)).shift (n + 1) = advance (y.shift n) b := by
  apply WittVector.ext
  intro i
  rw [advance, shift_coeff, shift_coeff, Nat.add_assoc, coeff_add_verschiebung_iterate]

/-- Applies directly to the padded field input, at any prime. -/
theorem suffix_append (w : List (ZMod p)) (b : ZMod p) :
    (input (w ++ [b]) + teichmuller p X).shift ((w ++ [b]).length + 1) =
      advance ((input w + teichmuller p X).shift (w.length + 1)) (C b) := by
  rw [input_append_digit, add_right_comm, List.length_append, List.length_singleton,
    shift_add_digit]

private theorem decompose (y : WittVector p R) :
    y = teichmuller p (y.coeff 0) + verschiebung (y.shift 1) := by
  apply WittVector.ext
  intro i
  rw [coeff_add_of_disjoint]
  · cases i with
    | zero => simp
    | succ i => rw [teichmuller_coeff_pos _ _ _ (Nat.succ_pos _), zero_add,
        verschiebung_coeff_succ, shift_coeff, Nat.add_comm]
  · rintro (_ | i)
    · exact Or.inr (verschiebung_coeff_zero _)
    · exact Or.inl (teichmuller_coeff_pos _ _ _ (Nat.succ_pos _))

private theorem v_shift (y : WittVector p R) :
    verschiebung (y.shift 1) = y - teichmuller p (y.coeff 0) :=
  eq_sub_of_add_eq' (decompose y).symm

theorem row_zero (y : WittVector p R) : (row y).coeff 0 = y.coeff 0 := by
  have h := congrArg (fun z : WittVector p R => z.coeff 0)
    (sub_add_cancel y (verschiebung y))
  simpa only [add_coeff_zero, verschiebung_coeff_zero, add_zero] using h

/-- Shift need not be additive. Apply injectivity of V to compare the two sides. -/
theorem row_advance (y : WittVector p R) (b : R) :
    row (advance y b) = (row y).shift 1 +
      (teichmuller p (y.coeff 0) + teichmuller p b).shift 1 +
      teichmuller p (y.coeff 0 + b) - teichmuller p b := by
  have ht : advance y b = y.shift 1 +
      (teichmuller p (y.coeff 0) + teichmuller p b).shift 1 := by
    apply verschiebung_injective p R
    rw [advance, map_add, v_shift, v_shift, v_shift, add_coeff_zero, add_coeff_zero,
      teichmuller_coeff_zero, teichmuller_coeff_zero]
    abel
  have hs : (row y).shift 1 = y.shift 1 - y := by
    apply verschiebung_injective p R
    rw [map_sub, v_shift, v_shift, row_zero, row]
    abel
  change advance y b - verschiebung ((y + teichmuller p b).shift 1) = _
  rw [v_shift, add_coeff_zero, teichmuller_coeff_zero, ht, hs]
  abel

theorem ghost_shift (y : WittVector p R) (j : ℕ) :
    (p : R) * ghostComponent j (y.shift 1) =
      ghostComponent (j + 1) y - y.coeff 0 ^ (p ^ (j + 1)) := by
  rw [← ghostComponent_verschiebung, v_shift, map_sub, ghostComponent_teichmuller]

/-- The integral identity still makes sense when the scalar p cannot be cancelled. -/
theorem ghost_row_advance (y : WittVector p R) (b : R) (j : ℕ) :
    (p : R) * ghostComponent j (row (advance y b)) =
      ghostComponent (j + 1) (row y) -
        ((y.coeff 0 + b) ^ (p ^ (j + 1)) - b ^ (p ^ (j + 1))) +
        (p : R) * ((y.coeff 0 + b) ^ (p ^ j) - b ^ (p ^ j)) := by
  rw [row_advance, map_sub, map_add, map_add, mul_sub, mul_add, mul_add,
    ghost_shift, ghost_shift, row_zero, map_add, add_coeff_zero]
  simp only [ghostComponent_teichmuller, teichmuller_coeff_zero]
  ring

end WittCarryAtlas.Witt
