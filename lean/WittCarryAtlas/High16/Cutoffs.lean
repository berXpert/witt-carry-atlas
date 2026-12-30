import WittCarryAtlas.High16.CutoffScales

/-! Actual ternary ties and the numerical windows used by the word tree. -/
noncomputable section
namespace WittCarryAtlas.High16
open Witt Ternary
open Transport (win win_two win_append cap lim)
local notation "𝔽" => ZMod 3
variable {w : List 𝔽}

theorem scales (hw : clear w) :
    ∃ p q, Mode w p q ∧ (unitEnd w → 3*p ≤ 2*win w 0) ∧
      9*q ≤ 2*win w 1 ∧ 9*p ≤ 2*win w 2 ∧ 18*q ≤ win w 3 ∧ 18*p ≤ win w 4 := by
  induction w using List.reverseRec with
  | nil =>
    have hn : ¬unitEnd [] := by rintro ⟨u,b,_,e⟩; simp at e
    refine ⟨_,_,.clean hn stateC.initial,fun h => (hn h).elim,?_⟩
    rw [initial_depth]
    decide
  | append_singleton u b ih =>
    obtain ⟨p,q,mode,_,h1,h2,h3,h4⟩ := ih (clear_prefix hw)
    have h5 : 3*win u 3 ≤ win u 5 := win_two u 3
    have h3' : 3*win u 1 ≤ win u 3 := win_two u 1
    by_cases hb : b = 0
    · subst b
      obtain ⟨p',q',next,ha,hb,hc,hd⟩ := mode.zero_step
      refine ⟨_,_,next,fun hu => (no_unit_zero u hu).elim,?_⟩
      simp only [win_append,cap,if_true,depth] at *
      norm_num
      omega
    · have hu : unitEnd (u++[b]) := ⟨u,b,hb,rfl⟩
      have ok := hw u b [] (by simp)
      obtain ⟨ha,hb'⟩ := mode.unit_step hb ok
      obtain ⟨hp,hq⟩ := mode.bounds
      refine ⟨_,_,.unit hu,?_⟩
      simp only [win_append,cap,if_neg hb,depth] at *
      norm_num [lim]
      omega

theorem clear_cutoffs (hw : clear w) (hu : unitEnd w) (ht : tied w) :
    9*depth w ≤ 2*win w 0 ∧ 9*depth w ≤ win w 1 ∧ 27*depth w ≤ 2*win w 2 := by
  obtain ⟨p,q,mode,h0,h1,h2,_⟩ := scales hw
  have h := h0 hu
  unfold tied at ht
  cases mode with
  | unit _ => omega
  | clean hn _ | even hn _ | odd hn _ => exact (hn hu).elim

theorem safe_cutoffs (hs : Safe w) (ht : tied w) :
    9*depth w ≤ 2*win w 0 ∧ 9*depth w ≤ win w 1 ∧ 27*depth w ≤ 2*win w 2 :=
  clear_cutoffs (clear_of_safe hs) (hs.low_end ht.le) ht

theorem tie_of_clear (hw : clear w) (hu : unitEnd w) (ht : tied w) : Tie w (depth w) := by
  obtain ⟨h0,h1,_⟩ := clear_cutoffs hw hu ht
  have hp := depth_pos w
  refine Tie.of_bounds hp (d_eq_natTrailingDegree w) ?_ (by omega) (by omega)
  rw [← ht]
  exact e_eq_natTrailingDegree w

theorem tie_of_safe (hs : Safe w) (ht : tied w) : Tie w (depth w) :=
  tie_of_clear (clear_of_safe hs) (hs.low_end ht.le) ht

end WittCarryAtlas.High16
