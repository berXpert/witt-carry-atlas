import WittCarryAtlas.Ternary.RepeatPredictor

/-! # A sufficient predecessor condition for the coefficient symmetry

Moving past a zero shifts the difference row and adds one Teichmüller
vector. This brings the fourth coordinate into the symmetry question.
-/

open Polynomial WittVector

namespace WittCarryAtlas.Ternary

open Witt

private theorem shift_difference {R : Type*} [CommRing R] (y : WittVector 3 R) :
    y.shift 1 - verschiebung (y.shift 1) =
      (y - verschiebung y).shift 1 + teichmuller 3 (y.coeff 0) := by
  have h : y.shift 1 = (y - verschiebung y).shift 1 + y := by
    ext i
    have he := coeff_add_verschiebung_iterate (y - verschiebung y) y 1 i
    rwa [Function.iterate_one, sub_add_cancel, ← shift_coeff] at he
  have ht : y - verschiebung (y.shift 1) = teichmuller 3 (y.coeff 0) := by
    apply sub_eq_iff_eq_add.mpr
    ext i
    rw [coeff_add_of_disjoint]
    · cases i with
      | zero => rw [teichmuller_coeff_zero, verschiebung_coeff_zero, add_zero]
      | succ i =>
        rw [teichmuller_coeff_pos _ _ _ (Nat.succ_pos _), zero_add, verschiebung_coeff_succ,
          shift_coeff, Nat.add_comm]
    · rintro (_ | i)
      · exact Or.inr (verschiebung_coeff_zero _)
      · exact Or.inl (teichmuller_coeff_pos _ _ _ (Nat.succ_pos _))
  rw [← ht, ← add_sub_assoc, ← h]

/-- Exact zero transition for the entire Witt difference row. -/
theorem differenceRow_append_zero (s : List (ZMod 3)) :
    differenceRow (s ++ [0]) = (differenceRow s).shift 1 + teichmuller 3 (A s) := by
  let y := input s + teichmuller 3 X
  have h : y.shift (s.length + 1 + 1) = (y.shift (s.length + 1)).shift 1 := by
    ext i
    rw [shift_coeff, shift_coeff, shift_coeff, Nat.add_assoc]
  unfold differenceRow
  rw [input_append_zero, List.length_append, List.length_singleton, A, U_eq_coeff]
  change y.shift (s.length + 1 + 1) - verschiebung (y.shift (s.length + 1 + 1)) = _
  rw [h]
  exact shift_difference (y.shift (s.length + 1))

/-- An exact factored correction to the fourth coordinate. -/
theorem auxC_append_zero (s : List (ZMod 3)) :
    auxC (s ++ [0]) = (differenceRow s).coeff 3 +
      A s * B s * (A s + B s) * (auxC s * B (s ++ [0]) -
        (B s ^ 2 + B s * A s + A s ^ 2) ^ 3) := by
  rw [auxC, differenceRow_append_zero, add_teichmuller_two, shift_coeff, shift_coeff, shift_coeff]
  change (differenceRow s).coeff 3 + (differenceRow s).coeff 1 * A s *
    ((differenceRow s).coeff 1 + A s) *
    (auxC s * (auxC s - (differenceRow s).coeff 1 * A s * ((differenceRow s).coeff 1 + A s)) -
      ((differenceRow s).coeff 1 ^ 2 + (differenceRow s).coeff 1 * A s + A s ^ 2) ^ 3) = _
  rw [(differenceRow_head s).2, B_append_zero]
  ring

variable {s : List (ZMod 3)} {m : ℕ}

private theorem weaken {f : (ZMod 3)[X]} {i j : ℕ} (hf : (j : ℕ∞) ≤ f.trailingDegree)
    (h : i ≤ j) : (i : ℕ∞) ≤ f.trailingDegree :=
  (ENat.coe_le_coe.mpr h).trans hf

private theorem zero_product_bounds (hm : 0 < m) (ha : d s = m) (hb : ↑(2*m : ℕ) ≤ e s) :
    ↑(4*m : ℕ) ≤ (A s * B s * (A s + B s)).trailingDegree ∧
    (A s * B s * (A s + B s)).coeff (4*m) = (B s).coeff (2*m) := by
  have h := (d_eq_iff _ _).mp ha
  have hb' : ↑(2*m : ℕ) ≤ (B s).trailingDegree := hb
  have hs := order_add_ge h.ge (weaken hb' (by omega))
  have hz := le_order_iff.mp hb' m (by omega)
  have hp := coeff_mul_of_order_ge (order_mul_ge h.ge hb') hs
  rw [coeff_mul_of_order_ge h.ge hb', coeff_add, hz, add_zero, mul_right_comm ((A s).coeff m),
    ← pow_two, ZMod.pow_card_sub_one_eq_one h.coeff_ne_zero, one_mul] at hp
  rw [show 4*m = m + 2*m + m by omega]
  exact ⟨order_mul_ge (order_mul_ge h.ge hb') hs, hp⟩

/-- At the zero child the auxiliary correction starts no earlier than 10m. -/
theorem auxC_zero_precision (hm : 0 < m) (ha : d s = m) (hb : ↑(2*m : ℕ) ≤ e s)
    (hc : ↑(3*m : ℕ) ≤ (auxC s).trailingDegree) :
    ↑(10*m : ℕ) ≤ (auxC (s ++ [0]) - (differenceRow s).coeff 3).trailingDegree := by
  have h := (d_eq_iff _ _).mp ha
  have hb' : ↑(2*m : ℕ) ≤ (B s).trailingDegree := hb
  have hp := (zero_product_bounds hm ha hb).1
  have hj : ↑(3*m : ℕ) ≤ (B (s ++ [0])).trailingDegree := by
    rw [B_append_zero]
    exact order_sub_ge hc (weaken hp (by omega))
  have hq := order_add_ge (order_add_ge (weaken (order_pow_ge hb' 2) (i := 2*m) (by omega))
    (weaken (order_mul_ge hb' h.ge) (by omega))) h.sq.ge
  have hg := order_sub_ge (order_mul_ge hc hj) (weaken (order_pow_ge hq 3) (by omega))
  rw [auxC_append_zero, add_sub_cancel_left, show 10*m = 4*m + (3*m + 3*m) by omega]
  exact order_mul_ge hp hg

/-- Two comparisons at the predecessor explain the opposite coefficients.
The fourth coordinate is that of the difference row, not a normalized ghost. -/
theorem symmetry_from_predecessor (hm : 0 < m) (ha : d s = m) (hb : ↑(2*m : ℕ) ≤ e s)
    (hc : ↑(4*m : ℕ) < (auxC s - A s ^ 3).trailingDegree)
    (hd : ↑(6*m : ℕ) < ((differenceRow s).coeff 3 - B s ^ 3).trailingDegree) :
    d (s ++ [0]) = m ∧ ↑(3*m : ℕ) ≤ e (s ++ [0]) ∧
    ↑(6*m : ℕ) ≤ (auxC (s ++ [0])).trailingDegree ∧
    ↑(4*m : ℕ) ≤ (K (s ++ [0])).trailingDegree ∧
    (K (s ++ [0])).coeff (4*m) = -(B s).coeff (2*m) ∧
    (auxC (s ++ [0])).coeff (6*m) = (B s).coeff (2*m) := by
  have h := (d_eq_iff _ _).mp ha
  have hb' : ↑(2*m : ℕ) ≤ (B s).trailingDegree := hb
  have hc' : ↑(3*m : ℕ) ≤ (auxC s).trailingDegree := by
    have ht := order_add_ge (weaken hc.le (i := 3*m) (by omega)) (order_pow_ge h.ge 3)
    rwa [sub_add_cancel] at ht
  have he : d s < e s := by
    rw [ha]
    exact (ENat.coe_lt_coe.mpr (by omega : m < 2*m)).trans_le hb
  obtain ⟨hp, hp'⟩ := zero_product_bounds hm ha hb
  have hj : ↑(3*m : ℕ) ≤ e (s ++ [0]) := by
    rw [e, B_append_zero]
    exact order_sub_ge hc' (weaken hp (by omega))
  have hk : K (s ++ [0]) = (auxC s - A s ^ 3) - A s * B s * (A s + B s) - B s ^ 3 := by
    rw [K, A, U_append_zero, B_append_zero, add_pow_char _ _ 3]
    ring
  have hcube := order_pow_ge hb' 3
  have hu (i : ℕ) (hi : i ≤ 6*m) : (auxC (s ++ [0])).coeff i = (B s ^ 3).coeff i := by
    have hl := le_order_iff.mp (auxC_zero_precision hm ha hb hc') i (by omega)
    have hr := lt_order_iff.mp hd i hi
    rw [coeff_sub, sub_eq_zero] at hl hr
    exact hl.trans hr
  refine ⟨(d_append_zero_of_ne he.ne).trans ((min_eq_left he.le).trans ha), hj,
    le_order_iff.mpr ?_, ?_, ?_, ?_⟩
  · intro i hi
    rw [hu i hi.le, le_order_iff.mp hcube i (by omega)]
  · rw [hk]
    exact order_sub_ge (order_sub_ge hc.le hp) (weaken hcube (by omega))
  · rw [hk, coeff_sub, coeff_sub, lt_order_iff.mp hc _ le_rfl, hp',
      le_order_iff.mp hcube _ (by omega), sub_zero, zero_sub]
  · rw [hu _ le_rfl, pow_succ, show 6*m = (2*m + 2*m) + 2*m by omega, pow_two,
      coeff_mul_of_order_ge (order_mul_ge hb' hb') hb', coeff_mul_of_order_ge hb' hb',
      ← pow_two, ← pow_succ, ZMod.pow_card]

/-- Under the predecessor comparisons the repeated digit must be opposite
to the first B coefficient of a tied predecessor. If e > 2m neither works. -/
theorem repeat_after_zero_iff {b : ZMod 3} (hs : IsSign b)
    (hm : 0 < m) (ha : d s = m) (hb : ↑(2*m : ℕ) ≤ e s)
    (hc : ↑(4*m : ℕ) < (auxC s - A s ^ 3).trailingDegree)
    (hd : ↑(6*m : ℕ) < ((differenceRow s).coeff 3 - B s ^ 3).trailingDegree) :
    ↑(6*m : ℕ) < d (s ++ [0,b,b]) ↔ b = -(B s).coeff (2*m) := by
  obtain ⟨hx, _, hu, hk, hk', hu'⟩ := symmetry_from_predecessor hm ha hb hc hd
  have h := repeat_gt_iff_of_symmetry hs hm hx hu hk (by rw [hk', hu', neg_neg])
  rwa [List.append_assoc, hk'] at h

end WittCarryAtlas.Ternary
