import WittCarryAtlas.Witt.Experiment
import Mathlib.Tactic.Ring

/-! # The first ternary carry

Use the ghost equation at index 1 over integral polynomials, where 3 can be cancelled.
Naturality of the response then transports the identity to every ring.
-/

open Polynomial WittVector

namespace WittCarryAtlas.Ternary

open Witt

/-- Cancel 3 only in characteristic zero, before mapping the result to the target ring. -/
private theorem integral_carry {R : Type*} [CommRing R] [IsDomain R] [CharZero R] (a b : R) :
    response (teichmuller 3 a) b 1 = -(a ^ 2 * b) - a * b ^ 2 := by
  have h := map_add (ghostComponent 1) (teichmuller 3 a) (teichmuller 3 b)
  rw [ghostComponent_teichmuller, ghostComponent_teichmuller, ghostComponent_apply,
    wittPolynomial_one, map_add, map_mul, MvPolynomial.aeval_C, MvPolynomial.aeval_X,
    map_pow, MvPolynomial.aeval_X, add_coeff_zero, teichmuller_coeff_zero,
    teichmuller_coeff_zero] at h
  norm_num at h
  rw [response, teichmuller_coeff_pos _ _ _ (by decide), sub_zero]
  apply mul_left_cancel₀ (show (3 : R) ≠ 0 by norm_num)
  rw [eq_sub_of_add_eq h]
  ring

/-- Coordinate one of the 3-typical sum `[a] + [b]` over any commutative ring. -/
theorem teichmuller_carry {R : Type*} [CommRing R] (a b : R) :
    response (teichmuller 3 a) b 1 = -(a ^ 2 * b) - a * b ^ 2 := by
  have h := congrArg (MvPolynomial.counit R)
    (integral_carry (MvPolynomial.X a : MvPolynomial R ℤ) (MvPolynomial.X b))
  rw [map_response, map_teichmuller] at h
  simpa using h

/-- Universal first-coordinate change for the normalized 3-typical input. -/
theorem response_one {R : Type*} [CommRing R] (t : R) :
    response (1 : WittVector 3 R) t 1 = -t - t ^ 2 := by
  simpa using teichmuller_carry (1 : R) t

/-- The empty word reads coordinate one of the genuine sum `1 + [X]`. -/
theorem U_nil : U ([] : List (ZMod 3)) = -X - X ^ 2 := by
  rw [U, input_nil]
  exact response_one X

/-- The base case for the first order uses the finite order interface from milestone 01. -/
theorem d_nil : d ([] : List (ZMod 3)) = 1 := by
  have h : HasOrder (-X : (ZMod 3)[X]) 1 := by simp [HasOrder]
  have h₂ : HasOrder (X ^ 2 : (ZMod 3)[X]) 2 := trailingDegree_X_pow 2
  rw [d, A, U_nil]
  exact h.sub_of_ne h₂ (by decide)

end WittCarryAtlas.Ternary
