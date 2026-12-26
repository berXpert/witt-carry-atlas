import WittCarryAtlas.Bit16.Site

/-! Binary suffix rank from the final-bit derivative. -/
noncomputable section
namespace WittCarryAtlas.Stairs16
open Bit16 Module

abbrev Row (V : Type) := V → Bit → Bit
variable {V : Type}

def diff : Row V →ₗ[Bit] (V → Bit) where
  toFun f v := f v 1 + f v 0
  map_add' f g := by funext v; simp; abel
  map_smul' c f := by funext v; simp [mul_add]

def Base (S : Submodule Bit (Row V)) := ∀ a : V → Bit, (fun v (_ : Bit) => a v) ∈ S

def derivatives (S : Submodule Bit (Row V)) := S.map diff

theorem rank_formula [Fintype V] {S : Submodule Bit (Row V)} (h : Base S) :
    finrank Bit S = Fintype.card V + finrank Bit (derivatives S) := by
  let F := diff.domRestrict S
  let e : (V → Bit) →ₗ[Bit] LinearMap.ker F :=
    { toFun := fun a => ⟨⟨fun v _ => a v,h a⟩,by
        apply LinearMap.mem_ker.mpr
        funext v
        exact (show ∀ x : Bit, x+x = 0 by decide) (a v)⟩
      map_add' := by intros; rfl
      map_smul' := by intros; rfl }
  have hi : Function.Injective e := by
    intro a b eq
    funext v
    exact congrArg (fun x => x.val.val v 0) eq
  have hs : Function.Surjective e := by
    intro x
    refine ⟨fun v => x.val.val v 0,?_⟩
    apply Subtype.ext
    apply Subtype.ext
    funext v b
    have hz : x.val.val v 1 + x.val.val v 0 = 0 :=
      congrFun (LinearMap.mem_ker.mp x.property) v
    change x.val.val v 0 = x.val.val v b
    rcases (show ∀ a : Bit, a = 0 ∨ a = 1 by decide) b with rfl|rfl
    · rfl
    · exact (show ∀ a b : Bit, a+b = 0 → b = a by decide) _ _ hz
  have hd := le_antisymm (LinearMap.finrank_le_finrank_of_surjective hs)
    (LinearMap.finrank_le_finrank_of_injective hi)
  rw [finrank_pi] at hd
  have q := F.finrank_range_add_finrank_ker
  rw [hd,add_comm] at q
  unfold F at q
  rw [LinearMap.range_domRestrict] at q
  exact q.symm

end WittCarryAtlas.Stairs16
