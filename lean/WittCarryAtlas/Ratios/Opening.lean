import WittCarryAtlas.Ratios.Admissible

/-! # A zero followed by one and two units -/
noncomputable section
open Polynomial
namespace WittCarryAtlas.Ratios
open Witt Ternary
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {b a : 𝔽} {m n k r N : ℕ}
variable {x y z u v j h t : 𝒫}
set_option maxHeartbeats 1200000

abbrev Z (w : List 𝔽) := w++[0]
abbrev I (w : List 𝔽) := Z w++[1]
abbrev S (w : List 𝔽) := I w++[1]
abbrev Y (w : List 𝔽) := Z (S w)

def Range (w : List 𝔽) :=
  unitEnd w ∧ 4*depth w < 3*secondDepth w ∧ secondDepth w ≤ 2*depth w

theorem Admissible.range (hw : Admissible w) : Range w := ⟨hw.1,hw.2.1,hw.2.2.1⟩

theorem zero_bounds (hw : unitEnd w) (hl : depth w < secondDepth w) :
    depth (Z w) = depth w ∧ min (3*depth w) (2*secondDepth w) ≤ secondDepth (Z w) := by
  refine ⟨(zero_unequal hl.ne).trans (min_eq_left hl.le),?_⟩
  by_cases h : 3*depth w ≤ 2*secondDepth w
  · rw [hw.regular.zero_signed h |>.1]; omega
  have hh := hw.regular.invariants.1
  rw [if_neg h] at hh
  by_contra! he
  have ht := hh 1 (by decide) (secondDepth (Z w)) (by simp; omega)
  have ha := error_shift_low (j := 1) hl (i := secondDepth (Z w)) (by norm_num; omega)
    (error_from_ghost ht (by norm_num; omega))
  exact (second_first (Z w)).2.2 (error_read ha).2

theorem zero_aux (hw : unitEnd w) (hl : depth w < secondDepth w)
    (hu : secondDepth w ≤ 2*depth w) :
    First (auxC (Z w)) (3*secondDepth w) (secondSign w) := by
  obtain ⟨hd,he⟩ := zero_bounds hw hl
  have ho := hw.regular.invariants.2.1
  rw [if_pos hu] at ho
  obtain ⟨z,hz,hm⟩ := ho
  have hs := (hm.B_sign hz (by omega)).2
  have hh := hm 1 (by decide)
  rw [pow_one,mul_comm] at hh
  have hv := zero_cost_low (w := w) (j := 2) (i := 3*secondDepth w) (by norm_num; omega)
  have ha := (hh.sub hv).congr (wordGhost_append w 0 2 _)
  rw [sub_zero] at ha
  have hg := ghost_two_C_of_van (Z w) (depth_first _).1 (second_first _).1
    (N := 3*secondDepth w) (by omega) (by omega)
  rw [hs]
  exact ⟨(AtWeight.via hg).mp ha |>.1,(AtWeight.via hg).mp ha |>.2,hz⟩

theorem short_A (hw : unitEnd w) (hl : depth w < secondDepth w)
    (hu : secondDepth w < 2*depth w) :
    First (A (S w)) (3*secondDepth w) (secondSign w) := by
  have he : S w = Z w++[1,1] := by simp [S,I]
  rw [he]
  by_cases h : 3*depth w < 2*secondDepth w
  · exact trapped.short_repeat (w := w) ⟨hw,h,hu⟩ one_ne_zero
  obtain ⟨hd,hj⟩ := zero_bounds hw hl
  have hh := repeat_with_square (w := Z w) (b := 1) one_ne_zero (by omega)
  have ha := (depth_first (Z w)).1
  have hb := (second_first (Z w)).1
  have hk : Van (K (Z w)) (2*secondDepth w) :=
    (hb.cut (by omega)).sub ((ha.pow 3).cut (by omega))
  apply (zero_aux hw hl hu.le).congr (m := 3*secondDepth w+1) _ (by omega)
  apply (hh.cut (by omega)).trans
  rw [sub_right_comm,sub_right_comm (auxC (Z w)),sub_self]
  exact ((Van.zero _).sub (((ha.pow 2).mul hk).cut (by omega))).sub
    (((hb.pow 2).left _).cut (by omega))

theorem Range.start (hw : Range w) :
    depth (Z w) = depth w ∧ min (3*depth w) (2*secondDepth w) ≤ secondDepth (Z w) ∧
    depth (I w) = 2*depth w ∧ secondDepth (I w) = 4*depth w ∧
    trigger (I w) = 1 ∧ lowSign (I w) = -1 := by
  obtain ⟨he,hl,hu⟩ := hw
  obtain ⟨hd,hj⟩ := zero_bounds he (by omega)
  obtain ⟨ha,hb,hc⟩ := he.regular.short_open (b := 1) hl one_ne_zero
  have hs := (depth_high (w := Z w) (b := 1) (by omega) one_ne_zero).2
  change depth (I w) = 2*depth (Z w) at ha
  change secondDepth (I w) = 2*depth (I w) at hb
  exact ⟨hd,hj,by omega,by omega,hc,hs⟩

theorem Range.next (hw : Range w) : Range (I w) := by
  obtain ⟨_,_,hd,he,_⟩ := hw.start
  have := depth_pos w
  exact ⟨end_unit _ one_ne_zero,by omega,by omega⟩

theorem Range.second (hw : Range w) :
    4*depth w < depth (S w) ∧ secondDepth (S w) = 6*depth w ∧ secondSign (S w) = -1 := by
  obtain ⟨hd,_,hi,_,_,_⟩ := hw.start
  have ho := hw.1.regular.short_open (b := 1) hw.2.1 one_ne_zero
  have hh := ho.repeat.2
  change 2*depth (I w) < depth (S w) at hh
  have h := repeat_second (w := Z w) (b := 1) one_ne_zero
    (by rw [hd]; have hj := hw.start.2.1; have hh := hw.2.1; have := depth_pos w; omega)
    (by rw [show Z w++[1,1] = S w by simp [I,S]]; omega)
  rw [show Z w++[1,1] = S w by simp [I,S],hd] at h
  exact ⟨by omega,h⟩

end WittCarryAtlas.Ratios
