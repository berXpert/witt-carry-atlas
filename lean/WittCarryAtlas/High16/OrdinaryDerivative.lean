import WittCarryAtlas.High16.OrdinarySplit
import WittCarryAtlas.High16.OrdinaryParent

/-! Differentiate the ordinary stem and isolate the multiplier of the prefix derivative. -/
noncomputable section
namespace WittCarryAtlas.High16.Ordinary
open Polynomial Witt
open Ternary hiding Van P
open Transport (Van P exact_add)
local notation "𝔽" => ZMod 3
variable {z : List 𝔽} {a b : 𝔽} {m n : ℕ}

theorem derivative_cube {x y : P} (h : Van n (x-y^3)) :
    Van (n-1) (derivative x) := by
  have hd := derivative_bound h
  rwa [map_sub,derivative_pow,show (↑(3:ℕ):𝔽) = 0 by decide,map_zero,
    zero_mul,zero_mul,sub_zero] at hd

def factor (x y : P) (a b : 𝔽) := C (a-b)*x^3 + C (b*a)*(x*y)

private theorem isolate {x y f : P} (ha : a ≠ 0)
    (h : Van n (derivative (f+C a*x^4-C b*(y-C a*x^2)^2)))
    (hf : Van n (derivative f)) (hy : Van n (C b*((y-C a*x^2)*derivative y))) :
    Van n (factor x y a b*derivative x) := by
  rw [map_sub,map_add,derivative_C_mul,derivative_pow,
    show (↑(4:ℕ):𝔽) = 1 by decide,map_one,one_mul,show 4-1 = (3:ℕ) by decide,
    derivative_C_mul,derivative_pow,map_sub,derivative_C_mul,derivative_pow,
    show (↑(2:ℕ):𝔽) = -1 by decide,show 2-1 = (1:ℕ) by decide,
    pow_one,pow_one,map_neg,map_one] at h
  have hc : (C a:P)^2 = 1 := by rw [← map_pow,unit_sq ha,map_one]
  rw [factor,map_sub,map_mul]
  convert (h.sub hf).sub hy using 1
  linear_combination C b*x^3*derivative x*hc

theorem product (h : Ordinary z a b) (hh : highStem (z++[a]++[b]))
    (ha : Van (5*depth z-1) (derivative (auxC z)))
    (hb : Van (3*depth z-1) (derivative (B z))) :
    Van (5*depth z-1) (factor (A z) (B z) a b*derivative (A z)) := by
  have hp := depth_pos z
  have hm := h.orders.2.2.1
  have vn : Van (2*depth z) (A (z++[a])) := hm ▸ (depth_first _).1
  have ht := h.response_derivative hh
  have he : Van (5*depth z) (A (z++[a]++[b]) -
      (auxC z+C a*A z^4-C b*A (z++[a])^2)) := by
    rw [show A (z++[a]++[b]) = _ from U_append_sign _ (sq_eq_one_iff.mp (unit_sq h.hb)),
      sub_sub_sub_cancel_right]
    exact fourth h.ha h.orders.2.1 le_rfl
  have hd := derivative_bound he
  rw [map_sub] at hd
  have hx := ht.sub hd
  rw [sub_sub_cancel] at hx
  have hv := (vn.mul hb).scale (C b)
  rw [show A (z++[a]) = _ from U_append_sign _ (sq_eq_one_iff.mp (unit_sq h.ha))] at hx hv
  exact isolate h.ha hx ha (hv.lower (by omega))

theorem factor_order (h : Ordinary z a b) (he : 2*depth z < secondDepth z) :
    HasOrder (factor (A z) (B z) a b)
      (if b = a then depth z+secondDepth z else 3*depth z) := by
  have hv := ((depth_first z).mul (second_first z)).scale (mul_ne_zero h.hb h.ha)
  rw [factor]
  split
  · rename_i ha
    rw [show a-b = 0 by rw [ha,sub_self],map_zero,zero_mul,zero_add]
    exact hv.order
  · rename_i ha
    have hq := ((depth_first z).pow 3).scale (sub_ne_zero.mpr (Ne.symm ha))
    exact exact_add hq.order (Transport.Van.lower hv.1 (by omega))

end WittCarryAtlas.High16.Ordinary
