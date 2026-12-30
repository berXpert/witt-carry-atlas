import Mathlib.Tactic.Basic

/-! # KJ4: finite coverage by the tangent upper and lower certificates -/
namespace WittCarryAtlas.Binomial.TangentFrontier

def Below (h e a H E A : Nat) : Prop := h ≤ H ∧ e ≤ E ∧ a ≤ A

def Upper (h e a : Nat) : Prop :=
  Below 300 0 300 h e a ∨ Below 312 312 0 h e a ∨
  Below 311 311 299 h e a ∨ Below 0 311 311 h e a

def Lower (h e a : Nat) : Prop :=
  Below h e a 324 311 298 ∨ Below h e a 324 310 299 ∨
  Below h e a 299 324 310 ∨ Below h e a 299 310 324 ∨
  Below h e a 311 324 298 ∨ Below h e a 310 324 299

theorem coverage {h e a : Nat} (hh : h ≤ 324) (he : e ≤ 324) (ha : a ≤ 324) :
    Upper h e a ↔ ¬ Lower h e a := by
  unfold Upper Lower Below
  omega

/-- Conditional on four positive and six negative certificates for a monotone
predicate, the upper tests classify every point of the box. -/
theorem classification (P : Nat → Nat → Nat → Prop)
    (mono : ∀ {h e a H E A}, Below h e a H E A → P h e a → P H E A)
    (p₁ : P 300 0 300) (p₂ : P 312 312 0) (p₃ : P 311 311 299) (p₄ : P 0 311 311)
    (n₁ : ¬ P 324 311 298) (n₂ : ¬ P 324 310 299) (n₃ : ¬ P 299 324 310)
    (n₄ : ¬ P 299 310 324) (n₅ : ¬ P 311 324 298) (n₆ : ¬ P 310 324 299)
    {h e a : Nat} (hh : h ≤ 324) (he : e ≤ 324) (ha : a ≤ 324) :
    P h e a ↔ Upper h e a := by
  constructor
  · intro hp
    apply (coverage hh he ha).mpr
    rintro (h₁|h₂|h₃|h₄|h₅|h₆)
    · exact n₁ (mono h₁ hp)
    · exact n₂ (mono h₂ hp)
    · exact n₃ (mono h₃ hp)
    · exact n₄ (mono h₄ hp)
    · exact n₅ (mono h₅ hp)
    · exact n₆ (mono h₆ hp)
  · rintro (h₁|h₂|h₃|h₄)
    · exact mono h₁ p₁
    · exact mono h₂ p₂
    · exact mono h₃ p₃
    · exact mono h₄ p₄

def Corners (h e a : Nat) : Prop :=
  (h = 300 ∧ e = 0 ∧ a = 300) ∨ (h = 312 ∧ e = 312 ∧ a = 0) ∨
  (h = 311 ∧ e = 311 ∧ a = 299) ∨ (h = 0 ∧ e = 311 ∧ a = 311)

/-- The four generators are exactly the minimal points of the union. -/
theorem minimal (h e a : Nat) :
    (Upper h e a ∧ ∀ H E A, Below H E A h e a → Upper H E A → Below h e a H E A) ↔
    Corners h e a := by
  constructor
  · rintro ⟨hU, hm⟩
    unfold Corners
    rcases hU with h₁|h₂|h₃|h₄
    · have hr := hm _ _ _ h₁ (by unfold Upper Below; omega)
      unfold Below at h₁ hr
      omega
    · have hr := hm _ _ _ h₂ (by unfold Upper Below; omega)
      unfold Below at h₂ hr
      omega
    · have hr := hm _ _ _ h₃ (by unfold Upper Below; omega)
      unfold Below at h₃ hr
      omega
    · have hr := hm _ _ _ h₄ (by unfold Upper Below; omega)
      unfold Below at h₄ hr
      omega
  · intro hc
    unfold Corners at hc
    unfold Upper Below
    exact ⟨by omega, fun H E A ht hu => by omega⟩

end WittCarryAtlas.Binomial.TangentFrontier
