import WittCarryAtlas.Ternary.SecondExclusions
import WittCarryAtlas.Ternary.OddSeconds
import WittCarryAtlas.Ternary.ZeroBounds
import Mathlib.Data.Nat.Factorization.Basic

/-! # Attainable second orders for all finite ternary words -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Examples
open Witt Ternary
local notation "𝔽" => ZMod 3
variable {w : List 𝔽} {b : 𝔽}
variable {n : ℕ}

/-- Start with b, then append 0b at each doubling. -/
def doublingTie (b : 𝔽) : ℕ → List 𝔽
  | 0 => [b]
  | a+1 => doublingTie b a ++ [0] ++ [b]

private theorem opened {z : List 𝔽} (hz : stateC z) (hb : b ≠ 0) :
    unitEnd (z++[b]) ∧ tied (z++[b]) ∧ depth (z++[b]) = 2*depth z ∧
    lowSign (z++[b]) = -b ∧ secondSign (z++[b]) = b := by
  obtain ⟨hd,ht,hc⟩ := hz.opening hb
  exact ⟨⟨z,b,hb,rfl⟩,ht,hd,(depth_high hz.high hb).2,by rw [secondSign,ht]; exact hc⟩

theorem doubling_pair (hb : b ≠ 0) (a : ℕ) :
    let v := doublingTie b a
    unitEnd v ∧ tied v ∧ depth v = 2^(a+1) ∧ lowSign v = -b ∧ secondSign v = b := by
  induction a with
  | zero =>
    have h := opened stateC.initial hb
    rw [initial_depth] at h
    exact h
  | succ a ih =>
    obtain ⟨hu,ht,hd,_⟩ := ih
    have hz := hu.regular.zero
    unfold tied at ht
    rw [if_neg (by omega)] at hz
    have h := opened hz.2 hb
    rw [hz.1,hd,← pow_succ'] at h
    exact h

theorem even_progression (hb : b ≠ 0) (a g : ℕ) :
    let z := gap (doublingTie b a) (g+1)
    depth z = 2^(a+1) ∧ secondDepth z = (2*(g+1)+1)*2^(a+1) ∧
    secondSign z = (-1)^g * -b := by
  obtain ⟨hu,ht,hd,ha,_⟩ := doubling_pair hb a
  have h := ht.zero_family hu g
  rwa [hd,ha] at h

/-- Either second sign can be prescribed at every attainable even order. -/
theorem even_second_word (hn : 4 ≤ n) (he : 2 ∣ n) (hb : b ≠ 0) :
    ∃ w : List 𝔽, secondDepth w = n ∧ secondSign w = b ∧ ∃ a : ℕ, depth w = 2^(a+1) := by
  obtain ⟨a,u,hu,rfl⟩ := Nat.exists_eq_two_pow_mul_odd (n := n) (by omega)
  obtain ⟨g,hg⟩ := hu
  cases a with
  | zero => rw [pow_zero,one_mul] at he; omega
  | succ a =>
    cases g with
    | zero =>
      have h1 : u = 1 := by omega
      cases a with
      | zero => rw [h1] at hn; norm_num at hn
      | succ a =>
        obtain ⟨_,ht,hd,_,hs⟩ := doubling_pair hb a
        refine ⟨_,?_,hs,a,hd⟩
        rw [ht,hd,h1,mul_one,pow_succ' 2 (a+1)]
    | succ g =>
      have hx : (-1:𝔽)^g ≠ 0 := pow_ne_zero _ (neg_ne_zero.mpr one_ne_zero)
      have hc := neg_ne_zero.mpr (mul_ne_zero hx hb)
      obtain ⟨hd,he',hs⟩ := even_progression hc a g
      rw [neg_neg,← mul_assoc,← sq,unit_sq hx,one_mul] at hs
      exact ⟨_,he'.trans (by rw [hg,mul_comm]),hs,a,hd⟩

theorem second_spectrum (n : ℕ) :
    (∃ w : List 𝔽, secondDepth w = n) ↔ (4 ≤ n ∧ 2 ∣ n) ∨ 15 ≤ n := by
  constructor
  · rintro ⟨w,rfl⟩
    exact second_allowed w
  · intro h
    by_cases he : 2 ∣ n
    · obtain ⟨w,hw,_⟩ := even_second_word (by omega) he (b := 1) one_ne_zero
      exact ⟨w,hw⟩
    have ho : Odd n := ⟨n/2,by omega⟩
    exact ⟨_,(odd_second_word (by omega) ho).2.2.1⟩

theorem second_spectrum_e (n : ℕ) :
    (∃ w : List 𝔽, e w = n) ↔ (4 ≤ n ∧ 2 ∣ n) ∨ 15 ≤ n := by
  rw [← second_spectrum]
  simp only [e_eq_natTrailingDegree,ENat.coe_inj,secondDepth]

theorem missing_seconds (hn : 0 < n) :
    (¬∃ w : List 𝔽, secondDepth w = n) ↔ n ∈ [1,2,3,5,7,9,11,13] := by
  rw [second_spectrum]
  by_cases h : n < 15
  · interval_cases n <;> decide
  · simp [le_of_not_gt h]
    omega

end WittCarryAtlas.Examples
