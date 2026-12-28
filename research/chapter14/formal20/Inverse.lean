import Data20

namespace Chapter14.Marked

abbrev Matrix := List (List Nat)

def shape (m : Matrix) (rows cols : Nat) : Bool :=
  m.length == rows && m.all fun row => row.length == cols && row.all (· < 3)

def dot (x y : List Nat) := (List.zipWith Nat.mul x y).sum % 3

def product (a b : Matrix) : Matrix :=
  a.map fun row => (List.range 20).map fun j =>
    dot row (b.map fun r => r[j]?.getD 0)

def identity : Matrix :=
  (List.range 20).map fun i => (List.range 20).map fun j => if i = j then 1 else 0

def last := (marked[19]?.getD []).take 19

theorem sizes : shape marked 20 20 ∧ shape inverse 20 20 ∧
    shape observed 20 8 ∧ shape leading 19 19 ∧ shape [radical,rejected,last] 3 19 := by
  decide

theorem shared : marked.map (List.take 8) = observed ∧
    (marked.take 19).map (List.take 19) = leading := by decide

theorem pairing : radical ≠ List.replicate 19 0 ∧
    leading.map (fun r => dot r radical) = List.replicate 19 0 ∧
    last.take 8 = List.replicate 8 0 ∧ rejected.take 8 = List.replicate 8 0 ∧
    dot rejected radical = 0 ∧ dot last radical = 2 := by decide

set_option maxHeartbeats 5000000 in
theorem left : product inverse marked = identity := by decide

set_option maxHeartbeats 5000000 in
theorem right : product marked inverse = identity := by decide

theorem two_sided : ∃ b, shape b 20 20 ∧ product b marked = identity ∧
    product marked b = identity := ⟨inverse,sizes.2.1,left,right⟩

#print axioms sizes
#print axioms shared
#print axioms pairing
#print axioms left
#print axioms right
#print axioms two_sided

end Chapter14.Marked
