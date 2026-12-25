import WittCarryAtlas.Independence.Base
import WittCarryAtlas.Geometry.Reconstruction

/-! Unit exponent vectors from the Chapter 15 first-difference theorem. -/
noncomputable section

open Polynomial
namespace WittCarryAtlas.Independence

open Geometry.Reconstruction

variable {p n : ℕ} [hp : Fact p.Prime]

theorem unit_transform (i : Fin n) :
    transformed (unitDigit (p := p) i) = row (unitDigit i) - row (0 : Digits p n) := by
  have h : ∃ j : Fin n, unitDigit (p := p) i = unitDigit j := ⟨i, rfl⟩
  simp only [transformed, weight, if_pos h, sub_smul, Finset.sum_sub_distrib]
  simp [ite_smul]

theorem unit_loss (i : Fin n) :
    loss p n (unitDigit i) = p^(i.val+1) + (p-1)*(n-i.val) := by
  induction n with
  | zero => exact Fin.elim0 i
  | succ n ih =>
    rw [loss, if_neg (unitDigit_ne i)]
    refine Fin.lastCases ?_ (fun j => ?_) i
    · have hz : (fun k : Fin n => unitDigit (p := p) (Fin.last n) k.castSucc) = 0 := by
        funext k
        simp [unitDigit]
      rw [hz]
      have hl : loss p n 0 = 1 := by cases n <;> simp [loss]
      have hpow := Nat.one_lt_pow (show n+1 ≠ 0 by omega) hp.out.one_lt
      simp only [hl, unitDigit, if_true, ZMod.val_one, one_mul, Fin.val_last,
        Nat.add_sub_cancel_left, mul_one]
      omega
    · have hi : (fun k : Fin n => unitDigit (p := p) j.castSucc k.castSucc) =
          unitDigit j := by
        funext k
        simp [unitDigit]
      rw [hi, ih]
      have hz : unitDigit (p := p) j.castSucc (Fin.last n) = 0 := by simp [unitDigit, Fin.ext_iff, j.isLt.ne']
      rw [hz, ZMod.val_zero, zero_mul, add_zero, Fin.val_castSucc,
        show n + 1 - j.val = (n - j.val) + 1 by omega, Nat.mul_add, Nat.mul_one,
        Nat.add_assoc]

theorem unit_top (i : Fin n) :
    (transformed (unitDigit (p := p) i)).coeff (top (unitDigit (p := p) i)) ≠ 0 ∧
    ∀ k : ℕ, top (unitDigit (p := p) i) < k →
      (transformed (unitDigit (p := p) i)).coeff k = 0 := by
  let a := List.ofFn (unitDigit (p := p) i)
  let b := List.ofFn (0 : Digits p n)
  have hl : a.length = b.length := by simp [a, b]
  have hi : i.val < a.length := by simp [a]
  have hpre (j : ℕ) (hj : j < i.val) : a[j]? = b[j]? := by
    rw [List.getElem?_eq_getElem (show j < a.length by omega),
      List.getElem?_eq_getElem (show j < b.length by omega)]
    simp [a, b, unitDigit, Fin.ext_iff, hj.ne]
  have hne : a[i.val] ≠ b[i.val]'(by omega) := by
    simp [a, b, unitDigit]
  obtain ⟨hd, _, hn⟩ := first_difference hl hi hpre hne
  rw [unit_transform]
  have he : top (unitDigit (p := p) i) =
      (row (unitDigit (p := p) i) - row (0 : Digits p n)).natDegree := by
    rw [top, unit_loss, ← Nat.sub_sub]
    change _ = (Witt.A a - Witt.A b).natDegree
    rw [hd, D, show a.length = n by simp [a], Nat.add_sub_add_right]
  rw [he]
  exact ⟨leadingCoeff_ne_zero.mpr hn, fun _ h => coeff_eq_zero_of_natDegree_lt h⟩

/-- Only nonlinear digit monomials still need their ghost calculation. -/
theorem universal_of_nonlinear
    (H : ∀ a : Digits p n, a ≠ 0 → (∀ i, a ≠ unitDigit i) →
      (transformed a).coeff (top a) ≠ 0 ∧
      ∀ k : ℕ, top a < k → (transformed a).coeff k = 0) :
    LinearIndependent (ZMod p) (row (p := p) (n := n)) := by
  apply universal_of_topTerms
  intro a
  by_cases hz : a = 0
  · rw [hz]; exact zero_top
  by_cases hu : ∃ i, a = unitDigit i
  · obtain ⟨i, rfl⟩ := hu
    exact unit_top i
  exact H a hz (fun i h => hu ⟨i,h⟩)

end WittCarryAtlas.Independence
