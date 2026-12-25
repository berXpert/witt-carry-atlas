import WittCarryAtlas.Probes16.Rank
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

/-! Restrict a prefix by fixing its last digit to zero. -/
noncomputable section
namespace WittCarryAtlas.Propagate16
open Probes16 Module

variable {p j s : ℕ} [Fact p.Prime]

def push (y : Words p s) : Words p (s+1) :=
  fun i => if h : i.val = 0 then 0 else y ⟨i.val-1,by omega⟩

def res : (Words p (j+1) → ZMod p) →ₗ[ZMod p] (Words p j → ZMod p) where
  toFun f x := f (pad x)
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

theorem restrict_col (y : Words p s) (k : ℕ) :
    res (col y k) = (col (push y) k : Words p j → ZMod p) := by
  funext x
  have h : List.ofFn (Probes16.join (pad x : Words p (j+1)) y) =
      List.ofFn (Probes16.join x (push y)) := by
    apply List.ext_getElem (by simp; omega)
    intro i hi hi'
    rw [List.getElem_ofFn,List.getElem_ofFn]
    simp only [Probes16.join,pad,push]
    split_ifs <;> first | rfl | omega
  change col y k (pad x : Words p (j+1)) = _
  unfold col
  rw [h,show j+1+s = j+(s+1) by omega]

abbrev space (p j s : ℕ) [Fact p.Prime] :=
  Submodule.span (ZMod p) (Set.range (columns p j s))

theorem left (h : cutRank p (j+1) s = p^(j+1)) :
    cutRank p j (s+1) = p^j := by
  have top : space p (j+1) s = ⊤ := by
    apply Submodule.eq_top_of_finrank_eq
    change cutRank p (j+1) s = _
    simp [h,Words,ZMod.card]
  have le : space p (j+1) s ≤ (space p j (s+1)).comap res := by
    apply Submodule.span_le.mpr
    rintro _ ⟨⟨y,k⟩,rfl⟩
    change res (col y k.val) ∈ space p j (s+1)
    rw [restrict_col]
    exact Submodule.subset_span ⟨(push y,⟨k.val,by omega⟩),rfl⟩
  have all : space p j (s+1) = ⊤ := by
    apply top_unique
    intro f _
    let g : Words p (j+1) → ZMod p := fun x => f (fun i => x i.castSucc)
    have hg : res g = f := by
      funext x
      change f (fun i : Fin j => (pad x : Words p (j+1)) i.castSucc) = f x
      congr 1
      funext i
      simp [pad]
    rw [← hg]
    exact le (show g ∈ space p (j+1) s by rw [top]; trivial)
  change finrank (ZMod p) (space p j (s+1)) = _
  rw [all]
  simp [Words,ZMod.card]

end WittCarryAtlas.Propagate16
