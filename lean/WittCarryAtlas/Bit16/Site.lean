import WittCarryAtlas.Bit16.Space

/-! Simultaneous additions at a saturated cut. -/
noncomputable section
namespace WittCarryAtlas.Bit16
open Module
variable {U V U' V' : Type}

/-- Fix a prefix. Unit keeps the trivial first index of the suffix function. -/
def row (h : Output U V) (u : U) : Output Unit V := fun _ => h u

theorem rows_iff (h : Output U V) :
    (∀ u, row h u ∈ space Unit V) ↔ h ∈ space U V := by
  simp only [test]
  constructor
  · intro hr
    choose g hg using hr
    exact ⟨fun u => g u (),fun u v => hg u () v⟩
  · rintro ⟨g,hg⟩ u
    exact ⟨fun _ => g u,fun _ v => hg u v⟩

theorem refine_prefix {h : Output U V} (hh : h ∈ space U V)
    (a : U' → U) (w : U' → V' → V) :
    (fun u v b => h (a u) (w u v) b) ∈ space U' V' := by
  obtain ⟨g,hg⟩ := (test h).mp hh
  exact (test _).mpr ⟨g ∘ a,fun u v => hg _ _⟩

def expanded (P : Submodule Bit (Output Unit V)) (H : Set (Output U V)) :=
  P ⊔ Submodule.span Bit {f | ∃ h ∈ H, ∃ u, f = row h u}

variable [Fintype V] [Nonempty V]

theorem saturated {P : Submodule Bit (Output Unit V)}
    (hp : P ≤ space Unit V) (hd : finrank Bit P = Fintype.card V + 1) :
    P = space Unit V := by
  apply Submodule.eq_of_le_of_finrank_eq hp
  simp [hd,dimension]

theorem simultaneous {P : Submodule Bit (Output Unit V)}
    (hp : P ≤ space Unit V) (hd : finrank Bit P = Fintype.card V + 1)
    (H : Set (Output U V)) :
    finrank Bit (expanded P H) = finrank Bit P ↔ ∀ h ∈ H, h ∈ space U V := by
  have sub : P ≤ expanded P H := le_sup_left
  constructor
  · intro e h hh
    have he := Submodule.eq_of_le_of_finrank_eq sub e.symm
    apply (rows_iff h).mp
    intro u
    apply hp
    rw [he]
    exact (show Submodule.span Bit {f | ∃ g ∈ H, ∃ v, f = row g v} ≤ expanded P H
      from le_sup_right) (Submodule.subset_span ⟨h,hh,u,rfl⟩)
  · intro hs
    have he : expanded P H ≤ P := by
      refine sup_le le_rfl (Submodule.span_le.mpr ?_)
      rintro _ ⟨h,hh,u,rfl⟩
      rw [saturated hp hd]
      exact (rows_iff h).mpr (hs h hh) u
    rw [le_antisymm he sub]

omit [Nonempty V] in
theorem jump {P : Submodule Bit (Output Unit V)} (hp : P ≤ space Unit V)
    (H : Set (Output U V)) {h : Output U V} (hh : h ∈ H) (bad : h ∉ space U V) :
    finrank Bit P + 1 ≤ finrank Bit (expanded P H) := by
  by_contra! e
  have he := Submodule.eq_of_le_of_finrank_le
    (show P ≤ expanded P H from le_sup_left) (by omega)
  apply bad
  apply (rows_iff h).mp
  intro u
  apply hp
  rw [he]
  exact (show Submodule.span Bit {f | ∃ g ∈ H, ∃ v, f = row g v} ≤ expanded P H
    from le_sup_right) (Submodule.subset_span ⟨h,hh,u,rfl⟩)

end WittCarryAtlas.Bit16
