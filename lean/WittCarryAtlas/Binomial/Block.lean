import WittCarryAtlas.Ternary.FourBranches
import WittCarryAtlas.Ternary.ScaleSingle

/-! # A repeated signed digit after a zero

The intermediate estimates require only the lower inequality. The strict upper
inequality enters when we discard the corrections and read the leading terms.
-/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Binomial
open Witt Ternary
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {i c : 𝔽} {a b n h : ℕ}

/-- The open band of safe inputs for the return. -/
def Band (w : List 𝔽) := Safe w ∧ unitEnd w ∧ depth w < secondDepth w ∧
  secondDepth w < 2*depth w

def block (w : List 𝔽) (i : 𝔽) := w++[0]++[i,i]

/-- At a zero the product correction survives up to the row-zero cutoff. -/
theorem zero_windows (hs : Safe w) (hu : unitEnd w) (hl : depth w < secondDepth w) :
    let z := w++[0]
    Safe z ∧ depth z = depth w ∧ secondDepth z = 3*depth w ∧
    Van (K z + A w*B w*A z) (min ((9*depth w+1)/2) (3*secondDepth w)) ∧
    Van (auxC z - B w^3) (min ((9*secondDepth w+1)/2) (9*depth w)) := by
  dsimp only
  have hp := depth_pos w
  have hz := (zero_unequal hl.ne).trans (min_eq_left hl.le)
  obtain ⟨hp',hq⟩ := hu.scales
  have he := hs.second_zero_min hu
  have hc := hs.aux_window (n := min ((9*depth w+1)/2) (3*secondDepth w))
    hu (by omega) (by omega)
  have ha := (depth_first w).1
  have hb := (second_first w).1
  have hv : Van (A w - A (w++[0])) (secondDepth w) := by
    rw [show A (w++[0]) = A w+B w from U_append_zero _,← sub_sub,sub_self]
    exact (Van.zero _).sub hb
  refine ⟨hs.zero_of_ne hl.ne,hz,?_,?_,?_⟩
  · have hj : Van (B (w++[0])-A w^3) (3*depth w+1) := by
      rw [B_append_zero,sub_right_comm]
      exact (hc.cut (by omega)).sub
        (((ha.mul hb).mul (ha.add (hb.cut hl.le))).cut (by omega))
    exact (((depth_first w).pow 3).congr hj (by omega)).second_sign.1
  · rw [K,B_append_zero,← show A (w++[0]) = A w+B w from U_append_zero w]
    convert hc.trans (hv.cube.cut (by omega)) using 1
    ring
  · exact (hs.shift_aux (n := min ((9*secondDepth w+1)/2) (9*depth w)-1)
      (by omega) (by omega) (by omega) (by omega)).cut (by omega)

/-- The first unit at a high second order, with the fourth power retained. -/
theorem unit_window (he : 3*depth w ≤ secondDepth w) (hi : i ≠ 0) :
    Van (B (w++[i]) - (auxC w + C i*A w^4)) (5*depth w) := by
  have ha := (depth_first w).1
  have hj := (second_first w).1
  have h₁ := (ha.pow 5).sub ((ha.pow 7).cut (by omega))
  have h₂ := h₁.sub (((ha.pow 8).left (C i)).cut (by omega))
  have h₃ := h₂.add ((((ha.pow 2).left (C i)).mul (hj.pow 2)).cut (by omega))
  rw [B_append_sign _ (sq_eq_one_iff.mp (unit_sq hi))]
  convert h₃.sub (((ha.pow 4).mul hj).cut (by omega)) using 1
  ring

theorem repeat_A (he : 3*depth w ≤ secondDepth w) (hi : i ≠ 0) :
    Van (A (w++[i,i]) - (auxC w - A w^2*K w - C i*B w^2)) (7*depth w) := by
  have ha := (depth_first w).1
  have hj := (second_first w).1
  have h₁ := (Van.zero _).sub (ha.pow 7)
  have h₂ := h₁.sub (((ha.pow 8).left (C i)).cut (by omega))
  have h₃ := h₂.add ((((ha.pow 2).left (C i)).mul (hj.pow 2)).cut (by omega))
  rw [A_repeat_sign _ (sq_eq_one_iff.mp (unit_sq hi))]
  convert h₃.sub (((ha.pow 4).mul hj).cut (by omega)) using 1
  ring

theorem repeat_B (hs : Safe w) (he : 3*depth w ≤ secondDepth w)
    (hc : Van (auxC w) (3*depth w)) (hi : i ≠ 0) :
    Van (B (w++[i,i]) - C (-i)*A w^6) (8*depth w) := by
  have hp := depth_pos w
  have hd := (depth_high (by omega : 2*depth w < secondDepth w) hi).1
  have hu : unitEnd (w++[i]) := ⟨w,i,hi,rfl⟩
  have ht := hu.scales.1
  have hb : Van (B (w++[i])) (3*depth w) := by
    simpa using ((unit_window he hi).cut (by omega : 3*depth w ≤ _)).add
      (hc.add ((((depth_first w).1.pow 4).left (C i)).cut (by omega)))
  have hv : 3*depth w ≤ secondDepth (w++[i]) := ENat.coe_le_coe.mp (le_trans hb (e_eq_natTrailingDegree _).le)
  rw [show w++[i,i] = w++[i]++[i] by simp]
  refine ((hs.unit hi).unit_cube hu hi (by omega) (by omega) (by omega)).trans ?_
  rw [show A (w++[i]) = B w-C i*A w^2 from U_append_sign _ (sq_eq_one_iff.mp (unit_sq hi)),
    sub_pow_char,mul_pow,cube_const,map_neg,← pow_mul]
  convert ((second_first w).1.pow 3).cut (by omega : 8*depth w ≤ _) using 1
  ring

/-- Cubing multiplies precision by three. The remaining square contributes the
common base order once more. -/
theorem sixth_window {x y : 𝒫} (hx : Van x n) (hy : Van y n) (hxy : Van (x-y) h) :
    Van (x^6-y^6) (3*h+3*n) := by
  rw [show 6 = 3*2 by rfl,pow_mul,pow_mul]
  exact hxy.cube.squares (hx.pow 3) (hy.pow 3)

theorem Band.block_windows (hw : Band w) (hi : i ≠ 0) :
    Van (A (block w i) - B w^3)
      (3*secondDepth w + min ((3*secondDepth w+1)/2) (4*depth w-2*secondDepth w)) ∧
    Van (B (block w i) - C (-i)*A w^6)
      (6*depth w + min (3*(secondDepth w-depth w)) (2*depth w)) := by
  obtain ⟨hs,hu,hl,he⟩ := hw
  obtain ⟨hz,hd,hj,hk,hc⟩ := zero_windows hs hu hl
  have ha := (depth_first w).1
  have hb := (second_first w).1
  have hx := (depth_first (w++[0])).1
  rw [hd] at hx
  have h₀ : 3*depth (w++[0]) ≤ secondDepth (w++[0]) := by omega
  constructor
  · let N := 3*secondDepth w + min ((3*secondDepth w+1)/2) (4*depth w-2*secondDepth w)
    have hv : Van (K (w++[0])) (2*depth w+secondDepth w) := by
      simpa using (hk.cut (by omega : 2*depth w+secondDepth w ≤ _)).sub
        (((ha.mul hb).mul hx).cut (by omega))
    refine ((repeat_A h₀ hi).cut (show N ≤ _ by unfold N; omega)).trans ?_
    rw [sub_right_comm,sub_right_comm _ _ (B w^3)]
    exact ((hc.cut (by unfold N; omega : N ≤ _)).sub
      (((hx.pow 2).mul hv).cut (by unfold N; omega))).sub
      ((((second_first (w++[0])).1.pow 2).left (C i)).cut (by unfold N; omega))
  · have hv : Van (auxC (w++[0])) (3*depth (w++[0])) := by
      simpa using (hc.cut (by omega : 3*depth (w++[0]) ≤ _)).add ((hb.pow 3).cut (by omega))
    refine ((repeat_B hz h₀ hv hi).cut (by omega)).trans ?_
    have h : Van (A (w++[0]) - A w) (secondDepth w) := by
      rw [A,U_append_zero,add_sub_cancel_left]
      exact hb
    rw [← mul_sub]
    exact ((sixth_window hx ha h).left _).cut (by omega)

theorem Band.block_data (hw : Band w) (hi : i ≠ 0) :
    Band (block w i) ∧ depth (block w i) = 3*secondDepth w ∧
    secondDepth (block w i) = 6*depth w ∧ lowSign (block w i) = secondSign w ∧
    secondSign (block w i) = -i := by
  obtain ⟨ha,hb⟩ := hw.block_windows hi
  obtain ⟨hs,_,hl,he⟩ := hw
  have hf := (second_first w).pow 3
  rw [(by decide : ∀ x : 𝔽, x^3=x) (secondSign w)] at hf
  have hg := ((depth_first w).pow 6).scale (neg_ne_zero.mpr hi)
  rw [show 6 = 2*3 by rfl,pow_mul ((A w).coeff (depth w)),unit_sq (depth_first w).2.2,one_pow,mul_one] at hg
  obtain ⟨hd,hx⟩ := (hf.congr ha (by omega)).depth_sign
  obtain ⟨hj,hy⟩ := (hg.congr hb (by omega)).second_sign
  refine ⟨⟨?_,?_,by omega,by omega⟩,hd,hj,hx,hy⟩
  all_goals rw [show block w i = w++[0]++[i]++[i] by simp [block]]
  · exact ((hs.zero_of_ne hl.ne).unit hi).unit hi
  · exact ⟨_,i,hi,rfl⟩

end WittCarryAtlas.Binomial
