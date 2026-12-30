import WittCarryAtlas.High16.EntryRun

/-! The opening at the 4/3 boundary. The leading coefficient at degree 4x can vanish. -/
noncomputable section
namespace WittCarryAtlas.High16
open Polynomial Witt Entry
open Ternary hiding P Van
open Transport (P Van)
local notation "𝔽" => ZMod 3

structure Thirds (v : List 𝔽) : Prop where
  safe : Safe v
  unit : unitEnd v
  eq : 3*secondDepth v = 4*depth v

namespace Thirds

abbrev zeroA (v : List 𝔽) := A (v++[0])
abbrev zeroB (v : List 𝔽) := B (v++[0])
def delta (v : List 𝔽) := B v^3-C (secondSign v)*zeroA v^4
def tail (v : List 𝔽) (p : 𝔽) := B (opened v p)-C (p+secondSign v)*A (opened v p)^2

variable {v : List 𝔽} {p a b : 𝔽}

theorem zero (h : Thirds v) : Safe (v++[0]) ∧ depth (v++[0]) = depth v ∧
    3*depth v ≤ secondDepth (v++[0]) := by
  have := depth_pos v
  have := h.eq
  have := h.safe.second_zero_min h.unit
  refine ⟨safe_zero.mpr ⟨h.safe,fun e => by have := e.2.1; omega⟩,?_⟩
  rw [zero_unequal (w:=v) (by omega)]
  omega

theorem opening (h : Thirds v) (hp : p ≠ 0) :
    depth (opened v p) = 2*depth v ∧ 4*depth v ≤ secondDepth (opened v p) := by
  have hd := (depth_high h.zero.1.high_zero hp).1
  rw [h.zero.2.1] at hd
  have hq := (h.zero.1.scale_unit hp).2
  have h1 := (unit_scales (v++[0]) hp).2
  have h2 := (zero_scales v).1
  have := h.zero.2.1
  have := h.eq
  unfold opened
  omega

theorem first_zero (h : Thirds v) : HasOrder (zeroA v) (depth v) := by
  rw [← h.zero.2.1]; exact d_eq_natTrailingDegree _

theorem second_zero (h : Thirds v) : Van (3*depth v) (zeroB v) :=
  (ENat.coe_le_coe.mpr h.zero.2.2).trans (e_eq_natTrailingDegree _).ge

theorem unit_formula (h : Thirds v) (hp : p ≠ 0) :
    Van (6*depth v) (B (opened v p) - (B v^3+C p*zeroA v^4+zeroA v^5)) := by
  have hp' := depth_pos v
  have := h.eq
  have := h.unit.scales.2
  obtain ⟨_,ha,hb⟩ := h.zero
  have hc := h.safe.shift_aux (n:=6*depth v-1) (by omega) (by omega) (by omega) (by omega)
  rw [Nat.sub_add_cancel (by omega : 1 ≤ 6*depth v)] at hc
  have vx : Van (depth v) (zeroA v) := h.first_zero.ge
  have hv := h.second_zero
  have w := Transport.Van.sub hc ((vx.pow 7).lower (by omega))
  have w := w.sub (((vx.pow 8).scale (C p)).lower (by omega))
  have w := w.add ((((vx.pow 2).mul (hv.pow 2)).scale (C p)).lower (by omega))
  have w := w.sub (((vx.pow 4).mul hv).lower (by omega))
  rw [opened,B_append_sign _ (sq_eq_one_iff.mp (unit_sq hp))]
  unfold zeroA zeroB at *
  convert w using 1
  ring

theorem first_unit (v : List 𝔽) (hp : p ≠ 0) :
    A (opened v p) = zeroB v - C p * zeroA v^2 :=
  U_append_sign _ (sq_eq_one_iff.mp (unit_sq hp))

theorem delta_low (h : Thirds v) : Van (4*depth v+1) (delta v) := by
  have h1 := (second_first v).pow 3
  have h2 := ((depth_first (v++[0])).pow 4).scale (second_first v).2.2
  rw [h.eq] at h1
  have h4 := (show ∀ a : 𝔽, a ≠ 0 → a^4 = 1 by decide) _ (depth_first (v++[0])).2.2
  rw [h4,h.zero.2.1] at h2
  apply le_order_iff.mpr
  intro i hi
  rw [delta,coeff_sub,sub_eq_zero]
  rcases lt_or_eq_of_le (show i ≤ 4*depth v by omega) with hl|rfl
  · exact (le_order_iff.mp h1.1 i hl).trans (le_order_iff.mp h2.1 i hl).symm
  · rw [zeroA,h1.2.1,h2.2.1,show ∀ a : 𝔽, a^3 = a by decide,mul_one]

theorem tail_formula (h : Thirds v) (hp : p ≠ 0) :
    Van (6*depth v) (tail v p -
      (delta v+zeroA v^5-(1+C p*C (secondSign v))*zeroA v^2*zeroB v)) := by
  have hq : (C p:P)^2 = 1 := by rw [← map_pow,unit_sq hp,map_one]
  have h3 : (3:P) = 0 := by exact_mod_cast (CharP.cast_eq_zero P 3)
  have ht := (h.unit_formula hp).sub
    (((h.second_zero.pow 2).scale (C p+C (secondSign v))).lower (by omega))
  rw [tail,delta,first_unit _ hp,map_add]
  convert ht using 1
  linear_combination ((2*zeroB v*zeroA v^2)-(C p+C (secondSign v))*zeroA v^4)*hq +
    ((1+C p*C (secondSign v))*zeroA v^2*zeroB v)*h3

theorem tail_low (h : Thirds v) (hp : p ≠ 0) :
    Van (4*depth v+1) (tail v p) := by
  have hx : Van (depth v) (zeroA v) := h.first_zero.ge
  have := depth_pos v
  have ht := ((h.tail_formula hp).lower (by omega : 4*depth v+1 ≤ _)).add
    ((h.delta_low.add ((hx.pow 5).lower (by omega))).sub
      ((((hx.pow 2).scale (1+C p*C (secondSign v))).mul h.second_zero).lower (by omega)))
  rwa [sub_add_cancel] at ht

end Thirds
end WittCarryAtlas.High16
