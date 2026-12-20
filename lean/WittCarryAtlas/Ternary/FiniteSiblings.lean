import WittCarryAtlas.Witt.Nonvanishing
import WittCarryAtlas.Ternary.Siblings

/-! # Sibling separation without order hypotheses on the parent -/

open Polynomial

namespace WittCarryAtlas.Ternary

open Witt

variable (w : List (ZMod 3))

private theorem parent_pos : 0 < (A w).natTrailingDegree := by
  have h := (d_bounds w).1
  rw [d_eq_natTrailingDegree] at h
  exact ENat.coe_le_coe.mp (show (↑(1 : ℕ) : ℕ∞) ≤ _ from h)

/-- Exact order and initial coefficient for the two second responses. -/
theorem B_sibling_separation_word :
    let n := (A w).natTrailingDegree
    let m := (B w).natTrailingDegree
    let k := min (4 * n) (2 * n + 2 * m)
    let f := B (w ++ [1]) - B (w ++ [2])
    HasOrder f k ∧ f.coeff k = if n = m then 1 else -1 :=
  B_sibling_separation (d_eq_natTrailingDegree w) (e_eq_natTrailingDegree w) (parent_pos w)

/-- Exact order and initial coefficient for the repeated-sign difference. -/
theorem repeated_separation_word :
    let n := (A w).natTrailingDegree
    let m := (B w).natTrailingDegree
    let k := min (8 * n) (2 * m)
    let f := A (w ++ [1, 1]) - A (w ++ [2, 2])
    HasOrder f k ∧ f.coeff k = if m = 4 * n then -1 else 1 :=
  repeated_separation (d_eq_natTrailingDegree w) (e_eq_natTrailingDegree w) (parent_pos w)

end WittCarryAtlas.Ternary
