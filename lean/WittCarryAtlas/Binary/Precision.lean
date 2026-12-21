import WittCarryAtlas.Witt.QuadraticCarry
import Mathlib.Tactic.IntervalCases

/-! # The binary scalar difference above the first two rows -/
noncomputable section

open Polynomial WittVector
namespace WittCarryAtlas.Binary

open Witt


private theorem choose_pair {n : ℕ} (hn : 2 ≤ n) :
    (↑((n-1).choose 2) : ℚ) = (n-1 : ℚ)*(n-2)/2 := by
  have he := Nat.add_one_mul_choose_eq (n-2) 1
  rw [show n-2+1 = n-1 by omega,Nat.choose_one_right] at he
  have hc := congrArg (Nat.cast : ℕ → ℚ) he
  push_cast [Nat.cast_sub hn,Nat.cast_sub (show 1 ≤ n by omega)] at hc
  linarith

theorem high_scalar {r : ℕ} (hr : 2 ≤ r) (b : ℤ) (hb : b = 0 ∨ b = 1) :
    AgreeThrough 2 3 (carryF 2 r (C b) X) (carryF 2 (r+1) (C b) X) := by
  have hn : 4 ≤ 2^r := Nat.pow_le_pow_right (by decide : 0 < 2) hr
  have hm : 4 ≤ 2^(r+1) := hn.trans (Nat.pow_le_pow_right (by decide) (by omega))
  intro i hi
  rcases Nat.eq_zero_or_pos i with rfl|hp
  · rw [scalar_constant,scalar_constant,sub_self]
    exact (negligible 2).zero_mem
  rw [scalar_choose b hp,scalar_choose b hp]
  rcases hb with rfl|rfl
  · rw [Int.cast_zero,zero_pow (by omega : 2^r-i ≠ 0),
      zero_pow (by omega : 2^(r+1)-i ≠ 0),zero_div,zero_mul,zero_mul,sub_zero]
    exact (negligible 2).zero_mem
  rw [Int.cast_one,one_pow,one_pow]
  obtain ⟨s,rfl⟩ := Nat.exists_eq_add_of_le hr
  interval_cases i
  · simp
  · refine ⟨1,by decide,-(2^s),?_⟩
    norm_num [Nat.choose_one_right,Nat.cast_sub (show 1 ≤ 2^(2+s) by omega),
      Nat.cast_sub (show 1 ≤ 2^(2+s+1) by omega),pow_succ,pow_add]
    ring
  · rw [show 3-1 = 2 by rfl,choose_pair (by omega),choose_pair (by omega)]
    refine ⟨1,by decide,-(2^s*(4*2^s-1)),?_⟩
    push_cast
    rw [pow_succ,pow_add]
    ring

theorem high_carry {r : ℕ} (hr : 2 ≤ r) {b : ℤ} (hb : b = 0 ∨ b = 1)
    {u : ℤ[X]} (hu : u.coeff 0 = 0) :
    AgreeThrough 2 3 (carryF 2 r (C b) u) (carryF 2 (r+1) (C b) u) := by
  have h := (high_scalar hr b hb).comp (u := u) (m := 1) (M := 3)
    (fun i hi => by rwa [show i = 0 by omega]) (by decide)
  rwa [carryF_comp,carryF_comp] at h

end WittCarryAtlas.Binary
