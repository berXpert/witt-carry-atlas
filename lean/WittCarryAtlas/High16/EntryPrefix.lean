import WittCarryAtlas.High16.Contract

/-! The discrepancy after a zero and a unit, above the 4/3 boundary. -/
noncomputable section
namespace WittCarryAtlas.High16
open Polynomial Witt
open Ternary hiding P Van
open Transport (P Van)
local notation "𝔽" => ZMod 3

structure Entry (v : List 𝔽) (p : 𝔽) : Prop where
  safe : Safe v
  unit : unitEnd v
  above : 4*depth v < 3*secondDepth v
  ne : p ≠ 0

namespace Entry

abbrev opened (v : List 𝔽) (p : 𝔽) := v++[0]++[p]
abbrev stem (v : List 𝔽) (p a b : 𝔽) := opened v p++[a]++[b]

def residual (v : List 𝔽) (p : 𝔽) :=
  B (opened v p) - C p * A (opened v p)^2

variable {v : List 𝔽} {p a b : 𝔽}

theorem zero_depth (e : Entry v p) : depth (v++[0]) = depth v ∧
    3*depth v ≤ secondDepth (v++[0]) := by
  have := e.above
  have := e.safe.second_zero_min e.unit
  rw [zero_unequal (w:=v) (by omega)]
  omega

theorem zero_safe (e : Entry v p) : Safe (v++[0]) := by
  have h := e.above
  exact safe_zero.mpr ⟨e.safe,fun he => by have := he.2.1; omega⟩

theorem depth_open (e : Entry v p) : depth (opened v p) = 2*depth v := by
  have h := (depth_high e.zero_safe.high_zero e.ne).1
  rwa [e.zero_depth.1] at h

theorem zero_aux (e : Entry v p) :
    Van (6*depth v) (auxC (v++[0]) - B v^3) := by
  have h := e.above
  have q := e.unit.scales.2
  have hp := depth_pos v
  obtain ⟨ha,hb⟩ := e.zero_depth
  have hc := e.safe.shift_aux (n:=6*depth v-1) (by omega) (by omega) (by omega) (by omega)
  rwa [Nat.sub_add_cancel (by omega : 1 ≤ 6*depth v)] at hc

private theorem residual_poly {x h : ℕ} {t u z j r g q : P} (hh : 4*x < 3*h)
    (vt : Van x t) (vu : Van h u) (vz : Van x z) (vj : Van (3*x) j)
    (vr : Van (4*x) r) (vg : Van (6*x) (g-u^3)) (hq : q^2 = 1)
    (hz : z = t+u) (hj : j = r+t^3-t*u*z) :
    Van (6*x) ((g+q*z^4+z^5-z^7-q*z^8+q*z^2*j^2-z^4*j-q*(j-q*z^2)^2) -
      (u^3+t^4*u)) := by
  have h := vg.sub ((vz.pow 7).lower (by omega))
  have h := h.sub (((vz.pow 8).scale q).lower (by omega))
  have h := h.add ((((vz.pow 2).mul (vj.pow 2)).scale q).lower (by omega))
  have h := h.sub (((vz.pow 4).mul vj).lower (by omega))
  have h := h.sub (((vj.pow 2).scale q).lower (by omega))
  have h := h.add (((vz.pow 2).mul (vu.pow 3)).lower (by omega))
  have h := h.sub (((vz.pow 2).mul vr).lower (by omega))
  have h := h.add ((vt.mul (vu.pow 4)).lower (by omega))
  have he : q*(j-q*z^2)^2 = q*j^2 + j*z^2 + q*z^4 := by
    have h3 : (3 : P) = 0 := by exact_mod_cast (CharP.cast_eq_zero P 3)
    linear_combination (q*z^4-2*j*z^2)*hq - j*z^2*h3
  have hc : z^3 = t^3+u^3 := by rw [hz,add_pow_char]
  convert h using 1
  rw [he,hj]
  linear_combination (z^2+t*u)*hc

theorem residual_bound (e : Entry v p) :
    Van (6*depth v) (residual v p - (B v^3 + A v^4*B v)) := by
  have hh := e.above
  have hp := e.unit.scales.1
  have hs : IsSign p := sq_eq_one_iff.mp (unit_sq e.ne)
  have hq : (C p : P)^2 = 1 := by rw [← map_pow,unit_sq e.ne,map_one]
  have hr : Van (4*depth v) (discrepancy v) :=
    e.safe.aux_window e.unit (by omega) (by omega)
  have hx : A (v++[0]) = A v + B v := U_append_zero v
  have hz : Van (depth v) (A (v++[0])) := by
    rw [← e.zero_depth.1]; exact (d_eq_natTrailingDegree _).ge
  have hj : Van (3*depth v) (B (v++[0])) :=
    (ENat.coe_le_coe.mpr e.zero_depth.2).trans (e_eq_natTrailingDegree _).ge
  have he : B (v++[0]) = discrepancy v + A v^3 - A v*B v*A (v++[0]) := by
    rw [discrepancy,sub_add_cancel,hx,B_append_zero]
  rw [residual,opened,B_append_sign _ hs,show A (v++[0]++[p]) = _ from U_append_sign _ hs]
  exact residual_poly hh (depth_first v).1 (second_first v).1 hz hj hr e.zero_aux hq hx he

end Entry
end WittCarryAtlas.High16
