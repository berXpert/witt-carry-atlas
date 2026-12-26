import WittCarryAtlas.Stairs16.Restrict

/-! Staircase lower bound for a fixed binary output site. -/
noncomputable section
namespace WittCarryAtlas.Stairs16
open Bit16 Module
variable {t : ℕ} {S : Submodule Bit (Row (Bits t))}

def step (t h i : ℕ) := 2^(t-i) + (h + 2^i - 1) / 2^i

theorem sliced_rank (hs : Base S) (i : ℕ) :
    finrank Bit (slices S i) = 2^(t-i) + finrank Bit (derivatives (slices S i)) := by
  rw [rank_formula (base_slices hs i)]
  simp [Bits,Probes16.Words,ZMod.card]

theorem step_le (hs : Base S) {i : ℕ} (hi : i ≤ t) :
    step t (finrank Bit (derivatives S)) i ≤ finrank Bit (slices S i) := by
  rw [sliced_rank hs i]
  apply Nat.add_le_add_left
  apply (Nat.div_le_iff_le_mul (by positivity : 0 < (2:ℕ)^i)).mpr
  rw [mul_comm]
  have h := restrict_bound S hi
  omega

def stairs (s t h : ℕ) :=
  2^(s*(s-1)/2) * ∏ i ∈ Finset.range (t+1), step t h i

theorem staircase (hs : Base S) (s : ℕ) (R : ℕ → ℕ)
    (full : ∀ j < s, R j = 2^j) :
    stairs s t (finrank Bit (derivatives S)) ≤
      (∏ j ∈ Finset.range s, R j) *
      ∏ i ∈ Finset.range (t+1), finrank Bit (slices S i) := by
  have he : (∏ j ∈ Finset.range s, R j) = 2^(s*(s-1)/2) := by
    calc
      _ = ∏ j ∈ Finset.range s, 2^j :=
        Finset.prod_congr rfl (fun j hj => full j (Finset.mem_range.mp hj))
      _ = _ := by rw [Finset.prod_pow_eq_pow_sum,Finset.sum_range_id]
  rw [he]
  exact Nat.mul_le_mul_left _ (Finset.prod_le_prod' (fun i hi =>
    step_le hs (Nat.le_of_lt_succ (Finset.mem_range.mp hi))))

end WittCarryAtlas.Stairs16
