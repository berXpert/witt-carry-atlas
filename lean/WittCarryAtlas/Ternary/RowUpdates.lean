import WittCarryAtlas.Ternary.RowFamilies
import WittCarryAtlas.Ternary.RunPowers

/-! # Corrections and initial data for the genuine normalized rows -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {b a : 𝔽} {N k i j s t h n m : ℕ}

abbrev evenCost (w : List 𝔽) (b : 𝔽) (k : ℕ) := delta w b (2*k)
abbrev oddCost (w : List 𝔽) (b : 𝔽) (k : ℕ) := delta w b (2*k+1)

theorem even_update (w : List 𝔽) (b : 𝔽) :
    update (evenRows (w++[b])) (oddRows w) (evenCost w b) :=
  fun _ _ => wordGhost_append w b _ _

theorem odd_update (w : List 𝔽) (b : 𝔽) :
    update (oddRows (w++[b])) (nextRow (evenRows w)) (oddCost w b) := by
  intro k N
  rw [nextRow, evenRows, Nat.mul_succ]
  exact wordGhost_append w b _ _

private theorem unit_test (w : List 𝔽) (hb : b ≠ 0) (j : ℕ) :
    AtWeight (delta w b j) (depth w*H (j+1)) (if j%2 = 0 then b else -b) := by
  have hh := (scalar_unit_at hb j).comp (depth_first w).1 (depth_pos w)
  rw [pow_H,unit_sq (depth_first w).2.2,mul_one] at hh
  exact hh

theorem unit_even_cost (w : List 𝔽) (hb : b ≠ 0) :
    marks (evenCost w b) 0 (2*depth w) b := by
  intro k _
  have he := unit_test w hb (2*k)
  rw [if_pos (by omega), H_odd,← mul_assoc,mul_comm (depth w)] at he
  exact he

theorem unit_odd_cost (w : List 𝔽) (hb : b ≠ 0) :
    marks (oddCost w b) 0 (4*depth w) (-b) := by
  intro k _
  have he := unit_test w hb (2*k+1)
  rw [if_neg (by omega), H_even,← mul_assoc,mul_comm (depth w)] at he
  exact he

private theorem scalar_zero_low (hi : i < 3^j) : AtWeight (scalarD j 0) i 0 := by
  intro t ht
  rw [scalarD_zero_digit,coeff_sub,coeff_C_mul_X_pow,coeff_C_mul_X_pow,
    if_neg (by rw [pow_succ]; omega),if_neg (by omega)]
  exact ⟨0,by simp,by simp⟩

theorem zero_cost_low (hi : i < depth w * 3^j) : AtWeight (delta w 0 j) i 0 := by
  have hs : AgreeThrough 3 (3^j-1) (scalarD j 0) 0 := by
    have hp : 0 < 3^j := by positivity
    intro n hn
    obtain ⟨z,hz,he⟩ := scalar_zero_low (j := j) (i := n) (by omega) n le_rfl
    rw [coeff_zero,sub_zero]
    have hh := (negligible_int (p := 3) z).mpr (by simpa using he)
    simpa using (negligible 3).add_mem hz hh
  have hp : 0 < 3^j := by positivity
  have he := hs.comp_zeroLift (depth_first w).1 (M := i)
    (by rw [Nat.sub_add_cancel hp,mul_comm]; exact hi)
  rw [zero_comp] at he
  exact AtWeight.congr (fun _ _ => ⟨0,by simp,by simp⟩) he

theorem zero_even_cost (ht : t < 9*depth w) : above (evenCost w 0) 1 t := by
  intro k hk i hi
  apply zero_cost_low
  rw [two_mul,pow_add,← mul_assoc]
  have hh := Nat.mul_le_mul_left (depth w) (Nat.pow_le_pow_right (by decide : 0 < 3) hk)
  have hg := Nat.mul_lt_mul_of_pos_right (show t < 3*(depth w*3^k) by norm_num at hh; omega)
    (show 0 < 3^k by positivity)
  rw [mul_assoc 3] at hg; omega

theorem zero_odd_cost (ht : t < 9*depth w) : above (oddCost w 0) 0 t := by
  intro k _ i hi
  apply zero_cost_low
  rw [show 2*k+1 = k+1+k by omega,pow_add _ (k+1),← mul_assoc]
  have hh := Nat.mul_le_mul_left (depth w)
    (Nat.pow_le_pow_right (by decide : 0 < 3) (show 1 ≤ k+1 by omega))
  have hg := Nat.mul_lt_mul_of_pos_right (show t < 3*(depth w*3^(k+1)) by norm_num at hh; omega)
    (show 0 < 3^k by positivity)
  rw [mul_assoc 3] at hg; omega

theorem zero_depth_eq (ho : AtWeight (oddRows w 0) (depth w) 0) :
    depth (w++[0]) = depth w := by
  have hz := (scalar_zero_at 0).comp (depth_first w).1 (depth_pos w)
  simp only [H,mul_one,if_pos,pow_one,neg_one_mul] at hz
  have hh := (ho.sub hz).congr (wordGhost_append w 0 0 _)
  rw [zero_sub,neg_neg] at hh
  obtain ⟨hv,he⟩ := row_zero_iff.mp hh
  exact ENat.coe_inj.mp ((d_eq_natTrailingDegree _).symm.trans
    (First.order ⟨hv,he,(depth_first w).2.2⟩))

theorem zero_depth_gt (ho : AtWeight (oddRows w 0) h 0) (hh : h < depth w) :
    h < depth (w++[0]) := by
  have hz := zero_cost_low (w := w) (j := 0) (i := h) (by simpa)
  have ht := (ho.sub hz).congr (wordGhost_append w 0 0 _)
  rw [sub_zero] at ht
  obtain ⟨hv,he⟩ := row_zero_iff.mp ht
  have hl := le_trans hv (d_eq_natTrailingDegree (w++[0])).le
  rw [ENat.coe_le_coe] at hl
  exact lt_of_le_of_ne hl fun he' => (depth_first _).2.2 (he' ▸ he)

private theorem initial_test (hi : i < 3^j) (hh : i < H (j+1)) :
    AtWeight (wordGhost [] j) i 0 := by
  rw [wordGhost_empty]
  have h := (scalar_unit_at (b := 1) one_ne_zero j).lower hh
  simpa using (scalar_zero_low hi).sub h

theorem initial_even : above (evenRows []) 1 4 := by
  intro k hk i hi
  have hq : 0 < 3^k := by positivity
  apply initial_test
  · rw [two_mul,pow_add]
    have ht := Nat.pow_le_pow_right (by decide : 0 < 3) hk
    have := Nat.mul_le_mul_right (3^k) ht
    change 3*3^k ≤ 3^k*3^k at this; omega
  · rw [H_odd]; omega

theorem initial_odd : above (oddRows []) 0 8 := by
  intro k _ i hi
  have hq : 0 < 3^k := by positivity
  apply initial_test
  · rw [two_mul,pow_succ,pow_add]
    have hp : 1 ≤ 3^k := Nat.one_le_pow _ _ (by decide)
    have := Nat.mul_le_mul_right (3^k) hp
    omega
  · rw [H_even]; omega

theorem initial_depth : depth [] = 1 := by
  have h := (d_all_zero 0).symm.trans (d_eq_natTrailingDegree _)
  exact (ENat.coe_inj.mp (show ((1 : ℕ) : ℕ∞) = ↑(depth []) from h)).symm

end WittCarryAtlas.Ternary
