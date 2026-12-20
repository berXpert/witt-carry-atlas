import WittCarryAtlas.Ternary.GapScale
import WittCarryAtlas.Ternary.Coverage15
import WittCarryAtlas.Examples.ZeroContinuations

/-! # Four signed scale witnesses from the two known sibling continuations -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Examples
open Witt Ternary
local notation "𝔽" => ZMod 3
variable {w : List 𝔽} {b : 𝔽}

/-- Strict cutoff. Persistence permits equality at the boundary. -/
theorem safe_below72 (he : secondDepth w < 72) : Safe w := by
  rcases safe_or_first w with hs|⟨p,l,hp,rfl⟩
  · exact hs
  have := Rows.exceptional24 hp
  have := (hp.persistent l).2.1
  omega

private theorem realize {D m F : ℕ} {a : 𝔽} (hd : d w = D) (ha : (A w).coeff D = a)
    (hm : d (w++[0]) = m) (he : e (w++[0]) = F) (hf : F < 72)
    (hlt : 3*D < 4*m) (hb : b ≠ 0) :
    let z := twoZeros w++[b,b]
    depth z = 2*m+3*D ∧ secondDepth z = 6*m ∧ lowSign z = a ∧ secondSign z = -b := by
  rw [d_eq_natTrailingDegree,ENat.coe_inj] at hd hm
  rw [e_eq_natTrailingDegree,ENat.coe_inj] at he
  have hs := safe_below72 (w := w++[0]) (he.trans_lt hf)
  obtain ⟨hy,hb',hx,_⟩ := hs.double_repeat hm hd hb
  exact ⟨(hx hlt).1,hy,(hx hlt).2.trans (by rw [lowSign,depth,hd,ha]),hb'⟩

local notation "v₂" => ([1,0,2,2] : List 𝔽)
local notation "v₁" => ([1,0,1,1] : List 𝔽)

private theorem family₂ (hb : b ≠ 0) :
    let z := twoZeros v₂++[b,b]
    depth z = 63 ∧ secondDepth z = 72 ∧ lowSign z = -1 ∧ secondSign z = -b :=
  realize (w := v₂) (D := 13) (m := 12) (F := 37) witness_1022.1 witness_1022.2.2.1
    witness_10220.1 witness_10220.2.1 (by decide) (by decide) hb

private theorem family₁ (hb : b ≠ 0) :
    let z := twoZeros v₁++[b,b]
    depth z = 62 ∧ secondDepth z = 78 ∧ lowSign z = 1 ∧ secondSign z = -b :=
  realize (w := v₁) (D := 12) (m := 13) (F := 36) witness_1011.1 witness_1011.2.2.1
    witness_10110.1 witness_10110.2.1 (by decide) (by decide) hb

theorem witness_10220011 :
    let z : List 𝔽 := [1,0,2,2,0,0,1,1]
    depth z = 63 ∧ secondDepth z = 72 ∧ lowSign z = -1 ∧ secondSign z = -1 :=
  family₂ (b := 1) (by decide)

theorem witness_10220022 :
    let z : List 𝔽 := [1,0,2,2,0,0,2,2]
    depth z = 63 ∧ secondDepth z = 72 ∧ lowSign z = -1 ∧ secondSign z = 1 := by
  have h := family₂ (b := 2) (by decide)
  rw [show -(2 : 𝔽) = 1 by decide] at h
  exact h

theorem witness_10110011 :
    let z : List 𝔽 := [1,0,1,1,0,0,1,1]
    depth z = 62 ∧ secondDepth z = 78 ∧ lowSign z = 1 ∧ secondSign z = -1 :=
  family₁ (b := 1) (by decide)

theorem witness_10110022 :
    let z : List 𝔽 := [1,0,1,1,0,0,2,2]
    depth z = 62 ∧ secondDepth z = 78 ∧ lowSign z = 1 ∧ secondSign z = 1 := by
  have h := family₁ (b := 2) (by decide)
  rw [show -(2 : 𝔽) = 1 by decide] at h
  exact h

end WittCarryAtlas.Examples
