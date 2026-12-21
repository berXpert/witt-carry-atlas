import WittCarryAtlas.Witt.ZeroBranch
import WittCarryAtlas.Witt.Population
import Mathlib.Algebra.CharP.Two

/-! # Binary siblings and the exact criterion for a simultaneous drop -/
noncomputable section

open Polynomial WittVector
namespace WittCarryAtlas.Binary

open Witt


private theorem integral_carry {R : Type*} [CommRing R] [IsDomain R] [CharZero R] (a b : R) :
    response (teichmuller 2 a) b 1 = -(a * b) := by
  have h := map_add (ghostComponent 1) (teichmuller 2 a) (teichmuller 2 b)
  rw [ghostComponent_teichmuller, ghostComponent_teichmuller, ghostComponent_apply,
    wittPolynomial_one, map_add, map_mul, MvPolynomial.aeval_C, MvPolynomial.aeval_X,
    map_pow, MvPolynomial.aeval_X, add_coeff_zero, teichmuller_coeff_zero,
    teichmuller_coeff_zero] at h
  norm_num at h
  rw [response, teichmuller_coeff_pos _ _ _ (by decide), sub_zero]
  apply mul_left_cancel₀ (show (2 : R) ≠ 0 by norm_num)
  rw [eq_sub_of_add_eq h]
  ring

theorem first_carry {R : Type*} [CommRing R] (a b : R) :
    response (teichmuller 2 a) b 1 = -(a * b) := by
  have h := congrArg (MvPolynomial.counit R)
    (integral_carry (MvPolynomial.X a : MvPolynomial R ℤ) (MvPolynomial.X b))
  rw [map_response, map_teichmuller] at h
  simpa using h

theorem bit (a : ZMod 2) : a = 0 ∨ a = 1 := by
  simpa using CharTwo.natCast_cases (R := ZMod 2) a.val

variable (w : List (ZMod 2))

theorem active_top :
    (A w).natDegree = 2^(w.length+1)-1 ∧ (A w).leadingCoeff = 1 := by
  simpa only [CharTwo.neg_eq] using A_top w

theorem child_one : A (w++[1]) = B w := by
  rw [A,U_append_digit,first_carry,map_one,mul_one,← sub_eq_add_neg]
  rfl

theorem siblings : A (w++[0]) + A (w++[1]) = A w := by
  rw [child_one,B,CharTwo.sub_eq_add,← add_assoc,CharTwo.add_self_eq_zero,zero_add]

theorem sibling_coeff (i : ℕ) :
    (A (w++[0])).coeff i = (A (w++[1])).coeff i ↔ (A w).coeff i = 0 := by
  have h := congrArg (fun f : (ZMod 2)[X] => f.coeff i) (siblings w)
  simp only [coeff_add] at h
  rw [← h,← CharTwo.sub_eq_add,sub_eq_zero]

theorem branch_orders :
    (d (w++[0]) = e w ∧ d (w++[1]) = e w ∧ e w < d w) ∨
    (d (w++[0]) = d w ∧ d w < d (w++[1])) ∨
    (d (w++[1]) = d w ∧ d w < d (w++[0])) := by
  have ho : d (w++[1]) = e w := by rw [d,child_one,e]
  rw [ho]
  rcases lt_trichotomy (e w) (d w) with h|h|h
  · exact .inl ⟨(d_append_zero_of_ne h.ne').trans (min_eq_right h.le),rfl,h⟩
  · right; right
    refine ⟨h,?_⟩
    have hd := d_eq_natTrailingDegree w
    have he := h.trans hd
    rw [hd,d_append_zero_gt_iff hd he,CharTwo.neg_eq]
    exact ((bit _).resolve_left ((d_eq_iff _ _).mp hd).coeff_ne_zero).trans
      ((bit _).resolve_left ((e_eq_iff _ _).mp he).coeff_ne_zero).symm
  · exact .inr (.inl ⟨(d_append_zero_of_ne h.ne).trans (min_eq_left h.le),h⟩)

theorem full_active (b : ZMod 2) : readWord (1,w,b) = A w := by
  apply response_congr
  rintro (_|i) hi
  · exact map_one C
  · change C ((w ++ [b])[i]?.getD 0) = C (w[i]?.getD 0)
    rw [List.getElem?_append_left (Nat.lt_of_succ_lt_succ hi)]

theorem full_silent_iff (v : DigitWord 2) : readWord v = 0 ↔ v.1 = 0 := by
  refine ⟨?_,readWord_silent⟩
  rcases v with ⟨a,u,b⟩
  rcases bit a with rfl|rfl
  · exact fun _ => rfl
  · rw [full_active]; exact fun h => (A_ne_zero u h).elim

end WittCarryAtlas.Binary
