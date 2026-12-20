import WittCarryAtlas.Ternary.SuffixCounts
import WittCarryAtlas.Examples.ZeroContinuations

/-! # The first-step defect and its exact relation to a zero rise -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v : 𝔽} {s n h : ℕ}

theorem stateR.odd_tie (hr : stateR w) (ht : tied w) (s : ℕ) :
    lastCount w (2*s+1) = tieSeq s := by
  rw [hr.odd_split,tieBit,highBit,if_pos ht,if_neg ht.not_gt,one_mul,zero_mul,add_zero]

theorem stateR.odd_high (hr : stateR w) (hh : 2*depth w < secondDepth w) (s : ℕ) :
    lastCount w (2*s+1) = highSeq s := by
  rw [hr.odd_split,tieBit,highBit,if_neg hh.ne',if_pos hh,zero_mul,one_mul,zero_add]

theorem stateR.even_split (hr : stateR w) (s : ℕ) :
    lastCount w (2*s+2) =
      if 2*secondDepth w < 3*depth w then 2*highSeq s
      else if 2*secondDepth w = 3*depth w then 2*tieSeq s else 0 := by
  have hp : (1 : 𝔽) ≠ 0 := one_ne_zero
  have hn : (-1 : 𝔽) ≠ 0 := by simp
  rcases lt_trichotomy (2*secondDepth w) (3*depth w) with hx|hx|hx
  · have hh (b : 𝔽) (hb : b ≠ 0) :=
      (after_unit w hb).odd_high (hr.below_three_halves hb hx).2 s
    rw [if_pos hx,last_head,hh _ hp,hh _ hn,two_mul]
  · have hh (b : 𝔽) (hb : b ≠ 0) := (after_unit w hb).odd_tie (hr.three_halves hb hx).2.1 s
    rw [if_neg hx.not_lt,if_pos hx,last_head,hh _ hp,hh _ hn,two_mul]
  · rw [if_neg hx.not_gt,if_neg hx.ne']
    rcases lt_or_ge (secondDepth w) (2*depth w) with hl|hl
    · have hh (b : 𝔽) (hb : b ≠ 0) :=
        (after_unit w hb).odd_below (hr.middle hb hx hl).2.2.2 s
      rw [last_head,hh _ hp,hh _ hn,add_zero]
    · exact hr.lastCount_even hl s

def firstDefect (w : List 𝔽) : ℤ :=
  (lastCount w 5 : ℤ) - 2*lastCount w 3 - 8*lastCount w 1

private theorem balanced (hr : stateR w) (hh : 3*depth w ≤ 2*secondDepth w) :
    lastCount w 4 = 2*lastCount w 2 := by
  have h₁ := hr.even_split 1
  have h₀ := hr.even_split 0
  obtain ⟨ht,ht',_⟩ := seq_initial
  norm_num [if_neg hh.not_gt,ht,ht'] at h₀ h₁
  rw [h₀,h₁]
  split <;> rfl

theorem stateR.no_rise_counts (hr : stateR w) (hx : depth (w++[0]) ≤ depth w) :
    lastCount (w++[0]) 1 = 0 ∧ lastCount (w++[0]) 5 = 2*lastCount (w++[0]) 3 := by
  have hh : ¬tied (w++[0]) ∧ ∀ b : 𝔽, b ≠ 0 →
      3*depth (w++[0]++[b]) ≤ 2*secondDepth (w++[0]++[b]) := by
    rcases hr.first_zero with ⟨_,hc|⟨he,ht⟩⟩|⟨hh,_⟩
    · exact ⟨hc.not_tied,fun b hb => by have hz := (hc.opening hb).2.1; unfold tied at hz; omega⟩
    · refine ⟨(he.small ht).ne',fun b hb => ?_⟩
      rcases lt_trichotomy (3*secondDepth w) (4*depth (w++[0])) with h|h|h
      · obtain ⟨_,_,hy,hd,_⟩ := he.left hb h
        have := hd ht
        omega
      · obtain ⟨a,ha,hm⟩ := he.2.1
        have hy := (he.boundary hb h hm ha).2.2
        split at hy
        · have hz := hy.1; unfold tied at hz; omega
        · omega
      · have hz := (he.opening hb h).2.1
        unfold tied at hz
        omega
    · omega
  refine ⟨by rw [last_one,tieBit,if_neg hh.1],?_⟩
  have h (b : 𝔽) (hb : b ≠ 0) := balanced (after_unit _ hb) (hh.2 b hb)
  rw [last_head _ 3,last_head _ 1,h _ one_ne_zero,h _ (by simp),mul_add]

theorem stateR.rise_counts (hr : stateR w) (hx : depth w < depth (w++[0])) (s : ℕ) :
    lastCount (w++[0]) (2*s+3) = 4*highSeq s := by
  have h (b : 𝔽) (hb : b ≠ 0) :
      lastCount (w++[0]++[b]) (2*s+2) = 2*highSeq s := by
    obtain ⟨hd,he⟩ := hr.rise_open hx hb
    rw [(after_unit _ hb).even_split,if_pos (by omega)]
  rw [show 2*s+3 = 2*s+1+2 by omega,last_head,h _ one_ne_zero,h _ (by simp)]
  omega

theorem stateR.first_defect (hr : stateR w) :
    firstDefect (w++[0]) =
      if depth (w++[0]) ≤ depth w then 0 else 16 - 8*(lastCount (w++[0]) 1 : ℤ) := by
  unfold firstDefect
  split
  · rename_i hx
    obtain ⟨ha,hb⟩ := hr.no_rise_counts hx
    omega
  · rename_i hx
    have h₀ := hr.rise_counts (lt_of_not_ge hx) 0
    have h₁ := hr.rise_counts (lt_of_not_ge hx) 1
    obtain ⟨_,_,_,hh,hg,_⟩ := seq_initial
    norm_num [hh,hg] at h₀ h₁
    omega

theorem stateR.defect_positive (hr : stateR w) :
    0 < firstDefect (w++[0]) ↔ depth w < depth (w++[0]) := by
  rw [hr.first_defect,last_one,tieBit]
  split_ifs <;> omega


def lowBit (w : List 𝔽) : ℕ := if 2*secondDepth w < 3*depth w then 1 else 0

/-- The entire n=1 error is visible from the parent and its two children. -/
theorem first_defect_all (w : List 𝔽) :
    firstDefect w = 8*((suffixSum w 1 lowBit : ℤ) - tieBit w) := by
  have child (b : 𝔽) (hb : b ≠ 0) :
      lastCount (w++[b]) 4 = 2*lastCount (w++[b]) 2 + 8*lowBit (w++[b]) := by
    rcases lt_or_ge (2*secondDepth (w++[b])) (3*depth (w++[b])) with hl|hl
    · have h₁ := (after_unit w hb).even_split 1
      have h₀ := (after_unit w hb).even_split 0
      obtain ⟨_,_,_,h,h',_⟩ := seq_initial
      norm_num [if_pos hl,h,h'] at h₀ h₁
      rw [lowBit,if_pos hl,h₀,h₁]; rfl
    · rw [balanced (after_unit w hb) hl,lowBit,if_neg hl.not_gt,mul_zero,add_zero]
  rw [firstDefect,last_head _ 3,last_head _ 1,last_one,child _ one_ne_zero,
    child _ (by simp),suffixSum_head _ 0]
  simp only [suffixSum,unitWords,Finset.sum_singleton,List.append_nil,show 1+1 = (2:ℕ) by rfl]
  omega

private theorem sharp_witness (hr : stateR w) (hd : d w = 12)
    (ht : d (w++[0]) = 13) (hy : e (w++[0]) = 36) :
    lastCount (w++[0]) 1 = 0 ∧ lastCount (w++[0]) 3 = 0 ∧ lastCount (w++[0]) 5 = 16 ∧
    firstDefect (w++[0]) = 16 := by
  have hx : depth w = 12 := natTrailingDegree_eq_of_trailingDegree_eq_some hd
  have hu : depth (w++[0]) = 13 := natTrailingDegree_eq_of_trailingDegree_eq_some ht
  have hv : secondDepth (w++[0]) = 36 := natTrailingDegree_eq_of_trailingDegree_eq_some hy
  have hn : ¬tied (w++[0]) := by unfold tied; omega
  have h₀ := hr.rise_counts (by omega) 0
  have h₁ := hr.rise_counts (by omega) 1
  obtain ⟨_,_,_,h,h',_⟩ := seq_initial
  norm_num [h,h'] at h₀ h₁
  rw [hr.first_defect,if_neg (by omega),last_one,tieBit,if_neg hn]
  omega

theorem defect_10110 :
    let z : List 𝔽 := [1,0,1,1,0]
    lastCount z 1 = 0 ∧ lastCount z 3 = 0 ∧ lastCount z 5 = 16 ∧ firstDefect z = 16 :=
  sharp_witness (w := [1,0,1,1]) (after_unit [1,0,1] one_ne_zero)
    Examples.witness_1011.1 Examples.witness_10110.1 Examples.witness_10110.2.1

end WittCarryAtlas.Ternary
