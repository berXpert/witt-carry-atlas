import WittCarryAtlas.Stairs16.Rank

/-! Restricting a row space by the next i prefix digits. -/
noncomputable section
namespace WittCarryAtlas.Stairs16
open Bit16 Module
variable {i t : ℕ}

def merge (u : Bits i) (v : Bits (t-i)) : Bits t :=
  fun a => if h : a.val < i then u ⟨a.val,h⟩ else v ⟨a.val-i,by omega⟩

def tail (i : ℕ) (w : Bits t) : Bits (t-i) := fun a => w ⟨i+a.val,by omega⟩

theorem tail_merge (u : Bits i) (v : Bits (t-i)) :
    tail i (merge (t:=t) u v) = v := by
  funext a
  unfold tail merge
  simp

theorem split (hi : i ≤ t) (w : Bits t) :
    ∃ u : Bits i, merge (t:=t) u (tail i w) = w := by
  refine ⟨fun a => w ⟨a.val,by omega⟩,?_⟩
  funext a
  unfold merge
  split
  · rfl
  · unfold tail; apply congrArg w; apply Fin.ext; simp; omega

def slices (S : Submodule Bit (Row (Bits t))) (i : ℕ) :=
  Submodule.span Bit {g : Row (Bits (t-i)) |
    ∃ f ∈ S, ∃ u : Bits i, g = fun v => f (merge (t:=t) u v)}

theorem base_slices {S : Submodule Bit (Row (Bits t))} (hs : Base S) (i : ℕ) :
    Base (slices S i) := by
  intro a
  apply Submodule.subset_span
  exact ⟨_,hs (a ∘ tail i),0,by funext v b; simp [tail_merge]⟩

variable (S : Submodule Bit (Row (Bits t)))

theorem restrict_mem (f : derivatives S) (u : Bits i) :
    (fun v => f.val (merge (t:=t) u v)) ∈ derivatives (slices S i) := by
  obtain ⟨g,hg,he⟩ := f.property
  rw [← he]
  exact ⟨_,Submodule.subset_span ⟨g,hg,u,rfl⟩,rfl⟩

def collect (i : ℕ) : derivatives S →ₗ[Bit] (Bits i → derivatives (slices S i)) where
  toFun f u := ⟨_,restrict_mem S f u⟩
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

theorem restrict_bound (hi : i ≤ t) :
    finrank Bit (derivatives S) ≤ 2^i * finrank Bit (derivatives (slices S i)) := by
  have h : Function.Injective (collect S i) := by
    intro f g e
    apply Subtype.ext
    funext w
    obtain ⟨u,hu⟩ := split hi w
    have he := congrFun (congrArg Subtype.val (congrFun e u)) (tail i w)
    change f.val (merge (t:=t) u (tail i w)) = g.val (merge (t:=t) u (tail i w)) at he
    rwa [hu] at he
  have hh := LinearMap.finrank_le_finrank_of_injective h
  rw [finrank_pi_fintype] at hh
  simpa only [Finset.sum_const,Finset.card_univ,Bits,Probes16.Words,Fintype.card_fun,
    Fintype.card_fin,ZMod.card,smul_eq_mul] using hh

end WittCarryAtlas.Stairs16
