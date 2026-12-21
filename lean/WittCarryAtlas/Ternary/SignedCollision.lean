import WittCarryAtlas.Ternary.CollisionSource

/-! # A signed tie at every safe 17/9 input -/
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

def shift17 (w : List 𝔽) := B (zz w) + A (zz w)^5

theorem At17.move (hw : At17 w) :
    Van (A (zz w) - zeroA w) (3*depth w) := by
  rw [zz,twoZeros,A,U_append_zero,show zeroA w = A (w++[0]) from rfl,add_sub_cancel_left]
  exact (second_first _).1.cut hw.1.zero.2.2.2

theorem At17.shift_window (hw : At17 w) :
    Van (shift17 w - (B w^3 + A (zz w)^4*B w)) (6*depth w) := by
  have he := hw.2
  have hp := depth_pos w
  have hk := hw.1.1.single_K hw.1.2.1 hw.1.zero.2.1 (by omega)
  have hz := hw.z_first.1
  have hu := hw.1.z_van
  have hh := (second_first w).1
  have h₀ := hw.1.shift (n := 6*depth w) (by omega) (by omega)
  have h₁ := (hz.mul (hw.move.raise hu (by omega) 3)).cut (m := 6*depth w) (by omega)
  have h₂ := ((hz.mul hu).mul hk).cut (m := 6*depth w) (by omega)
  have hv : Van (A w*zeroA w^2-A (zz w)^3) (secondDepth w+2*depth w) := by
    have h : Van (A w-zeroA w) (secondDepth w) := by
      rw [show zeroA w = A w+B w from U_append_zero w,← sub_sub,sub_self]
      exact (Van.zero _).sub hh
    apply ((h.mul (hu.pow 2)).sub (hw.move.cube.cut (by omega))).rewrite_poly
    ring
  have h₃ := ((hz.mul hv).mul hh).cut (m := 6*depth w) (by omega)
  apply (((h₀.add h₁).sub h₂).add h₃).rewrite_poly
  unfold shift17 zz twoZeros zeroA K
  rw [B_append_zero (w++[0]),show A (w++[0]++[0]) = A (w++[0])+B (w++[0]) from U_append_zero _]
  ring

theorem At17.shift_first (hw : At17 w) :
    First (shift17 w) (3*secondDepth w) (secondSign w) := by
  have he := hw.2
  have hp := depth_pos w
  have hh := second_first w
  have h := hh.pow 3
  rw [show ∀ x : 𝔽, x^3 = x by decide] at h
  apply h.congr (m := 4*depth w+secondDepth w) _ (by omega)
  apply ((hw.shift_window.cut (by omega : 4*depth w+secondDepth w ≤ _)).add
    ((hw.z_first.1.pow 4).mul hh.1)).rewrite_poly
  ring

theorem At17.Q_window (hw : At17 w) (hb : b ≠ 0) :
    Van (sourceDiff (source17 w b) b - C b*(A (zz w)^81*shift17 w^3)) (99*depth w) := by
  obtain ⟨hx,hy⟩ := hw.source_windows hb
  obtain ⟨hv,hd,he,_⟩ := hw.source_orders hb
  have hz := hw.z_first.1
  have ht : Van (zeroA (source17 w b) - (-(A (zz w)^15)+
      (A (zz w)^17-B (zz w)*A (zz w)^12))) (18*depth w) := by
    apply (hx.add ((second_first _).1.cut he.ge)).rewrite_poly
    rw [show zeroA (source17 w b) = A (source17 w b)+B (source17 w b) from U_append_zero _]
    ring
  have hr := (hz.pow 17).sub ((hw.j_van.mul (hz.pow 12)).cut (by omega))
  have ht' : Van (zeroA (source17 w b) + A (zz w)^15) (17*depth w) := by
    apply ((ht.cut (show 17*depth w ≤ 18*depth w by omega)).add hr).rewrite_poly
    ring
  have h₂ : Van (zeroA (source17 w b)^2 - (A (zz w)^30+
      A (zz w)^15*(A (zz w)^17-B (zz w)*A (zz w)^12))) (33*depth w) := by
    have h := (ht'.pow 2).cut (m := 33*depth w) (by omega)
    apply (h.add (((hz.pow 15).mul ht).cut (by omega))).rewrite_poly
    grind only
  have hy' : Van (B (source17 w b) - (C b*A (zz w)^18 + C b*A (zz w)^24)) (27*depth w) := by
    apply hy.rewrite_poly; ring
  have h₅ := hy'.linear_fifth (s := 99*depth w) ((hz.pow 18).left _) ((hz.pow 24).left _)
    (by omega) (by omega) (by omega) (by omega)
  apply (h₅.sub ((h₂.cube.left (C b)).cut (by omega))).rewrite_poly
  rw [sourceDiff,shift17,add_pow_char,add_pow_char,mul_pow _ _ 3,sub_pow_char]
  have h := const_sq hb
  grind only

theorem At17.Q_first (hw : At17 w) (hb : b ≠ 0) :
    First (sourceDiff (source17 w b) b) (98*depth w) (b*lowSign w*secondSign w) := by
  have h := (((hw.z_first.pow 81).mul (hw.shift_first.pow 3)).scale hb)
  have he := hw.2
  have hp := depth_pos w
  rw [show lowSign w^81 = lowSign w from field_frob _ 4,
    show ∀ t : 𝔽, t^3 = t by decide,← mul_assoc b,
    show 81*depth w+3*(3*secondDepth w) = 98*depth w by omega] at h
  exact h.congr (hw.Q_window hb) (by omega)

theorem At17.cancel_iff (hw : At17 w) (hb : b ≠ 0) :
    ((↑(294*depth w) : ℕ∞) < (D (end17 w b)).trailingDegree ↔ lowSign w = secondSign w) := by
  obtain ⟨hv,hd,_,_,hs⟩ := hw.source_orders hb
  have hf := hw.Q_first hb
  rw [show 98*depth w = 6*depth (source17 w b) + 8*depth w by omega] at hf
  have hh := ((hv.survivor hb hf).2.2 (by omega)).2
  rw [show 18*depth (source17 w b) + 3*(8*depth w) = 294*depth w by omega,hs] at hh
  exact hh.trans ((by decide : ∀ x y z : 𝔽, x ≠ 0 → y ≠ 0 →
    (x*y*z = x ↔ y = z)) _ _ _ hb (depth_first w).2.2)

end WittCarryAtlas.Ternary
