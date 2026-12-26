import WittCarryAtlas.EarlySite16.Caps

/-! A projected row bound for a mixed output placement. -/
noncomputable section
namespace WittCarryAtlas.Mixed16
open EarlySite16 Module

variable {p : ℕ} [Fact p.Prime] {X Y U V : Type}

theorem growth [Fintype V] [Fintype Y]
    {S T : Submodule (ZMod p) (V → ZMod p)} (hst : S ≤ T)
    (f : (V → ZMod p) →ₗ[ZMod p] (Y → ZMod p)) :
    finrank (ZMod p) S + finrank (ZMod p) (T.map f) ≤
      finrank (ZMod p) T + finrank (ZMod p) (S.map f) := by
  have hs := (f.domRestrict S).finrank_range_add_finrank_ker
  have ht := (f.domRestrict T).finrank_range_add_finrank_ker
  rw [LinearMap.range_domRestrict] at hs ht
  let i : LinearMap.ker (f.domRestrict S) →ₗ[ZMod p] LinearMap.ker (f.domRestrict T) :=
    { toFun := fun x => ⟨⟨x.val.val,hst x.val.property⟩,x.property⟩
      map_add' := by intros; rfl
      map_smul' := by intros; rfl }
  have hi : Function.Injective i := by
    intro x y h
    exact Subtype.ext (Subtype.ext (congrArg (fun a => a.val.val) h))
  have h := LinearMap.finrank_le_finrank_of_injective hi
  omega

theorem mixed [Fintype V] [Fintype Y]
    (M : U → V → ZMod p) (u g : X → U) (v f : Y → V)
    (hone : ∀ x y, M (u x) (v y) = 1) :
    rk (fun x y => M (u x) (f y)) + rk (fun x y => M (g x) (v y)) ≤ rk M + 1 := by
  let S := Submodule.span (ZMod p) (Set.range (M ∘ u))
  let T := Submodule.span (ZMod p) (Set.range M)
  let P : (V → ZMod p) →ₗ[ZMod p] (Y → ZMod p) :=
    ⟨⟨fun h => h ∘ v,by intros; rfl⟩,by intros; rfl⟩
  have st : S ≤ T := Submodule.span_mono (by rintro _ ⟨x,rfl⟩; exact ⟨u x,rfl⟩)
  have hf : rk (fun x y => M (u x) (f y)) ≤ finrank (ZMod p) S :=
    project (M ∘ u) id f
  have hg : rk (fun x y => M (g x) (v y)) ≤ finrank (ZMod p) (T.map P) := by
    apply Submodule.finrank_mono
    apply Submodule.span_le.mpr
    rintro _ ⟨x,rfl⟩
    exact ⟨M (g x),Submodule.subset_span ⟨g x,rfl⟩,rfl⟩
  have hc : finrank (ZMod p) (S.map P) ≤ 1 := by
    let c : Unit → Y → ZMod p := fun _ _ => 1
    refine (Submodule.finrank_mono ?_).trans
      ((finrank_range_le_card (R:=ZMod p) c).trans (by simp))
    apply Submodule.map_le_iff_le_comap.mpr
    apply Submodule.span_le.mpr
    rintro _ ⟨x,rfl⟩
    change (fun y => M (u x) (v y)) ∈ Submodule.span (ZMod p) (Set.range c)
    exact Submodule.subset_span ⟨(),by funext y; exact (hone x y).symm⟩
  exact (Nat.add_le_add hf hg).trans ((growth st P).trans (Nat.add_le_add_left hc _))

end WittCarryAtlas.Mixed16
