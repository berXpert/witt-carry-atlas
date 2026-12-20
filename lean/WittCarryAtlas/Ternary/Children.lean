import WittCarryAtlas.Ternary.Recurrence

/-! # Orders of the two nonzero children of a ternary Witt word -/

open Polynomial

namespace WittCarryAtlas.Ternary

open Witt

variable {w : List (ZMod 3)} {b : ZMod 3} {n : ℕ}

/-- Away from a tie, both signs give the smaller order. This includes a
zero input term, whose order is infinite. -/
theorem d_append_sign_of_ne (hb : IsSign b) (hne : e w ≠ 2 * d w) :
    d (w ++ [b]) = min (e w) (2 * d w) := by
  have hb0 : b ≠ 0 := by rcases hb with rfl | rfl <;> simp
  have hs : (C b * A w ^ 2).trailingDegree = 2 * d w := by
    rw [trailingDegree_mul, trailingDegree_C hb0, zero_add, pow_two, trailingDegree_mul, two_mul]
    rfl
  change (U (w ++ [b])).trailingDegree = _
  rw [U_append_sign w hb, ← hs]
  exact order_sub_of_ne (by rwa [hs])

/-- When the square comes first, both the order and the sign are fixed.
The second response may vanish identically. -/
theorem first_of_square_lt (hd : d w = n) (hlt : ↑(2 * n : ℕ) < e w) (hb : IsSign b) :
    d (w ++ [b]) = ↑(2 * n : ℕ) ∧ (A (w ++ [b])).coeff (2 * n) = -b := by
  have h : 2 * d w = ↑(2 * n : ℕ) := by rw [hd, Nat.cast_mul, Nat.cast_ofNat]
  have ha := (d_eq_iff _ _).mp hd
  constructor
  · rw [d_append_sign_of_ne hb (by rw [h]; exact hlt.ne'), h, min_eq_right hlt.le]
  · rw [A, U_append_sign w hb, coeff_sub, coeff_C_mul, lt_order_iff.mp hlt _ le_rfl,
      ha.coeff_sq, ZMod.pow_card_sub_one_eq_one ha.coeff_ne_zero, mul_one, zero_sub]

/-- Complete cancellation is distinct from a rise to a higher finite order. -/
theorem d_append_sign_eq_top_iff (w : List (ZMod 3)) (hb : IsSign b) :
    d (w ++ [b]) = ⊤ ↔ B w = C b * A w ^ 2 := by
  rw [d, A, trailingDegree_eq_top, U_append_sign w hb, sub_eq_zero]

/-- At a finite tie the first coefficient of B identifies the higher child. -/
theorem d_append_sign_gt_iff (hd : d w = n) (he : e w = ↑(2 * n : ℕ)) (hb : IsSign b) :
    ↑(2 * n : ℕ) < d (w ++ [b]) ↔ b = (B w).coeff (2 * n) := by
  rw [d, A, U_append_sign w hb]
  exact order_gt_iff ((d_eq_iff w n).mp hd) ((e_eq_iff w _).mp he) hb

/-- The other digit has exact order twice the parent order. -/
theorem d_append_other_sign (hd : d w = n) (he : e w = ↑(2 * n : ℕ)) (hb : IsSign b)
    (hne : b ≠ (B w).coeff (2 * n)) :
    d (w ++ [b]) = ↑(2 * n : ℕ) := by
  rw [d, A, U_append_sign w hb]
  exact order_of_other_sign ((d_eq_iff w n).mp hd) ((e_eq_iff w _).mp he) hb hne

/-- Exactly one nonzero digit raises the order at a finite tie. -/
theorem unique_cancelling_digit (hd : d w = n) (he : e w = ↑(2 * n : ℕ)) :
    ∃! b : ZMod 3, IsSign b ∧ ↑(2 * n : ℕ) < d (w ++ [b]) := by
  have hA := (d_eq_iff w n).mp hd
  have hB := (e_eq_iff w _).mp he
  obtain ⟨b, ⟨hb, hc⟩, hu⟩ := unique_cancelling_sign hA hB
  refine ⟨b, ⟨hb, (d_append_sign_gt_iff hd he hb).mpr ((cancels_iff hA).mp hc)⟩, ?_⟩
  rintro c ⟨hs, hgt⟩
  exact hu c ⟨hs, (cancels_iff hA).mpr ((d_append_sign_gt_iff hd he hs).mp hgt)⟩

/-- The children differ in order exactly at a finite tie. If both parent
terms vanish, the two infinite orders do not constitute a finite tie. -/
theorem children_ne_iff_finite_tie (w : List (ZMod 3)) :
    d (w ++ [1]) ≠ d (w ++ [-1]) ↔ ∃ n : ℕ, d w = n ∧ e w = ↑(2 * n : ℕ) := by
  have hp : IsSign 1 := Or.inl rfl
  have hm : IsSign (-1) := Or.inr rfl
  constructor
  · intro h
    have ht : e w = 2 * d w := by
      by_contra hne
      exact h ((d_append_sign_of_ne hp hne).trans (d_append_sign_of_ne hm hne).symm)
    by_cases hd : d w = ⊤
    · have ha : A w = 0 := trailingDegree_eq_top.mp hd
      exfalso
      apply h
      rw [d, d, A, A, U_append_sign w hp, U_append_sign w hm, ha]
      simp
    obtain ⟨n, hn⟩ := ENat.ne_top_iff_exists.mp hd
    exact ⟨n, hn.symm, by rw [ht, ← hn]; rfl⟩
  · rintro ⟨n, hd, he⟩
    rw [d, d, A, A, U_append_sign w hp, U_append_sign w hm]
    exact (tie_iff_orders_ne ((d_eq_iff w n).mp hd) ((e_eq_iff w _).mp he)).mp rfl

end WittCarryAtlas.Ternary
