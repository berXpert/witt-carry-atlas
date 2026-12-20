import WittCarryAtlas.Witt.LiftAgreement
import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination

/-! # Scalar divided differences in a formal variable

The carry recurrence subtracts this polynomial. Here signs refer to the
polynomial itself, before substituting any response.
-/

noncomputable section

open Polynomial Finset

namespace WittCarryAtlas.Ternary

open Witt

/-- D_r(b,X) = F_(r+1)(b,X) - F_r(b,X). -/
def scalarD (r : ℕ) (b : ℤ) : ℚ[X] :=
  carryF 3 (r+1) (C b) X - carryF 3 r (C b) X

/-- Product over 1 ≤ j < k, including the empty product at k = 1. -/
def scalarProduct (N k : ℕ) : ℚ :=
  ∏ j ∈ Ico 1 k, (1 - (N : ℚ) / j)

private theorem carryF_const (r : ℕ) (b : ℤ) :
    carryF 3 r (C b) X = C ((3 : ℚ) ^ r)⁻¹ *
      ((X + C (b : ℚ)) ^ (3 ^ r) - C ((b : ℚ) ^ (3 ^ r))) := by
  simp only [carryF, scaled, rational, coe_mapRingHom, Polynomial.map_sub, Polynomial.map_pow,
    Polynomial.map_add, Polynomial.map_X, map_C, Int.coe_castRingHom, map_pow, Nat.cast_ofNat]
  rw [add_comm]

theorem scalarD_zero_digit (r : ℕ) :
    scalarD r 0 = C ((3 : ℚ) ^ (r+1))⁻¹ * X ^ (3 ^ (r+1)) -
      C ((3 : ℚ) ^ r)⁻¹ * X ^ (3 ^ r) := by
  rw [scalarD, carryF_const, carryF_const]
  simp [zero_pow (show 3 ^ r ≠ 0 by positivity),
    zero_pow (show 3 ^ (r+1) ≠ 0 by positivity)]

theorem scalarD_constant (r : ℕ) (b : ℤ) : (scalarD r b).coeff 0 = 0 := by
  change Polynomial.constantCoeff (scalarD r b) = 0
  rw [scalarD, carryF_const, carryF_const]
  simp only [map_sub, map_mul, map_pow, map_add,
    show Polynomial.constantCoeff (X : ℚ[X]) = 0 by simp, zero_add, sub_self, mul_zero]

variable {b : ℤ}

theorem scalarD_initial (hb : b = 1 ∨ b = -1) :
    scalarD 0 b = C (b : ℚ) * X ^ 2 + C (1 / 3 : ℚ) * X ^ 3 := by
  have h : (3 : ℚ[X]) * C (3 : ℚ)⁻¹ = 1 := by
    rw [show (3 : ℚ[X]) = C 3 by rw [map_ofNat], ← map_mul]
    norm_num
  rw [scalarD, carryF_const, carryF_const, one_div]
  rcases hb with rfl | rfl <;>
    simp only [Int.cast_one, Int.cast_neg, map_one, map_neg, pow_zero, pow_one, inv_one,
      one_mul, Nat.zero_add, one_pow, map_pow] <;>
    first | linear_combination (X + X^2) * h | linear_combination (X - X^2) * h

private theorem choose_step (n k : ℕ) :
    (n.choose (k+1) : ℚ) * (k+1) =
      (n.choose k : ℚ) * ((n : ℚ) - k) := by
  have h := Nat.add_one_mul_choose_eq n k
  rw [Nat.choose_succ_succ] at h
  have h' := congrArg (Nat.cast : ℕ → ℚ) h
  push_cast at h'
  linear_combination -h'

/-- The recurrence avoids factorial division and holds even beyond N. -/
theorem scalarProduct_eq {N k : ℕ} (hN : 0 < N) (hk : 0 < k) :
    scalarProduct N k = (-1 : ℚ) ^ (k-1) * ((N-1).choose (k-1) : ℚ) := by
  obtain _ | n := N
  · omega
  obtain _ | i := k
  · omega
  simp only [Nat.succ_sub_one, scalarProduct]
  induction i with
  | zero => simp
  | succ i ih =>
    rw [prod_Ico_succ_top (by omega), ih (by omega), pow_succ]
    push_cast
    field_simp
    linear_combination choose_step n i

@[simp] theorem scalarProduct_one (N : ℕ) : scalarProduct N 1 = 1 := by
  simp [scalarProduct]

theorem scalarProduct_zero {N k : ℕ} (hN : 0 < N) (hk : N < k) :
    scalarProduct N k = 0 := by
  rw [scalarProduct_eq hN (by omega), Nat.choose_eq_zero_of_lt (by omega : N-1 < k-1)]
  simp

private theorem normalize_choose {N k : ℕ} (ho : Odd N) (hk : 0 < k)
    (hb : b = 1 ∨ b = -1) :
    (N : ℚ)⁻¹ * ((b : ℚ) ^ (N-k) * N.choose k) =
      (b : ℚ) ^ (k-1) / k * (N-1).choose (k-1) := by
  have hodd := Nat.odd_iff.mp ho
  by_cases h : k ≤ N
  · have he : (b : ℚ) ^ (N-k) = (b : ℚ) ^ (k-1) := by
      rcases hb with rfl | rfl
      · simp
      · push_cast
        exact neg_one_pow_congr (by simp only [Nat.even_iff]; omega)
    have hc := Nat.add_one_mul_choose_eq (N-1) (k-1)
    rw [Nat.sub_add_cancel (by omega : 1 ≤ N), Nat.sub_add_cancel hk] at hc
    have hc' := congrArg (Nat.cast : ℕ → ℚ) hc
    push_cast at hc'
    have hn : 0 < N := by omega
    rw [he]
    field_simp
    linear_combination -((b : ℚ) ^ (k-1)) * hc'
  · rw [Nat.choose_eq_zero_of_lt (by omega : N < k),
      Nat.choose_eq_zero_of_lt (by omega : N-1 < k-1)]
    simp

theorem carryF_coeff_sign (hb : b = 1 ∨ b = -1) (r : ℕ) {k : ℕ} (hk : 0 < k) :
    (carryF 3 r (C b) X).coeff k =
      (b : ℚ) ^ (k-1) / k * (3^r-1).choose (k-1) := by
  rw [carryF_const, coeff_C_mul, coeff_sub, coeff_X_add_C_pow, coeff_C,
    if_neg hk.ne', sub_zero]
  simpa only [Nat.cast_pow, Nat.cast_ofNat] using
    normalize_choose (N := 3^r) (show Odd (3 : ℕ) by decide).pow hk hb

theorem scalarD_coeff_choose (hb : b = 1 ∨ b = -1) (r : ℕ) {k : ℕ} (hk : 0 < k) :
    (scalarD r b).coeff k = (b : ℚ) ^ (k-1) / k *
      (((3^(r+1)-1).choose (k-1) : ℚ) - (3^r-1).choose (k-1)) := by
  rw [scalarD, coeff_sub, carryF_coeff_sign hb _ hk, carryF_coeff_sign hb _ hk, mul_sub]

theorem scalarD_coeff_product (hb : b = 1 ∨ b = -1) (r : ℕ) {k : ℕ} (hk : 0 < k) :
    (scalarD r b).coeff k = (-(b : ℚ)) ^ (k-1) / k *
      (scalarProduct (3^(r+1)) k - scalarProduct (3^r) k) := by
  rw [scalarD_coeff_choose hb r hk, scalarProduct_eq (by positivity) hk,
    scalarProduct_eq (by positivity) hk, neg_eq_neg_one_mul, mul_pow, ← mul_sub,
    mul_div_assoc, ← mul_assoc]
  have h : ((-1 : ℚ) ^ (k-1)) ^ 2 = 1 := by rw [← pow_mul, Nat.mul_comm, pow_mul]; norm_num
  linear_combination -((b : ℚ) ^ (k-1) / k *
    (((3^(r+1)-1).choose (k-1) : ℚ) - (3^r-1).choose (k-1))) * h

theorem scalarD_above (hb : b = 1 ∨ b = -1) {r k : ℕ} (h : 3^(r+1) < k) :
    (scalarD r b).coeff k = 0 := by
  have hl : 3^r < k := lt_trans (Nat.pow_lt_pow_right (by decide : 1 < 3)
    (Nat.lt_succ_self r)) h
  rw [scalarD_coeff_product hb r (lt_of_le_of_lt (Nat.zero_le _) hl), scalarProduct_zero (by positivity) h,
    scalarProduct_zero (by positivity) hl, sub_zero, mul_zero]

theorem scalarD_linear (hb : b = 1 ∨ b = -1) (r : ℕ) : (scalarD r b).coeff 1 = 0 := by
  simp [scalarD_coeff_choose hb r (by decide : 0 < 1)]

end WittCarryAtlas.Ternary
