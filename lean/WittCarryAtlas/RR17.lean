import Std

/-! Cubic moments on a ternary affine line. An absent site has weight zero. -/
namespace WittCarryAtlas.RR17

abbrev T := Fin 3
abbrev Weights := T → T

def sum (w : Weights) (f : T → T) : T :=
  w 0 * f 0 + w 1 * f 1 + w 2 * f 2

def mass (w : Weights) : T := w 0 + w 1 + w 2
def first (w : Weights) : T := sum w (fun u => u)
def second (w : Weights) : T := sum w (fun u => u^2)

def reading (a b c r s t u : T) : T :=
  (a+r*u)*(b+s*u)*(c+t*u)

/-- The cubic coefficient contributes to the first moment since u³ = u. -/
def linear (a b c r s t : T) : T := r*b*c + a*s*c + a*b*t + r*s*t
def quadratic (a b c r s t : T) : T := r*s*c + r*b*t + a*s*t

set_option maxHeartbeats 3000000 in
private theorem endpoints : ∀ a b c r s t : T,
    reading a b c r s t 0 = a*b*c ∧
    reading a b c r s t 1 = a*b*c + linear a b c r s t + quadratic a b c r s t ∧
    reading a b c r s t 2 = a*b*c + 2*linear a b c r s t + quadratic a b c r s t := by
  decide +kernel

/-- Each affine reading has the form intercept + slope * u. -/
theorem cubic (w : Weights) (zero : mass w = 0) (a b c r s t : T) :
    sum w (reading a b c r s t) =
    first w * linear a b c r s t + second w * quadratic a b c r s t := by
  have reduce : ∀ x y z k l q : T, x+y+z = 0 →
      x*k + y*(k+l+q) + z*(k+2*l+q) =
      (x*0+y*1+z*2)*l + (x*0^2+y*1^2+z*2^2)*q := by decide +kernel
  obtain ⟨e0,e1,e2⟩ := endpoints a b c r s t
  unfold sum
  rw [e0,e1,e2]
  exact reduce (w 0) (w 1) (w 2) (a*b*c) _ _ zero

/-- If the point at u=r is absent, the second moment is determined. -/
theorem omitted (w : Weights) (zero : mass w = 0) (r : T) (miss : w r = 0) :
    second w = (-r)*first w := by
  have scalar : ∀ x y z : T, x+y+z = 0 →
      ∀ t : T, (if t=0 then x else if t=1 then y else z) = 0 →
      x*0^2+y*1^2+z*2^2 = (-t)*(x*0+y*1+z*2) := by decide +kernel
  apply scalar (w 0) (w 1) (w 2) zero r
  have cases3 : ∀ t : T, t=0 ∨ t=1 ∨ t=2 := by decide
  rcases cases3 r with h|h|h <;> subst r <;> simpa using miss

/-- Conversely the first two moments determine every zero-mass weight. -/
theorem recover (w : Weights) (zero : mass w = 0) (u : T) :
    w u = -(second w + u * first w) := by
  have scalar : ∀ x y z : T, x+y+z = 0 →
      ∀ t : T, (if t=0 then x else if t=1 then y else z) =
      -((x*0^2+y*1^2+z*2^2) + t*(x*0+y*1+z*2)) := by decide +kernel
  have h := scalar (w 0) (w 1) (w 2) zero u
  have cases3 : ∀ t : T, t=0 ∨ t=1 ∨ t=2 := by decide
  rcases cases3 u with e|e|e <;> subst u <;> simpa [first,second,sum] using h

end WittCarryAtlas.RR17
