import WittCarryAtlas.High16.RootCases
import Mathlib.Algebra.Polynomial.Derivative

/-! A necessary condition on the support of two-unit matches. -/
noncomputable section
namespace WittCarryAtlas.High16
open Polynomial Witt
open Ternary hiding P Van
open Transport (Van P)
local notation "𝔽" => ZMod 3
variable {s e z r f g : P} {b : 𝔽} {x k n m : ℕ}

theorem derivative_bound (h : Van n f) : Van (n-1) (derivative f) := by
  apply le_order_iff.mpr
  intro i hi
  rw [coeff_derivative,le_order_iff.mp h _ (by omega),zero_mul]

theorem cancel_order (hf : HasOrder f m) (h : Van (m+n) (f*g)) : Van n g := by
  unfold Van at h ⊢
  rw [trailingDegree_mul,show f.trailingDegree = ↑m from hf,
    ENat.coe_add,ENat.add_le_add_iff_left (ENat.coe_ne_top _)] at h
  exact h

private theorem constant_order (hb : b ≠ 0) : HasOrder (C b : P) 0 := by
  rw [HasOrder,trailingDegree_C hb]; rfl

/-- Eliminate the derivative of s² from the two congruences.
The factor multiplying e' has order 6x because e starts later. -/
theorem matched_derivatives (hp : 0 < x) (hs : HasOrder s (3*x)) (he : HasOrder e k)
    (hk : 15*x ≤ 2*k) (hb : b ≠ 0) (hr : derivative r = 0)
    (hc : Van (8*x) (e + C b*s^2 - z^3)) (hd : Van (15*x) (s^2*e-r)) :
    Van (9*x-1) (derivative e) ∧ Van (5*x-1) (derivative s) := by
  have hu := derivative_bound hc
  rw [map_sub,map_add,derivative_C_mul,derivative_pow z,
    show (↑(3:ℕ):𝔽) = 0 by decide,map_zero,zero_mul,zero_mul,sub_zero] at hu
  have hv := derivative_bound hd
  rw [map_sub,hr,sub_zero,derivative_mul] at hv
  have ve : Van k e := he.ge
  have hw : Van (15*x-1) ((C b*s^2-e)*derivative e) := by
    convert (hv.scale (C b)).sub ((ve.mul hu).lower (by omega)) using 1
    ring
  have hm : HasOrder (C b*s^2-e) (6*x) := by
    have ho := ((constant_order hb).mul hs.sq).sub_of_ne he (by omega)
    rwa [show min (0 + 2*(3*x)) k = 6*x by omega] at ho
  have hde : Van (9*x-1) (derivative e) := cancel_order hm (hw.lower (by omega))
  have ht := hu.sub (hde.lower (by omega))
  rw [add_sub_cancel_left,derivative_pow,show (↑(2:ℕ):𝔽) = -1 by decide,
    show 2-1 = (1:ℕ) by decide,pow_one,map_neg,map_one,neg_one_mul,neg_mul,mul_neg,
    ← mul_assoc] at ht
  have hq : Van (8*x-1) ((C b*s)*derivative s) := by
    unfold Van at ht
    rwa [trailingDegree_neg] at ht
  exact ⟨hde,cancel_order ((constant_order hb).mul hs) (hq.lower (by omega))⟩

theorem cube_support (hv : Van (n-1) (derivative f)) {i : ℕ}
    (hi : i < n) (hc : f.coeff i ≠ 0) : 3 ∣ i := by
  cases i with
  | zero => exact dvd_zero _
  | succ i =>
    have he := le_order_iff.mp hv i (by omega)
    rw [coeff_derivative,mul_eq_zero,← Nat.cast_succ] at he
    exact (CharP.cast_eq_zero_iff 𝔽 3 _).mp (he.resolve_left hc)

end WittCarryAtlas.High16
