import WittCarryAtlas.Witt.LiftAgreement
import Mathlib.Tactic.FieldSimp

/-! # Rationals integral at a prime and safe comparison multipliers -/

noncomputable section

namespace WittCarryAtlas.Witt

/-- Rationals with a denominator prime to p. This subring lives in ℚ itself. -/
def integralAt (p : ℕ) [h : Fact p.Prime] : Subring ℚ where
  carrier := {x | ∃ d : ℕ, ¬p ∣ d ∧ ∃ a : ℤ, x * d = a}
  zero_mem' := ⟨1, h.out.not_dvd_one, 0, by simp⟩
  one_mem' := ⟨1, h.out.not_dvd_one, 1, by simp⟩
  add_mem' := by
    rintro x y ⟨d, hd, a, ha⟩ ⟨e, he, b, hb⟩
    refine ⟨d*e, fun hde => (h.out.dvd_mul.mp hde).elim hd he, a*e+b*d, ?_⟩
    push_cast
    rw [show (x+y)*(d*e : ℚ) = x*d*e+y*e*d by ring, ha, hb]
  neg_mem' := by
    rintro x ⟨d, hd, a, ha⟩
    exact ⟨d, hd, -a, by rw [neg_mul, ha, Int.cast_neg]⟩
  mul_mem' := by
    rintro x y ⟨d, hd, a, ha⟩ ⟨e, he, b, hb⟩
    refine ⟨d*e, fun hde => (h.out.dvd_mul.mp hde).elim hd he, a*b, ?_⟩
    rw [Nat.cast_mul, mul_mul_mul_comm, ha, hb, Int.cast_mul]

variable {p : ℕ} [h : Fact p.Prime]

theorem integralAt_inv {d : ℕ} (hd : ¬p ∣ d) : (d : ℚ)⁻¹ ∈ integralAt p := by
  have hd0 : d ≠ 0 := fun he => hd (he.symm ▸ dvd_zero p)
  exact ⟨d, hd, 1, by rw [inv_mul_cancel₀ (by exact_mod_cast hd0), Int.cast_one]⟩

theorem negligible_iff_multiple {x : ℚ} :
    x ∈ negligible p ↔ ∃ y ∈ integralAt p, x = (p : ℚ)*y := by
  constructor
  · rintro ⟨d,hd,a,ha⟩
    have hp : (p : ℚ) ≠ 0 := by exact_mod_cast h.out.ne_zero
    exact ⟨x/p, ⟨d, hd, a, by rw [div_mul_eq_mul_div, ha, mul_div_cancel_left₀ _ hp]⟩,
      (mul_div_cancel₀ _ hp).symm⟩
  · rintro ⟨y, ⟨d,hd,a,ha⟩, rfl⟩
    exact ⟨d, hd, a, by rw [mul_assoc, ha]⟩

theorem negligible_mul_integralAt {x y : ℚ} (hx : x ∈ negligible p)
    (hy : y ∈ integralAt p) : x*y ∈ negligible p := by
  obtain ⟨a,ha,rfl⟩ := negligible_iff_multiple.mp hx
  exact negligible_iff_multiple.mpr ⟨a*y, (integralAt p).mul_mem ha hy, mul_assoc ..⟩

/-- Cancel common p factors until the denominator is prime to p. -/
theorem pow_div_negligible {s k : ℕ} (hk : ¬p^s ∣ k) :
    ((p^s : ℕ) : ℚ) / k ∈ negligible p := by
  induction s generalizing k with
  | zero => simp at hk
  | succ s ih =>
    by_cases hpk : p ∣ k
    · obtain ⟨d,rfl⟩ := hpk
      rw [pow_succ'] at hk ⊢
      have hp : (p : ℚ) ≠ 0 := by exact_mod_cast h.out.ne_zero
      rw [Nat.cast_mul, Nat.cast_mul, mul_div_mul_left _ _ hp]
      exact ih (fun hdiv => hk (mul_dvd_mul_left _ hdiv))
    · rw [pow_succ', Nat.cast_mul, div_eq_mul_inv, mul_assoc]
      exact negligible_iff_multiple.mpr ⟨_, (integralAt p).mul_mem
        (natCast_mem (integralAt p) _) (integralAt_inv hpk), rfl⟩

/-- Products of factors 1 + d z with locally integral d,z keep the same precision. -/
theorem prod_precision {ι : Type*} (s : Finset ι) {d : ℚ} (hd : d ∈ integralAt p)
    (f : ι → ℚ) (hf : ∀ i ∈ s, ∃ z ∈ integralAt p, f i = 1 + d*z) :
    ∃ z ∈ integralAt p, ∏ i ∈ s, f i = 1 + d*z := by
  classical
  induction s using Finset.induction_on with
  | empty => exact ⟨0, (integralAt p).zero_mem, by simp⟩
  | @insert i s hi ih =>
    obtain ⟨a,ha,ea⟩ := hf i (by simp)
    obtain ⟨b,hb,eb⟩ := ih (fun j hj => hf j (Finset.mem_insert_of_mem hj))
    let R := integralAt p
    refine ⟨a+b+d*a*b, R.add_mem (R.add_mem ha hb) (R.mul_mem (R.mul_mem hd ha) hb), ?_⟩
    rw [Finset.prod_insert hi, ea, eb]
    ring

end WittCarryAtlas.Witt
