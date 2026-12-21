import WittCarryAtlas.Ratios.Fork

/-! # Comparing the responses after 01222 and 0110 -/
noncomputable section
open Polynomial
namespace WittCarryAtlas.Ratios
open Witt Ternary
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {b a : 𝔽} {m n k r N : ℕ}
variable {x y z u v j h t : 𝒫}
set_option maxHeartbeats 1200000

theorem fifth_window (hx : Van x m) (hv : Van v (2*m))
    (hc : Van (v^3-(-x^6)) (9*m)) (hs : Van (v^2-(x^4+x^5)) (6*m)) :
    Van (v^5+(x^10+x^11)) (12*m) := by
  apply ((((hv.pow 2).mul hc).cut (m := 12*m) (by omega)).sub
    ((hs.mul (hx.pow 6)).cut (by omega))).rewrite_poly
  ring

theorem turn_window (hz : Van z (6*m)) (he : u = z-v^2)
    (hc : Van (j-(v^3+t)) (12*m)) (hf : Van (v^5+t) (12*m))
    (hb : Van (h-(j-v^4+v^5)) (12*m)) :
    Van (h+u^2-(v^3+v^2*z)) (12*m) := by
  subst u
  apply (((hb.add hc).add hf).add ((hz.pow 2).cut (by omega))).rewrite_poly
  linear_combination -(v^2*z)*three_zero

theorem turn_square (hv : Van v (2*m)) (hz : Van z (6*m)) (hr : Van j (6*m))
    (hc : Van (j-(v^3+v^2*z)) (12*m)) :
    Van (j^2-(v^6-v^5*z)) (18*m) := by
  have hx := (hv.pow 2).mul hz
  have hs := hc.squares hr (((hv.pow 3).cut (by omega)).add (hx.cut (by omega)))
  apply ((hs.cut (m := 18*m) (by omega)).add ((hx.pow 2).cut (by omega))).rewrite_poly
  linear_combination v^5*z*three_zero

theorem bridge_window (hv : Van v (2*m)) (hz : Van z (6*m)) (hy : Van y (6*m))
    (he : u = z-v^2)
    (hc : Van (v^3-(-x^6)) (9*m)) (hf : Van (v^5+t) (12*m))
    (ha : Van (y-(z-x^6)) (8*m)) (hs : Van (j^2-(v^6-v^5*z)) (18*m))
    (hb : Van (h-(u^3-u^4)) (18*m)) :
    Van (h+j^2-t*y) (18*m) := by
  have ho : Van (u-(0-v^2)) (6*m) := by rw [he]; apply hz.rewrite_poly; ring
  have hp : Van (0-v^2) (4*m) := (Van.zero _).sub ((hv.pow 2).cut (by omega))
  have h₃ := ho.cube
  have h₄ := ho.raise hp (by omega) 3
  have h₅ := (hv.pow 5).mul (ha.sub (hc.cut (by omega)))
  apply (((((hb.add hs).add (h₃.cut (by omega))).sub (h₄.cut (by omega))).add
    (h₅.cut (by omega))).sub ((hf.mul hy).cut (by omega))).rewrite_poly
  ring

end WittCarryAtlas.Ratios
