import WittCarryAtlas.High16.Readout

/-! Two bounds on the genuine repeated-digit formula. -/
noncomputable section
open Polynomial
namespace WittCarryAtlas.High16
open Witt Ternary Transport Descent16

variable {m : ℕ} {a f x j u c : P}

/-- The first repetition needs only the terms through degree 6m. -/
theorem short_repeat (vx : Van m x) (vj : Van (3*m) j) :
    Van (7*m) (repeatExpr x j u c - (u + x^2*(x^3-j) - c*j^2)) := by
  rw [show repeatExpr x j u c - (u + x^2*(x^3-j) - c*j^2) =
    0 - x^7 - c*x^8 + c*(x^2*j^2) - x^4*j by unfold repeatExpr; ring]
  have hz : Van (7*m) 0 := by simp [Van]
  exact (((hz.sub (vx.pow 7)).sub (((vx.pow 8).scale c).lower (by omega))).add
    ((((vx.pow 2).mul (vj.pow 2)).scale c).lower (by omega))).sub
    (((vx.pow 4).mul vj).lower (by omega))

/-- The delayed child may vanish at degree 3m. Its lower bound suffices. -/
theorem long_repeat (va : Van m a) (vf : Van (2*m) f) (hc : c^2 = 1)
    (ve : Van (3*m) (f+c*a^2)) (hx : x = a+f)
    (hs : Van (6*m) (j-a^3+a*f*x+a^5)) (hu : Van (8*m) (u-f^3)) :
    Van (8*m) (repeatExpr x j u c - a^4*(f+c*a^2)) := by
  have vx : Van m x := by rw [hx]; exact va.add (vf.lower (by omega))
  have vxa : Van (2*m) (x-a) := by rw [hx, add_sub_cancel_left]; exact vf
  have vj : Van (4*m) (j-a^3) := by
    rw [show j-a^3 = (j-a^3+a*f*x+a^5) - a*f*x - a^5 by ring]
    exact ((hs.lower (by omega)).sub (((va.mul vf).mul vx).lower (by omega))).sub
      ((va.pow 5).lower (by omega))
  have vl : Van (5*m) (j-a^3+a^2*f) := by
    rw [show j-a^3+a^2*f = (j-a^3+a*f*x+a^5) - a*f^2 - a^5 by rw [hx]; ring]
    exact ((hs.lower (by omega)).sub ((va.mul (vf.pow 2)).lower (by omega))).sub (va.pow 5)
  have vy : Van (3*m) j := by
    have h := (vj.lower (by omega : 3*m ≤ 4*m)).add (va.pow 3)
    rwa [sub_add_cancel] at h
  rw [Transport.expand a f x j u c hc hx, add_assoc, add_sub_cancel_left]
  refine Van.add ((ve.pow 3).lower (by omega)) ?_
  refine Van.sub (Van.sub (Van.add (Van.sub (Van.sub (Van.add (Van.sub
    (Van.sub (Van.add (Van.add (Van.sub ?_ ?_) ?_) ?_) ?_) ?_) ?_) ?_) ?_) ?_) ?_ ) ?_
  · exact hu
  · exact (((va.pow 5).mul ve).scale c).lower (by omega)
  · exact (va.mul (vf.pow 4)).lower (by omega)
  · exact ((vx.pow 2).mul (vf.pow 3)).lower (by omega)
  · exact ((vx.pow 2).mul hs).lower (by omega)
  · exact ((vx.pow 2).mul (vx.powdiff va vxa 4)).lower (by omega)
  · exact (((va.pow 3).mul vl).scale c).lower (by omega)
  · exact ((vj.pow 2).scale c).lower (by omega)
  · exact (vx.pow 8).scale c
  · exact (((vx.pow 2).mul (vy.pow 2)).scale c).lower (by omega)
  · exact ((vx.powdiff va vxa 3).mul (va.pow 3)).lower (by omega)
  · exact ((vx.pow 4).mul vj).lower (by omega)

end WittCarryAtlas.High16
