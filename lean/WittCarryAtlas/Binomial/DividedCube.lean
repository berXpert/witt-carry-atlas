import WittCarryAtlas.Binomial.Endpoints

/-! # The divided cubes at the ratio-three endpoint

First change the integral representatives using scaled power stability.
The chosen lifts then agree exactly to high order, so their cubic difference
can be bounded over the rationals before reduction.
-/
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
variable {x y : 𝒫} {m k j : ℕ} {α β : 𝔽}

def divided (x : 𝒫) := scaled 3 1 (zeroLift x ^ 3)

/-- The degree-two ghost with both head powers removed. -/
theorem error_aux (w : List 𝔽) (n : ℕ) :
    Through n (errorRow w 2 - divided (B w)) (auxC w) := by
  let u := row (integralSuffix 3 (w.map digitLift))
  have ht (j : ℕ) : reducePoly 3 (u.coeff j) = (differenceRow w).coeff j := by
    rw [← WittVector.map_coeff,show u = row (integralSuffix 3 (w.map digitLift)) from rfl,
      reduce_row,List.map_map,
      show (Int.castRingHom 𝔽) ∘ digitLift = id from funext cast_digitLift,List.map_id]
  have ha := scaled_pow_congr ((ht 0).trans
    ((differenceRow_head w).1.trans (reduce_zeroLift _).symm)) 2
  have hb := scaled_pow_congr ((ht 1).trans
    ((differenceRow_head w).2.trans (reduce_zeroLift _).symm)) 1
  have he := ((AgreeThrough.refl 3 n (normalized u 2)).sub (ha.agree n)).sub (hb.agree n)
  have h₁ := normalized_shift u 1
  have h₂ := normalized_shift (u.shift 1) 0
  rw [normalized_zero,WittVector.shift_coeff,WittVector.shift_coeff,Nat.add_zero,
    WittVector.shift_coeff,Nat.add_zero,h₁] at h₂
  rw [← h₂] at he
  have hc := (through_int _ n).transfer he.symm
  rw [ht] at hc
  exact hc

private theorem lift_order (hx : Van x n) :
    (n : ℕ∞) ≤ (rational (zeroLift x)).trailingDegree := by
  apply le_order_iff.mpr
  intro j hj
  simp [rational,coeff_zeroLift,le_order_iff.mp hx j hj]

theorem divided_agree (hx : Van x n) (hy : Van (y-x) m) (hn : n < m) (hk : k < m+2*n) :
    AgreeThrough 3 k (divided y) (divided x) := by
  have hv : (m : ℕ∞) ≤ (rational (zeroLift y) - rational (zeroLift x)).trailingDegree := by
    apply le_order_iff.mpr
    intro j hj
    simp [rational,coeff_zeroLift,hy.eq j hj]
  have ht := (power_change (lift_order hx) hv hn 2).1
  rw [add_sub_cancel] at ht
  intro j hj
  rw [divided,divided,scaled,scaled,coeff_C_mul,coeff_C_mul,map_pow,map_pow,← mul_sub,
    ← coeff_sub,le_order_iff.mp ht _ (hj.trans_lt hk)]
  simp

private theorem expand_divided (x : 𝒫) :
    expand ℚ 3 (divided x) = divided (x^3) := by
  have he : expand ℤ 3 (zeroLift x) = zeroLift (x^3) := by
    ext j
    rw [coeff_zeroLift,← expand_cube,coeff_expand (by decide : 0 < 3),
      coeff_expand (by decide : 0 < 3)]
    split <;> simp [coeff_zeroLift]
  rw [divided,divided,scaled,scaled,map_mul,expand_C,map_pow,map_pow,map_pow,
    ← he,show rational (expand ℤ 3 (zeroLift x)) =
      expand ℚ 3 (rational (zeroLift x)) from map_expand]

private theorem remove_head (hn : n < 9*depth w) :
    Through n (wordGhost w 2 - divided (B w)) (auxC w) := by
  have he : AgreeThrough 3 n (headPower w 2) 0 := by
    intro j hj
    rw [headPower,show (3:ℕ)^2 = 9 by rfl,scaled,map_pow,coeff_C_mul,
      le_order_iff.mp (order_pow_ge (lift_order (depth_first w).1) _) j (hj.trans_lt hn)]
    simp
  have hv := ((AgreeThrough.refl 3 n (wordGhost w 2)).sub he).sub
    (AgreeThrough.refl 3 n (divided (B w)))
  rw [sub_zero] at hv
  exact (error_aux w n).transfer hv.symm

theorem Tie.aux_twenty (hw : Tie w) (hd : depth (S w) = 6*depth w) :
    Van (auxC (S w) - A (S w)^3) (20*depth w) := by
  let N := 20*depth w-1
  have hp := depth_pos w
  have ht := hw.2.2
  have hr : Ratios.Range w := ⟨hw.2.1,by omega,by omega⟩
  obtain ⟨_,_,hi,hj,_⟩ := hr.start
  have hu := (show unitEnd (I w) from end_unit (Z w) one_ne_zero).scales.1
  have hs : Safe (I w) := (hw.1.zero_of_ne (by omega)).unit one_ne_zero
  have hb : Van (B (S w) - A (I w)^3) (8*depth w) :=
    hs.unit_cube (end_unit (Z w) one_ne_zero) one_ne_zero (by omega) (by omega) (by omega)
  have hc := divided_agree ((depth_first (I w)).1.pow 3) hb (by omega)
    (k := N) (by unfold N; omega)
  rw [← expand_divided] at hc
  have h₁ := (hr.shift_one (N := N) (by unfold N; omega) (by unfold N; omega)).sub hc
  have h₂ := (Through.expand_low (n := N) (error_one (I w) (N/3)))
  change Through N (expand ℚ 3 (wordGhost (I w) 1 - divided (A (I w)))) _ at h₂
  rw [map_sub] at h₂
  have h₃ := (h₂.transfer h₁).sub
    (delta_two_window (w := I w) (b := 1) one_ne_zero (by unfold N; omega))
  have h₄ := (wordGhost_append (I w) 1 2 N).sub (AgreeThrough.refl 3 N (divided (B (S w))))
  rw [sub_right_comm (wordGhost (I w) 3)] at h₄
  have h₅ := (remove_head (w := S w) (n := N) (by unfold N; omega)).unique (h₃.transfer h₄)
  have ha := (depth_first (I w)).1
  have hv := ((h₅.cut (by unfold N; omega : 20*depth w ≤ _)).add
    ((ha.pow 10).cut (by omega))).add ((ha.pow 11).cut (by omega))
  have he : A (S w) = B (I w)-A (I w)^2 := by
    rw [S,A,U_append_sign _ (Or.inl rfl),map_one,one_mul]
  rw [he,sub_pow_char,← pow_mul]
  apply hv.rewrite_poly
  rw [map_one]
  ring



private theorem after_equal (hd : secondDepth w = depth w) (hn : n ≤ 4*depth w)
    (hc : Van (auxC w - A w^3) n) : Van (B (w++[1]) - A w^3) n := by
  have ha := (depth_first w).1
  have hb := (second_first w).1
  have h₁ := ((ha.pow 4).left (C 1)).cut hn
  have h₂ := (ha.pow 5).cut (m := n) (by omega)
  have h₃ := (ha.pow 7).cut (m := n) (by omega)
  have h₄ := ((ha.pow 8).left (C 1)).cut (m := n) (by omega)
  have h₅ := (((ha.pow 2).left (C 1)).mul (hb.pow 2)).cut (m := n) (by omega)
  have h₆ := ((ha.pow 4).mul hb).cut (m := n) (by omega)
  rw [B_append_sign w (Or.inl rfl)]
  convert (((((hc.add h₁).add h₂).sub h₃).sub h₄).add h₅).sub h₆ using 1
  ring

theorem three_gap (hi : i ≠ 0) (n h : ℕ) (hh : 0 < h) :
    ∃ w, secondDepth w = 3*depth w ∧ n ≤ depth w ∧ secondSign w = i*lowSign w ∧ Gap w h := by
  obtain ⟨w,hw,hp,hy,hg⟩ := tie_gap one_ne_zero (n+2*h) h
  have ht := hw.2.2
  rcases sq_eq_one_iff.mp (unit_sq hi) with rfl|rfl
  · obtain ⟨ha,hb⟩ := zero_jets hw.1 hw.2.1 hg (by omega) hh (by omega)
    obtain ⟨hd,he,hx,hb',hg'⟩ := jet_pair ha hb (low_ne _) (low_ne _) hh
    exact ⟨_,by rw [hd,he],by omega,by rw [hx,hb',one_mul],hg'⟩
  obtain ⟨_,_,hd,he,hx,hb,hg'⟩ := tie_block hw hg hh (by omega) hy
  obtain ⟨ha,hj⟩ := hg'.jets
  have hc := after_equal (he.trans hd.symm) (by omega : 20*depth w ≤ _) (hw.aux_twenty hd)
  have hv : Van (A (S w++[1])-B (S w)) (2*depth (S w)) := by
    rw [A,U_append_sign _ (Or.inl rfl),sub_right_comm,sub_self]
    exact (Van.zero _).sub (((depth_first _).1.pow 2).left _)
  obtain ⟨hd',he',hx',hb',hg''⟩ := jet_pair (hj.transfer hv (by omega))
    (ha.third.transfer hc (by omega)) (high_ne _) (low_ne _) hh
  exact ⟨_,by omega,by omega,by rw [hx',hb',hx,hb]; decide,hg''⟩

end WittCarryAtlas.Binomial
