import WittCarryAtlas.Protect16.Distance

/-! Arbitrary substitutions among surviving coordinates. -/
namespace WittCarryAtlas.Protect16
open Fiber16
variable {W O A : Type} {n r t : Nat} {read : W → Fin n → O} {target : W → A}

/-- Erased entries may be filled arbitrarily. Only the erasure list is known. -/
def Fits (lost : List (Fin n)) (t : Nat) (a z : Fin n → O) :=
  ∃ bad : List (Fin n), bad.length ≤ t ∧ ∀ i, i ∉ lost → i ∉ bad → a i = z i

def Repairs (r t : Nat) (read : W → Fin n → O) (target : W → A) :=
  ∀ lost : List (Fin n), lost.length ≤ r →
    ∃ decode : (Fin n → O) → A, ∀ x z, Fits lost t (read x) z → decode z = target x

theorem repair [Inhabited A] : Repairs r t read target ↔ Safe (r+2*t) read target := by
  constructor
  · intro h all le
    apply fibers.mpr
    intro x y e
    let lost := all.take r
    let a := (all.drop r).take t
    let b := (all.drop r).drop t
    have cover : lost ++ (a ++ b) = all := by simp only [lost,a,b,List.take_append_drop]
    have hl : lost.length ≤ r := by simp [lost]; omega
    obtain ⟨d,hd⟩ := h lost hl
    let z : Fin n → O := fun i => if i ∈ a then read y i else read x i
    have hx : Fits lost t (read x) z := by
      refine ⟨a,by simp [a]; omega,?_⟩
      intro i _ ha
      simp [z,ha]
    have hy : Fits lost t (read y) z := by
      refine ⟨b,by simp [b]; omega,?_⟩
      intro i hi hb
      by_cases ha : i ∈ a
      · simp [z,ha]
      have out : i ∉ all := by rw [← cover]; simp [hi,hb,ha]
      simp only [z,if_neg ha]
      exact (congrFun e ⟨i,out⟩).symm
    exact (hd x z hx).symm.trans (hd y z hy)
  · intro h lost le
    classical
    refine ⟨fun z => if p : ∃ x, Fits lost t (read x) z then target p.choose else default,?_⟩
    intro x z hx
    have p : ∃ w, Fits lost t (read w) z := ⟨x,hx⟩
    simp only [dif_pos p]
    obtain ⟨a,ha,ea⟩ := p.choose_spec
    obtain ⟨b,hb,eb⟩ := hx
    apply fibers.mp (h (lost ++ a ++ b) (by simp; omega))
    funext i
    have hi := i.property
    simp at hi
    exact (ea i.val hi.1 hi.2.1).trans (eb i.val hi.1 hi.2.2).symm

theorem repair_distance [Inhabited A] [DecidableEq O] :
    Repairs r t read target ↔
      ∀ x y, target x ≠ target y → r+2*t < dist (read x) (read y) := by
  rw [repair,distance]

theorem hierarchy {pair : W → Pair} :
    (Safe r read id → Safe r read pair) ∧
    (Safe r read pair → Safe r read (sign ∘ pair)) ∧
    (Safe r read (sign ∘ pair) → Safe r read (tie ∘ pair)) :=
  ⟨fun h l e => word_pair (h l e),fun h l e => pair_sign (h l e),
    fun h l e => sign_tie (h l e)⟩

end WittCarryAtlas.Protect16
