import WittCarryAtlas.Independence.Degrees
import Mathlib.Algebra.Module.BigOperators
import Mathlib.LinearAlgebra.LinearIndependent.Defs
import Mathlib.Data.Finset.Max

/-! Reduction of universal independence to the top terms of explicit
linear combinations of genuine Witt responses. No rank assumption. -/
noncomputable section

open Polynomial

namespace WittCarryAtlas.Independence

variable {p n : ℕ} [hp : Fact p.Prime]

def row (w : Digits p n) : (ZMod p)[X] := Witt.U (List.ofFn w)

/-- A unit vector in digit space. -/
def unitDigit (i : Fin n) : Digits p n := fun j => if j = i then 1 else 0

theorem unitDigit_ne (i : Fin n) : unitDigit (p := p) i ≠ 0 := by
  intro h
  have e := congrFun h i
  simp [unitDigit] at e

/-- For the linear digit monomials use a two-word difference instead of
interpolation. The other rows use finite-field interpolation, with
evaluation at zero for exponent zero. -/
def weight (a w : Digits p n) : ZMod p :=
  if ∃ i, a = unitDigit i then
    (if w = a then 1 else 0) - (if w = 0 then 1 else 0)
  else ∏ i, if a i = 0 then (if w i = 0 then 1 else 0)
    else -(w i ^ (p - 1 - (a i).val))

def transformed (a : Digits p n) : (ZMod p)[X] :=
  ∑ w : Digits p n, weight a w • row w

/-- Remaining ghost-polynomial obligation for the concrete transform. -/
def TopTerms (p n : ℕ) [Fact p.Prime] : Prop :=
  ∀ a : Digits p n, (transformed a).coeff (top a) ≠ 0 ∧
    ∀ k : ℕ, top a < k → (transformed a).coeff k = 0

private theorem transform_kernel (H : TopTerms p n)
    (c : Digits p n → ZMod p)
    (h : ∑ a, c a • transformed a = 0) (i : Digits p n) : c i = 0 := by
  classical
  by_contra hi
  let s := Finset.univ.filter (fun a => c a ≠ 0)
  have hs : s.Nonempty := ⟨i, Finset.mem_filter.mpr ⟨Finset.mem_univ _, hi⟩⟩
  obtain ⟨a, ha, hmax⟩ := Finset.exists_max_image s top hs
  have hca := (Finset.mem_filter.mp ha).2
  have e := congrArg (fun f : (ZMod p)[X] => f.coeff (top a)) h
  simp only [finsetSum_coeff, coeff_smul, smul_eq_mul, coeff_zero] at e
  rw [Finset.sum_eq_single a] at e
  · exact (mul_ne_zero hca (H a).1) e
  · intro b _ hba
    by_cases hb : c b = 0
    · rw [hb, zero_mul]
    have le := hmax b (Finset.mem_filter.mpr ⟨Finset.mem_univ _, hb⟩)
    have lt : top b < top a := lt_of_le_of_ne le (fun eq => hba (top_injective eq))
    rw [(H b).2 _ lt, mul_zero]
  · simp

private def mix (c : Digits p n → ZMod p) (w : Digits p n) : ZMod p :=
  ∑ a, c a * weight a w

private theorem expand_mix (c : Digits p n → ZMod p) :
    ∑ w, mix c w • row w = ∑ a, c a • transformed a := by
  simp only [mix, transformed, Finset.sum_smul, Finset.smul_sum, mul_smul]
  exact Finset.sum_comm

/-- Invertibility of the weight matrix follows from the leading terms.
No separate theorem about multivariate interpolation is required. -/
private theorem mix_injective (H : TopTerms p n) :
    Function.Injective (mix (p := p) (n := n)) := by
  intro c d eq
  have h : ∑ a, (c - d) a • transformed a = 0 := by
    simp only [Pi.sub_apply, sub_smul, Finset.sum_sub_distrib]
    rw [← expand_mix, ← expand_mix, eq, sub_self]
  funext i
  exact sub_eq_zero.mp (transform_kernel H (c-d) h i)

/-- All p^n responses are independent once their explicit digit
transforms have the prescribed top terms. -/
theorem universal_of_topTerms (H : TopTerms p n) :
    LinearIndependent (ZMod p) (row (p := p) (n := n)) := by
  apply Fintype.linearIndependent_iff.mpr
  intro c h i
  obtain ⟨d, rfl⟩ := (Finite.injective_iff_bijective.mp (mix_injective H)).2 c
  rw [expand_mix] at h
  have hd := transform_kernel H d h
  simp [mix, hd]

end WittCarryAtlas.Independence
