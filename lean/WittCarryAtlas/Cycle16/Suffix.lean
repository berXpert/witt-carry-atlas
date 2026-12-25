import WittCarryAtlas.Ternary.Recurrence
import Mathlib.Tactic.LinearCombination

open Polynomial
namespace WittCarryAtlas.Ternary
open Witt

theorem sum_three_children (w : List (ZMod 3)) :
    U (w ++ [0]) + U (w ++ [1]) + U (w ++ [-1]) = U w := by
  have h : (3 : (ZMod 3)[X]) = 0 := by
    exact_mod_cast (CharP.cast_eq_zero ((ZMod 3)[X]) 3)
  rw [U_append_zero, U_append_sign w (b := 1) (Or.inl rfl),
      U_append_sign w (b := -1) (Or.inr rfl), map_neg, map_one]
  change U w + B w + (B w - 1 * A w ^ 2) +
    (B w - -1 * A w ^ 2) = U w
  linear_combination B w * h

noncomputable def descendantSum : ℕ → List (ZMod 3) → (ZMod 3)[X]
  | 0, w => U w
  | n+1, w => descendantSum n (w ++ [0]) +
      descendantSum n (w ++ [1]) + descendantSum n (w ++ [-1])

theorem descendantSum_eq (n : ℕ) (w : List (ZMod 3)) :
    descendantSum n w = U w := by
  induction n generalizing w with
  | zero => rfl
  | succ n ih => simp only [descendantSum, ih, sum_three_children]

end WittCarryAtlas.Ternary
