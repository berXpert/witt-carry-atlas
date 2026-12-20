import WittCarryAtlas.Witt.Nonvanishing
import WittCarryAtlas.Witt.IntegralWord

/-! # The top of every coordinate survives subtraction of Verschiebung -/

noncomputable section

open Polynomial WittVector

namespace WittCarryAtlas.Witt

variable {p : ℕ} [hp : Fact p.Prime]

/-- At any degree above p^(n+j)-p only the diagonal ghost summand contributes. -/
private theorem diagonal (y : WittVector p ℤ[X]) (n j k : ℕ)
    (hd : ∀ i < j, (y.coeff i).natDegree ≤ p ^ (n+i) - 1)
    (hk : p ^ (n+j) - p < k) :
    (ghostComponent j y).coeff k = (↑(p ^ j : ℕ) : ℤ) * (y.coeff j).coeff k := by
  rw [ghostComponent_apply, aeval_wittPolynomial, finsetSum_coeff,
    Finset.sum_eq_single_of_mem j (Finset.mem_range.mpr (Nat.lt_succ_self _))]
  · rw [Nat.sub_self, pow_zero, pow_one, ← Nat.cast_pow, coeff_natCast_mul]
  intro i hi hij
  rw [Finset.mem_range] at hi
  have h : i < j := by omega
  rw [← Nat.cast_pow, coeff_natCast_mul, coeff_eq_zero_of_natDegree_lt, mul_zero]
  rw [natDegree_pow, Nat.mul_comm]
  apply lt_of_le_of_lt _ hk
  refine (Nat.mul_le_mul_right _ (hd i h)).trans ?_
  rw [Nat.sub_mul, one_mul, ← pow_add, Nat.add_assoc, Nat.add_sub_of_le h.le]
  exact Nat.sub_le_sub_left (Nat.le_pow (by omega : 0 < j-i)) _

private theorem v_bound (y : WittVector p ℤ[X]) (n : ℕ)
    (hd : ∀ i, (y.coeff i).natDegree ≤ p ^ (n+i) - 1) (j : ℕ) :
    ((verschiebung y).coeff j).natDegree ≤ p ^ (n+j) - p := by
  cases j with
  | zero => simp
  | succ j =>
    rw [verschiebung_coeff_succ, ← Nat.add_assoc, pow_succ,
      show p ^ (n+j) * p - p = (p ^ (n+j)-1)*p by rw [Nat.sub_mul, one_mul]]
    exact (hd j).trans (Nat.le_mul_of_pos_right _ hp.out.pos)

/-- Stronger than preservation of the top coefficient. For every integral suffix
with these degree bounds the highest p-1 slots of the difference are unchanged. -/
theorem row_gap (y : WittVector p ℤ[X]) (n : ℕ)
    (hd : ∀ i, (y.coeff i).natDegree ≤ p ^ (n+i) - 1) (j : ℕ) :
    ((row y).coeff j - y.coeff j).natDegree ≤ p ^ (n+j) - p := by
  induction j using Nat.strong_induction_on with
  | h j ih =>
    have hr (i : ℕ) (hi : i < j) : ((row y).coeff i).natDegree ≤ p ^ (n+i) - 1 := by
      have h := natDegree_add_le ((row y).coeff i - y.coeff i) (y.coeff i)
      rw [sub_add_cancel] at h
      exact h.trans (max_le ((ih i hi).trans (Nat.sub_le_sub_left hp.out.pos _)) (hd i))
    have hv (i : ℕ) (_ : i < j) :
        ((verschiebung y).coeff i).natDegree ≤ p ^ (n+i) - 1 :=
      (v_bound y n hd i).trans (Nat.sub_le_sub_left hp.out.pos _)
    apply natDegree_le_iff_coeff_eq_zero.mpr
    intro k hk
    have he : (ghostComponent j (row y)).coeff k =
        (ghostComponent j y - ghostComponent j (verschiebung y)).coeff k := by
      rw [row, map_sub]
    rw [coeff_sub, diagonal _ n _ _ hr hk, diagonal y n _ _ (fun i _ => hd i) hk,
      diagonal _ n _ _ hv hk, coeff_eq_zero_of_natDegree_lt
        ((v_bound y n hd j).trans_lt hk), mul_zero, sub_zero] at he
    rw [coeff_sub, sub_eq_zero]
    exact mul_left_cancel₀ (by exact_mod_cast pow_ne_zero j hp.out.ne_zero) he

/-- No suffix digit contributes a constant correction after the padded cut. -/
theorem integralSuffix_top (w : List ℤ) (j : ℕ) :
    ((integralSuffix p w).coeff j).natDegree = p ^ (w.length+1+j) - 1 ∧
      ((integralSuffix p w).coeff j).leadingCoeff = -1 := by
  have h := integral_response_top (p := p) (fun i => (1 :: w)[i]?.getD 0)
    (by simp) (n := w.length+1+j) (by omega)
  change (response (integralInput p w) X (w.length+1+j)).natDegree = _ ∧
    (response (integralInput p w) X (w.length+1+j)).leadingCoeff = _ at h
  rw [response, integral_padding p w (by omega), sub_zero] at h
  exact h

theorem integralRow_top (w : List ℤ) (j : ℕ) :
    ((row (integralSuffix p w)).coeff j).natDegree = p ^ (w.length+1+j) - 1 ∧
      ((row (integralSuffix p w)).coeff j).leadingCoeff = -1 := by
  let y := integralSuffix p w
  have h := row_gap y (w.length+1) (fun i => (integralSuffix_top w i).1.le) j
  obtain ⟨hd,hc⟩ := integralSuffix_top (p := p) w j
  have ht : ((row y).coeff j - y.coeff j).natDegree < (y.coeff j).natDegree := by
    apply lt_of_le_of_lt h
    change _ < ((integralSuffix p w).coeff j).natDegree
    rw [hd]
    have hp' := hp.out.one_lt
    have := Nat.one_lt_pow (by omega : w.length+1+j ≠ 0) hp'
    omega
  have hd' := natDegree_add_eq_left_of_natDegree_lt ht
  have hc' := leadingCoeff_add_of_degree_lt (degree_lt_degree ht)
  rw [add_sub_cancel] at hd'
  rw [sub_add_cancel] at hc'
  exact ⟨hd'.trans hd, hc'.trans hc⟩

end WittCarryAtlas.Witt
