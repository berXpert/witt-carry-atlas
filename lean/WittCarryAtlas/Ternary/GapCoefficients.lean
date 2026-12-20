import WittCarryAtlas.Ternary.TrapRows
import WittCarryAtlas.Ternary.RepeatPredictor

/-! # Trapped coefficients via genuine auxiliary coordinates -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v : 𝔽} {s n h : ℕ}

theorem rowAgree.aux_cube (hr : rowAgree w 0 n) (ha : n < 9*depth w)
    (hb : n < 3*secondDepth w) : Van (auxC w - A w^3) (n+1) := by
  have h₀ := ghost_two_C_of_van w (depth_first w).1 (second_first w).1 ha hb
  apply h₀.unique
  have h₁ := through_int (expand ℤ 3 (zeroLift (A w))) n
  have he : reducePoly 3 (expand ℤ 3 (zeroLift (A w))) = A w ^ 3 := by
    rw [reducePoly,coe_mapRingHom,map_expand,← coe_mapRingHom]
    change expand 𝔽 3 (reducePoly 3 (zeroLift (A w))) = _
    rw [reduce_zeroLift,expand_cube]
  rw [he,show rational (expand ℤ 3 (zeroLift (A w))) =
    expand ℚ 3 (rational (zeroLift (A w))) from map_expand] at h₁
  exact h₁.transfer (AgreeThrough.trans hr (expand_agree (wordGhost_zero w n)))

theorem trapped.first_gap (ht : trapped w) :
    depth (w++[0]) = depth w ∧ lowSign (w++[0]) = lowSign w ∧ stateC (w++[0]) := by
  obtain ⟨hl,hu⟩ := ht.2
  have hz := ht.1.regular.zero
  rw [if_neg hl.not_gt] at hz
  have hv : Van (A (w++[0])-A w) (secondDepth w) := by
    rw [A,U_append_zero,add_sub_cancel_left]; exact (second_first w).1
  exact ⟨hz.1,((depth_first w).congr hv (by omega)).depth_sign.2,hz.2⟩

theorem trapped.gap_K (ht : trapped w) :
    Van (K (w++[0])) (3*secondDepth w-2*depth w+1) := by
  obtain ⟨hl,hu⟩ := ht.2
  have hc := ht.rows.1.aux_cube (by omega) (by omega)
  have ha := (depth_first w).1
  have hb := (second_first w).1
  have hx := (ha.mul hb).mul (ha.add (hb.cut (by omega)))
  have hv : Van (A w - A (w++[0])) (secondDepth w) := by
    rw [show A (w++[0]) = A w + B w from U_append_zero w,← sub_sub,sub_self]; exact (Van.zero _).sub hb
  rw [K,B_append_zero,sub_right_comm]
  exact (hc.trans (hv.cube.cut (by omega))).sub (hx.cut (by omega))

theorem trapped.one_zero_B (ht : trapped w) :
    secondDepth (w++[0]) = 3*depth w ∧ secondSign (w++[0]) = lowSign w := by
  obtain ⟨hl,hu⟩ := ht.2
  have he := ht.1.regular.invariants.1
  rw [if_pos hl.le] at he
  obtain ⟨z,hz,hm⟩ := he
  have h₀ := hm 0 le_rfl
  rw [pow_zero,mul_one] at h₀
  have hs : lowSign w = z := (row_zero_iff.mp h₀).2
  have h₁ := hm 1 (by decide)
  rw [pow_one,mul_comm] at h₁
  have ha := (depth_first w).1
  have hb := (second_first w).1
  have hg := ghost_two_C_of_van w ha hb (N := 3*depth w) (by omega) (by omega)
  obtain ⟨hv,hc⟩ := (AtWeight.via hg).mp h₁
  have hf : First (auxC w) (3*depth w) z := ⟨hv,hc,hz⟩
  have hx := (ha.mul hb).mul (ha.add (hb.cut (by omega)))
  rw [hs]
  apply First.second_sign
  apply hf.congr (m := depth w + secondDepth w + depth w) _ (by omega)
  rw [B_append_zero,sub_right_comm,sub_self]
  exact (Van.zero _).sub hx

theorem trapped.aux_first (ht : trapped w) :
    First (auxC (w++[0])) (3*secondDepth w) (secondSign w) := by
  obtain ⟨hl,hu⟩ := ht.2
  have ho := ht.1.regular.invariants.2.1
  rw [if_pos hu.le] at ho
  obtain ⟨z,hz,hm⟩ := ho
  have hs := (hm.B_sign hz (by omega)).2
  have hh := hm 1 (by decide)
  rw [pow_one,mul_comm] at hh
  have hv := zero_cost_low (w := w) (j := 2) (i := 3*secondDepth w) (by norm_num; omega)
  have ha := (hh.sub hv).congr (wordGhost_append w 0 2 _)
  rw [sub_zero] at ha
  have hd := ht.first_gap.1
  have he := ht.one_zero_B.1
  have hg := ghost_two_C_of_van _ (depth_first (w++[0])).1 (second_first _).1
    (N := 3*secondDepth w) (by omega) (by omega)
  obtain ⟨h₁,h₂⟩ := (AtWeight.via hg).mp ha
  rw [hs]
  exact ⟨h₁,h₂,hz⟩


private theorem aux_vanish (ha : n < 9*depth w) (hb : n < 3*secondDepth w)
    (hh : AtWeight (wordGhost w 2) n 0) : Van (auxC w) (n+1) := by
  have hg := ghost_two_C_of_van w (depth_first w).1 (second_first w).1 ha hb
  obtain ⟨hv,he⟩ := (AtWeight.via hg).mp hh
  apply le_order_iff.mpr
  intro i hi
  rcases (show i ≤ n by omega).eq_or_lt with rfl|hl
  · exact he
  · exact le_order_iff.mp hv i hl

/-- A further zero from any C state gives strict bounds at 4d and 8d. -/
theorem stateC.next_bounds (hc : stateC w) :
    4*depth w < secondDepth (w++[0]) ∧ Van (auxC (w++[0])) (8*depth w+1) := by
  have hp := depth_pos w
  have hl := hc.high
  have hv : Van (auxC w) (4*depth w+1) :=
    aux_vanish (by omega) (by omega) (hc.1 1 le_rfl _ (by simp; omega))
  have ha := (depth_first w).1
  have hb := (second_first w).1
  have hx := (ha.mul hb).mul (ha.add (hb.cut (by omega)))
  have hh : Van (B (w++[0])) (4*depth w+1) := by
    rw [B_append_zero]
    exact hv.sub (hx.cut (by omega))
  have he : 4*depth w+1 ≤ secondDepth (w++[0]) :=
    ENat.coe_le_coe.mp (le_trans hh (e_eq_natTrailingDegree _).le)
  have hd := hc.zero.1
  refine ⟨by omega,aux_vanish (by omega) (by omega) ?_⟩
  have hm := hc.2.1 1 (by decide) (8*depth w) (by simp; omega)
  have hz := zero_cost_low (w := w) (j := 2) (i := 8*depth w) (by norm_num; omega)
  simpa using (hm.sub hz).congr (wordGhost_append w 0 2 _)

theorem trapped.positive_gap (ht : trapped w) (n : ℕ) :
    depth (gap w (n+1)) = depth w ∧ lowSign (gap w (n+1)) = lowSign w ∧ stateC (gap w (n+1)) := by
  induction n with
  | zero => exact ht.first_gap
  | succ n ih =>
    obtain ⟨hd,hs,hc⟩ := ih
    have hv : Van (A (gap w (n+1)++[0])-A (gap w (n+1))) (secondDepth (gap w (n+1))) := by
      rw [A,U_append_zero,add_sub_cancel_left]; exact (second_first _).1
    have hp := hc.high
    exact ⟨hc.zero.1.trans hd,((depth_first _).congr hv (by omega)).depth_sign.2.trans hs,hc.zero.2⟩

theorem trapped.long_bounds (ht : trapped w) (n : ℕ) :
    4*depth w < secondDepth (gap w (n+2)) ∧ Van (auxC (gap w (n+2))) (8*depth w+1) := by
  obtain ⟨hd,_,hc⟩ := ht.positive_gap n
  have hx := hc.next_bounds
  rw [hd] at hx
  exact hx

theorem repeat_window (hb : b ≠ 0) (hh : 3*depth w ≤ secondDepth w) :
    Van (A (w++[b,b]) - (auxC w - A w^2*K w)) (6*depth w) := by
  have he : ↑(3*depth w : ℕ) ≤ e w := by rw [e_eq_natTrailingDegree]; exact ENat.coe_le_coe.mpr hh
  apply Van.of_eq
  intro i hi
  rw [repeat_prefix (sq_eq_one_iff.mp (unit_sq hb)) (depth_pos w) (d_eq_natTrailingDegree w) he hi.le,
    le_order_iff.mp ((second_first w).1.pow 2) i (by omega),mul_zero,sub_zero,coeff_sub]

theorem trapped.short_repeat (ht : trapped w) (hb : b ≠ 0) :
    First (A (w++[0]++[b,b])) (3*secondDepth w) (secondSign w) := by
  obtain ⟨hl,hu⟩ := ht.2
  have hd := ht.first_gap.1
  have he := ht.one_zero_B.1
  have hh := repeat_window hb (w := w++[0]) (by omega)
  have hv := ((depth_first (w++[0])).1.pow 2).mul ht.gap_K
  apply ht.aux_first.congr (m := 3*secondDepth w+1) _ (by omega)
  apply (hh.cut (by omega)).trans
  rw [sub_right_comm,sub_self]
  exact (Van.zero _).sub (hv.cut (by omega))

theorem trapped.long_repeat (ht : trapped w) (n : ℕ) (hb : b ≠ 0) :
    First (A (gap w (n+2)++[b,b])) (5*depth w) (lowSign w) := by
  let z := gap w (n+2)
  obtain ⟨hd,hs,_⟩ := ht.positive_gap (n+1)
  change depth (gap w (n+2)) = depth w at hd
  obtain ⟨he,hc⟩ := ht.long_bounds n
  have hp := depth_pos w
  have hh := repeat_window hb (w := z) (by unfold z; omega)
  have hf := (depth_first z).pow 5
  change First _ (5*depth (gap w (n+2))) (lowSign (gap w (n+2))^5) at hf
  rw [hd,hs,(by decide : ∀ x : 𝔽, x^5 = x) (lowSign w)] at hf
  have hx := ((depth_first z).1.pow 2).mul (second_first z).1
  apply hf.congr (m := 5*depth w+1) _ (by omega)
  apply (hh.cut (by unfold z; omega)).trans
  rw [K,show auxC z - A z^2 * (B z - A z^3) - A z^5 = auxC z - A z^2 * B z by ring]
  exact (hc.cut (by omega)).sub (hx.cut (by unfold z; omega))

end WittCarryAtlas.Ternary
