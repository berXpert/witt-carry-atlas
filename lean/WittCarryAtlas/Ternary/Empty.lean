import WittCarryAtlas.Witt.Experiment
import Mathlib.Tactic.Ring

/-! # The first ternary carry

Use the first ghost equation over ℤ[X], where 3 can be cancelled.
Naturality of the response then transports the identity to every ring.
-/

open Polynomial WittVector

namespace WittCarryAtlas.Ternary

open Witt

private theorem integral_response :
    response (1 : WittVector 3 ℤ[X]) X 1 = -X - X ^ 2 := by
  have h := map_add (ghostComponent 1) (1 : WittVector 3 ℤ[X]) (teichmuller 3 X)
  rw [map_one, ghostComponent_teichmuller, ghostComponent_apply, wittPolynomial_one,
    map_add, map_mul, MvPolynomial.aeval_C, MvPolynomial.aeval_X, map_pow,
    MvPolynomial.aeval_X, add_coeff_zero, one_coeff_zero, teichmuller_coeff_zero] at h
  norm_num at h
  rw [response, one_coeff_eq_of_pos _ _ _ (by decide), sub_zero]
  apply mul_left_cancel₀ (show (3 : ℤ[X]) ≠ 0 by norm_num)
  rw [eq_sub_of_add_eq h]
  ring

/-- Universal first-coordinate change for the normalized 3-typical input. -/
theorem response_one {R : Type*} [CommRing R] (t : R) :
    response (1 : WittVector 3 R) t 1 = -t - t ^ 2 := by
  have h := congrArg (aeval t : ℤ[X] →ₐ[ℤ] R) integral_response
  change (aeval t : ℤ[X] →ₐ[ℤ] R).toRingHom _ = _ at h
  rw [map_response, map_one] at h
  simpa using h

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
