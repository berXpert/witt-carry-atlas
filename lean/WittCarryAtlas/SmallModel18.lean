import Std

/-! Five-unit sparse recurrence at the Paper III entrance, in word coordinates.
The input here is the recurrence, not the Witt addition law. -/

namespace WittCarryAtlas.SmallModel18

abbrev T := Fin 3

def unit (a : Bool) : T := if a then 2 else 1

structure Slots where
  x : T
  s : T
  u : T
  v : T
  w : T

/-- First unit followed by two unit pairs. Return A at 18,24,26 and B at
36,42 interleaved as x,s,u,v,w. The last B slot (degree 44) is zero. -/
def slots (a b c d e : Bool) : Slots :=
  let x := 0 - unit a
  let z := unit a - unit b
  let y := unit b - unit c * z^2
  let s := z - unit d
  let v := unit d * x * y
  ⟨x, s, y + unit d - unit e * s^2, v, unit d * x * y + unit e * s * v⟩

def realizes (u v : T) (r : Slots) : Prop :=
  r.x = 2 ∧ r.s = 1 ∧ r.u = u ∧ r.v = v

instance (u v : T) (r : Slots) : Decidable (realizes u v r) := by
  unfold realizes
  infer_instance

/-- The first two sparse graph coefficients at the selected signs. -/
def h126 (r : Slots) : T := r.x^7 + (r.v + r.x * r.u)^3

def h132 (r : Slots) : T :=
  r.x^6 * r.u + r.x^5 * (r.v + r.x * r.u) + (r.x * r.w)^3

def decode (membership graph : T) : Option Nat :=
  if membership = 0 then none else if graph = 0 then some 132 else some 126

def label (u v : T) : Option Nat := decode (u + v - 1) (v - u - 1)

set_option maxHeartbeats 2000000 in
theorem membership : ∀ u v : T,
    (∃ a b c d e : Bool, realizes u v (slots a b c d e)) ↔ u + v - 1 ≠ 0 := by
  decide +kernel

theorem graph_test : ∀ a b c d e : Bool,
    let r := slots a b c d e
    r.x = 2 → r.s = 1 →
    h126 r = r.v - r.u - 1 ∧
    (h126 r = 0 → h132 r ≠ 0) ∧
    label r.u r.v = some (if h126 r = 0 then 132 else 126) := by
  decide +kernel

theorem line : label 1 0 = none ∧ label 1 1 = some 126 ∧ label 1 2 = some 132 := by
  decide

/-- Every sufficient reading of the line must separate all three inputs. -/
theorem line_minimal {α : Type} (f : T → α) (D : α → Option Nat)
    (ok : ∀ v, D (f v) = label 1 v) : Function.Injective f := by
  have sep : ∀ v w : T, label 1 v = label 1 w → v = w := by decide
  intro v w eq
  apply sep
  rw [← ok, ← ok, eq]

theorem plane_minimal (a b c : T) (D : T → Option Nat) :
    ¬ ∀ u v : T, D (a*u + b*v + c) = label u v := by
  have clash : ∀ i j : T, ∃ u v r s : T,
      i*u + j*v = i*r + j*s ∧ label u v ≠ label r s := by decide +kernel
  obtain ⟨u,v,r,s,eq,ne⟩ := clash a b
  intro ok
  apply ne
  rw [← ok, ← ok, eq]

end WittCarryAtlas.SmallModel18
