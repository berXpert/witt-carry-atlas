import WittCarryAtlas.Ternary.Recurrence
import Mathlib.Tactic.LinearCombination

/-! # Comparing opposite digits and their repeated continuations -/

open Polynomial WittVector

namespace WittCarryAtlas.Ternary

open Witt

section Coordinate

variable {R : Type*} [CommRing R]

private theorem first_sum (x : WittVector 3 R) (b : R) :
    (x + teichmuller 3 b).coeff 1 =
      x.coeff 1 - x.coeff 0 ^ 2 * b - x.coeff 0 * b ^ 2 := by
  have h : response x b 1 = response (teichmuller 3 (x.coeff 0)) b 1 := by
    apply response_congr
    intro i hi
    obtain rfl : i = 0 := by omega
    rfl
  rw [teichmuller_carry, response] at h
  linear_combination h

private theorem ghost_two (x : WittVector 3 R) :
    ghostComponent 2 x = x.coeff 0 ^ 9 + 3 * x.coeff 1 ^ 3 + 9 * x.coeff 2 := by
  rw [ghostComponent_apply, aeval_wittPolynomial]
  norm_num [Finset.sum_range_succ]

/-- Only the odd part in the appended digit is needed. Subtract the two
ghost equations before cancelling 9 in a characteristic-zero domain. -/
private theorem integral_difference [IsDomain R] [CharZero R] (x : WittVector 3 R) :
    (x + teichmuller 3 1).coeff 2 - (x + teichmuller 3 (-1)).coeff 2 =
      -2 * x.coeff 0 ^ 8 - 18 * x.coeff 0 ^ 6 - 28 * x.coeff 0 ^ 4 - 8 * x.coeff 0 ^ 2 +
        2 * x.coeff 0 ^ 2 * (x.coeff 1 - x.coeff 0) ^ 2 := by
  have eq (b : R) := map_add (ghostComponent 2) x (teichmuller 3 b)
  simp only [ghostComponent_teichmuller, ghost_two, first_sum, add_coeff_zero,
    teichmuller_coeff_zero] at eq
  apply mul_left_cancel₀ (show (9 : R) ≠ 0 by norm_num)
  linear_combination eq 1 - eq (-1)

/-- Difference at coordinate two after the two opposite perturbations. -/
theorem second_difference [CharP R 3] (x : WittVector 3 R) :
    (x + teichmuller 3 1).coeff 2 - (x + teichmuller 3 (-1)).coeff 2 =
      x.coeff 0 ^ 8 - x.coeff 0 ^ 4 + x.coeff 0 ^ 2 -
        x.coeff 0 ^ 2 * (x.coeff 1 - x.coeff 0) ^ 2 := by
  obtain ⟨y, rfl⟩ := WittVector.map_surjective (p := 3) (MvPolynomial.counit R)
    (MvPolynomial.counit_surjective R) x
  have h := congrArg (MvPolynomial.counit R) (integral_difference y)
  rw [map_sub, ← WittVector.map_coeff, ← WittVector.map_coeff, map_add, map_add,
    map_teichmuller, map_teichmuller, map_neg, map_one (MvPolynomial.counit R)] at h
  rw [h]
  simp only [WittVector.map_coeff, map_add, map_sub, map_mul, map_pow, map_neg, map_ofNat]
  let a := MvPolynomial.counit R (y.coeff 0)
  let c := MvPolynomial.counit R (y.coeff 1)
  have h3 : (3 : R) = 0 := by simpa using CharP.cast_eq_zero R 3
  linear_combination (-a ^ 8 - 6 * a ^ 6 - 9 * a ^ 4 - 3 * a ^ 2 + a ^ 2 * (c - a) ^ 2) * h3

end Coordinate

/-- The sum measures the failure of opposite children to be negatives. -/
theorem A_sibling_sum (w : List (ZMod 3)) :
    A (w ++ [1]) + A (w ++ [2]) = -B w := by
  change U (w ++ [1]) + U (w ++ [-1]) = -B w
  rw [U_append_sign w (Or.inl rfl), U_append_sign w (Or.inr rfl), map_neg, map_one]
  have h3 : (3 : (ZMod 3)[X]) = 0 := by simpa using CharP.cast_eq_zero (ZMod 3)[X] 3
  linear_combination B w * h3

theorem A_sibling_difference (w : List (ZMod 3)) :
    A (w ++ [1]) - A (w ++ [2]) = A w ^ 2 := by
  change U (w ++ [1]) - U (w ++ [-1]) = A w ^ 2
  rw [U_append_sign w (Or.inl rfl), U_append_sign w (Or.inr rfl), map_neg, map_one]
  have h3 : (3 : (ZMod 3)[X]) = 0 := by simpa using CharP.cast_eq_zero (ZMod 3)[X] 3
  linear_combination -(A w ^ 2) * h3

private theorem shifted_second (w : List (ZMod 3)) (b : ZMod 3) :
    U ((w ++ [b]) ++ [0]) =
      ((input w + teichmuller 3 X).shift (w.length + 1) + teichmuller 3 (C b)).coeff 2 := by
  rw [U_eq_coeff, input_append_zero, input_append_digit, add_right_comm,
    List.length_append, List.length_append]
  exact coeff_add_verschiebung_iterate _ _ (w.length + 1) 2

/-- The B rows of opposite siblings differ by a polynomial in their common parent's A and B. -/
theorem B_sibling_difference (w : List (ZMod 3)) :
    B (w ++ [1]) - B (w ++ [2]) =
      A w ^ 8 - A w ^ 4 - A w ^ 2 * B w ^ 2 := by
  let s := (input w + teichmuller 3 X).shift (w.length + 1)
  have h0 : s.coeff 0 = A w := by rw [shift_coeff, Nat.add_zero, A, U_eq_coeff]
  have h1 : s.coeff 1 - s.coeff 0 = B w := by rw [shift_coeff, shift_coeff, B_eq_sub_coeff]
  have he := second_difference s
  rw [h1, h0] at he
  change B (w ++ [1]) - B (w ++ [-1]) = _
  rw [B, B, shifted_second, shifted_second, A, A, U_append_sign w (Or.inl rfl),
    U_append_sign w (Or.inr rfl), map_neg, map_one]
  have h3 : (3 : (ZMod 3)[X]) = 0 := by simpa using CharP.cast_eq_zero (ZMod 3)[X] 3
  linear_combination he + A w ^ 2 * h3

/-- Repeating either sign removes the fourth power term in the sibling difference. -/
theorem repeated_difference (w : List (ZMod 3)) :
    A (w ++ [1, 1]) - A (w ++ [2, 2]) = A w ^ 8 + (1 - A w ^ 2) * B w ^ 2 := by
  rw [show w ++ [1, 1] = (w ++ [1]) ++ [1] by simp,
    show w ++ [2, 2] = (w ++ [2]) ++ [2] by simp, A, A,
    U_append_sign _ (Or.inl rfl), U_append_sign _ (b := 2) (Or.inr (by decide)),
    A, A, U_append_sign w (Or.inl rfl), U_append_sign w (b := 2) (Or.inr (by decide))]
  have h2 : (C 2 : (ZMod 3)[X]) = -1 := by
    rw [show (2 : ZMod 3) = -1 by decide, map_neg, map_one]
  rw [h2, map_one]
  have h3 : (3 : (ZMod 3)[X]) = 0 := by simpa using CharP.cast_eq_zero (ZMod 3)[X] 3
  linear_combination B_sibling_difference w - (A w ^ 4 + B w ^ 2) * h3

variable {w : List (ZMod 3)} {n m k : ℕ}

private theorem order_four (hd : d w = n) : HasOrder (A w ^ 4) (4 * n) := by
  have h := ((d_eq_iff w n).mp hd).sq.sq
  rwa [← pow_mul, ← mul_assoc] at h

private theorem high_terms (hd : d w = n) (he : e w = m)
    (ha : k < 8 * n) (hab : k < 2 * n + 2 * m) :
    (A w ^ 8).coeff k = 0 ∧ (A w ^ 2 * B w ^ 2).coeff k = 0 := by
  have h := (order_four hd).sq
  rw [← pow_mul, ← mul_assoc] at h
  have hp := ((d_eq_iff w n).mp hd).sq.mul ((e_eq_iff w m).mp he).sq
  exact ⟨(hasOrder_iff.mp h).1 k ha, (hasOrder_iff.mp hp).1 k hab⟩

/-- Below both bounds, either sibling's second row certifies the other. -/
theorem B_sibling_coeff (hd : d w = n) (he : e w = m)
    (ha : k < 4 * n) (hab : k < 2 * n + 2 * m) :
    (B (w ++ [1])).coeff k = (B (w ++ [2])).coeff k := by
  obtain ⟨h8, hp⟩ := high_terms hd he (by omega) hab
  rw [← sub_eq_zero, ← coeff_sub, B_sibling_difference, coeff_sub, coeff_sub, h8, hp,
    (hasOrder_iff.mp (order_four hd)).1 k ha, sub_zero, sub_zero]

/-- Transfer the first nonzero coefficient of the second response from
the digit 1 to the digit 2 when it lies inside the agreement range. -/
theorem B_sibling_first {c : ZMod 3} (hd : d w = n) (he : e w = m)
    (ha : k < 4 * n) (hab : k < 2 * n + 2 * m)
    (h : e (w ++ [1]) = k ∧ (B (w ++ [1])).coeff k = c) :
    e (w ++ [2]) = k ∧ (B (w ++ [2])).coeff k = c := by
  have ho := (e_eq_iff _ _).mp h.1
  have hc := B_sibling_coeff hd he ha hab
  refine ⟨hasOrder_iff.mpr ⟨?_, hc ▸ ho.coeff_ne_zero⟩, hc.symm.trans h.2⟩
  intro i hi
  rw [← B_sibling_coeff hd he (hi.trans ha) (hi.trans hab)]
  exact (hasOrder_iff.mp ho).1 i hi

/-- The agreement bounds are sharp for positive finite first order.
The two negative terms add to +1 at their common first degree. -/
theorem B_sibling_separation (hd : d w = n) (he : e w = m) (hn : 0 < n) :
    HasOrder (B (w ++ [1]) - B (w ++ [2])) (min (4 * n) (2 * n + 2 * m)) ∧
      (B (w ++ [1]) - B (w ++ [2])).coeff (min (4 * n) (2 * n + 2 * m)) =
        if n = m then 1 else -1 := by
  have ha := ((d_eq_iff w n).mp hd).sq
  have hb := ((e_eq_iff w m).mp he).sq
  have h4 : (A w ^ 4).coeff (4 * n) = 1 := by
    have h := ha.coeff_sq
    rw [← pow_mul, ← mul_assoc, ZMod.pow_card_sub_one_eq_one ha.coeff_ne_zero] at h
    exact h
  have hp : (A w ^ 2 * B w ^ 2).coeff (2 * n + 2 * m) = 1 := by
    rw [ha.coeff_mul hb, ((d_eq_iff w n).mp hd).coeff_sq, ((e_eq_iff w m).mp he).coeff_sq,
      ZMod.pow_card_sub_one_eq_one ((d_eq_iff w n).mp hd).coeff_ne_zero,
      ZMod.pow_card_sub_one_eq_one ((e_eq_iff w m).mp he).coeff_ne_zero, one_mul]
  have h8 := (order_four hd).sq
  rw [← pow_mul, ← mul_assoc] at h8
  norm_num only [Nat.reduceMul] at h8
  have hc : (B (w ++ [1]) - B (w ++ [2])).coeff (min (4 * n) (2 * n + 2 * m)) =
      if n = m then 1 else -1 := by
    rw [B_sibling_difference, coeff_sub, coeff_sub, (hasOrder_iff.mp h8).1 _ (by omega)]
    rcases lt_trichotomy n m with h | h | h
    · rw [min_eq_left (by omega : 4 * n ≤ 2 * n + 2 * m), h4,
        (hasOrder_iff.mp (ha.mul hb)).1 _ (by omega), if_neg h.ne, sub_zero, zero_sub]
    · rw [show 2 * n + 2 * m = 4 * n by omega] at hp ⊢
      rw [min_self, h4, hp, if_pos h]
      decide
    · rw [min_eq_right (by omega : 2 * n + 2 * m ≤ 4 * n),
        (hasOrder_iff.mp (order_four hd)).1 _ (by omega), hp, if_neg h.ne', sub_zero, zero_sub]
  refine ⟨hasOrder_iff.mpr ⟨?_, ne_of_eq_of_ne hc (by split <;> decide)⟩, hc⟩
  intro i hi
  rw [coeff_sub, B_sibling_coeff hd he (lt_min_iff.mp hi).1 (lt_min_iff.mp hi).2, sub_self]

/-- Through this range the difference between the repeated continuations
is controlled solely by the common prefix's second response. -/
theorem repeated_difference_coeff (hd : d w = n) (he : e w = m)
    (ha : k < 8 * n) (hab : k < 2 * n + 2 * m) :
    (A (w ++ [1, 1])).coeff k - (A (w ++ [2, 2])).coeff k = (B w ^ 2).coeff k := by
  obtain ⟨h8, hp⟩ := high_terms hd he ha hab
  rw [← coeff_sub, repeated_difference, sub_mul, one_mul, coeff_add, coeff_sub, h8, hp,
    sub_zero, zero_add]

/-- For finite orders with e < 4d, the first separation is at 2e,
with coefficient one regardless of the sign of the first coefficient of B. -/
theorem repeated_difference_order (hd : d w = n) (he : e w = m)
    (hm : m < 4 * n) :
    HasOrder (A (w ++ [1, 1]) - A (w ++ [2, 2])) (2 * m) ∧
      (A (w ++ [1, 1]) - A (w ++ [2, 2])).coeff (2 * m) = 1 := by
  have hB := (e_eq_iff w m).mp he
  have hc : (A (w ++ [1, 1]) - A (w ++ [2, 2])).coeff (2 * m) = 1 := by
    rw [coeff_sub, repeated_difference_coeff hd he (by omega) (by omega), hB.coeff_sq]
    exact ZMod.pow_card_sub_one_eq_one hB.coeff_ne_zero
  refine ⟨hasOrder_iff.mpr ⟨?_, ne_of_eq_of_ne hc one_ne_zero⟩, hc⟩
  intro i hi
  rw [coeff_sub, repeated_difference_coeff hd he (by omega) (by omega)]
  exact (hasOrder_iff.mp hB.sq).1 i hi

/-- For positive first order and finite second order, the mixed term is
strictly later than the minimum. At equality both pure powers contribute
one, giving minus one in characteristic three. -/
theorem repeated_separation (hd : d w = n) (he : e w = m) (hn : 0 < n) :
    HasOrder (A (w ++ [1, 1]) - A (w ++ [2, 2])) (min (8 * n) (2 * m)) ∧
      (A (w ++ [1, 1]) - A (w ++ [2, 2])).coeff (min (8 * n) (2 * m)) =
        if m = 4 * n then -1 else 1 := by
  by_cases hlt : m < 4 * n
  · rw [min_eq_right (by omega : 2 * m ≤ 8 * n), if_neg hlt.ne]
    exact repeated_difference_order hd he hlt
  rw [min_eq_left (by omega : 8 * n ≤ 2 * m), repeated_difference, sub_mul, one_mul]
  have h4 := order_four hd
  have h8 := h4.sq
  have hc8 := h4.coeff_sq
  rw [← pow_mul, ← mul_assoc] at h8 hc8
  norm_num only [Nat.reduceMul] at h8 hc8
  have hB := (e_eq_iff w m).mp he
  have hp := ((d_eq_iff w n).mp hd).sq.mul hB.sq
  have hc : (A w ^ 8 + (B w ^ 2 - A w ^ 2 * B w ^ 2)).coeff (8 * n) =
      if m = 4 * n then -1 else 1 := by
    rw [coeff_add, coeff_sub, (hasOrder_iff.mp hp).1 _ (by omega), sub_zero,
      hc8, ZMod.pow_card_sub_one_eq_one h4.coeff_ne_zero]
    split
    · next h =>
        rw [show 8 * n = 2 * m by omega, hB.coeff_sq,
          ZMod.pow_card_sub_one_eq_one hB.coeff_ne_zero]
        decide
    · rw [(hasOrder_iff.mp hB.sq).1 _ (by omega), add_zero]
  refine ⟨hasOrder_iff.mpr ⟨?_, ne_of_eq_of_ne hc (by split <;> decide)⟩, hc⟩
  intro i hi
  rw [coeff_add, coeff_sub, (hasOrder_iff.mp h8).1 _ hi,
    (hasOrder_iff.mp hB.sq).1 _ (by omega), (hasOrder_iff.mp hp).1 _ (by omega),
    sub_zero, add_zero]

end WittCarryAtlas.Ternary
