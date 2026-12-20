import WittCarryAtlas.Ternary.RunBlocks

/-! # Nonzero digit count for a putative power of three -/

open Polynomial

namespace WittCarryAtlas.Ternary
open Witt

def nonzeroCount (w : List (ZMod 3)) : ℕ := (w.filter (· != 0)).length

theorem four_dvd_H {n : ℕ} (h : posEven n) : 4 ∣ H n := by
  unfold posEven at h
  rw [show n = 2*(n/2-1)+2 by omega, H_even]
  exact dvd_mul_right _ _

theorem pair_dvd_weight {l : List (List (ZMod 3))} (hv : validBlocks l) (hp : hasPair l) :
    16 ∣ W (baseWord l) := by
  induction l with
  | nil => contradiction
  | cons R l ih =>
    rw [base_weight l (hv R (by simp))]
    rw [hasPair] at hp
    rcases hp with hp|hp
    · have ht := four_dvd_H hp.2
      have hs := four_dvd_H hp.1
      cases l with
      | nil => simp [paired, posEven] at hp
      | cons S l =>
        rw [base_weight l (hv S (by simp))]
        exact Nat.mul_dvd_mul (dvd_mul_of_dvd_right hs _) ht
    · exact dvd_mul_of_dvd_left (ih (fun S h => hv S (by simp [h])) hp) _

theorem boundary_pair (w : List (ZMod 3)) (h : 8*d w = ↑(9*W w : ℕ)) :
    hasPair (blocks w) ∧ 16 ∣ W w := by
  have hp : hasPair (blocks w) := by
    by_contra hn
    have he : (W w : ℕ∞) < d w := by
      rw [d_eq_natTrailingDegree, show (8 : ℕ∞) = ↑(8 : ℕ) by rfl,
        ← ENat.coe_mul, ENat.coe_inj] at h
      rw [d_eq_natTrailingDegree, ENat.coe_lt_coe]
      have := W_pos w
      omega
    exact (d_gap_no_pair w he hn).2.ne h.symm
  have ht := pair_dvd_weight (blocks_spec w).1 hp
  rw [(blocks_spec w).2.1, W_zero] at ht
  exact ⟨hp, ht⟩

theorem rise_four_dvd (w : List (ZMod 3)) (h : (W w : ℕ∞) < d w) : 4 ∣ W w := by
  obtain ⟨R,hr,he,_⟩ := (d_gt_W_iff w).mp h
  have ht := four_dvd_H ⟨List.length_pos_iff.mpr (runs_units w R hr).1, he⟩
  rw [W_prod]
  exact ht.trans (List.dvd_prod (List.mem_map.mpr ⟨R,hr,rfl⟩))

private theorem factor_H (n : ℕ) :
    ∃ a u : ℕ, n = a + 2*u ∧ H n = 2^a * 3^u ∧ (a = 0 → u = 0) := by
  by_cases hn : n = 0
  · subst n; exact ⟨0,0,by decide⟩
  by_cases h : n%2 = 1
  · have he : n = 2*(n/2)+1 := by omega
    exact ⟨1,n/2,by omega, (congrArg H he).trans (H_odd _), by omega⟩
  · have he : n = 2*(n/2-1)+2 := by omega
    refine ⟨2,n/2-1,by omega, ?_, by omega⟩
    exact (congrArg H he).trans (H_even _)

private theorem factor_blocks {l : List (List (ZMod 3))} (hv : validBlocks l) :
    ∃ a u : ℕ, nonzeroCount (baseWord l) = a+2*u ∧
      W (baseWord l) = 2^a * 3^u ∧ (a = 0 → u = 0) := by
  induction l with
  | nil => exact ⟨0,0,by decide⟩
  | cons R l ih =>
    have hu := hv R (by simp)
    have he : R.filter (· != 0) = R :=
      List.filter_eq_self.mpr fun x hx => by
        simp only [bne_iff_ne]; intro h; subst x; contradiction
    obtain ⟨a,u,hn,hw,ha⟩ := ih (fun S h => hv S (by simp [h]))
    obtain ⟨b,t,hb,hf,hz⟩ := factor_H R.length
    refine ⟨a+b,u+t,?_,?_,by omega⟩
    · unfold nonzeroCount at *
      simp [baseWord, List.filter_append, he, hn, hb]
      omega
    · rw [base_weight l hu, hw, hf, pow_add, pow_add]; ring

theorem weight_count (w : List (ZMod 3)) :
    ∃ a u : ℕ, nonzeroCount w = a+2*u ∧ W w = 2^a * 3^u ∧ (a = 0 → u = 0) := by
  have h := factor_blocks (blocks_spec w).1
  rw [(blocks_spec w).2.1, W_zero] at h
  simpa [nonzeroCount, List.filter_append] using h

private theorem odd_three (k : ℕ) : ¬ 2 ∣ 3^k :=
  fun h => (by decide : ¬ 2 ∣ 3) (Nat.prime_two.dvd_of_dvd_pow h)

/-- With r at least two, the borderline odd count already meets or
exceeds the scaled target. Equality at r=2 is why strictness matters. -/
private theorem borderline (r : ℕ) (hr : 2 ≤ r) : 8*3^r ≤ 9*2^(2*r-1) := by
  induction r, hr using Nat.le_induction with
  | base => decide
  | succ r hr ih =>
    rw [show 2*(r+1)-1 = (2*r-1)+2 by omega, pow_succ 3, pow_add]
    omega

theorem power_digit_bound (w : List (ZMod 3)) (k : ℕ) (hk : 1 ≤ k)
    (hd : d w = ↑(3^k : ℕ)) : 2 ≤ k ∧ nonzeroCount w ≤ 2*k-2 := by
  obtain ⟨a,u,hm,hw,ha⟩ := weight_count w
  have ht : W w < 3^k := by
    have h := (run_law w).1
    rw [hd, ENat.coe_le_coe] at h
    refine lt_of_le_of_ne h fun he => ?_
    cases a with
    | zero =>
      rw [ha rfl] at hw
      have : 1 < 3^k := one_lt_pow₀ (by decide) (by omega)
      simp at hw
      omega
    | succ a =>
      apply odd_three k
      rw [← he, hw, pow_succ, mul_assoc]
      exact dvd_mul_of_dvd_right (dvd_mul_right _ _) _
  have hc : (W w : ℕ∞) < d w := by rw [hd, ENat.coe_lt_coe]; exact ht
  have ha2 : 2 ≤ a := by
    have hf := rise_four_dvd w hc
    rw [hw] at hf
    have := odd_three u
    by_contra! h
    interval_cases a <;> norm_num at hf <;> omega
  have hq : 9*W w < 8*3^k := by
    have h := d_gap w hc
    rw [hd, show (8 : ℕ∞) = ↑(8 : ℕ) by rfl, ← ENat.coe_mul, ENat.coe_le_coe] at h
    refine lt_of_le_of_ne h fun he => ?_
    have hp := (boundary_pair w (by rw [hd, show (8 : ℕ∞) = ↑(8 : ℕ) by rfl,
      ← ENat.coe_mul, he])).2
    have := odd_three k
    omega
  have hu : u < k := by
    by_contra! h
    have h1 : 3^k ≤ 3^u := Nat.pow_le_pow_right (by decide) h
    have h2 : 3^u ≤ W w := by rw [hw]; exact Nat.le_mul_of_pos_left _ (by positivity)
    omega
  let r := k-u
  have hr : k = r+u := by unfold r; omega
  rw [hw, hr, pow_add 3, ← mul_assoc, ← mul_assoc] at hq
  have hx := lt_of_mul_lt_mul_right hq (by positivity : 0 ≤ 3^u)
  have hr2 : 2 ≤ r := by
    have hy : 4 ≤ 2^a := Nat.pow_le_pow_right (by decide : 0 < 2) ha2
    by_contra! h
    have : r = 1 := by omega
    rw [this] at hx
    omega
  have : a < 2*r-1 := by
    by_contra! h
    have hy := Nat.mul_le_mul_left 9 (Nat.pow_le_pow_right (by decide : 0 < 2) h)
    exact (not_lt_of_ge ((borderline r hr2).trans hy)) hx
  omega

theorem d_ne_three (w : List (ZMod 3)) : d w ≠ 3 :=
  fun h => (by decide : ¬ 2 ≤ 1) (power_digit_bound w 1 le_rfl (by simpa using h)).1

theorem d_all_zero (n : ℕ) : d (List.replicate n (0 : ZMod 3)) = 1 := by
  have h := (d_eq_W_iff (List.replicate n 0)).mpr (by simp [runs_all_zero])
  simpa [W_all_zero] using h

end WittCarryAtlas.Ternary
