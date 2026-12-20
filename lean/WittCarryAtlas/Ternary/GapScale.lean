import WittCarryAtlas.Ternary.DivisibilityWindows
import WittCarryAtlas.Ternary.GapCoefficients

/-! # Shifting the auxiliary coordinate and repeating after two zeros -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v : 𝔽} {s n h : ℕ}

variable {m D : ℕ}

/-- Only the integral representatives at indices divisible by three
are transported. The field cube enters after passage to these lifts. -/
theorem Through.expand_low {f : ℚ[X]} {x : 𝒫} (ht : Through (n/3) f x) :
    Through n (expand ℚ 3 f) (x^3) := by
  intro i hi
  rw [← expand_cube,coeff_expand (by decide : 0 < 3),coeff_expand (by decide : 0 < 3)]
  split
  · exact ht _ (by omega)
  · exact ⟨0,by simp,by simp⟩

theorem Safe.shift_aux (hs : Safe w) (hq : 2*n < 9*Q w) (hd : n < 9*depth w)
    (ha : n < 9*depth (w++[0])) (hb : n < 3*secondDepth (w++[0])) :
    Van (auxC (w++[0]) - B w^3) (n+1) := by
  have hz := zero_cost_low (w := w) (j := 2) (i := n) (by norm_num; omega)
  have hv : Through n (delta w 0 2) 0 := by
    intro i hi
    obtain ⟨z,hz,he⟩ := hz i hi
    exact ⟨z,hz,by simpa using he⟩
  have hx := (Through.expand_low (n := n) (ghost_B_below (w := w) (by omega))).transfer
    (hs.five_rows.2.1 n hq)
  have he := (hx.sub hv).transfer (wordGhost_append w 0 2 n)
  rw [sub_zero] at he
  exact (ghost_two_C_of_van _ (depth_first _).1 (second_first _).1 ha hb).unique he

theorem Safe.zero_Q (hs : Safe w) (hn : ¬unitEnd w) : 4*depth w < 3*Q w := by
  have := depth_pos w
  rcases hs.zero_class hn with ⟨_,_,hq⟩|⟨h,_,hl,_,hq,_⟩|⟨h,_,_,_,hq⟩ <;> omega

theorem Safe.Q_lower (hs : Safe w) : min (depth w) (secondDepth w) ≤ Q w := by
  by_cases hw : unitEnd w
  · have := hw.scales.2
    omega
  have := hs.zero_Q hw
  omega

theorem Safe.zero_again (hs : Safe (w++[0])) : Safe (twoZeros w) :=
  safe_zero.mpr ⟨hs,fun h => no_unit_zero w h.1⟩

theorem Safe.zero_limit (hs : Safe (w++[0])) :
    2*depth (w++[0]) < 3*depth w := by
  by_cases hw : unitEnd w
  · exact lt_of_not_ge (mt (exceptional_iff hw).1.mpr (safe_zero.mp hs).2)
  have := (hs.prefix.zero_class hw).advance.2.1
  have := depth_pos w
  omega

theorem Safe.double_depth (hs : Safe (w++[0])) : depth (twoZeros w) = depth (w++[0]) :=
  (hs.zero_class (no_unit_zero w)).advance.2.1

theorem Safe.double_aux (hs : Safe (w++[0])) (hm : depth (w++[0]) = m) :
    Van (auxC (twoZeros w)) (6*m) := by
  have hp := depth_pos (w++[0])
  have hq := hs.zero_Q (no_unit_zero w)
  have hd := hs.double_depth
  unfold twoZeros at hd
  have hi := hs.zero_again.high_zero
  have he := hs.high_zero
  have h := hs.shift_aux (n := 6*m-1) (by omega) (by omega) (by omega) (by omega)
  unfold twoZeros
  convert (h.cut (by omega : 6*m ≤ _)).add
    (((second_first (w++[0])).1.pow 3).cut (by omega)) using 1
  ring

/-- Work up to and including 3D, but strictly below 4m. -/
theorem Safe.double_K (hs : Safe (w++[0])) (hm : depth (w++[0]) = m)
    (hd : depth w = D) :
    Van (K (twoZeros w) + A w^3) (min (4*m) (3*D+1)) := by
  let k := min (4*m) (3*D+1)
  have hp := depth_pos (w++[0])
  have he := hs.high_zero
  have hq := hs.prefix.Q_lower
  have hlt : 2*(k-1) < 9*Q w := by
    unfold k
    by_cases h : depth w = secondDepth w
    · have := depth_pos w
      omega
    have := zero_unequal h
    omega
  have hl := hs.zero_limit
  have hc := hs.prefix.shift_aux hlt (by unfold k; omega) (by unfold k; omega)
    (by unfold k; omega)
  have ha := (depth_first (w++[0])).1
  have hb := (second_first (w++[0])).1
  have hx := (ha.mul hb).mul (ha.add (hb.cut (by omega)))
  have ht := ((hc.cut (by omega : k ≤ _)).sub (hx.cut (by unfold k; omega))).sub
    ((hb.pow 3).cut (by unfold k; omega))
  rw [K,twoZeros,B_append_zero,show A (w++[0]++[0]) = A (w++[0])+B (w++[0]) from
    U_append_zero _,add_pow_char]
  have eq : A (w++[0])^3 = A w^3+B w^3 := by
    rw [show A (w++[0]) = A w+B w from U_append_zero _,add_pow_char]
  rw [eq]
  convert ht using 1
  ring


/-- Keep the square of the second response even below the usual 3m threshold. -/
theorem repeat_with_square (hb : b ≠ 0) (he : 2*depth w < secondDepth w) :
    Van (A (w++[b,b]) - (auxC w - A w^2*K w - C b * B w^2)) (6*depth w) := by
  have ha := (depth_first w).1
  have hj := (second_first w).1
  have h := (((Van.zero (6*depth w)).sub ((ha.pow 7).cut (by omega))).sub
    (((ha.pow 8).left (C b)).cut (by omega)))
  have ht := (h.add ((((ha.pow 2).left (C b)).mul (hj.pow 2)).cut (by omega))).sub
    (((ha.pow 4).mul hj).cut (by omega))
  rw [A_repeat_sign _ (sq_eq_one_iff.mp (unit_sq hb))]
  convert ht using 1
  ring

theorem Safe.double_window (hs : Safe (w++[0])) (hm : depth (w++[0]) = m)
    (hd : depth w = D) (hb : b ≠ 0) :
    Van (A (twoZeros w++[b,b]) - A (twoZeros w)^2*A w^3)
      (min (6*m) (2*m+3*D+1)) := by
  have hl := hs.zero_limit
  have hz := hs.double_depth.trans hm
  have ha := (depth_first (twoZeros w)).1
  have hk := hs.double_K hm hd
  have hj : Van (B (twoZeros w)) (min (3*m) (3*D)) := by
    have hx := ((depth_first w).1.pow 3).cut (by omega : min (3*m) (3*D) ≤ _)
    have h := ((hk.cut (by omega)).sub hx).add ((ha.pow 3).cut (by omega))
    simpa only [K,add_sub_cancel_right,sub_add_cancel] using h
  have hx := (ha.pow 2).mul hk
  have hr := repeat_with_square hb (show 2*depth (twoZeros w) < secondDepth (twoZeros w)
    from hs.zero_again.high_zero)
  apply (hr.cut (by omega : min (6*m) (2*m+3*D+1) ≤ _)).trans
  have ht := (((hs.double_aux hm).cut (by omega : min (6*m) (2*m+3*D+1) ≤ _)).sub
    (hx.cut (by omega))).sub (((hj.pow 2).left (C b)).cut (by omega))
  convert ht using 1
  ring

theorem Van.depth_le {i : ℕ} (h : Van (A w) i) : i ≤ depth w :=
  ENat.coe_le_coe.mp (le_trans h (d_eq_natTrailingDegree _).le)

theorem repeat_second (hb : b ≠ 0) (he : 2*depth w < secondDepth w)
    (hd : 4*depth w < depth (w++[b,b])) :
    secondDepth (w++[b,b]) = 6*depth w ∧ secondSign (w++[b,b]) = -b := by
  obtain ⟨hx,hs⟩ := depth_high he hb
  rw [show w++[b,b] = w++[b]++[b] by simp] at hd ⊢
  have ht := (cancelsAt_iff.mp (show cancelsAt (w++[b]) b from ⟨hb,by omega⟩)).1
  obtain ⟨hy,hc⟩ := (after_unit w hb).reset hb (by rw [ht]; omega)
  exact ⟨by omega,by rw [secondSign,hy,hc,hs]⟩


/-- The second order and its sign are independent of which side
of the threshold supplies the first order. -/
theorem Safe.double_repeat (hs : Safe (w++[0])) (hm : depth (w++[0]) = m)
    (hd : depth w = D) (hb : b ≠ 0) :
    let z := twoZeros w++[b,b]
    secondDepth z = 6*m ∧ secondSign z = -b ∧
    (3*D < 4*m → depth z = 2*m+3*D ∧ lowSign z = lowSign w) ∧
    (4*m ≤ 3*D → 6*m ≤ depth z) := by
  have hz := hs.double_depth.trans hm
  have hl := hs.zero_limit
  have hp := depth_pos (w++[0])
  have hy := hs.double_window hm hd hb
  have hf := ((depth_first (twoZeros w)).pow 2).mul ((depth_first w).pow 3)
  rw [unit_sq (depth_first _).2.2,one_mul,(by decide : ∀ x : 𝔽, x^3=x) _,hz,hd] at hf
  have hv : min (6*m) (2*m+3*D) ≤ depth (twoZeros w++[b,b]) := by
    apply Van.depth_le
    convert (hy.cut (by omega : min (6*m) (2*m+3*D) ≤ _)).add (hf.1.cut (by omega)) using 1
    ring
  have hr := repeat_second (w := twoZeros w) hb hs.zero_again.high_zero (by omega)
  rw [hz] at hr
  dsimp only
  refine ⟨hr.1,hr.2,?_,fun hi => by omega⟩
  intro hi
  simpa only [lowSign,hd] using (hf.congr hy (by omega)).depth_sign

end WittCarryAtlas.Ternary
