import WittCarryAtlas.Transport.Step

/-! The same polynomial controls the short and long branch expansions. -/
noncomputable section
open Polynomial
namespace WittCarryAtlas.Shared16
open Transport

def M (t x : P) : P := x^3 + t^10*x - t^15

variable {t x f g : P} {d j : ℕ}

theorem M_eq (t x : P) : M t x = (x+t^5)^3 + t^10*(x+t^5) := by
  rw [M,add_pow_char]
  have h3 : (3 : P) = 0 := by exact_mod_cast (CharP.cast_eq_zero P 3)
  linear_combination (-t^15)*h3

theorem M_cube (t x : P) : M t x ^ 3 = x^9 + t^30*x^3 - t^45 := by
  rw [M,sub_pow_char,add_pow_char]
  ring

theorem M_scaled (t x : P) : t^24 * M t x = t^24*x^3 + t^34*x - t^39 := by
  unfold M
  ring

theorem order_pow (ht : HasOrder t d) (k : ℕ) : HasOrder (t^k) (k*d) := by
  induction k with
  | zero => simp [HasOrder]
  | succ k ih =>
    rw [pow_succ, Nat.succ_mul]
    exact ih.mul ht

/-- Equal leading orders do not cancel in the sum of these squares. -/
theorem sum_sq (ht : HasOrder t d) (hx : HasOrder x (d+j)) :
    HasOrder (t^2+x^2) (2*d) := by
  by_cases hj : j = 0
  · subst j
    rw [Nat.add_zero] at hx
    refine hasOrder_iff.mpr ⟨le_order_iff.mp (order_add_ge ht.sq.ge hx.sq.ge),?_⟩
    have unit (a : ZMod 3) (ha : a ≠ 0) : a^2 = 1 := ZMod.pow_card_sub_one_eq_one ha
    rw [coeff_add, ht.coeff_sq, hx.coeff_sq, unit _ ht.coeff_ne_zero, unit _ hx.coeff_ne_zero]
    decide
  · have h : Van (2*(d+j)) (x^2) := hx.sq.ge
    exact exact_add ht.sq (h.lower (by omega))

theorem M_order (ht : HasOrder t d) (hj : HasOrder (x+t^5) (5*d+j)) :
    HasOrder (M t x) (15*d+j) := by
  rw [M_eq, show (x+t^5)^3 + t^10*(x+t^5) =
    (x+t^5)*((t^5)^2+(x+t^5)^2) by ring,
    show 15*d+j = (5*d+j)+2*(5*d) by omega]
  exact hj.mul (sum_sq (order_pow ht 5) hj)

theorem short_order (ht : HasOrder t d) (hj : HasOrder (x+t^5) (5*d+j))
    (hs : j < d) (hf : Van (40*d) (f-(t^24*x^3 + t^34*x - t^39))) :
    HasOrder f (39*d+j) := by
  rw [← M_scaled] at hf
  have h := exact_add ((order_pow ht 24).mul (M_order ht hj)) (hf.lower (by omega))
  rwa [add_sub_cancel, show 24*d+(15*d+j)=39*d+j by omega] at h

theorem long_order (ht : HasOrder t d) (hj : HasOrder (x+t^5) (5*d+j))
    (hs : 3*j < 2*d) (hg : Van (47*d) (g-(x^9 + t^30*x^3 - t^45))) :
    HasOrder g (45*d+3*j) := by
  rw [← M_cube] at hg
  have h := exact_add (order_pow (M_order ht hj) 3) (hg.lower (by omega))
  rwa [add_sub_cancel, show 3*(15*d+j)=45*d+3*j by omega] at h

end WittCarryAtlas.Shared16
