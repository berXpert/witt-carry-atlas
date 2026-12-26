import WittCarryAtlas.Witt.Append
import Mathlib.Tactic.LinearCombination

/-! Last-bit differences of the genuine binary response. -/
open Polynomial WittVector
namespace WittCarryAtlas.Bit16
open Witt

private theorem integral_carry {R : Type*} [CommRing R] [IsDomain R] [CharZero R] (a b : R) :
    response (teichmuller 2 a) b 1 = -(a * b) := by
  have h := map_add (ghostComponent 1) (teichmuller 2 a) (teichmuller 2 b)
  rw [ghostComponent_teichmuller, ghostComponent_teichmuller, ghostComponent_apply,
    wittPolynomial_one, map_add, map_mul, MvPolynomial.aeval_C, MvPolynomial.aeval_X,
    map_pow, MvPolynomial.aeval_X, add_coeff_zero, teichmuller_coeff_zero,
    teichmuller_coeff_zero] at h
  norm_num at h
  rw [response, teichmuller_coeff_pos _ _ _ (by decide), sub_zero]
  apply mul_left_cancel₀ (show (2 : R) ≠ 0 by norm_num)
  rw [eq_sub_of_add_eq h]
  ring

theorem carry {R : Type*} [CommRing R] (a b : R) :
    response (teichmuller 2 a) b 1 = -(a * b) := by
  have h := congrArg (MvPolynomial.counit R)
    (integral_carry (MvPolynomial.X a : MvPolynomial R ℤ) (MvPolynomial.X b))
  rw [map_response, map_teichmuller] at h
  simpa using h

abbrev Bit := ZMod 2

theorem flip (w : List Bit) : A (w ++ [1]) + A (w ++ [0]) = A w := by
  rw [show A (w ++ [1]) = _ from U_append_digit w 1,carry,map_one,mul_one]
  change U (w ++ [0]) + -A w + U (w ++ [0]) = A w
  have h : (2 : Bit[X]) = 0 := by exact_mod_cast (CharP.cast_eq_zero Bit[X] 2)
  linear_combination (U (w ++ [0]) - A w)*h

theorem flip_coeff (w : List Bit) (d : ℕ) :
    (A (w ++ [1])).coeff d + (A (w ++ [0])).coeff d = (A w).coeff d := by
  rw [← coeff_add,flip]

end WittCarryAtlas.Bit16
