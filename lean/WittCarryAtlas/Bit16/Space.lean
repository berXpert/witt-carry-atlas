import WittCarryAtlas.Bit16.Flip
import WittCarryAtlas.Probes16.Rank
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

/-! The compatible output space and its coefficient test. -/
noncomputable section
namespace WittCarryAtlas.Bit16
open Witt Module Probes16
variable {U V : Type}

abbrev Output (U V : Type) := U → V → Bit → Bit

def encode : ((U × V → Bit) × (U → Bit)) →ₗ[Bit] Output U V where
  toFun q u v b := q.1 (u,v) + b*q.2 u
  map_add' q r := by funext u v b; simp; ring
  map_smul' c q := by funext u v b; simp; ring

abbrev space (U V : Type) := LinearMap.range (encode (U:=U) (V:=V))

def delta (h : Output U V) (u : U) (v : V) := h u v 1 + h u v 0

theorem delta_encode (q : (U × V → Bit) × (U → Bit)) (u : U) (v : V) :
    delta (encode q) u v = q.2 u := by
  change q.1 (u,v) + 1*q.2 u + (q.1 (u,v) + 0*q.2 u) = q.2 u
  exact (show ∀ x y : Bit, x + 1*y + (x + 0*y) = y by decide) _ _

theorem unique [Nonempty V] : Function.Injective (encode (U:=U) (V:=V)) := by
  intro q r h
  obtain ⟨v⟩ := ‹Nonempty V›
  apply Prod.ext
  · funext t
    simpa [encode] using congrFun (congrFun (congrFun h t.1) t.2) 0
  · funext u
    rw [← delta_encode q u v,h,delta_encode]

theorem test (h : Output U V) :
    h ∈ space U V ↔ ∃ g : U → Bit, ∀ u v, delta h u v = g u := by
  constructor
  · rintro ⟨q,rfl⟩
    exact ⟨q.2,delta_encode q⟩
  · rintro ⟨g,hg⟩
    refine ⟨(fun t => h t.1 t.2 0,g),?_⟩
    funext u v b
    change h u v 0 + b*g u = h u v b
    rw [← hg u v,delta]
    rcases (show ∀ x : Bit, x = 0 ∨ x = 1 by decide) b with rfl | rfl
    · simp
    · exact (show ∀ x y : Bit, x + 1*(y+x) = y by decide) _ _

theorem dimension (U V : Type) [Fintype U] [Fintype V] [Nonempty V] :
    finrank Bit (space U V) = Fintype.card U * Fintype.card V + Fintype.card U := by
  rw [space,LinearMap.finrank_range_of_inj unique,finrank_prod,finrank_pi,finrank_pi,
    Fintype.card_prod]

abbrev Bits (s : ℕ) := Words 2 s

theorem capacity (s t : ℕ) :
    finrank Bit (space (Bits s) (Bits t)) = 2^(s+t)+2^s := by
  rw [dimension,pow_add]
  simp [Bits,Words,ZMod.card]

def reading (s t d : ℕ) : Output (Bits s) (Bits t) :=
  fun u v b => (A ((List.ofFn u ++ List.ofFn v) ++ [b])).coeff d

theorem coeff_test (s t d : ℕ) :
    reading s t d ∈ space (Bits s) (Bits t) ↔
      ∃ g : Bits s → Bit, ∀ u v, (A (List.ofFn u ++ List.ofFn (v : Bits t))).coeff d = g u := by
  rw [test]
  simp only [delta,reading,flip_coeff]

end WittCarryAtlas.Bit16
