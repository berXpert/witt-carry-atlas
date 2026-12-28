import Inverse
import Data21

namespace Chapter14.Retained
open Chapter14.Marked

def mul (cols : Nat) (a b : Matrix) : Matrix :=
  a.map fun row => (List.range cols).map fun j =>
    dot row (b.map fun r => r[j]?.getD 0)

def unitMatrix (n : Nat) : Matrix :=
  (List.range n).map fun i => (List.range n).map fun j => if i = j then 1 else 0

def subMod (a b : Matrix) : Matrix :=
  List.zipWith (List.zipWith (fun x y => (x + 3 - y) % 3)) a b

def nw (m : Matrix) := (m.take 4).map (List.take 4)
def se (m : Matrix) := (m.drop 4).map (List.drop 4)
def upper := (retained.take 4).map (List.drop 4)
def lower := (retained.drop 4).map (List.take 4)

theorem dimensions : shape retained 24 24 ∧ shape witness 24 24 ∧
    shape forced 4 4 ∧ shape pivot 4 4 ∧ shape upper 4 20 ∧ shape lower 20 4 ∧
    shape (se retained) 20 20 := by decide

theorem forced_inverse : nw retained = forced ∧
    mul 4 forced pivot = unitMatrix 4 ∧ mul 4 pivot forced = unitMatrix 4 := by decide

-- For M = [U B; C D], clear C by subtracting (C U⁻¹) times the top rows.
def factor := mul 4 lower pivot
def residual := subMod (se retained) (mul 20 factor upper)

set_option maxHeartbeats 8000000 in
theorem elimination : shape factor 20 4 ∧ mul 4 factor forced = lower ∧
    residual = marked := by decide

theorem corner : se witness = inverse := by decide

theorem residual_inverse :
    mul 20 (se witness) residual = unitMatrix 20 ∧
    mul 20 residual (se witness) = unitMatrix 20 := by
  rw [corner, elimination.2.2]
  exact ⟨Marked.left, Marked.right⟩

set_option maxHeartbeats 10000000 in
theorem left24 : mul 24 witness retained = unitMatrix 24 := by decide

set_option maxHeartbeats 10000000 in
theorem right24 : mul 24 retained witness = unitMatrix 24 := by decide

theorem connected : ∃ w, shape w 24 24 ∧ mul 24 w retained = unitMatrix 24 ∧
    mul 24 retained w = unitMatrix 24 ∧ se w = inverse ∧
    mul 20 (se w) residual = unitMatrix 20 ∧ mul 20 residual (se w) = unitMatrix 20 :=
  ⟨witness, dimensions.2.1, left24, right24, corner, residual_inverse⟩

#print axioms dimensions
#print axioms forced_inverse
#print axioms elimination
#print axioms corner
#print axioms residual_inverse
#print axioms connected

end Chapter14.Retained
