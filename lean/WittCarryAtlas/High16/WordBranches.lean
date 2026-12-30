import WittCarryAtlas.High16.WordWindow

/-! The signed comparison at a tie from the polynomial recurrence. -/
noncomputable section
open Polynomial
namespace WittCarryAtlas.High16
open Ternary hiding Van
open Witt Transport Descent16 Companion16

variable {w : List (ZMod 3)} {m : ℕ} {b : ZMod 3}

theorem neg_sign (hb : IsSign b) : IsSign (-b) := by
  rcases hb with rfl|rfl <;> simp [IsSign]

theorem Tie.residue (h : Tie w m) (hb : IsSign b) : Residue w b m := by
  have child := (h.child hb).1
  apply ghost_bridge.residue w b m hb h.windows h.first h.second child.first
  rw [show 4*m = 2*(2*m) by omega]
  exact child.second

theorem Tie.repeat_diff (h : Tie w m) (hb : IsSign b) :
    Van (8*m) ((A ((w++[0])++[b,b]) - A ((w++[0])++[-b,-b])) -
      C b * B (w++[0]) ^ 2) := by
  have vx : Van m (A (w++[0])) := h.zero_first.ge
  have vj := h.zero_second
  have h3 : (3 : P) = 0 := by exact_mod_cast (CharP.cast_eq_zero P 3)
  have e (x j z c : P) : (repeatExpr x j z c - repeatExpr x j z (-c)) - c*j^2 =
      (-2*c)*x^8 + (2*c)*(x^2*j^2) := by
    unfold repeatExpr
    linear_combination -c*j^2*h3
  rw [A_repeat_sign _ hb,A_repeat_sign _ (neg_sign hb),map_neg]
  change Van _ ((repeatExpr _ _ _ _ - repeatExpr _ _ _ _) - _)
  rw [e]
  exact ((vx.pow 8).scale _).add ((((vx.pow 2).mul (vj.pow 2)).scale _).lower (by omega))

theorem Tie.next_B (h : Tie w m) (hb : IsSign b) :
    Van (8*m) (B ((w++[0,b])++[b]) - C (-b) * (A (w++[0])^3)^2) := by
  let v := w++[0,b]
  let x := A (w++[0])
  let j := B (w++[0])
  have vx : Van m x := h.zero_first.ge
  have vj : Van (3*m) j := h.zero_second
  have t := (h.child hb).1
  have va : Van (2*m) (A v) := t.first.ge
  have vf : Van (2*(2*m)) (B v) := t.second.ge
  have hr : Van (12*m) (auxC v - A v^3 - (C b*x^10 + x^11)) := h.residue hb
  have hc : Van (8*m) (auxC v - A v^3) := by
    have a := (hr.lower (by omega : 8*m ≤ 12*m)).add
      ((((vx.pow 10).scale (C b)).lower (by omega)).add ((vx.pow 11).lower (by omega)))
    rwa [sub_add_cancel] at a
  have hy : A v = j - C b*x^2 := by
    rw [show v = (w++[0])++[b] by simp [v],A,U_append_sign _ hb]
  have hb3 : (C b : P)^3 = C b := by
    rw [pow_succ,← map_pow,sq_eq_one_iff.mpr hb,map_one,one_mul]
  have he : A v^3 = j^3 + C (-b)*(x^3)^2 := by
    rw [hy,sub_eq_add_neg,add_pow_char,show (-(C b*x^2))^3 = -(C b*x^2)^3 by ring,mul_pow,hb3,map_neg]
    ring
  rw [B_append_sign v hb]
  change Van _ (auxC v + _ + _ - _ - _ + _ - _ - C (-b)*(x^3)^2)
  rw [show auxC v + C b*A v^4 + A v^5 - A v^7 - C b*A v^8 + C b*A v^2*B v^2 -
      A v^4*B v - C (-b)*(x^3)^2 = (auxC v - A v^3) + j^3 + C b*A v^4 +
      A v^5 - A v^7 - C b*A v^8 + C b*(A v^2*B v^2) - A v^4*B v by rw [he]; ring]
  refine Transport.Van.sub (Transport.Van.add (Transport.Van.sub (Transport.Van.sub
    (Transport.Van.add (Transport.Van.add (Transport.Van.add hc ?_) ?_) ?_) ?_) ?_) ?_) ?_
  · exact (vj.pow 3).lower (by omega)
  · exact ((va.pow 4).scale _).lower (by omega)
  · exact (va.pow 5).lower (by omega)
  · exact (va.pow 7).lower (by omega)
  · exact ((va.pow 8).scale _).lower (by omega)
  · exact (((va.pow 2).mul (vf.pow 2)).scale _).lower (by omega)
  · exact ((va.pow 4).mul vf).lower (by omega)

theorem Tie.branches (h : Tie w m) (hb : IsSign b) :
    Branches (series (B (w++[0]))) (series (A (w++[0])))
      (series (A (w++[0,-b,-b]))) (series (A (w++[0,b,b])))
      (series (A (w++[0,b,b,0]))) m b := by
  have hp := h.pos
  constructor
  · rw [← series_sq,← series_scale,← series_sub,
      show w++[0,b,b] = (w++[0])++[b,b] by simp,
      show w++[0,-b,-b] = (w++[0])++[-b,-b] by simp]
    exact approx_of_van ((h.repeat_diff hb).lower (by omega))
  · rw [← series_cube,← series_sq,← series_sub,
      show w++[0,b,b,0] = (w++[0,b,b])++[0] by simp,
      show A ((w++[0,b,b])++[0]) = _ from U_append_zero _,add_sub_cancel_left,
      show w++[0,b,b] = (w++[0,b])++[b] by simp]
    have eq := approx_of_van ((h.next_B hb).lower (by omega : 7*m+1 ≤ 8*m))
    rw [series_scale] at eq
    exact eq

end WittCarryAtlas.High16
