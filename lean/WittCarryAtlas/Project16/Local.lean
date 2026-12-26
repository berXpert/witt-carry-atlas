import WittCarryAtlas.Independence.Reduction
import WittCarryAtlas.Probes16.Rank
import Mathlib.LinearAlgebra.Basis.VectorSpace

/-! Linear postprocessing and cut ranks after projecting independent responses. -/
noncomputable section
namespace WittCarryAtlas.Project16
open Module

variable {K W E F U V : Type} [Field K] [AddCommGroup E] [Module K E]
  [AddCommGroup F] [Module K F]

/-- A fixed linear map at the output realizes any prescribed labels. -/
theorem postprocess {g : W → E} (h : LinearIndependent K g) (labels : W → F) :
    ∃ L : E →ₗ[K] F, ∀ w, L (g w) = labels w := by
  let f := Finsupp.linearCombination K g
  have hi : Function.Injective f := h
  obtain ⟨D,hD⟩ := f.exists_leftInverse_of_injective (LinearMap.ker_eq_bot.mpr hi)
  refine ⟨(Finsupp.linearCombination K labels).comp D,fun w => ?_⟩
  have hw := DFunLike.congr_fun hD (Finsupp.single w 1)
  simp only [LinearMap.comp_apply,LinearMap.id_apply,f,
    Finsupp.linearCombination_single,one_smul] at hw
  rw [LinearMap.comp_apply,hw,Finsupp.linearCombination_single,one_smul]

theorem decoder {g : W → E} (P : E →ₗ[K] F) (h : LinearIndependent K (P ∘ g)) :
    ∃ D : F →ₗ[K] E, ∀ w, D (P (g w)) = g w :=
  postprocess h g

/-- The decoder inverts projection on the entire span of the responses. -/
theorem inverse_on_span {g : W → E} (P : E →ₗ[K] F) (h : LinearIndependent K (P ∘ g)) :
    ∃ D : F →ₗ[K] E, ∀ x ∈ Submodule.span K (Set.range g), D (P x) = x := by
  obtain ⟨D,hD⟩ := decoder P h
  refine ⟨D,fun x hx => ?_⟩
  induction hx using Submodule.span_induction with
  | mem y hy => obtain ⟨w,rfl⟩ := hy; exact hD w
  | zero => simp
  | add x y _ _ hx hy => rw [map_add,map_add,hx,hy]
  | smul a x _ hx => rw [map_smul,map_smul,hx]

def rankAt (K : Type) [Field K] [Module K E] (g : W → E) (assemble : U → V → W) :=
  finrank K (Submodule.span K (Set.range (fun u v => g (assemble u v))))

theorem full_cut [Fintype U] {g : W → E} (h : LinearIndependent K g)
    (assemble : U → V → W) (v : V) (hv : Function.Injective (fun u => assemble u v)) :
    rankAt K g assemble = Fintype.card U := by
  apply finrank_span_eq_card
  apply LinearIndependent.of_comp (LinearMap.proj v)
  exact h.comp _ hv

theorem preserved [Fintype U] {g : W → E} (P : E →ₗ[K] F) (h : LinearIndependent K (P ∘ g))
    (assemble : U → V → W) (v : V) (hv : Function.Injective (fun u => assemble u v)) :
    rankAt K g assemble = Fintype.card U ∧ rankAt K (P ∘ g) assemble = Fintype.card U :=
  ⟨full_cut (LinearIndependent.of_comp P h) assemble v hv,full_cut h assemble v hv⟩

end WittCarryAtlas.Project16
