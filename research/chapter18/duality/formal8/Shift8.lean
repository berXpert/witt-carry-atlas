import Mathlib.Algebra.Field.ZMod
import Mathlib.Algebra.Polynomial.Expand
import Mathlib.Algebra.Polynomial.Div
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

noncomputable section
namespace Shift8
open Polynomial
local notation "K" => ZMod 3
local notation "P" => Polynomial (ZMod 3)
variable {U V : P} {I w : ℕ}

theorem coeffMul (a b : P) :
    (a*b).coeff 1 = a.coeff 0 * b.coeff 1 + a.coeff 1 * b.coeff 0 := by
  have e : Finset.antidiagonal (1 : ℕ) = {(0,1),(1,0)} := by decide
  rw [coeff_mul,e]
  simp

theorem coeffPow (h : U.coeff 0 = 1) (r : ℕ) :
    (U^r).coeff 0 = 1 ∧ (U^r).coeff 1 = r * U.coeff 1 := by
  induction r with
  | zero => simp [coeff_one]
  | succ r ih =>
    rw [pow_succ, coeffMul, ih.1, ih.2, h, Nat.cast_succ]
    constructor
    · change constantCoeff (U^r*U) = 1
      rw [map_mul]
      exact (congrArg₂ (· * ·) ih.1 h).trans (one_mul _)
    · ring

theorem compHead (h : U.coeff 0 = 1) (v : V.coeff 0 = 1) :
    (V.comp (X*U)).coeff 0 = 1 ∧ (V.comp (X*U)).coeff 1 = V.coeff 1 := by
  have hd : X^2 ∣ V-(1+C (V.coeff 1)*X) := by
    apply X_pow_dvd_iff.mpr
    intro i hi
    rcases (show i = 0 ∨ i = 1 by omega) with rfl|rfl <;> simp [v,coeff_one]
  obtain ⟨q,hq⟩ := hd
  have e : V.comp (X*U) = 1+C (V.coeff 1)*(X*U) + X^2*(U^2*q.comp (X*U)) := by
    conv => lhs; rw [sub_eq_iff_eq_add.mp hq]
    rw [add_comp, add_comp, one_comp, mul_comp, mul_comp, C_comp, X_comp, X_pow_comp,
      mul_pow, mul_assoc, add_comm]
  rw [e]
  simp [coeff_X_pow_mul', h, coeff_C_mul, coeff_one]

structure Normal (I w : ℕ) (U V : P) : Prop where
  unitU : U.coeff 0 = 1
  unitV : V.coeff 0 = 1
  invertible : (I : K) ≠ 0
  length : 2 ≤ w
  exactJet : X^w ∣ U^I * V.comp (X*U) - 1

theorem inverseLinear (h : Normal I w U V) :
    U.coeff 1 = -V.coeff 1 / I := by
  have e := X_pow_dvd_iff.mp h.exactJet 1 h.length
  obtain ⟨a,b⟩ := compHead h.unitU h.unitV
  obtain ⟨c,d⟩ := coeffPow h.unitU I
  rw [coeff_sub, coeffMul, a,b,c,d, one_mul, mul_one, coeff_one, if_neg (by decide),
    sub_zero, add_comm] at e
  rw [eq_div_iff h.invertible, mul_comm]
  exact eq_neg_of_add_eq_zero_left e

theorem expanded (b : ℕ) (p : P) : expand K (3^b) p = p^(3^b) := by
  have cube (x : P) : expand K 3 x = x^3 := by
    rw [← map_frobenius_expand 3]
    ext i
    rw [coeff_map,frobenius_def]
    exact (show ∀ a : K, a = a^3 by decide) _
  induction b with
  | zero => simp
  | succ b ih =>
    rw [pow_succ', expand_mul, cube, ih, Nat.mul_comm 3, pow_mul]

theorem shiftUnit (h : Normal I w U V) (j t : ℕ) (ht : t < 1458) :
    (U^(j*729)).coeff t =
      if t = 0 then 1 else if t = 729 then j * (-V.coeff 1 / I) else 0 := by
  rw [pow_mul, ← show expand K 729 (U^j) = (U^j)^729 from expanded 6 (U^j),
    coeff_expand (by decide : 0 < 729)]
  by_cases e : 729 ∣ t
  · rw [if_pos e]
    rcases (show t = 0 ∨ t = 729 by omega) with rfl|rfl
    · simpa using (coeffPow h.unitU j).1
    · simpa [inverseLinear h] using (coeffPow h.unitU j).2
  · rw [if_neg e,if_neg (by omega : t ≠ 0),if_neg (by omega : t ≠ 729)]

def aligned (R V : P) (a ρ : K) (I D : ℕ) :=
  R - C (ρ*a) * X^D * (X^I * V)

theorem restore (h : Normal I w U V) (a ρ : K) (R : P) (D t : ℕ) (ht : t < w) :
    (R.comp (X*U)).coeff (t+(I+D)) =
      ((aligned R V a ρ I D).comp (X*U)).coeff (t+(I+D)) +
        (ρ*a) * (U^D).coeff t := by
  have e : X^w ∣ U^D * (U^I * V.comp (X*U)) - U^D := by
    simpa [mul_sub] using dvd_mul_of_dvd_right h.exactJet (U^D)
  have he := X_pow_dvd_iff.mp e t ht
  rw [coeff_sub, sub_eq_zero] at he
  have eq : (C (ρ*a) * X^D * (X^I * V)).comp (X*U) =
      C (ρ*a) * (X^(I+D) * (U^D * (U^I * V.comp (X*U)))) := by
    rw [mul_comp, mul_comp, C_comp, X_pow_comp, mul_comp, X_pow_comp,
      mul_pow, mul_pow, pow_add]
    ring
  rw [aligned, sub_comp, eq, coeff_sub, coeff_C_mul, coeff_X_pow_mul, he, sub_add_cancel]

theorem correction (h : Normal I w U V) (a ρ : K) (R : P) (D j t : ℕ)
    (hd : D = j*729) (ht : t < w) (hw : w ≤ 1458) :
    (R.comp (X*U)).coeff (t+(I+D)) =
      ((aligned R V a ρ I D).comp (X*U)).coeff (t+(I+D)) +
        (if t = 0 then ρ*a else if t = 729 then -(ρ*a*j*V.coeff 1)/I else 0) := by
  rw [restore h a ρ R D t ht, hd, shiftUnit h j t (lt_of_lt_of_le ht hw)]
  split
  · rw [mul_one]
  · split
    · rw [div_eq_mul_inv, div_eq_mul_inv]
      ring
    · rw [mul_zero]

theorem liftedInv (inv : ℕ) (hinv : (I * inv) % 729 = 1) : (I : K)*inv = 1 := by
  have h : I * inv = 1 + 729 * (I * inv / 729) := by omega
  rw [← Nat.cast_mul, h, Nat.cast_add, Nat.cast_mul,
    show ((729 : ℕ) : K) = 0 by decide, zero_mul, add_zero, Nat.cast_one]

theorem d7 (h : Normal I w U V) (a ρ : K) (R : P) (D t inv : ℕ)
    (hd : D = 10*6561+4374 ∨ D = 10*6561+2916)
    (ht : t < w) (hw : w ≤ 1458) (hinv : (I*inv)%729 = 1) :
    (R.comp (X*U)).coeff (t+(I+D)) =
      ((aligned R V a ρ I D).comp (X*U)).coeff (t+(I+D)) +
        (if t = 0 then ρ*a else
          if D = 10*6561+2916 ∧ t = 729 then -(ρ*a*V.coeff 1*inv) else 0) := by
  rcases hd with e|e
  · have hz : D ≠ 10*6561+2916 := by omega
    rw [correction h a ρ R D 96 t (by omega) ht hw, show ((96 : ℕ) : K) = 0 by decide]
    simp [hz]
  · have hv : (inv : K) = (I : K)⁻¹ := by
      apply mul_left_cancel₀ h.invertible
      rw [liftedInv inv hinv, mul_inv_cancel₀ h.invertible]
    rw [correction h a ρ R D 94 t (by omega) ht hw, show ((94 : ℕ) : K) = 1 by decide]
    simp only [e, true_and, mul_one, hv, div_eq_mul_inv, neg_mul]

theorem cubeInvisible (q U : P) {D k : ℕ} (hd : 3 ∣ D) (hk : ¬3 ∣ k) :
    ((X^D * q^3).comp (X*U)).coeff k = 0 := by
  obtain ⟨j,rfl⟩ := hd
  have he : expand K 3 ((X^j*q).comp (X*U)) = ((X^j*q).comp (X*U))^3 := expanded 1 _
  rw [Nat.mul_comm, pow_mul, ← mul_pow, pow_comp, ← he, coeff_expand (by decide : 0 < 3), if_neg hk]

end Shift8

#print axioms Shift8.coeffMul
#print axioms Shift8.coeffPow
#print axioms Shift8.compHead
#print axioms Shift8.inverseLinear
#print axioms Shift8.expanded
#print axioms Shift8.shiftUnit
#print axioms Shift8.restore
#print axioms Shift8.correction
#print axioms Shift8.liftedInv
#print axioms Shift8.d7
#print axioms Shift8.cubeInvisible
