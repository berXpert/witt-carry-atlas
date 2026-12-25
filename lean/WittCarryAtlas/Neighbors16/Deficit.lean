import WittCarryAtlas.Neighbors16.Ratio
import WittCarryAtlas.Propagate16.Right

/-! Quantitative forms of both propagation principles. -/
noncomputable section
namespace WittCarryAtlas.Neighbors16
open Probes16 Propagate16 Module

variable {p j s : ℕ} [Fact p.Prime]

abbrev relations (p j s : ℕ) [Fact p.Prime] :=
  LinearMap.ker (Finsupp.linearCombination (ZMod p) (gen (p:=p) (j:=j) (s:=s)))

theorem relation_bound :
    finrank (ZMod p) (relations p (j+1) s) ≤ finrank (ZMod p) (relations p j (s+1)) := by
  let e := embed (p:=p) (j:=j) (s:=s)
  let L := Finsupp.lmapDomain (ZMod p) (ZMod p) e
  have sub : ∀ x ∈ relations p (j+1) s, L x ∈ relations p j (s+1) := by
    intro x hx
    rw [relations, LinearMap.mem_ker] at hx ⊢
    change Finsupp.linearCombination (ZMod p) gen (Finsupp.mapDomain embed x) = 0
    rw [Finsupp.linearCombination_mapDomain,← embed_gen,Finsupp.linearCombination_linear_comp,
      LinearMap.comp_apply,hx,map_zero]
  apply LinearMap.finrank_le_finrank_of_injective (f:=L.restrict sub)
  intro x y h
  apply Subtype.ext
  exact Finsupp.mapDomain_injective (M:=ZMod p) (f:=e) inj (congrArg Subtype.val h)

theorem count (hs : 0 < s) :
    cutRank p j s + finrank (ZMod p) (relations p j s) = bound p j s := by
  have h := LinearMap.finrank_range_add_finrank_ker
    (Finsupp.linearCombination (ZMod p) (gen (p:=p) (j:=j) (s:=s)))
  rw [Finsupp.range_linearCombination,← gen_span hs,finrank_finsupp,finrank_self,mul_one] at h
  have e : Fintype.card (Keys p j s) = bound p j s := by
    simp only [bound,Keys,Fintype.card_sum,Fintype.card_unit,Fintype.card_fin,Fintype.card_sigma,
      Words,Fintype.card_fun,ZMod.card,Fin.sum_univ_eq_sum_range (fun i => p^i)]
    omega
  exact h.trans e

theorem generator_deficit (hs : 0 < s) :
    bound p (j+1) s - cutRank p (j+1) s ≤ bound p j (s+1) - cutRank p j (s+1) := by
  rw [← count hs,← count (Nat.succ_pos s),Nat.add_sub_cancel_left,Nat.add_sub_cancel_left]
  exact relation_bound

theorem row_deficit (p j s : ℕ) [Fact p.Prime] :
    p * (p^j - cutRank p j (s+1)) ≤ p^(j+1) - cutRank p (j+1) s := by
  rw [Nat.mul_sub,pow_succ']
  exact Nat.sub_le_sub_left (grow p j s) _

end WittCarryAtlas.Neighbors16
