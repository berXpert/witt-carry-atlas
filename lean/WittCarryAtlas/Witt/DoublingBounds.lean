import Mathlib.NumberTheory.Padics.PadicVal.Basic
import Mathlib.Data.Nat.Log
import Mathlib.Tactic.Ring
import Mathlib.Tactic.IntervalCases

/-! # Precision budgets for normalized binomial coefficients -/
noncomputable section
namespace WittCarryAtlas.Witt
variable {p s r k j : ℕ}

theorem doubling_gap (hp : 5 ≤ p) (hr : 0 < r) : 2^(r+1) < p^r := by
  have h := pow_lt_pow_left₀ (show 4 < p by omega) (Nat.zero_le _) hr.ne'
  rw [show (4:ℕ) = 2^2 by rfl,← pow_mul] at h
  exact lt_of_le_of_lt (Nat.pow_le_pow_right (by decide) (by omega)) h

variable [hp : Fact p.Prime]

omit hp in
theorem valuation_odd (h : 5 ≤ p) (hk : 0 < k) (ht : k ≤ 2^(2*s+1+1)) :
    Nat.log p (k-1) + padicValNat p k < 2*s+1 := by
  have he : 2^(2*s+1+1) = 4^(s+1) := by
    rw [show (4:ℕ) = 2^2 by rfl,← pow_mul,show 2*(s+1) = 2*s+1+1 by omega]
  rw [he] at ht
  have hl := Nat.log_lt_of_lt_pow hk.ne' (ht.trans_lt
    (pow_lt_pow_left₀ (show 4 < p by omega) (Nat.zero_le _) (Nat.succ_ne_zero s)))
  have := Nat.log_mono_right (b := p) (Nat.sub_le k 1)
  have hv : padicValNat p k ≤ Nat.log p k := padicValNat_le_nat_log k
  omega

theorem valuation_even (h : 5 ≤ p) (hs : 0 < s) (hk : 0 < k) (ht : k ≤ 2^(2*s+1)) :
    Nat.log p (k-1) + padicValNat p k < 2*s := by
  have he : 2^(2*s+1) = 2*4^s := by rw [pow_succ',pow_mul]; rfl
  rw [he] at ht
  have hl := ht.trans_lt (Nat.mul_lt_mul_of_pos_left
    (pow_lt_pow_left₀ (show 4 < p by omega) (Nat.zero_le _) hs.ne') (by decide))
  have hu : k < p^(s+1) := by
    rw [pow_succ']
    exact hl.trans_le (Nat.mul_le_mul_right _ (by omega))
  have hh := Nat.log_lt_of_lt_pow hk.ne' hu
  have := Nat.log_mono_right (b := p) (Nat.sub_le k 1)
  have hv : padicValNat p k ≤ Nat.log p k := padicValNat_le_nat_log k
  by_contra! hc
  have hv' : p^s ∣ k := (Nat.pow_dvd_iff_le_padicValNat hp.out.ne_one hk.ne').mpr (by omega)
  obtain ⟨u,hu⟩ := hv'
  have hu' : u < 2 := (Nat.mul_lt_mul_left (pow_pos hp.out.pos s)).mp (by omega)
  have hle : p^s ≤ k-1 := (Nat.pow_le_pow_right hp.out.pos
    (show s ≤ Nat.log p (k-1) by omega)).trans
    (Nat.pow_log_le_self _ (by rintro he; rw [he] at hc; simp at hc; omega))
  interval_cases u <;> simp at hu <;> omega

theorem valuation_budget (h : 5 ≤ p) (hr : 0 < r) (hk : 0 < k) (ht : k ≤ 2^(r+1)) :
    Nat.log p (k-1) + padicValNat p k < r := by
  rcases Nat.even_or_odd r with ⟨s,hs⟩|⟨s,hs⟩
  · rw [show r = 2*s by omega] at ht hr ⊢
    exact valuation_even h (by omega) hk ht
  · subst r; exact valuation_odd h hk ht

theorem product_not_dvd (h : 5 ≤ p) (hr : 0 < r) (ht : k ≤ 2^(r+1))
    (hj : 0 < j) (hk : j < k) : ¬p^r ∣ j*k := by
  have hv := valuation_budget h hr (by omega) ht
  have hl : padicValNat p j ≤ Nat.log p (k-1) :=
    (padicValNat_le_nat_log j).trans (Nat.log_mono_right (by omega))
  rw [Nat.pow_dvd_iff_le_padicValNat hp.out.ne_one (Nat.mul_ne_zero hj.ne' (by omega)),
    padicValNat.mul hj.ne' (by omega)]
  omega

end WittCarryAtlas.Witt
