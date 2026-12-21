import WittCarryAtlas.Ratios.Bridge

/-! # The depth on the 1222 branch -/
noncomputable section
open Polynomial
namespace WittCarryAtlas.Ratios
open Witt Ternary
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {b a : 𝔽} {m n k r N : ℕ}
variable {x y z u v j h t : 𝒫}
set_option maxHeartbeats 1200000

variable {l : ℕ}

theorem two_A (w : List 𝔽) : A (w++[2]) = B w + A w^2 := by
  rw [show (2 : 𝔽) = -1 by decide,A,U_append_sign _ (Or.inr rfl),map_neg,map_one]
  unfold A
  ring

theorem two_B (hn : n ≤ 7*depth w)
    (he : n ≤ 4*depth w + secondDepth w) (hx : n ≤ 2*depth w + 2*secondDepth w) :
    Van (B (w++[2]) - (auxC w - A w^4 + A w^5)) n := by
  have h := unit_terms (w := w) (b := 2) (by decide) hn he hx
  simp only [show (2 : 𝔽) = -1 by decide,map_neg,map_one] at h ⊢
  apply h.rewrite_poly
  ring

theorem branch_A (w : List 𝔽) : A (branch w) = A (S w)-A (I w)^2 := by
  rw [branch,two_A,pair_A]
  linear_combination A (I w)^2*three_zero

theorem Wing.last (hw : Wing w l) :
    Van (B (turn w) - (A (branch w)^3-A (branch w)^4)) (18*depth w) := by
  obtain ⟨hd,he,_⟩ := hw.1.1.right
  have hn : secondDepth w = 2*depth w := hw.1.2.2.2
  have hp := depth_pos w
  have hc := hw.1.1.unit_cube (b := 2) (by decide) (N := 18*depth w-1)
    (by omega) (by omega) (by change _ < 9*depth (branch w); omega)
    (by change _ < 3*secondDepth (branch w); omega)
  have ht := two_B (w := branch w) (n := 18*depth w) (by omega) (by omega) (by omega)
  apply ((ht.add (hc.cut (by omega))).add
    (((depth_first (branch w)).1.pow 5).cut (by omega))).rewrite_poly
  unfold turn branch
  ring

theorem Wing.bridge (hw : Wing w l) :
    Van (A (rightArm w) - (A (Z w)^10+A (Z w)^11)*A (Y w)) (18*depth w) := by
  obtain ⟨hz,_,hd,he,_⟩ := hw.1.1.start
  have hx := (depth_first (Z w)).1
  have hv := (depth_first (I w)).1
  have hs := (depth_first (S w)).1
  have hr := (depth_first (turn w)).1
  rw [hz] at hx
  rw [hd] at hv
  rw [hw.pair.1] at hs
  rw [hw.1.1.right.2.2.1] at hr
  have hk := hw.1.2.2.1
  have hj : Van (B (Z w)) (3*depth w) :=
    Van.perturb hk (hx.pow 3) (by omega)
  have hc : Van (A (I w)^3-(-A (Z w)^6)) (9*depth w) := by
    rw [open_A,sub_pow_char]
    apply ((hj.pow 3).cut (by omega)).rewrite_poly
    ring
  have hf := fifth_window hx hv hc (square_remainder hx hj hk (open_A w))
  have h₀ : Van (auxC (I w) - (A (I w)^3+(A (Z w)^10+A (Z w)^11))) (12*depth w) := by
    rw [← add_assoc]; exact hw.1.2.1
  have ht := turn_window hs (branch_A w) h₀ hf (two_B (w := I w) (by omega) (by omega) (by omega))
  rw [show B (I w++[2])+A (branch w)^2 = A (turn w) from (two_A (branch w)).symm] at ht
  have hh := hw.1.2.1.last_A hw.1.1 (by omega)
  have hl := hw.2
  rw [rightArm,two_A]
  exact bridge_window hv hs ((depth_first (Y w)).1.cut (by omega)) (branch_A w) hc hf hh
    (turn_square hv hs hr ht) hw.last

theorem Wing.right (hw : Wing w l) :
    depth (rightArm w) = 10*depth w+l ∧ secondDepth (rightArm w) = 18*depth w := by
  refine ⟨?_,hw.1.1.right.2.2.2.2⟩
  have hx := depth_first (Z w)
  have hy := depth_first (Y w)
  have hp := depth_pos w
  obtain ⟨hl,_,hu⟩ := hw.2
  have hz := hw.1.1.start.1
  have hc : Van (A (rightArm w) - A (Z w)^10*A (Y w)) (10*depth w+l+1) := by
    apply ((hw.bridge.cut (by omega)).add (((hx.1.pow 11).mul hy.1).cut (by omega))).rewrite_poly
    ring
  exact (((hx.pow 10).mul hy).congr hc (by omega)).depth_sign.1.trans (by omega)

end WittCarryAtlas.Ratios
