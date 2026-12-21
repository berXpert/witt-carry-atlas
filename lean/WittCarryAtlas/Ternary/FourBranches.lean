import WittCarryAtlas.Ternary.CrossingWindow
import WittCarryAtlas.Ternary.UnitResponse

/-! # The four continuations, including the quadratic term of the fifth power -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v i : 𝔽} {s n h : ℕ}
variable {j m k : ℕ}

abbrev unitPair (w : List 𝔽) (i c : 𝔽) := w++[i]++[c]

theorem Crossing.pair (hw : Crossing w) (hi : i ≠ 0) (hc : c ≠ 0) :
    Crossing (unitPair w i c) ∧ depth (unitPair w i c) = 3*depth w ∧
    secondDepth (unitPair w i c) = 5*depth w ∧ lowSign (unitPair w i c) = lowSign w ∧
    secondSign (unitPair w i c) = secondSign w := by
  obtain ⟨ht,hx,hy,ha,hb⟩ := hw.2.1.regular.band_step hw.trap.2 hi
  obtain ⟨ht',hx',hy',ha',hb'⟩ := ht.1.regular.band_step ht.2 hc
  rw [hy] at hx'
  rw [hx,hw.2.2] at hy'
  exact ⟨⟨(hw.1.unit hi).unit hc,ht'.1,by unfold unitPair; omega⟩,
    hx',hy',ha'.trans hb,hb'.trans ha⟩

theorem Safe.unit_cube (hs : Safe w) (hu : unitEnd w) (hi : i ≠ 0)
    (hn : n ≤ 4*depth w) (hp : 2*n ≤ 3*P w+1) (he : n ≤ 3*secondDepth w) :
    Van (B (w++[i]) - A w^3) n := by
  have ha := (depth_first w).1
  have hb := (second_first w).1
  have h₀ := hs.aux_window hu hp he
  have h₁ := ((ha.pow 4).left (C i)).cut hn
  have h₂ := (ha.pow 5).cut (m := n) (by omega)
  have h₃ := (ha.pow 7).cut (m := n) (by omega)
  have h₄ := ((ha.pow 8).left (C i)).cut (m := n) (by omega)
  have h₅ := (((ha.pow 2).left (C i)).mul (hb.pow 2)).cut (m := n) (by omega)
  have h₆ := ((ha.pow 4).mul hb).cut (m := n) (by omega)
  rw [B_append_sign w (sq_eq_one_iff.mp (unit_sq hi))]
  convert (((((h₀.add h₁).add h₂).sub h₃).sub h₄).add h₅).sub h₆ using 1
  ring

private theorem char_three : (3 : 𝒫) = 0 := by simpa using CharP.cast_eq_zero 𝒫 3

theorem Crossing.pair_windows (hw : Crossing w) (hi : i ≠ 0) (hc : c ≠ 0) :
    Van (A (unitPair w i c) - (A w^3 - C c*B w^2 - C i*C c*A w^2*B w)) (4*depth w) ∧
    Van (B (unitPair w i c) - B w^3) (6*depth w) := by
  have he := hw.2.2
  have hp := hw.2.1.scales.1
  obtain ⟨ht,hx,hy,_⟩ := hw.2.1.regular.band_step hw.trap.2 hi
  have hp' := ht.1.scales.1
  have hu : A (w++[i]) = B w - C i*A w^2 := U_append_sign w (sq_eq_one_iff.mp (unit_sq hi))
  constructor
  · have h₁ := hw.1.unit_cube (n := 4*depth w) hw.2.1 hi le_rfl (by omega) (by omega)
    have h₂ := ((depth_first w).1.pow 4).left (C c*C i^2)
    rw [show A (unitPair w i c) = B (w++[i])-C c*A (w++[i])^2 from
      U_append_sign _ (sq_eq_one_iff.mp (unit_sq hc)),hu]
    convert h₁.sub h₂ using 1
    linear_combination (C i*C c*A w^2*B w)*char_three
  · refine ((hw.1.unit hi).unit_cube ht.1 hc (by omega) (by omega) (by omega)).trans ?_
    have h : Van (A (w++[i]) - B w) (2*depth w) := by
      rw [hu,sub_right_comm,sub_self]
      exact (Van.zero _).sub (((depth_first w).1.pow 2).left _)
    exact h.cube.cut (by omega)


/-- The square of p cannot be absorbed in the remainder. -/
theorem fifth_window {x y p q : 𝒫} (he : 3*m = 5*k)
    (hy : Van y (3*k)) (hp : Van p (2*m)) (hq : Van q (2*k+m))
    (ha : Van (x - (y+p+q)) (4*k)) :
    Van (x^5 - (y^5-y^4*(p+q)+y^3*p^2)) (16*k) := by
  have hs : Van (x-y-p) (2*k+m) := by
    convert (ha.cut (show 2*k+m ≤ 4*k by omega)).add hq using 1
    ring
  have hr : Van (x-y) (2*m) := by
    simpa using (hs.cut (show 2*m ≤ 2*k+m by omega)).add hp
  have hx : Van x (3*k) := by
    simpa using (hr.cut (show 3*k ≤ 2*m by omega)).add hy
  have h₁ := (hr.cube.mul (hx.pow 2)).cut (m := 16*k) (by omega)
  have h₂ := ((hy.pow 3).mul (hs.squares hr hp)).cut (m := 16*k) (by omega)
  have h₃ := ((hy.pow 4).mul ha).cut (m := 16*k) (by omega)
  convert (h₁.add h₂).sub h₃ using 1
  linear_combination (y^4*(x-y))*char_three

theorem Crossing.four (hw : Crossing w) (hi : i ≠ 0) (hc : c ≠ 0) :
    Van (risePoly (unitPair w i c) - (risePoly w^3 - C c*A w^12*B w^2 -
      C i*C c*A w^14*B w - A w^9*B w^4)) (16*depth w) := by
  obtain ⟨hw',hd,he,_⟩ := hw.pair hi hc
  obtain ⟨ha,hb⟩ := hw.pair_windows hi hc
  have hk := hw.2.2
  have h₀ := (depth_first w).1
  have h₁ := (second_first w).1
  have hp := (Van.zero _).sub ((h₁.pow 2).left (C c))
  have hq := (Van.zero _).sub (((h₀.pow 2).left (C i*C c)).mul h₁)
  simp only [zero_sub] at hp hq
  rw [sub_eq_add_neg (_ ^ 3 - _),sub_eq_add_neg (A w^3)] at ha
  have hf := fifth_window hk (h₀.pow 3) hp hq ha
  rw [neg_sq,mul_pow,← map_pow,unit_sq hc,map_one] at hf
  have h₂ := hw'.first_error.1.cut (m := 16*depth w) (by omega)
  have h₃ := hw.first_error.1.cube.cut (m := 16*depth w) (by omega)
  rw [sub_pow_char] at h₃
  convert ((h₂.add (hb.cube.cut (by omega))).sub hf).sub h₃ using 1
  ring


private theorem even_power {x : 𝔽} (hx : x ≠ 0) (n : ℕ) : x^(2*n) = 1 := by
  rw [pow_mul,unit_sq hx,one_pow]

theorem Crossing.correction (hw : Crossing w) (hi : i ≠ 0) (hc : c ≠ 0) :
    First (risePoly (unitPair w i c) - risePoly w^3)
      (12*depth w + 2*secondDepth w) (-c) := by
  have hp := depth_pos w
  have he := hw.2.2
  have ha := depth_first w
  have hb := second_first w
  have hf := (((ha.pow 12).mul (hb.pow 2)).scale hc).negate
  rw [show 12 = 2*6 by rfl,even_power ha.2.2,unit_sq hb.2.2,one_mul,mul_one] at hf
  have hx := ((ha.1.pow 14).left (C i*C c)).mul hb.1
  have hy := (ha.1.pow 9).mul (hb.1.pow 4)
  apply hf.congr (m := 14*depth w + secondDepth w) _ (by omega)
  convert (((hw.four hi hc).cut (m := 14*depth w + secondDepth w)
    (by omega)).sub hx).sub (hy.cut (by omega)) using 1
  ring

def sharedRise (w : List 𝔽) (c : 𝔽) :=
  risePoly w^3 - C c*A w^12*B w^2 - A w^9*B w^4

theorem Crossing.endpoint (hw : Crossing w) (hi : i ≠ 0) (hc : c ≠ 0) :
    First (risePoly (unitPair w i c) - sharedRise w c)
      (14*depth w + secondDepth w) (-(i*c*secondSign w)) := by
  have hp := depth_pos w
  have he := hw.2.2
  have hf := ((((depth_first w).pow 14).mul (second_first w)).scale (mul_ne_zero hi hc)).negate
  rw [show 14 = 2*7 by rfl,even_power (depth_first w).2.2,one_mul] at hf
  apply hf.congr (m := 16*depth w) _ (by omega)
  convert hw.four hi hc using 1
  rw [sharedRise,map_mul]; ring

theorem Crossing.separate (hw : Crossing w) (hc : c ≠ 0) :
    First (risePoly (unitPair w 1 c) - risePoly (unitPair w (-1) c))
      (14*depth w + secondDepth w) (c*secondSign w) := by
  obtain ⟨ha,ha',_⟩ := hw.endpoint one_ne_zero hc
  obtain ⟨hb,hb',_⟩ := hw.endpoint (neg_ne_zero.mpr one_ne_zero) hc
  refine ⟨by simpa using ha.sub hb,?_,mul_ne_zero hc (second_first w).2.2⟩
  rw [coeff_sub] at ha' hb' ⊢
  exact (by decide : ∀ x y z t s : 𝔽, x-z = -(1*t*s) → y-z = -(-1*t*s) →
    x-y = t*s) _ _ _ _ _ ha' hb'

end WittCarryAtlas.Ternary
