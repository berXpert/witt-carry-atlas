import WittCarryAtlas.Algebra.Order

/-! # Reading coefficients at lower bounds, including for zero polynomials -/

open Polynomial

namespace WittCarryAtlas

variable {F : Type*} [Field F] {f g : F[X]} {m n : ℕ}

theorem le_order_iff : (m : ℕ∞) ≤ f.trailingDegree ↔ ∀ i < m, f.coeff i = 0 := by
  constructor
  · exact fun h i hi => coeff_eq_zero_of_lt_trailingDegree ((ENat.coe_lt_coe.mpr hi).trans_le h)
  · intro h
    exact Finset.le_min fun i hi => ENat.coe_le_coe.mpr (le_of_not_gt fun him =>
      mem_support_iff.mp hi (h i him))

theorem order_add_ge (hf : (m : ℕ∞) ≤ f.trailingDegree) (hg : (m : ℕ∞) ≤ g.trailingDegree) :
    (m : ℕ∞) ≤ (f + g).trailingDegree := by
  refine le_order_iff.mpr fun i hi => ?_
  rw [coeff_add, le_order_iff.mp hf i hi, le_order_iff.mp hg i hi, add_zero]

theorem order_sub_ge (hf : (m : ℕ∞) ≤ f.trailingDegree) (hg : (m : ℕ∞) ≤ g.trailingDegree) :
    (m : ℕ∞) ≤ (f - g).trailingDegree := by
  rw [sub_eq_add_neg]
  exact order_add_ge hf (by rwa [trailingDegree_neg])

theorem order_mul_ge (hf : (m : ℕ∞) ≤ f.trailingDegree) (hg : (n : ℕ∞) ≤ g.trailingDegree) :
    ↑(m + n : ℕ) ≤ (f * g).trailingDegree := by
  rw [trailingDegree_mul, ENat.coe_add]
  exact add_le_add hf hg

theorem order_pow_ge (hf : (m : ℕ∞) ≤ f.trailingDegree) (k : ℕ) :
    ↑(k * m : ℕ) ≤ (f ^ k).trailingDegree := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [pow_succ, Nat.succ_mul]
    exact order_mul_ge ih hf

/-- A product at the sum of lower bounds has at most one contribution.
Neither factor needs a nonzero coefficient at its bound. -/
theorem coeff_mul_of_order_ge (hf : (m : ℕ∞) ≤ f.trailingDegree)
    (hg : (n : ℕ∞) ≤ g.trailingDegree) :
    (f * g).coeff (m + n) = f.coeff m * g.coeff n := by
  rw [coeff_mul, Finset.sum_eq_single_of_mem (m, n) (by simp)]
  intro ⟨i,j⟩ hij hne
  simp only [Finset.mem_antidiagonal] at hij
  by_cases hi : i < m
  · simp only [(le_order_iff.mp hf) i hi, zero_mul]
  · have hj : j < n := by
      by_contra! h
      exact hne (Prod.ext (by dsimp; omega) (by dsimp; omega))
    simp only [(le_order_iff.mp hg) j hj, mul_zero]

end WittCarryAtlas
