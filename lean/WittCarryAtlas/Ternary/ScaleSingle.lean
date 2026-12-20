import WittCarryAtlas.Ternary.GapScale

/-! # The one-zero response above the strict four-thirds boundary -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v : 𝔽} {s n h : ℕ}

variable {m : ℕ}

theorem single_depth (hm : depth (w++[0]) = m)
    (hh : 4*m < 3*secondDepth w) : depth w = m := by
  have hp := depth_pos (w++[0])
  have := zero_min w
  have hx := zero_unequal (w := w) (by omega)
  omega

theorem Safe.zero_of_ne (hs : Safe w) (hne : depth w ≠ secondDepth w) : Safe (w++[0]) :=
  safe_zero.mpr ⟨hs,fun h => hne h.2.1⟩

theorem Safe.single_K (hs : Safe w) (hw : unitEnd w)
    (hm : depth (w++[0]) = m) (hh : 4*m < 3*secondDepth w) :
    Van (K (w++[0]) + A w*B w*A (w++[0])) (4*m) := by
  have hd := single_depth hm hh
  have hp := depth_pos w
  have ht := hw.scales.1
  have hc := (hs.five_rows.1 hw (4*m-1) (by omega)).aux_cube (by omega) (by omega)
  have hz : Van (A w - A (w++[0])) (secondDepth w) := by
    rw [show A (w++[0]) = A w + B w from U_append_zero w,← sub_sub,sub_self]
    exact (Van.zero _).sub (second_first w).1
  have h := (hc.cut (by omega : 4*m ≤ _)).trans (hz.cube.cut (by omega))
  rw [K,B_append_zero,← show A (w++[0]) = A w + B w from U_append_zero w]
  convert h using 1
  ring

theorem Safe.single_window (hs : Safe w) (hw : unitEnd w)
    (hm : depth (w++[0]) = m) (hh : 4*m < 3*secondDepth w) (hb : b ≠ 0) :
    Van (A (w++[0]++[b,b]) - (B w^3 + A (w++[0])^3 * A w * B w)) (6*m) := by
  have hd := single_depth hm hh
  have hp := depth_pos w
  have hq := hw.scales.2
  have he := (hs.zero_of_ne (by omega)).high_zero
  have hc := hs.shift_aux (n := 6*m-1) (by omega) (by omega) (by omega) (by omega)
  have hk := hs.single_K hw hm hh
  have ha := (depth_first (w++[0])).1
  have ht := ((depth_first w).1.mul (second_first w).1).mul ha
  have hj : Van (B (w++[0])) (3*m) := by
    have hn := ((hk.cut (by omega : 3*m ≤ _)).sub (ht.cut (by omega))).add
      ((ha.pow 3).cut (by omega))
    simpa only [K,add_sub_cancel_right,sub_add_cancel] using hn
  have hy : 3*m ≤ secondDepth (w++[0]) :=
    ENat.coe_le_coe.mp (le_trans hj (e_eq_natTrailingDegree _).le)
  have hr := repeat_window (w := w++[0]) hb (by omega)
  rw [hm] at hr
  apply hr.trans
  have ht := (hc.cut (by omega : 6*m ≤ _)).sub (((ha.pow 2).mul hk).cut (by omega))
  convert ht using 1
  ring

theorem Safe.single_repeat (hs : Safe w) (hw : unitEnd w)
    (hm : depth (w++[0]) = m) (hh : 4*m < 3*secondDepth w) (hb : b ≠ 0) :
    let z := w++[0]++[b,b]
    secondDepth z = 6*m ∧ secondSign z = -b ∧
    (secondDepth w < 2*m → depth z = 3*secondDepth w ∧ lowSign z = secondSign w) ∧
    (2*m ≤ secondDepth w → 6*m ≤ depth z) := by
  have hd := single_depth hm hh
  have hp := depth_pos w
  have hr := hs.single_window hw hm hh hb
  have ht := (((depth_first (w++[0])).1.pow 3).mul (depth_first w).1).mul (second_first w).1
  have hf := (second_first w).pow 3
  have hv : min (6*m) (3*secondDepth w) ≤ depth (w++[0]++[b,b]) := by
    apply Van.depth_le
    convert (hr.cut (by omega : min (6*m) (3*secondDepth w) ≤ _)).add
      ((hf.1.cut (by omega)).add (ht.cut (by omega))) using 1
    ring
  have hx := repeat_second hb (hs.zero_of_ne (by omega)).high_zero (by omega)
  rw [hm] at hx
  dsimp only
  refine ⟨hx.1,hx.2,?_,fun hi => by omega⟩
  intro hi
  rw [(by decide : ∀ x : 𝔽, x^3=x) (secondSign w)] at hf
  apply First.depth_sign
  apply hf.congr (m := 3*secondDepth w+1) _ (by omega)
  apply (hr.cut (by omega : 3*secondDepth w+1 ≤ _)).trans
  rw [add_sub_cancel_left]
  exact ht.cut (by omega)

end WittCarryAtlas.Ternary
