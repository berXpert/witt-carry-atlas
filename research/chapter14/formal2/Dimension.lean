import Std

namespace Chapter14

/-- Supplied numerical consequences of specialization, descent and a minor.
    r = rational rank, s = Selmer dimension, g = eligible prime count,
    u = obstruction rank, b = certified minor rank. -/
def Inputs (r s g u b : Nat) : Prop :=
  2 ≤ r ∧ r ≤ s ∧ s + u = g ∧ b ≤ u

variable {r s g u b : Nat}

/-- Any gap above two splits between Selmer dimension and uncertified rank. -/
theorem gap (h : Inputs r s g u b) :
    g = b + 2 + (s - 2) + (u - b) := by
  unfold Inputs at h
  omega

theorem dimension (h : Inputs r s g u b) (bound : g ≤ b + 2) :
    r = 2 ∧ s = 2 ∧ u = b := by
  unfold Inputs at h
  omega

/-- Equality is the only possible successful boundary. -/
theorem boundary (h : Inputs r s g u b) :
    g = b + 2 ↔ r = 2 ∧ s = 2 ∧ u = b := by
  constructor
  · exact fun he => dimension h (by omega)
  · unfold Inputs at h
    omega

/-- For every b, allowing one more prime admits a numerical rank-three model. -/
theorem one_more (b : Nat) :
    ∃ r s u : Nat, Inputs r s (b + 3) u b ∧ r ≠ 2 := by
  exact ⟨3, 3, b, ⟨by decide, Nat.le_refl _, Nat.add_comm _ _, Nat.le_refl _⟩, by decide⟩

-- C14.72 supplies the four-, six- and eight-prime dimensions externally.
example : Inputs 2 2 4 2 2 := by unfold Inputs; decide
example : Inputs 2 2 6 4 4 := by unfold Inputs; decide
example : Inputs 2 2 8 6 6 := by unfold Inputs; decide
example : Inputs 3 3 7 4 4 := by unfold Inputs; decide

#print axioms gap
#print axioms dimension
#print axioms boundary
#print axioms one_more

end Chapter14
