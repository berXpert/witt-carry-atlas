import WittCarryAtlas.Ternary.DivisibilityWindows
import WittCarryAtlas.Ternary.GapCounts

/-! # The source two positions earlier and the factor six -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v : 𝔽} {s n h : ℕ}

theorem Safe.even_depth (hs : Safe w) (hw : unitEnd w) (hh : 3*depth w ≤ 2*secondDepth w) :
    2 ∣ depth w := by
  have hp := hw.scales.1
  have := hs.scale_even.1
  omega

theorem Safe.low_Q (hs : Safe w) (hl : secondDepth w < 2*depth w) :
    Q w = secondDepth w :=
  (hs.low_end hl.le).scales.2.trans (min_eq_right hl.le)

theorem Safe.low_zero_unit (hs : Safe (w++[0]++[b])) (hb : b ≠ 0)
    (hl : secondDepth (w++[0]++[b]) < 2*depth (w++[0]++[b])) :
    unitEnd w ∧ secondDepth w < 2*depth w ∧
    secondDepth (w++[0]++[b]) = 3*secondDepth w := by
  have hv := hs.prefix
  have hw := hv.prefix
  have hd := (depth_high hv.high_zero hb).1
  have he := (hs.low_Q hl).symm.trans ((hv.scale_unit hb).2.trans (zero_scales w).1)
  have hh : secondDepth w < 2*depth w := by
    by_contra! hy
    have hp := depth_pos w
    have := zero_unequal (w := w) (by omega)
    omega
  exact ⟨hw.low_end hh.le,hh,by omega⟩

theorem Safe.two_source (hs : Safe (w++[a]++[b]))
    (hl : secondDepth (w++[a]++[b]) < 2*depth (w++[a]++[b])) :
    secondDepth (w++[a]++[b]) = 3*Q w := by
  have hb : b ≠ 0 := by
    intro he
    subst b
    exact hl.not_ge hs.high_zero.le
  by_cases ha : a = 0
  · subst a
    obtain ⟨_,hh,he⟩ := hs.low_zero_unit hb hl
    rw [he,hs.prefix.prefix.low_Q hh]
  · exact (hs.low_Q hl).symm.trans
      ((hs.prefix.scale_unit hb).2.trans (hs.prefix.prefix.scale_unit ha).1)

theorem Safe.low_source (hs : Safe w) (hl : secondDepth w < 2*depth w) :
    ∃ p a b, w = p++[a]++[b] ∧ Safe p ∧ b ≠ 0 ∧ secondDepth w = 3*Q p := by
  obtain ⟨l,b,hb,rfl⟩ := hs.low_end hl.le
  rcases l.eq_nil_or_concat with rfl|⟨p,a,he⟩
  · exact (hl.ne (stateC.initial.opening hb).2.1).elim
  · rw [List.concat_eq_append] at he
    subst l
    exact ⟨p,a,b,rfl,hs.prefix.prefix,hb,hs.two_source hl⟩

theorem Safe.six (hs : Safe w) (hl : secondDepth w < 2*depth w) : 6 ∣ secondDepth w := by
  obtain ⟨p,_,_,_,hp,_,he⟩ := hs.low_source hl
  have := hp.scale_even.2
  omega

theorem safe_of_no_exception (hn : ∀ v, ¬exceptionalStep v) (w : List 𝔽) : Safe w :=
  fun v _ _ => hn v

theorem six_of_no_exception (hn : ∀ v, ¬exceptionalStep v)
    (hl : secondDepth w < 2*depth w) : 6 ∣ secondDepth w :=
  (safe_of_no_exception hn w).six hl

theorem no_exception_count_iff :
    (∀ v, ¬exceptionalStep v) ↔ ∀ v, unitEnd v → lastCount (twoZeros v) 2 = 2 := by
  constructor
  · intro hn v hv
    have hl := lt_of_not_ge (mt (exceptional_iff hv).1.mpr (hn v))
    have := hv.regular.two_probes
    rw [if_pos hl] at this
    exact (Prod.mk.inj this).1
  · intro hh v he
    exact ((exceptional_count he.1).mp he).ne (hh v he.1)

theorem six_of_repeats
    (hr : ∀ v, unitEnd v → ∀ b : 𝔽, b ≠ 0 → cancelsAt (twoZeros v++[b]) b)
    (hl : secondDepth w < 2*depth w) : 6 ∣ secondDepth w :=
  six_of_no_exception (no_exception_iff.mpr hr) hl

theorem six_of_counts (hc : ∀ v, unitEnd v → lastCount (twoZeros v) 2 = 2)
    (hl : secondDepth w < 2*depth w) : 6 ∣ secondDepth w :=
  six_of_no_exception (no_exception_count_iff.mpr hc) hl

end WittCarryAtlas.Ternary
