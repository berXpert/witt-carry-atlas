import WittCarryAtlas.Transport.Path

/-! Precision propagation for the corrected auxiliary response. -/
noncomputable section
open Polynomial
namespace WittCarryAtlas.Transport
open Witt Ternary

variable {d m : ℕ} {x y c r : P}

/-- Frobenius and the fifth power cancel the scalar discrepancy through
the first twelve depth bands. The fourth-order error in y suffices. -/
theorem fifth_cancel (hx : Van d x) (hy : Van (4*d) (y-x^3))
    (hc : c^2 = 1) (hr : Van (12*d) (r - (c*x^10+x^11))) :
    Van (12*d) (r + (y-c*x^2)^5) := by
  have vh : Van (2*d) (x^3-c*x^2) :=
    ((hx.pow 3).lower (by omega)).sub ((hx.pow 2).scale c)
  have he : Van (4*d) ((y-c*x^2)-(x^3-c*x^2)) := by
    rw [sub_sub_sub_cancel_right]; exact hy
  have vy : Van (2*d) (y-c*x^2) := by
    have ht := (he.lower (by omega : 2*d ≤ 4*d)).add vh
    rwa [sub_add_cancel] at ht
  have hp := (vy.powdiff vh he 4).lower (by omega : 12*d ≤ 4*d+4*(2*d))
  have h3 : (3 : P) = 0 := by exact_mod_cast (CharP.cast_eq_zero P 3)
  have hi : (x^3-c*x^2)^5 + (c*x^10+x^11) =
      (x^3-5*c*x^2+10*x-10*c)*x^12 := by
    linear_combination (10*x^13 - 10*c*x^12 + 5*(c^2+1)*x^11 - c*(c^2+1)*x^10)*hc +
      (2*x^11)*h3
  have h := (hr.add hp).add ((hx.pow 12).scale (x^3-5*c*x^2+10*x-10*c))
  rw [← hi, show r - (c*x^10+x^11) + ((y-c*x^2)^5-(x^3-c*x^2)^5) +
      ((x^3-c*x^2)^5 + (c*x^10+x^11)) = r + (y-c*x^2)^5 by ring] at h
  exact h

/-- The scalar residue obligation at a zero-sign block. -/
def Residue (w : List (ZMod 3)) (b : ZMod 3) (d : ℕ) : Prop :=
  let v := w ++ [0,b]
  let x := A (w ++ [0])
  Van (12*d) ((auxC v - A v^3) - (C b*x^10+x^11))

def Correct (w : List (ZMod 3)) (d m : ℕ) : Prop :=
  Van (2*d+m+1) (auxC w - A w^3 + A w^5)

theorem corrected_return (w : List (ZMod 3)) {b : ZMod 3}
    (hb : IsSign b) (ha : HasOrder (A w) d) (ht : HasOrder (B w) (2*d))
    (hm : 2*d ≤ m) (hs : Correct w d m) (hr : Residue w b d) :
    let v := w ++ [0,b]
    Van (12*d) (auxC v - A v^3 + A v^5) := by
  let z := w ++ [0]
  have va : Van d (A w) := ha.ge
  have vb : Van (2*d) (B w) := ht.ge
  have hx : A z = A w + B w := U_append_zero w
  have vx : Van d (A z) := by rw [hx]; exact va.add (vb.lower (by omega))
  have hy : Van (4*d) (B z - A z^3) := by
    rw [show B z = _ from B_append_zero w]
    rw [← hx, show A z ^ 3 = A w ^ 3 + B w ^ 3 by rw [hx, add_pow_char]]
    rw [show auxC w - A w * B w * A z - (A w ^ 3 + B w ^ 3) =
      (auxC w - A w^3 + A w^5) - A w^5 - A w*B w*A z - B w^3 by ring]
    unfold Correct at hs
    exact (((hs.lower (by omega)).sub ((va.pow 5).lower (by omega))).sub
      (((va.mul vb).mul vx).lower (by omega))).sub ((vb.pow 3).lower (by omega))
  have hc : (C b : P)^2 = 1 := by rw [← map_pow, sq_eq_one_iff.mpr hb, map_one]
  have he : A (w ++ [0,b]) = B z-C b*A z^2 := by
    rw [show w ++ [0,b] = z ++ [b] by simp [z], A, U_append_sign z hb]
  have h := fifth_cancel vx hy hc (r := auxC (w ++ [0,b]) - A (w ++ [0,b])^3) hr
  rwa [← he] at h

end WittCarryAtlas.Transport
