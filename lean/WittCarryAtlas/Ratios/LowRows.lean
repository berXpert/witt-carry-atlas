import WittCarryAtlas.Ratios.Opening

/-! # Two zeros and strict upper-row windows below 3/2 -/
noncomputable section
open Polynomial
namespace WittCarryAtlas.Ratios
open Witt Ternary
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {b a : 𝔽} {m n k r N : ℕ}
variable {x y z u v j h t : 𝒫}
set_option maxHeartbeats 1200000

variable {i s : ℕ}

private theorem exp_gap (hk : 2 ≤ k) : 6*k ≤ 3^k+3 := by
  induction k,hk using Nat.le_induction with
  | base => decide
  | succ k hk ih => rw [pow_succ]; omega

theorem low_rows (hw : unitEnd w)
    (hu : 2*secondDepth w < 3*depth w) (hs : 2 ≤ s)
    (hi : i < (2*s+1)*secondDepth w) (hm : i < (2*s+5)*depth w) :
    AtWeight (errorRow w (s+2)) i 0 := by
  apply error_from_ghost
  · let k := s/2+1
    have hk : 2 ≤ k := by unfold k; omega
    have hh := exp_gap hk
    rcases (show s+2 = 2*k ∨ s+2 = 2*k+1 by unfold k; omega) with he|he
    · have hv := hw.regular.invariants.1
      rw [if_neg (by omega)] at hv
      rw [he]
      apply hv k (by omega)
      have hx := Nat.mul_le_mul_right (secondDepth w) (show 3*(2*s+1) ≤ 2*3^k by omega)
      rw [mul_assoc,mul_assoc,mul_comm (3^k)] at hx
      rw [mul_assoc]
      omega
    · have hv := hw.regular.invariants.2.1
      rw [if_pos (by omega)] at hv
      obtain ⟨_,_,hg⟩ := hv
      rw [he]
      apply (hg k (by omega)).lower
      rw [mul_comm (secondDepth w)]
      exact hi.trans_le (Nat.mul_le_mul_right _ (by omega))
  · exact hm.trans_le (Nat.mul_le_mul_right _ (by have := triple_gap (j := s+2) (by omega); omega))

theorem low_tail (hw : unitEnd w) (hl : depth w < secondDepth w)
    (hu : 2*secondDepth w < 3*depth w) :
    depth (twoZeros w) = depth w ∧ lowSign (twoZeros w) = lowSign w ∧
    secondDepth (twoZeros w) = 3*secondDepth w ∧ secondSign (twoZeros w) = secondSign w ∧
    zeroTail (twoZeros w) := by
  obtain ⟨hd,ha⟩ := zero_keeps hl
  have he := (zero_bounds hw hl).2
  unfold Z at he
  obtain ⟨hd',ha'⟩ := zero_keeps (w := w++[0]) (by omega)
  have hd'' : depth (twoZeros w) = depth w := hd'.trans hd
  have ht : AtWeight (errorRow (twoZeros w) 1) (3*secondDepth w) (secondSign w) := by
    apply error_shift_low (w := w++[0]) (by omega) (by norm_num; omega)
    exact error_shift_low hl (by norm_num; omega) (hw.regular.third_mark (by omega))
  obtain ⟨hx,hb⟩ := error_first ht (second_first w).2.2
  refine ⟨hd'',ha'.trans ha,hx,hb,by omega,?_⟩
  intro s hs
  rw [hx,hd'']
  have hn : 3*secondDepth w+2*(s-1)*depth w < (2*s+1)*secondDepth w := by
    rw [show 2*s+1 = 3+2*(s-1) by omega,add_mul]
    exact Nat.add_lt_add_left (Nat.mul_lt_mul_of_pos_left hl (by omega)) _
  have hm : 3*secondDepth w+2*(s-1)*depth w < (2*s+5)*depth w := by
    rw [show 2*s+5 = 7+2*(s-1) by omega,add_mul]
    omega
  have h₁ := Nat.mul_le_mul_right (depth w) (show 2*s+5 ≤ (3^s-1)+1 by
    have := triple_gap hs; omega)
  have h₂ := Nat.mul_le_mul_right (depth w) (show 2*s+5 ≤ 3^(s+1)-1 by
    rw [pow_succ]; have := triple_gap hs; omega)
  rw [add_mul (3^s-1) 1,one_mul] at h₁
  apply error_shift_low (w := w++[0]) (by omega) (by rw [hd]; omega)
  exact error_shift_low hl (by omega) (low_rows hw hu hs hn hm)

end WittCarryAtlas.Ratios
