import WittCarryAtlas.Ternary.BoundaryDigits

/-! # Signed endpoint regressions. A zero endpoint certifies only a strict rise. -/

open Polynomial

namespace WittCarryAtlas.Examples
open Witt Ternary

private theorem pair_mu (a b : ZMod 3) : mu [a,b] = a-b := by
  have he : evenSum [a,b] = b := by
    rw [show [a,b] = [a] ++ [b] by rfl, evenSum_append,
      show [a] = [] ++ [a] by rfl, evenSum_append]
    simp [evenSum]
  simp [mu, he]

private theorem check_boundary {w : List (ZMod 3)} {l : List (List (ZMod 3))}
    {n : ℕ} {a : ZMod 3} (hl : blocks w = l) (hn : 9*W w = 8*n)
    (hc : blockSign l = 0 ∧ boundarySign l = a) :
    (A w).coeff n = a ∧ (if a = 0 then (n : ℕ∞) < d w else d w = n) := by
  have h := signed_boundary w (hl.symm ▸ hc.1)
  rw [hn, hl, hc.2] at h
  have he := h.1 n le_rfl
  rw [if_pos rfl] at he
  refine ⟨he, ?_⟩
  split
  · rename_i ha
    apply lt_order_iff.mpr
    intro i hi
    rw [h.1 i (by omega), ha]; simp
  · apply hasOrder_iff.mpr
    exact ⟨fun i hi => by rw [h.1 i (by omega), if_neg (by omega)], he.trans_ne (by assumption)⟩

example : (A [1,1,0,1,1]).coeff 18 = (-1 : ZMod 3) ∧ d ([1,1,0,1,1] : List (ZMod 3)) = 18 := by
  have h := check_boundary (w := [1,1,0,1,1]) (l := [[1,1],[1,1]]) (n := 18) (a := -1)
    rfl (by decide) (by
      simp only [boundarySign, crossSign, List.tail_cons, List.tail_nil, blockSign, pair_mu]
      decide)
  simpa using h

example : (A [1,1,0,1,2]).coeff 18 = (-1 : ZMod 3) ∧ d ([1,1,0,1,2] : List (ZMod 3)) = 18 := by
  have h := check_boundary (w := [1,1,0,1,2]) (l := [[1,2],[1,1]]) (n := 18) (a := -1)
    rfl (by decide) (by
      simp only [boundarySign, crossSign, List.tail_cons, List.tail_nil, blockSign, pair_mu]
      decide)
  simpa using h

example : (A [1,2,0,1,1,0,1,2]).coeff 72 = (1 : ZMod 3) ∧
    d ([1,2,0,1,1,0,1,2] : List (ZMod 3)) = 72 := by
  have h := check_boundary (w := [1,2,0,1,1,0,1,2]) (l := [[1,2],[1,1],[1,2]]) (n := 72)
    (a := 1) rfl (by decide) (by
      simp only [boundarySign, crossSign, List.tail_cons, List.tail_nil, blockSign, pair_mu]
      decide)
  simpa using h

example : (A [1,2,0,1,1,0,2,1]).coeff 72 = (0 : ZMod 3) ∧
    72 < d ([1,2,0,1,1,0,2,1] : List (ZMod 3)) := by
  have h := check_boundary (w := [1,2,0,1,1,0,2,1]) (l := [[2,1],[1,1],[1,2]]) (n := 72)
    (a := 0) rfl (by decide) (by
      simp only [boundarySign, crossSign, List.tail_cons, List.tail_nil, blockSign, pair_mu]
      decide)
  simpa using h

end WittCarryAtlas.Examples
