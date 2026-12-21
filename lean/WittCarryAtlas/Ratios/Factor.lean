import WittCarryAtlas.Ratios.Opening

/-! # Factoring the cancellation across one more copy of 10 -/
noncomputable section
open Polynomial
namespace WittCarryAtlas.Ratios
open Witt Ternary
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {b a : 𝔽} {m n k r N : ℕ}
variable {x y z u v j h t : 𝒫}
set_option maxHeartbeats 1200000

theorem three_zero : (3 : 𝒫) = 0 := by simpa using CharP.cast_eq_zero 𝒫 3

def core (x u j : 𝒫) := u+x^6+x^7+(x^3-x^2)*j

/-- Work with the unexpanded repeated response h-v². -/
theorem factor_core (hv : Van v (2*m)) (hh : Van h (4*m)) (ht : Van t (10*m))
    (hx : x = v+h) (hk : Van (j-(t-v*h*x)) r) (hu : Van (u-h^3) (16*m))
    (hr : r ≤ 12*m) :
    Van (core x u j - ((h-v^2)^3 + v^4*(1-v)*(h-v^2) - v^2*t)) (r+4*m) := by
  have ha : Van x (2*m) := hx.symm ▸ hv.add (hh.cut (by omega))
  have hd : Van (x-v) (4*m) := by rw [hx,add_sub_cancel_left]; exact hh
  have hc := hd.cube
  have h6 : Van (x^6-v^6) (18*m) := by
    rw [show (6:ℕ) = 3*2 by rfl,pow_mul,pow_mul]
    exact (hc.squares (ha.pow 3) (hv.pow 3)).cut (by omega)
  have h7 : Van (x^7-v^7) (16*m) := (hd.raise hv (by omega) 6).cut (by omega)
  have hj := (((ha.pow 3).cut (by omega : 4*m ≤ _)).sub ((ha.pow 2).cut (by omega))).mul hk
  have he := (((ha.pow 3).cut (by omega : 6*m ≤ _)).sub
    ((hd.squares ha hv).cut (by omega))).mul ht
  have ht' := (((hv.mul hh).mul hc).left (1-x))
  have hs := (hv.pow 4).mul (hh.pow 2)
  have hz := ((((((hu.cut (by omega : r+4*m ≤ _)).add (h6.cut (by omega))).add
    (h7.cut (by omega))).add (hj.cut (by omega))).add (he.cut (by omega))).add
    (ht'.cut (by omega))).sub (hs.cut (by omega))
  apply hz.rewrite_poly
  rw [core,sub_pow_char,hx]
  linear_combination v^6 * three_zero

theorem square_remainder (hx : Van x m) (hj : Van j (3*m)) (hk : Van (j-x^3) (4*m))
    (he : v = j-x^2) : Van (v^2-(x^4+x^5)) (6*m) := by
  subst v
  apply ((hj.pow 2).cut (m := 6*m) (by omega) |>.add
    (((hx.pow 2).mul hk).cut (by omega))).rewrite_poly
  linear_combination -(x^2*j)*three_zero

theorem factor_replace (hx : Van x m) (hv : Van v (2*m))
    (hc : Van (y-(z-x^6)) (8*m))
    (hn : r ≤ 12*m)
    (hs : 10*m < r → Van (v^2-(x^4+x^5)) (6*m)) :
    Van ((v^4*(1-v)*z - v^2*(x^10+x^11)) - v^4*(1-v)*y) (r+4*m) := by
  have ht : Van (v^2-(x^4+x^5)) (r-6*m) := by
    by_cases hh : 10*m < r
    · exact (hs hh).cut (by omega)
    exact ((hv.pow 2).cut (by omega)).sub
      (((hx.pow 4).cut (by omega)).add ((hx.pow 5).cut (by omega)))
  have ha := (((hv.pow 2).mul (hx.pow 6)).mul ht).cut (m := r+4*m) (by omega)
  have hb := ((hv.pow 5).mul (hx.pow 6)).cut (m := r+4*m) (by omega)
  have hd := (((hv.pow 4).right (1-v)).mul hc).cut (m := r+4*m) (by omega)
  apply ((ha.sub hb).sub hd).rewrite_poly
  ring

end WittCarryAtlas.Ratios
