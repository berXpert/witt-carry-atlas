import WittCarryAtlas.High16.WordExchange

/-! Exact transfer on the companion branch below the eighth band. -/
noncomputable section
open Polynomial
namespace WittCarryAtlas.High16
open Ternary hiding Van
open Witt Transport Descent16

variable {w : List (ZMod 3)} {m : ℕ} {b : ZMod 3}

private theorem square_gap {a f x j c : P} (va : Van m a) (vf : Van (2*m) f)
    (vx : Van m x) (vj : Van (3*m) j) (hx : x = a+f) (hc : c^2 = 1)
    (he : Van (3*m) (f - c*a^2)) (hr : Van (5*m) (j + a*f*x - a^3)) :
    Van (8*m) (c*(j^2 - (x^3)^2) - a^7) := by
  have hj : Van (5*m) (j - (a^3 - c*a^4)) := by
    rw [show j - (a^3 - c*a^4) = (j+a*f*x-a^3) - a*(f-c*a^2)*x - c*(a^3*f)
      by rw [hx]; ring]
    exact (hr.sub (((va.mul he).mul vx).lower (by omega))).sub
      (((va.pow 3).mul vf).scale c |>.lower (by omega))
  have hs : Van (3*m) (a^3 - c*a^4) := (va.pow 3).sub (((va.pow 4).scale c).lower (by omega))
  have ht : Van (6*m) (x^3-a^3) := by
    rw [hx,add_pow_char,add_sub_cancel_left]
    exact (vf.pow 3).lower (by omega)
  have h3 : (3 : P) = 0 := by exact_mod_cast (CharP.cast_eq_zero P 3)
  have eq : c*(j^2-(x^3)^2)-a^7 =
      c*((j^2-(a^3-c*a^4)^2)-((x^3)^2-(a^3)^2)) + c^3*a^8 := by
    linear_combination -2*a^7*hc - a^7*h3
  rw [eq]
  exact ((((vj.powdiff hs hj 1).lower (by omega)).sub
      (((vx.pow 3).powdiff (va.pow 3) ht 1).lower (by omega))).scale c).add
    ((va.pow 8).scale _)

/-- On a generated child the signed difference is the seventh power below 16m. -/
theorem Tie.seventh (h : Tie w m) (hb : IsSign b) :
    let v := w++[0,b]
    Van (16*m) (A (v++[0,b,b,0]) - A (v++[0,-b,-b]) - A v^7) := by
  let v := w++[0,b]
  let x := A (v++[0])
  let j := B (v++[0])
  have t := (h.child hb).1
  have he : Van (3*(2*m)) (B v - C b*A v^2) := by
    have hh := h.delayed hb
    rw [← U_append_sign v hb]
    apply le_order_iff.mpr
    exact fun i hi => hh.1 i (by omega)
  have hr : Van (5*(2*m)) (j + A v * B v * x - A v^3) := by
    have hc : Van (12*m) (auxC v - A v^3 + A v^5) :=
      corrected_return w hb h.first h.second (Nat.le_refl _) h.correct (h.residue hb)
    have va : Van (2*m) (A v) := t.first.ge
    rw [show j = _ from B_append_zero v,show x = _ from U_append_zero v,sub_add_cancel]
    have q := (hc.lower (by omega : 5*(2*m) ≤ 12*m)).sub (va.pow 5)
    rwa [add_sub_cancel_right] at q
  have hc : (C b : P)^2 = 1 := by rw [← map_pow,sq_eq_one_iff.mpr hb,map_one]
  have gap := square_gap (a:=A v) (f:=B v) (x:=x) (j:=j) (m:=2*m)
    t.first.ge t.second.ge t.zero_first.ge t.zero_second (U_append_zero v) hc he hr
  have diff := t.repeat_diff hb
  have step := t.next_B hb
  change Van (8*(2*m)) (B ((v++[0,b])++[b]) - C (-b) * (x^3)^2) at step
  rw [map_neg,show (v++[0,b])++[b] = v++[0,b,b] by simp] at step
  change Van (8*(2*m)) ((A ((v++[0])++[b,b])-A ((v++[0])++[-b,-b]))-C b*j^2) at diff
  rw [show (v++[0])++[b,b] = v++[0,b,b] by simp,
      show (v++[0])++[-b,-b] = v++[0,-b,-b] by simp] at diff
  change Van _ (A (v++[0,b,b,0]) - A (v++[0,-b,-b]) - A v^7)
  rw [show v++[0,b,b,0] = (v++[0,b,b])++[0] by simp,
      show A ((v++[0,b,b])++[0]) = _ from U_append_zero _,show 16*m = 8*(2*m) by omega]
  convert (diff.add step).add gap using 1
  ring

theorem Tie.cube_step (h : Tie w m) (hb : IsSign b) :
    let v := w++[0,b]
    Van (8*m) (B (v++[b]) - A v^3) := by
  let v := w++[0,b]
  let x := A (w++[0])
  let j := B (w++[0])
  have hy : A v = j - C b*x^2 := by
    rw [show v = (w++[0])++[b] by simp [v],A,U_append_sign _ hb]
  have hb3 : (C b : P)^3 = C b := by
    rw [pow_succ,← map_pow,sq_eq_one_iff.mpr hb,map_one,one_mul]
  have he : A v^3 = j^3 + C (-b)*(x^3)^2 := by
    rw [hy,sub_eq_add_neg,add_pow_char,show (-(C b*x^2))^3 = -(C b*x^2)^3 by ring,mul_pow,hb3,map_neg]
    ring
  have vj : Van (3*m) j := h.zero_second
  change Van _ (B (v++[b]) - A v^3)
  rw [he,add_comm,← sub_sub]
  exact (h.next_B hb).sub ((vj.pow 3).lower (by omega))

/-- This comparison works for either sign. On the delayed side it transports G. -/
theorem Tie.companion_bound (h : Tie w m) (hb : IsSign b) :
    let v := w++[0,b]
    Van (16*m) (A (v++[0,b,b,0]) - A v^4 * A (w++[0,b,b,0])) := by
  let v := w++[0,b]
  have va : Van (2*m) (A v) := (h.child hb).1.first.ge
  have hu : Van (16*m) (A v^4 * (B (v++[b]) - A v^3)) :=
    ((va.pow 4).mul (h.cube_step hb)).lower (by omega)
  change Van _ (A (v++[0,b,b,0]) - A v^4 * A (w++[0,b,b,0]))
  rw [show w++[0,b,b,0] = (v++[b])++[0] by simp [v],
      show A ((v++[b])++[0]) = _ from U_append_zero _]
  convert ((h.seventh hb).add (h.bound hb)).sub hu using 1
  dsimp only [v]
  ring

theorem Tie.companion_depth (h : Tie w m) (hb : IsSign b)
    (hk : (A (w++[0,b,b,0])).natTrailingDegree < 8*m) :
    (A ((w++[0,b])++[0,b,b,0])).natTrailingDegree =
      8*m + (A (w++[0,b,b,0])).natTrailingDegree := by
  let v := w++[0,b]
  have ha : HasOrder (A v ^ 4) (8*m) := by
    rw [show A v ^ 4 = (A v ^ 2)^2 by ring,show 8*m = 2*(2*(2*m)) by omega]
    exact (h.child hb).1.first.sq.sq
  have he : HasOrder (A (w++[0,b,b,0])) (A (w++[0,b,b,0])).natTrailingDegree :=
    d_eq_natTrailingDegree _
  have ht := exact_add (ha.mul he) ((h.companion_bound hb).lower (by omega))
  rw [add_sub_cancel] at ht
  exact natTrailingDegree_eq_of_trailingDegree_eq_some ht

end WittCarryAtlas.High16
