import WittCarryAtlas.Witt.LiftAgreement

/-! # Independence of the chosen integral representatives -/

noncomputable section

open Polynomial WittVector

namespace WittCarryAtlas.Witt

/-- Coefficientwise reduction of integral lifts. -/
def reducePoly (p : ℕ) : ℤ[X] →+* (ZMod p)[X] := mapRingHom (Int.castRingHom (ZMod p))

variable {p : ℕ} [hp : Fact p.Prime]

omit hp in
theorem reduce_eq_iff {u v : ℤ[X]} :
    reducePoly p u = reducePoly p v ↔ (p : ℤ[X]) ∣ u - v := by
  rw [← sub_eq_zero, ← map_sub, ← map_natCast (C : ℤ →+* ℤ[X]), C_dvd_iff_dvd_coeff]
  simp only [Polynomial.ext_iff, reducePoly, coe_mapRingHom, coeff_map,
    Int.coe_castRingHom, coeff_zero, ZMod.intCast_zmod_eq_zero_iff_dvd]

/-- Each p-th power gains one factor of p in any commutative ring. -/
theorem pow_lift_dvd {R : Type*} [CommRing R] {u v : R}
    (h : (p : R) ∣ u - v) (j : ℕ) :
    (p : R) ^ (j+1) ∣ u ^ (p ^ j) - v ^ (p ^ j) := by
  induction j with
  | zero => simpa using h
  | succ j ih =>
    rw [pow_succ p, pow_mul, pow_mul]
    have ha := (pow_dvd_pow (p : R) (show j+1+1 ≤ (j+1)*p from
      le_trans (by omega) (Nat.mul_le_mul_left _ hp.out.two_le)))
    rw [pow_mul] at ha
    have hb := ha.trans (pow_dvd_pow_of_dvd ih p)
    have hc := mul_dvd_mul_left (p : R) ih
    rw [← pow_succ'] at hc
    simpa only [sub_add_cancel] using
      hp.out.dvd_add_pow_sub_pow_of_dvd _ (v ^ (p ^ j)) hb hc

theorem scaled_pow_congr {u v : ℤ[X]} (h : reducePoly p u = reducePoly p v) (j : ℕ) :
    LiftEq p (scaled p j (u ^ (p ^ j))) (scaled p j (v ^ (p ^ j))) := by
  obtain ⟨z,hz⟩ := pow_lift_dvd (reduce_eq_iff.mp h) j
  refine ⟨z, ?_⟩
  rw [← scaled_sub, hz, pow_succ, mul_assoc]
  have cancel (k : ℕ) (f : ℤ[X]) : scaled p k ((p : ℤ[X]) ^ k * f) = rational f := by
    induction k with
    | zero => simp [scaled]
    | succ k ih => rw [pow_succ', mul_assoc, scaled_mul, ih]
  rw [cancel]

theorem carryF_congr {b c u v : ℤ[X]} (hb : reducePoly p b = reducePoly p c)
    (hu : reducePoly p u = reducePoly p v) (j : ℕ) :
    LiftEq p (carryF p j b u) (carryF p j c v) := by
  rw [carryF, carryF, scaled_sub, scaled_sub]
  exact (scaled_pow_congr (by rw [map_add, map_add, hb, hu]) j).sub (scaled_pow_congr hb j)

theorem residual_congr {n : ℕ} {x u y v : ℕ → ℤ[X]}
    (hx : ∀ i < n, reducePoly p (x i) = reducePoly p (y i))
    (hu : ∀ i < n, reducePoly p (u i) = reducePoly p (v i)) (j : ℕ) :
    LiftEq p (residual p n j x u) (residual p n j y v) := by
  unfold residual
  apply LiftEq.sub
  · exact ⟨0, by simp⟩
  · apply LiftEq.sum
    intro i hi
    rw [Finset.mem_range] at hi
    exact carryF_congr (hx i hi) (hu i hi) _

/-- Independently chosen lifts of earlier inputs and responses suffice.
At index zero the resulting rational expression is an integer polynomial. -/
theorem residual_integral (x : WittVector p ℤ[X]) {n : ℕ} {y v : ℕ → ℤ[X]}
    (hx : ∀ i < n, reducePoly p (y i) = reducePoly p (x.coeff i))
    (hu : ∀ i < n, reducePoly p (v i) = reducePoly p (response x X i)) :
    ∃ f : ℤ[X], residual p n 0 y v = rational f ∧
      reducePoly p f = response (WittVector.map (reducePoly p) x) X n := by
  obtain ⟨z,hz⟩ := residual_congr hx hu 0
  rw [residual_head] at hz
  refine ⟨(p : ℤ[X])*z + response x X n, ?_, ?_⟩
  · rw [map_add, ← hz, sub_add_cancel]
  · rw [map_add, map_mul, map_natCast, CharP.cast_eq_zero _ p, zero_mul, zero_add,
      map_response]
    simp [reducePoly]

/-- Even for nonintegral normalized ghosts, compatible representatives give
an integral multiple of p as their difference. -/
theorem normalized_congr (x y : WittVector p ℤ[X]) (j : ℕ)
    (h : ∀ i ≤ j, reducePoly p (x.coeff i) = reducePoly p (y.coeff i)) :
    LiftEq p (normalized x j) (normalized y j) := by
  induction j generalizing x y with
  | zero =>
    rw [normalized_zero, normalized_zero]
    obtain ⟨z,hz⟩ := reduce_eq_iff.mp (h 0 le_rfl)
    exact ⟨z, by rw [← map_sub, hz]⟩
  | succ j ih =>
    obtain ⟨a, ha⟩ := ih (x.shift 1) (y.shift 1) (by
      intro i hi
      rw [shift_coeff, shift_coeff]
      exact h _ (by omega))
    obtain ⟨b, hb⟩ := scaled_pow_congr (h 0 (Nat.zero_le _)) (j+1)
    rw [normalized_shift, normalized_shift, sub_sub_sub_comm] at ha
    refine ⟨a+b, ?_⟩
    rw [mul_add, map_add, ← ha, ← hb, sub_add_cancel]

end WittCarryAtlas.Witt
