import WittCarryAtlas.Binomial.Middle

/-! # Leading terms after zero, and both relative signs at ratio one -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Binomial
open Witt Ternary
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {i c : 𝔽} {a b n h : ℕ}
open Ratios
variable {r : ℚ}
set_option maxHeartbeats 1000000

theorem zero_jets (hs : Safe w) (hu : unitEnd w) (hg : Gap w h)
    (hl : depth w+h ≤ secondDepth w) (hh : 0 < h) (hm : h ≤ depth w) :
    Jet (A (Z w)) (depth w) (lowSign w) h ∧
      Jet (B (Z w)) (3*depth w) (lowSign w) h := by
  obtain ⟨ha,hb⟩ := hg.jets
  have ha' : Jet (A (Z w)) (depth w) (lowSign w) h := by
    apply ha.transfer _ hl
    rw [Z,A,U_append_zero,add_sub_cancel_left]
    exact hb.van
  have := hu.scales.1
  have hc := hs.aux_window hu (n := 3*depth w+h) (by omega) (by omega)
  refine ⟨ha',ha.third.transfer ?_ le_rfl⟩
  rw [Z,B_append_zero,sub_right_comm,← show A (w++[0]) = A w+B w from U_append_zero _]
  exact hc.sub (((ha.van.mul hb.van).mul ha'.van).cut (by omega))

/-- A simultaneous calculation at and above ratio two. If the old B has
already vanished in this window, the coefficient c is zero. -/
theorem endpoint_pair (hs : Safe w) (hu : unitEnd w) (hg : Gap w h)
    (he : 2*depth w ≤ secondDepth w) (hb : Jet (B w) (2*depth w) c h)
    (hi : i ≠ 0) (hh : 0 < h) (hm : 2*h ≤ depth w) :
    Jet (A (block w i)) (6*depth w) (c+c-i) h ∧
      Jet (B (block w i)) (6*depth w) (-i) h := by
  have ha := hg.jets.1
  obtain ⟨hx,hj⟩ := zero_jets hs hu hg (by omega) hh (by omega)
  obtain ⟨hz,hd,hy,hk,hc⟩ := zero_windows hs hu (by omega)
  have hc' : Jet (auxC (Z w)) (6*depth w) c h := by
    have ht := hb.third
    rw [← mul_assoc] at ht
    exact ht.transfer hc (by omega)
  have hk' : Jet (K (Z w)) (4*depth w) (-c) h := by
    have ht := (ha.mul hb).mul hx
    rw [show depth w+2*depth w+depth w = 4*depth w by omega,
      mul_right_comm (lowSign w),← pow_two,unit_sq (low_ne w),one_mul] at ht
    have hv := ht.scale (-1)
    rw [neg_one_mul,map_neg,map_one,neg_one_mul] at hv
    apply hv.transfer _ (by omega : 4*depth w+h ≤ min ((9*depth w+1)/2) (3*secondDepth w))
    rw [sub_neg_eq_add]
    exact hk
  have h₀ : 3*depth (Z w) ≤ secondDepth (Z w) := by unfold Z; omega
  constructor
  · have ht := (hx.sq (low_ne _)).mul hk'
    rw [show 2*depth w+4*depth w = 6*depth w by omega,one_mul] at ht
    have hv := (hj.sq (low_ne _)).scale i
    rw [← mul_assoc,mul_one] at hv
    have hh' := (hc'.sub ht).sub hv
    rw [sub_neg_eq_add] at hh'
    exact hh'.transfer (repeat_A h₀ hi) (by omega)
  · have hv := (hx.third.sq (low_ne _)).scale (-i)
    rw [← mul_assoc,← pow_mul,mul_one] at hv
    have ht : Van (auxC (Z w)) (3*depth (Z w)) := hc'.van.cut (by unfold Z; omega)
    exact hv.transfer (repeat_B hz h₀ ht hi) (by omega)

theorem tie_block (hw : Tie w) (hg : Gap w h) (hh : 0 < h) (hm : 2*h ≤ depth w)
    (hy : secondSign w = 1) :
    Safe (S w) ∧ unitEnd (S w) ∧ depth (S w) = 6*depth w ∧
      secondDepth (S w) = 6*depth w ∧ lowSign (S w) = 1 ∧ secondSign (S w) = -1 ∧
      Gap (S w) h := by
  have hb := hg.jets.2
  rw [hw.2.2,hy] at hb
  obtain ⟨ha,hb'⟩ := endpoint_pair hw.1 hw.2.1 hg hw.2.2.ge hb one_ne_zero hh hm
  rw [add_sub_cancel_right] at ha
  have he : block w 1 = S w := by simp [block,S,I,Z]
  rw [he] at ha hb'
  have hd := hw.2.2
  exact ⟨((hw.1.zero_of_ne (by omega)).unit one_ne_zero).unit one_ne_zero,
    end_unit _ one_ne_zero,jet_pair ha hb' one_ne_zero (by decide) hh⟩

private theorem ratio_same {m : ℕ} (hd : depth w = m) (he : secondDepth w = m) :
    ratio w = 1 := by
  have hp := depth_pos w
  rw [ratio,hd,he,div_self (by exact_mod_cast (by omega : m ≠ 0))]

theorem one_opposite : Rich 1 1 (-1) := by
  intro n h hh
  obtain ⟨w,hw,hp,hy,hg⟩ := tie_gap one_ne_zero (n+2*h) h
  obtain ⟨_,_,hd,he,hx,hb,hg'⟩ := tie_block hw hg hh (by omega) hy
  exact ⟨_,ratio_same hd he,by omega,hx,hb,hg'⟩

theorem one_same : Rich 1 1 1 := by
  intro n h hh
  obtain ⟨w,hs,hu,hr,hp,_,_,hg⟩ := middle_gap (r := 9/4) (by norm_num) (by norm_num)
    one_ne_zero one_ne_zero (n+4*h) h hh
  have he : 4*secondDepth w = 9*depth w :=
    (ratio_fraction_iff (a := 9) (b := 4) (by decide)).mp (by norm_num; exact hr)
  have hb := Jet.zero (second_first w).1 (n := 2*depth w) (h := h) (by omega)
  obtain ⟨hx,hy⟩ := endpoint_pair hs hu hg (by omega) hb (i := -1) (by decide) hh (by omega)
  rw [show (0:𝔽)+0- -1 = 1 by decide] at hx
  rw [neg_neg] at hy
  obtain ⟨hd,hj,ha,hb',hg'⟩ := jet_pair hx hy one_ne_zero one_ne_zero hh
  exact ⟨_,ratio_same hd hj,by omega,ha,hb',hg'⟩

end WittCarryAtlas.Binomial
