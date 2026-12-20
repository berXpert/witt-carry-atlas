import WittCarryAtlas.Witt.Append

/-! # The zero continuation over any prime field -/

open Polynomial

namespace WittCarryAtlas.Witt

variable {p : ℕ} [Fact p.Prime] {w : List (ZMod p)} {n : ℕ}

/-- The zero child vanishes exactly when the two polynomials are opposites. -/
theorem d_append_zero_eq_top_iff (w : List (ZMod p)) :
    d (w ++ [0]) = ⊤ ↔ A w = -B w := by
  rw [d, A, trailingDegree_eq_top, U_append_zero, add_eq_zero_iff_eq_neg]

/-- The smaller order survives on the zero branch, including when the other is infinite. -/
theorem d_append_zero_of_ne (hne : d w ≠ e w) :
    d (w ++ [0]) = min (d w) (e w) := by
  rw [d, A, U_append_zero, ← sub_neg_eq_add]
  rw [order_sub_of_ne, trailingDegree_neg]
  · rfl
  · rwa [trailingDegree_neg]

private theorem neg_B_order (he : e w = n) : HasOrder (-B w) n := by
  rw [HasOrder, trailingDegree_neg]
  exact he

/-- At equal finite orders, opposite first coefficients are necessary and
sufficient for a strict rise. No upper bound or finiteness is imposed. -/
theorem d_append_zero_gt_iff (hd : d w = n) (he : e w = n) :
    (n : ℕ∞) < d (w ++ [0]) ↔ (A w).coeff n = -(B w).coeff n := by
  rw [d, A, U_append_zero, ← sub_neg_eq_add,
    ((d_eq_iff w n).mp hd).lt_sub_iff (neg_B_order he), coeff_neg]

/-- Without cancellation the common order is preserved. -/
theorem d_append_zero_of_coeff_ne (hd : d w = n) (he : e w = n)
    (hne : (A w).coeff n ≠ -(B w).coeff n) : d (w ++ [0]) = n := by
  rw [d, A, U_append_zero, ← sub_neg_eq_add]
  exact ((d_eq_iff w n).mp hd).sub_of_coeff_ne (neg_B_order he) (by rwa [coeff_neg])

end WittCarryAtlas.Witt
