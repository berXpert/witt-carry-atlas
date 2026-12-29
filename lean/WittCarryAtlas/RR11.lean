import Std

/-! Polarizing a pair of differences and classifying the grid lines
in a four-line comparison. Arithmetic membership is an external input. -/
namespace WittCarryAtlas.RR11

abbrev T := Fin 3
abbrev Plane := T → T → T

/-- The two coordinates take successive differences between 1 and 0. -/
def mixed (f : Plane) : T := (f 1 1 - f 1 0) - (f 0 1 - f 0 0)

/-- Sum on the line through (2,2) in direction (1,b). -/
def line (b : T) (f : Plane) : T := f 2 2 + f (2+1) (2+b) + f (2+2) (2+2*b)

/-- Both lines contain the common center. Their other four terms are
exactly the four signed values of the mixed difference. -/
theorem polarize (f : Plane) : mixed f = line 1 f - line 2 f := by
  have identity : ∀ a b c d e : T, (d-c)-(b-a) = (e+a+d)-(e+b+c) := by decide
  exact identity (f 0 0) (f 0 1) (f 1 0) (f 1 1) (f 2 2)

/-- Pairing with opposite signs on a parallelogram of base points. -/
def compare (r : Plane → T) (a b c d : Plane) : T := (r a - r b) - (r c - r d)

theorem split_tensor (a b c d : Plane) :
    compare mixed a b c d =
      compare (line 1) a b c d - compare (line 2) a b c d := by
  have swap : ∀ x y z w : T, (x-y)-(z-w) = (x-z)-(y-w) := by decide
  unfold compare
  rw [polarize a, polarize b, polarize c, polarize d]
  rw [swap (line 1 a) (line 2 a) (line 1 b) (line 2 b),
      swap (line 1 c) (line 2 c) (line 1 d) (line 2 d), swap]

/-- A nonzero sign and a grid marker at one point. -/
def allowed (x u : T) : Prop := x ≠ 0 ∧ (u = 0 ∨ u = 0-x)

instance (x u : T) : Decidable (allowed x u) := by
  unfold allowed
  infer_instance

/-- Both projections are constant on a complete affine line. -/
theorem fixed : ∀ x u dx du : T,
    (∀ t : T, allowed (x+t*dx) (u+t*du)) → dx = 0 ∧ du = 0 := by
  decide +kernel

def count (a b c d : T) : Nat :=
  (if a = 0 then 0 else 1) + (if b = 0 then 0 else 1) +
  (if c = 0 then 0 else 1) + (if d = 0 then 0 else 1)

/-- On the four lines a+b=c+d modulo the common direction.
Consequently both constant projections satisfy the same relation. -/
theorem grid_lines : ∀ x y z w a b c d : T,
    allowed x a → allowed y b → allowed z c → allowed w d →
    x+y = z+w → a+b = c+d →
    count a b c d = 0 ∨ count a b c d = 2 ∨ count a b c d = 4 := by
  decide +kernel

/-- With both grid lines on one side, their signs cancel; the two
residual signs then cancel too. -/
theorem same_side : ∀ x y z w : T,
    x+y = z+w → (0-x)+(0-y) = (0:T) → x+y = 0 ∧ z+w = 0 := by decide

/-- With one grid line on each side, the two grid signs agree;
the two residual signs agree too. -/
theorem cross_side : ∀ x y z w : T,
    x+y = z+w → (0-x) = (0-z) → x = z ∧ y = w := by decide

def sum3 (f : T → T) : T := f 0 + f 1 + f 2

/-- The two types of residual line sums for a constant coefficient
and a common slope in the final slot. -/
theorem residual_sums : ∀ u a d : T,
    sum3 (fun t => u*(a+t*d)) = 0 ∧
    sum3 (fun t => u*(a+t*d)^2) = (0-d^2)*u := by decide +kernel

def slot9 (x s v : T) : T := (x-s)*v^2

/-- The projected sign and origin relations transfer to offset 9. -/
theorem slot9_balance : ∀ x s v y r w e : T, e ≠ 0 →
    x+e*y = 0 → s+e*r = 0 → v+e*w = 0 → slot9 x s v + e*slot9 y r w = 0 := by
  decide +kernel

theorem quadratic_cancel : ∀ u v e d : T, u+e*v = 0 →
    (0-d^2)*u + e*((0-d^2)*v) = 0 := by decide

end WittCarryAtlas.RR11
