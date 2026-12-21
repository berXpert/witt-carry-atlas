import WittCarryAtlas.Ternary.Return17

/-! # Pair windows at ratio 17/9 in integral degrees -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v i : 𝔽} {s n h : ℕ}
variable {j m k : ℕ}
variable {x y z t : 𝒫} {l : List 𝔽}

def modA17 (x y : 𝒫) (i c : 𝔽) :=
  x^3-C c*y^2-C i*C c*y*x^2+C (i-c)*x^4

def modB17 (x y : 𝒫) (i : 𝔽) := y^3-C i*x^6

theorem At17.scale (hw : At17 w) :
    ∃ k, 0 < k ∧ depth w = 9*k ∧ secondDepth w = 17*k := by
  have he := hw.2
  have hp := depth_pos w
  exact ⟨depth w / 9,by omega,by omega,by omega⟩

theorem At17.sharp (hw : At17 w) (hi : i ≠ 0) (hc : c ≠ 0) :
    Van (A (unitPair w i c) - modA17 (A w) (B w) i c) ((9*depth w+1)/2) ∧
    Van (B (unitPair w i c) - modB17 (A w) (B w) i) (4*secondDepth w) := by
  have he := hw.2
  have hd := depth_pos w
  have hp := hw.1.2.1.scales.1
  obtain ⟨ht,hx,hy,_⟩ := hw.1.2.1.regular.band_step ⟨by omega,by omega⟩ hi
  have hp' := ht.1.scales.1
  have ha : A (w++[i]) = B w - C i*A w^2 := U_append_sign w (sq_eq_one_iff.mp (unit_sq hi))
  constructor
  · let n := (9*depth w+1)/2
    have hn : 2*n ≤ 9*depth w+1 := by unfold n; omega
    have h₀ := hw.1.1.aux_window (n := n) hw.1.2.1 (by omega) (by omega)
    have h₁ := unit_terms (w := w) (n := n) hi (by omega) (by omega) (by omega)
    have h₂ := ((depth_first w).1.pow 5).cut (m := n) (by omega)
    rw [show A (unitPair w i c) = B (w++[i])-C c*A (w++[i])^2 from
      U_append_sign _ (sq_eq_one_iff.mp (unit_sq hc)),ha,modA17,map_sub]
    apply ((h₁.add h₀).add h₂).rewrite_poly
    have h3 : (3 : 𝒫) = 0 := by simpa using CharP.cast_eq_zero 𝒫 3
    linear_combination (C i*C c*B w*A w^2)*h3 - (C c*A w^4)*(const_sq hi)
  · have h := (hw.1.1.unit hi).unit_cube (n := 4*secondDepth w) ht.1 hc
      (by omega) (by omega) (by omega)
    rw [ha,sub_pow_char,mul_pow,cube_const,← pow_mul] at h
    exact h

end WittCarryAtlas.Ternary
