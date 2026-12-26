import WittCarryAtlas.Project16.Witt
import Mathlib.LinearAlgebra.Dimension.OrzechProperty

/-! Only the scheduled entries of the transformed rows are needed. -/
noncomputable section
namespace WittCarryAtlas.Project16
open Independence Module Polynomial
variable {p n : ℕ} [Fact p.Prime]

def Triangular (p n : ℕ) [Fact p.Prime] : Prop :=
  ∀ a : Digits p n, (transformed a).coeff (top a) ≠ 0 ∧
    ∀ b : Digits p n, top a < top b → (transformed a).coeff (top b) = 0

theorem transformed_independent (H : Triangular p n) :
    LinearIndependent (ZMod p) (select p (top (p:=p) (n:=n)) ∘ transformed (p:=p) (n:=n)) := by
  classical
  apply Fintype.linearIndependent_iff.mpr
  intro c h i
  by_contra hi
  let s := Finset.univ.filter (fun a => c a ≠ 0)
  have hs : s.Nonempty := ⟨i,Finset.mem_filter.mpr ⟨Finset.mem_univ _,hi⟩⟩
  obtain ⟨a,ha,hmax⟩ := Finset.exists_max_image s top hs
  have hca := (Finset.mem_filter.mp ha).2
  have e := congrFun h a
  rw [Finset.sum_apply] at e
  change ∑ b, c b * (transformed b).coeff (top a) = 0 at e
  rw [Finset.sum_eq_single a] at e
  · exact (mul_ne_zero hca (H a).1) e
  · intro b _ hba
    by_cases hb : c b = 0
    · rw [hb,zero_mul]
    have le := hmax b (Finset.mem_filter.mpr ⟨Finset.mem_univ _,hb⟩)
    have lt : top b < top a := lt_of_le_of_ne le (fun eq => hba (top_injective eq))
    rw [(H b).2 a lt,mul_zero]
  · simp

theorem scheduled (H : Triangular p n) : Independent p n (top (p:=p) (n:=n)) := by
  unfold Independent
  apply linearIndependent_iff_card_le_finrank_span.mpr
  rw [← finrank_span_eq_card (transformed_independent H)]
  apply Submodule.finrank_mono
  apply Submodule.span_le.mpr
  rintro _ ⟨a,rfl⟩
  simp only [Function.comp_apply,transformed,map_sum,map_smul]
  apply Submodule.sum_mem
  intro w _
  exact Submodule.smul_mem _ _ (Submodule.subset_span ⟨w,rfl⟩)

theorem of_topTerms (H : TopTerms p n) : Independent p n (top (p:=p) (n:=n)) :=
  scheduled (fun a => ⟨(H a).1,fun b lt => (H a).2 (top b) lt⟩)

end WittCarryAtlas.Project16
