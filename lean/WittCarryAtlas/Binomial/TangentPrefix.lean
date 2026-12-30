import WittCarryAtlas.Binomial.UnequalCut

/-! # KJ4: stable ratio prefixes for tangent searches -/
noncomputable section
namespace WittCarryAtlas.Binomial.TangentPrefix
open PowerSeries JointCut

variable {K : Type*} [Field K] [CharP K 3]
variable {i m r d b n : ℕ} {u v f T : K⟦X⟧}

theorem frobenius_sub (u v : K⟦X⟧) (r : ℕ) :
    (u-v)^(3^r) = u^(3^r) - v^(3^r) := by
  have h3 : (3 : K⟦X⟧) = 0 := by
    simpa only [map_natCast, map_zero, Nat.cast_ofNat] using
      congrArg (C : K →+* K⟦X⟧) (CharP.cast_eq_zero K 3)
  induction r with
  | zero => simp
  | succ r ih =>
    rw [pow_succ, pow_mul, ih, pow_mul, pow_mul]
    generalize u ^ (3 ^ r) = x
    generalize v ^ (3 ^ r) = y
    calc
      _ = x^3 - y^3 + 3*(x*y^2-x^2*y) := by ring
      _ = _ := by rw [h3, zero_mul, add_zero]

/-- Two parameter tails may differ arbitrarily starting at relative index i. -/
theorem monomial_bound (hu : X^i ∣ u-v) (hd : 3^r ∣ d) :
    X^(d+i*3^r) ∣ (X*u)^d - (X*v)^d := by
  obtain ⟨m, hm⟩ := hd
  have hm' : X^i ∣ u^m-v^m := by
    clear hm
    induction m with
    | zero => simp
    | succ m ih =>
      rw [show u^(m+1)-v^(m+1) = (u^m-v^m)*u + v^m*(u-v) by ring]
      exact dvd_add (dvd_mul_of_dvd_left ih _) (dvd_mul_of_dvd_right hu _)
  rw [mul_pow, mul_pow, ← mul_sub, pow_add]
  apply mul_dvd_mul (dvd_refl _)
  rw [hm, Nat.mul_comm (3^r) m, pow_mul, pow_mul, pow_mul, ← frobenius_sub]
  exact pow_dvd_pow_of_dvd hm' _

/-- Only source degrees below n are tested. Any certified power-of-three divisor
works, even if it is smaller than the maximal one. -/
def Stable (f : K⟦X⟧) (i n : ℕ) : Prop :=
  ∀ d < n, coeff d f ≠ 0 → ∃ r : ℕ, 3^r ∣ d ∧ n ≤ d+i*3^r

theorem stable_coeff (hu : X^i ∣ u-v) (hs : Stable f i n) (hm : m < n) :
    coeff m (f.subst (X*u)) = coeff m (f.subst (X*v)) := by
  have subst_ok (w : K⟦X⟧) : HasSubst (X*w) :=
    .of_constantCoeff_zero' (X_dvd_iff.mp (dvd_mul_right _ _))
  rw [coeff_subst' (subst_ok u), coeff_subst' (subst_ok v)]
  congr 1
  funext d
  by_cases hz : coeff d f = 0
  · simp [hz]
  obtain ⟨r, hd, hb⟩ : ∃ r : ℕ, 3^r ∣ d ∧ n ≤ d+i*3^r := by
    by_cases h : d < n
    · exact hs d h hz
    · exact ⟨0, by simp, le_trans (le_of_not_gt h) (Nat.le_add_right ..)⟩
  have he := X_pow_dvd_iff.mp (monomial_bound hu hd) m (lt_of_lt_of_le hm hb)
  rw [map_sub, sub_eq_zero] at he
  rw [he]


omit [CharP K 3] in
theorem shift (hs : ∀ j < n, coeff j T ≠ 0 →
    ∃ r : ℕ, 3^r ∣ b+j ∧ n ≤ j+i*3^r) :
    Stable (X^b*T) i (b+n) := by
  intro d hd hne
  rw [coeff_X_pow_mul'] at hne
  split at hne
  · obtain ⟨r, hr, hw⟩ := hs (d-b) (by omega) hne
    rw [show b+(d-b) = d by omega] at hr
    exact ⟨r, hr, by omega⟩
  · exact (hne rfl).elim

/-- The stable-length test on stripped coefficients, with the absolute degree b+j
used to certify the Frobenius divisor. -/
theorem ratio_prefix (hu : X^i ∣ u-v)
    (hs : ∀ j < n, coeff j T ≠ 0 → ∃ r : ℕ, 3^r ∣ b+j ∧ n ≤ j+i*3^r) :
    trunc n (ratioPull (X*u) u T b) = trunc n (ratioPull (X*v) v T b) := by
  ext m
  rw [coeff_trunc, coeff_trunc]
  split
  · have he := stable_coeff hu (shift hs) (m := m+b) (by omega)
    rw [unstrip (z := u) rfl, unstrip (z := v) rfl, coeff_X_pow_mul, coeff_X_pow_mul] at he
    exact he
  · rfl

/-- Initially, all tangent parameters give the same certified prefix. -/
theorem tangent (hu : u.constantCoeff = 1)
    (hs : ∀ j < n, coeff j T ≠ 0 → ∃ r : ℕ, 3^r ∣ b+j ∧ n ≤ j+3^r) :
    trunc n (ratioPull (X*u) u T b) = trunc n T := by
  have hv : X^1 ∣ u-1 := by
    rw [pow_one, X_dvd_iff, map_sub, hu, map_one, sub_self]
  have he := ratio_prefix hv (b := b) (n := n) (T := T) (by simpa only [one_mul] using hs)
  simpa only [ratioPull, mul_one, one_pow, one_mul, X_subst] using he


/-- Appending a later substitution preserves the earlier parameter coefficients. -/
theorem compose_tail (hu : X^i ∣ u-1) (v : K⟦X⟧) :
    ∃ w : K⟦X⟧, (X*v : K⟦X⟧).subst (X*u) = X*w ∧ X^i ∣ w-v := by
  have ok : HasSubst (X*u) := .of_constantCoeff_zero' (X_dvd_iff.mp (dvd_mul_right _ _))
  refine ⟨u * v.subst (X*u), by rw [subst_mul ok, subst_X ok, mul_assoc], ?_⟩
  have hv : X^i ∣ (v.subst (X*u) : K⟦X⟧) - v := by
    apply X_pow_dvd_iff.mpr
    intro d hd
    have hs : Stable v i i := fun j _ _ => ⟨0, by simp, by simp⟩
    have he := stable_coeff hu hs hd
    rw [mul_one, X_subst] at he
    rw [map_sub, he, sub_self]
  rw [show u * v.subst (X*u) - v =
    (u-1) * v.subst (X*u) + ((v.subst (X*u) : K⟦X⟧) - v) by ring]
  exact dvd_add (dvd_mul_of_dvd_left hu _) hv


end WittCarryAtlas.Binomial.TangentPrefix
