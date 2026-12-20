import WittCarryAtlas.Ternary.TrapRuns

/-! # Signed openings and recursion through arbitrary zero gaps -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v : 𝔽} {s n h : ℕ}

def gap (w : List 𝔽) : ℕ → List 𝔽
  | 0 => w
  | n+1 => gap w n ++ [0]

theorem gap_eq (w : List 𝔽) (n : ℕ) : gap w n = w ++ List.replicate n 0 := by
  induction n with
  | zero => simp [gap]
  | succ n ih => rw [gap,ih,List.append_assoc,← List.replicate_succ']

def gapState (w : List 𝔽) :=
  stateC w ∨ (∃ h, stateE w h) ∨ ∃ h, stateO w h ∧ windows w 1 (24*h) (48*h)

theorem after_zero_strong (w : List 𝔽) : gapState (w++[0]) := by
  rcases carry_cases w with hr|hc|⟨h,he⟩|⟨h,ho⟩
  · have hh := hr.zero
    split at hh
    · exact .inr (.inl ⟨_,hh⟩)
    · exact .inl hh.2
  · exact .inl hc.zero.2
  · have hh := he.zero
    split at hh
    · exact .inl hh.2
    · exact .inr (.inr ⟨_,hh,he.zero_windows (by omega)⟩)
  · have hh := ho.zero
    split at hh
    · exact .inl hh.2
    · exact .inr (.inl ⟨_,hh⟩)

theorem gap_state (w : List 𝔽) (n : ℕ) : gapState (gap w (n+1)) := after_zero_strong _

theorem stateC.persist (hc : stateC w) (n : ℕ) :
    depth (gap w n) = depth w ∧ stateC (gap w n) := by
  induction n with
  | zero => exact ⟨rfl,hc⟩
  | succ n ih => exact ⟨ih.2.zero.1.trans ih.1,ih.2.zero.2⟩

theorem marks.B_sign (hm : marks (oddRows w) 0 h a) (ha : a ≠ 0) (hl : h < 3*depth w) :
    secondDepth w = h ∧ secondSign w = a := by
  have hh := hm 0 le_rfl
  rw [pow_zero,mul_one] at hh
  obtain ⟨hv,he⟩ := (row_one_iff hl).mp hh
  exact First.second_sign (w := w) ⟨hv,he,ha⟩

theorem above.second_strict (ho : above (oddRows w) 0 (3*h)) (hl : h < 3*depth w) :
    h < secondDepth w := by
  by_contra! he
  exact (second_first w).2.2 (ho.B_zero (i := secondDepth w) (by omega) (by omega))

abbrev opens (w : List 𝔽) (b : 𝔽) :=
  depth (w++[b]) = 2*depth w ∧ tied (w++[b]) ∧ trigger (w++[b]) = b

theorem opens.repeat (ho : opens w b) : cancelsAt (w++[b]) b :=
  cancelsAt_iff.mpr ⟨ho.2.1,ho.2.2.symm⟩

private theorem signed_cost (hb : b ≠ 0) (hx : 2*depth w ≤ depth (w++[b]))
    (he : above (evenRows w) 1 (4*depth w)) :
    secondDepth (w++[b]) = 4*depth w ∧ secondSign (w++[b]) = b := by
  have hm := (odd_update w b).test (he.next.atMark le_rfl) (unit_odd_cost w hb)
  rw [zero_sub,neg_neg] at hm
  have hp := depth_pos w
  exact hm.B_sign hb (by omega)

private theorem opens_of (hd : depth (w++[b]) = 2*depth w)
    (he : secondDepth (w++[b]) = 4*depth w ∧ secondSign (w++[b]) = b) : opens w b := by
  have ht : tied (w++[b]) := he.1.trans (by rw [hd]; omega)
  exact ⟨hd,ht,by rw [trigger,← ht]; exact he.2⟩

theorem stateC.high (hc : stateC w) : 2*depth w < secondDepth w :=
  (hc.2.1.cut (by omega : 6*depth w ≤ 8*depth w)).second_gt

theorem stateC.opening (hc : stateC w) (hb : b ≠ 0) : opens w b :=
  opens_of (depth_high hc.high hb).1 (signed_cost hb (depth_high hc.high hb).1.ge hc.1)

theorem stateO.second (ho : stateO w h) : secondDepth w = 3*h :=
  ho.2.2.2.1.second_eq (by have := ho.2.1; omega)

theorem stateO.opening (ho : stateO w h) (hb : b ≠ 0) (hl : 2*depth w < 3*h) :
    opens w b := by
  have hd := (depth_high (show 2*depth w < secondDepth w by rw [ho.second]; exact hl) hb).1
  exact opens_of hd (signed_cost hb hd.ge (ho.2.2.1.cut (by omega)))

theorem stateO.boundary (ho : stateO w h) (hb : b ≠ 0) (he : 2*depth w = 3*h) :
    secondDepth (w++[b]) = 4*depth w ∧ secondSign (w++[b]) = b ∧
    (b ≠ trigger w → opens w b) := by
  have ht : tied w := ho.second.trans he.symm
  have hx := unit_depth_ge (w := w) hb
  rw [ht,min_self] at hx
  have hs := signed_cost hb hx (ho.2.2.1.cut (by omega))
  exact ⟨hs.1,hs.2,fun hn => opens_of (depth_decline ht hb hn).1 hs⟩

theorem stateO.strict (ho : stateO w h) (hb : b ≠ 0) (hh : 3*h < 2*depth w) :
    depth (w++[b]) = 3*h ∧ 6*h < secondDepth (w++[b]) := by
  have hd := (depth_below hb (ho.second.trans_lt hh)).trans ho.second
  have hp := ho.1
  refine ⟨hd,above.second_strict ?_ (by omega)⟩
  exact (odd_update w b).high (ho.2.2.1.next.cut (by omega)) ((unit_odd_cost w hb).low (by omega))


theorem stateE.small (he : stateE w h) (hx : depth w ≤ h) :
    2*depth w < secondDepth w :=
  (he.2.2.1.cut (by omega : 6*depth w ≤ 6*h)).second_gt

theorem stateE.large (he : stateE w h) (hx : h < depth w) :
    2*h < secondDepth w :=
  (he.2.2.1.cut (by omega : 3*(2*h) ≤ 6*h)).second_strict (by omega)

theorem stateE.opening (he : stateE w h) (hb : b ≠ 0) (hl : 4*depth w < 3*h) :
    opens w b := by
  have hd := (depth_high (he.small (by omega)) hb).1
  exact opens_of hd (signed_cost hb hd.ge (he.2.1.low hl))

theorem stateE.left (he : stateE w h) (hb : b ≠ 0) (hl : 3*h < 4*depth w) :
    2*h < 3*depth (w++[b]) ∧ h < depth (w++[b]) ∧ secondDepth (w++[b]) = 3*h ∧
    (depth w ≤ h → depth (w++[b]) = 2*depth w) ∧
    (h < depth w → 2*h < depth (w++[b])) := by
  have hd (hx : depth w ≤ h) := (depth_high (he.small hx) hb).1
  have hu (hx : h < depth w) : 2*h < depth (w++[b]) := by
    have := he.large hx
    have := unit_depth_ge (w := w) hb
    omega
  have hx : h < depth (w++[b]) := by
    rcases le_or_gt (depth w) h with h₁|h₁
    · rw [hd h₁]; omega
    · have := hu h₁; omega
  exact ⟨by omega,hx,((odd_update w b).left he.2.1.next
    ((unit_odd_cost w hb).low (by omega))).second_eq (by omega),hd,hu⟩

theorem stateE.boundary (he : stateE w h) (hb : b ≠ 0) (hx : 3*h = 4*depth w)
    (hm : marks (evenRows w) 1 h a) (ha : a ≠ 0) :
    depth (w++[b]) = 2*depth w ∧ (B (w++[b])).coeff (4*depth w) = a+b ∧
    if b = a then tied (w++[b]) ∧ trigger (w++[b]) = -b
    else 2*depth (w++[b]) < secondDepth (w++[b]) := by
  have hd := (depth_high (he.small (by omega)) hb).1
  have hm' : marks (nextRow (evenRows w)) 0 (3*h) a := by
    intro k _
    simpa only [nextRow,pow_succ,mul_comm 3,mul_assoc] using hm (k+1) (by omega)
  rw [hx] at hm'
  have hs := (odd_update w b).test hm' (unit_odd_cost w hb)
  rw [sub_neg_eq_add] at hs
  have h0 := hs 0 le_rfl
  rw [pow_zero,mul_one] at h0
  have hp := depth_pos w
  have ht : 4*depth w < 3*depth (w++[b]) := by omega
  have hc := ((row_one_iff ht).mp h0).2
  refine ⟨hd,hc,?_⟩
  split
  · rename_i hn
    subst a
    rw [show b+b = -b from (by decide : ∀ z : 𝔽, z+z = -z) b] at hs
    obtain ⟨he',hh⟩ := hs.B_sign (neg_ne_zero.mpr hb) ht
    have ht' : tied (w++[b]) := by unfold tied; omega
    exact ⟨ht',by rw [trigger,← ht']; exact hh⟩
  · rename_i hn
    rw [(by decide : ∀ x y : 𝔽, x ≠ 0 → y ≠ 0 → y ≠ x → x+y = 0) a b ha hb hn] at hs
    have := hs.cancel.second_strict ht
    omega

theorem stateR.low_zero (hr : stateR w) (hl : 2*secondDepth w < 3*depth w) :
    stateE (w++[0]) (secondDepth w) ∧
    marks (evenRows (w++[0])) 1 (secondDepth w) (secondSign w) := by
  have he := hr.zero
  rw [if_pos hl] at he
  have ho := hr.invariants.2.1
  rw [if_pos (by omega)] at ho
  obtain ⟨a,ha,hm⟩ := ho
  have hs := (hm.B_sign ha (by omega)).2
  rw [hs]
  refine ⟨he,?_⟩
  have hz := zero_even_cost (w := w) (by omega : 3*secondDepth w < 9*depth w)
  simpa using (even_update w 0).test (s := 1) (fun k _ => hm k (by omega)) (hz.atMark le_rfl)

theorem stateR.four_thirds (hr : stateR w) (hx : 3*secondDepth w = 4*depth w) (hb : b ≠ 0) :
    depth (w++[0]++[b]) = 2*depth w ∧
    if b = secondSign w then tied (w++[0]++[b]) ∧ trigger (w++[0]++[b]) = -b
    else 2*depth (w++[0]++[b]) < secondDepth (w++[0]++[b]) := by
  have hp := depth_pos w
  have hd := zero_unequal (w := w) (by omega)
  obtain ⟨he,hm⟩ := hr.low_zero (by omega)
  obtain ⟨hd',_,hs⟩ := he.boundary hb (by omega) hm (second_first w).2.2
  exact ⟨by omega,hs⟩

theorem stateR.enter (hr : stateR w) (hl : depth w < secondDepth w)
    (hu : 3*secondDepth w < 4*depth w) (hb : b ≠ 0) :
    trapped (w++[0]++[b]) ∧ depth (w++[0]++[b]) = 2*depth w ∧
    secondDepth (w++[0]++[b]) = 3*secondDepth w := by
  have hd := zero_unequal hl.ne
  obtain ⟨_,_,he,hx,_⟩ := (hr.low_zero (by omega)).1.left hb (by omega)
  have := hx (by omega)
  exact ⟨⟨⟨_,_,hb,rfl⟩,by unfold inBand; omega⟩,by omega,he⟩


theorem stateR.first_zero (hr : stateR w) :
    (depth (w++[0]) ≤ depth w ∧
      (stateC (w++[0]) ∨ (stateE (w++[0]) (secondDepth w) ∧ depth (w++[0]) ≤ secondDepth w))) ∨
    (depth w < depth (w++[0]) ∧ depth w = secondDepth w ∧ stateE (w++[0]) (depth w)) := by
  have hz := hr.zero
  split at hz
  · by_cases hx : depth w < depth (w++[0])
    · exact .inr ⟨hx,zero_rise hx,by rw [zero_rise hx]; exact hz⟩
    refine .inl ⟨by omega,.inr ⟨hz,?_⟩⟩
    by_cases hh : depth w = secondDepth w
    · omega
    · rw [zero_unequal hh]; omega
  · exact .inl ⟨hz.1.le,.inl hz.2⟩

theorem stateR.short_open (hr : stateR w) (hh : 4*depth w < 3*secondDepth w)
    (hb : b ≠ 0) : opens (w++[0]) b := by
  have hz := hr.zero
  split at hz
  · have := zero_unequal (w := w) (by omega)
    exact hz.opening hb (by omega)
  · exact hz.2.opening hb

theorem stateR.short_equal (hr : stateR w) (hh : secondDepth w ≤ depth w)
    (hx : depth (w++[0]) ≤ depth w) (hb : b ≠ 0) :
    depth (w++[0]++[b]) = 2*secondDepth w ∧ secondDepth (w++[0]++[b]) = 3*secondDepth w := by
  have hp := depth_pos w
  have he := (hr.low_zero (by omega)).1
  have ht : depth (w++[0]) = secondDepth w := by
    rcases hh.eq_or_lt with hh|hh
    · have hv : Van (A (w++[0])) (depth w) := by
        rw [A,U_append_zero]
        exact (depth_first w).1.add ((second_first w).1.cut hh.ge)
      have : depth w ≤ depth (w++[0]) := ENat.coe_le_coe.mp (le_trans hv (d_eq_natTrailingDegree (w++[0])).le)
      omega
    · rw [zero_unequal hh.ne',min_eq_right hh.le]
  obtain ⟨_,_,hy,hd,_⟩ := he.left hb (by have := he.1; omega)
  exact ⟨(hd ht.le).trans (by rw [ht]),hy⟩

theorem stateR.rise_open (hr : stateR w) (hx : depth w < depth (w++[0])) (hb : b ≠ 0) :
    2*depth w < depth (w++[0]++[b]) ∧ secondDepth (w++[0]++[b]) = 3*depth w := by
  rcases hr.first_zero with h|⟨_,_,he⟩
  · exact (hx.not_ge h.1).elim
  obtain ⟨_,_,hy,_,hd⟩ := he.left hb (by omega)
  exact ⟨hd hx,hy⟩

end WittCarryAtlas.Ternary
