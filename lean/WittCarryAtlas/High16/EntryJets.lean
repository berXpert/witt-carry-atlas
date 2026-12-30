import WittCarryAtlas.High16.EntryWords

/-! Recover the first 16x coefficients of the delayed child from the two prefix polynomials. -/
noncomputable section
namespace WittCarryAtlas.High16.Entry
open Polynomial Witt
open Ternary hiding P Van
open Transport (P Van)
local notation "𝔽" => ZMod 3
variable {v : List 𝔽} {p a b : 𝔽}

def openPoly (t u q : P) := t^3-t*u*(t+u)-q*(t+u)^2
def residualPoly (t u : P) := u^3+t^4*u
def entryPoly (t u q b : P) := model (openPoly t u q) (residualPoly t u) q b - (t+u)^15

theorem open_bound (e : Entry v p) :
    Van (4*depth v) (A (opened v p)-openPoly (A v) (B v) (C p)) := by
  have hh := e.above
  have hp := e.unit.scales.1
  have hr : Van (4*depth v) (auxC v - A v^3) :=
    e.safe.aux_window e.unit (by omega) (by omega)
  rw [openPoly,show A (opened v p) = _ from U_append_sign _ (sq_eq_one_iff.mp (unit_sq e.ne)),
    show A (v++[0]) = _ from U_append_zero v,B_append_zero,sub_sub_sub_cancel_right,
    sub_sub_sub_cancel_right]
  exact hr

private theorem model_congr {m m' j j' q b : P} {x : ℕ} (vm : Van (2*x) m)
    (vj : Van (4*x) j) (hm : Van (4*x) (m-m')) (hj : Van (6*x) (j-j')) :
    Van (16*x) (model m j q b - model m' j' q b) := by
  have vm' : Van (2*x) m' := by
    have h := vm.sub (hm.lower (by omega))
    rwa [sub_sub_cancel] at h
  have vj' : Van (4*x) j' := by
    have h := vj.sub (hj.lower (by omega))
    rwa [sub_sub_cancel] at h
  have h : Van (16*x) (j^3-j'^3) := by
    rw [← sub_pow_char]; exact (hj.pow 3).lower (by omega)
  have h := h.add (((vm.powdiff vm' hm 6).scale (1+q*b)).lower (by omega))
  have h := h.add ((((vm.powdiff vm' hm 4).mul vj).scale b).lower (by omega))
  have h := h.add ((((vm'.pow 5).mul hj).scale b).lower (by omega))
  have h := h.add ((((vm.powdiff vm' hm 2).mul (vj.pow 2)).scale (b*q)).lower (by omega))
  have h := h.add ((((vm'.pow 3).mul (vj.powdiff vj' hj 1)).scale (b*q)).lower (by omega))
  unfold model
  convert h using 1
  ring

theorem prefix_model (e : Entry v p) (ha : a ≠ 0) (hb : b ≠ 0)
    (ht : tied (stem v p a b)) :
    Van (16*depth v) (delayedChild (stem v p a b) -
      model (openPoly (A v) (B v) (C p)) (residualPoly (A v) (B v)) (C p) (C b)) := by
  have vm : Van (2*depth v) (A (opened v p)) := e.depth_open ▸ (depth_first _).1
  have hh := e.above
  have h := model_congr (q:=C p) (b:=C b) vm (e.residual_low.lower (by omega))
    e.open_bound e.residual_bound
  have hv := (e.delayed_formula ha hb ht).add h
  rwa [sub_add_sub_cancel] at hv

theorem square_approx (e : Entry v p) (ha : a ≠ 0) (hb : b ≠ 0)
    (ht : tied (stem v p a b)) :
    Van (14*depth v) (A (stem v p a b)^2-A (v++[0])^12) := by
  obtain ⟨hm,hn,_⟩ := e.stem_depths ha hb ht
  have hd := e.depth_open
  have he := e.open_sign.1
  unfold tied at he
  have hu : unitEnd (opened v p) := ⟨_,p,e.ne,rfl⟩
  have hz : Safe (opened v p) := e.zero_safe.unit e.ne
  have hscale := hu.scales.1
  have hB : Van (8*depth v) (B (opened v p++[a])-A (opened v p)^3) :=
    hz.unit_cube hu ha (by omega) (by omega) (by omega)
  have vn : Van (4*depth v) (A (opened v p++[a])) := hn ▸ (depth_first _).1
  have hS : Van (8*depth v) (A (stem v p a b)-A (opened v p)^3) := by
    rw [show A (stem v p a b) = _ from U_append_sign _ (sq_eq_one_iff.mp (unit_sq hb)),
      sub_right_comm]
    exact hB.sub (((vn.pow 2).scale _).lower (by omega))
  have hM : Van (3*depth v) (A (opened v p)-C (-p)*A (v++[0])^2) := by
    rw [show A (opened v p) = _ from U_append_sign _ (sq_eq_one_iff.mp (unit_sq e.ne)),
      map_neg,neg_mul,sub_neg_eq_add,sub_add_cancel]
    exact (ENat.coe_le_coe.mpr e.zero_depth.2).trans (e_eq_natTrailingDegree _).ge
  have hv := hS.add ((hM.pow 3).lower (by omega))
  rw [sub_pow_char,sub_add_sub_cancel] at hv
  have vs : Van (6*depth v) (A (stem v p a b)) := hm ▸ (depth_first _).1
  have vy : Van (6*depth v) ((C (-p)*A (v++[0])^2)^3) := by
    have h := vs.sub (hv.lower (by omega))
    rwa [sub_sub_cancel] at h
  have h := (vs.powdiff vy hv 1).lower (by omega : 14*depth v ≤ _)
  rw [show 1+1 = 2 by decide,show ((C (-p)*A (v++[0])^2)^3)^2 =
    ((C (-p) : P)^2)^3*A (v++[0])^12 by ring,← map_pow,neg_sq,unit_sq e.ne,
    map_one,one_pow,one_mul] at h
  exact h

theorem prefix_match (e : Entry v p) (ha : a ≠ 0) (hb : b ≠ 0)
    (ht : tied (stem v p a b)) (hh : highStem (stem v p a b)) :
    Van (16*depth v) (entryPoly (A v) (B v) (C p) (C b)) := by
  have hs : Safe (stem v p a b) := ((e.zero_safe.unit e.ne).unit ha).unit hb
  have h : Van (5*depth (stem v p a b))
      (A (stem v p a b)^2*delayedChild (stem v p a b)-A (v++[0])^27) :=
    short_match hs (no_unit_zero v) e.ne ha hb ht hh
  have he : Van (15*depth v) (delayedChild (stem v p a b)) := (e.exact_delay ha hb ht hh).ge
  have hm := (e.stem_depths ha hb ht).1
  have H := (h.lower (by omega : 28*depth v ≤ _)).sub
    (((e.square_approx ha hb ht).mul he).lower (by omega))
  rw [sub_mul,sub_sub_sub_cancel_left,show A (v++[0])^27 = A (v++[0])^12*A (v++[0])^15 by ring,
    ← mul_sub] at H
  have hx := ((depth_first (v++[0])).pow 12).order
  rw [e.zero_depth.1] at hx
  have hv := cancel_order (n:=16*depth v) hx (H.lower (by omega))
  have ht' := hv.sub (e.prefix_model ha hb ht)
  rw [sub_sub_sub_cancel_left,show A (v++[0]) = _ from U_append_zero v] at ht'
  exact ht'

end WittCarryAtlas.High16.Entry
