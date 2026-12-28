import Entries

namespace Chapter14.Matrix
open Projection Lift

abbrev J := Fin 6
abbrev V := Vec (Index J)

theorem right_inverse (x : Vec J) : U (T x) = x := by
  funext i
  match i with
  | 0 | 1 | 2 | 3 | 4 | 5 => simp only [U, T]; grind -lia -linarith only

theorem left_inverse (x : Vec J) : T (U x) = x := by
  funext i
  match i with
  | 0 | 1 | 2 | 3 | 4 | 5 => simp only [U, T]; grind -lia -linarith only

def primary : Blocks J where
  U := U
  inv := T
  C := C17306
  D := D17306
  W := W17306
  solve := right_inverse
  negU := by
    intro x
    funext i
    match i with
    | 0 | 1 | 2 | 3 | 4 | 5 => simp only [U, neg]; grind -lia -linarith only
  negD := by
    intro x
    funext i
    match i with
    | 0 | 1 | 2 | 3 => simp only [D17306, neg]; grind -lia -linarith only

theorem zero : ZeroSchur primary := by
  intro v
  funext i
  match i with
  | 0 | 1 | 2 | 3 => simp only [primary, W17306, D17306, T, C17306]; grind -lia -linarith only

theorem control (x : Vec Res) :
    W12334 x 0 - D12334 (T (C12334 x)) 0 = x 2 - x 3 := by
  simp only [W12334, D12334, T, C12334]
  grind -lia -linarith only

theorem nonzero : ¬ ∀ v, W12334 v = D12334 (T (C12334 v)) := by
  intro h
  have bad := control (unpack (0,0,1,0))
  rw [h] at bad
  revert bad
  decide

def row (u : Vec J) (v : Vec Res) (y : V) : F :=
  y (.inl 0) * (U u 0 + C17306 v 0) + y (.inl 1) * (U u 1 + C17306 v 1) +
  y (.inl 2) * (U u 2 + C17306 v 2) + y (.inl 3) * (U u 3 + C17306 v 3) +
  y (.inl 4) * (U u 4 + C17306 v 4) + y (.inl 5) * (U u 5 + C17306 v 5) +
  y (.inr 0) * (D17306 u 0 + W17306 v 0) + y (.inr 1) * (D17306 u 1 + W17306 v 1) +
  y (.inr 2) * (D17306 u 2 + W17306 v 2) + y (.inr 3) * (D17306 u 3 + W17306 v 3)

def form (y x : V) := row (fun i => x (.inl i)) (fun j => x (.inr j)) y

theorem model : Models primary form := by
  intro u v top bot y
  change ∀ i, U u i + C17306 v i = 0 at top
  change ∀ i, D17306 u i + W17306 v i = 0 at bot
  change row u v y = 0
  simp only [row, top, bot]
  grind -lia -linarith only

set_option maxHeartbeats 3000000 in
theorem laws : Laws form where
  left := by
    intro x y z
    simp only [form, row, diff]
    grind -lia -linarith only
  right := by
    intro x y z
    simp only [form, row, diff, U, C17306, D17306, W17306]
    grind -lia -linarith only
  swap := by
    intro x y
    simp only [form, row, U, C17306, D17306, W17306]
    grind -lia -linarith only

theorem alternating (x : V) : form x x = 0 := by
  simp only [form, row, U, C17306, D17306, W17306]
  grind -lia -linarith only

theorem all_deletions (i j : Index J) : ¬ Retained form i j :=
  failure primary laws model zero i j

#print axioms left_inverse
#print axioms alternating
#print axioms zero
#print axioms all_deletions
#print axioms nonzero

end Chapter14.Matrix
