import WittCarryAtlas.Ternary.ReturnLaw

/-! # The scalar correction after two zeros, via an integral ghost window -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v i : 𝔽} {s n h : ℕ}
variable {j m k : ℕ}
variable {x y z t : 𝒫} {l : List 𝔽}
variable {N : ℕ} {g : 𝒫}

def At17 (w : List 𝔽) := EntryBase w ∧ 9*secondDepth w = 17*depth w
abbrev zz (w : List 𝔽) := twoZeros w
abbrev start17 (w : List 𝔽) (b : 𝔽) := zz w ++ [-b]
abbrev mid17 (w : List 𝔽) (b : 𝔽) := start17 w b ++ [b]
abbrev source17 (w : List 𝔽) (b : 𝔽) := mid17 w b ++ [b,b]
abbrev end17 (w : List 𝔽) (b : 𝔽) := repeatAt (source17 w b) b

private def lowD (d : ℤ) (i : ℕ) : ℚ :=
  (d : ℚ)^i/(i+1) * ((Nat.fast_choose 26 i : ℚ) - Nat.fast_choose 8 i) -
    ((if i+1 = 6 then (d : ℚ) else 0) - (if i+1 = 10 then (d : ℚ) else 0) -
      (if i+1 = 11 then (1:ℚ) else 0))

private theorem scalar_window {d : ℤ} (hd : d = 1 ∨ d = -1) :
    AgreeThrough 3 11 (scalarD 2 d) (C (d : ℚ)*X^6-C (d : ℚ)*X^10-C 1*X^11) := by
  have ht : ∀ i : Fin 11, ¬3 ∣ (lowD d i.val/3).den := by
    rcases hd with rfl|rfl <;> decide +kernel
  intro i hi
  rw [coeff_sub,coeff_sub,coeff_C_mul_X_pow,coeff_C_mul_X_pow,coeff_C_mul_X_pow]
  cases i with
  | zero => simp [scalarD_constant]
  | succ i =>
    rw [scalarD_coeff_choose hd 2 (by omega),Nat.choose_eq_fast_choose,
      Nat.add_sub_cancel_right,Nat.cast_add,Nat.cast_one]
    change lowD d i ∈ negligible 3
    have h := ht ⟨i,by omega⟩
    exact negligible_iff_multiple.mpr ⟨lowD d i/3,⟨_,h,_,Rat.mul_den_eq_num _⟩,by push_cast; ring⟩

theorem delta_two_window (hb : b ≠ 0) (hn : N < 12*depth w) :
    Through N (delta w b 2) (C b*A w^6-C b*A w^10-A w^11) := by
  have h := (scalar_window (digitLift_sign hb)).comp_zeroLift (depth_first w).1 hn
  let f := C (digitLift b)*zeroLift (A w)^6 - C (digitLift b)*zeroLift (A w)^10 - zeroLift (A w)^11
  have he : (C (digitLift b : ℚ)*X^6-C (digitLift b : ℚ)*X^10-C 1*X^11).comp
      (rational (zeroLift (A w))) = rational f := by
    simp [f,rational]
  rw [he] at h
  have ht := (through_int f N).transfer h
  simpa only [f,map_sub,map_mul,map_pow,reduce_zeroLift,show reducePoly 3 (C (digitLift b)) =
    C b by rw [reducePoly,coe_mapRingHom,map_C,Int.coe_castRingHom]; exact congrArg C (cast_digitLift b)] using ht

theorem At17.zeros (hw : At17 w) :
    Safe (zz w) ∧ depth (zz w) = depth w ∧ lowSign (zz w) = lowSign w ∧
      secondDepth (zz w) = 5*depth w := by
  have he := hw.2
  have hp := depth_pos w
  have hr := hw.1.2.1.regular
  obtain ⟨hd,ha⟩ := hr.two_keeps (by omega)
  exact ⟨hw.1.zero.1.zero_again,hd,ha,(hr.two_above (by omega)).1⟩

theorem At17.aux_zero (hw : At17 w) : Van (auxC (zz w)) (9*depth w) := by
  have hs := hw.1.zero.1
  have hd := hw.1.zero.2.1
  have he := hw.1.zero.2.2.2
  have hq := (zero_scales w).2
  have hn := hw.1.2.2
  have hp := depth_pos w
  have hf := hw.zeros.2.2.2
  have hz := hw.zeros.2.1
  unfold zz twoZeros at hf hz
  have hv := hs.shift_aux (n := 9*depth w-1) (by omega) (by omega) (by omega) (by omega)
  exact hv.perturb (((second_first _).1.pow 3).cut (by omega)) (by omega)

theorem At17.first_unit (hw : At17 w) (hb : b ≠ 0) :
    Safe (start17 w b) ∧ depth (start17 w b) = 2*depth w ∧
    secondDepth (start17 w b) = 4*depth w := by
  obtain ⟨hs,hd,_,he⟩ := hw.zeros
  have hp := depth_pos w
  have hn := neg_ne_zero.mpr hb
  have hx := (depth_high (w := zz w) (by omega) hn).1
  have hv := unit_terms (w := zz w) (n := 5*depth w) hn (by omega) (by omega) (by omega)
  have hz := depth_first (zz w)
  have hh : Van (B (start17 w b) - C (-b)*A (zz w)^4) (5*depth w) := by
    apply ((hv.add (hw.aux_zero.cut (by omega))).add ((hz.1.pow 5).cut (by omega))).rewrite_poly
    unfold start17; ring
  have hy := (((hz.pow 4).scale hn).congr hh (by omega)).second_sign.1
  exact ⟨hs.unit hn,by unfold start17; omega,by omega⟩


/-- Shift the comparison on u0 twice. The scalar at the intervening zero
starts at 27 times the depth, so no divided ninth powers need separating. -/
theorem At17.ghost_low (hw : At17 w) (hn : N < 12*depth w) :
    Through N (wordGhost (zz w) 3) 0 := by
  have hd := hw.1.zero.2.1
  have hs := hw.1.zero.1
  have he := hw.1.zero.2.2.2
  have hp := (zero_scales w).1
  have h := hw.2
  have hg := hw.1.shift (n := 4*depth w) (by omega) (by omega)
  have hv : Van (auxC (w++[0])) (4*depth w) :=
    hg.perturb (((second_first _).1.pow 3).cut (by omega)) le_rfl
  have hx := ghost_two_C_of_van (w++[0]) (N := N/3) (depth_first _).1
    (second_first _).1 (by omega) (by omega)
  have ht : Through (N/3) (wordGhost (w++[0]) 2) 0 := by
    apply hx.change
    intro i hi
    rw [coeff_zero]; exact le_order_iff.mp hv i (by omega)
  have hf := (Through.expand_low (n := N) ht).transfer (hs.five_rows.2.2.1 N (by omega))
  have hz : Through N (delta (w++[0]) 0 3) 0 := by
    intro i hi
    obtain ⟨q,hq,hr⟩ := zero_cost_low (w := w++[0]) (j := 3) (i := N)
      (by norm_num; omega) i hi
    exact ⟨q,hq,by simpa using hr⟩
  have hh := (hf.sub hz).transfer (wordGhost_append (w++[0]) 0 3 N)
  simpa only [sub_zero,zero_pow (by decide : 3 ≠ 0)] using hh

theorem At17.aux_start (hw : At17 w) (hb : b ≠ 0) :
    let z := A (zz w)
    Van (auxC (start17 w b) - (C b*z^6-C b*z^10+z^11)) (12*depth w) := by
  have hp := depth_pos w
  have hd := hw.zeros.2.1
  obtain ⟨_,hx,he⟩ := hw.first_unit hb
  let N := 12*depth w-1
  have hn : N < 12*depth w := by unfold N; omega
  have hc := delta_two_window (w := zz w) (N := N) (neg_ne_zero.mpr hb) (by omega)
  have ht := ((hw.ghost_low hn).sub hc).transfer (wordGhost_append (zz w) (-b) 2 N)
  have hh := ghost_two_C_of_van (start17 w b) (N := N) (depth_first _).1
    (second_first _).1 (by omega) (by omega)
  apply ((hh.unique ht).cut (show 12*depth w ≤ N+1 by unfold N; omega)).rewrite_poly
  dsimp only
  rw [map_neg]; ring

end WittCarryAtlas.Ternary
