import Std

/-! Thirteen-unit sparse recurrence. Silence is a separate output, with no raw depth assigned. -/
namespace WittCarryAtlas.RR4

abbrev T := Fin 3

structure State where
  x : T
  s : T
  a : T
  b : T
  c : T
  d : T
  e : T
  f : T
  g : T
  h : T
  i : T
  j : T
  k : T

def unit (t : Bool) : T := if t then 2 else 1

def seed (t : Bool) : State := ⟨0 - unit t, unit t, 0,0,0,0,0,0,0,0,0,0,0⟩

/-- Update six sparse pairs, padding on the right by zero. -/
def step (r : State) (p q : Bool) : State :=
  let z := r.s - unit p
  let u := unit p * r.x
  let v := unit q * z
  let b := r.b + u * r.a
  let d := r.d + u * r.c
  let f := r.f + u * r.e
  let h := r.h + u * r.g
  let j := r.j + u * r.i
  ⟨r.x, z, r.a + unit p - v*z, b, r.c + u*r.a + v*b, d,
    r.e + u*r.c + v*d, f, r.g + u*r.e + v*f, h, r.i + u*r.g + v*h, j, r.k + u*r.i + v*j⟩

def slots (a b c d e f g h i j k l m : Bool) :=
  step (step (step (step (step (step (seed a) b c) d e) f g) h i) j k) l m

abbrev Two := T × T × T × T × T × T
abbrev Three := Two × T × T
abbrev Four := Three × T × T

def two (r : State) : Two := (r.x,r.s,r.a,r.b,r.c,r.d)
def three (r : State) : Three := (two r,r.e,r.f)
def four (r : State) : Four := (three r,r.g,r.h)

/-- Scan all seven sparse graph rows. -/
def depth (r : State) : Option Nat :=
  let u := r.x*r.s
  let b := r.s*r.b + r.x*r.a
  let d := r.s*r.d + r.x*r.c
  let f := r.s*r.f + r.x*r.e
  let h := r.s*r.h + r.x*r.g
  let j := r.s*r.j + r.x*r.i
  if u+b ≠ 0 then some 10206 else
  if r.s*r.a + u*b + d ≠ 0 then some 10692 else
  if r.s*r.c + u*d + f ≠ 0 then some 10854 else
  if r.s*r.e + u*f + h ≠ 0 then some 10908 else
  if r.s*r.g + u*h + j ≠ 0 then some 10926 else
  if r.s*r.i + u*j + r.x*r.k ≠ 0 then some 10932 else
  if r.s*r.k + u*(r.x*r.k) ≠ 0 then some 10934 else none

def firstThree (p : Three) : Option Nat :=
  let ((x,s,a,b,c,d),e,f) := p
  let u := x*s
  let v := s*b + x*a
  let w := s*d + x*c
  if u+v ≠ 0 then some 10206 else if s*a + u*v + w ≠ 0 then some 10692 else
  if s*c + u*w + (s*f + x*e) ≠ 0 then some 10854 else none

def opposite (p : Three) : Option Nat :=
  let ((x,_,_,_,_,d),e,_) := p
  (firstThree p).orElse fun _ =>
    if e = 0 ∧ d = x then some 10932 else if e = 0 ∧ d = 0 then some 10926 else some 10908

def equal (q : Four) : Option Nat :=
  let (p,g,h) := q
  let ((x,s,_,_,_,_),e,f) := p
  (firstThree p).orElse fun _ =>
    if s*e + x*s*(s*f+x*e) + (s*h+x*g) ≠ 0 then some 10908 else
    if g = x ∧ h = x then none else some 10926

def silentPrefix (r : State) : Bool :=
  r.x == r.s && r.a == 0 && r.b == 0-r.x && r.c == r.x && r.d == 0 &&
    r.e == 0 && r.f == r.x && r.g == r.x && r.h == r.x

/-- The seventh digit is free. -/
def silentPattern (a b c d e f h i j k l m : Bool) : Bool :=
  b != a && c == a && d == a && e == a && f == a && h == a && i != a &&
    j == a && k != a && l != a && m != a

set_option maxHeartbeats 64000000 in
theorem classification : ∀ a b c d e f g h i j k l m : Bool,
    let r := slots a b c d e f g h i j k l m
    (r.s ≠ 0 → depth r = (if r.x = r.s then equal (four r) else opposite (three r))) ∧
    ((r.s ≠ 0 ∧ depth r = none) ↔ silentPrefix r = true) ∧
    (silentPrefix r = silentPattern a b c d e f h i j k l m) := by
  decide +kernel


def Achieved (r : State) : Prop :=
  ∃ a b c d e f g h i j k l m, slots a b c d e f g h i j k l m = r

/-- Even if the decoder is unconstrained on silent states, it must separate nonsilent depths. -/
def Fits {α : Type} (measure : State → α) (x s : T) : Prop :=
  ∃ D : α → Nat, ∀ r n, Achieved r → r.x = x → r.s = s → depth r = some n → D (measure r) = n

/-- 2121121111112 and 2211211222121 share three pairs but have different nonsilent depths. -/
theorem conflict_11 : ¬ Fits three 1 1 := by
  let r := slots true false true false false true false false false false false false true
  let q := slots true true false false true false false true true true false true false
  have hr : Achieved r := ⟨true, false, true, false, false, true, false, false, false, false, false, false, true, rfl⟩
  have hq : Achieved q := ⟨true, true, false, false, true, false, false, true, true, true, false, true, false, rfl⟩
  rintro ⟨D, ok⟩
  have eq : 10926 = 10908 :=
    (ok r 10926 hr rfl rfl rfl).symm.trans (ok q 10908 hq rfl rfl rfl)
  contradiction

/-- 2111111121111 and 2122121121122 share two pairs but have different nonsilent depths. -/
theorem conflict_12 : ¬ Fits two 1 2 := by
  let r := slots true false false false false false false false true false false false false
  let q := slots true false true true false true false false true false false true true
  have hr : Achieved r := ⟨true, false, false, false, false, false, false, false, true, false, false, false, false, rfl⟩
  have hq : Achieved q := ⟨true, false, true, true, false, true, false, false, true, false, false, true, true, rfl⟩
  rintro ⟨D, ok⟩
  have eq : 10854 = 10908 :=
    (ok r 10854 hr rfl rfl rfl).symm.trans (ok q 10908 hq rfl rfl rfl)
  contradiction

/-- 1111111212122 and 1212121111112 share two pairs but have different nonsilent depths. -/
theorem conflict_21 : ¬ Fits two 2 1 := by
  let r := slots false false false false false false false true false true false true true
  let q := slots false true false true false true false false false false false false true
  have hr : Achieved r := ⟨false, false, false, false, false, false, false, true, false, true, false, true, true, rfl⟩
  have hq : Achieved q := ⟨false, true, false, true, false, true, false, false, false, false, false, false, true, rfl⟩
  rintro ⟨D, ok⟩
  have eq : 10854 = 10926 :=
    (ok r 10854 hr rfl rfl rfl).symm.trans (ok q 10926 hq rfl rfl rfl)
  contradiction

/-- 1112122111112 and 1211121212122 share three pairs but have different nonsilent depths. -/
theorem conflict_22 : ¬ Fits three 2 2 := by
  let r := slots false false false true false true true false false false false false true
  let q := slots false true false false false true false true false true false true true
  have hr : Achieved r := ⟨false, false, false, true, false, true, true, false, false, false, false, false, true, rfl⟩
  have hq : Achieved q := ⟨false, true, false, false, false, true, false, true, false, true, false, true, true, rfl⟩
  rintro ⟨D, ok⟩
  have eq : 10908 = 10926 :=
    (ok r 10908 hr rfl rfl rfl).symm.trans (ok q 10926 hq rfl rfl rfl)
  contradiction

end WittCarryAtlas.RR4
