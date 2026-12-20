import WittCarryAtlas.Algebra.Order
import WittCarryAtlas.Witt.Response
import Mathlib.FieldTheory.Finite.Basic

/-! # The normalized Witt word experiment over a prime field -/

noncomputable section

open Polynomial WittVector

namespace WittCarryAtlas.Witt

variable {p : ℕ}

/-- Encode `(1, w, 0, 0, …)` in increasing coordinate order. The list length
retains the readout position even when the last letters are zero. -/
def input (w : List (ZMod p)) : WittVector p (ZMod p)[X] :=
  WittVector.mk p fun
    | 0 => 1
    | i + 1 => C (w[i]?.getD 0)

@[simp] theorem input_zero (w : List (ZMod p)) : (input w).coeff 0 = 1 := rfl

theorem input_interior (w : List (ZMod p)) {i : ℕ} (hi : i < w.length) :
    (input w).coeff (i + 1) = C w[i] := by
  simp [input, List.getElem?_eq_getElem hi]

theorem input_padding (w : List (ZMod p)) {i : ℕ} (hi : w.length ≤ i) :
    (input w).coeff (i + 1) = 0 := by
  simp [input, List.getElem?_eq_none hi]

/-- Appending zero moves the readout while preserving the padded vector. -/
theorem input_append_zero (w : List (ZMod p)) : input (w ++ [0]) = input w := by
  apply WittVector.ext
  rintro (_ | i)
  · rfl
  · rcases lt_trichotomy i w.length with hi | rfl | hi
    · simp [input, List.getElem?_append_left hi]
    · simp [input]
    · rw [input_padding _ (by simpa using hi), input_padding w hi.le]

variable [Fact p.Prime]

@[simp] theorem input_nil : input ([] : List (ZMod p)) = 1 := by
  ext i
  cases i with
  | zero => rw [input_zero, one_coeff_zero]
  | succ i => rw [input_padding _ (Nat.zero_le i), one_coeff_eq_of_pos _ _ _ (Nat.succ_pos i)]

/-- The response at the terminal coordinate of the normalized input. -/
def U (w : List (ZMod p)) : (ZMod p)[X] :=
  response (input w) X (w.length + 1)

/-- Current response. -/
abbrev A (w : List (ZMod p)) : (ZMod p)[X] := U w

/-- Change in response after appending a zero. -/
def B (w : List (ZMod p)) : (ZMod p)[X] := U (w ++ [0]) - A w

/-- First order, with infinity for the zero response. -/
def d (w : List (ZMod p)) : ℕ∞ := (A w).trailingDegree

/-- Second order, with infinity for zero change. -/
def e (w : List (ZMod p)) : ℕ∞ := (B w).trailingDegree

theorem d_eq_iff (w : List (ZMod p)) (n : ℕ) : d w = n ↔ HasOrder (A w) n := Iff.rfl

theorem e_eq_iff (w : List (ZMod p)) (n : ℕ) : e w = n ↔ HasOrder (B w) n := Iff.rfl

/-- The terminal input is zero, so the response is also the raw sum coordinate. -/
theorem U_eq_coeff (w : List (ZMod p)) :
    U w = (input w + teichmuller p X).coeff (w.length + 1) := by
  rw [U, response, input_padding w le_rfl, sub_zero]

/-- Both terms of the second response come from one Witt sum. -/
theorem B_eq_sub_coeff (w : List (ZMod p)) :
    B w = (input w + teichmuller p X).coeff (w.length + 2) -
      (input w + teichmuller p X).coeff (w.length + 1) := by
  rw [B, A, U_eq_coeff, U_eq_coeff, input_append_zero, List.length_append]
  rfl

/-- An arbitrary suffix may replace the terminal zero and the padding. Read
at the original index and subtract the digit there to recover the same response. -/
theorem response_append (w v : List (ZMod p)) :
    response (input (w ++ v)) X (w.length + 1) = U w := by
  apply response_congr
  rintro (_ | i) hi
  · rfl
  · simp [input, List.getElem?_append_left (Nat.lt_of_succ_lt_succ hi)]

end WittCarryAtlas.Witt
