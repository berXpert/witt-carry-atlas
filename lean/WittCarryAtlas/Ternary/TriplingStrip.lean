import WittCarryAtlas.Ternary.TriplingProduct
import Mathlib.Algebra.Polynomial.Expand

/-! # Removing indices prime to three before division -/
noncomputable section
open Polynomial Finset

namespace WittCarryAtlas.Ternary
open Witt
local notation "R" => integralAt 3
local notation "Z" => negligible 3
variable {B D k j : ℕ} {b : ℤ}

def triplingDelta (j : ℕ) (b : ℤ) : ℚ[X] :=
  scalarD (j+2) b - expand ℚ 3 (scalarD j b)

private theorem strip {n : ℕ} (hn : ∃ a : ℕ, n = 3^a) (hk : k ≤ n) (c : ℕ) :
    ∃ z ∈ R, scalarProduct (3*(3*c*n)) (3*k) =
      scalarProduct (3*c*n) k + 9*(n : ℚ)*z := by
  let f (i : ℕ) := 1 - (↑(3*(3*c*n) : ℕ) : ℚ)/i
  have he : scalarProduct (3*c*n) k = ∏ i ∈ Ico 1 (3*k) with 3 ∣ i, f i := by
    apply prod_bij (fun i _ => 3*i)
    · intro i hi
      simp at hi
      exact mem_filter.mpr ⟨mem_Ico.mpr (by omega),dvd_mul_right _ _⟩
    · intro i hi j hj h; omega
    · intro i hi
      obtain ⟨hi,d,rfl⟩ := mem_filter.mp hi
      exact ⟨d,mem_Ico.mpr (by have := mem_Ico.mp hi; omega),rfl⟩
    · intro i hi
      unfold f
      push_cast
      rw [mul_div_mul_left _ _ (by norm_num : (3 : ℚ) ≠ 0)]
  have hm : scalarProduct (3*c*n) k ∈ R := by
    obtain ⟨x,hx,ex⟩ := scalarProduct_basic hn (by omega : k ≤ 3*n) 3 c
    rw [ex]; exact (R).add_mem (R).one_mem ((R).mul_mem (natCast_mem _ _) hx)
  have hh : (9*(n : ℚ)) ∈ R := (R).mul_mem (natCast_mem _ 9) (natCast_mem _ _)
  obtain ⟨z,hz,h⟩ := prod_precision ((Ico 1 (3*k)).filter fun i => ¬3 ∣ i) hh f (by
    intro i hi
    refine ⟨-(c : ℚ)*(i : ℚ)⁻¹,(R).mul_mem ((R).neg_mem (natCast_mem _ _))
      (integralAt_inv (mem_filter.mp hi).2),?_⟩
    unfold f; push_cast; ring)
  refine ⟨_,(R).mul_mem hm hz,?_⟩
  change ∏ i ∈ Ico 1 (3*k), f i = _
  rw [← prod_filter_mul_prod_filter_not _ (fun i => 3 ∣ i), ← he,h]
  ring

theorem tripling_multiple (hb : b = 1 ∨ b = -1) (hk : 0 < k) (hle : k ≤ 3^j) :
    (triplingDelta j b).coeff (3*k) -
      (-(b : ℚ))^(k-1)*(productDelta (3^j) k / k) ∈ Z := by
  have hn : ∃ a : ℕ, 3^j = 3^a := ⟨_,rfl⟩
  obtain ⟨x,hx,ex⟩ := strip hn hle 3
  obtain ⟨y,hy,ey⟩ := strip hn hle 1
  norm_num only [show 3*3 = 9 by decide, mul_one] at ex ey
  have hs : (-(b : ℚ))^(3*k-1) = (-(b : ℚ))^(k-1) := by
    rw [show 3*k-1 = k-1+2*k by omega, pow_add,pow_mul,
      show (-(b : ℚ))^2 = 1 by rcases hb with rfl|rfl <;> norm_num,one_pow,mul_one]
  rw [triplingDelta,coeff_sub,coeff_expand (by decide : 0 < 3),if_pos (dvd_mul_right _ _),
    Nat.mul_div_cancel_left _ (by decide),scalarD_coeff_product hb _ (by omega),
    scalarD_coeff_product hb _ hk,hs,pow_succ' _ (j+2),pow_add _ j 2,
    show 3^j*3^2 = 9*3^j by ring, pow_succ' _ j, ex,
    show 9*3^j = 3*(3*3^j) by ring]
  rw [ey,← show 9*3^j = 3*(3*3^j) by ring]
  have hn' : ((↑(3^j : ℕ) : ℚ)/k) ∈ R := by
    rcases hle.eq_or_lt with he|ht
    · rw [← he, div_self (by positivity)]; exact (R).one_mem
    · obtain ⟨z,hz,he⟩ := negligible_iff_multiple.mp (pow_div_negligible
        (show ¬3^j ∣ k from fun h => ht.not_ge (Nat.le_of_dvd hk h)))
      rw [he]; exact (R).mul_mem (natCast_mem _ _) hz
  refine negligible_iff_multiple.mpr ⟨_, (R).mul_mem
    ((R).pow_mem ((R).neg_mem (intCast_mem _ b)) (k-1))
    ((R).mul_mem hn' ((R).sub_mem hx hy)),?_⟩
  unfold productDelta
  push_cast; ring

theorem tripling_off (hb : b = 1 ∨ b = -1) (hn : ¬3 ∣ k) (hk : k ≤ 9*3^j) :
    (triplingDelta j b).coeff k ∈ Z := by
  rw [triplingDelta,coeff_sub,coeff_expand (by decide : 0 < 3),if_neg hn,sub_zero]
  exact scalarD_ordinary hb (q := 3) ⟨1,rfl⟩ ⟨j+1,rfl⟩ (pow_succ' 3 (j+1))
    (by omega) (by rw [pow_succ']; omega) hn

end WittCarryAtlas.Ternary
