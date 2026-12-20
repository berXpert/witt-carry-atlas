import WittCarryAtlas.Ternary.RunLaw

/-! # Regression examples at the weight, including both kinds of cancellation -/

namespace WittCarryAtlas.Examples

open Witt Ternary

private def predicts (w : List (ZMod 3)) (n : ℕ) (a : ZMod 3) : Prop :=
  W w = n ∧ (A w).coeff n = a

private theorem check_run {w : List (ZMod 3)} {n : ℕ} {a : ZMod 3}
    (hw : W w = n) (hc : runSign (runs w) = a) : predicts w n a :=
  ⟨hw, hw ▸ (run_law w).2.trans hc⟩

private theorem pair (a b : ZMod 3) : mu [a,b] = a-b := by
  have he : evenSum [a,b] = b := by
    rw [show [a,b] = [a] ++ [b] by rfl, evenSum_append,
      show [a] = [] ++ [a] by rfl, evenSum_append]
    simp [evenSum]
  simp [mu, he]

example : predicts [] 1 (-1) := check_run rfl rfl
example : predicts [0,0,0] 1 (-1) := check_run rfl rfl
example : predicts [1,1] 4 0 := by
  apply check_run (by decide)
  change runSign [[1,1]] = 0
  simp only [runSign, List.foldl_cons, List.foldl_nil, pair]
  decide

example : predicts [1,2] 4 (-1) := by
  apply check_run (by decide)
  change runSign [[1,2]] = (-1)
  simp only [runSign, List.foldl_cons, List.foldl_nil, pair]
  decide

example : predicts [1,1,1] 6 (-1) := check_run (by decide) (by decide)
example : predicts [1,1,0,1] 8 0 := by
  apply check_run (by decide)
  change runSign [[1,1],[1]] = 0
  simp only [runSign, List.foldl_cons, List.foldl_nil, pair]
  decide

example : predicts [1,0,1,1] 8 0 := by
  apply check_run (by decide)
  change runSign [[1],[1,1]] = 0
  simp only [runSign, List.foldl_cons, List.foldl_nil, pair]
  decide

example : predicts [1,0,2,2] 8 0 := by
  apply check_run (by decide)
  change runSign [[1],[2,2]] = 0
  simp only [runSign, List.foldl_cons, List.foldl_nil, pair]
  decide

example : predicts [1,2,0,1,2] 16 (-1) := by
  apply check_run (by decide)
  change runSign [[1,2],[1,2]] = (-1)
  simp only [runSign, List.foldl_cons, List.foldl_nil, pair]
  decide

example : predicts [1,2,0,2,1] 16 1 := by
  apply check_run (by decide)
  change runSign [[1,2],[2,1]] = 1
  simp only [runSign, List.foldl_cons, List.foldl_nil, pair]
  decide

end WittCarryAtlas.Examples
