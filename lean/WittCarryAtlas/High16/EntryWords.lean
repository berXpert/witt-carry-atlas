import WittCarryAtlas.High16.EntrySigns
import WittCarryAtlas.High16.EntryResponse

/-! Supply the opening model from the Witt coordinates at v, v0, v0p and v0pa. -/
noncomputable section
namespace WittCarryAtlas.High16.Entry
open Polynomial Witt
open Ternary hiding P Van
open Transport (P Van block_defect_at win)
local notation "𝔽" => ZMod 3
variable {v : List 𝔽} {p a b : 𝔽}

theorem open_aux (e : Entry v p) :
    Van (10*depth v) (auxC (opened v p)-A (opened v p)^3) := by
  have hp := depth_pos v
  have hh := e.above
  have h2 : 10*depth v ≤ win v 2 := by
    obtain ⟨_,_,hm,_,_,h,_⟩ := scales (clear_of_safe e.safe)
    cases hm with
    | unit _ => omega
    | clean hn _ | even hn _ | odd hn _ => exact (hn e.unit).elim
  let n := 10*depth v-1
  have h := block_defect_at v p (d:=depth v) (h:=secondDepth v) (N:=n)
    (sq_eq_one_iff.mp (unit_sq e.ne)) (by unfold n; omega) (d_eq_natTrailingDegree v)
    (second_first v).1 (by omega) (by unfold n; omega) (by unfold n; omega)
  rw [show v++[0,p] = opened v p by simp [opened]] at h
  have hd := e.depth_open
  have he := e.open_sign.1
  unfold tied at he
  have hc := ghost_two_C_of_van (opened v p) (N:=n) (depth_first _).1 (second_first _).1
    (by unfold n; omega) (by unfold n; omega)
  have hv := (hc.sub (Through.expand_low (Through.start _ _))).unique h
  rw [show n+1 = 10*depth v by unfold n; omega] at hv
  have vx : Van (depth v) (A (v++[0])) := e.zero_depth.1 ▸ (depth_first _).1
  have htail := ((vx.pow 10).scale (C p)).add ((vx.pow 11).lower (by omega))
  have hh := Transport.Van.add hv htail
  rwa [sub_add_cancel] at hh

theorem delayed_formula (e : Entry v p) (ha : a ≠ 0) (hb : b ≠ 0)
    (ht : tied (stem v p a b)) :
    Van (16*depth v) (delayedChild (stem v p a b) -
      model (A (opened v p)) (residual v p) (C p) (C b)) := by
  obtain ⟨hm,hn,hq⟩ := e.stem_depths ha hb ht
  obtain ⟨ha',hs⟩ := e.forced_signs ha hb ht
  have hp := e.depth_open
  have hq' : secondDepth (opened v p) = 4*depth v := by
    rw [e.open_sign.1,hp]; omega
  have h3 : (3 : P) = 0 := by exact_mod_cast (CharP.cast_eq_zero P 3)
  have hN : A (opened v p++[a]) = residual v p - C p*A (opened v p)^2 := by
    rw [show A (opened v p++[a]) = _ from U_append_sign _ (sq_eq_one_iff.mp (unit_sq ha)),
      ha',map_neg,residual]
    linear_combination (C p*A (opened v p)^2)*h3
  have vm : Van (2*depth v) (A (opened v p)) := hp ▸ (depth_first _).1
  have vn : Van (4*depth v) (A (opened v p++[a])) := hn ▸ (depth_first _).1
  apply delayed_model (s:=A (stem v p a b)) (by rw [← map_pow,unit_sq e.ne,map_one]) hN vm vn
  · have h := next_response ha hp hq' e.open_aux
    rw [show C a = -C p by rw [ha',map_neg],neg_mul,← sub_eq_add_neg] at h
    rw [show A (stem v p a b) = _ from U_append_sign _ (sq_eq_one_iff.mp (unit_sq hb)),
      ← sub_sub,sub_sub_sub_cancel_right]
    exact h
  · have hu : unitEnd (opened v p++[a]) := ⟨_,a,ha,rfl⟩
    have hsafe : Safe (opened v p++[a]) := (e.zero_safe.unit e.ne).unit ha
    have hscale := hu.scales.1
    have hx : Van (16*depth v) (B (stem v p a b) - A (opened v p++[a])^3) :=
      hsafe.unit_cube hu hb (by omega) (by omega) (by omega)
    rw [delayedChild,show A (stem v p a b++[trigger (stem v p a b)]) = _
      from U_append_sign _ (sq_eq_one_iff.mp (unit_sq ht.trigger_ne)),hs,map_neg,neg_mul,
      sub_neg_eq_add,add_sub_add_right_eq_sub]
    exact hx

end WittCarryAtlas.High16.Entry

/-! No other ratio above 4/3 can meet the short delayed-order test. -/
noncomputable section
namespace WittCarryAtlas.High16.Entry
open Polynomial Witt
open Ternary hiding P Van
open Transport (P Van)
local notation "𝔽" => ZMod 3
variable {v : List 𝔽} {p a b : 𝔽}

theorem exact_delay (e : Entry v p) (ha : a ≠ 0) (hb : b ≠ 0)
    (ht : tied (stem v p a b)) (hh : highStem (stem v p a b)) :
    HasOrder (delayedChild (stem v p a b)) (15*depth v) := by
  have hs := ((e.zero_safe.unit e.ne).unit ha).unit hb
  have hd := short_high hs (no_unit_zero v) e.ne ha hb ht hh
  have hm := (e.stem_depths ha hb ht).1
  change 2*delay (stem v p a b) = 5*depth (stem v p a b) at hd
  rw [show 15*depth v = delay (stem v p a b) by omega]
  exact d_eq_natTrailingDegree _

theorem residual_cube (e : Entry v p) :
    Van (16*depth v) (residual v p^3-B v^9) := by
  have va : Van (depth v) (A v) := (depth_first v).1
  have vb : Van (secondDepth v) (B v) := (second_first v).1
  have h := e.above
  let n := min (6*depth v) (4*depth v+secondDepth v)
  have hu := (e.residual_bound.lower (by unfold n; omega : n ≤ _)).add
    (((va.pow 4).mul vb).lower (by unfold n; omega))
  rw [← sub_sub,sub_add_cancel] at hu
  rw [show B v^9 = (B v^3)^3 by ring,← sub_pow_char]
  exact (hu.pow 3).lower (by unfold n; omega)

private theorem partial_model {x h : ℕ} {s m j u q b : P}
    (hh : 4*x < 3*h) (vm : Van (2*x) m) (vj : Van (min (3*h) (6*x)) j)
    (hc : Van (16*x) (j^3-u^9)) (he : Van (16*x) (s-model m j q b)) :
    Van (min (16*x) (10*x+3*h)) (s-(u^9+(1+q*b)*m^7)) := by
  have hv := (he.add hc).lower (by omega : min (16*x) (10*x+3*h) ≤ _)
  have hv := hv.add ((((vm.pow 5).mul vj).scale b).lower (by omega))
  have hv := hv.add ((((vm.pow 3).mul (vj.pow 2)).scale (b*q)).lower (by omega))
  unfold model at hv
  convert hv using 1
  ring

theorem same_ratio (e : Entry v p) (ha : a ≠ 0) (ht : tied (stem v p a (-p)))
    (hh : highStem (stem v p a (-p))) : 3*secondDepth v = 5*depth v := by
  have hb := neg_ne_zero.mpr e.ne
  have he := e.exact_delay ha hb ht hh
  have hd := e.delayed_formula ha hb ht
  have vm : Van (2*depth v) (A (opened v p)) := e.depth_open ▸ (depth_first _).1
  have hv := partial_model e.above vm e.residual_low e.residual_cube hd
  rw [map_neg,mul_neg,← pow_two,← map_pow,unit_sq e.ne,map_one,add_neg_cancel,zero_mul,add_zero] at hv
  have hu := ((second_first v).pow 9).order
  by_contra hn
  have hp := depth_pos v
  have hx := he.sub_of_ne hu (by omega)
  have := ENat.coe_le_coe.mp (hv.trans hx.le)
  omega

theorem opposite_ratio (e : Entry v p) (ha : a ≠ 0) (ht : tied (stem v p a p))
    (hh : highStem (stem v p a p)) : 9*secondDepth v = 14*depth v := by
  have he := e.exact_delay ha e.ne ht hh
  have hd := e.delayed_formula ha e.ne ht
  have vm : Van (2*depth v) (A (opened v p)) := e.depth_open ▸ (depth_first _).1
  have hv := partial_model e.above vm e.residual_low e.residual_cube hd
  have eq : (1:P)+1 = -1 := by
    have h3 : (3 : P) = 0 := by exact_mod_cast (CharP.cast_eq_zero P 3)
    linear_combination h3
  rw [← pow_two,← map_pow,unit_sq e.ne,map_one,eq,neg_one_mul,← sub_eq_add_neg] at hv
  have hp := depth_pos v
  have hh := e.above
  have vs : Van (15*depth v) (delayedChild (stem v p a p)) := he.ge
  have ht := (vs.lower (by omega : 14*depth v+1 ≤ _)).sub (hv.lower (by omega))
  rw [sub_sub_cancel] at ht
  have hu := ((second_first v).pow 9).order
  have hm := ((depth_first (opened v p)).pow 7).order
  rw [e.depth_open] at hm
  by_contra hn
  have hx := hu.sub_of_ne hm (by omega)
  have := ENat.coe_le_coe.mp (ht.trans hx.le)
  omega

end WittCarryAtlas.High16.Entry
