import WittCarryAtlas.Probes16.Rank
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

/-! Row spaces for two augmented output blocks. -/
noncomputable section
namespace WittCarryAtlas.EarlySite16
open Module Probes16
variable {p j s : ℕ} [Fact p.Prime] {X Y I J : Type}

def rk (m : X → Y → ZMod p) := finrank (ZMod p) (Submodule.span (ZMod p) (Set.range m))

theorem row_count [Fintype X] (m : X → Y → ZMod p) : rk m ≤ Fintype.card X :=
  finrank_range_le_card m

theorem project [Fintype Y] {U V : Type} (m : X → Y → ZMod p)
    (rows : U → X) (cols : V → Y) [Fintype V] :
    rk (fun u v => m (rows u) (cols v)) ≤ rk m := by
  let f : (Y → ZMod p) →ₗ[ZMod p] (V → ZMod p) :=
    ⟨⟨fun g => g ∘ cols,by intros; rfl⟩,by intros; rfl⟩
  unfold rk
  refine (Submodule.finrank_mono ?_).trans (Submodule.finrank_map_le f _)
  apply Submodule.span_le.mpr
  rintro _ ⟨u,rfl⟩
  exact ⟨m (rows u),Submodule.subset_span ⟨rows u,rfl⟩,rfl⟩

def both (L : X → Y → Option I → ZMod p) (R : X → Y → J → ZMod p)
    (x : X) (t : Option I × Y × J) := L x t.2.1 t.1 * R x t.2.1 t.2.2

def apart (L : X → Y → Option I → ZMod p) (R : X → Y → J → ZMod p)
    (u : X × Option I) (t : Y × J) := L u.1 t.1 u.2 * R u.1 t.1 t.2

def alone (R : X → Y → J → ZMod p) (x : X) (t : Y × J) := R x t.1 t.2

theorem move [Fintype Y] [Fintype J] [Fintype I]
    (L : X → Y → Option I → ZMod p) (R : X → Y → J → ZMod p)
    (one : ∀ x y, L x y none = 1)
    (locality : ∀ x i, ∃ c, ∀ y, L x y i = c) :
    rk (apart L R) = rk (alone R) ∧ rk (apart L R) ≤ rk (both L R) := by
  have he : Submodule.span (ZMod p) (Set.range (apart L R)) =
      Submodule.span (ZMod p) (Set.range (alone R)) := by
    apply le_antisymm
    · apply Submodule.span_le.mpr
      rintro _ ⟨⟨x,i⟩,rfl⟩
      obtain ⟨c,hc⟩ := locality x i
      rw [show apart L R (x,i) = c • alone R x by funext t; simp [apart,alone,hc]]
      exact Submodule.smul_mem _ _ (Submodule.subset_span ⟨x,rfl⟩)
    · apply Submodule.span_le.mpr
      rintro _ ⟨x,rfl⟩
      exact Submodule.subset_span ⟨(x,none),by funext t; simp [apart,alone,one]⟩
  have eq : rk (apart L R) = rk (alone R) := by unfold rk; rw [he]
  refine ⟨eq,eq.le.trans ?_⟩
  have e := project (both L R) id (fun t : Y × J => (none,t))
  simpa only [both,one,one_mul,id_eq,alone] using e

def block (p j s : ℕ) [Fact p.Prime] (indices : I → ℕ)
    (x : Words p j) (y : Words p s) : Option I → ZMod p
  | none => 1
  | some i => col y (indices i) x

theorem early (l : I → ℕ) (hl : ∀ i, l i < j) (x : Words p j) (i : Option I) :
    ∃ c, ∀ y : Words p s, block p j s l x y i = c := by
  cases i with
  | none => exact ⟨1,fun _ => rfl⟩
  | some i =>
    refine ⟨col (0 : Words p s) (l i) x,fun y => sub_eq_zero.mp ?_⟩
    have h := hl i
    simpa [block,Probes16.join,h] using difference x y 0 (l i) (by omega) (by intros; omega)

theorem placement [Fintype I] [Fintype J] (p j s : ℕ) [Fact p.Prime]
    (l : I → ℕ) (r : J → ℕ) (hl : ∀ i, l i < j) :
    let L := block p j s l
    let R := block p j s r
    rk (apart L R) = rk (alone R) ∧ rk (apart L R) ≤ rk (both L R) :=
  move _ _ (fun _ _ => rfl) (early l hl)

end WittCarryAtlas.EarlySite16
