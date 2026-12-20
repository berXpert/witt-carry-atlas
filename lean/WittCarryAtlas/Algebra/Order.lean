import Mathlib.Algebra.Polynomial.RingDivision

/-!
# Order at the origin

The formal parameter is `Polynomial.X`. Mathlib's `trailingDegree` takes values
in `ℕ∞`, with value `⊤` exactly at zero. `HasOrder` names its finite fibers.
-/

open Polynomial

namespace WittCarryAtlas

variable {K : Type*} [Field K] {f g : K[X]} {m n : ℕ}

/-- The first nonzero power of the formal variable in `f` is exactly `n`. -/
def HasOrder (f : K[X]) (n : ℕ) : Prop := f.trailingDegree = n

@[simp] theorem not_hasOrder_zero (n : ℕ) : ¬ HasOrder (0 : K[X]) n := by
  simp [HasOrder]

theorem HasOrder.coeff_ne_zero (hf : HasOrder f m) : f.coeff m ≠ 0 := by
  have h : f ≠ 0 := fun h => not_hasOrder_zero m (h ▸ hf)
  simpa only [natTrailingDegree_eq_of_trailingDegree_eq_some hf] using
    coeff_natTrailingDegree_ne_zero.mpr h

theorem hasOrder_iff : HasOrder f m ↔ (∀ i < m, f.coeff i = 0) ∧ f.coeff m ≠ 0 := by
  constructor
  · intro hf
    refine ⟨fun i hi => coeff_eq_zero_of_lt_trailingDegree ?_, hf.coeff_ne_zero⟩
    exact (ENat.coe_lt_coe.mpr hi).trans_eq hf.symm
  · rintro ⟨h, hm⟩
    refine le_antisymm (trailingDegree_le_of_ne_zero hm) (Finset.le_min ?_)
    exact fun i hi => ENat.coe_le_coe.mpr (le_of_not_gt fun him =>
      mem_support_iff.mp hi (h i him))

/-- A strict lower bound is a vanishing test, including for the zero polynomial. -/
theorem lt_order_iff : (m : ℕ∞) < f.trailingDegree ↔ ∀ i ≤ m, f.coeff i = 0 := by
  constructor
  · exact fun h i hi => coeff_eq_zero_of_lt_trailingDegree ((ENat.coe_le_coe.mpr hi).trans_lt h)
  · intro h
    apply WithTop.coe_lt_iff.mpr
    intro i hi
    exact lt_of_not_ge fun him => HasOrder.coeff_ne_zero hi (h i him)

theorem HasOrder.mul (hf : HasOrder f m) (hg : HasOrder g n) :
    HasOrder (f * g) (m + n) := by
  unfold HasOrder at *
  rw [trailingDegree_mul, hf, hg, ENat.coe_add]

theorem HasOrder.coeff_mul (hf : HasOrder f m) (hg : HasOrder g n) :
    (f * g).coeff (m + n) = f.coeff m * g.coeff n := by
  rw [← natTrailingDegree_eq_of_trailingDegree_eq_some hf,
    ← natTrailingDegree_eq_of_trailingDegree_eq_some hg,
    coeff_mul_natTrailingDegree_add_natTrailingDegree]
  rfl

theorem HasOrder.sq (hf : HasOrder f m) : HasOrder (f ^ 2) (2 * m) := by
  rw [pow_two, two_mul]
  exact hf.mul hf

theorem HasOrder.coeff_sq (hf : HasOrder f m) :
    (f ^ 2).coeff (2 * m) = f.coeff m ^ 2 := by
  rw [pow_two, two_mul, pow_two, ← natTrailingDegree_eq_of_trailingDegree_eq_some hf,
    coeff_mul_natTrailingDegree_add_natTrailingDegree]
  rfl

/-- Only the first two coefficients can contribute just above the square's order. -/
theorem HasOrder.coeff_sq_succ (hf : HasOrder f m) :
    (f ^ 2).coeff (2 * m + 1) = 2 * f.coeff m * f.coeff (m + 1) := by
  rw [pow_two, Polynomial.coeff_mul,
    Finset.Nat.sum_antidiagonal_eq_sum_range_succ fun i j => f.coeff i * f.coeff j]
  have hs : ({m, m + 1} : Finset ℕ) ⊆ Finset.range (2 * m + 1 + 1) := by
    intro i hi
    simp only [Finset.mem_insert, Finset.mem_singleton] at hi
    rw [Finset.mem_range]
    omega
  rw [← Finset.sum_subset hs]
  · rw [Finset.sum_insert (by simp), Finset.sum_singleton,
      show 2 * m + 1 - m = m + 1 by omega, show 2 * m + 1 - (m + 1) = m by omega,
      two_mul, add_mul, mul_comm (f.coeff (m + 1))]
  · intro i hi hout
    rw [Finset.mem_range] at hi
    simp only [Finset.mem_insert, Finset.mem_singleton] at hout
    have hz := (hasOrder_iff.mp hf).1
    by_cases h : i < m
    · rw [hz _ h, zero_mul]
    · rw [hz (2 * m + 1 - i) (by omega), mul_zero]

theorem HasOrder.sub_of_ne (hf : HasOrder f m) (hg : HasOrder g n) (hne : m ≠ n) :
    HasOrder (f - g) (min m n) := by
  obtain ⟨lf, cf⟩ := hasOrder_iff.mp hf
  obtain ⟨lg, cg⟩ := hasOrder_iff.mp hg
  apply hasOrder_iff.mpr
  constructor
  · intro i hi
    obtain ⟨im, in'⟩ := lt_min_iff.mp hi
    rw [coeff_sub, lf i im, lg i in', sub_zero]
  · rcases lt_or_gt_of_ne hne with h | h
    · simpa only [min_eq_left h.le, coeff_sub, lg m h, sub_zero] using cf
    · simpa only [min_eq_right h.le, coeff_sub, lf n h, zero_sub, neg_ne_zero] using cg

/-- The unequal-order rule also covers exactly one polynomial being zero. -/
theorem order_sub_of_ne (hne : f.trailingDegree ≠ g.trailingDegree) :
    (f - g).trailingDegree = min f.trailingDegree g.trailingDegree := by
  by_cases hf : f = 0
  · simp [hf]
  by_cases hg : g = 0
  · simp [hg]
  have hm := trailingDegree_eq_natTrailingDegree hf
  have hn := trailingDegree_eq_natTrailingDegree hg
  rw [hm, hn] at hne ⊢
  exact HasOrder.sub_of_ne hm hn (fun h => hne (congrArg Nat.cast h))

theorem HasOrder.sub_of_coeff_ne (hf : HasOrder f m) (hg : HasOrder g m)
    (hne : f.coeff m ≠ g.coeff m) : HasOrder (f - g) m := by
  apply hasOrder_iff.mpr
  constructor
  · intro i hi
    rw [coeff_sub, (hasOrder_iff.mp hf).1 i hi, (hasOrder_iff.mp hg).1 i hi, sub_zero]
  · rwa [coeff_sub, sub_ne_zero]

/-- At a tie the order rises exactly when the first coefficients agree.
The new order may be infinite. -/
theorem HasOrder.lt_sub_iff (hf : HasOrder f m) (hg : HasOrder g m) :
    (m : ℕ∞) < (f - g).trailingDegree ↔ f.coeff m = g.coeff m := by
  simp only [lt_order_iff, coeff_sub, sub_eq_zero]
  constructor
  · exact fun h => h m le_rfl
  · intro h i hi
    rcases hi.eq_or_lt with he | hl
    · rwa [he]
    · rw [(hasOrder_iff.mp hf).1 _ hl, (hasOrder_iff.mp hg).1 _ hl]

end WittCarryAtlas
