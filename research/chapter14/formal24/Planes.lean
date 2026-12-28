import Std

namespace Chapter14.Planes

abbrev K := Fin 3
structure Form where
  a : K
  b : K
  c : K
  d : K
  e : K
  f : K

def digits := List.finRange 3
def forms := digits.flatMap fun a => digits.flatMap fun b =>
  digits.flatMap fun c => digits.flatMap fun d =>
  digits.flatMap fun e => digits.map fun f => Form.mk a b c d e f

def norm (l : List K) := (l.find? (· != 0)) == some 1
def pf (t : Form) := t.a*t.f - t.b*t.e + t.c*t.d
def plane (t : Form) := norm [t.a,t.b,t.c,t.d,t.e,t.f] && pf t == 0
def planes := forms.filter plane

structure Point where
  x : K
  y : K
  z : K
  w : K

def points := (digits.flatMap fun x => digits.flatMap fun y =>
  digits.flatMap fun z => digits.map fun w => Point.mk x y z w).filter
    fun p => norm [p.x,p.y,p.z,p.w]

def kernel (t : Form) (p : Point) : Bool :=
  t.a*p.y + t.b*p.z + t.c*p.w == 0 &&
  t.d*p.z + t.e*p.w == t.a*p.x &&
  t.f*p.w == t.b*p.x + t.d*p.y &&
  t.c*p.x + t.e*p.y + t.f*p.z == 0

def dot (t u : Form) := t.a*u.a+t.b*u.b+t.c*u.c+t.d*u.d+t.e*u.e+t.f*u.f
def L (t : Form) := (points.filter (kernel t)).length
def H (t : Form) := (planes.filter fun u => dot t u == 0).length
def zero (t : Form) := [t.a,t.b,t.c,t.d,t.e,t.f].all (· == 0)
def singular (t : Form) := pf t == 0
def predicted (t : Form) := 4 * (singular t).toNat + 36 * (zero t).toNat

set_option maxRecDepth 8192
set_option maxHeartbeats 40000000

theorem sizes : forms.length = 729 ∧ points.length = 40 ∧ planes.length = 130 := by decide

theorem identities : ∀ a b c d e f : K, let t := Form.mk a b c d e f
    L t = predicted t ∧ 27 * L t + 480 = 12 * H t := by native_decide

#print axioms sizes
#print axioms identities
end Chapter14.Planes
