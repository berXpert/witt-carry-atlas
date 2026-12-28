import Std

namespace Chapter14.Tail

-- D x = -C y and Cᵀ x = E y. Here N represents -C and F represents Cᵀ.
theorem corrected_step {X Y : Type} [Zero X] [Zero Y]
    (D I : X → X) (N : Y → X) (F : X → Y) (E : Y → Y)
    (h : ∀ x, I (D x) = x) (g : ∀ x, D (I x) = x)
    (d : D 0 = 0) (n : N 0 = 0) :
    (∀ x y, D x = N y → F x = E y → x = 0 ∧ y = 0) ↔
    (∀ y, F (I (N y)) = E y → y = 0) := by
  constructor
  · intro H y hy
    exact (H _ y (g _) hy).2
  · intro H x y hxy hf
    have hx : I (N y) = x := by rw [← hxy, h]
    have hy := H y (by rw [hx, hf])
    exact ⟨by rw [← hx, hy, n, ← d, h, d], hy⟩

abbrev K := Fin 3

def det3 (a b c d e f g h i : K) := a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)

-- Rows [0,a,x,y], [-a,0,z,w], [-x,-z,0,b], [-y,-w,-b,0].
def det4 (a b x y z w : K) :=
  -a * det3 (-a) z w (-x) 0 b (-y) (-b) 0 +
   x * det3 (-a) 0 w (-x) (-z) b (-y) (-w) 0 -
   y * det3 (-a) 0 z (-x) (-z) 0 (-y) (-w) (-b)

set_option maxHeartbeats 10000000 in
theorem pair_test : ∀ a b x y z w : K,
    det4 a b x y z w ≠ 0 ↔ a*b ≠ x*w-y*z := by decide

def rectangle (a b x y z w : K) : List (List K) :=
  [[0,x,a],[-x,0,-z],[-a,z,0],[-y,-b,-w]]

theorem controls :
    rectangle 1 2 2 0 1 1 = [[0,2,1],[1,0,2],[2,1,0],[0,1,2]] ∧
    rectangle 1 1 0 0 2 1 = [[0,0,1],[0,0,1],[2,2,0],[0,2,2]] ∧
    (1 : K) ≠ 0 ∧ (2 : K) ≠ 0 ∧
    det4 1 2 2 0 1 1 = 0 ∧ det4 1 1 0 0 2 1 ≠ 0 := by decide

def trials : List Bool := (List.finRange 3).flatMap fun x =>
  (List.finRange 3).flatMap fun y => (List.finRange 3).flatMap fun z =>
    (List.finRange 3).map fun w => x*w-y*z == 1

theorem failures : trials.length = 81 ∧ trials.count true = 24 := by decide

def Z (m d : Nat) := (3^d - 1) / 2 + 3 * (m % 2)
def loss (d : Nat) := if d = 0 then 0 else 4

theorem scalar (m d : Nat) (h : m % 2 = d % 2) :
    min 4 (Z m d) = loss d := by
  unfold Z loss
  rw [h]
  match d with
  | 0 => decide
  | 1 => decide
  | k + 2 =>
    have hp : 0 < 3^k := Nat.pow_pos (by decide)
    rw [Nat.pow_add]
    simp only [show (3:Nat)^2 = 9 by decide]
    split <;> omega

theorem sample (l : List (Nat × Nat))
    (h : ∀ p ∈ l, p.1 % 2 = p.2 % 2) :
    4 * (l.filter (fun p => p.2 != 0)).length ≤
      (l.map fun p => Z p.1 p.2).sum := by
  induction l with
  | nil => exact Nat.le_refl 0
  | cons p l ih =>
    have ht := ih fun q hq => h q (by simp [hq])
    have hp : loss p.2 ≤ Z p.1 p.2 := by
      rw [← scalar _ _ (h p (by simp))]
      exact Nat.min_le_right _ _
    by_cases he : p.2 = 0 <;> simp [he, loss] at hp ⊢ <;> omega

#print axioms corrected_step
#print axioms pair_test
#print axioms controls
#print axioms failures
#print axioms scalar
#print axioms sample
end Chapter14.Tail
