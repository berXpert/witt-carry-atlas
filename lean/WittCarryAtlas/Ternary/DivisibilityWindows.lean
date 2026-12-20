import WittCarryAtlas.Ternary.DivisibilityScales

/-! # Five strict comparisons and the estimate at an equal-order zero -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v : 𝔽} {s n h : ℕ}

/-- The comparison at lower index 5 already has a stronger inclusive cutoff. -/
theorem Safe.row_five (hs : Safe w) : rowAgree w 5 (48*Q w) := by
  rcases hs.cases with hw|⟨hc,_,hq⟩|⟨h,he,_,_,hq,_⟩|⟨h,ho,hl,_,hq⟩
  · have hw' := hw.regular.invariants.2.2.2 2 (by decide)
    have hh := hw.scales.2
    apply hw'.mono
    norm_num
    omega
  · apply (hc.2.2.2 2 (by decide)).mono
    norm_num
    omega
  · apply (he.2.2.2.2 2 (by decide)).mono
    norm_num
    omega
  · apply (ho.2.2.2.2.1.2 2 (by decide)).mono
    norm_num
    omega

def fiveRows (w : List 𝔽) :=
  (unitEnd w → ∀ N, 2*N < 3*P w → rowAgree w 0 N) ∧
  (∀ N, 2*N < 9*Q w → rowAgree w 1 N) ∧
  (∀ N, 2*N < 9*P w → rowAgree w 2 N) ∧
  (∀ N, 2*N < 27*Q w → rowAgree w 3 N) ∧
  (∀ N, 2*N < 27*P w → rowAgree w 4 N)

private theorem start : fiveRows [] := by
  have hp : P [] = 4 := rfl
  have hq : Q [] = 2 := rfl
  refine ⟨?_,?_,?_,?_,?_⟩
  · rintro ⟨p,b,_,he⟩; simp at he
  all_goals
    intro N h
    apply rowAgree.initial <;> norm_num [triplingLimit] <;> omega

private theorem shift (hs : Safe w) (hh : fiveRows w) (b : 𝔽) :
    fiveRows (w++[b]) := by
  obtain ⟨_,h₁,h₂,h₃,h₄⟩ := hh
  obtain ⟨hp,hq⟩ := hs.scale_bounds
  have h₅ := hs.row_five
  by_cases hb : b = 0
  · subst b
    obtain ⟨hu,hv,ha,hc⟩ := hs.scale_zero
    refine ⟨fun he => (no_unit_zero w he).elim,?_,?_,?_,?_⟩
    all_goals
      intro N h
      apply rowAgree.shift
      · first | exact h₂ _ (by omega) | exact h₃ _ (by omega) |
          exact h₄ _ (by omega) | exact h₅.mono (by omega)
      · norm_num [cutoff]; omega
  · obtain ⟨hu,hv⟩ := hs.scale_unit hb
    refine ⟨fun _ => ?_,?_,?_,?_,?_⟩
    all_goals
      intro N h
      apply rowAgree.shift
      · first | exact h₁ _ (by omega) | exact h₂ _ (by omega) | exact h₃ _ (by omega) |
          exact h₄ _ (by omega) | exact h₅.mono (by omega)
      · norm_num [cutoff,hb,triplingLimit]; omega

theorem Safe.five_rows (hs : Safe w) : fiveRows w := by
  induction w using List.reverseRec with
  | nil => exact start
  | append_singleton w b ih => exact shift hs.prefix (ih hs.prefix) b

theorem Safe.edge_rows (hs : Safe w) (b : 𝔽) : fiveRows (w++[b]) :=
  shift hs hs.five_rows b


theorem zero_min (w : List 𝔽) : min (depth w) (secondDepth w) ≤ depth (w++[0]) := by
  have h : Van (A (w++[0])) (min (depth w) (secondDepth w)) := by
    rw [A,U_append_zero]
    exact ((depth_first w).1.cut (min_le_left _ _)).add ((second_first w).1.cut (min_le_right _ _))
  exact ENat.coe_le_coe.mp (le_trans h (d_eq_natTrailingDegree _).le)

/-- The zero may itself be exceptional. The strict lower window is enough. -/
theorem Safe.first_row_zero (hs : Safe w) (hw : unitEnd w)
    (hn : n < 3*min (depth w) (secondDepth w)) :
    AtWeight (wordGhost (w++[0]) 1) n 0 := by
  have hp := hw.scales.1
  have hh := hs.five_rows.1 hw n (by omega)
  have hz : AtWeight (wordGhost w 0) (depth w) (lowSign w) :=
    row_zero_iff.mpr ⟨(depth_first w).1,rfl⟩
  have h₂ := (hz.expand_three.lower (n := n) (by omega)).congr hh
  have hc := zero_cost_low (w := w) (j := 1) (i := n) (by norm_num; omega)
  simpa only [sub_zero] using (h₂.sub hc).congr (wordGhost_append w 0 1 n)

theorem Safe.second_zero_min (hs : Safe w) (hw : unitEnd w) :
    3*min (depth w) (secondDepth w) ≤ secondDepth (w++[0]) := by
  by_contra! hn
  have := zero_min w
  exact (second_first _).2.2 ((row_one_iff (by omega)).mp (hs.first_row_zero hw hn)).2

theorem Safe.equal_zero (hs : Safe w) (hw : unitEnd w) (he : depth w = secondDepth w) :
    3*depth w ≤ secondDepth (w++[0]) := by
  simpa only [← he,min_self] using hs.second_zero_min hw

theorem Safe.high (hs : Safe w) (hn : ¬unitEnd w) : 2*depth w < secondDepth w := by
  rcases hs.zero_class hn with ⟨hc,_⟩|⟨h,he,hl,_,_,p,rfl,hp,hy⟩|⟨h,ho,hl,_⟩
  · exact hc.high
  · rcases le_or_gt (depth (p++[0])) h with hh|hh
    · exact he.small hh
    have hx : depth p = secondDepth p := by
      by_contra hne
      have := zero_unequal hne
      omega
    have := hs.prefix.equal_zero hp hx
    omega
  · exact hl.trans_eq ho.second.symm

theorem Safe.high_zero (hs : Safe (w++[0])) :
    2*depth (w++[0]) < secondDepth (w++[0]) :=
  hs.high (no_unit_zero w)

theorem Safe.low_end (hs : Safe w) (hl : secondDepth w ≤ 2*depth w) : unitEnd w := by
  by_contra hn
  exact hl.not_gt (hs.high hn)

end WittCarryAtlas.Ternary
