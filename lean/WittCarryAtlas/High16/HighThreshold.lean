import WittCarryAtlas.High16.Cutoffs
import WittCarryAtlas.Companion16.Depth

/-! Below the first active ghost correction both response depths are forced. -/
noncomputable section
namespace WittCarryAtlas.High16
open Witt Ternary Polynomial
open Transport (win block seed_correct shift_bound)
open Companion16
local notation "𝔽" => ZMod 3
variable {w : List 𝔽} {m : ℕ}

def delay (w : List 𝔽) := depth (w++[trigger w])

def highStem (w : List 𝔽) :=
  7*depth w < max (depths w (depth w)).d (depths w (depth w)).g

theorem short_pair (h : Tie w (depth w)) (hk : delay w < 3*depth w)
    (hw : 2*depth w + delay w < win w 0) :
    (depths w (depth w)).d = 4*depth w + delay w ∧
    (depths w (depth w)).g = 4*depth w + delay w := by
  have ht : tied w := natTrailingDegree_eq_of_trailingDegree_eq_some h.second
  have hb : IsSign (trigger w) := sq_eq_one_iff.mp (unit_sq ht.trigger_ne)
  have hl : 2*depth w < delay w := (cancelsAt_iff.mpr ⟨ht,rfl⟩).2
  have he : HasOrder (A (w++[- -trigger w])) (delay w) := by
    rw [neg_neg]
    exact d_eq_natTrailingDegree _
  have hc := seed_correct w (depth w) (delay w) h.first h.second hk hw
  have hz := shift_bound w (depth w) h.windows h.first h.second
  have hr := (block w (neg_sign hb) h.first h.second he hl.le (by omega) hc hz).2.2.1
  rw [show (w++[0,-trigger w])++[-trigger w] = w++[0,-trigger w,-trigger w] by simp] at hr
  have hd : (depths w (depth w)).d = 4*depth w + delay w :=
    natTrailingDegree_eq_of_trailingDegree_eq_some hr
  have pair : Separation _ _ (depths w (depth w)).d (depths w (depth w)).g _ _ :=
    from_stem h.stem h.window (h.branches hb) (word_order _) (word_order _)
  exact ⟨hd,(pair.depth.1 (.inl (by omega))).symm.trans hd⟩

theorem high_window (h : Tie w (depth w)) (hh : highStem w) (hk : delay w < 3*depth w) :
    win w 0 ≤ 2*depth w + delay w := by
  by_contra! hw
  obtain ⟨hd,hg⟩ := short_pair h hk hw
  unfold highStem at hh
  omega

theorem high_delay (hw : clear w) (hu : unitEnd w) (ht : tied w) (hh : highStem w) :
    5*depth w ≤ 2*delay w := by
  have h0 := (clear_cutoffs hw hu ht).1
  by_contra! hk
  have := high_window (tie_of_clear hw hu ht) hh (by omega)
  omega

end WittCarryAtlas.High16
