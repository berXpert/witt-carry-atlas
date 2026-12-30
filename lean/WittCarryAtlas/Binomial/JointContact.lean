import Mathlib.RingTheory.PowerSeries.Substitution
import Mathlib.RingTheory.PowerSeries.Derivative
import Mathlib.RingTheory.PowerSeries.Order
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-! # KJ1: joint differential contact under a single parameter change -/
noncomputable section
namespace WittCarryAtlas.Binomial.JointContact

section Algebra
variable {R : Type*} [CommRing R]

/-- The homogeneous form on the three derivative inputs. -/
def N (h e a : R) : R := h * a ^ 5 + e ^ 6

theorem cleared (h e a : R) :
    h ^ 6 * a ^ 5 + h ^ 5 * e ^ 6 = h ^ 5 * N h e a := by
  unfold N
  ring

theorem homogeneity (h e a u : R) :
    N (h*u) (e*u) (a*u) = N h e a * u ^ 6 := by
  unfold N
  ring
end Algebra

variable {K : Type*} [Field K]
open PowerSeries

def contact (H E A : K⟦X⟧) : K⟦X⟧ :=
  N (derivative K H) (derivative K E) (derivative K A)

variable {φ : K⟦X⟧}

theorem transport (hφ : HasSubst φ) (H E A : K⟦X⟧) :
    contact (H.subst φ) (E.subst φ) (A.subst φ) =
      (contact H E A).subst φ * (derivative K φ)^6 := by
  unfold contact
  rw [derivative_subst K hφ, derivative_subst K hφ, derivative_subst K hφ, homogeneity]
  simp only [N, subst_add hφ, subst_mul hφ, subst_pow hφ]

theorem order_mul_unit (f u : K⟦X⟧) (hu : IsUnit u) :
    (f*u).order = f.order := by
  rw [order_mul, order_zero_of_unit hu, add_zero]

lemma origin (h₀ : φ.constantCoeff = 0) (f : K⟦X⟧) :
    constantCoeff (f.subst φ) = f.constantCoeff := by
  rw [← coeff_zero_eq_constantCoeff_apply, coeff_subst' (.of_constantCoeff_zero' h₀),
    finsum_eq_single _ 0]
  · simp [coeff_zero_eq_constantCoeff_apply]
  · intro i hi
    simp [coeff_zero_eq_constantCoeff_apply, h₀, zero_pow hi]

lemma tangent (φ : K⟦X⟧) : constantCoeff (derivative K φ) = coeff 1 φ := by
  rw [← coeff_zero_eq_constantCoeff_apply, coeff_derivative]
  simp

lemma factor {f : K⟦X⟧} {n : ℕ} (hf : f.order = n) :
    ∃ u : K⟦X⟧, f = X^n * u ∧ u.constantCoeff = coeff n f := by
  refine ⟨f.divXPowOrder, ?_, ?_⟩
  · simpa [hf] using (X_pow_order_mul_divXPowOrder (f := f)).symm
  · simp [constantCoeff_divXPowOrder, hf]

/-- A differential of weight w. Weight zero includes scalar substitution. -/
def pull (φ f : K⟦X⟧) (w : ℕ) : K⟦X⟧ :=
  f.subst φ * (derivative K φ)^w

theorem leading (h₀ : φ.constantCoeff = 0) (h₁ : coeff 1 φ ≠ 0)
    {f : K⟦X⟧} {n : ℕ} (hf : f.order = n) (w : ℕ) :
    coeff n (pull φ f w) = coeff n f * coeff 1 φ ^ (n+w) := by
  have hs := HasSubst.of_constantCoeff_zero' h₀
  have hp : φ.order = (1 : ℕ) := by
    refine order_eq_nat.mpr ⟨h₁, ?_⟩
    intro i hi
    rw [Nat.lt_one_iff.mp hi, coeff_zero_eq_constantCoeff_apply, h₀]
  obtain ⟨u, hu, cu⟩ := factor hf
  obtain ⟨v, hv, cv⟩ := factor hp
  have hp' : φ^n = X^n * v^n := by
    conv_lhs => rw [hv, pow_one, mul_pow]
  unfold pull
  conv_lhs => rw [hu, subst_mul hs, subst_pow hs, subst_X hs, hp', mul_assoc, mul_assoc]
  rw [coeff_X_pow_mul', if_pos le_rfl, tsub_self, coeff_zero_eq_constantCoeff_apply,
    map_mul, map_pow, cv, map_mul, origin h₀, cu, map_pow, tangent, pow_add]
  ring

theorem order_pull (h₀ : φ.constantCoeff = 0) (h₁ : coeff 1 φ ≠ 0)
    (f : K⟦X⟧) (w : ℕ) : (pull φ f w).order = f.order := by
  have lo : f.order ≤ (pull φ f w).order := by
    unfold pull
    rw [order_mul]
    exact le_trans (le_order_subst_left' h₀) le_self_add
  apply le_antisymm _ lo
  by_cases hz : f = 0
  · rw [hz, order_zero]
    exact le_top
  have hf := (coe_toNat_order hz).symm
  have hc := leading h₀ h₁ hf w
  have hn := mul_ne_zero (coeff_order hz) (pow_ne_zero (f.order.toNat+w) h₁)
  exact (order_le _ (hc.symm ▸ hn : coeff f.order.toNat (pull φ f w) ≠ 0)).trans hf.ge

theorem order_contact (h₀ : φ.constantCoeff = 0) (h₁ : coeff 1 φ ≠ 0)
    (H E A : K⟦X⟧) :
    (contact (H.subst φ) (E.subst φ) (A.subst φ)).order = (contact H E A).order := by
  rw [transport (.of_constantCoeff_zero' h₀)]
  exact order_pull h₀ h₁ _ 6

theorem signed_contact (h₀ : φ.constantCoeff = 0) (h₁ : coeff 1 φ ≠ 0)
    (hs : coeff 1 φ ^ 2 = 1) {H E A : K⟦X⟧} {n : ℕ} (hn : (contact H E A).order = n)
    (he : Even n) :
    coeff n (contact (H.subst φ) (E.subst φ) (A.subst φ)) = coeff n (contact H E A) := by
  rw [transport (.of_constantCoeff_zero' h₀)]
  refine (leading h₀ h₁ hn 6).trans ?_
  obtain ⟨k, hk⟩ := he
  rw [show n+6 = 2*(k+3) by omega, pow_mul, hs, one_pow, mul_one]

/-- Width m means degrees strictly below m. -/
theorem jet (m : ℕ) {H E A H' E' A' : K⟦X⟧}
    (h : trunc (m+1) H = trunc (m+1) H')
    (e : trunc (m+1) E = trunc (m+1) E')
    (a : trunc (m+1) A = trunc (m+1) A') :
    trunc m (contact H E A) = trunc m (contact H' E' A') := by
  unfold contact N
  rw [map_add, map_add, ← trunc_trunc_mul_trunc, ← trunc_trunc_mul_trunc (derivative K H'),
    ← trunc_trunc_pow (derivative K A) m 5, ← trunc_trunc_pow (derivative K A') m 5,
    ← trunc_trunc_pow (derivative K E) m 6, ← trunc_trunc_pow (derivative K E') m 6]
  simp only [trunc_derivative, h, e, a]

theorem quotient_identity (h e a : K) (he : e ≠ 0) (ha : a ≠ 0) :
    (h/e)^6 + (h/a)^5 = h^5 * N h e a / (e^6 * a^5) := by
  unfold N
  field_simp

/-- Record both exact divisions without using power-series inversion at a nonunit. -/
def Ratios (H E A R S : K⟦X⟧) : Prop :=
  derivative K E ≠ 0 ∧ derivative K A ≠ 0 ∧
  derivative K H = R * derivative K E ∧ derivative K H = S * derivative K A

theorem derivative_ne (h₀ : φ.constantCoeff = 0) (h₁ : coeff 1 φ ≠ 0)
    {E : K⟦X⟧} (he : derivative K E ≠ 0) : derivative K (E.subst φ) ≠ 0 := by
  rw [derivative_subst K (.of_constantCoeff_zero' h₀)]
  intro hz
  have ho := order_pull h₀ h₁ (derivative K E) 1
  simp only [pull, pow_one, hz, order_zero] at ho
  exact he (order_eq_top.mp ho.symm)

theorem ratios_transport (h₀ : φ.constantCoeff = 0) (h₁ : coeff 1 φ ≠ 0)
    {H E A R S : K⟦X⟧} (hr : Ratios H E A R S) :
    Ratios (H.subst φ) (E.subst φ) (A.subst φ) (R.subst φ) (S.subst φ) := by
  have hs := HasSubst.of_constantCoeff_zero' h₀
  refine ⟨derivative_ne h₀ h₁ hr.1, derivative_ne h₀ h₁ hr.2.1, ?_, ?_⟩
  · rw [derivative_subst K hs, derivative_subst K hs, hr.2.2.1, subst_mul hs, mul_assoc]
  · rw [derivative_subst K hs, derivative_subst K hs, hr.2.2.2, subst_mul hs, mul_assoc]

theorem scalar_transport (h₀ : φ.constantCoeff = 0) (h₁ : coeff 1 φ ≠ 0)
    {H E A R S R' S' : K⟦X⟧} (hr : Ratios H E A R S)
    (hr' : Ratios (H.subst φ) (E.subst φ) (A.subst φ) R' S') :
    R'^6 + S'^5 = pull φ (R^6 + S^5) 0 := by
  have ht := ratios_transport h₀ h₁ hr
  have hs := HasSubst.of_constantCoeff_zero' h₀
  have hR : R' = R.subst φ := mul_right_cancel₀ hr'.1 (hr'.2.2.1.symm.trans ht.2.2.1)
  have hS : S' = S.subst φ := mul_right_cancel₀ hr'.2.1 (hr'.2.2.2.symm.trans ht.2.2.2)
  rw [hR, hS, pull, pow_zero, mul_one, subst_add hs, subst_pow hs, subst_pow hs]

end WittCarryAtlas.Binomial.JointContact
