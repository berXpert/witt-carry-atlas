import WittCarryAtlas.Ternary.ScalarCoefficients

/-! # Inclusive scalar windows for the run law and their sharp endpoints

All statements are in the scalar variable X, before substitution into
a carry row. Vanishing means membership in 3 ℤ_(3) coefficientwise.
-/

open Polynomial

namespace WittCarryAtlas.Ternary

open Witt

variable {b : ℤ}

theorem scalarD_even_window (hb : b = 1 ∨ b = -1) (s : ℕ) :
    AgreeThrough 3 (3*3^s - 1) (scalarD (2*s) b) (C (b : ℚ) * X^(2*3^s)) := by
  intro k hk
  rw [coeff_C_mul_X_pow]
  have hq : 0 < 3^s := by positivity
  by_cases he : k = 2*3^s
  · rw [if_pos he, he]
    exact scalarD_even_two hb s
  rw [if_neg he, sub_zero]
  by_cases hz : k = 0
  · rw [hz, scalarD_constant]
    exact (negligible 3).zero_mem
  have hn : 3^(2*s) = 3^s*3^s := by rw [two_mul, pow_add]
  by_cases hd : 3^s ∣ k
  · obtain ⟨c,hc⟩ := hd
    rw [Nat.mul_comm] at hc
    have hlt : c < 3 := (Nat.mul_lt_mul_right hq).mp (by omega)
    have hc1 : c = 1 := by
      rcases (by omega : c = 0 ∨ c = 1 ∨ c = 2) with rfl | h | rfl
      · simp [hc] at hz
      · exact h
      · contradiction
    rw [hc, hc1]
    exact scalarD_early hb hq ⟨s,rfl⟩ hn (by decide) (by simp)
  exact scalarD_ordinary hb ⟨s,rfl⟩ ⟨s,rfl⟩ hn (by omega) (by omega) hd

theorem scalarD_odd_window (hb : b = 1 ∨ b = -1) (s : ℕ) :
    AgreeThrough 3 (5*3^s - 1) (scalarD (2*s+1) b) (C (-(b : ℚ)) * X^(4*3^s)) := by
  intro k hk
  rw [coeff_C_mul_X_pow]
  have hq : 0 < 3^s := by positivity
  by_cases he : k = 4*3^s
  · rw [if_pos he, he]
    exact scalarD_odd_four hb s
  rw [if_neg he, sub_zero]
  by_cases hz : k = 0
  · rw [hz, scalarD_constant]
    exact (negligible 3).zero_mem
  have hn : 3^(2*s+1) = 3^s*(3*3^s) := by rw [pow_succ', two_mul, pow_add]; ring
  have hL : ∃ t : ℕ, 3*3^s = 3^t := ⟨s+1,(pow_succ' _ _).symm⟩
  by_cases hd : 3^s ∣ k
  · obtain ⟨c,hc⟩ := hd
    rw [Nat.mul_comm] at hc
    have hlt : c < 5 := (Nat.mul_lt_mul_right hq).mp (by omega)
    rcases (by omega : c = 0 ∨ c = 1 ∨ c = 2 ∨ c = 3 ∨ c = 4) with
      rfl | rfl | rfl | rfl | rfl
    · simp [hc] at hz
    · rw [hc]
      exact scalarD_early hb hq hL hn (by decide) (by omega)
    · rw [hc]
      exact scalarD_early hb hq hL hn (by decide) (by omega)
    · rw [hc]
      exact scalarD_odd_three hb s
    · contradiction
  exact scalarD_ordinary hb ⟨s,rfl⟩ hL hn (by omega) (by omega) hd

/-- The run-law cutoff for positive even indices. -/
theorem scalarD_even (hb : b = 1 ∨ b = -1) (s : ℕ) (hs : 1 ≤ s) :
    AgreeThrough 3 (5*3^s / 2) (scalarD (2*s) b) (C (b : ℚ) * X^(2*3^s)) := by
  have := Nat.le_pow (a := 3) hs
  exact (scalarD_even_window hb s).mono (by omega)

/-- The run-law cutoff for odd indices, including index one. -/
theorem scalarD_odd (hb : b = 1 ∨ b = -1) (s : ℕ) :
    AgreeThrough 3 (9*3^s / 2) (scalarD (2*s+1) b) (C (-(b : ℚ)) * X^(4*3^s)) := by
  have hq : 0 < 3^s := by positivity
  exact (scalarD_odd_window hb s).mono (by omega)

private theorem extend {f : ℚ[X]} {a c : ℚ} {i j : ℕ} (hij : i < j)
    (h : AgreeThrough 3 (j-1) f (C a * X^i)) (he : f.coeff j - c ∈ negligible 3) :
    AgreeThrough 3 j f (C a * X^i + C c * X^j) := by
  intro k hk
  rw [coeff_add, coeff_C_mul_X_pow c]
  rcases hk.eq_or_lt with rfl | hl
  · rw [if_pos rfl, coeff_C_mul_X_pow, if_neg hij.ne', zero_add]
    exact he
  rw [if_neg hl.ne, add_zero]
  exact h k (by omega)

/-- Generic even endpoint, beyond the range required for the run law. -/
theorem scalarD_even_sharp (hb : b = 1 ∨ b = -1) (s : ℕ) (hs : 2 ≤ s) :
    AgreeThrough 3 (3*3^s) (scalarD (2*s) b)
      (C (b : ℚ) * X^(2*3^s) + C (-1) * X^(3*3^s)) := by
  have hq : 0 < 3^s := by positivity
  exact extend (by omega) (scalarD_even_window hb s) (scalarD_even_three hb s hs)

theorem scalarD_odd_sharp (hb : b = 1 ∨ b = -1) (s : ℕ) :
    AgreeThrough 3 (5*3^s) (scalarD (2*s+1) b)
      (C (-(b : ℚ)) * X^(4*3^s) + C (-1) * X^(5*3^s)) := by
  have hq : 0 < 3^s := by positivity
  exact extend (by omega) (scalarD_odd_window hb s) (scalarD_odd_five hb s)

/-- At index two the first term is at six, degree nine cancels,
and the next surviving term is at ten. -/
theorem scalarD_two_sharp (hb : b = 1 ∨ b = -1) :
    AgreeThrough 3 10 (scalarD 2 b)
      (C (b : ℚ) * X^6 + C (-(b : ℚ)) * X^10) := by
  apply extend (by decide) _ (scalarD_two_ten hb)
  intro k hk
  rcases hk.eq_or_lt with rfl | hl
  · rw [coeff_C_mul_X_pow, if_neg (by decide : 9 ≠ 6), sub_zero]
    exact scalarD_two_nine hb
  exact scalarD_even_window hb 1 k (by norm_num at hl ⊢; omega)

private theorem sign_survives (hb : b = 1 ∨ b = -1) :
    (b : ℚ) ∉ negligible 3 ∧ -(b : ℚ) ∉ negligible 3 := by
  rw [← Int.cast_neg, negligible_int, negligible_int]
  rcases hb with rfl | rfl <;> decide

private theorem sharp_iff {f : ℚ[X]} {a c : ℚ} {i j k : ℕ}
    (hij : i < j) (hk : k ≤ j) (ha : a ∉ negligible 3) (hc : c ∉ negligible 3)
    (h : AgreeThrough 3 j f (C a * X^i + C c * X^j)) :
    f.coeff k ∉ negligible 3 ↔ k = i ∨ k = j := by
  have he := h k hk
  rw [coeff_add, coeff_C_mul_X_pow, coeff_C_mul_X_pow] at he
  constructor
  · intro hn
    by_contra! hmiss
    rw [if_neg hmiss.1, if_neg hmiss.2, add_zero, sub_zero] at he
    exact hn he
  · intro hh hzero
    have ht := (negligible 3).sub_mem hzero he
    rw [sub_sub_cancel] at ht
    rcases hh with rfl | rfl
    · rw [if_pos rfl, if_neg hij.ne, add_zero] at ht
      exact ha ht
    · rw [if_pos rfl, if_neg hij.ne', zero_add] at ht
      exact hc ht

theorem scalarD_even_survivors (hb : b = 1 ∨ b = -1) (s : ℕ) (hs : 2 ≤ s)
    {k : ℕ} (hk : k ≤ 3*3^s) :
    (scalarD (2*s) b).coeff k ∉ negligible 3 ↔ k = 2*3^s ∨ k = 3*3^s := by
  have hq : 0 < 3^s := by positivity
  exact sharp_iff (by omega) hk (sign_survives hb).1
    (by simpa only [Int.cast_one] using (sign_survives (b := 1) (Or.inl rfl)).2)
    (scalarD_even_sharp hb s hs)

theorem scalarD_odd_survivors (hb : b = 1 ∨ b = -1) (s : ℕ)
    {k : ℕ} (hk : k ≤ 5*3^s) :
    (scalarD (2*s+1) b).coeff k ∉ negligible 3 ↔ k = 4*3^s ∨ k = 5*3^s := by
  have hq : 0 < 3^s := by positivity
  exact sharp_iff (by omega) hk (sign_survives hb).2
    (by simpa only [Int.cast_one] using (sign_survives (b := 1) (Or.inl rfl)).2)
    (scalarD_odd_sharp hb s)

theorem scalarD_two_survivors (hb : b = 1 ∨ b = -1) {k : ℕ} (hk : k ≤ 10) :
    (scalarD 2 b).coeff k ∉ negligible 3 ↔ k = 6 ∨ k = 10 :=
  sharp_iff (by decide) hk (sign_survives hb).1 (sign_survives hb).2 (scalarD_two_sharp hb)

end WittCarryAtlas.Ternary
