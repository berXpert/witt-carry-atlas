import WittCarryAtlas.Ternary.Runs

/-! # Coefficient arithmetic for a pending run and j further positions -/

namespace WittCarryAtlas.Ternary

/-- The closed runs have signed coefficient c. A nonempty pending run R
uses the parity of its length plus j, counting only digits already present. -/
def runPhase (R : List (ZMod 3)) (c : ZMod 3) (j : ℕ) : ZMod 3 :=
  if R = [] then (if j = 0 then c else 0)
  else (if (R.length+j)%2 = 1 then -R.headD 0 else R.headD 0 - evenSum R) * c^2

theorem runPhase_zero (w : List (ZMod 3)) :
    runPhase (activeRun w) (runSign (closedRuns w)) 0 = runSign (runs w) := by
  rw [runPhase, runs]
  split
  · simp
  · rw [runSign_append, mu, add_zero]

theorem pow_H (x : ZMod 3) (j : ℕ) : x ^ H (j+1) = x ^ 2 := by
  induction j using Nat.twoStepInduction with
  | zero => rfl
  | one => exact (show ∀ x : ZMod 3, x ^ H 2 = x ^ 2 by decide) x
  | more j ih _ =>
    rw [H, pow_mul, (show ∀ x : ZMod 3, x^3 = x by decide) x, ih]

/-- The full run always contributes. On a proper split only odd/odd ties
survive, in which case the previous odd multiplier squares to one. -/
theorem runPhase_append (R : List (ZMod 3)) (hR : 0 ∉ R) (c b : ZMod 3) (j : ℕ) :
    runPhase (R ++ [b]) c j =
      runPhase R c (j+1) -
      (if H (R.length+(j+1)) = H R.length * H (j+1)
       then (if j%2 = 0 then b else -b) * (runPhase R c 0)^2 else 0) := by
  simp only [(H_split _ _).2]
  have ht : (j+1)%2 = 1 ↔ j%2 = 0 := by omega
  cases R with
  | nil =>
    simp [runPhase, show evenSum [b] = 0 by
      rw [show [b] = [] ++ [b] by rfl, evenSum_append]; simp [evenSum],
      List.headD, add_comm 1, ht]
    split <;> ring
  | cons a l =>
    have ha : a ≠ 0 := by intro h; subst a; simp at hR
    have hs := (show ∀ x : ZMod 3, x ≠ 0 → x^2 = 1 by decide) a ha
    have hc := (show ∀ x : ZMod 3, (x^2)^2 = x^2 by decide) c
    rw [runPhase, runPhase, runPhase, evenSum_append]
    simp only [List.length_append, List.length_cons,
      List.cons_append, List.headD,
      List.cons_ne_nil, if_false, Nat.add_one_ne_zero, false_or, add_zero, ht]
    by_cases hl : (l.length+1)%2 = 1
    · by_cases hj : j%2 = 0
      · simp [hl, hj, show (l.length+1+1+j)%2 ≠ 1 by omega,
          show (l.length+1+(j+1))%2 ≠ 1 by omega, mul_pow, hs, hc]
        ring
      · simp [hl, hj, show (l.length+1+1+j)%2 = 1 by omega,
          show (l.length+1+(j+1))%2 = 1 by omega]
    · simp [hl, show l.length+1+1+j = l.length+1+(j+1) by omega]

end WittCarryAtlas.Ternary
