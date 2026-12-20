import WittCarryAtlas.Ternary.TwoZeros

/-! # Last-digit cancellation counts from arbitrary prefixes -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v : 𝔽} {s n h : ℕ}

def suffixSum (w : List 𝔽) (n : ℕ) (f : List 𝔽 → ℕ) :=
  ∑ l ∈ unitWords n, f (w++l)

theorem suffixSum_head (w : List 𝔽) (n : ℕ) (f : List 𝔽 → ℕ) :
    suffixSum w (n+1) f = suffixSum (w++[1]) n f + suffixSum (w++[-1]) n f := by
  induction n generalizing f with
  | zero =>
    unfold suffixSum
    rw [sum_unitWords]
    simp [unitWords]
  | succ n ih =>
    unfold suffixSum
    rw [sum_unitWords,sum_unitWords (f := fun l => f (w++[1]++l)),
      sum_unitWords (f := fun l => f (w++[-1]++l))]
    have hh := ih (fun v => f (v++[1]) + f (v++[-1]))
    unfold suffixSum at hh
    dsimp only at hh
    simpa only [List.append_assoc] using hh

theorem last_head (w : List 𝔽) (n : ℕ) :
    lastCount w (n+2) = lastCount (w++[1]) (n+1) + lastCount (w++[-1]) (n+1) := by
  simp only [lastCount_succ]
  exact suffixSum_head w n tieBit

theorem last_one (w : List 𝔽) : lastCount w 1 = tieBit w := by
  simpa using (lastCount_odd w 0).trans (tieCount_zero w)

theorem stateR.odd_below (hr : stateR w) (hl : secondDepth w < 2*depth w) (s : ℕ) :
    lastCount w (2*s+1) = 0 := by
  induction s generalizing w with
  | zero => rw [show 2*0+1 = 1 by rfl,last_one,tieBit,if_neg hl.ne]
  | succ s ih =>
    have child (b : 𝔽) (hb : b ≠ 0) : lastCount (w++[b]) (2*s+2) = 0 := by
      have hr' := after_unit w hb
      rcases lt_trichotomy (2*secondDepth w) (3*depth w) with hx|hx|hx
      · exact hr'.lastCount_even (hr.below_three_halves hb hx).2.le s
      · exact hr'.lastCount_even (hr.three_halves hb hx).2.1.ge s
      obtain ⟨_,_,hy,hu⟩ := hr.middle hb hx hl
      have next (c : 𝔽) (hc : c ≠ 0) := ih (after_unit _ hc) (hr'.middle hc hy hu).2.2.2
      rw [last_head,next _ one_ne_zero,next _ (by simp),add_zero]
    rw [show 2*(s+1)+1 = 2*s+1+2 by omega,last_head,child _ one_ne_zero,child _ (by simp),add_zero]

/-- Reference populations realized by a tied and a high word. -/
def tieSeq (s : ℕ) := tieCount [1] s
def highSeq (s : ℕ) := tieCount [1,1,1] s

private theorem ref_tie : stateR [1] ∧ tied [1] :=
  ⟨after_unit [] one_ne_zero,(stateC.initial.opening one_ne_zero).2.1⟩

private theorem ref_high : stateR [1,1,1] ∧ 2*depth [1,1,1] < secondDepth [1,1,1] :=
  ⟨after_unit [1,1] one_ne_zero,
    (ref_tie.1.cancel_pair (stateC.initial.opening one_ne_zero).repeat one_ne_zero).2.2⟩

theorem tieSeq_eq (s : ℕ) : 3*(tieSeq s : ℤ) = 2*4^s + (-2)^s :=
  ref_tie.1.tie_closed ref_tie.2 s

theorem highSeq_eq (s : ℕ) : 3*(highSeq s : ℤ) = 2*4^s - 2*(-2)^s :=
  ref_high.1.high_closed ref_high.2 s

def highBit (w : List 𝔽) : ℕ := if 2*depth w < secondDepth w then 1 else 0

theorem stateR.odd_split (hr : stateR w) (s : ℕ) :
    lastCount w (2*s+1) = tieBit w * tieSeq s + highBit w * highSeq s := by
  unfold tieBit highBit
  rcases lt_trichotomy (secondDepth w) (2*depth w) with hl|he|hu
  · rw [hr.odd_below hl,if_neg hl.ne,if_neg hl.not_gt,zero_mul,zero_mul,add_zero]
  · rw [if_pos he,if_neg he.not_gt,zero_mul,one_mul,add_zero,lastCount_odd]
    have := (hr.tie_closed he s).trans (tieSeq_eq s).symm
    omega
  · rw [if_neg hu.ne',if_pos hu,zero_mul,one_mul,zero_add,lastCount_odd]
    have := (hr.high_closed hu s).trans (highSeq_eq s).symm
    omega


theorem last_mix (w : List 𝔽) (s a : ℕ) (ha : 0 < a) :
    lastCount w (2*s+1+a) =
      suffixSum w a tieBit * tieSeq s + suffixSum w a highBit * highSeq s := by
  induction a generalizing w with
  | zero => omega
  | succ a ih =>
    rw [suffixSum_head,suffixSum_head,show 2*s+1+(a+1) = 2*s+a+2 by omega,last_head]
    cases a with
    | zero =>
      rw [Nat.add_zero,(after_unit w one_ne_zero).odd_split,
        (after_unit w (by simp : (-1:𝔽) ≠ 0)).odd_split]
      simp only [suffixSum,unitWords,Finset.sum_singleton,List.append_nil]
      ring
    | succ a =>
      rw [show 2*s+(a+1)+1 = 2*s+1+(a+1) by omega,ih _ (by omega),ih _ (by omega)]
      ring

theorem seq_initial :
    tieSeq 0 = 1 ∧ tieSeq 1 = 2 ∧ tieSeq 2 = 12 ∧
    highSeq 0 = 0 ∧ highSeq 1 = 4 ∧ highSeq 2 = 8 := by
  have ht := And.intro (tieSeq_eq 0) (And.intro (tieSeq_eq 1) (tieSeq_eq 2))
  have hh := And.intro (highSeq_eq 0) (And.intro (highSeq_eq 1) (highSeq_eq 2))
  norm_num at ht hh
  omega

theorem last_initial (w : List 𝔽) (a : ℕ) (ha : 0 < a) :
    lastCount w (a+1) = suffixSum w a tieBit ∧
    lastCount w (a+3) = 2*suffixSum w a tieBit + 4*suffixSum w a highBit ∧
    lastCount w (a+5) = 12*suffixSum w a tieBit + 8*suffixSum w a highBit := by
  obtain ⟨t₀,t₁,t₂,h₀,h₁,h₂⟩ := seq_initial
  have h := And.intro (last_mix w 0 a ha) (And.intro (last_mix w 1 a ha) (last_mix w 2 a ha))
  rw [t₀,t₁,t₂,h₀,h₁,h₂] at h
  norm_num [Nat.add_comm _ a] at h
  omega

theorem last_recurrence (w : List 𝔽) (n : ℕ) (hn : 2 ≤ n) :
    lastCount w (n+4) = 2*lastCount w (n+2) + 8*lastCount w n := by
  obtain ⟨ht,h₁,h₂⟩ := last_initial w (n-1) (by omega)
  rw [show n-1+1 = n by omega] at ht
  rw [show n-1+3 = n+2 by omega] at h₁
  rw [show n-1+5 = n+4 by omega] at h₂
  omega

end WittCarryAtlas.Ternary
