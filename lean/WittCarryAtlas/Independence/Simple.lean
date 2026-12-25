import WittCarryAtlas.Independence.Unit

/-! Unconditional independence for zero and the single-unit inputs. -/
noncomputable section

open Polynomial
namespace WittCarryAtlas.Independence

variable {p n : ℕ} [hp : Fact p.Prime]

/-- Inputs with at most one unit digit and all remaining digits zero. -/
def simple : Option (Fin n) → Digits p n
  | none => 0
  | some i => unitDigit i

theorem simple_injective : Function.Injective (simple (p := p) (n := n)) := by
  intro i j h
  cases i with
  | none =>
    cases j with
    | none => rfl
    | some j => exact False.elim (unitDigit_ne (p := p) j h.symm)
  | some i =>
    cases j with
    | none => exact False.elim (unitDigit_ne (p := p) i h)
    | some j =>
      by_cases hij : i = j
      · rw [hij]
      · have h' := congrFun h i
        simp [simple, unitDigit, hij] at h'

private theorem simple_terms (i : Option (Fin n)) :
    (transformed (simple (p := p) i)).coeff (top (simple (p := p) i)) ≠ 0 ∧
    ∀ k : ℕ, top (simple (p := p) i) < k →
      (transformed (simple (p := p) i)).coeff k = 0 := by
  cases i with
  | none => exact zero_top
  | some i => exact unit_top i

private theorem simple_kernel (c : Option (Fin n) → ZMod p)
    (h : ∑ a, c a • transformed (simple (p := p) a) = 0) (i : Option (Fin n)) : c i = 0 := by
  classical
  by_contra hi
  let s := Finset.univ.filter (fun a => c a ≠ 0)
  have hs : s.Nonempty := ⟨i, Finset.mem_filter.mpr ⟨Finset.mem_univ _, hi⟩⟩
  obtain ⟨a, ha, hmax⟩ := Finset.exists_max_image s (fun j => top (simple (p := p) j)) hs
  have hca := (Finset.mem_filter.mp ha).2
  have e := congrArg (fun f : (ZMod p)[X] => f.coeff (top (simple (p := p) a))) h
  simp only [finsetSum_coeff, coeff_smul, smul_eq_mul, coeff_zero] at e
  rw [Finset.sum_eq_single a] at e
  · exact (mul_ne_zero hca (simple_terms a).1) e
  · intro b _ hba
    by_cases hb : c b = 0
    · rw [hb, zero_mul]
    have le := hmax b (Finset.mem_filter.mpr ⟨Finset.mem_univ _, hb⟩)
    have lt : top (simple (p := p) b) < top (simple (p := p) a) :=
      lt_of_le_of_ne le (fun eq => hba (simple_injective (top_injective eq)))
    rw [(simple_terms b).2 _ lt, mul_zero]
  · simp

theorem independent_simple (p n : ℕ) [Fact p.Prime] :
    LinearIndependent (ZMod p) (fun i : Option (Fin n) => row (simple (p := p) i)) := by
  apply Fintype.linearIndependent_iff.mpr
  intro c h i
  let d : Option (Fin n) → ZMod p := fun j =>
    match j with
    | none => c none + ∑ k, c (some k)
    | some k => c (some k)
  have e : ∑ a, d a • transformed (simple (p := p) a) = 0 := by
    rw [Fintype.sum_option] at h ⊢
    simp only [simple, d, zero_transform, unit_transform, smul_sub,
      Finset.sum_sub_distrib, add_smul, Finset.sum_smul] at h ⊢
    rw [← h]
    abel
  have hsome (k : Fin n) : c (some k) = 0 := simple_kernel d e (some k)
  cases i with
  | some i => exact hsome i
  | none =>
    have hnone := simple_kernel d e none
    simpa [d, hsome] using hnone

theorem independent_binary_one :
    LinearIndependent (ZMod 2) (row (p := 2) (n := 1)) := by
  apply universal_of_nonlinear
  intro a ha hunit
  have e : ∀ b : Digits 2 1, b = 0 ∨ b = unitDigit 0 := by decide
  exact False.elim ((hunit 0) ((e a).resolve_left ha))

end WittCarryAtlas.Independence
