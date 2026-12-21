import WittCarryAtlas.Ternary.Witness17

/-! # Residual windows for the two return operations -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v i : 𝔽} {s n h : ℕ}
variable {j m k : ℕ}
variable {x y z t : 𝒫} {l : List 𝔽}

abbrev six17 (w : List 𝔽) (b i : 𝔽) := entryTwo (repeatAt w b) b i

theorem At17.pair_step (hw : At17 w) (hi : i ≠ 0) (hc : c ≠ 0) :
    At17 (unitPair w i c) ∧ depth (unitPair w i c) = 3*depth w ∧
    secondDepth (unitPair w i c) = 3*secondDepth w ∧
    lowSign (unitPair w i c) = lowSign w ∧ secondSign (unitPair w i c) = secondSign w := by
  have he := hw.2
  have hp := depth_pos w
  obtain ⟨ht,hx,hy,ha,hb⟩ := hw.1.2.1.regular.band_step ⟨by omega,by omega⟩ hi
  obtain ⟨ht',hx',hy',ha',hb'⟩ := ht.1.regular.band_step ht.2 hc
  unfold unitPair
  exact ⟨⟨⟨(hw.1.1.unit hi).unit hc,ht'.1,by omega⟩,by omega⟩,
    by omega,by omega,ha'.trans hb,hb'.trans ha⟩

theorem At17.pair_R (hw : At17 w) (hi : i ≠ 0) (hc : c ≠ 0) :
    Van (R (unitPair w i c)-R w^3) (48*depth w+2*secondDepth w) := by
  have he := hw.2
  have hd := depth_pos w
  have hp := hw.1.2.1.scales.1
  obtain ⟨ht,hx,hy,_⟩ := hw.1.2.1.regular.band_step ⟨by omega,by omega⟩ hi
  have hp' := ht.1.scales.1
  have ht₁ := hw.1.1.unit_cube (n := 2*secondDepth w) hw.1.2.1 hi (by omega) (by omega) (by omega)
  have ha : Van (A (unitPair w i c)-A w^3) (2*secondDepth w) := by
    rw [unitPair,A,U_append_sign _ (sq_eq_one_iff.mp (unit_sq hc)),sub_right_comm]
    exact ht₁.sub ((((depth_first _).1.pow 2).left _).cut (by omega))
  have hb : Van (B (unitPair w i c)-B w^3) (6*depth w) := by
    refine ((hw.1.1.unit hi).unit_cube ht.1 hc (by omega) (by omega) (by omega)).trans ?_
    have h : Van (A (w++[i])-B w) (2*depth w) := by
      rw [A,U_append_sign w (sq_eq_one_iff.mp (unit_sq hi)),sub_right_comm,sub_self]
      exact (Van.zero _).sub (((depth_first w).1.pow 2).left _)
    exact h.cube.cut (by omega)
  have h := ha.raise ((depth_first w).1.pow 3) (by omega) 16
  rw [R,R,sub_pow_char]
  apply ((hb.cube.cube.cut (show 48*depth w+2*secondDepth w ≤ 3*(3*(6*depth w)) by omega)).sub
    (h.cut (by omega))).rewrite_poly
  ring

theorem At17.pair_exact (hw : At17 w) (hi : i ≠ 0) (hc : c ≠ 0)
    (hr : 27*excess17 w < 7*depth w) :
    excess17 (unitPair w i c) = 3*excess17 w ∧ sign17 (unitPair w i c) = sign17 w := by
  have hd := (hw.pair_step hi hc).2.1
  have he := hw.2
  have hf := (hw.R_first.pow 3).congr (hw.pair_R hi hc) (by omega)
  rw [show ∀ a : 𝔽, a^3 = a by decide,
    show 3*(17*depth w+excess17 w) = 17*depth (unitPair w i c)+3*excess17 w by omega] at hf
  exact hf.read_R

theorem At17.six_step (hw : At17 w) (hb : b ≠ 0) (hi : i ≠ 0) :
    At17 (six17 w b i) ∧ depth (six17 w b i) = 18*depth w ∧
    secondDepth (six17 w b i) = 34*depth w ∧
    lowSign (six17 w b i) = -b ∧ secondSign (six17 w b i) = -b := by
  have he := hw.2
  have hd := depth_pos w
  obtain ⟨hp,hx,hy,hh⟩ := hw.1.repeat_step hb (by omega) (by omega)
  obtain ⟨ht,hd',he',ha,hj⟩ := hp.enter17 (by omega) hb hi
  unfold six17
  exact ⟨ht,by omega,by omega,ha.trans hh,hj⟩

theorem At17.six_R (hw : At17 w) (hb : b ≠ 0) (hi : i ≠ 0) :
    Van (R (six17 w b i) - C (-b)*(R w)^9*(B w^9+A w^17)^9)
      (288*depth w+12*secondDepth w) := by
  have he := hw.2
  have hd := depth_pos w
  obtain ⟨hp,hx,hy,_⟩ := hw.1.repeat_step hb (by omega) (by omega)
  have h₀ := hp.pivot_R (by omega) hb hi
  rw [hx,hy] at h₀
  have hx' : Van (A (repeatAt w b)-B w^3) (4*depth w+secondDepth w) := by
    have h := hw.1.repeat_z hb (by omega) (by omega)
    rw [zeroA,A,U_append_zero] at h
    have g := (second_first (repeatAt w b)).1
    rw [hy] at g
    apply (((h.sub g).cut (show 4*depth w+secondDepth w ≤ 6*depth w by omega)).add
      (((depth_first w).1.pow 4).mul (second_first w).1)).rewrite_poly
    ring
  have h₁ := ((hx'.raise ((second_first w).1.pow 3) (by omega) 1).cube.cube.cube).left (C (-b))
  have h₂ := ((hw.1.weak_B hb hb).raise ((hw.1.z_van.pow 6).left _) (by omega) 16).cube
  rw [mul_pow,mul_pow,← pow_mul (C (-b) : 𝒫),show (C (-b) : 𝒫)^((16+1)*3) = C (-b) by
    rw [← map_pow,show ∀ a : 𝔽, a^51 = a by decide]] at h₂
  have hz : Van (zeroA w-A w) (secondDepth w) := by
    rw [zeroA,A,U_append_zero,add_sub_cancel_left]; exact (second_first w).1
  have h₃ := ((hz.raise (depth_first w).1 (by omega) 33).cube.cube).left (C (-b))
  rw [six17,show R w = B w^9-A w^17 by rfl,mul_assoc,← mul_pow,
    show (B w^9-A w^17)*(B w^9+A w^17) = B w^18-A w^34 by ring,
    show (B w^18-A w^34)^9 = ((B w^18-A w^34)^3)^3 by ring,sub_pow_char,sub_pow_char]
  apply ((((h₀.cut (show 288*depth w+12*secondDepth w ≤ 48*(6*depth w)+4*(3*secondDepth w)
    by omega)).add (h₁.cut (by omega))).sub (h₂.cut (by omega))).sub (h₃.cut (by omega))).rewrite_poly
  unfold repeatAt
  ring


theorem At17.six_exact (hw : At17 w) (hb : b ≠ 0) (hi : i ≠ 0)
    (hs : lowSign w = secondSign w) (hr : 27*excess17 w < 14*depth w) :
    excess17 (six17 w b i) = 9*excess17 w ∧
    sign17 (six17 w b i) = b*lowSign w*sign17 w := by
  have hd := (hw.six_step hb hi).2.1
  have he := hw.2
  have ha := (depth_first w).pow 17
  have hh := (second_first w).pow 9
  rw [he,show ∀ a : 𝔽, a^9 = a by decide,← hs] at hh
  rw [show ∀ a : 𝔽, a^17 = a by decide] at ha
  have hg : First (B w^9+A w^17) (17*depth w) (-lowSign w) :=
    ⟨hh.1.add ha.1,by rw [coeff_add,hh.2.1,ha.2.1,lowSign]; grind only,neg_ne_zero.mpr ha.2.2⟩
  have hf := (((hw.R_first.pow 9).scale (neg_ne_zero.mpr hb)).mul (hg.pow 9)).congr
    (hw.six_R hb hi) (by omega)
  rw [show ∀ a : 𝔽, a^9 = a by decide,show ∀ a : 𝔽, a^9 = a by decide,
    show -b*sign17 w*(-lowSign w) = b*lowSign w*sign17 w by ring,
    show 9*(17*depth w+excess17 w)+9*(17*depth w) =
      17*depth (six17 w b i)+9*excess17 w by omega] at hf
  exact hf.read_R

end WittCarryAtlas.Ternary
