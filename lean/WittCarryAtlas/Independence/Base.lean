import WittCarryAtlas.Independence.Reduction
import WittCarryAtlas.Witt.Nonvanishing

/-! The constant digit monomial and the empty-word case. -/
noncomputable section

open Polynomial
namespace WittCarryAtlas.Independence

variable {p n : ℕ} [hp : Fact p.Prime]

theorem zero_transform :
    transformed (0 : Digits p n) = row (0 : Digits p n) := by
  classical
  have hz : ¬ ∃ i : Fin n, (0 : Digits p n) = unitDigit i := by
    rintro ⟨i, hi⟩
    exact unitDigit_ne i hi.symm
  unfold transformed
  rw [Finset.sum_eq_single 0]
  · simp [weight, hz]
  · intro w _ hw
    obtain ⟨i, hi⟩ := Function.ne_iff.mp hw
    have h : weight (0 : Digits p n) w = 0 := by
      rw [weight, if_neg hz]
      apply Finset.prod_eq_zero (Finset.mem_univ i)
      simp [show w i ≠ 0 from hi]
    rw [h, zero_smul]
  · simp

theorem zero_top :
    (transformed (0 : Digits p n)).coeff (top (0 : Digits p n)) ≠ 0 ∧
    ∀ k : ℕ, top (0 : Digits p n) < k →
      (transformed (0 : Digits p n)).coeff k = 0 := by
  rw [zero_transform]
  have hl : loss p n 0 = 1 := by cases n <;> simp [loss]
  obtain ⟨hd, hc⟩ := Witt.A_top (List.ofFn (0 : Digits p n))
  rw [List.length_ofFn] at hd
  have he : top (0 : Digits p n) = (row (0 : Digits p n)).natDegree := by
    rw [top, hl]
    exact hd.symm
  rw [he]
  constructor
  · change (row (0 : Digits p n)).leadingCoeff ≠ 0
    exact ne_of_eq_of_ne hc (neg_ne_zero.mpr one_ne_zero)
  · exact fun _ h => coeff_eq_zero_of_natDegree_lt h

theorem independent_empty :
    LinearIndependent (ZMod p) (row (p := p) (n := 0)) := by
  apply universal_of_topTerms
  intro a
  have h : a = 0 := by funext i; exact Fin.elim0 i
  rw [h]
  exact zero_top

end WittCarryAtlas.Independence
