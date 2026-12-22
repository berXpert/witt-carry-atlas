import WittCarryAtlas.Binomial.TailGap

/-! # Upper slopes and signed odd integers -/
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

theorem WideTail.ratio (ht : WideTail w h) (hh : 0 < h) (g : ℕ) :
    Ratios.ratio (gap w g) = Ratios.ratio w + 2*g := by
  obtain ⟨hd,_,he,_⟩ := ht.iterate hh g
  rw [Ratios.ratio,hd,he,Ratios.ratio]
  have := depth_pos w
  push_cast
  field_simp

theorem five_gap (hi : i ≠ 0) (n h : ℕ) (hh : 0 < h) :
    ∃ w, WideTail w h ∧ secondDepth w = 5*depth w ∧ n ≤ depth w ∧
      secondSign w = i*lowSign w := by
  rcases sq_eq_one_iff.mp (unit_sq hi) with rfl|rfl
  · obtain ⟨w,hw,hr,hn,hx,hy,hg,hl,_⟩ := wide_interior (r := 5/3) (by norm_num)
      (by norm_num) one_ne_zero (neg_ne_zero.mpr one_ne_zero) (max n h)
    have he : 3*secondDepth w = 5*depth w :=
      (ratio_fraction_iff (a := 5) (b := 3) (by decide)).mp (by norm_num; exact hr)
    obtain ⟨hd,ha,hb,hc,ht⟩ := double_gap hw.1 hw.2.1 (hg.cut (show h ≤ max n h by omega))
      hh (by omega) (by omega) (.inl ⟨he,hy⟩) (.inl ⟨rfl,hx⟩) (by decide)
    exact ⟨_,ht,by omega,by omega,by rw [hc,ha,hx]; decide⟩
  · obtain ⟨w,hw,hn,_,hg⟩ := tie_gap one_ne_zero (max n h) h
    have he := hw.2.2
    obtain ⟨hd,ha,hb,hc,ht⟩ := double_gap hw.1 hw.2.1 hg hh (by omega) (by omega)
      (m := 5*depth w) (.inr ⟨by omega,rfl⟩) (.inl ⟨rfl,rfl⟩)
      (by rw [zero_sub]; exact neg_ne_zero.mpr (low_ne _))
    exact ⟨_,ht,by omega,by omega,by rw [hc,ha,zero_sub,neg_one_mul]⟩

theorem odd_gap (hi : i ≠ 0) (g n h : ℕ) (hh : 0 < h) :
    ∃ w, ratio w = 3+2*g ∧ n ≤ depth w ∧ secondSign w = i*lowSign w ∧ Gap w h := by
  cases g with
  | zero =>
    obtain ⟨w,he,hn,hy,hg⟩ := three_gap hi n h hh
    exact ⟨_,ratio_eq_iff.mpr (by rw [he]; push_cast; ring),hn,hy,hg⟩
  | succ g =>
    have hs : (-1 : 𝔽)^g ≠ 0 := pow_ne_zero _ (by decide)
    obtain ⟨w,ht,he,hn,hy⟩ := five_gap (mul_ne_zero hs hi) n h hh
    obtain ⟨hd,hx,_,hb,hg⟩ := ht.iterate hh g
    have hr : ratio w = 5 := ratio_eq_iff.mpr (by rw [he]; push_cast; rfl)
    refine ⟨_,?_,by omega,?_,hg.2.2.1⟩
    · rw [ht.ratio hh g,hr]; push_cast; ring
    · rw [hb,hx,hy,← mul_assoc,← mul_assoc,← pow_two,unit_sq hs,one_mul]

theorem upper_gap (hl : 3 < r) (hu : r < 5) (hi : i ≠ 0) (hc : c ≠ 0) (g : ℕ) :
    Rich (r+2*g) i c := by
  intro n h hh
  have hs : (-1 : 𝔽)^g ≠ 0 := pow_ne_zero _ (by decide)
  obtain ⟨w,hw,hr,hn,hx,hy,hg,h₁,_,h₂⟩ := wide_interior (r := r/3)
    (by linarith) (by linarith) hi (mul_ne_zero hs hc) (max n h)
  have he : 3*secondDepth w < 5*depth w := by
    have ht := ratio_lt_iff.mp (show ratio w < 5/3 by linarith)
    exact_mod_cast (show 3*(secondDepth w : ℚ) < 5*depth w by linarith)
  obtain ⟨hd,ha,hb,hc',ht⟩ := double_gap hw.1 hw.2.1 (hg.cut (show h ≤ max n h by omega))
    hh (by omega) (by omega) (m := 3*secondDepth w) (.inl ⟨rfl,hy⟩)
    (.inr ⟨by have := h₂ he; omega,rfl⟩) (by rw [sub_zero]; exact mul_ne_zero hs hc)
  obtain ⟨hd',ha',_,hb',hg'⟩ := ht.iterate hh g
  have hr' : ratio (twoZeros w) = r := by
    rw [ratio_eq_iff,hb,hd,Nat.cast_mul,ratio_eq_iff.mp hr]
    push_cast
    ring
  refine ⟨_,by rw [ht.ratio hh g,hr'],by omega,ha'.trans (ha.trans hx),?_,hg'.2.2.1⟩
  rw [hb',hc',sub_zero,← mul_assoc,← pow_two,unit_sq hs,one_mul]

end WittCarryAtlas.Binomial
