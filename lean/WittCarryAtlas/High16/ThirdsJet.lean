import WittCarryAtlas.High16.ThirdsEqual

/-! Opposite final signs can be compared using two scalar coefficients. -/
noncomputable section
namespace WittCarryAtlas.High16.Thirds
open Polynomial Witt Entry
open Ternary hiding P Van
open Transport (P Van)
local notation "𝔽" => ZMod 3
variable {v : List 𝔽} {p a b : 𝔽} {r : ℕ}

def gap (v : List 𝔽) := zeroA v^3-zeroB v

theorem gap_order (h : Thirds v) (hr : depth v = 3*r) : HasOrder (gap v) (10*r) := by
  have := depth_pos v
  have := h.eq
  have := h.unit.scales.1
  have ha : Van (4*depth v) (auxC v-A v^3) := h.safe.aux_window h.unit (by omega) (by omega)
  have vb : Van (secondDepth v) (B v) := (second_first v).1
  have ht := ((vb.pow 3).lower (by omega : 10*r+1 ≤ _)).sub (ha.lower (by omega))
  have he := ((depth_first v).order.mul (second_first v).order).mul h.first_zero
  rw [show depth v+secondDepth v+depth v = 10*r by omega] at he
  have hy := Transport.exact_add he ht
  unfold gap zeroA zeroB
  unfold zeroA at hy
  rw [show A (v++[0]) = _ from U_append_zero v,B_append_zero,add_pow_char]
  rw [show A (v++[0]) = _ from U_append_zero v] at hy
  convert hy using 1
  ring

def jet (z w d l t u : P) :=
  d^3+l*z^14-l*z^6*d^2+t*z^10*d+(u-u*t-1)*z^15+(u+t*(1+u))*z^12*w

variable {m j z d l q t u w : P}

private theorem approximations (vz : Van (3*r) z) (vw : Van (10*r) w)
    (vm : Van (6*r) m) (hq : q^2 = 1) (hm : m = z^3-w-q*z^2) :
    Van (27*r) (m^3+q*z^6) ∧ Van (33*r) (m^5+q*z^10) ∧
    Van (47*r) (m^7+q*z^14-z^15+z^12*w) := by
  have h : Van (3*(3*r)) (m-(-q)*z^2) := by
    rw [hm,neg_mul,sub_neg_eq_add,sub_add_cancel]
    exact (vz.pow 3).sub (vw.lower (by omega))
  have h3 := (h.pow 3).lower (by omega : 27*r ≤ _)
  rw [sub_pow_char,show (-q*z^2)^3 = -(q^2*q*z^6) by ring,hq,one_mul,sub_neg_eq_add] at h3
  refine ⟨h3,?_,?_⟩
  · exact (fifth_approx vz (vm.lower (by omega)) hq h).lower (by omega)
  · have h6 := h3.mul (((vm.pow 3).lower (by omega : 18*r ≤ _)).sub
      (((vz.pow 6).scale q).lower (by omega)))
    rw [show (m^3+q*z^6)*(m^3-q*z^6)=m^6-q^2*z^12 by ring,hq,one_mul] at h6
    convert (h6.mul vm).lower (by omega : 47*r ≤ _) using 1
    linear_combination z^12*hm

private theorem jet_bound (vz : Van (3*r) z) (vw : Van (10*r) w)
    (vm : Van (6*r) m) (vd : Van (14*r) d) (vj : Van (14*r) j)
    (hq : q^2 = 1) (hu : u^3 = u) (hm : m = z^3-w-q*z^2)
    (hj : Van (18*r) (j-(d-u*z^5+(1+u)*z^2*w)))
    (he : Van (48*r) (j^3-q*l*m^7-q*t*m^5*j+q*l*m^3*j^2-z^15)) (hl : q*l = u) :
    Van (47*r) (jet z w d l t u) := by
  obtain ⟨h3,h5,h7⟩ := approximations vz vw vm hq hm
  have hj' := (hj.lower (by omega : 16*r ≤ _)).add
    ((((vz.pow 2).mul vw).scale (1+u)).lower (by omega))
  rw [mul_assoc (1+u),← sub_sub,sub_add_cancel] at hj'
  have hj3 := (hj'.pow 3).lower (by omega : 47*r ≤ _)
  rw [sub_pow_char,sub_pow_char,mul_pow,hu] at hj3
  have hjd := (hj'.lower (by omega : 15*r ≤ _)).sub (((vz.pow 5).scale u).lower (by omega))
  rw [sub_sub_eq_add_sub,add_sub_right_comm,add_sub_cancel_right] at hjd
  have h := ((he.lower (by omega : 47*r ≤ _)).sub hj3).add (h7.scale (q*l))
  have h := h.add (((h5.mul vj).scale (q*t)).lower (by omega))
  have h := h.sub ((((vz.pow 10).mul hj).scale (q^2*t)).lower (by omega))
  have h := h.sub (((h3.mul (vj.pow 2)).scale (q*l)).lower (by omega))
  have h := h.add ((((vz.pow 6).mul (vj.powdiff vd hjd 1)).scale (q^2*l)).lower (by omega))
  have hchar : (3:P) = 0 := by exact_mod_cast (CharP.cast_eq_zero P 3)
  unfold jet
  convert h using 1
  linear_combination -(l*z^14+t*z^10*d-t*u*z^15+t*(1+u)*z^12*w-l*z^6*d^2)*hq +
    (z^15-z^12*w)*hl + z^15*u*hchar

theorem Case.opposite_jet (w : Case v p a b) (hh : highStem (stem v p a b))
    (hr : depth v = 3*r) (hne : b ≠ a) :
    Van (47*r) (jet (zeroA v) (gap v) (delta v) (C (secondSign v))
      (C (p*a)) (C (p*secondSign v))) := by
  have vm : Van (6*r) (A (opened v p)) := by
    rw [show 6*r = depth (opened v p) by rw [(w.base.opening w.hp).1]; omega]
    exact (depth_first _).1
  have hd := w.delta_bound hh hr
  have vj := ((w.base.tail_close w.hp).lower (by omega : 14*r ≤ _)).add hd
  rw [sub_add_cancel] at vj
  have vz : Van (3*r) (zeroA v) := hr ▸ w.base.first_zero.ge
  apply jet_bound vz (w.base.gap_order hr).ge vm hd vj (q:=C p)
  · rw [← map_pow,unit_sq w.hp,map_one]
  · rw [← map_pow,show ∀ x : 𝔽, x^3 = x by decide]
  · rw [gap,sub_sub_cancel,first_unit _ w.hp]
  · have h := (w.base.tail_formula w.hp).lower (by omega : 18*r ≤ _)
    rw [gap,map_mul]
    convert h using 1; ring
  · have hx := (w.test hh).lower (by omega : 48*r ≤ _)
    have h1 : sign v p a*(a-b) = -(p*secondSign v) :=
      (show ∀ a b c : 𝔽, a ≠ 0 → b ≠ 0 → b ≠ a → c*(a-b) = -(c*a) by decide)
      _ _ _ w.ha w.hb hne |>.trans (congrArg Neg.neg w.sign_prod)
    have h2 : b = -(p*(p*a)) :=
      (show ∀ p a b : 𝔽, p ≠ 0 → a ≠ 0 → b ≠ 0 → b ≠ a → b = -(p*(p*a)) by decide)
        _ _ _ w.hp w.ha w.hb hne
    have h3 : b*sign v p a = -(p*secondSign v) := by
      rw [← w.sign_prod,h2,← mul_assoc,← pow_two,unit_sq w.hp,one_mul,neg_mul,mul_comm]
    rw [response,← map_sub,← map_mul,h1,map_neg,← map_mul (C : 𝔽 →+* P) b (sign v p a),
      h3,map_neg,h2,map_neg,map_mul,map_mul (C : 𝔽 →+* P) p (p*a)] at hx
    convert hx using 1; ring
  · exact (map_mul _ _ _).symm

end WittCarryAtlas.High16.Thirds
