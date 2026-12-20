import WittCarryAtlas.Ternary.Difference
import WittCarryAtlas.Ternary.Recurrence
import Mathlib.Tactic.LinearCombination

/-! # Second response after a unit digit, without order assumptions -/

noncomputable section

open Polynomial WittVector

namespace WittCarryAtlas.Ternary

open Witt

section Coordinates

variable {R : Type*} [CommRing R]

private theorem ghost_two (y : WittVector 3 R) :
    ghostComponent 2 y = y.coeff 0 ^ 9 + 3 * y.coeff 1 ^ 3 + 9 * y.coeff 2 := by
  rw [ghostComponent_apply, aeval_wittPolynomial]
  norm_num [Finset.sum_range_succ]

/-- The second carry factors through the first. Cancel nine before
transporting the identity out of the characteristic-zero domain. -/
private theorem integral_two [IsDomain R] [CharZero R] (y : WittVector 3 R) (b : R) :
    let x := y.coeff 0
    let c := y.coeff 1
    let p := x * b * (x + b)
    (y + teichmuller 3 b).coeff 2 =
      y.coeff 2 + p * (c * (c - p) - (x ^ 2 + x * b + b ^ 2) ^ 3) := by
  have h := map_add (ghostComponent 2) y (teichmuller 3 b)
  rw [ghostComponent_teichmuller, ghost_two, ghost_two, add_coeff_zero, add_one_coord,
    teichmuller_coeff_zero, teichmuller_coeff_pos _ _ _ (by decide)] at h
  dsimp only
  apply mul_left_cancel₀ (show (9 : R) ≠ 0 by norm_num)
  linear_combination h

/-- A factored formula for any digit in any commutative coefficient ring. -/
theorem add_teichmuller_two (y : WittVector 3 R) (b : R) :
    let x := y.coeff 0
    let c := y.coeff 1
    let p := x * b * (x + b)
    (y + teichmuller 3 b).coeff 2 =
      y.coeff 2 + p * (c * (c - p) - (x ^ 2 + x * b + b ^ 2) ^ 3) := by
  let f := MvPolynomial.counit R
  obtain ⟨v, rfl⟩ := WittVector.map_surjective (p := 3) f (MvPolynomial.counit_surjective R) y
  obtain ⟨a, rfl⟩ := MvPolynomial.counit_surjective R b
  have h := congrArg f (integral_two v a)
  rw [← WittVector.map_coeff, map_add, map_teichmuller] at h
  simpa only [WittVector.map_coeff, map_sub, map_add, map_mul, map_pow] using h

private theorem unit_coords [CharP R 3] (y : WittVector 3 R) {b : R}
    (hb : b = 1 ∨ b = -1) :
    let x := y.coeff 0
    let j := y.coeff 1 - x
    let u := (y - verschiebung y).coeff 2
    (y + teichmuller 3 b).coeff 2 - (y + teichmuller 3 b).coeff 1 =
      u + b*x^4 + x^5 - x^7 - b*x^8 + b*x^2*j^2 - x^4*j := by
  dsimp only
  rw [sub_eq_iff_eq_add.mp (difference_coords y).2.2.symm, add_teichmuller_two,
    add_one_coord, teichmuller_coeff_zero, teichmuller_coeff_pos _ _ _ (by decide)]
  have h3 : (3 : R) = 0 := by simpa using CharP.cast_eq_zero R 3
  let x := y.coeff 0
  rcases hb with rfl | rfl
  · linear_combination -(x^7 + 3*x^6 + 5*x^5 + 5*x^4 + 3*x^3 + x^2) * h3
  · linear_combination -(x^7 - 3*x^6 + 5*x^5 - 5*x^4 + 3*x^3 - x^2) * h3

end Coordinates

/-- The unit update of B is a polynomial in just the first three difference coordinates. -/
theorem B_append_sign (z : List (ZMod 3)) {b : ZMod 3} (hb : IsSign b) :
    B (z ++ [b]) = auxC z + C b * A z ^ 4 + A z ^ 5 - A z ^ 7 - C b * A z ^ 8 +
      C b * A z ^ 2 * B z ^ 2 - A z ^ 4 * B z := by
  let s := input z + teichmuller 3 X
  let y := s.shift (z.length + 1)
  have h0 : y.coeff 0 = A z := (U_eq_coeff z).symm
  have h1 : y.coeff 1 - y.coeff 0 = B z := (B_eq_sub_coeff z).symm
  have hs : C b = 1 ∨ (C b : (ZMod 3)[X]) = -1 := by
    rcases hb with rfl | rfl
    · exact Or.inl (map_one C)
    · exact Or.inr (by rw [map_neg, map_one])
  have h := unit_coords y hs
  dsimp only at h
  rw [h1, h0] at h
  rw [B_eq_sub_coeff, input_append_digit, add_right_comm, List.length_append, List.length_cons, List.length_nil,
    coeff_add_verschiebung_iterate, coeff_add_verschiebung_iterate]
  exact h

/-- Independent recovery of the sibling identity by subtracting the unit updates. -/
theorem B_sibling_from_units (z : List (ZMod 3)) :
    B (z ++ [1]) - B (z ++ [2]) = A z ^ 8 - A z ^ 4 - A z ^ 2 * B z ^ 2 := by
  rw [show (2 : ZMod 3) = -1 by decide, B_append_sign z (Or.inl rfl),
    B_append_sign z (Or.inr rfl), map_neg, map_one]
  have h3 : (3 : (ZMod 3)[X]) = 0 := by simpa using CharP.cast_eq_zero (ZMod 3)[X] 3
  linear_combination (A z ^ 4 - A z ^ 8 + A z ^ 2 * B z ^ 2) * h3

/-- The error in approximating B by the cube of A. -/
def K (z : List (ZMod 3)) : (ZMod 3)[X] := B z - A z ^ 3

/-- On repeating a sign, the two fourth powers cancel identically. -/
theorem A_repeat_sign (z : List (ZMod 3)) {b : ZMod 3} (hb : IsSign b) :
    A (z ++ [b, b]) = auxC z - A z ^ 2 * K z - C b * B z ^ 2 -
      A z ^ 7 - C b * A z ^ 8 + C b * A z ^ 2 * B z ^ 2 - A z ^ 4 * B z := by
  rw [show z ++ [b, b] = (z ++ [b]) ++ [b] by simp, A, U_append_sign _ hb,
    A, U_append_sign z hb, B_append_sign z hb, K]
  have h2 : (C b : (ZMod 3)[X]) ^ 2 = 1 := by
    rw [← map_pow, sq_eq_one_iff.mpr hb, map_one]
  have h3 : (3 : (ZMod 3)[X]) = 0 := by simpa using CharP.cast_eq_zero (ZMod 3)[X] 3
  linear_combination (-C b * A z ^ 4 + 2 * B z * A z ^ 2) * h2 + B z * A z ^ 2 * h3

end WittCarryAtlas.Ternary
