import WittCarryAtlas.Witt.LiftStability
import WittCarryAtlas.Ternary.Difference

/-! # Connecting the arbitrary digit update to ternary words -/

noncomputable section

open Polynomial WittVector

namespace WittCarryAtlas.Ternary

open Witt

theorem differenceRow_append (w : List (ZMod 3)) (b : ZMod 3) :
    differenceRow (w ++ [b]) = (differenceRow w).shift 1 +
      (teichmuller 3 (A w) + teichmuller 3 (C b)).shift 1 +
      teichmuller 3 (A w + C b) - teichmuller 3 (C b) := by
  unfold differenceRow
  rw [suffix_append]
  change row (advance _ _) = _
  rw [row_advance, shift_coeff, Nat.add_zero, A, U_eq_coeff]
  rfl

private theorem advance_head {R : Type*} [CommRing R] (y : WittVector 3 R) (b : R) :
    (advance y b).coeff 0 = (row y).coeff 1 - b * y.coeff 0 ^ 2 +
      (1-b^2) * y.coeff 0 := by
  rw [advance, shift_coeff, Nat.add_zero, add_one_coord, teichmuller_coeff_zero,
    teichmuller_coeff_pos _ _ _ (by decide)]
  have h : (row y).coeff 1 = _ := (difference_coords y).2.1
  rw [h]
  ring

/-- The index-zero normalized update is integral for arbitrary b. -/
theorem normalized_advance_zero (y : WittVector 3 ℤ[X]) (b : ℤ[X]) :
    normalized (row (advance y b)) 0 =
      rational ((row y).coeff 1 - b * y.coeff 0 ^ 2 + (1-b^2) * y.coeff 0) := by
  rw [normalized_zero, row_zero, advance_head]

/-- Changing the coefficient ring on the whole integral row gives the original row. -/
theorem reduce_row (w : List ℤ) :
    WittVector.map (reducePoly 3) (row (integralSuffix 3 w)) =
      differenceRow (List.map (Int.castRingHom (ZMod 3)) w) :=
  reduce_wordRow w

/-- For b=0 this reads A+B. For b²=1 it reads B-bA². -/
theorem U_from_row (w : List (ZMod 3)) (b : ZMod 3) :
    U (w ++ [b]) = B w - C b * A w ^ 2 + (1 - C b ^ 2) * A w := by
  let y := (input w + teichmuller 3 X).shift (w.length+1)
  have h : y.coeff 0 = A w := by rw [A, U_eq_coeff]; rfl
  have hb : (row y).coeff 1 = B w := (differenceRow_head w).2
  have he := congrArg (fun z : WittVector 3 (ZMod 3)[X] => z.coeff 0) (suffix_append w b)
  change ((_ + _ : WittVector 3 (ZMod 3)[X]).shift _).coeff 0 = (advance y (C b)).coeff 0 at he
  rw [shift_coeff, Nat.add_zero, ← U_eq_coeff, advance_head, h, hb] at he
  exact he

end WittCarryAtlas.Ternary
