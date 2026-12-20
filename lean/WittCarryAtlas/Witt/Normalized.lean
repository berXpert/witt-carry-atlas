import WittCarryAtlas.Witt.IntegralWord

/-! # Rational residuals of actual integral sums -/

noncomputable section

open Polynomial WittVector

namespace WittCarryAtlas.Witt

/-- Coefficient inclusion into rational polynomials. -/
def rational : ℤ[X] →+* ℚ[X] := mapRingHom (Int.castRingHom ℚ)

/-- Division by p^j occurs only after entering ℚ[X]. -/
def scaled (p j : ℕ) (f : ℤ[X]) : ℚ[X] := C ((p : ℚ) ^ j)⁻¹ * rational f

/-- F_j of the carry notes, allowing any integral polynomials. -/
def carryF (p j : ℕ) (b z : ℤ[X]) := scaled p j ((b + z) ^ (p ^ j) - b ^ (p ^ j))

/-- Original prefix expression with independently supplied digit and response lifts. -/
def residual (p n j : ℕ) (x u : ℕ → ℤ[X]) :=
  scaled p (n + j) (X ^ (p ^ (n + j))) -
    ∑ i ∈ Finset.range n, carryF p (n + j - i) (x i) (u i)

variable {p : ℕ} [hp : Fact p.Prime]

def normalized (y : WittVector p ℤ[X]) (j : ℕ) := scaled p j (ghostComponent j y)

theorem scaled_mul (j : ℕ) (f : ℤ[X]) :
    scaled p (j + 1) ((p : ℤ[X]) * f) = scaled p j f := by
  have h : (p : ℚ) ≠ 0 := by exact_mod_cast hp.out.ne_zero
  rw [scaled, scaled, map_mul, map_natCast, ← mul_assoc, ← map_natCast C,
    ← map_mul, pow_succ, mul_inv_rev, mul_comm (p : ℚ)⁻¹, mul_assoc, inv_mul_cancel₀ h, mul_one]

omit hp in
theorem scaled_sub (j : ℕ) (f g : ℤ[X]) :
    scaled p j (f - g) = scaled p j f - scaled p j g := by
  rw [scaled, scaled, scaled, map_sub, mul_sub]

theorem normalized_shift (y : WittVector p ℤ[X]) (j : ℕ) :
    normalized (y.shift 1) j =
      normalized y (j + 1) - scaled p (j + 1) (y.coeff 0 ^ (p ^ (j + 1))) := by
  rw [normalized, ← scaled_mul, ghost_shift, scaled_sub, normalized]

/-- The exact normalized recurrence, valid for every integral digit and suffix. -/
theorem normalized_advance (y : WittVector p ℤ[X]) (b : ℤ[X]) (j : ℕ) :
    normalized (row (advance y b)) j = normalized (row y) (j + 1) -
      carryF p (j + 1) b (y.coeff 0) + carryF p j b (y.coeff 0) := by
  have h (f g : ℤ[X]) : scaled p (j+1) (f + g) = scaled p (j+1) f + scaled p (j+1) g := by
    rw [scaled, scaled, scaled, map_add, mul_add]
  rw [normalized, ← scaled_mul, ghost_row_advance, h, scaled_sub, scaled_mul,
    add_comm (y.coeff 0) b]
  rfl

theorem normalized_zero (y : WittVector p ℤ[X]) :
    normalized y 0 = rational (y.coeff 0) := by
  simp [normalized, scaled, ghostComponent_apply]

theorem normalized_row_succ (y : WittVector p ℤ[X]) (j : ℕ) :
    normalized (row y) (j + 1) = normalized y (j + 1) - normalized y j := by
  rw [normalized, row, map_sub, ghostComponent_verschiebung, scaled_sub, scaled_mul]
  rfl

theorem normalized_row_one (y : WittVector p ℤ[X]) :
    normalized (row y) 1 = rational (y.coeff 1 - y.coeff 0) +
      scaled p 1 (y.coeff 0 ^ p) := by
  have h := normalized_shift y 0
  rw [normalized_zero, shift_coeff, pow_one] at h
  rw [normalized_row_succ, normalized_zero, eq_add_of_sub_eq h.symm, map_sub]
  abel

private theorem split_ghost (y : WittVector p ℤ[X]) (n j : ℕ) :
    normalized (y.shift n) j = normalized y (n+j) -
      ∑ i ∈ Finset.range n, scaled p (n+j-i) (y.coeff i ^ (p ^ (n+j-i))) := by
  induction n generalizing j with
  | zero =>
    have h : y.shift 0 = y := by ext i; simp [shift_coeff]
    simp [h]
  | succ n ih =>
    have h : y.shift (n+1) = (y.shift n).shift 1 := by
      ext i
      simp only [shift_coeff, Nat.add_assoc]
    rw [h, normalized_shift, ih, shift_coeff, Nat.add_zero, Finset.sum_range_succ,
      show n + 1 + j = n + (j + 1) by omega, Nat.add_sub_cancel_left, sub_add_eq_sub_sub]
    simp only [Nat.add_zero]

/-- Without padding the original residual computes the difference of two suffix ghosts. -/
theorem residual_eq_sub (x : WittVector p ℤ[X]) (n j : ℕ) :
    residual p n j x.coeff (response x X) =
      normalized ((x + teichmuller p X).shift n) j - normalized (x.shift n) j := by
  rw [split_ghost, split_ghost, sub_sub_sub_comm, ← Finset.sum_sub_distrib]
  have he : normalized (x + teichmuller p X) (n+j) - normalized x (n+j) =
      scaled p (n+j) (X ^ (p ^ (n+j))) := by
    rw [normalized, normalized, ← scaled_sub, map_add, ghostComponent_teichmuller,
      add_sub_cancel_left]
  rw [he, residual]
  congr 1
  apply Finset.sum_congr rfl
  intro i _
  rw [carryF, response, add_sub_cancel, scaled_sub]

theorem residual_head (x : WittVector p ℤ[X]) (n : ℕ) :
    residual p n 0 x.coeff (response x X) = rational (response x X n) := by
  rw [residual_eq_sub, normalized_zero, normalized_zero, shift_coeff, shift_coeff,
    Nat.add_zero, response, map_sub]

/-- On padded words R_j is exactly the normalized ghost of the suffix. -/
theorem residual_eq_suffix (w : List ℤ) (j : ℕ) :
    residual p (w.length+1) j (integralInput p w).coeff (response (integralInput p w) X) =
      normalized (integralSuffix p w) j := by
  have hz : (integralInput p w).shift (w.length+1) = 0 := by
    ext i
    rw [shift_coeff, zero_coeff, integral_padding _ _ (by omega)]
  rw [residual_eq_sub, hz]
  simp [integralSuffix, normalized, scaled]

/-- The initial rows f_{0,j}(X) - f_{1,j}(X), including j = 0. -/
theorem normalized_empty (j : ℕ) :
    normalized (row (integralSuffix p [])) j =
      (carryF p (j+1) 0 X - carryF p j 0 X) -
      (carryF p (j+1) 1 X - carryF p j 1 X) := by
  have hi : integralInput p [] = teichmuller p 1 := by
    apply WittVector.ext
    rintro (_ | i)
    · simp [integralInput]
    · rw [integral_padding _ _ (by simp), teichmuller_coeff_pos _ _ _ (Nat.succ_pos _)]
  have ht (i : ℕ) : normalized (teichmuller p (X : ℤ[X])) i = carryF p i 0 X := by
    have h := pow_ne_zero i hp.out.ne_zero
    rw [normalized, ghostComponent_teichmuller, carryF, zero_add, zero_pow h, sub_zero]
  rw [integralSuffix, hi, add_comm, List.length_nil]
  change normalized (row (advance (teichmuller p X) 1)) j = _
  rw [normalized_advance, teichmuller_coeff_zero, normalized_row_succ, ht, ht]
  abel

theorem normalized_append (w : List ℤ) (b : ℤ) (j : ℕ) :
    normalized (row (integralSuffix p (w ++ [b]))) j =
      normalized (row (integralSuffix p w)) (j+1) -
      carryF p (j+1) (C b) ((integralSuffix p w).coeff 0) +
      carryF p j (C b) ((integralSuffix p w).coeff 0) := by
  rw [integralSuffix_append, normalized_advance]

end WittCarryAtlas.Witt
