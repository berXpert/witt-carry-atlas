import WittCarryAtlas.High16.ThirdsWords

/-! Delayed comparison allowing either opening sign, including an untied opening. -/
noncomputable section
namespace WittCarryAtlas.High16.Thirds
open Polynomial Witt Entry
open Ternary hiding P Van
open Transport (P Van)
local notation "𝔽" => ZMod 3
variable {v : List 𝔽} {p a b : 𝔽}

def response (m j a b c : P) :=
  j^3+c*(a-b)*m^7+b*m^5*j-b*c*m^3*j^2

private theorem identity {m j n a b c : P} (hc : c^2 = 1) (hn : n = j+c*m^2) :
    response m j a b c = n^3-c*(m^6-m^3*(a*m^4-b*n^2)) := by
  have h3 : (3 : P) = 0 := by exact_mod_cast (CharP.cast_eq_zero P 3)
  have hn3 : n^3 = j^3+c*m^6 := by
    rw [hn,add_pow_char,mul_pow,show c^3 = c by rw [pow_succ,hc,one_mul]]
    ring
  have hn2 : n^2 = j^2-c*m^2*j+m^4 := by
    rw [hn]
    linear_combination m^4*hc + c*m^2*j*h3
  rw [response,hn3,hn2]
  linear_combination -b*m^5*j*hc

theorem comparison {x : ℕ} {m j n a b c s e : P} (hc : c^2 = 1) (hn : n = j+c*m^2)
    (vm : Van (2*x) m) (vn : Van (4*x) n) (vs : Van (6*x) s)
    (hs : Van (10*x) (s-(m^3+(a*m^4-b*n^2)))) (he : Van (16*x) (e-(n^3-c*s^2))) :
    Van (16*x) (e-response m j a b c) := by
  let l := a*m^4-b*n^2
  have vl : Van (8*x) l :=
    (((vm.pow 4).scale a).lower (by omega)).sub (((vn.pow 2).scale b).lower (by omega))
  have vy : Van (6*x) (m^3+l) := ((vm.pow 3).lower (by omega)).add (vl.lower (by omega))
  have h := ((vs.powdiff vy hs 1).lower (by omega : 16*x ≤ _)).add
    ((vl.pow 2).lower (by omega))
  rw [identity hc hn]
  have h3 : (3 : P) = 0 := by exact_mod_cast (CharP.cast_eq_zero P 3)
  convert he.sub (h.scale c) using 1
  unfold l
  linear_combination -c*m^3*(a*m^4-b*n^2)*h3

theorem Case.delayed (w : Case v p a b) :
    Van (16*depth v) (delayedChild (stem v p a b) -
      response (A (opened v p)) (tail v p) (C a) (C b) (C (sign v p a))) := by
  obtain ⟨hm,hn,hq⟩ := w.orders
  obtain ⟨hd,he⟩ := w.base.opening w.hp
  have hN : A (opened v p++[a]) = tail v p + C (sign v p a)*A (opened v p)^2 := by
    rw [show A (opened v p++[a]) = _ from U_append_sign _ (sq_eq_one_iff.mp (unit_sq w.ha)),
      tail,sign,map_sub]
    ring
  have vm : Van (2*depth v) (A (opened v p)) := hd ▸ (depth_first _).1
  have vn : Van (4*depth v) (A (opened v p++[a])) := hn ▸ (depth_first _).1
  have vs : Van (6*depth v) (A (stem v p a b)) := hm ▸ (depth_first _).1
  apply comparison (by rw [← map_pow,unit_sq w.sign_ne,map_one]) hN vm vn vs
  · have h := next_response_of_le w.ha hd he (w.base.open_aux w.hp)
    rw [show A (stem v p a b) = _ from U_append_sign _ (sq_eq_one_iff.mp (unit_sq w.hb)),
      ← add_sub_assoc,sub_sub_sub_cancel_right]
    exact h
  · have hu : unitEnd (opened v p++[a]) := ⟨_,a,w.ha,rfl⟩
    have hsafe : Safe (opened v p++[a]) := (w.base.zero.1.unit w.hp).unit w.ha
    have hscale := hu.scales.1
    have hx : Van (16*depth v) (B (stem v p a b) - A (opened v p++[a])^3) :=
      hsafe.unit_cube hu w.hb (by omega) (by omega) (by omega)
    rw [delayedChild,show A (stem v p a b++[trigger (stem v p a b)]) = _
      from U_append_sign _ (sq_eq_one_iff.mp (unit_sq w.tie.trigger_ne)),w.trigger_eq,
      sub_sub_sub_cancel_right]
    exact hx

theorem Case.square (w : Case v p a b) :
    Van (14*depth v) (A (stem v p a b)^2-A (v++[0])^12) := by
  obtain ⟨hm,hn,_⟩ := w.orders
  obtain ⟨hd,he⟩ := w.base.opening w.hp
  have ha := w.ha
  have hb := w.hb
  have hu : unitEnd (opened v p) := ⟨_,p,w.hp,rfl⟩
  have hz : Safe (opened v p) := w.base.zero.1.unit w.hp
  have hscale := hu.scales.1
  have hB : Van (8*depth v) (B (opened v p++[a])-A (opened v p)^3) :=
    hz.unit_cube hu ha (by omega) (by omega) (by omega)
  have vn : Van (4*depth v) (A (opened v p++[a])) := hn ▸ (depth_first _).1
  have hS : Van (8*depth v) (A (stem v p a b)-A (opened v p)^3) := by
    rw [show A (stem v p a b) = _ from U_append_sign _ (sq_eq_one_iff.mp (unit_sq hb)),
      sub_right_comm]
    exact hB.sub (((vn.pow 2).scale _).lower (by omega))
  have hM : Van (3*depth v) (A (opened v p)-C (-p)*A (v++[0])^2) := by
    rw [show A (opened v p) = _ from U_append_sign _ (sq_eq_one_iff.mp (unit_sq w.hp)),
      map_neg,neg_mul,sub_neg_eq_add,sub_add_cancel]
    exact (ENat.coe_le_coe.mpr w.base.zero.2.2).trans (e_eq_natTrailingDegree _).ge
  have hv := hS.add ((hM.pow 3).lower (by omega))
  rw [sub_pow_char,sub_add_sub_cancel] at hv
  have vs : Van (6*depth v) (A (stem v p a b)) := hm ▸ (depth_first _).1
  have vy : Van (6*depth v) ((C (-p)*A (v++[0])^2)^3) := by
    have h := vs.sub (hv.lower (by omega))
    rwa [sub_sub_cancel] at h
  have h := (vs.powdiff vy hv 1).lower (by omega : 14*depth v ≤ _)
  rw [show 1+1 = 2 by decide,show ((C (-p)*A (v++[0])^2)^3)^2 =
    ((C (-p) : P)^2)^3*A (v++[0])^12 by ring,← map_pow,neg_sq,unit_sq w.hp,
    map_one,one_pow,one_mul] at h
  exact h

theorem Case.test (w : Case v p a b) (hh : highStem (stem v p a b)) :
    Van (16*depth v) (response (A (opened v p)) (tail v p) (C a) (C b) (C (sign v p a)) -
      zeroA v^15) := by
  have hm := w.orders.1
  have hd := short_high w.safe (no_unit_zero v) w.hp w.ha w.hb w.tie hh
  change 2*delay (stem v p a b) = 5*depth (stem v p a b) at hd
  have he : Van (15*depth v) (delayedChild (stem v p a b)) := by
    rw [show 15*depth v = delay (stem v p a b) by omega]
    exact (depth_first _).1
  have h : Van (5*depth (stem v p a b))
      (A (stem v p a b)^2*delayedChild (stem v p a b)-A (v++[0])^27) :=
    short_match w.safe (no_unit_zero v) w.hp w.ha w.hb w.tie hh
  have H := (h.lower (by omega : 28*depth v ≤ _)).sub
    ((w.square.mul he).lower (by omega))
  rw [sub_mul,sub_sub_sub_cancel_left,show A (v++[0])^27 = A (v++[0])^12*A (v++[0])^15 by ring,
    ← mul_sub] at H
  have hx := ((depth_first (v++[0])).pow 12).order
  rw [w.base.zero.2.1] at hx
  have hv := cancel_order (n:=16*depth v) hx (H.lower (by omega))
  have ht := hv.sub w.delayed
  rwa [sub_sub_sub_cancel_left] at ht

end WittCarryAtlas.High16.Thirds
