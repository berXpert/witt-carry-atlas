import WittCarryAtlas.Binomial.JointCut

/-! # KJ3: unequal derivative windows and a redundant H observation -/
noncomputable section
namespace WittCarryAtlas.Binomial.UnequalCut
open PowerSeries JointCut

variable {K : Type*} [Field K] [CharP K 3]
variable {k h e a b n : ℕ} {H E A H₂ E₂ A₂ u v u₂ v₂ φ z q q₂ : K⟦X⟧} {s : K}

omit [CharP K 3] in
theorem restrict (he : Seen b e E E₂) (hle : n ≤ e) : Seen b n E E₂ :=
  fun i hi => he i (lt_of_lt_of_le hi hle)

/-- The stripped E′/A′ ratio is visible at the shorter window, after removing k. -/
theorem bottleneck (hz : φ = X*z)
    (he : Seen 647 e (E.subst φ) E₂) (ha : Seen 323 a (A.subst φ) A₂)
    (hu : derivative K E = X^(647+k) * u) (hu₂ : derivative K E₂ = X^(647+k) * u₂)
    (hv : derivative K A = X^(323+k) * v) (hv₂ : derivative K A₂ = X^(323+k) * v₂)
    (hq : u = q*v) (hq₂ : u₂ = q₂*v₂) (hvunit : IsUnit v₂) :
    trunc (min e a-k) (ratioPull φ z q 324) = trunc (min e a-k) q₂ :=
  aligned hz (by decide : 647 = 323 + 324)
    (restrict he (min_le_left e a)) (restrict ha (min_le_right e a))
    hu hu₂ hv hv₂ hq hq₂ hvunit

theorem seen_of_derivatives
    (he : ∀ i < e, coeff (b+i) (derivative K E) = coeff (b+i) (derivative K E₂)) :
    Seen b e E E₂ := by
  intro i hi hne
  have ht := he i hi
  rw [coeff_derivative, coeff_derivative, ← Nat.cast_succ] at ht
  exact mul_right_cancel₀ (mt (CharP.cast_eq_zero_iff K 3 _).mp hne) ht

def J (s : K) (H A : K⟦X⟧) : K⟦X⟧ :=
  derivative K H + C s * (X^1944 * derivative K A)

omit [CharP K 3] in
lemma subst_dvd (hz : φ = X*z) (hd : X^n ∣ u) :
    X^n ∣ (u.subst φ : K⟦X⟧) := by
  have hs : HasSubst φ := .of_constantCoeff_zero' (X_dvd_iff.mp ⟨z, hz⟩)
  obtain ⟨w, hw⟩ := hd
  have hp : φ^n = X^n*z^n := by rw [hz, mul_pow]
  exact ⟨z^n * w.subst φ, by rw [hw, subst_mul hs, subst_pow hs, subst_X hs, hp, mul_assoc]⟩


/- Exact error term for the shifted cancellation. -/
omit [CharP K 3] in
theorem transport (hz : φ = X*z) (s : K) (H A : K⟦X⟧) :
    (J s H A).subst φ * derivative K φ =
      J s (H.subst φ) (A.subst φ) +
        C s * (X^1944 * ((z^1944 - 1) * derivative K (A.subst φ))) := by
  have hs : HasSubst φ := .of_constantCoeff_zero' (X_dvd_iff.mp ⟨z, hz⟩)
  have hp : φ^1944 = X^1944*z^1944 := by rw [hz, mul_pow]
  unfold J
  rw [subst_add hs, subst_mul hs, subst_mul hs, subst_C, subst_pow hs, subst_X hs, hp,
    derivative_subst K hs, derivative_subst K hs]
  change (_ + C s * _) * _ = _
  ring

theorem preserve (hz : φ = X*z) (hs : z.constantCoeff^2 = 1)
    (ha : X^(323+k) ∣ derivative K A) (hc : h ≤ k+243)
    (hj : X^(2267+h) ∣ J s H A) :
    X^(2267+h) ∣ J s (H.subst φ) (A.subst φ) := by
  have hd := dvd_mul_of_dvd_left (subst_dvd hz hj) (derivative K φ)
  rw [transport hz] at hd
  apply (dvd_add_left ?_).mp hd
  apply dvd_mul_of_dvd_right
  obtain ⟨w, hw⟩ := gap_power hs
  obtain ⟨v, hv⟩ := ha
  rw [hw, add_sub_cancel_left, move hz hv]
  apply dvd_trans (pow_dvd_pow (X : K⟦X⟧)
    (show 2267+h ≤ 1944+(243+(323+k)) by omega))
  rw [pow_add, pow_add]
  exact mul_dvd_mul (dvd_refl _) (mul_dvd_mul (dvd_mul_right _ _) (dvd_mul_right _ _))


omit [CharP K 3] in
lemma read_J (hj : X^(2267+h) ∣ J s H A) {i : ℕ} (hi : i < h) :
    coeff (2267+i) (derivative K H) + s * coeff (323+i) (derivative K A) = 0 := by
  have he := X_pow_dvd_iff.mp hj (2267+i) (Nat.add_lt_add_left hi 2267)
  rw [J, map_add, coeff_C_mul, show 2267+i = 323+i+1944 by omega,
    coeff_X_pow_mul] at he
  rw [show 2267+i = 323+i+1944 by omega]
  exact he

/-- An A match already gives H wherever both original J prefixes vanish. -/
theorem redundant (hz : φ = X*z) (hs : z.constantCoeff^2 = 1)
    (ha : X^(323+k) ∣ derivative K A) (hc : h ≤ k+243)
    (hj : X^(2267+h) ∣ J s H A) (hj₂ : X^(2267+h) ∣ J s H₂ A₂)
    (ha₂ : Seen 323 a (A.subst φ) A₂) (hle : h ≤ a) :
    Seen 2267 h (H.subst φ) H₂ := by
  apply seen_of_derivatives
  intro i hi
  have hm := read_J (preserve hz hs ha hc hj) hi
  rw [derivative_window ha₂ i (lt_of_lt_of_le hi hle)] at hm
  exact add_right_cancel (hm.trans (read_J hj₂ hi).symm)

/-- At k=191 the H test below 299 can be dropped in the zero-J branch. -/
theorem match319 (hz : φ = X*z) (hs : z.constantCoeff^2 = 1)
    (ha : X^(323+191) ∣ derivative K A)
    (hj : X^(2267+299) ∣ J s H A) (hj₂ : X^(2267+299) ∣ J s H₂ A₂) :
    (Seen 647 319 (E.subst φ) E₂ ∧ Seen 323 319 (A.subst φ) A₂) ↔
    (Seen 2267 299 (H.subst φ) H₂ ∧ Seen 647 319 (E.subst φ) E₂ ∧
      Seen 323 319 (A.subst φ) A₂) :=
  ⟨fun h => ⟨redundant hz hs ha (by decide) hj hj₂ h.2 (by decide), h⟩, And.right⟩

end WittCarryAtlas.Binomial.UnequalCut
