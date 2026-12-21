import WittCarryAtlas.Ratios.Factor
import WittCarryAtlas.Ratios.Drift

/-! # Polynomial windows for one repetition -/
noncomputable section
open Polynomial
namespace WittCarryAtlas.Ratios
open Witt Ternary
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {b a : 𝔽} {m n k r N : ℕ}
variable {x y z u v j h t : 𝒫}
set_option maxHeartbeats 1200000

theorem zero_A (w : List 𝔽) : A (Z w) = A w + B w := U_append_zero w

theorem pair_A (w : List 𝔽) : A (S w) = B (I w) - A (I w)^2 := by
  rw [S,A,U_append_sign _ (Or.inl rfl),map_one,one_mul]

theorem Range.next_drift (hw : Range w) : Drift (I w) (12*depth (I w)) := by
  have := depth_pos (I w)
  simpa only [Nat.sub_add_cancel (by omega : 1 ≤ 12*depth (I w))] using
    hw.next.drift (by omega) hw.fourth_next

theorem Range.next_aux (hw : Range w) :
    Van (auxC (Z (I w)) - B (I w)^3) (16*depth w) := by
  have hp := depth_pos w
  have hl := hw.2.1
  obtain ⟨_,_,hd,he,_⟩ := hw.start
  obtain ⟨hz,hj,_⟩ := hw.next.start
  let N := 16*depth w-1
  have ha := hw.shift_one (N := N) (by unfold N; omega) (by unfold N; omega)
  have hx := (Through.expand_low (n := N) (ghost_B_below (w := I w)
    (by unfold N; omega))).transfer ha
  have hv := zero_delta (w := I w) (k := 2) (N := N) (by change N < 9*depth (I w); unfold N; omega)
  have ht := (hx.sub hv).transfer (wordGhost_append (I w) 0 2 N)
  rw [sub_zero] at ht
  exact ((ghost_two_C_of_van (Z (I w)) (depth_first _).1 (second_first _).1
    (N := N) (by unfold N; omega) (by unfold N; omega)).unique ht).cut (by unfold N; omega)

theorem Drift.next_K (hh : Drift w r) (hw : Range w) (hr : r ≤ 12*depth w) :
    Van (K (Z (I w)) - (A (Z w)^10+A (Z w)^11-A (I w)*B (I w)*A (Z (I w)))) r := by
  have he := hw.start.2.2.2.1
  have hb := ((second_first (I w)).1.pow 3).cut (m := r) (by omega)
  rw [K,zero_A,add_pow_char,Z,B_append_zero]
  apply (Van.sub hh hb).rewrite_poly
  ring

theorem Drift.K_bound (hh : Drift w r) (hw : Range w) (hr : 8*depth w ≤ r) :
    Van (K (Z (I w))) (4*depth (I w)) := by
  obtain ⟨hz,_,hd,he,_⟩ := hw.start
  have hu := hw.next.start.1
  have ha := (depth_first (Z w)).1
  have hv := (((depth_first (I w)).1.mul (second_first (I w)).1).mul
    (depth_first (Z (I w))).1)
  apply (Drift.next_K (w := w) (r := 4*depth (I w)) (Van.cut hh (by omega)) hw
    (by omega)).perturb _ le_rfl
  exact (((ha.pow 10).cut (by omega)).add ((ha.pow 11).cut (by omega))).sub (hv.cut (by omega))

theorem Drift.last_B (hh : Drift w r) (hw : Range w) (hr : 8*depth w ≤ r) :
    Van (B (S w) - (-(A (Z w)^6))) (8*depth w) := by
  obtain ⟨hz,hj,hd,he,_⟩ := hw.start
  have hl := hw.2.1
  have ha := (depth_first (Z w)).1
  have hv := (depth_first (I w)).1
  have ht := unit_terms (w := I w) (b := 1) (n := 8*depth w) one_ne_zero
    (by omega) (by omega) (by omega)
  have hc := ((ht.add (Van.cut hh hr)).add
    (((hv.pow 4).left (C 1)).cut (by omega))).add ((hv.pow 5).cut (by omega))
  have hg := ((hc.add (((second_first (Z w)).1.pow 3).cut (by omega))).add
    ((ha.pow 10).cut (by omega))).add ((ha.pow 11).cut (by omega))
  apply hg.rewrite_poly
  rw [open_A,sub_pow_char (p := 3)]
  unfold S
  ring

theorem Drift.last_A (hh : Drift w r) (hw : Range w) (hr : 8*depth w ≤ r) :
    Van (A (Y w) - (A (S w) - A (Z w)^6)) (8*depth w) := by
  rw [Y,zero_A]
  apply (hh.last_B hw hr).rewrite_poly
  ring

theorem Drift.core_window (hh : Drift w r) (hw : Range w)
    (hr : 8*depth w ≤ r) (hk : Van (K (Z w)) (4*depth w)) :
    Van (A (Y w) - core (A (Z w)) (auxC (Z w)) (K (Z w))) (8*depth w) := by
  have hz := hw.start.1
  have ha := (depth_first (Z w)).1
  have hb : Van (B (Z w)) (3*depth w) := by
    have h := Van.perturb hk ((ha.pow 3).cut (by omega : 3*depth w ≤ _)) (by omega)
    exact h.cut (by omega)
  have hv := (hh.last_A hw hr).sub ((ha.pow 8).cut (by omega))
  have ht := ((hv.add (((ha.pow 2).mul (hb.pow 2)).cut (by omega))).sub
    (((ha.pow 4).mul hk).cut (by omega))).sub ((hk.pow 2).cut (by omega))
  apply ht.rewrite_poly
  rw [show S w = Z w++[1,1] by simp [S,I],A_repeat_sign _ (Or.inl rfl),map_one,core,K]
  linear_combination -(A (Z w)^3*B (Z w) + A (Z w)^7)*three_zero

end WittCarryAtlas.Ratios
