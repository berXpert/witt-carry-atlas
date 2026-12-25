import WittCarryAtlas.Transport.Step
import WittCarryAtlas.Binary16.Local

/-! The boundary head and its first cancellation in the ternary field. -/
noncomputable section
open Polynomial
namespace WittCarryAtlas.Boundary16
open Transport Binary16

def head (x y e : P) := e^2 + x^6*y

variable {x y e f z : P} {r m k j : ℕ}

structure Orders (x y e : P) (r m : ℕ) : Prop where
  pos : 0 < r
  boundary : 2*m = 15*r
  hx : HasOrder x (2*r)
  hy : HasOrder y (3*r)
  he : HasOrder e m

theorem Orders.six (h : Orders x y e r m) : HasOrder (x^6) (12*r) := by
  rw [show x^6 = (x^3)^2 by ring, show 12*r = 2*(3*(2*r)) by omega]
  exact (cube_order h.hx).sq

theorem Orders.product (h : Orders x y e r m) : HasOrder (x^6*y) (15*r) := by
  rw [show 15*r = 12*r+3*r by omega]
  exact h.six.mul h.hy

theorem Orders.lower (h : Orders x y e r m) : Van (15*r) (head x y e) := by
  have he := h.he.sq
  rw [h.boundary] at he
  exact order_add_ge he.ge h.product.ge

theorem Orders.coeff (h : Orders x y e r m) :
    (head x y e).coeff (15*r) = 1 + y.coeff (3*r) := by
  have unit (a : ZMod 3) (ha : a ≠ 0) : a^2 = 1 := ZMod.pow_card_sub_one_eq_one ha
  have he := h.he.coeff_sq
  rw [h.boundary, unit _ h.he.coeff_ne_zero] at he
  have hx := (cube_order h.hx).coeff_sq
  rw [unit _ (cube_order h.hx).coeff_ne_zero, show 2*(3*(2*r)) = 12*r by omega,
    show (x^3)^2 = x^6 by ring] at hx
  have hp := h.six.coeff_mul h.hy
  rw [hx, one_mul, show 12*r + 3*r = 15*r by omega] at hp
  rw [head, coeff_add, he, hp]

theorem Orders.cancel_iff (h : Orders x y e r m) :
    Van (15*r+1) (head x y e) ↔ y.coeff (3*r) = -1 := by
  have hz : ∀ a : ZMod 3, 1 + a = 0 ↔ a = -1 := by decide
  constructor
  · intro ht
    exact (hz _).mp (h.coeff.symm.trans (le_order_iff.mp ht (15*r) (by omega)))
  · intro ht
    apply le_order_iff.mpr
    intro i hi
    by_cases he : i = 15*r
    · rw [he, h.coeff]; exact (hz _).mpr ht
    exact le_order_iff.mp h.lower i (by omega)

theorem Orders.plus (h : Orders x y e r m) (hy : y.coeff (3*r) = 1) :
    HasOrder (head x y e) (15*r) := by
  refine hasOrder_iff.mpr ⟨le_order_iff.mp h.lower, ?_⟩
  rw [h.coeff, hy]
  decide

/-- The three terms retained by the high-order fork expansion. -/
def retained (x y z : P) := x^6*y*z + z^3 + x^8*z

theorem Orders.discard (h : Orders x y e r m) (hz : Van (9*r) (z-e))
    (hf : Van k (f - retained x y z)) (hk : 16*k ≤ 376*r) :
    Van k (f - e*head x y e) := by
  have hb := h.boundary
  have vx : Van (2*r) x := h.hx.ge
  have ve : Van m e := h.he.ge
  have vz : Van m z := by
    have hp := (hz.lower (by omega : m ≤ 9*r)).add ve
    rwa [sub_add_cancel] at hp
  have hp : Van (15*r) (x^6*y) := h.product.ge
  rw [show f-e*head x y e = f-retained x y z +
      (x^6*y*(z-e)+(z-e)^3+x^8*z) by
    rw [retained,head,sub_pow_char]; ring]
  exact hf.add ((((hp.mul hz).lower (by omega)).add ((hz.pow 3).lower (by omega))).add
    (((vx.pow 8).mul vz).lower (by omega)))

end WittCarryAtlas.Boundary16
