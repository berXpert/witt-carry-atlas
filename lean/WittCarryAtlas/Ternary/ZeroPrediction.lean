import WittCarryAtlas.Ternary.Difference

/-! # The exact obstruction to the proposed zero transition when d > e -/

open Polynomial

namespace WittCarryAtlas.Ternary

open Witt

variable {w : List (ZMod 3)} {n m : ℕ}

/-- If the first response is zero there is no first coefficient to negate.
The second response prediction at infinity would require C = 0. -/
theorem zero_of_d_top (hd : d w = ⊤) :
    d (w ++ [0]) = e w ∧ B (w ++ [0]) = auxC w := by
  have ha : A w = 0 := trailingDegree_eq_top.mp hd
  rw [d, A, U_append_zero, B_append_zero, ha, zero_add, zero_mul, zero_mul, sub_zero]
  exact ⟨rfl, rfl⟩

/-- The first response prediction is unconditional. -/
theorem zero_first_of_gt (hd : d w = n) (he : e w = m) (hlt : m < n) :
    d (w ++ [0]) = m ∧ (A (w ++ [0])).coeff m = (B w).coeff m := by
  have h : e w < d w := by rw [hd, he]; exact ENat.coe_lt_coe.mpr hlt
  refine ⟨(d_append_zero_of_ne h.ne').trans ((min_eq_right h.le).trans he), ?_⟩
  rw [A, U_append_zero, coeff_add, (hasOrder_iff.mp ((d_eq_iff w n).mp hd)).1 _ hlt, zero_add]

/-- The product AB(A+B) contributes the first coefficient of A, since the
two other first coefficients multiply to one. -/
theorem zero_product (hd : d w = n) (he : e w = m) (hlt : m < n) :
    HasOrder (A w * B w * (A w + B w)) (n + 2 * m) ∧
      (A w * B w * (A w + B w)).coeff (n + 2 * m) = (A w).coeff n := by
  have ha := (d_eq_iff w n).mp hd
  have hb := (e_eq_iff w m).mp he
  obtain ⟨hd', hc⟩ := zero_first_of_gt hd he hlt
  have hu := (d_eq_iff _ m).mp hd'
  rw [← U_append_zero, two_mul, ← add_assoc]
  refine ⟨(ha.mul hb).mul hu, ?_⟩
  rw [(ha.mul hb).coeff_mul hu, ha.coeff_mul hb, hc, mul_assoc, ← pow_two,
    ZMod.pow_card_sub_one_eq_one hb.coeff_ne_zero, mul_one]

/-- The proposed transition under the strict auxiliary bound. The bound
allows the auxiliary coordinate to vanish identically. -/
theorem zero_of_aux_gt (hd : d w = n) (he : e w = m) (hlt : m < n)
    (hC : ((n + 2 * m : ℕ) : ℕ∞) < (auxC w).trailingDegree) :
    d (w ++ [0]) = m ∧ e (w ++ [0]) = ↑(n + 2 * m) ∧
      (B (w ++ [0])).coeff (n + 2 * m) = -(A w).coeff n := by
  obtain ⟨hp, hc⟩ := zero_product hd he hlt
  refine ⟨(zero_first_of_gt hd he hlt).1, ?_, ?_⟩
  · rw [e, B_append_zero, order_sub_of_ne (hC.ne' ∘ fun h => h.trans hp),
      hp, min_eq_right hC.le]
  · rw [B_append_zero, coeff_sub, lt_order_iff.mp hC _ le_rfl, hc, zero_sub]

/-- For both predictions together this bound is also necessary. -/
theorem zero_iff_aux_gt (hd : d w = n) (he : e w = m) (hlt : m < n) :
    (d (w ++ [0]) = m ∧ e (w ++ [0]) = ↑(n + 2 * m) ∧
      (B (w ++ [0])).coeff (n + 2 * m) = -(A w).coeff n) ↔
      ((n + 2 * m : ℕ) : ℕ∞) < (auxC w).trailingDegree := by
  refine ⟨?_, zero_of_aux_gt hd he hlt⟩
  rintro ⟨_, he', hc⟩
  obtain ⟨hp, hp'⟩ := zero_product hd he hlt
  have hn : HasOrder (-(A w * B w * (A w + B w))) (n + 2 * m) := by
    rw [HasOrder, trailingDegree_neg]
    exact hp
  have h := (((e_eq_iff _ _).mp he').lt_sub_iff hn).mpr (by rw [hc, coeff_neg, hp'])
  rwa [B_append_zero, sub_neg_eq_add, sub_add_cancel] at h

/-- At a finite zero-branch tie followed by a strict rise, the product
vanishes through 3n. This includes an identically zero first response. -/
theorem zero_second_of_rise (hd : d w = n) (he : e w = n)
    (hr : (n : ℕ∞) < d (w ++ [0])) (hc : HasOrder (auxC w) (3 * n)) :
    e (w ++ [0]) = ↑(3 * n) ∧
      (B (w ++ [0])).coeff (3 * n) = (auxC w).coeff (3 * n) := by
  have hp := ((d_eq_iff _ _).mp hd).mul ((e_eq_iff _ _).mp he)
  have h : ((3 * n : ℕ) : ℕ∞) < (A w * B w * (A w + B w)).trailingDegree := by
    rw [← U_append_zero, trailingDegree_mul, hp, show 3 * n = n + n + n by omega,
      ENat.coe_add (n + n) n]
    exact (ENat.add_lt_add_iff_left (ENat.coe_ne_top _)).mpr hr
  rw [e, B_append_zero, order_sub_of_ne (fun h' => h.ne (hc.symm.trans h')),
    hc, min_eq_left h.le, coeff_sub, lt_order_iff.mp h _ le_rfl, sub_zero]
  exact ⟨rfl, rfl⟩

end WittCarryAtlas.Ternary
