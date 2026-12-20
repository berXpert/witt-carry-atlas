import WittCarryAtlas.Ternary.GapCoefficients

/-! # Exact pairs and returns after a positive gap -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v : 𝔽} {s n h : ℕ}

theorem trapped.open_gap (ht : trapped w) (n : ℕ) (hb : b ≠ 0) :
    depth (gap w (n+1)++[b]) = 2*depth w ∧ secondDepth (gap w (n+1)++[b]) = 4*depth w ∧
    trigger (gap w (n+1)++[b]) = b := by
  obtain ⟨hd,_,hc⟩ := ht.positive_gap n
  obtain ⟨hx,hy,hs⟩ := hc.opening hb
  exact ⟨by omega,hy.trans (by rw [hx,hd]; omega),hs⟩

theorem trapped.gap_pair (ht : trapped w) (n : ℕ) (hb : b ≠ 0) (hc : c ≠ 0) :
    secondDepth (gap w (n+1)++[b,c]) = 6*depth w ∧
    (c ≠ b → depth (gap w (n+1)++[b,c]) = 4*depth w ∧
      lowSign (gap w (n+1)++[b,c]) = -b) := by
  obtain ⟨hd,_,hs⟩ := ht.open_gap n hb
  have hh := ((ht.positive_gap n).2.2.opening hb).2.1
  have he := ((after_unit _ hb).at_tie hc hh).1
  rw [hd,← mul_assoc] at he
  refine ⟨by simpa using he,fun hn => ?_⟩
  have hh' := depth_decline hh hc (by rw [hs]; exact hn)
  rw [hs,hd,← mul_assoc] at hh'
  simpa using hh'

theorem trapped.crossing (ht : trapped w) (he : 3*secondDepth w = 5*depth w)
    (n : ℕ) (hb : b ≠ 0) (hc : c ≠ 0) :
    let f := A (w++[0]++[b,b]) - A (gap w (n+2)++[c,c])
    Van f (5*depth w) ∧ f.coeff (5*depth w) = secondSign w - lowSign w ∧
    (Van f (5*depth w+1) ↔ secondSign w = lowSign w) ∧
    (HasOrder f (5*depth w) ↔ secondSign w ≠ lowSign w) := by
  have ha := ht.short_repeat hb
  rw [he] at ha
  have hh := ht.long_repeat n hc
  have hv := ha.1.sub hh.1
  have hx := show (A (w++[0]++[b,b]) - A (gap w (n+2)++[c,c])).coeff (5*depth w) =
      secondSign w - lowSign w by rw [coeff_sub,ha.2.1,hh.2.1]
  refine ⟨hv,hx,⟨fun h => sub_eq_zero.mp (hx.symm.trans (le_order_iff.mp h _ (by omega))),?_⟩,?_⟩
  · intro h
    apply le_order_iff.mpr
    intro i hi
    rcases (show i ≤ 5*depth w by omega).eq_or_lt with rfl|hl
    · rw [hx,h,sub_self]
    · exact le_order_iff.mp hv _ hl
  · rw [hasOrder_iff,and_iff_right (le_order_iff.mp hv),hx,sub_ne_zero]

def returnWord (w : List 𝔽) (g : ℕ) (b c : 𝔽) := gap w g ++ [b,b] ++ [0] ++ [c]

private theorem after_repeat (w : List 𝔽) (hb : b ≠ 0) : stateR (w++[b,b]) := by
  simpa using after_unit (w++[b]) hb

theorem trapped.short_return (ht : trapped w) (hb : b ≠ 0) (hc : c ≠ 0) :
    trapped (returnWord w 1 b c) ∧ depth (returnWord w 1 b c) = 6*secondDepth w ∧
    secondDepth (returnWord w 1 b c) = 18*depth w := by
  obtain ⟨hl,hu⟩ := ht.2
  have hd := (ht.short_repeat hb).depth_sign.1
  have he := (ht.gap_pair 0 hb hb).1
  simp only [gap] at he
  have hr : stateR (w++[0]++[b,b]) := after_repeat _ hb
  obtain ⟨hh,hx,hy⟩ := hr.enter (by omega) (by omega) hc
  rw [hd] at hx
  rw [he] at hy
  simp only [returnWord,gap] at *
  exact ⟨hh,hx.trans (by omega),hy.trans (by omega)⟩

theorem trapped.long_return (ht : trapped w) (n : ℕ) (hb : b ≠ 0) (hc : c ≠ 0) :
    trapped (returnWord w (n+2) b c) ∧ depth (returnWord w (n+2) b c) = 10*depth w ∧
    secondDepth (returnWord w (n+2) b c) = 18*depth w := by
  have hp := depth_pos w
  have hd := (ht.long_repeat n hb).depth_sign.1
  have he : secondDepth (gap w (n+2)++[b,b]) = 6*depth w := (ht.gap_pair (n+1) hb hb).1
  have hr : stateR (gap w (n+2)++[b,b]) := after_repeat _ hb
  obtain ⟨hh,hx,hy⟩ := hr.enter (by omega) (by omega) hc
  rw [hd] at hx
  rw [he] at hy
  exact ⟨hh,hx.trans (by omega),hy.trans (by omega)⟩

theorem trapped.double_return (ht : trapped w) (hb : b ≠ 0) (hc : c ≠ 0)
    (hu : u ≠ 0) (hv : v ≠ 0) :
    let z := returnWord (returnWord w 1 b c) 1 u v
    trapped z ∧ depth z = 108*depth w ∧ secondDepth z = 108*secondDepth w := by
  obtain ⟨ht',hd,he⟩ := ht.short_return hb hc
  obtain ⟨hz,hx,hy⟩ := ht'.short_return hu hv
  dsimp only
  exact ⟨hz,by omega,by omega⟩

end WittCarryAtlas.Ternary
