import Mathlib.Algebra.Order.Archimedean.Basic
import WittCarryAtlas.Ternary.RunPairs

/-! # Tie populations and last-digit cancellation frequencies -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v : 𝔽} {s n h : ℕ}

/-- Indicator of a tied endpoint. -/
def tieBit (w : List 𝔽) : ℕ := if tied w then 1 else 0

def jumpBit (w : List 𝔽) (b : 𝔽) : ℕ := if cancelsAt w b then 1 else 0

def tieCount (w : List 𝔽) (s : ℕ) := ∑ l ∈ unitWords (2*s), tieBit (w++l)

/-- Number of length-n strings whose last digit cancels. The empty string contributes zero. -/
def lastCount (w : List 𝔽) (n : ℕ) :=
  ∑ l ∈ unitWords n, jumpBit (w++l.dropLast) (l.getLast?.getD 0)

theorem jump_sum (w : List 𝔽) : jumpBit w 1 + jumpBit w (-1) = tieBit w := by
  by_cases ht : tied w
  · rcases sq_eq_one_iff.mp (unit_sq ht.trigger_ne) with hx|hx <;>
      simp [jumpBit,cancelsAt_iff,tieBit,hx,show (1 : 𝔽) ≠ -1 by decide,
        show (-1 : 𝔽) ≠ 1 by decide]
  · simp [jumpBit,cancelsAt_iff,tieBit,ht]

theorem lastCount_succ (w : List 𝔽) (n : ℕ) :
    lastCount w (n+1) = ∑ l ∈ unitWords n, tieBit (w++l) := by
  rw [lastCount,sum_unitWords]
  simp only [List.dropLast_concat,List.getLast?_concat,Option.getD_some,jump_sum]

theorem lastCount_odd (w : List 𝔽) (s : ℕ) : lastCount w (2*s+1) = tieCount w s :=
  lastCount_succ w _

theorem stateR.lastCount_even (hr : stateR w) (hh : 2*depth w ≤ secondDepth w) (s : ℕ) :
    lastCount w (2*s+2) = 0 := by
  rw [lastCount_succ,sum_unitWords]
  refine Finset.sum_eq_zero fun l hl => ?_
  obtain ⟨hl,hz⟩ := mem_unitWords.mp hl
  obtain ⟨hr',_,hh'⟩ := hr.even_units hh hl hz
  have h (b : 𝔽) (hb : b ≠ 0) : tieBit (w++(l++[b])) = 0 := by
    rw [← List.append_assoc,tieBit,if_neg (hr'.two_depth hh' hb one_ne_zero).2.1.ne]
  exact congrArg₂ (· + ·) (h 1 one_ne_zero) (h (-1) (by simp))

private theorem pair_bit (hr : stateR w) (hh : 2*depth w ≤ secondDepth w)
    (hb : b ≠ 0) (hc : c ≠ 0) :
    tieBit (w++[b]++[c]) + jumpBit w b = 1 := by
  have hh' := (hr.pair hh hb hc).2.2
  unfold tieBit jumpBit
  by_cases hx : cancelsAt w b
  · rw [if_pos hx,if_neg (fun ht => hh'.mp ht hx)]
  · rw [if_neg hx,if_pos (hh'.mpr hx)]

theorem stateR.four_choices (hr : stateR w) (hh : 2*depth w ≤ secondDepth w) :
    tieBit (w++[1,1]) + tieBit (w++[1,-1]) +
    (tieBit (w++[-1,1]) + tieBit (w++[-1,-1])) + 2*tieBit w = 4 := by
  have hp : (1 : 𝔽) ≠ 0 := one_ne_zero
  have hn : (-1 : 𝔽) ≠ 0 := by simp
  have ha := pair_bit hr hh hp hp
  have hb := pair_bit hr hh hp hn
  have hc := pair_bit hr hh hn hp
  have hd := pair_bit hr hh hn hn
  simp only [List.append_assoc,List.cons_append,List.nil_append] at ha hb hc hd
  have := jump_sum w
  omega

theorem tieCount_zero (w : List 𝔽) : tieCount w 0 = tieBit w := by
  simp [tieCount,unitWords]

theorem stateR.tie_recurrence (hr : stateR w) (hh : 2*depth w ≤ secondDepth w) (s : ℕ) :
    tieCount w (s+1) + 2*tieCount w s = 4^(s+1) := by
  unfold tieCount
  rw [Nat.mul_succ,sum_unitWords,sum_unitWords,Finset.mul_sum,← Finset.sum_add_distrib]
  calc
    _ = ∑ _l ∈ unitWords (2*s), 4 := by
      refine Finset.sum_congr rfl fun l hl => ?_
      obtain ⟨hl,hz⟩ := mem_unitWords.mp hl
      obtain ⟨hr',_,hh'⟩ := hr.even_units hh hl hz
      simpa using hr'.four_choices hh'
    _ = _ := by simp [card_unitWords,pow_mul,pow_succ]


/-- The same recurrence applies above a tie, with a different initial condition. -/
theorem stateR.population (hr : stateR w) (hh : 2*depth w ≤ secondDepth w) (s : ℕ) :
    3*(tieCount w s : ℤ) = 2*4^s + (-2)^s * (3*(tieBit w : ℤ) - 2) := by
  induction s with
  | zero => rw [tieCount_zero]; ring
  | succ s ih =>
    have step : (tieCount w (s+1) : ℤ) + 2*tieCount w s = 4^(s+1) := by
      exact_mod_cast hr.tie_recurrence hh s
    rw [pow_succ] at step
    rw [pow_succ,pow_succ]
    linear_combination 3*step - 2*ih

theorem stateR.tie_closed (hr : stateR w) (ht : tied w) (s : ℕ) :
    3*(tieCount w s : ℤ) = 2*4^s + (-2)^s := by
  have hx := hr.population ht.ge s
  rw [tieBit,if_pos ht] at hx
  norm_num at hx
  exact hx

theorem stateR.high_closed (hr : stateR w) (hu : 2*depth w < secondDepth w) (s : ℕ) :
    3*(tieCount w s : ℤ) = 2*4^s - 2*(-2)^s := by
  rw [hr.population hu.le,tieBit,if_neg hu.ne']
  push_cast
  ring

/-- The denominator counts all unit strings of the indicated odd length. -/
theorem stateR.odd_fraction (hr : stateR w) (ht : tied w) (s : ℕ) :
    (lastCount w (2*s+1) : ℚ) / (unitWords (2*s+1)).card =
      1/3 + 1/6 * (-1/2)^s := by
  have he : 3*(tieCount w s : ℚ) = 2*4^s + (-2)^s := by exact_mod_cast hr.tie_closed ht s
  rw [lastCount_odd,card_unitWords,pow_succ,pow_mul]
  push_cast
  rw [show (-1/2:ℚ) = -2/4 by norm_num,div_pow]
  field_simp
  linarith


/-- Rational ε formulation, restricted to odd steps after a tied R prefix. -/
theorem stateR.odd_limit (hr : stateR w) (ht : tied w) {ε : ℚ} (hε : 0 < ε) :
    ∃ N : ℕ, ∀ s ≥ N, |(lastCount w (2*s+1) : ℚ) / (unitWords (2*s+1)).card - 1/3| < ε := by
  obtain ⟨N,hN⟩ := pow_unbounded_of_one_lt (1/6 / ε) (by norm_num : (1:ℚ) < 2)
  refine ⟨N,fun s hs => ?_⟩
  have hh := (div_lt_iff₀ hε).mp (hN.trans_le (pow_le_pow_right₀ (by norm_num) hs))
  rw [hr.odd_fraction ht,add_sub_cancel_left,abs_mul,abs_pow,
    abs_of_pos (by norm_num : (0:ℚ) < 1/6),abs_of_neg (by norm_num : (-1/2:ℚ) < 0),
    neg_div,neg_neg,div_pow,one_pow,← mul_div_assoc,mul_one,div_lt_iff₀ (by positivity)]
  exact hh.trans_eq (mul_comm _ _)

end WittCarryAtlas.Ternary
