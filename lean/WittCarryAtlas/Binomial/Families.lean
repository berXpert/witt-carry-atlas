import WittCarryAtlas.Binomial.Seed

/-! # Two signed 8/7 families with exact exponential excess -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Binomial
open Witt Ternary
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {i c : 𝔽} {a b n h : ℕ}

local notation "seed" => ([1,0,2,2,0,0,1,1] : List 𝔽)
private def ones : Choice := (⟨1,one_ne_zero⟩,⟨1,one_ne_zero⟩)
private def lastTwo : Choice := (⟨1,one_ne_zero⟩,⟨2,by decide⟩)

def family (n : ℕ) := seed ++ (List.replicate n [0,1,1,0,1,1]).flatten

private theorem family_eq (n : ℕ) : family n = turns seed (List.replicate n ones) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    unfold family at *
    rw [List.replicate_succ',List.flatten_append,List.replicate_succ',turns_last,← ih]
    simp [turn,block,ones]

private theorem family_signs (n : ℕ) :
    lowSign (family n) = -1 ∧ secondSign (family n) = -1 := by
  cases n with
  | zero => exact seed_data.2.2.2
  | succ n =>
    rw [family_eq,List.replicate_succ']
    exact seed_data.1.last_signs _ ones

theorem seed_turns (ps : List Choice) :
    Band (turns seed ps) ∧ depth (turns seed ps) = 18^ps.length*63 ∧
      secondDepth (turns seed ps) = 18^ps.length*72 ∧
      wordExcess (turns seed ps) 8 7 = 9^ps.length := by
  obtain ⟨hs,hd,he,_⟩ := seed_data
  have hl : margin seed = 81 := by
    rw [margin,hd,he]
    decide
  have hj : 9*wordExcess seed 8 7 < (margin seed : ℕ∞) := by
    rw [seed_excess,hl]
    norm_num
  obtain ⟨hu,hx,hy,_⟩ := hs.turns_data ps
  rw [hd] at hx
  rw [he] at hy
  exact ⟨hu,hx,hy,by rw [(hs.strict_turns ps hj).1,seed_excess,mul_one]⟩

private theorem order87 {s : 𝔽} (hd : depth w = 18^n*63)
    (he : secondDepth w = 18^n*72) (hj : wordExcess w 8 7 = 9^n)
    (hs : s * lowSign w^8 = secondSign w^7) :
    HasOrder (residual (A w) (B w) 8 7 s) (504*18^n+9^n) := by
  have ht : 7*secondDepth w = 8*depth w := by rw [hd,he]; ring
  rw [HasOrder,word_order ht hs,hj,hd,show 8*(18^n*63) = 504*18^n by ring]
  push_cast
  rfl

theorem family_plus (n : ℕ) :
    let u := family n
    Band u ∧ depth u = 18^n*63 ∧ secondDepth u = 18^n*72 ∧
      lowSign u = -1 ∧ secondSign u = -1 ∧
      HasOrder (B u^7 + A u^8) (504*18^n+9^n) := by
  obtain ⟨hx,hy⟩ := family_signs n
  have hv := seed_turns (List.replicate n ones)
  rw [← family_eq,List.length_replicate] at hv
  obtain ⟨hu,hd,he,hj⟩ := hv
  refine ⟨hu,hd,he,hx,hy,?_⟩
  simpa [residual] using order87 (s := -1) hd he hj (by rw [hx,hy]; decide)

/-- Index n+1 has n full copies followed by 011022. -/
theorem family_minus (n : ℕ) :
    let u := family n ++ [0,1,1,0,2,2]
    Band u ∧ depth u = 18^(n+1)*63 ∧ secondDepth u = 18^(n+1)*72 ∧
      lowSign u = -1 ∧ secondSign u = 1 ∧
      HasOrder (B u^7 - A u^8) (504*18^(n+1)+9^(n+1)) := by
  let ps := List.replicate n ones
  have hv := seed_turns (ps++[lastTwo])
  have h := seed_data.1.last_signs ps lastTwo
  have hw : turns seed (ps++[lastTwo]) = family n ++ [0,1,1,0,2,2] := by
    rw [turns_last,show turns seed ps = family n from (family_eq n).symm]
    simp [turn,block,lastTwo]
  rw [hw] at h hv
  rw [show (ps++[lastTwo]).length = n+1 by simp [ps]] at hv
  obtain ⟨hu,hd,he,hj⟩ := hv
  have hx := h.1
  have hy := h.2.trans (by decide : -lastTwo.2.val = 1)
  refine ⟨hu,hd,he,hx,hy,?_⟩
  simpa [residual] using order87 (s := 1) hd he hj (by rw [hx,hy]; decide)

end WittCarryAtlas.Binomial
