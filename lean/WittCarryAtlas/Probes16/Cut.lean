import WittCarryAtlas.Geometry.Reconstruction
import Mathlib.LinearAlgebra.Dimension.Constructions

/-! Unfoldings of the numeric reconstruction vector over every prime field. -/
noncomputable section
namespace WittCarryAtlas.Probes16
open Witt Geometry.Reconstruction Module Polynomial

abbrev Words (p n : ℕ) := Fin n → ZMod p

variable {p j s : ℕ} [Fact p.Prime]

def join (x : Words p j) (y : Words p s) : Words p (j+s) :=
  fun i => if h : i.val < j then x ⟨i.val,h⟩ else y ⟨i.val-j,by omega⟩

def col (y : Words p s) (k : ℕ) (x : Words p j) :=
  (A (List.ofFn (join x y))).coeff (D p (j+s+1) (k+1))

theorem difference (x : Words p j) (y z : Words p s) (k : ℕ) (hk : k < j+s)
    (agree : ∀ i : Fin s, j+i.val < k → y i = z i) :
    col y k x - col z k x =
      (-1 : ZMod p)^(j+s-k) * (join x y ⟨k,hk⟩ - join x z ⟨k,hk⟩) := by
  have hpre : ∀ i < k, (List.ofFn (join x y))[i]? = (List.ofFn (join x z))[i]? := by
    intro i hi
    rw [List.getElem?_eq_getElem (by simp; omega), List.getElem?_eq_getElem (by simp; omega),
      List.getElem_ofFn,List.getElem_ofFn]
    simp only [join]
    split
    · rfl
    · exact congrArg some (agree ⟨i-j,by omega⟩ (by simp; omega))
  have h := (prefix_coefficient (by simp) (by simpa using hk) hpre).2
  simpa only [List.length_ofFn,List.getElem_ofFn,coeff_sub,col] using h

abbrev Keys (p j s : ℕ) := Fin j ⊕ Unit ⊕ (Σ i : Fin s, Words p i.val)

def pad {i : ℕ} (u : Words p i) : Words p s :=
  fun a => if h : a.val < i then u ⟨a.val,h⟩ else 0

def gen : Keys p j s → Words p j → ZMod p
  | .inl a => col (0 : Words p s) a.val
  | .inr (.inl _) => fun _ => 1
  | .inr (.inr ⟨a,u⟩) => col (pad u : Words p s) (j+a.val)

def columns (p j s : ℕ) [Fact p.Prime] (a : Words p s × Fin (j+s)) : Words p j → ZMod p :=
  col a.1 a.2.val

theorem span_bound :
    Submodule.span (ZMod p) (Set.range (columns p j s)) ≤
      Submodule.span (ZMod p) (Set.range (gen (p:=p) (j:=j) (s:=s))) := by
  apply Submodule.span_le.mpr
  rintro _ ⟨⟨y,k⟩,rfl⟩
  let V := Submodule.span (ZMod p) (Set.range (gen (p:=p) (j:=j) (s:=s)))
  have mem (i : Keys p j s) : gen i ∈ V := Submodule.subset_span ⟨i,rfl⟩
  change col y k.val ∈ V
  by_cases h : k.val < j
  · have he : (col y k.val : Words p j → ZMod p) = col (0 : Words p s) k.val := by
      funext x
      apply sub_eq_zero.mp
      simpa [join,h] using difference x y 0 k.val k.isLt (by intros; omega)
    rw [he]
    exact mem (.inl ⟨k.val,h⟩)
  · let i : Fin s := ⟨k.val-j,by omega⟩
    let u : Words p i.val := fun a => y ⟨a.val,lt_trans a.isLt i.isLt⟩
    let z : Words p s := pad u
    have agree (a : Fin s) (ha : j+a.val < k.val) : y a = z a := by
      have lt : a.val < i.val := by unfold i; simp; omega
      simp [z,pad,lt,u]
    let c := (-1 : ZMod p)^(j+s-k.val) * (y i - z i)
    have he : (col y k.val : Words p j → ZMod p) =
        col z k.val + c • (fun _ => (1 : ZMod p)) := by
      funext x
      simp only [Pi.add_apply,Pi.smul_apply,smul_eq_mul,mul_one]
      apply sub_eq_iff_eq_add'.mp
      simpa [join,h,c,i] using difference x y z k.val k.isLt agree
    rw [he]
    apply V.add_mem
    · have e : k.val = j+i.val := by unfold i; simp; omega
      rw [e]
      exact mem (.inr (.inr ⟨i,u⟩))
    · exact V.smul_mem c (mem (.inr (.inl ())))

end WittCarryAtlas.Probes16
