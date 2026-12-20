import WittCarryAtlas.Ternary.ZeroTail
import WittCarryAtlas.Ternary.TwoZeros

/-! # Two-zero tail bounds for the regular state, including all unit endings -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v : 𝔽} {s n h : ℕ}
variable {j i m k : ℕ}

theorem stateR.even_mark (hr : stateR w) (hy : 3*depth w ≤ 2*secondDepth w) (k : ℕ) :
    AtWeight (evenRows w k) (depth w*3^k) (lowSign w) := by
  have he := hr.invariants.1
  rw [if_pos hy] at he
  obtain ⟨a,_,ha⟩ := he
  have ht := ha 0 le_rfl
  rw [pow_zero,mul_one] at ht
  have hs : lowSign w = a := (row_zero_iff.mp ht).2
  rw [hs]
  exact ha k (Nat.zero_le _)

theorem stateR.zero_signed (hr : stateR w) (hy : 3*depth w ≤ 2*secondDepth w) :
    secondDepth (w++[0]) = 3*depth w ∧ secondSign (w++[0]) = lowSign w := by
  have hp := depth_pos w
  have h := hr.even_mark hy 1
  rw [pow_one,mul_comm] at h
  apply error_first _ (show lowSign w ≠ 0 from (depth_first w).2.2)
  apply error_shift_low (by omega) (by norm_num; omega)
  exact error_from_ghost h (by norm_num; omega)

theorem stateR.third_mark (hr : stateR w) (hu : secondDepth w ≤ 2*depth w) :
    AtWeight (errorRow w 3) (3*secondDepth w) (secondSign w) := by
  have hp := depth_pos w
  have ho := hr.invariants.2.1
  rw [if_pos hu] at ho
  obtain ⟨b,hb,hm⟩ := ho
  have hx := hm 1 (by decide)
  rw [pow_one,mul_comm] at hx
  rw [(hm.B_sign hb (by omega)).2]
  exact error_from_ghost hx (by norm_num; omega)

theorem stateR.third_late (hr : stateR w) (hu : 5*depth w < 3*secondDepth w) :
    AtWeight (errorRow w 3) (5*depth w) 0 := by
  by_cases h : secondDepth w ≤ 2*depth w
  · exact (hr.third_mark h).lower hu
  have ho := hr.invariants.2.1
  rw [if_neg h] at ho
  have := depth_pos w
  exact error_from_ghost (ho 1 (by decide) _ (by norm_num; omega)) (by norm_num; omega)

private theorem exp_bound (hk : 2 ≤ k) : 4*k+1 ≤ 3^k := by
  induction k, hk using Nat.le_induction with
  | base => decide
  | succ k hk ih => rw [pow_succ]; omega

/-- The inherited row at j+2 vanishes strictly below (2j+5)d.
The even bound is tight already at j = 2. -/
theorem stateR.higher_low (hr : stateR w) (hy : 3*depth w ≤ 2*secondDepth w)
    (hj : 2 ≤ j) (hi : i < (2*j+5)*depth w) : AtWeight (errorRow w (j+2)) i 0 := by
  apply error_from_ghost
  · let k := j/2+1
    have hk : 2 ≤ k := by unfold k; omega
    have hh := exp_bound hk
    rcases (show j+2 = 2*k ∨ j+2 = 2*k+1 by unfold k; omega) with he|he
    · rw [he]
      apply (hr.even_mark hy k).lower
      rw [mul_comm (depth w)]
      exact hi.trans_le (Nat.mul_le_mul_right _ (by omega))
    rw [he]
    have ho := hr.invariants.2.1
    split at ho
    · obtain ⟨_,_,hm⟩ := ho
      apply (hm k (by omega)).lower
      have ht := Nat.mul_le_mul_right (depth w) (show 2*(2*j+5) ≤ 3*3^k by omega)
      have hv := Nat.mul_le_mul_right (3^k) hy
      rw [mul_assoc 2,mul_assoc 3,mul_comm (3^k)] at ht
      rw [mul_assoc 2,mul_assoc 3] at hv
      omega
    · apply ho k (by omega)
      have ht := Nat.mul_le_mul_right (depth w) (show 2*j+5 ≤ 2*3^k by omega)
      rw [mul_assoc 2,mul_comm (3^k)] at ht
      rw [mul_assoc]
      omega
  · exact hi.trans_le (Nat.mul_le_mul_right _ (by have := triple_gap (j := j+2) (by omega); omega))

theorem stateR.two_keeps (hr : stateR w) (hy : 3*depth w ≤ 2*secondDepth w) :
    depth (twoZeros w) = depth w ∧ lowSign (twoZeros w) = lowSign w := by
  have hp := depth_pos w
  obtain ⟨hd,ha⟩ := zero_keeps (w := w) (by omega)
  have he := (hr.zero_signed hy).1
  obtain ⟨hd',ha'⟩ := zero_keeps (w := w++[0]) (by omega)
  exact ⟨hd'.trans hd,ha'.trans ha⟩

theorem stateR.two_transfer (hr : stateR w) (hy : 3*depth w ≤ 2*secondDepth w)
    (hj : 2 ≤ j) (hi : i ≤ (2*j+5)*depth w) (ht : AtWeight (errorRow w (j+2)) i a) :
    AtWeight (errorRow (twoZeros w) j) i a := by
  have hp := depth_pos w
  have hd := (zero_keeps (w := w) (by omega)).1
  have he := (hr.zero_signed hy).1
  have hx := triple_gap hj
  have hp₁ := Nat.mul_le_mul_right (depth w) (show 2*j+5 ≤ (3^j-1)+1 by omega)
  have hp₂ := Nat.mul_le_mul_right (depth w) (show 2*j+5 ≤ 3^(j+1)-1 by rw [pow_succ]; omega)
  rw [add_mul (3^j-1) 1,one_mul] at hp₁
  apply error_shift_low (w := w++[0]) (by omega) (by rw [hd]; omega)
  exact error_shift_low (by omega) (by omega) ht

theorem stateR.two_late (hr : stateR w) (hy : 3*depth w ≤ 2*secondDepth w)
    (hs : s < 7*depth w) : lateRows (twoZeros w) s := by
  intro j hj
  rw [(hr.two_keeps hy).1]
  have hi : s + 2*(j-1)*depth w < (2*j+5)*depth w := by
    rw [show 2*j+5 = 7+2*(j-1) by omega,add_mul]
    omega
  exact hr.two_transfer hy hj hi.le (hr.higher_low hy hj hi)

theorem stateR.two_sharp (hr : stateR w) (hy : 3*depth w ≤ 2*secondDepth w) :
    AtWeight (errorRow (twoZeros w) 2) (9*depth w) (lowSign w) := by
  have h := hr.even_mark hy 2
  rw [mul_comm] at h
  have := depth_pos w
  exact hr.two_transfer hy le_rfl le_rfl (error_from_ghost h (by norm_num; omega))


theorem stateR.two_late_iff (hr : stateR w) (hy : 3*depth w ≤ 2*secondDepth w) :
    lateRows (twoZeros w) s ↔ s < 7*depth w := by
  refine ⟨fun h => ?_,hr.two_late hy⟩
  by_contra! hs
  have hx := h 2 le_rfl
  rw [(hr.two_keeps hy).1] at hx
  have ht : AtWeight (errorRow (twoZeros w) 2) (9*depth w) 0 := by
    rcases hs.eq_or_lt with he|he
    · rwa [show 9*depth w = s + 2*(2-1)*depth w by omega]
    · exact hx.lower (by norm_num; omega)
  have hz := (hr.two_sharp hy).sub ht
  rw [sub_self,sub_zero] at hz
  have hv := (atWeight_rational (0 : ℤ[X])).mp (by simpa using hz :
    AtWeight (rational 0) (9*depth w) (lowSign w))
  exact (depth_first w).2.2 (by simpa [lowSign] using hv.2.symm)

/-- The two contributions at the crossing are compared before deciding
whether either survives. -/
theorem stateR.two_mark (hr : stateR w) (hy : 3*depth w ≤ 2*secondDepth w)
    (hi : i ≤ 5*depth w) (ht : AtWeight (errorRow w 3) i a) :
    AtWeight (errorRow (twoZeros w) 1) i
      (a - if i = 5*depth w then lowSign w else 0) := by
  have hp := depth_pos w
  have hd := (zero_keeps (w := w) (by omega)).1
  obtain ⟨he,hb⟩ := hr.zero_signed hy
  have hx := error_shift_low (w := w) (j := 2) (by omega) (by norm_num; omega) ht
  have hz := zeroChange_first (w := w++[0]) (by omega) 1
  rw [hb,he,hd,show 3*depth w+(3^1-1)*depth w = 5*depth w by omega] at hz
  have hc : AtWeight (zeroChange (w++[0]) 1) i (if i = 5*depth w then lowSign w else 0) := by
    split
    · next h => rwa [h]
    · exact hz.lower (by omega)
  exact (hx.sub hc).congr (error_zero _ _ _)

theorem stateR.two_above (hr : stateR w) (hu : 5*depth w < 3*secondDepth w) :
    secondDepth (twoZeros w) = 5*depth w ∧ secondSign (twoZeros w) = -lowSign w := by
  have ht := hr.two_mark (by omega) le_rfl (hr.third_late hu)
  rw [if_pos rfl,zero_sub] at ht
  exact error_first ht (neg_ne_zero.mpr (depth_first w).2.2)

theorem tied.zero_family (ht : tied w) (hw : unitEnd w) (g : ℕ) :
    depth (gap w (g+1)) = depth w ∧
    secondDepth (gap w (g+1)) = (2*(g+1)+1)*depth w ∧
    secondSign (gap w (g+1)) = (-1)^g * lowSign w := by
  have hr := hw.regular
  have hp := depth_pos w
  unfold tied at ht
  have hy : 3*depth w ≤ 2*secondDepth w := by omega
  cases g with
  | zero =>
    obtain ⟨he,hb⟩ := hr.zero_signed hy
    exact ⟨(zero_keeps (w := w) (by omega)).1,he,by simpa [gap] using hb⟩
  | succ g =>
    obtain ⟨he,hb⟩ := hr.two_above (by omega)
    have hd := (hr.two_keeps hy).1
    have hz : zeroTail (twoZeros w) := ⟨by omega,hr.two_late hy (by omega)⟩
    obtain ⟨hx,_,hn,hs,_⟩ := hz.iterate g
    rw [show g+1+1 = 2+g by omega,gap_add,show gap w 2 = twoZeros w from rfl,
      hx,hn,hs,he,hb,hd]
    exact ⟨rfl,by ring,by ring⟩

end WittCarryAtlas.Ternary
