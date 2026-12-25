import WittCarryAtlas.Transport.Expansion

/-! One genuine zero-sign step from two auxiliary precision hypotheses. -/
noncomputable section
open Polynomial
namespace WittCarryAtlas.Transport

variable {a b x y z c : P} {d m : ℕ}

theorem head_error (ha : HasOrder a d) (hb : HasOrder b (2*d))
    (hc : c^2 = 1) (he : HasOrder (b+c*a^2) m)
    (hm : 2*d ≤ m) (hu : m < 4*d) (hx : x = a+b)
    (hs : Van (2*d+m+1) (y-a^3+a*b*x+a^5)) (hz : Van (8*d) (z-b^3)) :
    HasOrder x d ∧ HasOrder y (3*d) ∧
      Van (4*d+m+1) (repeatExpr x y z c - (a^4*(b+c*a^2)+(b+c*a^2)^3)) := by
  have va : Van d a := ha.ge
  have vb : Van (2*d) b := hb.ge
  have ve : Van m (b+c*a^2) := he.ge
  have ox : HasOrder x d := by rw [hx]; exact exact_add ha (vb.lower (by omega))
  have vx : Van d x := ox.ge
  have vxa : Van (2*d) (x-a) := by rw [hx, add_sub_cancel_left]; exact vb
  have vj : Van (4*d) (y-a^3) := by
    rw [show y-a^3 = (y-a^3+a*b*x+a^5) - a*b*x - a^5 by ring]
    exact ((hs.lower (by omega)).sub (((va.mul vb).mul vx).lower (by omega))).sub
      ((va.pow 5).lower (by omega))
  have vl : Van (min (2*d+m+1) (5*d)) (y-a^3+a^2*b) := by
    rw [show y-a^3+a^2*b = (y-a^3+a*b*x+a^5) - a*b^2 - a^5 by rw [hx]; ring]
    exact ((hs.lower (by omega)).sub ((va.mul (vb.pow 2)).lower (by omega))).sub
      ((va.pow 5).lower (by omega))
  have oy : HasOrder y (3*d) := by
    have h3 : HasOrder (a^3) (3*d) := by
      rw [show a^3 = a^2*a by ring, show 3*d = 2*d+d by omega]
      exact ha.sq.mul ha
    have h := exact_add h3 (vj.lower (by omega))
    rwa [add_sub_cancel] at h
  have vy : Van (3*d) y := oy.ge
  refine ⟨ox, oy, ?_⟩
  rw [expand a b x y z c hc hx]
  rw [add_sub_cancel_left]
  refine Van.sub (Van.sub (Van.add (Van.sub (Van.sub (Van.add (Van.sub
    (Van.sub (Van.add (Van.add (Van.sub ?_ ?_) ?_) ?_) ?_) ?_) ?_) ?_) ?_) ?_) ?_) ?_
  · exact hz.lower (by omega)
  · exact (((va.pow 5).mul ve).scale c).lower (by omega)
  · exact (va.mul (vb.pow 4)).lower (by omega)
  · exact ((vx.pow 2).mul (vb.pow 3)).lower (by omega)
  · exact ((vx.pow 2).mul hs).lower (by omega)
  · exact ((vx.pow 2).mul (vx.powdiff va vxa 4)).lower (by omega)
  · exact (((va.pow 3).mul vl).scale c).lower (by omega)
  · exact ((vj.pow 2).scale c).lower (by omega)
  · exact ((vx.pow 8).scale c).lower (by omega)
  · exact (((vx.pow 2).mul (vy.pow 2)).scale c).lower (by omega)
  · exact ((vx.powdiff va vxa 3).mul (va.pow 3)).lower (by omega)
  · exact ((vx.pow 4).mul vj).lower (by omega)

theorem head_exact (ha : HasOrder a d) (he : HasOrder b m) (hm : 2*d ≤ m) :
    HasOrder (a^4*b+b^3) (4*d+m) := by
  have h4 : HasOrder (a^4) (4*d) := by
    rw [show (4:ℕ) = 2*2 by rfl, pow_mul, mul_assoc]
    exact ha.sq.sq
  rcases hm.eq_or_lt with h|h
  · subst m
    have hsq : HasOrder (b^2) (4*d) := by rw [show 4*d = 2*(2*d) by omega]; exact he.sq
    have hunit (v : ZMod 3) (h : v ≠ 0) : v^2 = 1 := ZMod.pow_card_sub_one_eq_one h
    have hs : HasOrder (a^4+b^2) (4*d) := by
      apply hasOrder_iff.mpr
      refine ⟨le_order_iff.mp (order_add_ge h4.ge hsq.ge), ?_⟩
      have ca : (a^4).coeff (4*d) = 1 := by
        rw [show (4:ℕ) = 2*2 by rfl, pow_mul, mul_assoc, ha.sq.coeff_sq]
        exact hunit _ ha.sq.coeff_ne_zero
      have cb : (b^2).coeff (4*d) = 1 := by
        rw [show 4*d = 2*(2*d) by omega, he.coeff_sq]
        exact hunit _ he.coeff_ne_zero
      rw [coeff_add, ca, cb]
      decide
    rw [show a^4*b+b^3 = (a^4+b^2)*b by ring]
    exact hs.mul he
  · have vb : Van m b := he.ge
    exact exact_add (h4.mul he) ((vb.pow 3).lower (by omega))

end WittCarryAtlas.Transport
