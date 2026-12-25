import WittCarryAtlas.Propagate16.Left

/-! Restrict numeric probe columns to a prescribed boundary digit. -/
noncomputable section
namespace WittCarryAtlas.Neighbors16
open Probes16 Propagate16 Module

variable {p j s : ℕ}

def prepend (a : ZMod p) (y : Words p s) : Words p (s+1) :=
  fun i => if h : i.val = 0 then a else y ⟨i.val-1,by omega⟩

def append (x : Words p j) (a : ZMod p) : Words p (j+1) :=
  fun i => if h : i.val < j then x ⟨i.val,h⟩ else a

theorem split_left (x : Words p (j+1)) :
    append (fun i : Fin j => x i.castSucc) (x (Fin.last j)) = x := by
  funext i
  unfold append
  split
  · rfl
  · congr 1; apply Fin.ext; simp; omega

theorem split_right (y : Words p (s+1)) :
    prepend (y 0) (fun i : Fin s => y i.succ) = y := by
  funext i
  unfold prepend
  split <;> apply congrArg y <;> apply Fin.ext <;> simp <;> omega

variable [Fact p.Prime]

def slice (a : ZMod p) :
    (Words p (j+1) → ZMod p) →ₗ[ZMod p] (Words p j → ZMod p) where
  toFun f x := f (append x a)
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

theorem slice_col (a : ZMod p) (y : Words p s) (k : ℕ) :
    slice a (col y k) = (col (prepend a y) k : Words p j → ZMod p) := by
  funext x
  have h : List.ofFn (Probes16.join (append x a) y) =
      List.ofFn (Probes16.join x (prepend a y)) := by
    apply List.ext_getElem (by simp; omega)
    intro i hi hi'
    rw [List.getElem_ofFn,List.getElem_ofFn]
    simp only [Probes16.join,append,prepend]
    split_ifs <;> first | rfl | omega
  change col y k (append x a) = _
  unfold col
  rw [h,show j+1+s = j+(s+1) by omega]

theorem slice_mem (a : ZMod p) :
    space p (j+1) s ≤ (space p j (s+1)).comap (slice a) := by
  apply Submodule.span_le.mpr
  rintro _ ⟨⟨y,k⟩,rfl⟩
  change slice a (col y k.val) ∈ space p j (s+1)
  rw [slice_col]
  exact Submodule.subset_span ⟨(prepend a y,⟨k.val,by omega⟩),rfl⟩

end WittCarryAtlas.Neighbors16
