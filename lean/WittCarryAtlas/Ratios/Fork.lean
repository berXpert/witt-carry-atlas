import WittCarryAtlas.Ratios.Repetition

/-! # The two branches following a repeated prefix -/
noncomputable section
open Polynomial
namespace WittCarryAtlas.Ratios
open Witt Ternary
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {b a : 𝔽} {m n k r N : ℕ}
variable {x y z u v j h t : 𝒫}
set_option maxHeartbeats 1200000

theorem finish_pair (hw : unitEnd w) (hl : depth w < secondDepth w)
    (hu : secondDepth w < 2*depth w) :
    depth (S w) = 3*secondDepth w ∧ secondDepth (S w) = 6*depth w := by
  obtain ⟨hz,hj⟩ := zero_bounds hw hl
  have hd : depth (I w) = 2*depth (Z w) :=
    (depth_high (w := Z w) (by omega) one_ne_zero).1
  have h : 3*depth (I w) ≤ 2*secondDepth (I w) := by
    rcases lt_trichotomy (3*secondDepth w) (4*depth w) with h|h|h
    · have he : secondDepth (I w) = 3*secondDepth w :=
        (hw.regular.enter hl h one_ne_zero).2.2
      omega
    · have he := (hw.regular.four_thirds h (b := 1) one_ne_zero).2
      split at he
      · rw [show tied (I w) from he.1]; omega
      · exact le_trans (by omega : 3*depth (I w) ≤ 2*(2*depth (I w))) (Nat.mul_le_mul_left _ he.le)
    · rw [show tied (I w) from (hw.regular.short_open h one_ne_zero).2.1]; omega
  exact ⟨(short_A hw hl hu).depth_sign.1,
    ((end_unit (Z w) one_ne_zero).regular.reset one_ne_zero h).1.trans (by change 3*depth (I w) = _; omega)⟩

theorem Range.unit_cube (hw : Range w) (hb : b ≠ 0) (hn : N < 12*secondDepth w)
    (hm : N < 18*depth w) (hd' : N < 9*depth (I w++[b]))
    (he' : N < 3*secondDepth (I w++[b])) :
    Van (auxC (I w++[b]) - A (I w++[b])^3) (N+1) := by
  obtain ⟨_,_,hd,he,_⟩ := hw.start
  have hx := (Through.expand_low (n := N) (ghost_B_below (w := I w)
    (by omega))).transfer (hw.shift_one hn (by omega))
  have ht := (hx.sub (delta_two_window hb (w := I w) (by omega))).transfer
    (wordGhost_append (I w) b 2 N)
  have hu := (ghost_two_C_of_van (I w++[b]) (depth_first _).1 (second_first _).1
    hd' he').unique ht
  have ha := (depth_first (I w)).1
  have hi : A (I w++[b]) = B (I w) - C b*A (I w)^2 :=
    U_append_sign _ (sq_eq_one_iff.mp (unit_sq hb))
  rw [hi,sub_pow_char,mul_pow,cube_const]
  apply ((hu.add (((ha.pow 10).left (C b)).cut (by omega))).add
    ((ha.pow 11).cut (by omega))).rewrite_poly
  ring

def Wing (w : List 𝔽) (l : ℕ) :=
  Stable w ∧ depth (Y w) = l ∧ 6*depth w < l ∧ l < 8*depth w

variable {l : ℕ}

theorem Wing.pair (hw : Wing w l) : depth (S w) = 6*depth w ∧
    secondDepth (S w) = 6*depth w := by
  have he := hw.1.1.second.2.1
  refine ⟨?_,he⟩
  by_contra hh
  have hz : depth (Y w) = _ := zero_unequal (w := S w) (by omega)
  have hl := hw.2
  omega

abbrev leftArm (w : List 𝔽) := Y w++[1]

theorem Wing.left (hw : Wing w l) :
    depth (leftArm w) = 2*l ∧ secondDepth (leftArm w) = 18*depth w := by
  obtain ⟨hd,he⟩ := hw.pair
  obtain ⟨hz,hl,hu⟩ := hw.2
  have hn := hw.1.1.2.1
  have hc := hw.1.1.unit_cube (b := 1) one_ne_zero (N := 16*depth w-1)
    (by omega) (by omega) (by change _ < 9*depth (S w); omega)
    (by change _ < 3*secondDepth (S w); omega)
  have ha := (depth_first (S w)).1
  have hb := (second_first (S w)).1
  have hv : Van (B (Y w)) (16*depth w) := by
    rw [Y,Z,B_append_zero]
    exact (hc.perturb ((ha.pow 3).cut (by omega)) (by omega)).sub
      (((ha.mul hb).mul (ha.add (hb.cut (by omega)))).cut (by omega))
  have hy : 16*depth w ≤ secondDepth (Y w) := by
    by_contra! hh
    exact (second_first (Y w)).2.2 (le_order_iff.mp hv _ hh)
  have ht : stateE (Y w) (secondDepth (S w)) :=
    ((end_unit (I w) one_ne_zero).regular.low_zero (by change 2*secondDepth (S w) < 3*depth (S w); omega)).1
  exact ⟨(depth_high (w := Y w) (by omega) one_ne_zero).1.trans (by omega),
    (ht.left one_ne_zero (by omega)).2.2.1.trans (by omega)⟩


abbrev branch (w : List 𝔽) := I w++[2]
abbrev turn (w : List 𝔽) := branch w++[2]
abbrev rightArm (w : List 𝔽) := turn w++[2]

theorem Range.right (hw : Range w) :
    depth (branch w) = 4*depth w ∧ secondDepth (branch w) = 6*depth w ∧
    depth (turn w) = 6*depth w ∧ secondDepth (turn w) = 12*depth w ∧
    secondDepth (rightArm w) = 18*depth w := by
  have h2 : (2 : 𝔽) ≠ 0 := by decide
  obtain ⟨_,_,hd,he,ht,_⟩ := hw.start
  have hi : unitEnd (I w) := end_unit _ one_ne_zero
  obtain ⟨ha,hb⟩ := hi.regular.at_tie h2 (by unfold tied; omega)
  rw [ht,if_neg (by decide : (2 : 𝔽) ≠ 1)] at hb
  have hw' : unitEnd (branch w) := end_unit _ h2
  obtain ⟨hc,hf,_⟩ := hw'.regular.three_halves h2 hb.2.1
  have hw'' : unitEnd (turn w) := end_unit _ h2
  have hg := (hw''.regular.reset h2 (by rw [show tied (turn w) from hf]; omega)).1
  have hd' : depth (branch w) = 2*depth (I w) := hb.1
  change secondDepth (branch w) = _ at ha
  change depth (turn w) = _ at hc
  change secondDepth (turn w) = 2*depth (turn w) at hf
  change secondDepth (rightArm w) = _ at hg
  exact ⟨by omega,by omega,by omega,by omega,by omega⟩

end WittCarryAtlas.Ratios
