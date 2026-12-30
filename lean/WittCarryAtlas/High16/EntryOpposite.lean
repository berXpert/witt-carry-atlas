import WittCarryAtlas.High16.EntryEqual

/-! For the 14/9 ratio, two intermediate terms and the endpoint survive. -/
noncomputable section
namespace WittCarryAtlas.High16.Entry
open Polynomial Witt
open Ternary hiding P Van
open Transport (P Van)
local notation "𝔽" => ZMod 3
variable {x h : ℕ} {t u z m j q : P}

def oppositePoly (t u q : P) := u^9+q*t^14-q*t^13*u-t^10*u^3+t^15

private theorem seventh_approx (hp : 0 < x) (hh : 9*h = 14*x) (vt : Van x t) (vu : Van h u)
    (vz : Van x z) (vm : Van (2*x) m) (hq : q^2 = 1)
    (hz : z = t+u) (hm : m = t^3-t*u*z-q*z^2) :
    Van (15*x+1) (m^7-(t^15-q*(t^14-t^13*u))) := by
  have vz' : Van h (z-t) := by rw [hz,add_sub_cancel_left]; exact vu
  have v1 : Van (3*x) (m-(-q)*z^2) := by
    rw [hm,neg_mul,sub_neg_eq_add,sub_add_cancel]
    exact (vt.pow 3).sub (((vt.mul vu).mul vz).lower (by omega))
  have v2 := v1.pow 3
  rw [sub_pow_char,mul_pow,show (-q)^3 = -q by rw [pow_succ,neg_sq,hq,one_mul],
    show (z^2)^3 = z^6 by ring] at v2
  have v3 := ((vm.pow 3).lower (by omega : 6*x ≤ _)).powdiff ((vz.pow 6).scale (-q)) v2 1
  rw [show 1+1 = 2 by decide,show (m^3)^2=m^6 by ring,
    show (-q*z^6)^2=q^2*z^12 by ring,hq,one_mul] at v3
  have v5 := (vz.powdiff vt vz' 3).pow 3
  rw [sub_pow_char,show (z^(3+1))^3=z^12 by ring,show (t^(3+1))^3=t^12 by ring] at v5
  have w := (v3.mul vm).lower (by omega : 15*x+1 ≤ _)
  have w := w.add ((v5.mul vm).lower (by omega))
  have w := w.sub (((vt.pow 12).mul ((vt.mul vu).mul vz)).lower (by omega))
  have w := w.sub ((((vt.pow 12).mul (vu.pow 2)).scale q).lower (by omega))
  have h3 : (3:P) = 0 := by exact_mod_cast (CharP.cast_eq_zero P 3)
  convert w using 1
  rw [hm,hz]
  linear_combination -q*t^13*u*h3

private theorem mixed_approx (hp : 0 < x) (hh : 9*h = 14*x) (vt : Van x t) (vu : Van h u)
    (vz : Van x z) (vm : Van (2*x) m) (vj : Van (3*h) j) (hq : q^2 = 1)
    (hz : z = t+u) (hm : Van (3*x) (m-(-q)*z^2)) (hj : j = u^3+t^4*u) :
    Van (15*x+1) (q*m^5*j+t^10*u^3) := by
  have vz' : Van h (z-t) := by rw [hz,add_sub_cancel_left]; exact vu
  have w := (((fifth_approx vz vm hq hm).mul vj).scale q).lower (by omega : 15*x+1 ≤ _)
  have w := w.sub (((vz.powdiff vt vz' 9).mul vj).lower (by omega))
  have w := w.sub (((vt.pow 10).mul ((vt.pow 4).mul vu)).lower (by omega))
  convert w using 1
  rw [hj]
  linear_combination -(z^10*(u^3+t^4*u))*hq

private theorem opposite_approx (hp : 0 < x) (hh : 9*h = 14*x) (vt : Van x t) (vu : Van h u)
    (vz : Van x z) (vm : Van (2*x) m) (hq : q^2 = 1)
    (hz : z = t+u) (hm : m = t^3-t*u*z-q*z^2) (hj : j = u^3+t^4*u)
    (he : Van (16*x) (model m j q q - z^15)) :
    Van (15*x+1) (oppositePoly t u q) := by
  have vj : Van (3*h) j := by
    rw [hj]; exact (vu.pow 3).add (((vt.pow 4).mul vu).lower (by omega))
  have v1 := seventh_approx hp hh vt vu vz vm hq hz hm
  have v2 := mixed_approx hp hh vt vu vz vm vj hq hz (by rw [hm,hz]; exact open_approx vt vu (by omega) _) hj
  have vz' : Van h (z-t) := by rw [hz,add_sub_cancel_left]; exact vu
  have v3 : Van (15*x+1) (j^3-u^9) := by
    rw [hj,add_pow_char,show (u^3)^3=u^9 by ring,add_sub_cancel_left]
    exact ((((vt.pow 4).mul vu).pow 3)).lower (by omega)
  have v4 := ((vm.pow 3).mul (vj.pow 2)).lower (by omega : 15*x+1 ≤ _)
  have v5 := (vz.powdiff vt vz' 14).lower (by omega : 15*x+1 ≤ _)
  have h3 : (3:P) = 0 := by exact_mod_cast (CharP.cast_eq_zero P 3)
  have eq : (1:P)+1 = -1 := by linear_combination h3
  rw [model,← pow_two q,hq,eq,neg_one_mul,one_mul] at he
  have w := ((((he.lower (by omega : 15*x+1 ≤ _)).add v1).sub v2).sub v3).sub v4
  unfold oppositePoly
  convert w.add v5 using 1
  linear_combination t^15*h3

theorem opposite_prefix {v : List 𝔽} {p a : 𝔽} (e : Entry v p) (ha : a ≠ 0)
    (ht : tied (stem v p a p)) (hh : highStem (stem v p a p)) :
    Van (15*depth v+1) (oppositePoly (A v) (B v) (C p)) := by
  have h := e.opposite_ratio ha ht hh
  have va : Van (depth v) (A v) := (depth_first v).1
  have vb : Van (secondDepth v) (B v) := (second_first v).1
  have hp : (C p : P)^2 = 1 := by rw [← map_pow,unit_sq e.ne,map_one]
  have he := e.prefix_match ha e.ne ht hh
  exact opposite_approx (depth_pos v) h va vb (va.add (vb.lower (by omega)))
    (open_van va vb (by omega) _) hp rfl rfl rfl he

/-- The shorter 14+5/9 comparison follows by truncation. -/
theorem opposite_wide {v : List 𝔽} {p a : 𝔽} (e : Entry v p) (ha : a ≠ 0)
    (ht : tied (stem v p a p)) (hh : highStem (stem v p a p)) :
    Van (13*depth v+secondDepth v) (B v^9+C p*A v^14) := by
  have h := e.opposite_ratio ha ht hh
  have va : Van (depth v) (A v) := (depth_first v).1
  have vb : Van (secondDepth v) (B v) := (second_first v).1
  have v1 := (e.opposite_prefix ha ht hh).lower
    (by omega : 13*depth v+secondDepth v ≤ _)
  have v2 := v1.sub ((va.pow 15).lower (by omega))
  have v3 := v2.add (((va.pow 10).mul (vb.pow 3)).lower (by omega))
  have v4 := v3.add (((va.pow 13).scale (C p)).mul vb)
  rwa [oppositePoly,add_sub_cancel_right,sub_add_cancel,sub_add_cancel] at v4

end WittCarryAtlas.High16.Entry
