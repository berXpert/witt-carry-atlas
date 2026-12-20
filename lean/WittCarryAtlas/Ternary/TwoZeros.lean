import WittCarryAtlas.Ternary.GapOpen

/-! # Three equivalent threshold tests for a unit-ending stem -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v : 𝔽} {s n h : ℕ}

abbrev twoZeros (w : List 𝔽) := w++[0]++[0]
abbrev repeatDepth (w : List 𝔽) (b : 𝔽) := depth (twoZeros w++[b]++[b])
abbrev repeatMin (w : List 𝔽) := min (repeatDepth w 1) (repeatDepth w (-1))

/-- The predicate in the divisibility manuscript includes the end-digit condition. -/
def exceptionalStep (w : List 𝔽) :=
  unitEnd w ∧ depth w = secondDepth w ∧ 3*depth w ≤ 2*depth (w++[0])

theorem stateR.two_zero_split (hr : stateR w) :
    (depth (w++[0]) ≤ depth w ∧ depth (twoZeros w) = depth (w++[0]) ∧ stateC (twoZeros w)) ∨
    (depth w < depth (w++[0]) ∧ stateO (twoZeros w) (depth w) ∧
      (depth (w++[0]) ≤ 2*depth w → depth (twoZeros w) = depth (w++[0])) ∧
      (2*depth w < depth (w++[0]) → 2*depth w < depth (twoZeros w))) := by
  rcases hr.first_zero with ⟨hx,hc|⟨he,hh⟩⟩|⟨hx,_,he⟩
  · exact .inl ⟨hx,hc.zero⟩
  · have hh' := he.zero
    rw [if_pos hh] at hh'
    exact .inl ⟨hx,hh'⟩
  · have ho := he.zero
    rw [if_neg hx.not_ge] at ho
    refine .inr ⟨hx,ho,?_,?_⟩
    · intro ht
      exact (zero_unequal (ht.trans_lt (he.large hx)).ne).trans (min_eq_left (ht.trans (he.large hx).le))
    · intro ht
      exact zero_depth_gt (he.2.2.1 0 le_rfl _ (by simp; omega)) ht

theorem stateR.two_ordinary (hr : stateR w) (hl : 2*depth (w++[0]) < 3*depth w) :
    depth (twoZeros w) = depth (w++[0]) ∧ 2*depth (twoZeros w) < secondDepth (twoZeros w) ∧
    ∀ b : 𝔽, b ≠ 0 → opens (twoZeros w) b ∧ 4*depth (w++[0]) < repeatDepth w b := by
  have hx : depth (twoZeros w) = depth (w++[0]) ∧ 2*depth (twoZeros w) < secondDepth (twoZeros w) ∧
      ∀ b : 𝔽, b ≠ 0 → opens (twoZeros w) b := by
    rcases hr.two_zero_split with ⟨_,hd,hc⟩|⟨_,ho,hd,_⟩
    · exact ⟨hd,hc.high,fun _ hb => hc.opening hb⟩
    · have he := hd (by omega)
      exact ⟨he,by rw [ho.second]; omega,fun _ hb => ho.opening hb (by omega)⟩
  refine ⟨hx.1,hx.2.1,fun b hb => ?_⟩
  have hh := hx.2.2 b hb
  refine ⟨hh,?_⟩
  have ht := hh.repeat.2
  rw [hh.1,hx.1,← mul_assoc] at ht
  exact ht

theorem stateR.two_boundary (hr : stateR w) (hh : 2*depth (w++[0]) = 3*depth w) :
    depth (twoZeros w) = depth (w++[0]) ∧ tied (twoZeros w) ∧
    ∀ b : 𝔽, b ≠ 0 →
      if b = trigger (twoZeros w) then
        secondDepth (twoZeros w++[b]) < 2*depth (twoZeros w++[b]) ∧
        repeatDepth w b = 4*depth (w++[0]) ∧ ¬cancelsAt (twoZeros w++[b]) b
      else opens (twoZeros w) b ∧ 4*depth (w++[0]) < repeatDepth w b := by
  have hp := depth_pos w
  rcases hr.two_zero_split with ⟨hd,_⟩|⟨_,ho,hd,_⟩
  · omega
  have hx := hd (by omega)
  have ht : tied (twoZeros w) := by rw [tied,ho.second,hx,hh]
  refine ⟨hx,ht,fun b hb => ?_⟩
  obtain ⟨he,_,hm⟩ := ho.boundary hb (by omega)
  split
  · rename_i hu
    have hc := cancelsAt_iff.mpr ⟨ht,hu⟩
    have hy := hc.2
    have hl : secondDepth (twoZeros w++[b]) < 2*depth (twoZeros w++[b]) := by omega
    exact ⟨hl,(depth_below hb hl).trans (by rw [he,hx]),no_consecutive hc b⟩
  · rename_i hu
    have hi := (hm hu).repeat.2
    rw [(hm hu).1,hx,← mul_assoc] at hi
    exact ⟨hm hu,hi⟩

theorem stateR.two_strict (hr : stateR w) (hh : 3*depth w < 2*depth (w++[0])) :
    secondDepth (twoZeros w) < 2*depth (twoZeros w) ∧
    ∀ b : 𝔽, b ≠ 0 → 2*depth (twoZeros w++[b]) < secondDepth (twoZeros w++[b]) ∧
      repeatDepth w b = 6*depth w ∧ repeatDepth w b < 4*depth (w++[0]) ∧
      ¬cancelsAt (twoZeros w++[b]) b := by
  rcases hr.two_zero_split with ⟨hd,_⟩|⟨_,ho,hd,hl⟩
  · omega
  have hx : 3*depth w < 2*depth (twoZeros w) := by
    rcases le_or_gt (depth (w++[0])) (2*depth w) with ht|ht
    · rw [hd ht]; exact hh
    · have := hl ht; omega
  refine ⟨ho.second.trans_lt hx,fun b hb => ?_⟩
  obtain ⟨he,hu⟩ := ho.strict hb hx
  have hp : 2*depth (twoZeros w++[b]) < secondDepth (twoZeros w++[b]) := by omega
  have hd' : repeatDepth w b = 6*depth w := (depth_high hp hb).1.trans (by omega)
  exact ⟨hp,hd',by omega,fun h => hp.ne' (cancelsAt_iff.mp h).1⟩


theorem stateR.boundary_min (hr : stateR w) (hh : 2*depth (w++[0]) = 3*depth w) :
    repeatMin w = 4*depth (w++[0]) := by
  obtain ⟨_,ht,hb⟩ := hr.two_boundary hh
  have hp := hb 1 one_ne_zero
  have hn := hb (-1) (by simp)
  unfold repeatMin
  rcases sq_eq_one_iff.mp (unit_sq ht.trigger_ne) with he|he
  · rw [if_pos he.symm] at hp
    rw [if_neg (by rw [he]; decide)] at hn
    rw [hp.2.1,min_eq_left hn.2.le]
  · rw [if_pos he.symm] at hn
    rw [if_neg (by rw [he]; decide)] at hp
    rw [hn.2.1,min_eq_right hp.2.le]

theorem stateR.two_tests (hr : stateR w) :
    let t := depth (w++[0])
    let x := depth (twoZeros w)
    let y := secondDepth (twoZeros w)
    (2*t < 3*depth w ↔ 2*x < y) ∧ (2*t = 3*depth w ↔ y = 2*x) ∧
    (3*depth w < 2*t ↔ y < 2*x) ∧ (2*t < 3*depth w ↔ 4*t < repeatMin w) ∧
    (2*t = 3*depth w ↔ repeatMin w = 4*t) ∧ (3*depth w < 2*t ↔ repeatMin w < 4*t) := by
  dsimp only
  rcases lt_trichotomy (2*depth (w++[0])) (3*depth w) with hl|he|hu
  · obtain ⟨_,hy,h⟩ := hr.two_ordinary hl
    have hm : 4*depth (w++[0]) < repeatMin w :=
      lt_min (h 1 one_ne_zero).2 (h (-1) (by simp)).2
    omega
  · have hy := (hr.two_boundary he).2.1
    unfold tied at hy
    have hm := hr.boundary_min he
    omega
  · obtain ⟨hy,h⟩ := hr.two_strict hu
    have hm : repeatMin w < 4*depth (w++[0]) := (min_le_left _ _).trans_lt (h 1 one_ne_zero).2.2.1
    omega

theorem exceptional_iff (hw : unitEnd w) :
    (exceptionalStep w ↔ 3*depth w ≤ 2*depth (w++[0])) ∧
    (exceptionalStep w ↔ secondDepth (twoZeros w) ≤ 2*depth (twoZeros w)) ∧
    (exceptionalStep w ↔ repeatMin w ≤ 4*depth (w++[0])) ∧
    (exceptionalStep w ↔ ∃ b : 𝔽, b ≠ 0 ∧ ¬cancelsAt (twoZeros w++[b]) b) := by
  have hp := depth_pos w
  have he : exceptionalStep w ↔ 3*depth w ≤ 2*depth (w++[0]) :=
    ⟨fun h => h.2.2,fun h => ⟨hw,zero_rise (by omega),h⟩⟩
  have hr := hw.regular
  obtain ⟨hy,_,_,hm,_⟩ := hr.two_tests
  refine ⟨he,he.trans (by omega),he.trans (by omega),he.trans ?_⟩
  constructor
  · intro h
    rcases h.eq_or_lt with hh|hh
    · obtain ⟨_,ht,hb⟩ := hr.two_boundary hh.symm
      have hs := hb _ ht.trigger_ne
      rw [if_pos rfl] at hs
      exact ⟨_,ht.trigger_ne,hs.2.2⟩
    · exact ⟨1,one_ne_zero,((hr.two_strict hh).2 1 one_ne_zero).2.2.2⟩
  · rintro ⟨b,hb,hn⟩
    exact le_of_not_gt fun hl => hn ((hr.two_ordinary hl).2.2 b hb).1.repeat

theorem no_exception_iff :
    (∀ w, ¬exceptionalStep w) ↔
    ∀ w, unitEnd w → ∀ b : 𝔽, b ≠ 0 → cancelsAt (twoZeros w++[b]) b := by
  constructor
  · intro hn w hw b hb
    by_contra h
    exact hn w ((exceptional_iff hw).2.2.2.mpr ⟨b,hb,h⟩)
  · intro h w he
    obtain ⟨b,hb,hn⟩ := (exceptional_iff he.1).2.2.2.mp he
    exact hn (h w he.1 b hb)

end WittCarryAtlas.Ternary
