import WittCarryAtlas.Ternary.Recurrence
import WittCarryAtlas.Ternary.OpposedStep
import WittCarryAtlas.Ternary.Residual

/-! # The incoming terms, including the short-center correction -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
local notation "Steps" => List (𝔽 × 𝔽)

open WittVector

private theorem shifted {r : WittVector 3 ℤ[X]} {N j m : ℕ}
    (h : Van (reducePoly 3 (r.coeff 0)) m) (hn : N < 3^(j+1)*m) :
    AgreeThrough 3 N (normalized (r.shift 1) j) (normalized r (j+1)) := by
  let u := zeroLift (reducePoly 3 (r.coeff 0))
  have hh := scaled_pow_congr (p := 3) (u := r.coeff 0) (v := u)
    (reduce_zeroLift _).symm (j+1)
  have ht : (m : ℕ∞) ≤ (rational u).trailingDegree := by
    apply le_order_iff.mpr
    intro i hi
    simp [rational,u,coeff_zeroLift, le_order_iff.mp h i hi]
  have hz : AgreeThrough 3 N (scaled 3 (j+1) (u^(3^(j+1)))) 0 := by
    intro i hi
    rw [scaled, map_pow, coeff_C_mul, le_order_iff.mp (order_pow_ge ht _) i (hi.trans_lt hn)]
    simp
  rw [normalized_shift]
  simpa only [sub_zero] using (AgreeThrough.refl 3 N (normalized r (j+1))).sub
    ((hh.agree N).trans hz)

private def lifted (w : List 𝔽) := row (integralSuffix 3 (w.map digitLift))

private theorem lifted_coeff (w : List 𝔽) (j : ℕ) :
    reducePoly 3 ((lifted w).coeff j) = (differenceRow w).coeff j := by
  rw [← WittVector.map_coeff, lifted, reduce_row, List.map_map,
    show (Int.castRingHom 𝔽) ∘ digitLift = id from funext cast_digitLift, List.map_id]

theorem ghost_one_B_of_van (w : List 𝔽) {N m : ℕ} (hv : Van (A w) m) (hn : N < 3*m) :
    Through N (wordGhost w 1) (B w) := by
  have hh : Van (reducePoly 3 ((lifted w).coeff 0)) m := by
    rw [lifted_coeff, (differenceRow_head w).1]; exact hv
  have ht := shifted (r := lifted w) (j := 0) hh hn
  rw [normalized_zero, shift_coeff, Nat.add_zero] at ht
  have he := (through_int _ _).transfer ht.symm
  rw [lifted_coeff, (differenceRow_head w).2] at he
  exact he

theorem ghost_one_B (w : List 𝔽) {N : ℕ} (hn : N < 3*W w) :
    Through N (wordGhost w 1) (B w) := ghost_one_B_of_van w (van_A _) hn

theorem ghost_two_C_of_van (w : List 𝔽) {N m n : ℕ} (ha : Van (A w) n) (hb : Van (B w) m)
    (hn : N < 9*n) (hm : N < 3*m) : Through N (wordGhost w 2) (auxC w) := by
  have hh : Van (reducePoly 3 ((lifted w).coeff 0)) n := by
    rw [lifted_coeff, (differenceRow_head w).1]; exact ha
  have ht : Van (reducePoly 3 (((lifted w).shift 1).coeff 0)) m := by
    rw [shift_coeff, Nat.add_zero, lifted_coeff, (differenceRow_head w).2]; exact hb
  have he := (shifted (r := (lifted w).shift 1) (j := 0) ht hm).trans
    (shifted (r := lifted w) (j := 1) hh hn)
  rw [normalized_zero, shift_coeff, shift_coeff, Nat.add_zero] at he
  have hg := (through_int _ _).transfer he.symm
  rw [lifted_coeff] at hg
  exact hg

theorem ghost_two_C (w : List 𝔽) {N m : ℕ} (hb : Van (B w) m)
    (hn : N < 9*W w) (hm : N < 3*m) : Through N (wordGhost w 2) (auxC w) :=
  ghost_two_C_of_van w (van_A w) hb hn hm

def incoming (l : List (List 𝔽)) (S : List 𝔽) :=
  C (-S.headD 0) * A (baseWord l)^H (S.length+3)

variable {l : List (List 𝔽)} {S : List 𝔽} {p : ℕ} {a b : 𝔽}

theorem left_sizes (hs : posEven S.length) :
    2*H (S.length+1) = 3*H S.length ∧ 2*H (S.length+3) = 9*H S.length := by
  obtain ⟨s,h⟩ : ∃ s, S.length = 2*s+2 := ⟨S.length/2-1,by unfold posEven at hs; omega⟩
  rw [H_shift (show 0 < S.length+1 by omega), h, H_even,
    show 2*s+2+1 = 2*(s+1)+1 by omega, H_odd, pow_succ]
  omega

theorem head_unit_of_pos (hu : 0 ∉ S) (hp : 0 < S.length) : S.headD 0 ≠ 0 := by
  cases S with
  | nil => contradiction
  | cons a l => simpa [List.headD] using (show a ≠ 0 by intro h; subst a; simp at hu)

theorem field_frob (a : 𝔽) (n : ℕ) : a^(3^n) = a := by
  induction n with
  | zero => simp
  | succ n ih => rw [pow_succ, pow_mul, ih, (show ∀ x : 𝔽, x^3 = x by decide) a]

theorem even_power_first {x : 𝒫} {y : 𝔽} (hx : First x p y) {n : ℕ} (hn : 0 < n) :
    First (x^H n) (H n*p) 1 := by
  cases n with
  | zero => contradiction
  | succ n =>
    have h := hx.pow (H (n+1))
    rwa [pow_H, unit_sq hx.2.2] at h

theorem left_terms (hv : validBlocks l) (hu : 0 ∉ S) (hs : posEven S.length)
    (hx : blockSign l ≠ 0) (hw : W (baseWord l ++ S) = 2*p) :
    let w := baseWord l ++ S
    First (B w) (3*p) (-S.headD 0) ∧ First (incoming l S) (9*p) (-S.headD 0) ∧
    Van (auxC w - A w^3) (7*p+1) := by
  let w := baseWord l ++ S
  have h1 : First (A (baseWord l)) (W (baseWord l)) (blockSign l) :=
    ⟨van_A _,blockSign_eq hv,hx⟩
  have hb := neg_ne_zero.mpr (head_unit_of_pos hu hs.1)
  have he := (even_power_first h1 (n := S.length+1) (by omega)).scale hb
  have hz := (even_power_first h1 (n := S.length+3) (by omega)).scale hb
  have ht := hw
  rw [W_run _ _ (base_boundary _) hu] at ht
  have h2 := congrArg (· * W (baseWord l)) (left_sizes hs).1
  have h3 := congrArg (· * W (baseWord l)) (left_sizes hs).2
  dsimp only at h2 h3
  rw [mul_assoc, mul_assoc 3, mul_comm (H S.length)] at h2
  rw [mul_assoc, mul_assoc 9, mul_comm (H S.length)] at h3
  rw [show H (S.length+1)*W (baseWord l) = 3*p by omega, mul_one] at he
  rw [show H (S.length+3)*W (baseWord l) = 9*p by omega, mul_one] at hz
  have hp : 0 < p := by have := W_pos (baseWord l ++ S); omega
  have hh := ghost_odd_window (base_boundary l) S (List.ne_nil_of_length_pos hs.1) hu
    (j := 1) (N := 3*p) (by unfold posEven at hs; omega) (by rw [mul_comm (W _)]; omega)
  have hB := he.congr ((ghost_one_B w (N := 3*p) (by unfold w; omega)).unique hh)
    (Nat.lt_succ_self _)
  refine ⟨hB,hz,?_⟩
  have hc := ghost_two hv S hu hs.1 (N := 7*p)
    (by rw [hw, width, if_neg (by unfold posEven at hs; omega)]; omega)
  exact (ghost_two_C w hB.1 (by unfold w; omega) (by omega)).unique hc

theorem first_pair_window (hu : 0 ∉ S) (hs : posEven S.length)
    (hw : W (baseWord l ++ S) = 2*p) (ha : a ≠ 0) (hb : b ≠ 0) :
    let v := baseWord (S::l)
    Van (A (v ++ [a,b]) - (incoming l S + C a*A v^4 + A v^5 - C b*A (v++[a])^2)) (12*p) := by
  let v := baseWord (S::l)
  have hw' : W v = 2*p := by unfold v; rw [baseWord,W_zero,hw]
  have ht := congrArg (W (baseWord l) * ·) (left_sizes hs).2
  dsimp only at ht
  rw [mul_left_comm _ 2, mul_left_comm _ 9, ← W_run _ _ (base_boundary _) hu, hw] at ht
  apply Van.of_eq
  intro i hi
  have hg := ghost_odd_window (base_boundary l) S (List.ne_nil_of_length_pos hs.1)
    hu (j := 3) (N := i) (by unfold posEven at hs; omega) (by omega)
  have hG : Through i (wordGhost v 2) (incoming l S) :=
    hg.transfer (ghost_after_zero _ (by decide : 0 < 2) (by rw [hw, show H 2 = 4 by rfl]; omega))
  have hd := (scalarD_odd_sharp (digitLift_sign ha) 0).comp_zeroLift (u := A v) (m := W v)
    (van_A v) (M := i) (by rw [hw']; norm_num; omega)
  let U := zeroLift (A v)
  have he : Through i (delta v a 1) (C (-a)*A v^4 - A v^5) := by
    have he := through_int (C (-digitLift a)*U^4 - U^5) i
    rw [map_sub (reducePoly 3), map_mul (reducePoly 3), map_pow (reducePoly 3), map_pow (reducePoly 3), show reducePoly 3 U = A v from reduce_zeroLift _,
      show reducePoly 3 (C (-digitLift a)) = C (-a) by
        simp only [reducePoly, coe_mapRingHom,map_C,Int.coe_castRingHom,Int.cast_neg,cast_digitLift]] at he
    apply he.transfer
    simpa [delta, U, rational, add_comp, mul_comp, pow_comp, sub_eq_add_neg] using hd
  have hA := (hG.sub he).transfer (wordGhost_append v a 1 i)
  have hW : W (v++[a]) = 4*p := by
    rw [W_run _ _ (base_boundary _) (by simp [Ne.symm ha]), hw', show H [a].length = 2 by rfl]; omega
  have hB := scalar_head_window (j := 0) (w := v++[a]) (N := i) hb
    (by rw [hW,show H 1 = 2 by rfl,show width 1 = 6 by rfl]; omega)
  have H0 := ((hA.sub hB).transfer (wordGhost_append _ _ 0 i)).head i le_rfl
  simp only [List.append_assoc, List.singleton_append, map_neg, scalarHead, H, if_true, v] at H0
  convert H0 using 2
  ring


theorem first_pair_error (hv : validBlocks l) (hu : 0 ∉ S) (hs : posEven S.length)
    (hx : blockSign l ≠ 0) (hw : W (baseWord l ++ S) = 2*p)
    (ha : a ≠ 0) (hb : b ≠ 0) :
    let w := baseWord l ++ S
    let v := baseWord (S::l)
    let y := A v
    let z := incoming l S
    let o := A (v++[a])
    let u := A (v++[a,b])
    Van (errJ o y a) (6*p) ∧ Van (errE u y z (a-b)) (10*p) ∧
    (a = b → Van (u-z-y^3*A w*B w) (11*p+1)) := by
  let w := baseWord l ++ S
  let v := baseWord (S::l)
  let y := A v
  have hp : 0 < p := by have := W_pos (baseWord l ++ S); omega
  have hy : Van y (2*p) := by
    have h := van_A v
    rwa [show W v = 2*p by unfold v; rw [baseWord,W_zero,hw]] at h
  have hL : Van (A w) (2*p) := by rw [← hw]; exact van_A _
  obtain ⟨hB,_,hC⟩ := left_terms hv hu hs hx hw
  have hY : y = A w + B w := (U_append_zero w)
  have hY3 : Van (B v - (y^3 - A w*B w*y)) (7*p+1) := by
    have he := hC.sub ((hB.1.pow 3).cut (show 7*p+1 ≤ 3*(3*p) by omega))
    change Van (B (w++[0]) - _) _
    rw [B_append_zero,hY,add_pow_char]
    convert he using 1
    unfold w
    ring
  have hV : Van (B v) (6*p) := by
    have ht := ((hy.pow 3).cut (show 6*p ≤ 3*(2*p) by omega)).sub
      (((hL.mul hB.1).mul hy).cut (by omega))
    simpa only [w, sub_add_cancel] using (hY3.cut (show 6*p ≤ 7*p+1 by omega)).add ht
  have hA : A (v++[a]) = B v-C a*y^2 :=
    U_append_sign v ((show ∀ x : 𝔽, x ≠ 0 → IsSign x by unfold IsSign; decide) a ha)
  have hh := first_pair_window hu hs hw ha hb
  have hsq : (A (v++[a]))^2 = B v^2 + C a*y^2*B v + y^4 := by
    rw [hA, sub_eq_add_neg, ternary_square, neg_sq, mul_pow, ← map_pow, unit_sq ha, map_one]
    ring
  change Van (errJ (A (v++[a])) y a) _ ∧ Van (errE (A (v++[a,b])) y _ (a-b)) _ ∧
    (a=b → Van (A (v++[a,b]) - incoming l S - y^3*A w*B w) _)
  refine ⟨by rw [errJ,hA,sub_add_cancel]; exact hV,?_,?_⟩
  · have ht := (hy.pow 5).cut (show 10*p ≤ 5*(2*p) by omega)
    have hk := ((hV.pow 2).cut (show 10*p ≤ 2*(6*p) by omega)).add
      ((((hy.pow 2).mul hV).left (C a)).cut (by omega))
    convert ((hh.cut (show 10*p ≤ 12*p by omega)).add ht).sub (hk.left (C b)) using 1
    rw [errE, map_sub]
    change A (v++[a,b]) - _ - _ = (A (v++[a,b]) -
      (incoming l S+C a*y^4+y^5-C b*A (v++[a])^2) + y^5) - _
    rw [hsq]; ring
  · intro he
    subst b
    have ha2 : (C a : 𝒫)^2 = 1 := by rw [← map_pow, unit_sq ha, map_one]
    have ht := ((hy.pow 2).mul hY3).cut (show 11*p+1 ≤ 2*(2*p)+(7*p+1) by omega)
    have hk := ((hV.pow 2).left (C a)).cut (show 11*p+1 ≤ 2*(6*p) by omega)
    convert ((hh.cut (show 11*p+1 ≤ 12*p by omega)).sub ht).sub hk using 1
    change A (v++[a,a]) - _ - _ = (A (v++[a,a]) -
      (incoming l S+C a*y^4+y^5-C a*A (v++[a])^2) - _) - _
    rw [hsq]; linear_combination -y^2*B v*ha2

end WittCarryAtlas.Ternary
