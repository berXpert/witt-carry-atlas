import WittCarryAtlas.Ternary.State17

/-! # Directed graph of the three pivot coefficients -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v i : 𝔽} {s n h : ℕ}
variable {j m k : ℕ}
variable {x y z t : 𝒫} {l : List 𝔽}

theorem update17_bijective (i c : 𝔽) : Function.Bijective (update17 i c) := by
  let f : State17 → State17 := fun v =>
    let p := v.1+c
    let q := v.2.1+i*p
    (p,q,v.2.2-i-p-i*q)
  have hl : Function.LeftInverse f (update17 i c) := by
    rintro ⟨p,q,s⟩; simp [f,update17]; ring
  have hr : Function.RightInverse f (update17 i c) := by
    rintro ⟨p,q,s⟩; simp [f,update17]; ring
  exact ⟨hl.injective,hr.surjective⟩

def near17 (u v : State17) : ℕ → Bool
  | 0 => decide (u = v)
  | n+1 => decide (u = v) ||
    near17 (update17 1 1 u) v n || near17 (update17 1 2 u) v n ||
    near17 (update17 2 1 u) v n || near17 (update17 2 2 u) v n

theorem near17_step (u v : State17) (n : ℕ) :
    near17 u v (n+1) ↔ u = v ∨ ∃ i c, i ≠ 0 ∧ c ≠ 0 ∧ near17 (update17 i c u) v n := by
  have h : ∀ a : 𝔽, a ≠ 0 → a = 1 ∨ a = 2 := by decide
  simp only [near17,Bool.or_eq_true,decide_eq_true_eq]
  constructor
  · rintro ((((r|r)|r)|r)|r)
    · exact .inl r
    · exact .inr ⟨1,1,by decide,by decide,r⟩
    · exact .inr ⟨1,2,by decide,by decide,r⟩
    · exact .inr ⟨2,1,by decide,by decide,r⟩
    · exact .inr ⟨2,2,by decide,by decide,r⟩
  · rintro (r|⟨i,c,hi,hc,hv⟩)
    · tauto
    rcases h i hi with rfl|rfl <;> rcases h c hc with rfl|rfl <;> tauto

set_option maxHeartbeats 4000000 in
theorem diameter17 :
    Fintype.card State17 = 27 ∧ (∀ u v, near17 u v 4 = true) ∧
    near17 (0,2,0) (0,0,0) 3 = false := by
  refine ⟨by simp [State17],?_,by decide +kernel⟩
  decide +kernel

end WittCarryAtlas.Ternary
