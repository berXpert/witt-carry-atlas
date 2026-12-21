import WittCarryAtlas.Ratios.Opening

/-! # Transport of the fourth-row comparison to a two-term correction -/
noncomputable section
open Polynomial
namespace WittCarryAtlas.Ratios
open Witt Ternary
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {b a : 𝔽} {m n k r N : ℕ}
variable {x y z u v j h t : 𝒫}
set_option maxHeartbeats 1200000

theorem zero_delta (hN : N < 3^k*depth w) :
    Through N (delta w 0 k) 0 := by
  have h := zero_cost_low (w := w) (j := k) (i := N) (by rw [mul_comm]; exact hN)
  intro i hi
  obtain ⟨z,hz,he⟩ := h i hi
  exact ⟨z,hz,by simpa using he⟩

theorem fourth_cube (hw : Range w) (hr : rowAgree w 2 N)
    (hc : N < 3*(2*depth w+secondDepth w)) :
    Through N (wordGhost w 4) (B (Z w)^3) := by
  have hl := hw.2.1
  have hu := hw.2.2
  have ha := (depth_first w).1
  have hb := (second_first w).1
  have ht := ghost_two_C_of_van w ha hb (N := N/3) (by omega) (by omega)
  have he := (Through.expand_low (n := N) ht).transfer hr
  apply he.change
  have hv : Van (auxC w-B (Z w)) (depth w+secondDepth w+depth w) := by
    rw [Z,B_append_zero,sub_sub_cancel]
    exact (ha.mul hb).mul (ha.add (hb.cut (by omega)))
  exact fun i hi => hv.cube.eq _ (by omega)

theorem Admissible.fourth (hw : Admissible w) :
    Through (4*depth w+3*secondDepth w) (wordGhost w 4) (B (Z w)^3) := by
  have hp := depth_pos w
  have hl := hw.2.1
  by_cases hh : 5*depth w ≤ 3*secondDepth w
  · exact fourth_cube hw.range (hw.precision hh).2 (by omega)
  have ht : AtWeight (evenRows w 2) (4*depth w+3*secondDepth w) 0 := by
    have hg := hw.1.regular.invariants.1
    split at hg
    · obtain ⟨_,_,hg⟩ := hg
      exact (hg 2 (by decide)).lower (by norm_num; omega)
    · exact hg 2 (by decide) _ (by norm_num; omega)
  have hu := hw.range.start.2.1
  have hb := ((second_first (Z w)).1.pow 3)
  intro i hi
  obtain ⟨z,hz,he⟩ := ht i hi
  rw [le_order_iff.mp hb i (by omega)]
  exact ⟨z,hz,by simpa using he⟩

theorem Range.fourth_next (hw : Range w) :
    Through (12*depth (I w)-1) (wordGhost (I w) 4) (B (Z (I w))^3) := by
  obtain ⟨hz,_,hd,he,_⟩ := hw.start
  have hl := hw.2.1
  have hu := hw.2.2
  have hp := depth_pos w
  apply fourth_cube hw.next _ (by omega)
  have ht := hw.1.regular.invariants.2.2.1 2 le_rfl
  norm_num at ht
  apply rowAgree.shift (w := Z w) (b := 1)
  · apply rowAgree.shift (w := w) (b := 0)
    · exact ht.mono (by omega)
    · simp only [cutoff,ite_true]; norm_num only [Nat.reducePow,Nat.reduceAdd]; omega
  · simp only [cutoff,if_neg one_ne_zero,triplingLimit]; omega

def Drift (w : List 𝔽) (r : ℕ) :=
  Van (auxC (I w) - (A (I w)^3+A (Z w)^10+A (Z w)^11)) r

theorem open_A (w : List 𝔽) : A (I w) = B (Z w) - A (Z w)^2 := by
  unfold I A
  rw [U_append_sign _ (Or.inl rfl),map_one,one_mul]

theorem Range.drift (hw : Range w) (hn : N < 12*depth w)
    (hc : Through N (wordGhost w 4) (B (Z w)^3)) : Drift w (N+1) := by
  obtain ⟨hz,_,hd,he,_⟩ := hw.start
  have ht := (hc.sub (zero_delta (w := w) (k := 3) (by norm_num; omega))).transfer
    (wordGhost_append w 0 3 N)
  rw [sub_zero] at ht
  have hh := (ht.sub (delta_two_window (w := Z w) (b := 1) one_ne_zero (by omega))).transfer
    (wordGhost_append (Z w) 1 2 N)
  have hu := (ghost_two_C_of_van (I w) (depth_first _).1 (second_first _).1
    (N := N) (by omega) (by omega)).unique hh
  unfold Drift
  rw [open_A,sub_pow_char,← pow_mul]
  apply hu.rewrite_poly
  rw [map_one]
  ring

theorem Range.shift_one (hw : Range w) (hn : N < 12*secondDepth w) (hn' : N < 21*depth w) :
    rowAgree (I w) 1 N := by
  have hz := hw.start.1
  have hl := hw.2.1
  have hu := hw.2.2
  have ht := hw.1.regular.invariants.2.2.2 1 le_rfl
  norm_num at ht
  apply rowAgree.shift (w := Z w) (b := 1)
  · apply rowAgree.shift (w := w) (b := 0)
    · exact ht.mono (by omega)
    · simp only [cutoff,ite_true]; norm_num only [Nat.reducePow,Nat.reduceAdd]; omega
  · simp only [cutoff,if_neg one_ne_zero,triplingLimit]; omega

end WittCarryAtlas.Ratios
