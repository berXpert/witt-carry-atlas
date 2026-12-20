import WittCarryAtlas.Witt.RowDegree

/-! # Every normalized difference coordinate and two-step discrepancy survives -/

noncomputable section

open Polynomial WittVector

namespace WittCarryAtlas.Witt

variable {p : ℕ} [hp : Fact p.Prime]

/-- The high-degree result for this difference gives no specific low-degree law. -/
def discrepancy (w : List (ZMod p)) (j : ℕ) :=
  (wordRow w).coeff (j+2) - (wordRow w).coeff j ^ p

private theorem lifts (w : List (ZMod p)) :
    ∃ v : List ℤ, List.map (Int.castRingHom (ZMod p)) v = w := by
  induction w with
  | nil => exact ⟨[], rfl⟩
  | cons a w ih =>
    obtain ⟨v,rfl⟩ := ih
    exact ⟨(a.val : ℤ) :: v, by simp only [List.map_cons, Int.coe_castRingHom,
      Int.cast_natCast, ZMod.natCast_zmod_val]⟩

variable (w : List (ZMod p)) (j : ℕ)

theorem wordRow_gap :
    ((wordRow w).coeff j - (input w + teichmuller p X).coeff (w.length+1+j)).natDegree ≤
      p ^ (w.length+1+j) - p := by
  obtain ⟨v,rfl⟩ := lifts w
  have h := row_gap (integralSuffix p v) (v.length+1) (fun i => (integralSuffix_top v i).1.le) j
  rw [List.length_map, ← reduce_wordRow, ← shift_coeff, ← reduce_integralSuffix,
    WittVector.map_coeff, WittVector.map_coeff, ← map_sub, coe_mapRingHom]
  exact natDegree_map_le.trans h

theorem wordRow_top :
    ((wordRow w).coeff j).natDegree = p ^ (w.length+1+j) - 1 ∧
      ((wordRow w).coeff j).leadingCoeff = -1 := by
  obtain ⟨v,rfl⟩ := lifts w
  obtain ⟨hd,hc⟩ := integralRow_top (p := p) v j
  rw [leadingCoeff, hd] at hc
  rw [List.length_map, ← reduce_wordRow, WittVector.map_coeff, coe_mapRingHom]
  have he : (((row (integralSuffix p v)).coeff j).map (Int.castRingHom (ZMod p))).coeff
      (p ^ (v.length+1+j) - 1) = -1 := by
    rw [coeff_map, hc, map_neg, map_one]
  have h := natDegree_eq_of_le_of_coeff_ne_zero (natDegree_map_le.trans_eq hd)
    (he.trans_ne (neg_ne_zero.mpr one_ne_zero))
  exact ⟨h, by rw [leadingCoeff, h, he]⟩

theorem wordRow_coeff_zero : ((wordRow w).coeff j).coeff 0 = 0 := by
  let y := (input w + teichmuller p X).shift (w.length+1)
  have hz : WittVector.map Polynomial.constantCoeff y = 0 := by
    apply WittVector.ext
    intro i
    rw [WittVector.map_coeff, zero_coeff]
    have h := response_coeff_zero (input w) (w.length+1+i)
    rw [response, show (input w).coeff (w.length+1+i) = 0 by
        rw [show w.length+1+i = w.length+i+1 by omega, input_padding w (by omega)], sub_zero] at h
    exact h
  change Polynomial.constantCoeff ((row y).coeff j) = 0
  rw [← WittVector.map_coeff, row, map_sub, map_verschiebung, hz, map_zero,
    sub_zero, zero_coeff]

theorem discrepancy_top :
    (discrepancy w j).natDegree = p ^ (w.length+1+(j+2)) - 1 ∧
      (discrepancy w j).leadingCoeff = -1 := by
  have h : ((wordRow w).coeff j ^ p).natDegree < ((wordRow w).coeff (j+2)).natDegree := by
    rw [natDegree_pow, (wordRow_top w j).1, (wordRow_top w (j+2)).1,
      Nat.mul_sub, mul_one, ← pow_succ']
    have hs : p ^ (w.length+1+j+1) < p ^ (w.length+1+(j+2)) :=
      Nat.pow_lt_pow_right hp.out.one_lt (by omega)
    have hpos : 1 < p ^ (w.length+1+(j+2)) := Nat.one_lt_pow (by omega) hp.out.one_lt
    have := hp.out.one_lt
    omega
  exact ⟨(natDegree_sub_eq_left_of_natDegree_lt h).trans (wordRow_top w _).1,
    (leadingCoeff_sub_of_degree_lt (degree_lt_degree h)).trans (wordRow_top w _).2⟩

theorem discrepancy_coeff_zero : (discrepancy w j).coeff 0 = 0 := by
  have h (i : ℕ) : Polynomial.constantCoeff ((wordRow w).coeff i) = 0 := wordRow_coeff_zero w i
  change Polynomial.constantCoeff (discrepancy w j) = 0
  rw [discrepancy, map_sub, map_pow, h, h, zero_pow hp.out.ne_zero, sub_zero]

private theorem bounds {f : (ZMod p)[X]} {N : ℕ}
    (ht : f.natDegree = N ∧ f.leadingCoeff = -1) (hz : f.coeff 0 = 0) :
    f ≠ 0 ∧ 1 ≤ f.trailingDegree ∧ f.trailingDegree ≤ ↑N := by
  have h := ht.2.trans_ne (neg_ne_zero.mpr one_ne_zero)
  rw [← ht.1]
  refine ⟨leadingCoeff_ne_zero.mp h, (le_order_iff (m := 1)).mpr ?_,
    trailingDegree_le_of_ne_zero h⟩
  intro i hi
  rwa [show i = 0 by omega]

theorem wordRow_bounds :
    (wordRow w).coeff j ≠ 0 ∧ 1 ≤ ((wordRow w).coeff j).trailingDegree ∧
      ((wordRow w).coeff j).trailingDegree ≤ ↑(p ^ (w.length+1+j) - 1 : ℕ) :=
  bounds (wordRow_top w j) (wordRow_coeff_zero w j)

theorem discrepancy_bounds :
    discrepancy w j ≠ 0 ∧ 1 ≤ (discrepancy w j).trailingDegree ∧
      (discrepancy w j).trailingDegree ≤ ↑(p ^ (w.length+1+(j+2)) - 1 : ℕ) :=
  bounds (discrepancy_top w j) (discrepancy_coeff_zero w j)

end WittCarryAtlas.Witt
