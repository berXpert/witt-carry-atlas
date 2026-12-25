import WittCarryAtlas.Propagate16.Left

noncomputable section
namespace WittCarryAtlas.Propagate16
open Probes16 Module
variable {p j s : ℕ} [Fact p.Prime]

def embed : Keys p (j+1) s → Keys p j (s+1)
  | .inl a => if h : a.val < j then .inl ⟨a.val,h⟩ else .inr (.inr ⟨0,0⟩)
  | .inr (.inl _) => .inr (.inl ())
  | .inr (.inr ⟨a,u⟩) => .inr (.inr ⟨a.succ,push u⟩)

def retract : Keys p j (s+1) → Keys p (j+1) s
  | .inl a => .inl a.castSucc
  | .inr (.inl _) => .inr (.inl ())
  | .inr (.inr ⟨a,u⟩) => if h : a.val = 0 then .inl (Fin.last j)
      else .inr (.inr ⟨⟨a.val-1,by omega⟩,fun i => u ⟨i.val+1,by have ht : i.val < a.val-1 := i.isLt; omega⟩⟩)

theorem inj : Function.Injective (embed (p:=p) (j:=j) (s:=s)) := by
  apply Function.LeftInverse.injective (g:=retract)
  rintro (a|(_|⟨a,u⟩))
  · simp only [embed]
    split
    · rfl
    · simp [retract]; apply Fin.ext; simp; omega
  · rfl
  · simp [embed,retract,push]

theorem push_pad {n : ℕ} (u : Words p n) :
    push (pad u : Words p s) = (pad (push u) : Words p (s+1)) := by
  funext i
  simp only [push,pad]
  split_ifs <;> first | rfl | omega

theorem push_zero : push (0 : Words p s) = 0 := by
  funext i
  simp [push]

theorem embed_gen :
    res ∘ (gen (p:=p) (j:=j+1) (s:=s)) = gen ∘ embed := by
  funext a
  rcases a with a|(_|⟨a,u⟩)
  · by_cases h : a.val < j
    · simp only [Function.comp_apply,embed,dif_pos h,gen,restrict_col,push_zero]
    · simp only [Function.comp_apply,embed,dif_neg h,gen,restrict_col,push_zero]
      rw [show a.val = j by omega]
      have hz : (pad (0 : Words p 0) : Words p (s+1)) = 0 := by funext i; simp [pad]
      exact congrArg (fun u : Words p (s+1) => (col u j : Words p j → ZMod p)) hz.symm
  · rfl
  · simp only [Function.comp_apply,gen,embed,restrict_col,push_pad,Fin.val_succ]
    rw [show j+1+a.val = j+(a.val+1) by omega]

theorem propagate (h : LinearIndependent (ZMod p) (gen (p:=p) (j:=j) (s:=s+1))) :
    LinearIndependent (ZMod p) (gen (p:=p) (j:=j+1) (s:=s)) := by
  apply LinearIndependent.of_comp res
  rw [embed_gen]
  exact h.comp embed inj

end WittCarryAtlas.Propagate16
