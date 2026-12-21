import WittCarryAtlas.Ternary.HalvingSeed

/-! # Iteration of the eight returns and rational convergence -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v i : 𝔽} {s n h : ℕ}
variable {j m k : ℕ}
variable {x y z t : 𝒫} {l : List 𝔽}

variable {ls : List (List 𝔽)}

def validReturns (ls : List (List 𝔽)) := ∀ l ∈ ls, l ∈ eightBlocks
def fromSeed (ls : List (List 𝔽)) := halvingSeed ++ ls.flatten
def discWeight (w : List 𝔽) : ℚ := 9*(J w : ℚ) / depth w

theorem fromSeed_snoc (ls : List (List 𝔽)) (l : List 𝔽) :
    fromSeed (ls++[l]) = fromSeed ls ++ l := by simp [fromSeed]

theorem validReturns_snoc : validReturns (ls++[l]) ↔ validReturns ls ∧ l ∈ eightBlocks := by
  simp [validReturns,or_imp,forall_and]

theorem block_length (hl : l ∈ eightBlocks) : l.length = 6 := by
  rcases Finset.mem_union.mp hl with h|h
  · obtain ⟨_,_,_,_,rfl⟩ := block_one h; rfl
  · obtain ⟨_,_,_,_,rfl⟩ := block_two h; rfl

theorem validReturns.family (hl : validReturns ls) :
    let w := fromSeed ls
    let n := ls.length
    OppCross w ∧ 27*J w < 2*depth w ∧ w.length = 9+6*n ∧
    depth w = 108*18^n ∧ J w = 4*9^n ∧ lowSign w*discSign w = (-1)^n := by
  induction ls using List.reverseRec with
  | nil =>
    obtain ⟨hw,hd,_,ha,_,hj,hs⟩ := halving_seed
    change OppCross halvingSeed ∧ _
    refine ⟨hw,?_⟩
    simp only [fromSeed,List.flatten_nil,List.append_nil,List.length_nil,hd,ha,hj,hs,pow_zero]
    exact ⟨by decide,rfl,by decide,by decide,one_mul _⟩
  | append_singleton ls l ih =>
    obtain ⟨hv,hb⟩ := validReturns_snoc.mp hl
    obtain ⟨hw,hj,hlen,hd,he,ha⟩ := ih hv
    obtain ⟨hw',hd',he',hs',hj'⟩ := hw.halve hj hb
    dsimp only
    rw [List.length_append,List.length_singleton,fromSeed_snoc]
    refine ⟨hw',hj',?_,?_,?_,?_⟩
    · rw [List.length_append,hlen,block_length hb]; omega
    · rw [hd',hd,pow_succ]; ring
    · rw [he',he,pow_succ]; ring
    · have hh : lowSign (fromSeed ls++l)^2 = 1 := unit_sq (depth_first _).2.2
      rw [hs',pow_succ,← ha]
      linear_combination -(lowSign (fromSeed ls) * discSign (fromSeed ls))*hh

theorem validReturns.weight (hl : validReturns ls) :
    discWeight (fromSeed ls) = 1/(3*2^ls.length) := by
  obtain ⟨_,_,_,hd,hj,_⟩ := hl.family
  rw [discWeight,hd,hj,show 18 = 9*2 by rfl,mul_pow]
  push_cast
  field_simp
  ring

theorem weight_tends_zero {ε : ℚ} (hε : 0 < ε) :
    ∃ N : ℕ, ∀ ls, validReturns ls → N ≤ ls.length →
      0 < discWeight (fromSeed ls) ∧ discWeight (fromSeed ls) < ε := by
  obtain ⟨N,hN⟩ := pow_unbounded_of_one_lt (1/ε) (by norm_num : (1:ℚ) < 2)
  refine ⟨N,fun ls hl hn => ?_⟩
  rw [hl.weight]
  have hh := (div_lt_iff₀ hε).mp (hN.trans_le (pow_le_pow_right₀ (by norm_num) hn))
  exact ⟨by positivity,(div_lt_iff₀ (by positivity)).mpr (by linarith)⟩

end WittCarryAtlas.Ternary
