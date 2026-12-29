import Std

/-! Fifteen-unit sparse graph. The silent outcome has no assigned depth or trit. -/
namespace WittCarryAtlas.RR5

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
  l : T
  m : T

def unit (t : Bool) : T := if t then 2 else 1

def seed (t : Bool) : State := ⟨0 - unit t, unit t, 0,0,0,0,0,0,0,0,0,0,0,0,0⟩

/-- Seven pairs of sparse slots, padded on the right with zeros. -/
def step (r : State) (p q : Bool) : State :=
  let z := r.s - unit p
  let u := unit p * r.x
  let v := unit q * z
  let b := r.b + u * r.a
  let d := r.d + u * r.c
  let f := r.f + u * r.e
  let h := r.h + u * r.g
  let j := r.j + u * r.i
  let l := r.l + u * r.k
  ⟨r.x, z, r.a + unit p - v*z, b, r.c + u*r.a + v*b, d, r.e + u*r.c + v*d, f,
    r.g + u*r.e + v*f, h, r.i + u*r.g + v*h, j, r.k + u*r.i + v*j, l, r.m + u*r.k + v*l⟩

def slots (a b c d e f g h i j k l m n o : Bool) :=
  step (step (step (step (step (step (step (seed a) b c) d e) f g) h i) j k) l m) n o

abbrev Three := T × T × T × T × T × T × T × T
abbrev Four := Three × T × T
abbrev Head := Option (Nat × T)

def three (r : State) : Three := (r.x,r.s,r.a,r.b,r.c,r.d,r.e,r.f)
def four (r : State) : Four := (three r,r.g,r.h)

/-- First nonzero sparse coefficient, scanning all eight candidate degrees. -/
def head (r : State) : Head :=
  let u := r.x*r.s
  let b := r.s*r.b + r.x*r.a
  let d := r.s*r.d + r.x*r.c
  let f := r.s*r.f + r.x*r.e
  let h := r.s*r.h + r.x*r.g
  let j := r.s*r.j + r.x*r.i
  let l := r.s*r.l + r.x*r.k
  let m := r.x*r.m
  let t := u+b
  if t ≠ 0 then some (30618,t) else
  let t := r.s*r.a + u*b + d
  if t ≠ 0 then some (32076,t) else
  let t := r.s*r.c + u*d + f
  if t ≠ 0 then some (32562,t) else
  let t := r.s*r.e + u*f + h
  if t ≠ 0 then some (32724,t) else
  let t := r.s*r.g + u*h + j
  if t ≠ 0 then some (32778,t) else
  let t := r.s*r.i + u*j + l
  if t ≠ 0 then some (32796,t) else
  let t := r.s*r.k + u*l + m
  if t ≠ 0 then some (32802,t) else
  let t := r.s*r.m + u*m
  if t ≠ 0 then some (32804,t) else none

def decode (p : Four) : Head :=
  let ((x,s,a,b,c,d,e,f),g,h) := p
  let u := x*s
  let v := s*b + x*a
  let w := s*d + x*c
  let y := s*f + x*e
  let z := s*h + x*g
  if u+v ≠ 0 then some (30618,u+v) else
  if s*a + u*v + w ≠ 0 then some (32076,s*a + u*v + w) else
  if s*c + u*w + y ≠ 0 then some (32562,s*c + u*w + y) else
  if s*e + u*y + z ≠ 0 then some (32724,s*e + u*y + z) else
  if x*a = 1 then some (32778,2) else
  if x*c = 1 then (if x*g = 2 then some (32778,u) else none) else
  if x*a = 2 then (if u = 1 then some (32796,2) else some (32778,1)) else none

set_option maxHeartbeats 128000000 in
theorem sufficient : ∀ a b c d e f g h i j k l m n o : Bool,
    let r := slots a b c d e f g h i j k l m n o
    r.s ≠ 0 → head r = decode (four r) := by
  decide +kernel


set_option synthInstance.maxSize 4096

def Achieved (r : State) : Prop :=
  ∃ a b c d e f g h i j k l m n o, slots a b c d e f g h i j k l m n o = r

/-- A single pair of nonsilent states defeats both three-pair decoders. -/
def Conflict (x s : T) : Prop :=
  ∃ r q i j u v, Achieved r ∧ Achieved q ∧ r.x = x ∧ r.s = s ∧
    three r = three q ∧ head r = some (i,u) ∧ head q = some (j,v) ∧ i ≠ j ∧ u ≠ v

/-- 212221221121122 and 221111222111122 share three pairs but differ on both readings. -/
theorem conflict_11 : Conflict 1 1 := by
  let r := slots true false true true true false true true false false true false false true true
  let q := slots true true false false false false true true true false false false false true true
  exact ⟨r, q, 32778, 32724, 1, 2,
    ⟨true, false, true, true, true, false, true, true, false, false, true, false, false, true, true, rfl⟩,
    ⟨true, true, false, false, false, false, true, true, true, false, false, false, false, true, true, rfl⟩,
    rfl, rfl, by decide +kernel, by decide +kernel, by decide +kernel, by decide, by decide⟩

/-- 211112122111112 and 211211121212122 share three pairs but differ on both readings. -/
theorem conflict_12 : Conflict 1 2 := by
  let r := slots true false false false false true false true true false false false false false true
  let q := slots true false false true false false false true false true false true false true true
  exact ⟨r, q, 32724, 32778, 2, 1,
    ⟨true, false, false, false, false, true, false, true, true, false, false, false, false, false, true, rfl⟩,
    ⟨true, false, false, true, false, false, false, true, false, true, false, true, false, true, true, rfl⟩,
    rfl, rfl, by decide +kernel, by decide +kernel, by decide +kernel, by decide, by decide⟩

/-- 111222111222122 and 121112112212122 share three pairs but differ on both readings. -/
theorem conflict_21 : Conflict 2 1 := by
  let r := slots false false false true true true false false false true true true false true true
  let q := slots false true false false false true false false true true false true false true true
  exact ⟨r, q, 32724, 32778, 1, 2,
    ⟨false, false, false, true, true, true, false, false, false, true, true, true, false, true, true, rfl⟩,
    ⟨false, true, false, false, false, true, false, false, true, true, false, true, false, true, true, rfl⟩,
    rfl, rfl, by decide +kernel, by decide +kernel, by decide +kernel, by decide, by decide⟩

/-- 111222111222111 and 121112112212111 share three pairs but differ on both readings. -/
theorem conflict_22 : Conflict 2 2 := by
  let r := slots false false false true true true false false false true true true false false false
  let q := slots false true false false false true false false true true false true false false false
  exact ⟨r, q, 32724, 32778, 2, 1,
    ⟨false, false, false, true, true, true, false, false, false, true, true, true, false, false, false, rfl⟩,
    ⟨false, true, false, false, false, true, false, false, true, true, false, true, false, false, false, rfl⟩,
    rfl, rfl, by decide +kernel, by decide +kernel, by decide +kernel, by decide, by decide⟩


/-- The first and final digits control the signs; the fifth digit is free. -/
def flip (a b e : Bool) := slots a (!a) a (!a) e a (!a) a (!a) (!a) (!a) (!a) (!a) b b

theorem silent_flip (a b e : Bool) :
    let r := flip a b e
    r.x = 0 - unit a ∧ r.s = 0 - unit b ∧ head r = none ∧ r = flip a b (!e) := by
  cases a <;> cases b <;> cases e <;> exact ⟨rfl,rfl,rfl,rfl⟩

end WittCarryAtlas.RR5
