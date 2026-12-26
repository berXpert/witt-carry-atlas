import WittCarryAtlas.Stairs16.Product

/-! The derivative dimension can be read from the preceding Witt level. -/
noncomputable section
namespace WittCarryAtlas.Stairs16
open Bit16 Module Witt

def selected (s t : ℕ) (D : Set ℕ) :=
  Submodule.span Bit (insert (1 : Row (Bits t))
    {f | ∃ d ∈ D, ∃ u : Bits s, f = reading s t d u})

def previous (s t : ℕ) (D : Set ℕ) :=
  Submodule.span Bit {g : Bits t → Bit | ∃ d ∈ D, ∃ u : Bits s,
    g = fun v => (A (List.ofFn u ++ List.ofFn v)).coeff d}

theorem image (s t : ℕ) (D : Set ℕ) :
    derivatives (selected s t D) = previous s t D := by
  unfold derivatives selected previous
  rw [Submodule.map_span]
  apply le_antisymm
  · apply Submodule.span_le.mpr
    rintro _ ⟨f,hf,rfl⟩
    rcases hf with rfl|⟨d,hd,u,rfl⟩
    · rw [show diff (1 : Row (Bits t)) = 0 by
        funext v; exact (show (1:Bit)+1=0 by decide)]
      exact Submodule.zero_mem _
    · exact Submodule.subset_span ⟨d,hd,u,by funext v; exact flip_coeff _ _⟩
  · apply Submodule.span_le.mpr
    rintro _ ⟨d,hd,u,rfl⟩
    exact Submodule.subset_span ⟨reading s t d u,Or.inr ⟨d,hd,u,rfl⟩,
      by funext v; exact flip_coeff _ _⟩

theorem witt_stairs (s t : ℕ) (D : Set ℕ) (R : ℕ → ℕ)
    (hs : Base (selected s t D)) (full : ∀ j < s, R j = 2^j) :
    stairs s t (finrank Bit (previous s t D)) ≤
      (∏ j ∈ Finset.range s, R j) *
      ∏ i ∈ Finset.range (t+1), finrank Bit (slices (selected s t D) i) := by
  rw [← image]
  exact staircase hs s R full

end WittCarryAtlas.Stairs16
