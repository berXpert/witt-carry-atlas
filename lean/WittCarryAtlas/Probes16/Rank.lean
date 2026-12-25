import WittCarryAtlas.Probes16.Cut

/-! Counting generators of the column space and certifying the output rank. -/
noncomputable section
namespace WittCarryAtlas.Probes16
open Witt Geometry.Reconstruction Module

def cutRank (p j s : ℕ) [Fact p.Prime] :=
  finrank (ZMod p) (Submodule.span (ZMod p) (Set.range (columns p j s)))

theorem upper (p j s : ℕ) [Fact p.Prime] :
    cutRank p j s ≤ min (p^j) (j + 1 + ∑ i ∈ Finset.range s, p^i) := by
  unfold cutRank
  apply le_min
  · refine (Submodule.finrank_le _).trans ?_
    simp [Words,ZMod.card]
  · refine (Submodule.finrank_mono span_bound).trans
      ((finrank_range_le_card (R:=ZMod p) gen).trans ?_)
    simp only [Keys,Fintype.card_sum,Fintype.card_unit,Fintype.card_fin,Fintype.card_sigma,
      Words,Fintype.card_fun,ZMod.card,Fin.sum_univ_eq_sum_range (fun i => p^i)]
    omega

theorem ternary (j s : ℕ) :
    cutRank 3 j s ≤ min (3^j) (j+1+(3^s-1)/2) := by
  have h : 2*(∑ i ∈ Finset.range s, 3^i) + 1 = 3^s := by
    induction s with
    | zero => simp
    | succ s ih => rw [Finset.sum_range_succ,pow_succ]; omega
  rw [show (3^s-1)/2 = ∑ i ∈ Finset.range s, 3^i by omega]
  exact upper 3 j s

theorem output (p j : ℕ) [Fact p.Prime] : cutRank p j 0 = j := by
  let v : Fin j → Words p j → ZMod p := fun k x =>
    (A (List.ofFn x)).coeff (D p (j+1) (k.val+1))
  have hi : LinearIndependent (ZMod p) v := by
    apply Fintype.linearIndependent_iff.mpr
    intro g hg i
    obtain ⟨x,hx⟩ := (selected_bijective (p:=p) j).2 (fun k => if k = i then 1 else 0)
    have h := congrFun hg x
    simp only [Finset.sum_apply,Pi.smul_apply,smul_eq_mul,Pi.zero_apply] at h
    have hv (k : Fin j) : v k x = if k = i then 1 else 0 := congrFun hx k
    simpa [hv] using h
  have he : Set.range (columns p j 0) = Set.range v := by
    have e (x : Words p j) (y : Words p 0) : join x y = x := by
      funext i
      simp [join]
    ext f
    constructor
    · rintro ⟨⟨y,k⟩,rfl⟩
      exact ⟨k,by funext x; simp [columns,col,e,v]⟩
    · rintro ⟨k,rfl⟩
      exact ⟨(0,k),by funext x; simp [columns,col,e,v]⟩
  unfold cutRank
  rw [he]
  exact (finrank_span_eq_card hi).trans (Fintype.card_fin j)

end WittCarryAtlas.Probes16
