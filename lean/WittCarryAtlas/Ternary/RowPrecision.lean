import WittCarryAtlas.Ternary.Runs
import WittCarryAtlas.Ternary.WordRows
import WittCarryAtlas.Ternary.ScalarBounds

/-! # A single signed coefficient with lower vanishing, including cancellation -/

noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt

/-- No condition above m. In particular a may be zero. -/
def AtWeight (f : ℚ[X]) (m : ℕ) (a : ZMod 3) : Prop :=
  ∀ i ≤ m, ∃ z : ℤ, f.coeff i - z ∈ negligible 3 ∧ (z : ZMod 3) = if i = m then a else 0

variable {f g : ℚ[X]} {m n : ℕ} {a b : ZMod 3}

theorem AtWeight.congr (hf : AtWeight f m a) (h : AgreeThrough 3 m g f) :
    AtWeight g m a := by
  intro i hi
  obtain ⟨z,hz,he⟩ := hf i hi
  exact ⟨z, by simpa using (negligible 3).add_mem (h i hi) hz, he⟩

theorem AtWeight.sub (hf : AtWeight f m a) (hg : AtWeight g m b) :
    AtWeight (f-g) m (a-b) := by
  intro i hi
  obtain ⟨z,hz,he⟩ := hf i hi
  obtain ⟨y,hy,hd⟩ := hg i hi
  refine ⟨z-y, ?_, ?_⟩
  · rw [coeff_sub, Int.cast_sub, sub_sub_sub_comm]
    exact (negligible 3).sub_mem hz hy
  · rw [Int.cast_sub, he, hd]; split <;> simp

theorem AtWeight.lower (hf : AtWeight f m a) (h : n < m) : AtWeight f n 0 := by
  intro i hi
  obtain ⟨z,hz,he⟩ := hf i (hi.trans h.le)
  exact ⟨z,hz,by simpa [(hi.trans_lt h).ne] using he⟩

theorem atWeight_rational (u : ℤ[X]) :
    AtWeight (rational u) m a ↔
      (m : ℕ∞) ≤ (reducePoly 3 u).trailingDegree ∧ (reducePoly 3 u).coeff m = a := by
  have h (i : ℕ) : (rational u).coeff i = (u.coeff i : ℚ) := by simp [rational]
  have e (i : ℕ) : (reducePoly 3 u).coeff i = (u.coeff i : ZMod 3) := by simp [reducePoly]
  rw [le_order_iff]
  constructor
  · intro hu
    have he (i : ℕ) (hi : i ≤ m) : (reducePoly 3 u).coeff i = if i = m then a else 0 := by
      obtain ⟨z,hz,hc⟩ := hu i hi
      rw [h, ← Int.cast_sub, negligible_int, Int.cast_sub, sub_eq_zero] at hz
      rw [e, hz, hc]
    exact ⟨fun i hi => by rw [he i hi.le, if_neg hi.ne], by rw [he m le_rfl, if_pos rfl]⟩
  · rintro ⟨hu,ha⟩ i hi
    refine ⟨u.coeff i, by rw [h, sub_self]; exact (negligible 3).zero_mem, ?_⟩
    rw [← e]
    split
    · subst i; exact ha
    · exact hu i (by omega)

private theorem coeff_pow_bound {u : (ZMod 3)[X]} (hu : (m : ℕ∞) ≤ u.trailingDegree)
    (k : ℕ) : (u^k).coeff (k*m) = u.coeff m ^ k := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [pow_succ, Nat.succ_mul, coeff_mul_of_order_ge (order_pow_ge hu k) hu, ih, pow_succ]

/-- Substitution into a possibly cancelled scalar term at a possibly cancelled
input weight. This uses no nonvanishing assumptions. -/
theorem AtWeight.comp (hf : AtWeight f n a) {u : (ZMod 3)[X]}
    (hu : (m : ℕ∞) ≤ u.trailingDegree) (hm : 0 < m) :
    AtWeight (f.comp (rational (zeroLift u))) (m*n) (a * u.coeff m ^ n) := by
  let z := digitLift a
  have hz : (z : ZMod 3) = a := cast_digitLift a
  have hg : AgreeThrough 3 n f (C (z : ℚ) * X^n) := by
    intro i hi
    obtain ⟨y,hy,he⟩ := hf i hi
    have hid : (y : ℚ) - (C (z : ℚ) * X^n).coeff i ∈ negligible 3 := by
      rw [coeff_C_mul_X_pow]
      split
      · subst i
        rw [← Int.cast_sub, negligible_int, Int.cast_sub, sub_eq_zero, hz]
        simpa using he
      · rw [sub_zero, negligible_int]; rw [he, if_neg (by assumption)]
    simpa using (negligible 3).add_mem hy hid
  have hc := hg.comp_zeroLift hu (M := m*n) (by rw [Nat.succ_mul, mul_comm n]; omega)
  rw [mul_comp, C_comp, pow_comp, X_comp, show C (z : ℚ) * rational (zeroLift u) ^ n =
      rational (C z * zeroLift u ^ n) by simp [rational]] at hc
  apply AtWeight.congr _ hc
  rw [atWeight_rational, map_mul, map_pow, reduce_zeroLift,
    show reducePoly 3 (C z) = C a by simp only [reducePoly, coe_mapRingHom, map_C, Int.coe_castRingHom, hz], mul_comm m]
  exact ⟨le_order_iff.mpr fun i hi => by
    rw [coeff_C_mul, le_order_iff.mp (order_pow_ge hu n) i hi, mul_zero],
    by rw [coeff_C_mul, coeff_pow_bound hu]⟩

private theorem monomial_at (z : ℤ) (n : ℕ) :
    AtWeight (C (z : ℚ) * X^n) n (z : ZMod 3) := by
  intro i _
  refine ⟨if i = n then z else 0, ?_, ?_⟩
  · rw [coeff_C_mul_X_pow]; split <;> simp
  · split <;> simp

theorem scalar_unit_at {b : ZMod 3} (hb : b ≠ 0) (j : ℕ) :
    AtWeight (scalarD j (digitLift b)) (H (j+1)) (if j%2 = 0 then b else -b) := by
  obtain ⟨s,hs⟩ : ∃ s, j = 2*s ∨ j = 2*s+1 := ⟨j/2, by omega⟩
  have hq : 0 < 3^s := by positivity
  rcases hs with rfl|rfl
  · rw [H_odd, if_pos (by omega)]
    have h := monomial_at (digitLift b) (2*3^s)
    rw [cast_digitLift] at h
    exact h.congr ((scalarD_even_window (digitLift_sign hb) s).mono (by omega))
  · rw [H_even, if_neg (by omega)]
    have h := monomial_at (-digitLift b) (4*3^s)
    rw [Int.cast_neg, Int.cast_neg, cast_digitLift] at h
    exact h.congr ((scalarD_odd_window (digitLift_sign hb) s).mono (by omega))

theorem scalar_zero_at (j : ℕ) :
    AtWeight (scalarD j 0) (H j) (if j = 0 then -1 else 0) := by
  rw [scalarD_zero_digit]
  intro i hi
  rw [coeff_sub, coeff_C_mul_X_pow, coeff_C_mul_X_pow]
  cases j with
  | zero =>
    change i ≤ 1 at hi
    interval_cases i
    · exact ⟨0, by simp, by simp [H]⟩
    · exact ⟨-1, by norm_num, by simp [H]⟩
  | succ j =>
    have h := hi.trans_lt (H_lt_pow (j+1) (by omega))
    have h' : i < 3^(j+1+1) := by rw [pow_succ]; omega
    exact ⟨0, by simp [h.ne, h'.ne], by simp⟩

end WittCarryAtlas.Ternary
