import Dimension
import Matrix

namespace Chapter14.Positive
open Projection Lift Matrix

def schur (v : Vec Res) : Vec Res := diff (W12334 v) (D12334 (T (C12334 v)))

/-- Combination of the columns (1,1,0,0) and (0,0,1,-1). -/
def spanPair (p : Pair) : Vec Res := unpack (p.1, p.1, p.2, 0 - p.2)

theorem formula (v : Vec Res) :
    schur v = spanPair (v 2 - v 3, 0 - v 0 - v 1) := by
  funext i
  match i with
  | 0 => exact control v
  | 1 | 2 | 3 =>
    simp only [schur, diff, W12334, D12334, T, C12334, spanPair, unpack]
    grind -lia -linarith only

/-- Residual order A₁,A₂,B₁,B₂. Delete A₂ and B₂. -/
def insert (p : Pair) := unpack (p.1, 0, p.2, 0)
def keep (v : Vec Res) : Pair := (v 0, v 2)

theorem reduced_pair (p : Pair) :
    keep (schur (insert p)) = (p.2, 0 - p.1) := by
  rw [formula]
  apply Prod.ext <;> simp only [keep, insert, spanPair, unpack] <;> grind -lia -linarith only

/-- Rank two via independent spanning columns, with explicit preimages. -/
theorem rank_two :
    Injective spanPair ∧ (∀ y, (∃ v, schur v = y) ↔ ∃ p, spanPair p = y) := by
  constructor
  · intro p q eq
    exact Prod.ext (congrFun eq 0) (congrFun eq 2)
  · intro y
    constructor
    · rintro ⟨v, rfl⟩
      exact ⟨_, (formula v).symm⟩
    · rintro ⟨p, rfl⟩
      refine ⟨insert (0 - p.2, p.1), ?_⟩
      rw [formula]
      apply congrArg spanPair
      apply Prod.ext <;> simp only [insert, unpack] <;> grind -lia -linarith only

abbrev Eight := Vec J × Pair

/-- Actual retained rows and columns of the scaled matrix. -/
def minor (x : Eight) : Eight :=
  (fun i => U x.1 i + C12334 (insert x.2) i,
   keep (fun j => D12334 x.1 j + W12334 (insert x.2) j))

/-- Solve the two residual equations after eliminating the forced block. -/
def recover (y : Eight) : Pair :=
  (D12334 (T y.1) 2 - y.2.2, y.2.1 - D12334 (T y.1) 0)

def solve (y : Eight) : Eight :=
  (T (diff y.1 (C12334 (insert (recover y)))), recover y)

set_option maxHeartbeats 1500000 in
theorem left (x : Eight) : solve (minor x) = x := by
  have pair : recover (minor x) = x.2 := by
    apply Prod.ext <;>
      simp only [recover, minor, keep, D12334, T, U, W12334, C12334, insert, unpack] <;>
      grind -lia -linarith only
  unfold solve
  rw [pair]
  apply Prod.ext
  · change T (diff (minor x).1 (C12334 (insert x.2))) = x.1
    have h : diff (minor x).1 (C12334 (insert x.2)) = U x.1 := by
      funext i
      simp only [diff, minor]
      grind -lia -linarith only
    rw [h, left_inverse]
  · rfl

set_option maxHeartbeats 1500000 in
theorem right (y : Eight) : minor (solve y) = y := by
  apply Prod.ext
  · funext i
    simp only [minor, solve, right_inverse, diff]
    grind -lia -linarith only
  · apply Prod.ext <;>
      simp only [minor, solve, keep, D12334, T, W12334, C12334, insert, unpack, diff, recover] <;>
      grind -lia -linarith only

/-- Use C14.85 only after supplying the rank comparison and arithmetic inputs. -/
theorem apply_dimension {r s u : Nat} (sections : 2 ≤ r) (kummer : r ≤ s)
    (comparison : s + u = 10) (rank_bound : Injective minor → 8 ≤ u) :
    r = 2 ∧ s = 2 ∧ u = 8 := by
  have inj : Injective minor := by
    intro x y eq
    exact (left x).symm.trans ((congrArg solve eq).trans (left y))
  exact dimension (g := 10) (b := 8)
    ⟨sections, kummer, comparison, rank_bound inj⟩ (by decide)

#print axioms rank_two
#print axioms reduced_pair
#print axioms left
#print axioms right
#print axioms apply_dimension

end Chapter14.Positive
