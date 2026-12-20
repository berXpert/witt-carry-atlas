import WittCarryAtlas.Algebra.Order
import Mathlib.FieldTheory.Finite.Basic

/-!
# The two signs over 𝔽₃

Here `A` and `B` are arbitrary polynomials. No recurrence or existence of a
Witt word realizing the pair is assumed.
-/

open Polynomial

namespace WittCarryAtlas.Ternary

/-- The two nonzero ternary digits, viewed in the coefficient field. -/
def IsSign (b : ZMod 3) : Prop := b = 1 ∨ b = -1

variable {A B : (ZMod 3)[X]} {d e : ℕ} {b : ZMod 3}

private theorem sign_of_ne_zero (hb : b ≠ 0) : IsSign b :=
  sq_eq_one_iff.mp (ZMod.pow_card_sub_one_eq_one hb)

private theorem scaled_sq_order (hA : HasOrder A d) (hb : IsSign b) :
    HasOrder (C b * A ^ 2) (2 * d) := by
  have h : b ≠ 0 := by rcases hb with rfl | rfl <;> simp
  unfold HasOrder
  rw [trailingDegree_mul, trailingDegree_C h, zero_add]
  exact hA.sq

/-- Away from a tie both signs give the same finite order. -/
theorem order_of_ne (hA : HasOrder A d) (hB : HasOrder B e)
    (hne : e ≠ 2 * d) (hb : IsSign b) :
    HasOrder (B - C b * A ^ 2) (min e (2 * d)) :=
  hB.sub_of_ne (scaled_sq_order hA hb) hne

private theorem scaled_sq_coeff (hA : HasOrder A d) (b : ZMod 3) :
    (C b * A ^ 2).coeff (2 * d) = b := by
  have h : A.coeff d ^ 2 = 1 := ZMod.pow_card_sub_one_eq_one hA.coeff_ne_zero
  rw [coeff_C_mul, hA.coeff_sq, h, mul_one]

/-- Even without a tie, the coefficient test determines the scalar uniquely. -/
theorem cancels_iff (hA : HasOrder A d) :
    (B - C b * A ^ 2).coeff (2 * d) = 0 ↔ b = B.coeff (2 * d) := by
  rw [coeff_sub, scaled_sq_coeff hA, sub_eq_zero, eq_comm]

/-- At a tie the unique cancelling scalar is a sign. -/
theorem unique_cancelling_sign (hA : HasOrder A d) (hB : HasOrder B (2 * d)) :
    ∃! b : ZMod 3, IsSign b ∧ (B - C b * A ^ 2).coeff (2 * d) = 0 := by
  refine ⟨B.coeff (2 * d), ⟨sign_of_ne_zero hB.coeff_ne_zero, (cancels_iff hA).mpr rfl⟩, ?_⟩
  exact fun _ hb => (cancels_iff hA).mp hb.2

/-- The cancelling choice raises the order, possibly to infinity. -/
theorem order_gt_iff (hA : HasOrder A d) (hB : HasOrder B (2 * d)) (hb : IsSign b) :
    ((2 * d : ℕ) : ℕ∞) < (B - C b * A ^ 2).trailingDegree ↔ b = B.coeff (2 * d) := by
  rw [hB.lt_sub_iff (scaled_sq_order hA hb), scaled_sq_coeff hA, eq_comm]

/-- The other sign preserves the tied order. -/
theorem order_of_other_sign (hA : HasOrder A d) (hB : HasOrder B (2 * d))
    (hb : IsSign b) (hne : b ≠ B.coeff (2 * d)) :
    HasOrder (B - C b * A ^ 2) (2 * d) := by
  apply hB.sub_of_coeff_ne (scaled_sq_order hA hb)
  rwa [scaled_sq_coeff hA, ne_comm]

/-- The polynomial classification test compares extended orders, so a zero
on either side still detects a tie. -/
theorem tie_iff_orders_ne (hA : HasOrder A d) (hB : HasOrder B e) :
    e = 2 * d ↔ (B - C 1 * A ^ 2).trailingDegree ≠ (B - C (-1) * A ^ 2).trailingDegree := by
  have hp : IsSign 1 := Or.inl rfl
  have hm : IsSign (-1) := Or.inr rfl
  constructor
  · rintro rfl
    have hne : (1 : ZMod 3) ≠ -1 := by decide
    rcases sign_of_ne_zero hB.coeff_ne_zero with h | h
    · have ho := order_of_other_sign hA hB hm (by rw [h]; exact hne.symm)
      exact (lt_of_eq_of_lt ho ((order_gt_iff hA hB hp).mpr h.symm)).ne'
    · have ho := order_of_other_sign hA hB hp (by rw [h]; exact hne)
      exact (lt_of_eq_of_lt ho ((order_gt_iff hA hB hm).mpr h.symm)).ne
  · intro h
    by_contra hne
    exact h ((order_of_ne hA hB hne hp).trans (order_of_ne hA hB hne hm).symm)

end WittCarryAtlas.Ternary
