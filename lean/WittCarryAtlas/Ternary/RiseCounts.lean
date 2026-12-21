import WittCarryAtlas.Ternary.CrossingCut
import WittCarryAtlas.Ternary.SuffixCounts

/-! # Populations on the full tree of unit pairs over one crossing -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v i : 𝔽} {s n h : ℕ}
variable {j m k : ℕ}

open scoped Classical

def atCut (w : List 𝔽) := 9*riseOrder w = 46*depth w
def overCut (w : List 𝔽) := 46*depth w < 9*riseOrder w

def eventBit (p : List 𝔽 → Prop) (w : List 𝔽) : ℕ := if p w then 1 else 0

def pairCount (w : List 𝔽) (n : ℕ) (p : List 𝔽 → Prop) :=
  suffixSum w (2*n) (eventBit p)

def fourSum (p : List 𝔽 → Prop) (w : List 𝔽) :=
  (eventBit p (unitPair w 1 1) + eventBit p (unitPair w 1 (-1))) +
  (eventBit p (unitPair w (-1) 1) + eventBit p (unitPair w (-1) (-1)))

theorem pairCount_step (w : List 𝔽) (n : ℕ) (p : List 𝔽 → Prop) :
    pairCount w (n+1) p = suffixSum w (2*n) (fourSum p) := by
  unfold pairCount suffixSum
  rw [Nat.mul_succ,sum_unitWords,sum_unitWords]
  simp only [fourSum,unitPair,List.append_assoc]

theorem Crossing.high_iff (hw : Crossing w) (hi : i ≠ 0) (hc : c ≠ 0) :
    overCut (unitPair w i c) ↔ atCut w ∧ c = riseSign w := by
  unfold overCut atCut
  have hd := (hw.pair hi hc).2.1
  rcases lt_trichotomy (9*riseOrder w) (46*depth w) with h|h|h
  · have := (hw.below hi hc h).1; omega
  · obtain ⟨h₀,h₁⟩ := hw.boundary hi hc h
    exact ⟨fun hx => ⟨h,by by_contra hn; have := (h₀ hn).1; omega⟩,fun hx => h₁ hx.2⟩
  · have := (hw.reset hi hc h).1; omega

theorem Crossing.high_sum (hw : Crossing w) : fourSum overCut w = 2*eventBit atCut w := by
  have hn : (-1:𝔽) ≠ 0 := by decide
  have hg : riseSign w ≠ 0 := (second_first _).2.2
  simp only [fourSum,eventBit,hw.high_iff one_ne_zero one_ne_zero,hw.high_iff hn hn,
    hw.high_iff one_ne_zero hn,hw.high_iff hn one_ne_zero]
  rcases sq_eq_one_iff.mp (unit_sq hg) with h|h <;>
    by_cases he : atCut w <;> simp [h,he,show (1:𝔽) ≠ -1 by decide,show (-1:𝔽) ≠ 1 by decide]

theorem Crossing.long_sum (hw : Crossing w) : fourSum longRise w ≤ eventBit atCut w := by
  have hn : (-1:𝔽) ≠ 0 := by decide
  have hs : (1:𝔽) ≠ -1 := by decide
  have hcol : ∀ c : 𝔽, c ≠ 0 →
      eventBit longRise (unitPair w 1 c) + eventBit longRise (unitPair w (-1) c) ≤
        if atCut w ∧ c = riseSign w then 1 else 0 := by
    intro t ht
    unfold eventBit
    by_cases ha : longRise (unitPair w 1 t)
    · have hb : ¬longRise (unitPair w (-1) t) :=
        fun h => hs (hw.long_unique one_ne_zero ht hn ht ha h).1
      rw [if_pos ha,if_neg hb,if_pos (show atCut w ∧ _ from hw.long_source one_ne_zero ht ha)]
    rw [if_neg ha,zero_add]
    split
    · next hb => rw [if_pos (show atCut w ∧ _ from hw.long_source hn ht hb)]
    · exact Nat.zero_le _
  have hu := hcol 1 one_ne_zero
  have hv := hcol (-1) hn
  unfold fourSum
  change _ ≤ (if atCut w then 1 else 0)
  by_cases he : atCut w
  · by_cases h : 1 = riseSign w
    · rw [if_neg (by exact fun he => hs (h.trans he.2.symm))] at hv
      rw [if_pos ⟨he,h⟩] at hu
      rw [if_pos he]; omega
    · rw [if_neg (fun he => h he.2)] at hu
      rw [if_pos he]
      split at hv <;> omega
  · rw [if_neg (fun h => he h.1)] at hu hv
    rw [if_neg he]; omega

theorem Crossing.descend (hw : Crossing w) {l : List 𝔽} (hl : l ∈ unitWords (2*n)) :
    Crossing (w++l) ∧
    (9*riseOrder w < 46*depth w → riseOrder (w++l) = 3^n*riseOrder w ∧
      riseSign (w++l) = riseSign w ∧ 9*riseOrder (w++l) < 46*depth (w++l)) ∧
    (46*depth w ≤ 9*riseOrder w → 46*depth (w++l) ≤ 9*riseOrder (w++l)) := by
  induction n generalizing l with
  | zero =>
    simp [unitWords] at hl
    subst l; simp [hw]
  | succ n ih =>
    rw [Nat.mul_succ] at hl
    obtain ⟨_,hl',c,hc,rfl⟩ := mem_unitWords_succ.mp hl
    obtain ⟨p,hp,i,hi,rfl⟩ := mem_unitWords_succ.mp hl'
    obtain ⟨hz,hlow,hhigh⟩ := ih hp
    obtain ⟨hz',hd,_⟩ := hz.pair hi hc
    rw [← List.append_assoc,← List.append_assoc]
    refine ⟨hz',?_,?_⟩
    · intro h
      obtain ⟨hg,hs,hlt⟩ := hlow h
      obtain ⟨hg',hs'⟩ := hz.below hi hc hlt
      refine ⟨hg'.trans ?_,hs'.trans hs,?_⟩
      · rw [hg,pow_succ]; ring
      · unfold unitPair at hd hg'; omega
    · intro h
      change 46*depth (unitPair (w++p) i c) ≤ 9*riseOrder (unitPair (w++p) i c)
      rcases (hhigh h).eq_or_lt with ht|ht
      · by_cases hs : c = riseSign (w++p)
        · exact ((hz.boundary hi hc ht.symm).2 hs).le
        · exact ((hz.boundary hi hc ht.symm).1 hs).1.ge
      · exact (hz.reset hi hc ht).1.ge


theorem Crossing.high_count (hw : Crossing w) (n : ℕ) :
    pairCount w (n+1) overCut = 2*pairCount w n atCut := by
  rw [pairCount_step,pairCount,suffixSum,suffixSum,Finset.mul_sum]
  exact Finset.sum_congr rfl fun _ hl => (hw.descend hl).1.high_sum

theorem Crossing.long_count (hw : Crossing w) (n : ℕ) :
    pairCount w (n+1) longRise ≤ pairCount w n atCut := by
  rw [pairCount_step]
  exact Finset.sum_le_sum fun _ hl => (hw.descend hl).1.long_sum

theorem Crossing.tail_count (hw : Crossing w) (n : ℕ) :
    4^n ≤ pairCount w n signedTail + pairCount w n longRise := by
  unfold pairCount suffixSum
  rw [← Finset.sum_add_distrib]
  have h : 4^n = ∑ _l ∈ unitWords (2*n), (1:ℕ) := by
    simp [card_unitWords,pow_mul]
  rw [h]
  apply Finset.sum_le_sum
  intro l hl
  unfold eventBit
  by_cases h : longRise (w++l)
  · rw [if_pos h]; omega
  · rw [if_pos ((hw.descend hl).1.tail h)]; omega

theorem Crossing.total (hw : Crossing w) (ht : 46*depth w ≤ 9*riseOrder w) (n : ℕ) :
    pairCount w n atCut + pairCount w n overCut = 4^n := by
  unfold pairCount suffixSum
  rw [← Finset.sum_add_distrib]
  have h : 4^n = ∑ _l ∈ unitWords (2*n), (1:ℕ) := by
    simp [card_unitWords,pow_mul]
  rw [h]
  apply Finset.sum_congr rfl
  intro l hl
  have := (hw.descend hl).2.2 ht
  unfold eventBit atCut overCut
  split_ifs <;> omega

theorem Crossing.recurrence (hw : Crossing w) (ht : 46*depth w ≤ 9*riseOrder w) (n : ℕ) :
    pairCount w (n+1) atCut = 2*pairCount w n atCut + 4*pairCount w n overCut ∧
    pairCount w (n+1) atCut + 2*pairCount w n atCut = 4^(n+1) := by
  have h := hw.total ht (n+1)
  rw [hw.high_count,pow_succ] at h
  have := hw.total ht n
  rw [pow_succ]
  omega

theorem Crossing.high_closed (hw : Crossing w) (ht : 46*depth w ≤ 9*riseOrder w) (n : ℕ) :
    3*(pairCount w n overCut : ℤ) = 4^n + (3*(pairCount w 0 overCut : ℤ)-1)*(-2)^n := by
  induction n with
  | zero => ring
  | succ n ih =>
    have h : (pairCount w n atCut : ℤ) + pairCount w n overCut = 4^n := by
      exact_mod_cast hw.total ht n
    rw [hw.high_count,pow_succ,pow_succ]
    push_cast
    linear_combination 6*h - 2*ih


theorem pairCount_zero (w : List 𝔽) (p : List 𝔽 → Prop) :
    pairCount w 0 p = eventBit p w := by simp [pairCount,suffixSum,unitWords]

theorem Crossing.high_fraction (hw : Crossing w) (ht : 46*depth w ≤ 9*riseOrder w) (n : ℕ) :
    (pairCount w n overCut : ℚ) / 4^n =
      1/3 + ((pairCount w 0 overCut : ℚ) - 1/3)*(-1/2)^n := by
  have he : 3*(pairCount w n overCut : ℚ) =
      4^n + (3*(pairCount w 0 overCut : ℚ)-1)*(-2)^n := by exact_mod_cast hw.high_closed ht n
  rw [show (-1/2:ℚ) = -2/4 by norm_num,div_pow]
  field_simp
  linarith

theorem Crossing.high_limit (hw : Crossing w) (ht : 46*depth w ≤ 9*riseOrder w)
    {ε : ℚ} (hε : 0 < ε) :
    ∃ N : ℕ, ∀ n ≥ N, |(pairCount w n overCut : ℚ) / 4^n - 1/3| < ε := by
  obtain ⟨N,hN⟩ := pow_unbounded_of_one_lt (|(pairCount w 0 overCut : ℚ)-1/3| / ε)
    (by norm_num : (1:ℚ) < 2)
  refine ⟨N,fun s hs => ?_⟩
  have hh := (div_lt_iff₀ hε).mp (hN.trans_le (pow_le_pow_right₀ (by norm_num) hs))
  rw [hw.high_fraction ht,add_sub_cancel_left,abs_mul,abs_pow,
    abs_of_neg (by norm_num : (-1/2:ℚ) < 0),neg_div,neg_neg,div_pow,one_pow,
    ← mul_div_assoc,mul_one,div_lt_iff₀ (by positivity)]
  exact hh.trans_eq (mul_comm _ _)

theorem Crossing.long_fraction (hw : Crossing w) (ht : 46*depth w ≤ 9*riseOrder w) (n : ℕ) :
    (pairCount w (n+1) longRise : ℚ) / 4^(n+1) ≤
      (1 - (pairCount w n overCut : ℚ) / 4^n) / 4 := by
  have he : (pairCount w (n+1) longRise : ℚ) + pairCount w n overCut ≤ 4^n := by
    exact_mod_cast (Nat.add_le_add_right (hw.long_count n) _).trans_eq (hw.total ht n)
  rw [pow_succ]
  field_simp
  linarith

theorem Crossing.long_below (hw : Crossing w) (hl : 9*riseOrder w < 46*depth w) (n : ℕ) :
    pairCount w n longRise = 0 := by
  apply Finset.sum_eq_zero
  intro l h
  have := ((hw.descend h).2.1 hl).2.2
  unfold eventBit longRise
  exact if_neg (by omega)

theorem Crossing.tail_limits (hw : Crossing w) {ε : ℚ} (hε : 0 < ε) :
    ∃ N : ℕ, ∀ n ≥ N, (pairCount w n longRise : ℚ) / 4^n < 1/6 + ε ∧
      5/6 - ε < (pairCount w n signedTail : ℚ) / 4^n := by
  have hl : ∃ N : ℕ, ∀ n ≥ N, (pairCount w n longRise : ℚ) / 4^n < 1/6 + ε := by
    rcases lt_or_ge (9*riseOrder w) (46*depth w) with hx|ht
    · refine ⟨0,fun n _ => ?_⟩
      rw [hw.long_below hx,Nat.cast_zero,zero_div]; positivity
    obtain ⟨N,hN⟩ := hw.high_limit ht hε
    refine ⟨N+1,?_⟩
    rintro (_|n) hn
    · omega
    have := (abs_lt.mp (hN n (by omega))).1
    exact (hw.long_fraction ht n).trans_lt (by linarith)
  obtain ⟨N,hN⟩ := hl
  refine ⟨N,fun n hn => ⟨hN n hn,?_⟩⟩
  have h : (4:ℚ)^n ≤ pairCount w n signedTail + (pairCount w n longRise : ℚ) := by
    exact_mod_cast hw.tail_count n
  have hh := hN n hn
  rw [div_lt_iff₀ (by positivity)] at hh
  rw [lt_div_iff₀ (by positivity)]
  linarith


theorem pairCount_le (w : List 𝔽) (n : ℕ) (p : List 𝔽 → Prop) :
    pairCount w n p ≤ 4^n := by
  have h : 4^n = ∑ _l ∈ unitWords (2*n), (1:ℕ) := by simp [card_unitWords,pow_mul]
  rw [h]
  apply Finset.sum_le_sum
  intro l _
  unfold eventBit
  split <;> omega

/-- A finite guarantee even at the first generation, for both sign classes. -/
theorem Crossing.three_tails (hw : Crossing w) (n : ℕ) :
    3*4^n ≤ pairCount w (n+1) signedTail := by
  have ht := hw.tail_count (n+1)
  rw [pow_succ] at ht
  have := (hw.long_count n).trans (pairCount_le w n atCut)
  omega

end WittCarryAtlas.Ternary
