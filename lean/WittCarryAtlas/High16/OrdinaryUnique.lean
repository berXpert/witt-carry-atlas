import WittCarryAtlas.High16.SevenThirds
import WittCarryAtlas.High16.OrdinarySupport

/-! At most one unit triple q a b can be high above a 7/3 prefix f q. -/
noncomputable section
namespace WittCarryAtlas.High16.Ordinary
open Polynomial Witt
open Ternary hiding Van P
open Transport (Van P exact_add)
local notation "𝔽" => ZMod 3
variable {f : List 𝔽} {q a b q' a' b' : 𝔽}

private theorem identify {r : ℕ} {x y d d' : P}
    (hr : 0 < r) (hx : HasOrder x (7*r)) (hy : HasOrder y (9*r))
    (hd : Van (40*r+1) d) (hc : Van (45*r) (d-d'))
    (h : Van (69*r) (earlier x y d q a)) (h' : Van (69*r) (earlier x y d' q' a')) :
    q = q' ∧ a = a' := by
  have fx : First x (7*r) (x.coeff (7*r)) := ⟨hx.ge,rfl,hx.coeff_ne_zero⟩
  have fy : First y (9*r) (y.coeff (9*r)) := ⟨hy.ge,rfl,hy.coeff_ne_zero⟩
  have hf := ((fy.pow 5).mul (fx.pow 3)).order
  have hg := ((fy.pow 6).mul (fx.pow 2)).order
  rw [show 5*(9*r)+3*(7*r) = 66*r by omega] at hf
  rw [show 6*(9*r)+2*(7*r) = 68*r by omega] at hg
  have hm := exact_add hf (((Transport.Van.mul (fy.pow 3).1 hd)).lower (by omega))
  have hv : Van (69*r) (C (a-a')*(y^5*x^3+y^3*d)+C (q-q')*(y^6*x^2)) := by
    have ht := (h'.sub h).sub (((Transport.Van.mul (fy.pow 3).1 hc).scale (C a')).lower (by omega))
    rw [map_sub,map_sub]
    unfold earlier at ht
    convert ht using 1; ring
  have vg : Van (68*r) (y^6*x^2) := hg.ge
  have hv' := (hv.lower (by omega : 68*r ≤ _)).sub (vg.scale (C (q-q')))
  rw [add_sub_cancel_right] at hv'
  have ha := le_order_iff.mp hv' (66*r) (by omega)
  rw [coeff_C_mul,mul_eq_zero,sub_eq_zero] at ha
  have he := ha.resolve_right hm.coeff_ne_zero
  subst a'
  rw [sub_self,map_zero,zero_mul,zero_add] at hv
  have hh := le_order_iff.mp hv (68*r) (by omega)
  rw [coeff_C_mul,mul_eq_zero,sub_eq_zero] at hh
  exact ⟨hh.resolve_right hg.coeff_ne_zero,rfl⟩

theorem seven_unique (hu : unitEnd f) (hq : q ≠ 0) (hq' : q' ≠ 0)
    (h : Ordinary (f++[q]) a b) (h' : Ordinary (f++[q']) a' b')
    (hh : highStem (f++[q]++[a]++[b])) (hh' : highStem (f++[q']++[a']++[b']))
    (he : 3*secondDepth (f++[q]) = 7*depth (f++[q]))
    (he' : 3*secondDepth (f++[q']) = 7*depth (f++[q'])) :
    q = q' ∧ a = a' ∧ b = b' := by
  have := depth_pos (f++[q])
  have := depth_pos (f++[q'])
  have := (upstream hu hq h.orders.2.1).1
  have := (upstream hu hq' h'.orders.2.1).1
  have := (before_three h.safe.prefix hu hq h.orders.2.1 (by omega)).1
  let r := depth f / 7
  have hx : depth f = 7*r := by unfold r; omega
  have hy : secondDepth f = 9*r := by omega
  have h1 : depth (f++[q]) = 9*r := by omega
  have h2 : depth (f++[q']) = 9*r := by omega
  have hc := common_aux hu hq hq' h1 h2 (by omega) (by omega)
  have vx : HasOrder (A f) (7*r) := hx ▸ (depth_first _).order
  have vy : HasOrder (B f) (9*r) := hy ▸ (second_first _).order
  obtain ⟨hp,ha⟩ := identify (by omega) vx vy (h.error_bound.lower (by omega))
    (hc.lower (by omega)) (h.seven_earlier hh hu hq hx hy h1 (by omega))
    (h'.seven_earlier hh' hu hq' hx hy h2 (by omega))
  exact ⟨hp,ha,by rw [(h.seven hh he).1,(h'.seven hh' he').1,ha]⟩

end WittCarryAtlas.High16.Ordinary
