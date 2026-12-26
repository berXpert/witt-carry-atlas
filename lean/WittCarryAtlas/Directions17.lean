import Std

/-!
Chapter 17. The four supported ternary directions on two coordinates.
A row stores a linear check restricted to the two coordinates.
No assumption is needed about its coefficients on other coordinates.
-/

namespace WittCarryAtlas.Directions17

abbrev Row := Fin 3 × Fin 3

inductive Dir
  | x | y | plus | minus
  deriving DecidableEq

open Dir

def eval (a : Row) : Dir → Fin 3
  | x => a.1
  | y => a.2
  | plus => a.1 + a.2
  | minus => a.1 - a.2

def weight : Dir → Nat
  | x | y => 1
  | plus | minus => 2

def hit (s : Dir) (a : Row) : Bool := decide (eval a s ≠ 0)

def bit (s : Dir) (a : Row) : Nat := if hit s a then 1 else 0

def hits (L : List Row) (s : Dir) : Nat := L.countP (hit s)

def distance (L : List Row) (s : Dir) := weight s + hits L s

def protects (r : Nat) (L : List Row) : Prop :=
  ∀ s, r < distance L s

theorem row_capacity : ∀ a : Row,
    bit x a + bit y a + bit plus a + bit minus a ≤ 3 := by
  have h : ∀ a b : Fin 3,
      bit x (a,b) + bit y (a,b) + bit plus (a,b) + bit minus (a,b) ≤ 3 := by decide
  exact fun a => h a.1 a.2

theorem capacity (L : List Row) :
    hits L x + hits L y + hits L plus + hits L minus ≤ 3 * L.length := by
  induction L with
  | nil => simp [hits]
  | cons a L ih =>
    have h := row_capacity a
    simp only [hits, bit, List.countP_cons, List.length_cons] at *
    omega

theorem lower_bound {r : Nat} {L : List Row} (h : protects r L) :
    4 * r / 3 ≤ L.length := by
  have hx := h x
  have hy := h y
  have hp := h plus
  have hm := h minus
  have cap := capacity L
  simp only [distance, weight] at *
  omega

theorem three_losses {L : List Row} (h : protects 3 L) :
    4 ≤ L.length := by
  exact lower_bound h

theorem three_checks_fail {L : List Row} (h : L.length ≤ 3) :
    ∃ s, distance L s ≤ 3 := by
  apply Classical.byContradiction
  intro he
  have hc := three_losses (L := L) (fun s => Nat.lt_of_not_le (fun hl => he ⟨s, hl⟩))
  omega

/-- A complete block has one check from each projective direction. -/
def block : List Row := [(1,0),(0,1),(1,1),(1,2)]

def design : Nat → List Row
  | 0 => []
  | 1 => [(1,1)]
  | 2 => [(1,1),(1,2)]
  | n+3 => block ++ design n

theorem block_hits (s : Dir) : hits block s = 3 := by cases s <;> decide

theorem design_length (r : Nat) : (design r).length = 4 * r / 3 := by
  match r with
  | 0 | 1 | 2 => decide
  | n+3 =>
    have e := design_length n
    have eb : block.length = 4 := by decide
    rw [design, List.length_append, eb, e]
    omega

theorem design_protects (r : Nat) : protects r (design r) := by
  match r with
  | 0 | 1 | 2 => intro s; cases s <;> decide
  | n+3 =>
    intro s
    have e := design_protects n s
    have eb := block_hits s
    simp only [distance, hits, List.countP_append, design] at *
    omega

theorem exact_minimum (r : Nat) :
    (∃ L, protects r L ∧ L.length = 4 * r / 3) ∧
    ∀ L, protects r L → 4 * r / 3 ≤ L.length :=
  ⟨⟨design r, design_protects r, design_length r⟩, fun _ h => lower_bound h⟩

end WittCarryAtlas.Directions17
