import WittCarryAtlas.Propagate16.Keys
import Mathlib.LinearAlgebra.Dimension.OrzechProperty

/-! Column sharpness is independence of the indexed generators. -/
noncomputable section
namespace WittCarryAtlas.Propagate16
open Probes16 Module
variable {p j s : ℕ} [Fact p.Prime]

theorem gen_span (hs : 0 < s) : space p j s =
    Submodule.span (ZMod p) (Set.range (gen (p:=p) (j:=j) (s:=s))) := by
  refine le_antisymm span_bound (Submodule.span_le.mpr ?_)
  have mem (y : Words p s) (k : ℕ) (hk : k < j+s) :
      col y k ∈ space p j s := Submodule.subset_span ⟨(y,⟨k,hk⟩),rfl⟩
  rintro _ ⟨a|(_|⟨a,u⟩),rfl⟩
  · exact mem 0 a.val (by omega)
  · let c := (-1 : ZMod p)^(j+s-j)
    have hc : c ≠ 0 := pow_ne_zero _ (neg_ne_zero.mpr one_ne_zero)
    have he : (fun _ : Words p j => (1 : ZMod p)) =
        c⁻¹ • (col (1 : Words p s) j - col (0 : Words p s) j) := by
      funext x
      simp only [Pi.smul_apply,Pi.sub_apply,smul_eq_mul]
      rw [difference x 1 0 j (by omega) (by intros; omega)]
      simp only [Probes16.join,lt_self_iff_false,dif_neg,not_false_eq_true,Pi.one_apply,Pi.zero_apply,sub_zero,mul_one]
      exact (inv_mul_cancel₀ hc).symm
    change (fun _ : Words p j => (1 : ZMod p)) ∈ space p j s
    rw [he]
    exact Submodule.smul_mem _ _ (Submodule.sub_mem _ (mem 1 j (by omega)) (mem 0 j (by omega)))
  · exact mem (pad u) (j+a.val) (by omega)

def bound (p j s : ℕ) := j+1+∑ i ∈ Finset.range s, p^i

theorem sharp (hs : 0 < s) : cutRank p j s = bound p j s ↔
    LinearIndependent (ZMod p) (gen (p:=p) (j:=j) (s:=s)) := by
  change finrank (ZMod p) (space p j s) = _ ↔ _
  rw [gen_span hs,linearIndependent_iff_card_eq_finrank_span,eq_comm]
  have e : Fintype.card (Keys p j s) = bound p j s := by
    simp only [bound,Keys,Fintype.card_sum,Fintype.card_unit,Fintype.card_fin,Fintype.card_sigma,
      Words,Fintype.card_fun,ZMod.card,Fin.sum_univ_eq_sum_range (fun i => p^i)]
    omega
  rw [e]
  rfl

theorem right (hs : 0 < s) (h : cutRank p j (s+1) = bound p j (s+1)) :
    cutRank p (j+1) s = bound p (j+1) s :=
  (sharp hs).mpr (propagate ((sharp (by omega)).mp h))

end WittCarryAtlas.Propagate16
