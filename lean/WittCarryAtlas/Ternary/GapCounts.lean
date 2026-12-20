import WittCarryAtlas.Ternary.FirstDefect

/-! # Two-zero populations, finite probes and limiting fractions -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v : 𝔽} {s n h : ℕ}

theorem stateR.two_population (hr : stateR w) (s : ℕ) :
    lastCount (twoZeros w) (2*s+2) =
      if 2*depth (w++[0]) < 3*depth w then 2*tieSeq s
      else if 2*depth (w++[0]) = 3*depth w then tieSeq s else 2*highSeq s := by
  have hp : (1 : 𝔽) ≠ 0 := one_ne_zero
  have hn : (-1 : 𝔽) ≠ 0 := by simp
  rw [last_head]
  rcases lt_trichotomy (2*depth (w++[0])) (3*depth w) with hx|hx|hx
  · have h (b : 𝔽) (hb : b ≠ 0) :=
      (after_unit _ hb).odd_tie ((hr.two_ordinary hx).2.2 b hb).1.2.1 s
    rw [if_pos hx,h _ hp,h _ hn,two_mul]
  · obtain ⟨_,ht,hb⟩ := hr.two_boundary hx
    have h (b : 𝔽) (hu : b ≠ 0) :
        lastCount (twoZeros w++[b]) (2*s+1) = if b = trigger (twoZeros w) then 0 else tieSeq s := by
      have hh := hb b hu
      split at hh
      · rename_i he
        rw [if_pos he,(after_unit _ hu).odd_below hh.1]
      · rename_i he
        rw [if_neg he,(after_unit _ hu).odd_tie hh.1.2.1]
    rw [if_neg hx.not_lt,if_pos hx,h _ hp,h _ hn]
    rcases sq_eq_one_iff.mp (unit_sq ht.trigger_ne) with he|he <;>
      rw [he] <;> simp [show (1 : 𝔽) ≠ -1 by decide,show (-1 : 𝔽) ≠ 1 by decide]
  · have h (b : 𝔽) (hb : b ≠ 0) := (after_unit _ hb).odd_high ((hr.two_strict hx).2 b hb).1 s
    rw [if_neg hx.not_gt,if_neg hx.ne',h _ hp,h _ hn,two_mul]

theorem stateR.two_probes (hr : stateR w) :
    (lastCount (twoZeros w) 2, lastCount (twoZeros w) 4) =
      if 2*depth (w++[0]) < 3*depth w then (2,4)
      else if 2*depth (w++[0]) = 3*depth w then (1,2) else (0,8) := by
  obtain ⟨t₀,t₁,_,h₀,h₁,_⟩ := seq_initial
  have hx := hr.two_population 0
  have hy := hr.two_population 1
  norm_num only [t₀,t₁,h₀,h₁] at hx hy
  rw [hx,hy]
  split_ifs <;> rfl

theorem exceptional_count (hw : unitEnd w) :
    exceptionalStep w ↔ lastCount (twoZeros w) 2 < 2 := by
  have hh := hw.regular.two_probes
  rw [(exceptional_iff hw).1]
  split_ifs at hh <;> simp only [Prod.mk.injEq] at hh <;> omega

theorem probe_totals (S : Finset (List 𝔽)) (hs : ∀ w ∈ S, unitEnd w) :
    let A := ∑ w ∈ S, lastCount (twoZeros w) 2
    let B := ∑ w ∈ S, lastCount (twoZeros w) 4
    let P := (S.filter fun w => 3*depth w < 2*depth (w++[0])).card
    let Q := (S.filter fun w => 2*depth (w++[0]) = 3*depth w).card
    B = 2*A + 8*P ∧ 2*S.card = A + 2*P + Q := by
  dsimp only
  have hi (w : List 𝔽) (hw : w ∈ S) :
      lastCount (twoZeros w) 4 = 2*lastCount (twoZeros w) 2 +
        8*(if 3*depth w < 2*depth (w++[0]) then 1 else 0) ∧
      2 = lastCount (twoZeros w) 2 + 2*(if 3*depth w < 2*depth (w++[0]) then 1 else 0) +
        (if 2*depth (w++[0]) = 3*depth w then 1 else 0) := by
    have hh := (hs w hw).regular.two_probes
    split_ifs at hh ⊢ <;> simp only [Prod.mk.injEq] at hh <;> omega
  have h₁ := Finset.sum_congr (s₁ := S) rfl fun w hw => (hi w hw).1
  have h₂ := Finset.sum_congr (s₁ := S) rfl fun w hw => (hi w hw).2
  simpa only [Finset.sum_add_distrib,← Finset.mul_sum,← Finset.sum_filter,
    Finset.sum_const,smul_eq_mul,mul_one,mul_comm S.card] using And.intro h₁ h₂


/-- Constant term and coefficient of the alternating error. -/
def gapRate (w : List 𝔽) : ℚ := if 2*depth (w++[0]) = 3*depth w then 1/6 else 1/3
def gapError (w : List 𝔽) : ℚ :=
  if 2*depth (w++[0]) < 3*depth w then 1/6
  else if 2*depth (w++[0]) = 3*depth w then 1/12 else -1/3

theorem stateR.two_fraction (hr : stateR w) (s : ℕ) :
    (lastCount (twoZeros w) (2*s+2) : ℚ) / (unitWords (2*s+2)).card =
      gapRate w + gapError w * (-1/2)^s := by
  have ht : 3*(tieSeq s : ℚ) = 2*4^s + (-2)^s := by exact_mod_cast tieSeq_eq s
  have hh : 3*(highSeq s : ℚ) = 2*4^s - 2*(-2)^s := by exact_mod_cast highSeq_eq s
  rw [hr.two_population,card_unitWords,pow_add,pow_mul,
    show (-1/2:ℚ) = -2/4 by norm_num,div_pow,gapRate,gapError]
  split_ifs <;> first | omega | (push_cast; field_simp; linarith)

theorem stateR.two_limit (hr : stateR w) {ε : ℚ} (hε : 0 < ε) :
    ∃ N : ℕ, ∀ s ≥ N, |(lastCount (twoZeros w) (2*s+2) : ℚ) /
      (unitWords (2*s+2)).card - gapRate w| < ε := by
  obtain ⟨N,hN⟩ := pow_unbounded_of_one_lt (|gapError w| / ε) (by norm_num : (1:ℚ) < 2)
  refine ⟨N,fun s hs => ?_⟩
  have hh := (div_lt_iff₀ hε).mp (hN.trans_le (pow_le_pow_right₀ (by norm_num) hs))
  rw [hr.two_fraction,add_sub_cancel_left,abs_mul,abs_pow,abs_of_neg (by norm_num : (-1/2:ℚ) < 0),
    neg_div,neg_neg,div_pow,one_pow,← mul_div_assoc,mul_one,div_lt_iff₀ (by positivity)]
  exact hh.trans_eq (mul_comm _ _)

end WittCarryAtlas.Ternary
