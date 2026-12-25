import WittCarryAtlas.Independence.Unit
import WittCarryAtlas.Cycle16.Suffix

open Polynomial
namespace WittCarryAtlas.Independence
open Ternary

theorem sum_rows (n : ℕ) :
    ∑ w : Digits 3 n, row w = Witt.U ([] : List (ZMod 3)) := by
  induction n with
  | zero => simp [row]
  | succ n ih =>
    rw [← (Fin.snocEquiv (fun _ : Fin (n+1) => ZMod 3)).sum_comp row,
        Fintype.sum_prod_type, Finset.sum_comm, ← ih]
    apply Finset.sum_congr rfl
    intro a _
    have he (b : ZMod 3) :
        row ((Fin.snocEquiv (fun _ : Fin (n+1) => ZMod 3)) (b,a)) =
        Witt.U (List.ofFn a ++ [b]) := by
      rw [row, List.ofFn_succ']
      simp [Fin.snocEquiv, List.concat_eq_append]
    have h : (Finset.univ : Finset (ZMod 3)) = {0,1,-1} := by decide
    rw [h, Finset.sum_insert (by decide), Finset.sum_insert (by decide),
        Finset.sum_singleton, he, he, he, ← add_assoc, sum_three_children]
    rfl

def maximal (n : ℕ) : Digits 3 n := fun _ => -1

theorem maximal_loss (n : ℕ) : loss 3 n (maximal n) + 2 = 3^(n+1) := by
  induction n with
  | zero => simp [loss]
  | succ n ih =>
    have hn : maximal (n+1) ≠ 0 := by
      intro h
      exact (by decide : (-1 : ZMod 3) ≠ 0) (congrFun h 0)
    rw [loss, if_neg hn]
    change loss 3 n (maximal n) + (3-1) + (-1 : ZMod 3).val * (3^(n+1)-1) + 2 = _
    rw [show (-1 : ZMod 3).val = 2 by decide, pow_succ 3 (n+1)]
    omega

theorem maximal_transform (n : ℕ) :
    transformed (maximal n) = ((-1 : ZMod 3)^n) • Witt.U ([] : List (ZMod 3)) := by
  have hn : ¬ ∃ i, maximal n = unitDigit i := by
    rintro ⟨i,hi⟩
    have h := congrFun hi i
    simp [maximal, unitDigit] at h
    exact (by decide : (-1 : ZMod 3) ≠ 1) h
  have hw (w : Digits 3 n) : weight (maximal n) w = (-1)^n := by
    rw [weight, if_neg hn]
    simp [maximal, show (-1 : ZMod 3).val = 2 by decide]
  simp only [transformed, hw, ← Finset.smul_sum, sum_rows]

theorem maximal_top (n : ℕ) :
    (transformed (maximal n)).coeff (top (maximal n)) ≠ 0 ∧
      ∀ k : ℕ, top (maximal n) < k → (transformed (maximal n)).coeff k = 0 := by
  have ht : top (maximal n) = 2 := by
    unfold top
    have h := maximal_loss n
    omega
  rw [ht, maximal_transform]
  have hd := Witt.A_top ([] : List (ZMod 3))
  have hdeg : (Witt.U ([] : List (ZMod 3))).natDegree = 2 := hd.1
  constructor
  · rw [coeff_smul, smul_eq_mul, ← hdeg]
    exact mul_ne_zero (pow_ne_zero _ (neg_ne_zero.mpr one_ne_zero))
      (ne_of_eq_of_ne hd.2 (neg_ne_zero.mpr one_ne_zero))
  · intro k hk
    rw [coeff_smul, coeff_eq_zero_of_natDegree_lt (hdeg.trans_lt hk), smul_zero]

theorem ternary_one :
    LinearIndependent (ZMod 3) (row (p := 3) (n := 1)) := by
  apply universal_of_nonlinear
  intro a ha hu
  have h : a = maximal 1 := by
    have h0 : a 0 ≠ 0 := fun eq => ha (by funext i; rw [Subsingleton.elim i 0]; exact eq)
    have h1 : a 0 ≠ 1 := fun eq => hu 0 (by funext i; rw [Subsingleton.elim i 0]; simp [eq,unitDigit])
    have hc : ∀ b : ZMod 3, b ≠ 0 → b ≠ 1 → b = -1 := by decide
    funext i
    rw [Subsingleton.elim i 0]
    exact hc _ h0 h1
  rw [h]
  exact maximal_top 1

end WittCarryAtlas.Independence
