import WittCarryAtlas.Ternary.RunLaw

/-! # Quantitative costs of splits, gaps and zero digits -/

noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt

abbrev posEven (n : ℕ) : Prop := 0 < n ∧ n%2 = 0

private theorem lengths (n : ℕ) : n = 0 ∨ (∃ s, n = 2*s+1) ∨ ∃ s, n = 2*s+2 := by
  by_cases hn : n = 0
  · exact Or.inl hn
  by_cases h : n%2 = 1
  · exact Or.inr (.inl ⟨n/2, by omega⟩)
  · exact Or.inr (.inr ⟨n/2-1, by omega⟩)

/-- This and H_split cover complementary cases, including empty parts. -/
theorem H_split_cost (a b : ℕ) (ha : 0 < a) (hb : 0 < b)
    (h : ¬ (a%2 = 1 ∧ b%2 = 1)) :
    3 * (H a * H b) = 4 * H (a+b) := by
  rcases lengths a with rfl|⟨s,rfl⟩|⟨s,rfl⟩ <;>
    rcases lengths b with rfl|⟨t,rfl⟩|⟨t,rfl⟩ <;> try omega
  · rw [show 2*s+1+(2*t+2) = 2*(s+t+1)+1 by omega, H_odd, H_even, H_odd,
      pow_succ, pow_add]; ring
  · rw [show 2*s+2+(2*t+1) = 2*(s+t+1)+1 by omega, H_even, H_odd, H_odd,
      pow_succ, pow_add]; ring
  · rw [show 2*s+2+(2*t+2) = 2*(s+t+1)+2 by omega, H_even, H_even, H_even,
      pow_succ, pow_add]; ring

theorem H_step_cost (a : ℕ) : 3 * H a ≤ 2 * H (a+1) := by
  rcases lengths a with rfl|⟨s,rfl⟩|⟨s,rfl⟩
  · decide
  · rw [H_odd, H_even]; omega
  · rw [show 2*s+2+1 = 2*(s+1)+1 by omega, H_even, H_odd, pow_succ]; omega

theorem H_gap_pair {a b : ℕ} (ha : posEven a) (hb : posEven b) :
    8 * H (a+b+1) = 9 * (H a * H b) := by
  unfold posEven at *
  rcases lengths a with rfl|⟨s,rfl⟩|⟨s,rfl⟩ <;> try omega
  rcases lengths b with rfl|⟨t,rfl⟩|⟨t,rfl⟩ <;> try omega
  rw [show 2*s+2+(2*t+2)+1 = 2*(s+t+2)+1 by omega,
    H_odd, H_even, H_even, pow_succ, pow_succ, pow_add]; ring

theorem H_gap_other (a b : ℕ) (h : ¬(posEven a ∧ posEven b)) :
    3 * (H a * H b) ≤ 2 * H (a+b+1) := by
  unfold posEven at h
  rcases lengths a with rfl|⟨s,rfl⟩|⟨s,rfl⟩
  · simpa [H] using H_step_cost b
  · rcases lengths b with rfl|⟨t,rfl⟩|⟨t,rfl⟩
    · simpa [H] using H_step_cost (2*s+1)
    · rw [show 2*s+1+(2*t+1)+1 = 2*(s+t+1)+1 by omega,
        H_odd, H_odd, H_odd, pow_succ, pow_add]; exact le_of_eq (by ring)
    · rw [show 2*s+1+(2*t+2)+1 = 2*(s+t+1)+2 by omega,
        H_even, H_even, H_odd, pow_succ, pow_add]; exact le_of_eq (by ring)
  · rcases lengths b with rfl|⟨t,rfl⟩|⟨t,rfl⟩
    · simpa [H] using H_step_cost (2*s+2)
    · rw [show 2*s+2+(2*t+1)+1 = 2*(s+t+1)+2 by omega,
        H_even, H_even, H_odd, pow_succ, pow_add]; exact le_of_eq (by ring)
    · omega

theorem H_pow_cost (j : ℕ) (hj : 0 < j) : 3 * H j ≤ 2 * 3^j := by
  obtain _|n := j
  · omega
  have h := (H_split n 1).1
  rw [show H 1 = 2 by rfl] at h
  have hn : H n ≤ 3^n := by
    by_cases hn : n = 0
    · subst n; decide
    exact (H_lt_pow n (by omega)).le
  rw [pow_succ]; omega

/-- A rational row represented by a field polynomial up to an inclusive cutoff. -/
def Through (N : ℕ) (f : ℚ[X]) (g : (ZMod 3)[X]) : Prop :=
  ∀ i ≤ N, ∃ z : ℤ, f.coeff i - z ∈ negligible 3 ∧ (z : ZMod 3) = g.coeff i

variable {N : ℕ} {f g : ℚ[X]} {x y : (ZMod 3)[X]}

theorem Through.transfer (h : Through N f x) (e : AgreeThrough 3 N g f) : Through N g x := by
  intro i hi
  obtain ⟨z,hz,he⟩ := h i hi
  exact ⟨z, by simpa using (negligible 3).add_mem (e i hi) hz, he⟩

theorem Through.sub (h : Through N f x) (k : Through N g y) : Through N (f-g) (x-y) := by
  intro i hi
  obtain ⟨z,hz,he⟩ := h i hi
  obtain ⟨u,hu,hv⟩ := k i hi
  refine ⟨z-u, ?_, by rw [Int.cast_sub, he, hv, coeff_sub]⟩
  rw [coeff_sub, Int.cast_sub, sub_sub_sub_comm]
  exact (negligible 3).sub_mem hz hu

theorem Through.change (h : Through N f x) (e : ∀ i ≤ N, x.coeff i = y.coeff i) :
    Through N f y := by
  intro i hi
  obtain ⟨z,hz,he⟩ := h i hi
  exact ⟨z,hz,he.trans (e i hi)⟩

theorem through_int (u : ℤ[X]) (N : ℕ) : Through N (rational u) (reducePoly 3 u) := by
  intro i _
  exact ⟨u.coeff i, by simp [rational], by simp [reducePoly]⟩

theorem Through.head {w : List (ZMod 3)} (h : Through N (wordGhost w 0) x) :
    ∀ i ≤ N, (A w).coeff i = x.coeff i := by
  have k := h.transfer (wordGhost_zero w N).symm
  intro i hi
  obtain ⟨z,hz,he⟩ := k i hi
  rw [rational, coe_mapRingHom, coeff_map, Int.coe_castRingHom,
    ← Int.cast_sub, negligible_int, Int.cast_sub, sub_eq_zero] at hz
  simpa [coeff_zeroLift] using hz.trans he

theorem AtWeight.below {n : ℕ} {a : ZMod 3} (h : AtWeight f n a) (hn : N < n) :
    Through N f 0 := by
  intro i hi
  obtain ⟨z,hz,he⟩ := h i (hi.trans hn.le)
  exact ⟨z,hz, by simpa [(hi.trans_lt hn).ne] using he⟩


theorem ghost_after_zero (w : List (ZMod 3)) {j : ℕ} (hj : 0 < j)
    (hN : 2*N < 3*(W w * H j)) :
    AgreeThrough 3 N (wordGhost (w ++ [0]) j) (wordGhost w (j+1)) := by
  have h := Nat.mul_le_mul_left (W w) (H_pow_cost j hj)
  rw [mul_left_comm _ 3, mul_left_comm _ 2] at h
  have ht : N < (3^j-1+1)*W w := by
    have : 0 < 3^j := by positivity
    rw [Nat.sub_add_cancel (by omega), mul_comm]; omega
  have hz : AgreeThrough 3 (3^j-1) (scalarD j 0) 0 := by
    intro i hi
    have hi' : i < 3^j := by have : 0 < 3^j := Nat.pow_pos (by decide); omega
    have hi'' : i < 3^(j+1) := by rw [pow_succ]; omega
    simp [scalarD_zero_digit, hi'.ne, hi''.ne]
  have hc := hz.comp_zeroLift (u := A w) (run_law w).1 ht
  rw [zero_comp] at hc
  have he := (AgreeThrough.refl 3 N (wordGhost w (j+1))).sub hc
  rw [sub_zero] at he
  exact (wordGhost_append w 0 j N).trans he

theorem ghost_shift_gap (w : List (ZMod 3)) (j : ℕ)
    (hp : ¬ (posEven (activeRun w).length ∧ posEven j))
    (hN : 2*N < 3*(W w * H j)) : Through N (wordGhost w (j+1)) 0 := by
  apply (wordGhost_at _ _).below
  have h := Nat.mul_le_mul_left (closedWeight w) (H_gap_other _ _ hp)
  rw [mul_left_comm _ 3, mul_left_comm _ 2] at h
  rw [W, mul_assoc] at hN
  rw [← add_assoc]; omega

theorem ghost_empty_gap {j : ℕ} (hj : 0 < j) (hN : 2*N < 3 * H j) :
    Through N (wordGhost [] j) 0 := by
  have ht : N < 3^j := by have := H_pow_cost j hj; omega
  have hz : Through N (scalarD j 0) 0 := by
    intro i hi
    have hi' := hi.trans_lt ht
    have hi'' : i < 3^(j+1) := by rw [pow_succ]; omega
    exact ⟨0, by simp [scalarD_zero_digit, hi'.ne, hi''.ne], by simp⟩
  have hu := (scalar_unit_at (b := 1) (by decide) j).below
    (N := N) (by have := H_step_cost j; omega)
  rw [show digitLift 1 = 1 by decide] at hu
  simpa only [wordGhost_empty, sub_zero] using hz.sub hu

theorem ghost_start_odd (v : List (ZMod 3)) (hv : activeRun v = []) {j : ℕ}
    (hj : j%2 = 1) (hN : 2*N < 3*(W v * H j)) : Through N (wordGhost v j) 0 := by
  rcases (activeRun_eq_nil_iff v).mp hv with rfl|⟨w,rfl⟩
  · rw [show W [] = 1 by rfl, one_mul] at hN
    exact ghost_empty_gap (by omega) hN
  · rw [W_zero] at hN
    exact (ghost_shift_gap w j (by unfold posEven; omega) hN).transfer
      (ghost_after_zero w (by omega) hN)

theorem A_trailing_zero (w : List (ZMod 3)) (hN : 2*N < 3*W w) :
    ∀ i ≤ N, (A (w ++ [0])).coeff i = (A w).coeff i := by
  have h := ghost_shift_gap w 0 (N := N) (by simp [posEven]) (by simpa [H] using hN)
  have hz : AgreeThrough 3 2 (scalarD 0 0) (-X) := by
    intro i hi
    interval_cases i <;> norm_num [scalarD_zero_digit, coeff_X]
  have hc := hz.comp_zeroLift (u := A w) (M := N) (run_law w).1 (by omega)
  rw [neg_comp, X_comp, ← map_neg] at hc
  have hd := (h.sub ((through_int _ _).transfer hc)).transfer (wordGhost_append w 0 0 N)
  rw [map_neg, reduce_zeroLift, zero_sub, neg_neg] at hd
  exact hd.head

end WittCarryAtlas.Ternary
