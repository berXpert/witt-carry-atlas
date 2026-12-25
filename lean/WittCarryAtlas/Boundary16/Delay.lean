import WittCarryAtlas.Boundary16.Head

/-! Quantitative transfer from a boundary head to its delayed order. -/
noncomputable section
open Polynomial
namespace WittCarryAtlas.Boundary16
open Transport

structure Fork (x y e f : P) (r m : ℕ) : Prop extends Orders x y e r m where
  approximation : ∃ z : P, Van (9*r) (z-e) ∧ Van ((375*r+15)/16) (f-retained x y z)

variable {x y e f : P} {r m j : ℕ}

theorem Fork.error (h : Fork x y e f r m) (hj : 16*j < 15*r) :
    Van (m+(15*r+j)+1) (f-e*head x y e) := by
  obtain ⟨z,hz,hf⟩ := h.approximation
  have hb := h.boundary
  exact h.toOrders.discard hz (hf.lower (by omega)) (by omega)

theorem Fork.exact_delay (h : Fork x y e f r m) (hj : 16*j < 15*r)
    (hh : HasOrder (head x y e) (15*r+j)) :
    HasOrder f (m+(15*r+j)) ∧
      f.coeff (m+(15*r+j)) = e.coeff m * (head x y e).coeff (15*r+j) := by
  have he := h.error hj
  have hq := exact_add (h.he.mul hh) he
  rw [add_sub_cancel] at hq
  refine ⟨hq, ?_⟩
  have hc := le_order_iff.mp he (m+(15*r+j)) (by omega)
  rwa [coeff_sub,h.he.coeff_mul hh,sub_eq_zero] at hc

theorem Fork.cancel_iff (h : Fork x y e f r m) :
    Van (3*m+1) f ↔ y.coeff (3*r) = -1 := by
  have hb := h.boundary
  have hr := h.pos
  have he := h.error (j := 0) (by omega)
  rw [show m+(15*r+0)+1 = 3*m+1 by omega] at he
  have ve : Van m e := h.he.ge
  rw [← h.toOrders.cancel_iff]
  constructor
  · intro hf
    have hp := hf.sub he
    rw [sub_sub_cancel] at hp
    have hz := le_order_iff.mp hp (m+15*r) (by omega)
    rw [coeff_mul_of_order_ge ve h.toOrders.lower] at hz
    have hh := (mul_eq_zero.mp hz).resolve_left h.he.coeff_ne_zero
    apply le_order_iff.mpr
    intro i hi
    rcases (Nat.lt_succ_iff.mp hi).eq_or_lt with hi|hi
    · exact hi.symm ▸ hh
    · exact le_order_iff.mp h.toOrders.lower i hi
  · intro hh
    have hp := he.add ((ve.mul hh).lower (by omega))
    rwa [sub_add_cancel] at hp

theorem Fork.plus (h : Fork x y e f r m) (hy : y.coeff (3*r) = 1) :
    HasOrder f (3*m) := by
  have hb := h.boundary
  have hr := h.pos
  rw [show 3*m = m+(15*r+0) by omega]
  exact (h.exact_delay (j := 0) (by omega) (h.toOrders.plus hy)).1

/-- A boundary pass forces cancellation at the next valid fork if the
renormalized Y agrees with −Y³ through degree 9r. -/
theorem Fork.no_two_passes {x' y' e' f' : P}
    (h : Fork x y e f r m) (h' : Fork x' y' e' f' (3*r) (3*m))
    (hy : y.coeff (3*r) = 1) (hv : Van (9*r+1) (y'+y^3)) :
    HasOrder f (3*m) ∧ Van (3*(3*m)+1) f' := by
  refine ⟨h.plus hy, h'.cancel_iff.mpr ?_⟩
  have hc := le_order_iff.mp hv (9*r) (by omega)
  have he := h.hy.sq.coeff_mul h.hy
  rw [show 2*(3*r)+3*r = 9*r by omega, ← pow_succ, h.hy.coeff_sq, hy, one_pow, one_mul] at he
  rw [coeff_add, he, add_eq_zero_iff_eq_neg] at hc
  rwa [show 3*(3*r) = 9*r by omega]

end WittCarryAtlas.Boundary16
