import WittCarryAtlas.Ternary.Empty
import WittCarryAtlas.Witt.ZeroBranch

/-! # The difference row of a shifted Witt sum

Take the Witt difference y − V(y) of the entire suffix y. Its coordinates
are integral, even though the corresponding normalized ghosts can have
denominators. The first three coordinates are A, B and the auxiliary C.
-/

noncomputable section

open Polynomial WittVector

namespace WittCarryAtlas.Ternary

open Witt

variable {R : Type*} [CommRing R]

/-- Carry into index one for two arbitrary 3-typical vectors. -/
theorem add_one_coord (x y : WittVector 3 R) :
    (x + y).coeff 1 = x.coeff 1 + y.coeff 1 -
      x.coeff 0 * y.coeff 0 * (x.coeff 0 + y.coeff 0) := by
  have h := coeff_add_of_zero_below (x + init 1 y) (tail 1 y) (n := 1)
    (fun i hi => by simp [tail, select, not_le.mpr hi])
  have hi : init 1 y = teichmuller 3 (y.coeff 0) := by
    ext i
    cases i with
    | zero => simp [init, select]
    | succ i => simp [init, select, teichmuller_coeff_pos _ _ _ (Nat.succ_pos i)]
  rw [add_assoc, init_add_tail, hi, show (tail 1 y).coeff 1 = y.coeff 1 by simp [tail, select]] at h
  have ht : response x (y.coeff 0) 1 =
      response (teichmuller 3 (x.coeff 0)) (y.coeff 0) 1 := by
    apply response_congr
    intro i hi'
    obtain rfl : i = 0 := by omega
    rfl
  rw [teichmuller_carry, response] at ht
  rw [h, sub_eq_iff_eq_add.mp ht]
  ring

/-- Before normalization the difference row subtracts three times the
previous ghost. This identity also holds over integral lifts. -/
theorem difference_ghost (y : WittVector 3 R) (j : ℕ) :
    ghostComponent (j + 1) (y - verschiebung y) =
      ghostComponent (j + 1) y - 3 * ghostComponent j y := by
  rw [map_sub, ghostComponent_verschiebung]
  norm_num

/-- Integral form of the normalized second residual. Division by nine
is unnecessary, including when reducing from an integral lift. -/
theorem difference_ghost_two (y : WittVector 3 R) :
    let z := y - verschiebung y
    ghostComponent 2 y - 3 * ghostComponent 1 y =
      z.coeff 0 ^ 9 + 3 * z.coeff 1 ^ 3 + 9 * z.coeff 2 := by
  intro z
  rw [← difference_ghost y 1]
  change ghostComponent 2 z = _
  rw [ghostComponent_apply, aeval_wittPolynomial]
  norm_num [Finset.sum_range_succ]

/-- The coordinate differences of y are read by adding V(y) back to the
Witt difference. No division or characteristic hypothesis is needed. -/
theorem difference_coords (y : WittVector 3 R) :
    (y - verschiebung y).coeff 0 = y.coeff 0 ∧
    (y - verschiebung y).coeff 1 = y.coeff 1 - y.coeff 0 ∧
    y.coeff 2 - y.coeff 1 = (y - verschiebung y).coeff 2 -
      y.coeff 0 * (y.coeff 1 - y.coeff 0) * y.coeff 1 := by
  let z := y - verschiebung y
  have hz : z + verschiebung y = y := sub_add_cancel _ _
  have h0 := congrArg (fun x : WittVector 3 R => x.coeff 0) hz
  change (z + verschiebung y).coeff 0 = y.coeff 0 at h0
  rw [add_coeff_zero, verschiebung_coeff_zero, add_zero] at h0
  have h1 := coeff_add_verschiebung_iterate z y 1 0
  have h2 := coeff_add_verschiebung_iterate z y 1 1
  rw [Function.iterate_one, hz, add_coeff_zero, shift_coeff] at h1
  rw [Function.iterate_one, hz, add_one_coord, shift_coeff, shift_coeff] at h2
  have hb : z.coeff 1 = y.coeff 1 - y.coeff 0 := eq_sub_of_add_eq h1.symm
  refine ⟨h0, hb, ?_⟩
  change y.coeff 2 = z.coeff 2 + y.coeff 1 -
    z.coeff 1 * y.coeff 0 * (z.coeff 1 + y.coeff 0) at h2
  rw [hb] at h2
  rw [h2]
  ring

/-- For unrestricted Witt suffixes the first three difference coordinates
can be prescribed independently. No reachability by a word is asserted. -/
theorem prescribe_difference (a b c : R) :
    ∃ y : WittVector 3 R, (y - verschiebung y).coeff 0 = a ∧
      (y - verschiebung y).coeff 1 = b ∧ (y - verschiebung y).coeff 2 = c := by
  let y := WittVector.mk 3 (fun
    | 0 => a
    | 1 => a + b
    | 2 => a + b + c - a * b * (a + b)
    | _ => 0)
  obtain ⟨h0, h1, h2⟩ := difference_coords y
  refine ⟨y, h0, h1.trans ?_, ?_⟩
  · exact add_sub_cancel_left a b
  · rw [← sub_left_inj (a := a * b * (a + b))]
    change (a + b + c - a * b * (a + b)) - (a + b) =
      (y - verschiebung y).coeff 2 - a * (a + b - a) * (a + b) at h2
    rw [add_sub_cancel_left] at h2
    rw [← h2]
    ring

/-- The difference row starts at the terminal coordinate of the padded word. -/
def differenceRow (w : List (ZMod 3)) : WittVector 3 (ZMod 3)[X] :=
  let y := (input w + teichmuller 3 X).shift (w.length + 1)
  y - verschiebung y

/-- Auxiliary coordinate C. The name avoids shadowing Polynomial.C. -/
def auxC (w : List (ZMod 3)) : (ZMod 3)[X] := (differenceRow w).coeff 2

theorem differenceRow_head (w : List (ZMod 3)) :
    (differenceRow w).coeff 0 = A w ∧ (differenceRow w).coeff 1 = B w := by
  have h := difference_coords ((input w + teichmuller 3 X).shift (w.length + 1))
  exact ⟨h.1.trans (U_eq_coeff w).symm, h.2.1.trans (B_eq_sub_coeff w).symm⟩

theorem B_append_zero (w : List (ZMod 3)) :
    B (w ++ [0]) = auxC w - A w * B w * (A w + B w) := by
  have h := (difference_coords ((input w + teichmuller 3 X).shift (w.length + 1))).2.2
  rw [B_eq_sub_coeff, input_append_zero, List.length_append, ← U_append_zero, A,
    U_eq_coeff, U_eq_coeff, input_append_zero, List.length_append, B_eq_sub_coeff]
  exact h

end WittCarryAtlas.Ternary
