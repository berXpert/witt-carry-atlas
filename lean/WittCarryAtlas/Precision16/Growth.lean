import WittCarryAtlas.Precision16.Iteration

namespace WittCarryAtlas.Transport

theorem lim_next (j : ℕ) : lim (j+1) ≤ 3*lim j := by
  match j with
  | 0 => decide
  | 1 => decide
  | 2 => decide
  | j+3 =>
    have h := lim_next j
    rw [show j+3+1 = j+1+3 by omega, lim, lim]
    omega

theorem cap_next (b : ZMod 3) (j : ℕ) : cap b (j+1) ≤ 3*cap b j := by
  unfold cap
  split
  · rw [pow_succ 3 (j+1)]; omega
  · exact lim_next j

theorem win_next (w : List (ZMod 3)) (j : ℕ) : win w (j+1) ≤ 3*win w j := by
  unfold win
  generalize w.reverse = u
  induction u generalizing j with
  | nil =>
    simp only [winRev]
    rw [pow_succ 3 (j+1)]
    have h := lim_next j
    omega
  | cons b u ih =>
    simp only [winRev]
    have h := Nat.mul_le_mul_right (Witt.A u.reverse).natTrailingDegree (cap_next b j)
    rw [mul_assoc] at h
    have := ih (j+1)
    omega

end WittCarryAtlas.Transport
