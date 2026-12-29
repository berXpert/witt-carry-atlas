import Std

/-! Eleven-unit sparse recurrence in word coordinates. No Witt or transfer theorem imported. -/
namespace WittCarryAtlas.RR3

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
  deriving DecidableEq

def unit (t : Bool) : T := if t then 2 else 1

def seed (t : Bool) : State := ⟨0 - unit t, unit t, 0,0,0,0,0,0,0,0,0⟩

/-- Update five sparse pairs, padding on the right by zero. -/
def step (r : State) (p q : Bool) : State :=
  let z := r.s - unit p
  let u := unit p * r.x
  let v := unit q * z
  let b := r.b + u * r.a
  let d := r.d + u * r.c
  let f := r.f + u * r.e
  let h := r.h + u * r.g
  ⟨r.x, z, r.a + unit p - v*z, b, r.c + u*r.a + v*b, d,
    r.e + u*r.c + v*d, f, r.g + u*r.e + v*f, h, r.i + u*r.g + v*h⟩

def slots (a b c d e f g h i j k : Bool) :=
  step (step (step (step (step (seed a) b c) d e) f g) h i) j k

abbrev Two := T × T × T × T × T × T
def two (r : State) : Two := (r.x,r.s,r.a,r.b,r.c,r.d)
def three (r : State) := (two r,r.e,r.f)

/-- The five graph coefficients at 3402,3564,3618,3636,3642, in order. -/
def rows (r : State) : T × T × T × T × T :=
  let u := r.x * r.s
  let b := r.s*r.b + r.x*r.a
  let d := r.s*r.d + r.x*r.c
  let f := r.s*r.f + r.x*r.e
  let h := r.s*r.h + r.x*r.g
  (u + b, r.s*r.a + u*b + d, r.s*r.c + u*d + f,
    r.s*r.e + u*f + h, r.s*r.g + u*h + r.x*r.i)

def depth (r : State) : Option Nat :=
  let (a,b,c,d,e) := rows r
  if a ≠ 0 then some 3402 else if b ≠ 0 then some 3564 else if c ≠ 0 then some 3618
  else if d ≠ 0 then some 3636 else if e ≠ 0 then some 3642 else none

/-- When the first three rows vanish, comparing B₂ with A₃ decides the last two depths. -/
def readThree (p : Two × T × T) : Nat :=
  let ((x,s,a,b,c,d),e,f) := p
  let u := x*s
  let v := s*b + x*a
  let w := s*d + x*c
  if u+v ≠ 0 then 3402 else if s*a + u*v + w ≠ 0 then 3564 else
  if s*c + u*w + (s*f + x*e) ≠ 0 then 3618 else if d = e then 3642 else 3636

set_option maxHeartbeats 16000000 in
theorem sufficient : ∀ a b c d e f g h i j k : Bool,
    let r := slots a b c d e f g h i j k
    r.s ≠ 0 → depth r = some (readThree (three r)) := by
  decide +kernel

set_option maxHeartbeats 16000000 in
theorem deepest : ∀ a b c d e f g h i j k : Bool,
    let r := slots a b c d e f g h i j k
    r.s ≠ 0 → (depth r = some 3642 ↔ r.a = 0 ∧ r.b = 0-r.x ∧ r.c = r.x ∧
      r.d = 0 ∧ r.e = 0 ∧ r.f = r.x) := by
  decide +kernel

def Achieved (r : State) : Prop := ∃ a b c d e f g h i j k, slots a b c d e f g h i j k = r

def FitsTwo (x s : T) : Prop :=
  ∃ D : Two → Option Nat, ∀ r, Achieved r → r.x = x → r.s = s → D (two r) = depth r

/-- 21111122121 and 21121211111 share two pairs but have different depths. -/
theorem conflict_11 : ¬ FitsTwo 1 1 := by
  let r := slots true false false false false false true true false true false
  let q := slots true false false true false true false false false false false
  have hr : Achieved r := ⟨true, false, false, false, false, false, true, true, false, true, false, rfl⟩
  have hq : Achieved q := ⟨true, false, false, true, false, true, false, false, false, false, false, rfl⟩
  have dr : depth r = some 3636 := by rfl
  have dq : depth q = some 3618 := by rfl
  rintro ⟨D, ok⟩
  have eq : depth r = depth q := (ok r hr rfl rfl).symm.trans (ok q hq rfl rfl)
  rw [dr, dq] at eq
  contradiction

/-- 21211111122 and 21222111111 share two pairs but have different depths. -/
theorem conflict_12 : ¬ FitsTwo 1 2 := by
  let r := slots true false true false false false false false false true true
  let q := slots true false true true true false false false false false false
  have hr : Achieved r := ⟨true, false, true, false, false, false, false, false, false, true, true, rfl⟩
  have hq : Achieved q := ⟨true, false, true, true, true, false, false, false, false, false, false, rfl⟩
  have dr : depth r = some 3642 := by rfl
  have dq : depth q = some 3636 := by rfl
  rintro ⟨D, ok⟩
  have eq : depth r = depth q := (ok r hr rfl rfl).symm.trans (ok q hq rfl rfl)
  rw [dr, dq] at eq
  contradiction

/-- 12111222122 and 12121222211 share two pairs but have different depths. -/
theorem conflict_21 : ¬ FitsTwo 2 1 := by
  let r := slots false true false false false true true true false true true
  let q := slots false true false true false true true true true false false
  have hr : Achieved r := ⟨false, true, false, false, false, true, true, true, false, true, true, rfl⟩
  have hq : Achieved q := ⟨false, true, false, true, false, true, true, true, true, false, false, rfl⟩
  have dr : depth r = some 3636 := by rfl
  have dq : depth q = some 3642 := by rfl
  rintro ⟨D, ok⟩
  have eq : depth r = depth q := (ok r hr rfl rfl).symm.trans (ok q hq rfl rfl)
  rw [dr, dq] at eq
  contradiction

/-- 11112111112 and 12121121121 share two pairs but have different depths. -/
theorem conflict_22 : ¬ FitsTwo 2 2 := by
  let r := slots false false false false true false false false false false true
  let q := slots false true false true false false true false false true false
  have hr : Achieved r := ⟨false, false, false, false, true, false, false, false, false, false, true, rfl⟩
  have hq : Achieved q := ⟨false, true, false, true, false, false, true, false, false, true, false, rfl⟩
  have dr : depth r = some 3636 := by rfl
  have dq : depth q = some 3618 := by rfl
  rintro ⟨D, ok⟩
  have eq : depth r = depth q := (ok r hr rfl rfl).symm.trans (ok q hq rfl rfl)
  rw [dr, dq] at eq
  contradiction

end WittCarryAtlas.RR3
