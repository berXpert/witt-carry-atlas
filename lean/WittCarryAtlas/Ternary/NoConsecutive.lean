import WittCarryAtlas.Ternary.RunTransitions

/-! # Separation of cancellations, including ties in the zero states -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v : 𝔽} {s n h : ℕ}

theorem stateC.not_tied (hc : stateC w) : ¬tied w :=
  (hc.2.1.cut (by omega : 6*depth w ≤ 8*depth w)).second_gt.ne'

theorem stateE.tied_second (he : stateE w h) (ht : tied w) (hb : b ≠ 0) :
    h < depth w ∧ secondDepth (w++[b]) = 3*h := by
  have hx : h < depth w := by
    by_contra! hy
    exact (he.2.2.1.cut (by omega : 6*depth w ≤ 6*h)).second_gt.ne' ht
  have hd := unit_depth_ge (w := w) hb
  rw [ht] at hd
  exact ⟨hx,((odd_update w b).left he.2.1.next
    ((odd_aligned w hb).low (by omega))).second_eq (by omega)⟩

theorem stateO.tied_second (ho : stateO w h) (ht : tied w) (hb : b ≠ 0) :
    2*depth w = 3*h ∧ secondDepth (w++[b]) = 4*depth w := by
  have hl := ho.2.1
  have hx := ht.symm.trans (ho.2.2.2.1.second_eq (by omega))
  obtain ⟨ha,hd,_⟩ := ho.special hb hx
  have hp := ho.1
  exact ⟨hx,(ha.second_eq (by omega)).trans (by omega)⟩

/-- The second order is independent of the chosen unit even outside R. -/
theorem tied.unit_second (ht : tied w) :
    ∃ k ≤ 4*depth w, ∀ b : 𝔽, b ≠ 0 → secondDepth (w++[b]) = k := by
  rcases carry_cases w with hr|hc|⟨h,he⟩|⟨h,ho⟩
  · exact ⟨3*depth w,by omega,fun _ hb => (hr.at_tie hb ht).1⟩
  · exact (hc.not_tied ht).elim
  · have hx := (he.tied_second ht one_ne_zero).1
    exact ⟨3*h,by omega,fun _ hb => (he.tied_second ht hb).2⟩
  · exact ⟨4*depth w,le_rfl,fun _ hb => (ho.tied_second ht hb).2⟩

theorem cancellation_bound (hc : cancelsAt w b) :
    secondDepth (w++[b]) ≤ 4*depth w ∧ 4*depth w < 2*depth (w++[b]) := by
  obtain ⟨_,hk,he⟩ := (cancelsAt_iff.mp hc).1.unit_second
  exact ⟨(he b hc.1).le.trans hk,by have := hc.2; omega⟩

theorem no_consecutive (hc : cancelsAt w b) (c : 𝔽) : ¬cancelsAt (w++[b]) c := by
  obtain ⟨hl,hu⟩ := cancellation_bound hc
  exact fun hn => (hl.trans_lt hu).ne (cancelsAt_iff.mp hn).1

theorem stateR.two_depth (hr : stateR w) (hu : 2*depth w ≤ secondDepth w)
    (hb : b ≠ 0) (hc : c ≠ 0) :
    secondDepth (w++[b]) = 3*depth w ∧ secondDepth (w++[b]) < 2*depth (w++[b]) ∧
    depth (w++[b]++[c]) = 3*depth w := by
  have hp := depth_pos w
  have hd := unit_depth_ge (w := w) hb
  have he := (hr.reset hb (by omega)).1
  have hl : secondDepth (w++[b]) < 2*depth (w++[b]) := by omega
  exact ⟨he,hl,(depth_below hc hl).trans he⟩

theorem run_tie_reset (ha : a ≠ 0) (ht : tied (w++[a])) (hb : b ≠ 0) (hc : c ≠ 0) :
    secondDepth (w++[a]++[b]) = 3*depth (w++[a]) ∧
    depth (w++[a]++[b]++[c]) = 3*depth (w++[a]) := by
  have hh := (after_unit w ha).two_depth ht.ge hb hc
  exact ⟨hh.1,hh.2.2⟩

end WittCarryAtlas.Ternary
