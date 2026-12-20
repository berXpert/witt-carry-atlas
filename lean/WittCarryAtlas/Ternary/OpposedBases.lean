import WittCarryAtlas.Ternary.OpposedLoops
import Mathlib.Tactic.FinCases

/-! # Returning seeds and induction at every positive index -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
local notation "Steps" => List (𝔽 × 𝔽)
local notation "Mat" => Matrix (Fin 2) (Fin 2) 𝒫

def loopH : Mat := !![1,0;0,-1]
def loopK : Mat := !![0,-1;1,0]
def loopJ : Mat := !![0,1;1,0]

private theorem three : (3 : 𝒫) = 0 := CharP.cast_eq_zero _ 3

private theorem seedH : realizes 1 loopH := by
  refine ⟨_,⟨[(1,1),(1,1),(1,1)],by simp [validSteps],by simp only [balance]; decide,rfl,rfl⟩,
    !![1,3;-1,-3],?_⟩
  apply Matrix.ext
  intro i j
  fin_cases i <;> fin_cases j <;>
    simp [transfer,stepMatrix,balance,endDigit,loopH,Matrix.mul_apply,Fin.sum_univ_two,smul_eq_mul]
  · linear_combination X*three
  · linear_combination -three
  · linear_combination -X*three
  · linear_combination X*three

private theorem seedK : realizes 1 loopK := by
  refine ⟨_,⟨[(-1,1),(1,1),(1,1)],by simp [validSteps],by simp only [balance]; decide,rfl,rfl⟩,
    !![-3,-5;3,5],?_⟩
  apply Matrix.ext
  intro i j
  fin_cases i <;> fin_cases j <;>
    simp [transfer,stepMatrix,balance,endDigit,loopK,Matrix.mul_apply,Fin.sum_univ_two,smul_eq_mul]
  · ring
  · linear_combination (3*X-1)*three
  · ring
  · linear_combination -2*X*three

set_option maxHeartbeats 1200000 in
private theorem seedJ : realizes 1 loopJ := by
  refine ⟨_,⟨[(1,1),(1,-1),(1,1),(1,1),(1,1)],by simp [validSteps],
    by simp only [balance]; decide,rfl,rfl⟩,
    !![-2*X^2-8*X+3,-6*X^2+X+13;2*X^2+6*X-12,6*X^2-7*X-15],?_⟩
  apply Matrix.ext
  intro i j
  fin_cases i <;> fin_cases j <;>
    simp [transfer,stepMatrix,balance,endDigit,loopJ,Matrix.mul_apply,Fin.sum_univ_two,smul_eq_mul]
  · linear_combination 2*X*three
  · linear_combination (-2*X-1)*three
  · linear_combination -3*X*three
  · linear_combination 5*X*three

private theorem brackets : loopK*loopJ-loopJ*loopK = loopH ∧
    loopH*loopJ-loopJ*loopH = loopK ∧ loopH*loopK-loopK*loopH = loopJ := by
  refine ⟨?_,?_,?_⟩ <;> apply Matrix.ext <;> intro i j <;> fin_cases i <;> fin_cases j <;>
    simp [loopH,loopK,loopJ] <;>
    first | linear_combination three | linear_combination -three

theorem returning_all (j : ℕ) (hj : 0 < j) :
    realizes j loopH ∧ realizes j loopK ∧ realizes j loopJ := by
  induction j using Nat.strong_induction_on with
  | h j ih =>
    by_cases he : j = 1
    · subst j; exact ⟨seedH,seedK,seedJ⟩
    let s := j/2
    let t := j-s
    have hs : 0 < s := by unfold s; omega
    have ht : 0 < t := by unfold t s; omega
    obtain ⟨hH,hK,_⟩ := ih s (by unfold s; omega) hs
    obtain ⟨_,hK',hJ⟩ := ih t (by unfold t; omega) ht
    have hu := returning_bracket hs ht hK hJ
    have hv := returning_bracket hs ht hH hJ
    have hw := returning_bracket hs ht hH hK'
    rw [show s+t = j by unfold t s; omega,brackets.1] at hu
    rw [show s+t = j by unfold t s; omega,brackets.2.1] at hv
    rw [show s+t = j by unfold t s; omega,brackets.2.2] at hw
    exact ⟨hu,hv,hw⟩

end WittCarryAtlas.Ternary
