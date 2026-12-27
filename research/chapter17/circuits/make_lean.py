"""Emit the finite Lean targets using the exact projected rows in verify.py."""
from verify import ROOT,rows
header="""import Std

/- Chapter 17. Finite proof targets. Naturals with explicit reduction mod 3.
   Subtraction of x is implemented as addition of 2*x. -/
namespace Witt17
set_option maxRecDepth 16384
set_option maxHeartbeats 0

structure Input where
  a : Nat
  b : Nat
  c : Nat
  d : Nat

structure Row where
  x : Input
  y : Input
  dist : Nat

structure Checks where
  p : Nat
  q : Nat
  r : Nat

def triple (x y z : Nat) : Checks := ⟨x % 3, y % 3, z % 3⟩

def common (x : Input) (t : Nat) : Checks :=
  let u := (x.a + x.b) * x.d
  let v := x.b * (x.b + x.d)
  let z := x.a + x.b + x.d + u + t
  triple (x.a + 2*x.b + x.d + t) (z + 2*x.b + v) z

def fixed (x : Input) : Checks := common x (x.c*x.c + x.d*x.d)
def flipped (x : Input) : Checks := common x ((x.d + 2*x.c)*(x.d + x.c))
def cubic (x : Input) : Checks :=
  let g := x.d * (x.a + x.b + x.d)
  let h := (x.a + 2*x.b + x.d) * (g + 2*x.a + 2*x.b)
  triple (x.a + x.b + x.c + x.d + g) (x.c + x.d + h) (x.c + 2*x.b + g + h)
def quartic (x : Input) : Checks :=
  let g := (x.a + 2*x.b) * (x.a + x.b + 2*x.c)
  let h := (g + x.a + x.b + x.d) * (g + 2*x.a + 2*x.d)
  triple (x.a + x.b + x.c + x.d) (h + g + 2*x.a + x.d) (h + g + 2*x.a + x.b + x.d)

def change (x y : Nat) : Nat := if x = y then 0 else 1
def passes (f : Input → Checks) (w : Row) : Bool :=
  let x := f w.x
  let y := f w.y
  let i := w.dist + change x.p y.p
  let j := i + change x.q y.q
  let k := j + change x.r y.r
  decide (1 < i ∧ 2 < j ∧ 3 < k)

def rows : List Row := [
"""
def fmt(x):return '⟨'+', '.join(map(str,x))+'⟩'
data=',\n'.join(f'  ⟨{fmt(x)}, {fmt(y)}, {w}⟩' for _,_,x,y,w in rows)
tail="""]

theorem count_rows : rows.length = 78 := by decide
theorem fixed_valid : rows.all (passes fixed) = true := by decide
theorem flipped_valid : rows.all (passes flipped) = true := by decide
theorem cubic_valid : rows.all (passes cubic) = true := by decide
theorem quartic_valid : rows.all (passes quartic) = true := by decide

def digits : List Nat := [0, 1, 2]

-- (r*c+s*d)(u*c+v*d) cannot have equal nonzero square
-- coefficients and zero mixed coefficient.
def normTest : Bool :=
  digits.all fun r => digits.all fun s => digits.all fun u => digits.all fun v =>
    decide ((r*u)%3 = (s*v)%3 → (r*v+s*u)%3 = 0 → (r*u)%3 = 0)
theorem norm_obstruction : normTest = true := by decide

-- Coefficients of c², ad, b² in a linear combination of the three fixed outputs.
def independenceTest : Bool :=
  digits.all fun i => digits.all fun j => digits.all fun k =>
    decide ((i+j+k)%3 = 0 → (j+k)%3 = 0 → j = 0 → i = 0 ∧ j = 0 ∧ k = 0)
theorem independent_parts : independenceTest = true := by decide
end Witt17
"""
if __name__=='__main__':
    print(header+data+tail,end='')
