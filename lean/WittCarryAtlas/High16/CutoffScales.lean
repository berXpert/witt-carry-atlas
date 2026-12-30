import WittCarryAtlas.High16.WordTree
import WittCarryAtlas.Ternary.DivisibilityWindows

/-! Propagating numerical ghost cutoffs through the unconditional carry states. -/
noncomputable section
namespace WittCarryAtlas.High16
open Witt Ternary

local notation "𝔽" => ZMod 3
variable {w : List 𝔽} {b : 𝔽} {p q : ℕ}

/-- A local obstruction, testable from four orders. -/
def blocked (w : List 𝔽) (b : 𝔽) :=
  ¬unitEnd w ∧ cancelsAt w b ∧ secondDepth (w++[b]) = 4*depth w

def clear (w : List 𝔽) :=
  ∀ u b l, w = u++[b]++l → ¬blocked u b

theorem clear_prefix (hw : clear (w++[b])) : clear w :=
  fun u a l eq => hw u a (l++[b]) (by rw [eq,List.append_assoc (u++[a])])

theorem clear_of_safe (hs : Safe w) : clear w := by
  rintro u b l rfl ⟨hz,hc,_⟩
  have hu : Safe u := hs.prefix.prefix
  exact (hu.high hz).ne' (cancelsAt_iff.mp hc).1

/-- Scales for a unit and the three possible zero states.
In O the second scale is capped at 3h even after an arbitrary zero rise. -/
inductive Mode : List 𝔽 → ℕ → ℕ → Prop
  | unit {w : List 𝔽} (hu : unitEnd w) : Mode w (min (3*depth w) (2*secondDepth w))
      (min (2*depth w) (secondDepth w))
  | clean {w : List 𝔽} (hn : ¬unitEnd w) (hc : stateC w) : Mode w (4*depth w) (2*depth w)
  | even {w : List 𝔽} {h : ℕ} (hn : ¬unitEnd w) (he : stateE w h) :
      Mode w (min (4*depth w) (3*h)) (min (2*depth w) (2*h))
  | odd {w : List 𝔽} {h : ℕ} (hn : ¬unitEnd w) (ho : stateO w h) :
      Mode w (min (4*depth w) (6*h)) (min (2*depth w) (3*h))

theorem Mode.bounds (hw : Mode w p q) : p ≤ 4*depth w ∧ q ≤ 2*depth w := by
  cases hw <;> omega

theorem Mode.unit_step (hw : Mode w p q) (hb : b ≠ 0) (ok : ¬blocked w b) :
    min (3*depth (w++[b])) (2*secondDepth (w++[b])) ≤ 3*q ∧
    min (2*depth (w++[b])) (secondDepth (w++[b])) ≤ p := by
  cases hw with
  | unit hu =>
    rcases lt_or_ge (2*secondDepth w) (3*depth w) with hl|hl
    · obtain ⟨hd,he⟩ := hu.regular.below_three_halves hb hl
      omega
    have he := (hu.regular.reset hb hl).1
    rcases lt_or_ge (secondDepth w) (2*depth w) with hh|hh
    · have := depth_below hb hh
      omega
    · omega
  | clean _ hc =>
    have := (hc.opening hb).1
    omega
  | @even h _ he =>
    rcases lt_trichotomy (3*h) (4*depth w) with hl|hl|hl
    · obtain ⟨_,_,hy,hd,_⟩ := he.left hb hl
      by_cases hh : depth w ≤ h
      · have := hd hh; omega
      · omega
    · have := (depth_high (he.small (by omega)) hb).1
      omega
    · have := (he.opening hb hl).1
      omega
  | @odd h hn ho =>
    rcases lt_trichotomy (2*depth w) (3*h) with hl|hl|hl
    · have := (ho.opening hb hl).1
      omega
    · have hs := (ho.boundary hb hl).1
      have hd : depth (w++[b]) ≤ 2*depth w :=
        le_of_not_gt fun he => ok ⟨hn,⟨hb,he⟩,hs⟩
      omega
    · have := (ho.strict hb hl).1
      omega

/-- The zero transition also gives the bounds in terms of the old first depth. -/
theorem Mode.zero_step (hw : Mode w p q) :
    ∃ p' q', Mode (w++[0]) p' q' ∧ p' ≤ 3*q ∧ q' ≤ p ∧
      p' ≤ 4*depth w ∧ q' ≤ 2*depth w := by
  have hn := no_unit_zero w
  cases hw with
  | unit hu =>
    have hz := hu.regular.zero
    split at hz
    · refine ⟨_,_,.even hn hz,?_⟩
      by_cases he : depth w < depth (w++[0])
      · have := zero_rise he; omega
      · omega
    · refine ⟨_,_,.clean hn hz.2,?_⟩
      have := hz.1
      omega
  | clean _ hc =>
    refine ⟨_,_,.clean hn hc.zero.2,?_⟩
    have := hc.zero.1
    omega
  | @even h _ he =>
    have hz := he.zero
    split at hz
    · refine ⟨_,_,.clean hn hz.2,?_⟩
      have := hz.1
      omega
    · refine ⟨_,_,.odd hn hz,?_⟩
      have := he.large (by omega)
      by_cases ht : depth w < depth (w++[0])
      · have := zero_rise ht; omega
      · omega
  | @odd h _ ho =>
    have hz := ho.zero
    split at hz
    · refine ⟨_,_,.clean hn hz.2,?_⟩
      have := hz.1
      omega
    · refine ⟨_,_,.even hn hz,?_⟩
      have := ho.second
      by_cases ht : depth w < depth (w++[0])
      · have := zero_rise ht; omega
      · omega

end WittCarryAtlas.High16
