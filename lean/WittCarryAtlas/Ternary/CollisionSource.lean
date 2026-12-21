import WittCarryAtlas.Ternary.CollisionMid

/-! # The four units after the double zero -/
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

private theorem square_cut {p q r : 𝒫} (hx : Van (x-(p+q+r)) n)
    (hp : Van p m) (hq : Van q j) (hr : Van r k)
    (h₁ : m ≤ j) (h₂ : j ≤ k) (h₃ : k ≤ n) (h₄ : N ≤ n+m) (h₅ : N ≤ j+k) :
    Van (x^2 - ((p+q)^2-p*r)) N := by
  have hy := (hp.add (hq.cut h₁)).add (hr.cut (by omega))
  have ha := (hx.squares (hx.perturb hy (by omega)) hy).cut h₄
  apply ((ha.sub ((hq.mul hr).cut h₅)).add ((hr.pow 2).cut (by omega))).rewrite_poly
  grind only

private theorem middle_calc {f g u : 𝒫} (hz : Van z m) (hj : Van u (5*m))
    (hb : b ≠ 0) (hp : Van (f-(C b*z^4+z^5+z^2*u-z^7)) (8*m))
    (hh : Van (g-(C b*z^6+C b*z^8+z^11+u*z^6)) (12*m)) :
    Van (f^3-C b*g^2-f^2*g-(-z^15+z^17-u*z^12)) (18*m) ∧
    Van (g-C b*f^2-C b*z^6) (9*m) := by
  have hu : Van (z^2*u-z^7) (7*m) :=
    (((hz.pow 2).mul hj).cut (by omega)).sub (hz.pow 7)
  have hv : Van (z^11+u*z^6) (11*m) :=
    (hz.pow 11).add ((hj.mul (hz.pow 6)).cut (by omega))
  rw [add_sub_assoc] at hp
  rw [add_assoc _ (z^11)] at hh
  have h₂ := const_sq hb
  have hP := square_cut hp ((hz.pow 4).left (C b)) (hz.pow 5) hu
    (N := 12*m) (by omega) (by omega) (by omega) (by omega) (by omega)
  have hH := square_cut hh ((hz.pow 6).left (C b)) ((hz.pow 8).left (C b)) hv
    (N := 18*m) (by omega) (by omega) (by omega) (by omega) (by omega)
  have h₀ : Van (g-(C b*z^6+C b*z^8)) (11*m) := by
    apply ((hh.cut (show 11*m ≤ 12*m by omega)).add hv).rewrite_poly
    ring
  have h₁ : Van (f-(C b*z^4+z^5)) (7*m) := by
    apply ((hp.cut (show 7*m ≤ 8*m by omega)).add hu).rewrite_poly
    ring
  have h₃ : Van f (4*m) := h₁.perturb (((hz.pow 4).left _).add
    ((hz.pow 5).cut (by omega))) (by omega)
  have h₄ : Van g (6*m) := h₀.perturb (((hz.pow 6).left _).add
    (((hz.pow 8).left _).cut (by omega))) (by omega)
  have h₅ : Van (f^2 - (z^8-C b*z^9+z^10-C b*z^4*(z^2*u-z^7))) (12*m) := by
    apply hP.rewrite_poly; grind only
  constructor
  · have h₆ : Van (f^2 - (z^8-C b*z^9)) (10*m) := by
      apply (((h₅.cut (show 10*m ≤ 12*m by omega)).add (hz.pow 10)).sub
        ((((hz.pow 4).left (C b)).mul hu).cut (by omega))).rewrite_poly
      ring
    have h₇ := (h₅.mul ((hz.pow 6).left (C b))).cut (m := 18*m) (by omega)
    have h₈ := (h₆.mul ((hz.pow 8).left (C b))).cut (m := 18*m) (by omega)
    have h₉ := ((h₃.pow 2).mul h₀).cut (m := 18*m) (by omega)
    apply (((((h₁.cube.cut (show 18*m ≤ 3*(7*m) by omega)).sub
      (hH.left (C b))).sub h₇).sub h₈).sub h₉).rewrite_poly
    rw [add_pow_char (C b*z^4),mul_pow (C b),cube_const]
    grind only
  · have h₆ := h₁.squares h₃ (((hz.pow 4).left _).add ((hz.pow 5).cut (by omega)))
    apply ((((h₀.cut (show 9*m ≤ 11*m by omega)).sub ((h₆.left (C b)).cut (by omega))).add
      ((hz.pow 9).cut le_rfl)).add (((hz.pow 10).left (-(C b))).cut (by omega))).rewrite_poly
    grind only

theorem At17.source_windows (hw : At17 w) (hb : b ≠ 0) :
    let z := A (zz w)
    Van (A (source17 w b)-(-z^15+z^17-B (zz w)*z^12)) (18*depth w) ∧
    Van (B (source17 w b)-C b*(z^18+z^24)) (27*depth w) := by
  obtain ⟨hs,hd,he⟩ := hw.middle hb
  have hu : unitEnd (mid17 w b) := ⟨_,_,hb,rfl⟩
  obtain ⟨hx,ht⟩ := middle_calc hw.z_first.1 hw.j_van hb (hw.mid_A hb) (hw.mid_B hb)
  constructor
  · exact ((half_pair hs hu (by omega) hb).1.cut (by omega)).trans hx
  obtain ⟨hd',he',_⟩ := hu.regular.three_halves hb (by omega)
  unfold tied at he'
  have hv : unitEnd (mid17 w b++[b]) := ⟨_,_,hb,rfl⟩
  have hp := hv.scales.1
  have h₀ := unit_terms (w := mid17 w b++[b]) (n := 27*depth w) hb (by omega) (by omega) (by omega)
  have h₁ := (hs.unit hb).aux_window (n := 27*depth w) hv (by omega) (by omega)
  rw [← show A (mid17 w b++[b]) = B (mid17 w b)-C b*A (mid17 w b)^2 from
    U_append_sign _ (sq_eq_one_iff.mp (unit_sq hb))] at ht
  have h₂ := ((ht.raise ((hw.z_first.1.pow 6).left _) (by omega) 3).left (C b)).cut
    (m := 27*depth w) (by omega)
  have h₃ := ((depth_first (mid17 w b++[b])).1.pow 5).cut (m := 27*depth w) (by omega)
  rw [source17,show mid17 w b++[b,b] = mid17 w b++[b]++[b] by simp]
  apply ((((h₀.add h₁).add (ht.cube.cut (by omega))).add h₂).add h₃).rewrite_poly
  have h := const_sq hb
  grind only


theorem At17.source_orders (hw : At17 w) (hb : b ≠ 0) :
    TwoSource (source17 w b) ∧ depth (source17 w b) = 15*depth w ∧
    secondDepth (source17 w b) = 18*depth w ∧ lowSign (source17 w b) = -lowSign w ∧
    secondSign (source17 w b) = b := by
  obtain ⟨hx,hy⟩ := hw.source_windows hb
  have hz := hw.z_first
  have hp := depth_pos w
  have ha : Van (A (source17 w b) - -(A (zz w)^15)) (17*depth w) := by
    apply (((hx.cut (show 17*depth w ≤ 18*depth w by omega)).add (hz.1.pow 17)).sub
      ((hw.j_van.mul (hz.1.pow 12)).cut (by omega))).rewrite_poly
    ring
  have hh : Van (B (source17 w b) - C b*A (zz w)^18) (24*depth w) := by
    apply ((hy.cut (show 24*depth w ≤ 27*depth w by omega)).add
      ((hz.1.pow 24).left (C b))).rewrite_poly
    ring
  have hf := ((hz.pow 15).negate.congr ha (by omega)).depth_sign
  have hg := (((hz.pow 18).scale hb).congr hh (by omega)).second_sign
  rw [show ∀ a : 𝔽, a^15 = a by decide] at hf
  rw [show lowSign w^18 = 1 by rw [show 18 = 2*9 by rfl,pow_mul,unit_sq hz.2.2,one_pow],
    mul_one] at hg
  have hs := ((hw.middle hb).1.unit hb).unit hb
  have hu : unitEnd (mid17 w b++[b]++[b]) := ⟨_,_,hb,rfl⟩
  rw [List.append_assoc,List.singleton_append] at hs hu
  exact ⟨⟨hs,hu,by rw [hf.1,hg.1]; ring⟩,hf.1,hg.1,hf.2,hg.2⟩

theorem At17.end_orders (hw : At17 w) (hb : b ≠ 0) :
    OppCross (end17 w b) ∧ depth (end17 w b) = 54*depth w ∧
    secondDepth (end17 w b) = 90*depth w ∧ lowSign (end17 w b) = b ∧
    secondSign (end17 w b) = -b := by
  obtain ⟨hv,hd,he,_,hs⟩ := hw.source_orders hb
  obtain ⟨_,hd',he',ha,hh⟩ := hv.step hb hb
  unfold end17 repeatAt
  exact ⟨(entryTwo_iff hb hb).mpr ⟨hv,hs.symm⟩,by omega,by omega,ha.trans hs,hh⟩

end WittCarryAtlas.Ternary
