import WittCarryAtlas.Neighbors16.Slice

/-! Neighboring numeric cut ranks differ by at most a factor of the alphabet size. -/
noncomputable section
namespace WittCarryAtlas.Neighbors16
open Probes16 Propagate16 Module
variable {p j s : ℕ} [Fact p.Prime]

def collect : space p (j+1) s →ₗ[ZMod p] (ZMod p → space p j (s+1)) where
  toFun f a := ⟨slice a f.val,slice_mem a f.property⟩
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

theorem collect_inj : Function.Injective (collect (p:=p) (j:=j) (s:=s)) := by
  intro f g h
  apply Subtype.ext
  funext x
  have e := congrFun (congrArg Subtype.val (congrFun h (x (Fin.last j))))
    (fun i : Fin j => x i.castSucc)
  change f.val (append _ _) = g.val (append _ _) at e
  rwa [split_left] at e

theorem grow (p j s : ℕ) [Fact p.Prime] :
    cutRank p (j+1) s ≤ p * cutRank p j (s+1) := by
  have h := LinearMap.finrank_le_finrank_of_injective (collect_inj (p:=p) (j:=j) (s:=s))
  rw [finrank_pi_fintype] at h
  simpa only [Finset.sum_const,Finset.card_univ,ZMod.card,smul_eq_mul] using h

def total : (ZMod p → space p (j+1) s) →ₗ[ZMod p] (Words p j → ZMod p) where
  toFun f := ∑ a, slice a (f a).val
  map_add' f g := by simp [Finset.sum_add_distrib]
  map_smul' c f := by simp [Finset.smul_sum]

theorem total_range : LinearMap.range (total (p:=p) (j:=j) (s:=s)) = space p j (s+1) := by
  apply le_antisymm
  · rintro _ ⟨f,rfl⟩
    exact Submodule.sum_mem _ (fun a _ => slice_mem a (f a).property)
  apply Submodule.span_le.mpr
  rintro _ ⟨⟨y,k⟩,rfl⟩
  let z : Words p s := fun i => y i.succ
  have hz : col z k.val ∈ space p (j+1) s :=
    Submodule.subset_span ⟨(z,⟨k.val,by omega⟩),rfl⟩
  let v : space p (j+1) s := ⟨col z k.val,hz⟩
  refine ⟨fun a => if a = y 0 then v else 0,?_⟩
  change (∑ a : ZMod p, slice a (if a = y 0 then v else 0).val) =
    (col y k.val : Words p j → ZMod p)
  rw [Fintype.sum_eq_single (y 0) (by intro a ha; simp [ha]),if_pos rfl]
  exact (slice_col (y 0) z k.val).trans (congrArg (fun u => col u k.val) (split_right y))

theorem shrink (p j s : ℕ) [Fact p.Prime] :
    cutRank p j (s+1) ≤ p * cutRank p (j+1) s := by
  have h := LinearMap.finrank_range_le (total (p:=p) (j:=j) (s:=s))
  rw [total_range,finrank_pi_fintype] at h
  simpa only [Finset.sum_const,Finset.card_univ,ZMod.card,smul_eq_mul] using h

end WittCarryAtlas.Neighbors16
