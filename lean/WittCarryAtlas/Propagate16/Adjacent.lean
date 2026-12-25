import WittCarryAtlas.Propagate16.Right

/-! Two neighboring rank equalities imply all the interior equalities. -/
namespace WittCarryAtlas.Propagate16
open Probes16
variable {p n a : ℕ} [Fact p.Prime]

theorem adjacent (ha : a < n)
    (hl : cutRank p a (n-a) = p^a)
    (hr : cutRank p (a+1) (n-(a+1)) = bound p (a+1) (n-(a+1)))
    (j : ℕ) (hj : j < n) :
    cutRank p j (n-j) = min (p^j) (bound p j (n-j)) := by
  apply le_antisymm (upper p j (n-j))
  by_cases h : j ≤ a
  · apply (min_le_left _ _).trans
    suffices cutRank p j (n-j) = p^j from this.ge
    obtain ⟨k,hk⟩ : ∃ k, j+k = a := ⟨a-j,by omega⟩
    induction k generalizing j with
    | zero => simpa [show j = a by omega] using hl
    | succ k ih =>
      rw [show n-j = n-(j+1)+1 by omega]
      exact left (ih (j+1) (by omega) (by omega) (by omega))
  · apply (min_le_right _ _).trans
    suffices cutRank p j (n-j) = bound p j (n-j) from this.ge
    obtain ⟨k,hk⟩ : ∃ k, a+1+k = j := ⟨j-(a+1),by omega⟩
    subst j
    induction k with
    | zero => exact hr
    | succ k ih =>
      apply right (by omega)
      rw [show n-(a+1+k.succ)+1 = n-(a+1+k) by omega]
      exact ih (by omega) (by omega)

end WittCarryAtlas.Propagate16
