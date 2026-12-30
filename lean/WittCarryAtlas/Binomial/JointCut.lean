import WittCarryAtlas.Binomial.JointContact

/-! # KJ2: derivative ratios from a common projected window -/
noncomputable section
namespace WittCarryAtlas.Binomial.JointCut
open PowerSeries

variable {K : Type*} [Field K] [CharP K 3]
variable {b c k cut gap : ℕ} {f g f' g' u v u' v' φ z q q' : K⟦X⟧}

/-- b is the derivative baseline. The raw observation begins at b+1. -/
def Seen (b cut : ℕ) (f g : K⟦X⟧) : Prop :=
  ∀ i < cut, ¬ 3 ∣ (b + i + 1) → coeff (b + i + 1) f = coeff (b + i + 1) g

/-- Equality of projected windows ignores exactly the degrees killed by differentiation. -/
theorem derivative_window (h : Seen b cut f f') (i : ℕ) (hi : i < cut) :
    coeff (b+i) (derivative K f) = coeff (b+i) (derivative K f') := by
  rw [coeff_derivative, coeff_derivative]
  by_cases hd : 3 ∣ b+i+1
  · have hz : ((b+i : ℕ) : K) + 1 = 0 := by
      rw [← Nat.cast_succ]
      exact (CharP.cast_eq_zero_iff K 3 _).mpr hd
    rw [hz, mul_zero, mul_zero]
  · rw [h i hi hd]

theorem stripped (h : Seen b cut f f')
    (hf : derivative K f = X^(b+k) * u) (hf' : derivative K f' = X^(b+k) * u') :
    trunc (cut-k) u = trunc (cut-k) u' := by
  ext i
  rw [coeff_trunc, coeff_trunc]
  split
  · have hi : k+i < cut := by omega
    have he := derivative_window h (k+i) hi
    rw [hf, hf', show b+(k+i) = i+(b+k) by omega,
      coeff_X_pow_mul, coeff_X_pow_mul] at he
    exact he
  · rfl

omit [CharP K 3] in
theorem quotient {m : ℕ} (hu : trunc m u = trunc m u') (hv : trunc m v = trunc m v')
    (hq : u = q*v) (hq' : u' = q'*v') (hv' : IsUnit v') :
    trunc m q = trunc m q' := by
  rw [hq, hq', ← trunc_mul_trunc q v, hv, trunc_mul_trunc] at hu
  obtain ⟨w, hw⟩ := hv'
  rw [← hw] at hu
  have he := congrArg (fun p : Polynomial K => trunc m ((p : K⟦X⟧) * (↑(w⁻¹) : K⟦X⟧))) hu
  simpa [mul_assoc] using he


def moved (φ z u : K⟦X⟧) (n : ℕ) : K⟦X⟧ :=
  z^n * u.subst φ * derivative K φ

omit [CharP K 3] in
theorem move {n : ℕ} (hz : φ = X*z) (hf : derivative K f = X^n * u) :
    derivative K (f.subst φ) = X^n * moved φ z u n := by
  have hs : HasSubst φ := .of_constantCoeff_zero' (X_dvd_iff.mp ⟨z, hz⟩)
  have hp : φ^n = X^n * z^n := by rw [hz, mul_pow]
  rw [derivative_subst K hs, hf, subst_mul hs, subst_pow hs, subst_X hs, hp]
  simp only [moved, mul_assoc]

/-- A quotient stripped of X^gap gains the factor (φ/X)^gap. -/
def ratioPull (φ z q : K⟦X⟧) (gap : ℕ) : K⟦X⟧ :=
  z^gap * q.subst φ

theorem aligned (hz : φ = X*z) (hd : b = c + gap)
    (h : Seen b cut (f.subst φ) f') (e : Seen c cut (g.subst φ) g')
    (hf : derivative K f = X^(b+k) * u) (hf' : derivative K f' = X^(b+k) * u')
    (hg : derivative K g = X^(c+k) * v) (hg' : derivative K g' = X^(c+k) * v')
    (hq : u = q*v) (hq' : u' = q'*v') (hv' : IsUnit v') :
    trunc (cut-k) (ratioPull φ z q gap) = trunc (cut-k) q' := by
  have hs : HasSubst φ := .of_constantCoeff_zero' (X_dvd_iff.mp ⟨z, hz⟩)
  refine quotient (stripped h (move hz hf) hf') (stripped e (move hz hg) hg') ?_ hq' hv'
  unfold moved ratioPull
  rw [hq, subst_mul hs, show b+k = gap+(c+k) by omega, pow_add]
  ring

omit [CharP K 3] in
theorem unstrip (hz : φ = X*z) (gap : ℕ) (q : K⟦X⟧) :
    (X^gap*q).subst φ = X^gap * ratioPull φ z q gap := by
  have hs : HasSubst φ := .of_constantCoeff_zero' (X_dvd_iff.mp ⟨z, hz⟩)
  have hp : φ^gap = X^gap * z^gap := by rw [hz, mul_pow]
  rw [subst_mul hs, subst_pow hs, subst_X hs, hp, mul_assoc]
  rfl


theorem gap_power (hs : z.constantCoeff ^ 2 = 1) :
    ∃ w : K⟦X⟧, z^1944 = 1 + X^243 * w := by
  have h3 : (3 : K⟦X⟧) = 0 := by
    simpa only [map_natCast, map_zero, Nat.cast_ofNat] using congrArg (C : K →+* K⟦X⟧) (CharP.cast_eq_zero K 3)
  have hf (x : K⟦X⟧) (j : ℕ) : (1+x)^(3^j) = 1+x^(3^j) := by
    induction j with
    | zero => simp
    | succ j ih =>
      rw [pow_succ, pow_mul, ih, pow_mul]
      generalize x ^ (3 ^ j) = y
      calc
        _ = 1 + y^3 + 3*(y+y^2) := by ring
        _ = _ := by rw [h3, zero_mul, add_zero]
  have hz : constantCoeff (z^8 - 1) = 0 := by
    rw [map_sub, map_one, map_pow, show 8 = 2*4 by decide, pow_mul, hs, one_pow, sub_self]
  obtain ⟨w, hw⟩ := X_dvd_iff.mpr hz
  refine ⟨w^243, ?_⟩
  rw [show 1944 = 8 * 3^5 by decide, pow_mul, sub_eq_iff_eq_add'.mp hw,
      hf, mul_pow, show 3^5 = 243 by decide]

theorem gap_coeff (hs : z.constantCoeff ^ 2 = 1) {i : ℕ} (hi : i < 243) :
    coeff i (ratioPull φ z q 1944) = coeff i (q.subst φ) := by
  obtain ⟨w, hw⟩ := gap_power hs
  rw [ratioPull, hw, add_mul, one_mul, mul_assoc, map_add,
      coeff_X_pow_mul', if_neg (not_le.mpr hi), add_zero]

theorem correction {m n : ℕ} {a : K} (hz : φ = X*z) (hs : z.constantCoeff ^ 2 = 1)
    (ht : trunc m (ratioPull φ z q 1944) = trunc m q')
    (hn : (q - C a).order = n) (hm : n < m) (hc : n < 243) :
    (q' - C a).order = n ∧ coeff n (q' - C a) = coeff n (q - C a) * z.constantCoeff^n := by
  have h₀ := X_dvd_iff.mp (show X ∣ φ from ⟨z, hz⟩)
  have h₁ : coeff 1 φ = z.constantCoeff := by
    rw [hz, ← pow_one (X : K⟦X⟧), coeff_X_pow_mul', if_pos le_rfl]
    exact coeff_zero_eq_constantCoeff_apply _
  have hne : coeff 1 φ ≠ 0 := by
    rw [h₁]
    intro he
    simp [he] at hs
  have he (i : ℕ) (hi : i ≤ n) :
      coeff i (q' - C a) = coeff i (JointContact.pull φ (q - C a) 0) := by
    have hi' := lt_of_le_of_lt hi hm
    have ht' := congrArg (fun p : Polynomial K => p.coeff i) ht
    simp only [coeff_trunc, if_pos hi'] at ht'
    rw [gap_coeff hs (lt_of_le_of_lt hi hc)] at ht'
    rw [JointContact.pull, pow_zero, mul_one, subst_sub (.of_constantCoeff_zero' h₀),
      subst_C, map_sub, ← ht']
    rfl
  have ho := (JointContact.order_pull h₀ hne (q - C a) 0).trans hn
  refine ⟨order_eq_nat.mpr ⟨?_, ?_⟩, ?_⟩
  · rw [he n le_rfl]
    exact (order_eq_nat.mp ho).1
  · intro i hi
    rw [he i hi.le]
    exact (order_eq_nat.mp ho).2 i hi
  · rw [he n le_rfl, JointContact.leading h₀ hne hn 0, h₁, add_zero]

/-- The H,A specialization. A common cut of 300 covers degree 103 at k = 196. -/
theorem signed_HA {n : ℕ} {a : K} (hz : φ = X*z) (hs : z.constantCoeff ^ 2 = 1)
    (h : Seen 2267 300 (f.subst φ) f') (e : Seen 323 300 (g.subst φ) g')
    (hf : derivative K f = X^(2267+k) * u) (hf' : derivative K f' = X^(2267+k) * u')
    (hg : derivative K g = X^(323+k) * v) (hg' : derivative K g' = X^(323+k) * v')
    (hq : u = q*v) (hq' : u' = q'*v') (hv' : IsUnit v')
    (hn : (q - C a).order = n) (hm : n < 300-k) (hc : n < 243) (he : Even n) :
    (q' - C a).order = n ∧ coeff n (q' - C a) = coeff n (q - C a) := by
  have ht := aligned hz (gap := 1944) (by decide : 2267 = 323 + 1944)
    h e hf hf' hg hg' hq hq' hv'
  obtain ⟨ho, hl⟩ := correction hz hs ht hn hm hc
  refine ⟨ho, hl.trans ?_⟩
  obtain ⟨j, hj⟩ := he
  rw [show n = 2*j by omega, pow_mul, hs, one_pow, mul_one]

end WittCarryAtlas.Binomial.JointCut
