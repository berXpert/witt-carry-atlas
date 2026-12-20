import WittCarryAtlas.Ternary.RowUpdates

/-! # Unconditional spacing states

The three alternatives of R avoid taking the order of a possibly zero
rational row. Strict bounds are in thirds. Window parameters include the
index shift and encode the powers of 4/3 without division.
-/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {b a : 𝔽} {N k i j s t h n m : ℕ}

def stateR (w : List 𝔽) :=
  (∃ y, 0 < y ∧ above (evenRows w) 0 (2*y) ∧ aligned (oddRows w) 0 y ∧
    windows w 2 (6*y) (12*y)) ∨
  (∃ y, 3*depth w ≤ 2*y ∧ y ≤ 2*depth w ∧ aligned (evenRows w) 0 (depth w) ∧
    aligned (oddRows w) 0 y ∧ windows w 2 (9*depth w) (12*y)) ∨
  (aligned (evenRows w) 0 (depth w) ∧ above (oddRows w) 0 (6*depth w) ∧
    windows w 2 (9*depth w) (24*depth w))

def stateC (w : List 𝔽) :=
  above (evenRows w) 1 (4*depth w) ∧ above (oddRows w) 0 (8*depth w) ∧
    windows w 1 (12*depth w) (24*depth w)

def stateE (w : List 𝔽) (h : ℕ) :=
  0 < h ∧ aligned (evenRows w) 1 h ∧ above (oddRows w) 0 (6*h) ∧
    windows w 1 (12*h) (24*h)

def stateO (w : List 𝔽) (h : ℕ) :=
  0 < h ∧ h < depth w ∧ above (evenRows w) 1 (6*h) ∧ aligned (oddRows w) 0 (3*h) ∧
    windows w 2 (18*h) (48*h) ∧ (2*depth w = 3*h → wideOdd w h)

def carryState (w : List 𝔽) :=
  stateR w ∨ stateC w ∨ (∃ h, stateE w h) ∨ ∃ h, stateO w h

theorem stateC.initial : stateC [] := by
  rw [stateC,initial_depth]
  exact ⟨initial_even,initial_odd,windows.initial⟩

theorem stateR.low (hn : 0 < n) (he : above (evenRows w) 0 (2*n))
    (ho : aligned (oddRows w) 0 n) (hw : windows w 2 (6*n) (12*n)) : stateR w :=
  .inl ⟨n,hn,he,ho,hw⟩

theorem stateR.mid (he : aligned (evenRows w) 0 m) (ho : aligned (oddRows w) 0 n)
    (hl : 3*m ≤ 2*n) (hu : n ≤ 2*m) (hw : windows w 2 (9*m) (12*n)) : stateR w :=
  .inr (.inl ⟨n,by rwa [he.depth_eq],by rwa [he.depth_eq],
    by rwa [he.depth_eq],ho,by rwa [he.depth_eq]⟩)

theorem stateR.high (he : aligned (evenRows w) 0 m) (ho : above (oddRows w) 0 (6*m))
    (hw : windows w 2 (9*m) (24*m)) : stateR w :=
  .inr (.inr (by rw [he.depth_eq]; exact ⟨he,ho,hw⟩))

theorem even_aligned (w : List 𝔽) (hb : b ≠ 0) : aligned (evenCost w b) 0 (2*depth w) :=
  ⟨_,hb,unit_even_cost w hb⟩

theorem odd_aligned (w : List 𝔽) (hb : b ≠ 0) : aligned (oddCost w b) 0 (4*depth w) :=
  ⟨_,neg_ne_zero.mpr hb,unit_odd_cost w hb⟩

/-- Corrections dominate in both families. -/
theorem cost_dominates (hb : b ≠ 0) (he : above (evenRows w) 1 (4*depth w))
    (ho : above (oddRows w) 0 (6*depth w))
    (hw : windows (w++[b]) 2 (9*(2*depth w)) (12*(4*depth w))) :
    stateR (w++[b]) := by
  have hx := (even_update w b).right (ho.cut (by omega : 3*(2*depth w) ≤ _)) (even_aligned w hb)
  have hy := (odd_update w b).right he.next (odd_aligned w hb)
  exact stateR.mid hx hy (by omega) (by omega) hw

theorem stateC.unit (hc : stateC w) (hb : b ≠ 0) : stateR (w++[b]) := by
  obtain ⟨he,ho,hw⟩ := hc
  apply cost_dominates hb he (ho.cut (by omega))
  apply hw.shift <;> omega

theorem stateR.unit (hr : stateR w) (hb : b ≠ 0) : stateR (w++[b]) := by
  have hp := depth_pos w
  have e := even_update w b
  have o := odd_update w b
  have ec := even_aligned w hb
  have oc := odd_aligned w hb
  have reset (he : aligned (evenRows w) 0 (depth w)) :
      aligned (oddRows (w++[b])) 0 (3*depth w) :=
    o.left he.tail.next (oc.low (by omega))
  rcases hr with ⟨y,hy,he,ho,hw⟩|⟨y,hl,hu,he,ho,hw⟩|⟨he,ho,hw⟩
  · have hh := he.depth_lt
    apply stateR.high (e.left ho (ec.low (by omega)))
    · exact o.high (he.tail.next.cut (by omega)) (oc.low (by omega))
    · apply hw.shift <;> omega
  · rcases hu.eq_or_lt with rfl|ht
    · rcases e.tie ho ec with hx|hx
      · apply stateR.mid hx (reset he) (by omega) (by omega)
        apply hw.shift <;> omega
      · apply stateR.low (by omega : 0 < 3*depth w) (hx.cut (by omega)) (reset he)
        apply hw.shift <;> omega
    · apply stateR.mid (e.left ho (ec.low (by omega))) (reset he) (by omega) (by omega)
      apply hw.shift <;> omega
  · apply stateR.mid (e.right (ho.cut (by omega)) ec) (reset he) (by omega) (by omega)
    apply hw.shift <;> omega

theorem stateE.unit (he : stateE w h) (hb : b ≠ 0) : stateR (w++[b]) := by
  obtain ⟨hh,hx,hy,hw⟩ := he
  have hp := depth_pos w
  have e := even_update w b
  have o := odd_update w b
  have ec := even_aligned w hb
  have oc := odd_aligned w hb
  by_cases ht : h < depth w
  · apply stateR.low (by omega : 0 < 3*h) (e.high (hy.cut (by omega)) (ec.low (by omega)))
      (o.left hx.next (oc.low (by omega)))
    apply hw.shift <;> omega
  have ht' := e.right (hy.cut (by omega)) ec
  rcases lt_trichotomy (3*h) (4*depth w) with hl|hl|hl
  · apply stateR.mid ht' (o.left hx.next (oc.low (by omega))) (by omega) (by omega)
    apply hw.shift <;> omega
  · have hq := hx.next
    rw [hl] at hq
    rcases o.tie hq oc with hr|hr
    · apply stateR.mid ht' hr (by omega) (by omega)
      apply hw.shift <;> omega
    · apply stateR.high ht' (hr.cut (by omega))
      apply hw.shift <;> omega
  · apply stateR.mid ht' (o.right (hx.next.low (by omega)) oc) (by omega) (by omega)
    apply hw.shift <;> omega


/-- At equality the even lead may disappear. Row zero determines the
whole family up to 4h. No upper bound on its new order is needed. -/
theorem stateO.special (ho : stateO w h) (hb : b ≠ 0) (hx : 2*depth w = 3*h) :
    aligned (oddRows (w++[b])) 0 (6*h) ∧ 3*h ≤ depth (w++[b]) ∧
    (if depth (w++[b]) ≤ 4*h then aligned (evenRows (w++[b])) 0 (depth (w++[b]))
      else above (evenRows (w++[b])) 0 (12*h)) := by
  obtain ⟨hh,_,he,hy,_,hw⟩ := ho
  have hc := even_aligned w hb
  rw [hx] at hc
  have ht := odd_aligned w hb
  rw [show 4*depth w = 6*h by omega] at ht
  refine ⟨(odd_update w b).right he.next ht,?_,?_⟩
  · rcases (even_update w b).tie hy hc with ha|ha
    · exact ha.depth_eq.ge
    · have := ha.depth_lt; omega
  · have hw' := hw hx
    have hl : 4*h < 3*depth w := by omega
    split
    · rename_i hn
      have hf := depth_first (w++[b])
      exact ⟨_,hf.2.2,fun k _ => hw'.unit hb hl hn (row_zero_iff.mpr ⟨hf.1,rfl⟩) k⟩
    · rename_i hn
      have hf := (depth_first (w++[b])).1
      have hz : AtWeight (wordGhost (w++[b]) 0) (4*h) 0 :=
        row_zero_iff.mpr ⟨hf.cut (by omega),le_order_iff.mp hf _ (by omega)⟩
      have hm : marks (evenRows (w++[b])) 0 (4*h) 0 :=
        fun k _ => hw'.unit hb hl le_rfl hz k
      exact hm.cancel.cut (by omega)

theorem stateO.unit (ho : stateO w h) (hb : b ≠ 0) : stateR (w++[b]) := by
  have ⟨hh,hl,he,hy,hw,_⟩ := ho
  rcases lt_trichotomy (2*depth w) (3*h) with hx|hx|hx
  · apply cost_dominates hb (he.cut (by omega)) (hy.low (by omega))
    apply hw.shift <;> omega
  · obtain ⟨h1,h2,h3⟩ := ho.special hb hx
    split at h3
    · apply stateR.mid h3 h1 (by omega) (by omega)
      apply hw.shift <;> omega
    · apply stateR.low (by omega : 0 < 6*h) (h3.cut (by omega)) h1
      apply hw.shift <;> omega
  · apply stateR.high ((even_update w b).left hy ((even_aligned w hb).low (by omega)))
    · exact (odd_update w b).high (he.next.cut (by omega)) ((odd_aligned w hb).low (by omega))
    · apply hw.shift <;> omega

end WittCarryAtlas.Ternary
