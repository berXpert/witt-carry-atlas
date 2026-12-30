import WittCarryAtlas.High16.ShortDefect

/-! Retain every term of both response polynomials below degree 8m. -/
noncomputable section
namespace WittCarryAtlas.High16
open Polynomial Witt
open Ternary hiding P Van
open Transport (Van P repeatExpr shift_bound)
local notation "𝔽" => ZMod 3
variable {a f x y u b : P} {m : ℕ}

/-- R is the ghost discrepancy and e is the cancelling child. -/
theorem repeat_normal (va : Van m a) (vf : Van (2*m) f) (hb : b^2 = 1)
    (hx : x = a+f) (hr : Van (4*m) (y-a^3+a*f*x)) (hu : Van (8*m) (u-f^3)) :
    let r := y-a^3+a*f*x
    let e := f-b*a^2
    Van (8*m) (repeatExpr x y u (-b) -
      (a^2*(a^2*e-r-a^5) + e^3 + b*(a^5*e) + a*e*r)) := by
  have vx : Van m x := by rw [hx]; exact va.add (vf.lower (by omega))
  have vxa : Van (2*m) (x-a) := by rw [hx,add_sub_cancel_left]; exact vf
  have vj : Van (4*m) (y-a^3) := by
    have h := hr.sub (((va.mul vf).mul vx).lower (by omega))
    rwa [add_sub_cancel_right] at h
  have vy : Van (3*m) y := by
    have h := (vj.lower (by omega : 3*m ≤ 4*m)).add (va.pow 3)
    rwa [sub_add_cancel] at h
  have h := hu.add ((va.mul (vf.pow 4)).lower (by omega))
  have h := h.add (((vx.pow 2).mul (vf.pow 3)).lower (by omega))
  have h := h.sub (((vx.pow 2).mul (vx.powdiff va vxa 4)).lower (by omega))
  have h := h.sub (((vj.pow 2).scale (-b)).lower (by omega))
  have h := h.sub ((vx.pow 8).scale (-b))
  have h := h.add ((((vx.pow 2).mul (vy.pow 2)).scale (-b)).lower (by omega))
  have h := h.sub (((vx.powdiff va vxa 3).mul (va.pow 3)).lower (by omega))
  have h := h.sub (((vx.pow 4).mul vj).lower (by omega))
  have h := h.sub (((vf.pow 2).mul hr).lower (by omega))
  have h := h.sub (((vx.powdiff va vxa 1).mul (va.pow 5)).lower (by omega))
  have h := h.add ((((va.pow 4).mul (vf.pow 2)).scale b).lower (by omega))
  rw [Transport.expand a f x y u (-b) (by rw [neg_sq,hb]) hx]
  have h3 : (3 : P) = 0 := by exact_mod_cast (CharP.cast_eq_zero P 3)
  convert h using 1
  rw [hx]
  linear_combination -a*f*(y-a^3+a*f*(a+f))*h3

theorem gap_normal (va : Van m a) (vf : Van (2*m) f) (hb : b^2 = 1)
    (hx : x = a+f) (hr : Van (4*m) (y-a^3+a*f*x)) :
    let r := y-a^3+a*f*x
    let e := f-b*a^2
    Van (8*m) (b*(y^2-(x^3)^2) - (a^7+b*(a^3*(a^2*e-r)))) := by
  have vx : Van m x := by rw [hx]; exact va.add (vf.lower (by omega))
  have vj : Van (4*m) (y-a^3) := by
    have h := hr.sub (((va.mul vf).mul vx).lower (by omega))
    rwa [add_sub_cancel_right] at h
  have h3 : Van (6*m) (x^3-a^3) := by
    rw [hx,add_pow_char,add_sub_cancel_left]
    exact (vf.pow 3).lower (by omega)
  have h := (vj.pow 2).lower (by omega : 8*m ≤ _)
  have h := h.sub (((vx.pow 3).powdiff (va.pow 3) h3 1).lower (by omega))
  have h := h.add (((va.pow 4).mul (vf.pow 2)).lower (by omega))
  have hz : (3 : P) = 0 := by exact_mod_cast (CharP.cast_eq_zero P 3)
  convert h.scale b using 1
  rw [hx]
  linear_combination a^7*hb + b*a^3*(y-a^3)*hz

end WittCarryAtlas.High16
