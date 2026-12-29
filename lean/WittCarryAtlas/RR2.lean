import Std

/-! Nine-unit sparse recurrence in word coordinates. No Witt or transfer theorem imported. -/
namespace WittCarryAtlas.RR2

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
  deriving DecidableEq

def unit (t : Bool) : T := if t then 2 else 1

def seed (t : Bool) : State := ⟨0 - unit t, unit t, 0,0,0,0,0,0,0⟩

/-- Update the first four sparse pairs, padding on the right by zero. -/
def step (r : State) (p q : Bool) : State :=
  let z := r.s - unit p
  let u := unit p * r.x
  let v := unit q * z
  let b := r.b + u * r.a
  let d := r.d + u * r.c
  let f := r.f + u * r.e
  ⟨r.x, z, r.a + unit p - v*z, b, r.c + u*r.a + v*b, d,
    r.e + u*r.c + v*d, f, r.g + u*r.e + v*f⟩

def slots (a b c d e f g h i : Bool) :=
  step (step (step (step (seed a) b c) d e) f g) h i

def two (r : State) := (r.x,r.s,r.a,r.b,r.c,r.d)
def three (r : State) := (two r,r.e,r.f)

/-- Graph coefficients at 1134,1188,1206,1212, in order. -/
def rows (r : State) : T × T × T × T :=
  let u := r.x * r.s
  let b := r.s*r.b + r.x*r.a
  let d := r.s*r.d + r.x*r.c
  let f := r.s*r.f + r.x*r.e
  (u + b, r.s*r.a + u*b + d, r.s*r.c + u*d + f, r.s*r.e + u*f + r.x*r.g)

def depth (r : State) : Option Nat :=
  let (a,b,c,d) := rows r
  if a ≠ 0 then some 1134 else if b ≠ 0 then some 1188 else
  if c ≠ 0 then some 1206 else if d ≠ 0 then some 1212 else none

def readThree (p : (T × T × T × T × T × T) × T × T) : Nat :=
  let ((x,s,a,b,c,d),e,f) := p
  let u := x*s
  let v := s*b + x*a
  let w := s*d + x*c
  if u+v ≠ 0 then 1134 else if s*a + u*v + w ≠ 0 then 1188 else
  if s*c + u*w + (s*f + x*e) ≠ 0 then 1206 else 1212

set_option maxHeartbeats 8000000 in
theorem sufficient : ∀ a b c d e f g h i : Bool,
    let r := slots a b c d e f g h i
    r.s ≠ 0 → depth r = some (readThree (three r)) := by
  decide +kernel


def Achieved (r : State) : Prop := ∃ a b c d e f g h i, slots a b c d e f g h i = r

def FitsTwo (x s : T) : Prop :=
  ∃ D : (T × T × T × T × T × T) → Option Nat,
    ∀ r, Achieved r → r.x = x → r.s = s → D (two r) = depth r

/-- 212112222 and 221211112 share two pairs but have different depths. -/
theorem conflict_twelve : ¬ FitsTwo 1 2 := by
  let r := slots true false true false false true true true true
  let q := slots true true false true false false false false true
  have hr : Achieved r := ⟨true, false, true, false, false, true, true, true, true, rfl⟩
  have hq : Achieved q := ⟨true, true, false, true, false, false, false, false, true, rfl⟩
  have dr : depth r = some 1206 := by rfl
  have dq : depth q = some 1212 := by rfl
  rintro ⟨D, ok⟩
  have eq : depth r = depth q := (ok r hr rfl rfl).symm.trans (ok q hq rfl rfl)
  rw [dr, dq] at eq
  contradiction

/-- 121211111 and 111122121 share two pairs but have different depths. -/
theorem conflict_twentyOne : ¬ FitsTwo 2 1 := by
  let r := slots false true false true false false false false false
  let q := slots false false false false true true false true false
  have hr : Achieved r := ⟨false, true, false, true, false, false, false, false, false, rfl⟩
  have hq : Achieved q := ⟨false, false, false, false, true, true, false, true, false, rfl⟩
  have dr : depth r = some 1206 := by rfl
  have dq : depth q = some 1212 := by rfl
  rintro ⟨D, ok⟩
  have eq : depth r = depth q := (ok r hr rfl rfl).symm.trans (ok q hq rfl rfl)
  rw [dr, dq] at eq
  contradiction


/-- A plane in the full four-pair image, with the last B slot understood as zero. -/
def plane (i j : T) : State := ⟨1,2,i,2-i,j,2-j,0,0,0⟩

theorem plane_reached : ∀ i j : T, Achieved (plane i j) := by
  intro i j
  match i, j with
  | 0, 0 => exact ⟨true, false, false, true, false, true, false, false, false, rfl⟩
  | 0, 1 => exact ⟨true, false, true, true, false, false, true, true, false, rfl⟩
  | 0, 2 => exact ⟨true, true, false, false, false, false, false, true, false, rfl⟩
  | 1, 0 => exact ⟨true, false, true, true, false, false, false, true, false, rfl⟩
  | 1, 1 => exact ⟨true, true, false, false, false, true, false, false, false, rfl⟩
  | 1, 2 => exact ⟨true, false, false, true, false, false, true, true, false, rfl⟩
  | 2, 0 => exact ⟨true, true, false, false, false, false, true, true, false, rfl⟩
  | 2, 1 => exact ⟨true, false, false, true, false, false, false, true, false, rfl⟩
  | 2, 2 => exact ⟨true, false, true, true, false, true, false, false, false, rfl⟩

/-- All coordinate restrictions, with the constant 1 to pad lower degrees. -/
def col (c : Fin 6) (i j : T) : T :=
  match c with
  | 0 => 1
  | 1 => i
  | 2 => 2-i
  | 3 => j
  | 4 => 2-j
  | 5 => 0

/-- Closure under linear combinations of products of at most three columns. -/
inductive Cubic : (T → T → T) → Prop where
  | monomial (a b c : Fin 6) : Cubic (fun i j => col a i j * col b i j * col c i j)
  | scale {f} (x : T) : Cubic f → Cubic (fun i j => x * f i j)
  | add {f g} : Cubic f → Cubic g → Cubic (fun i j => f i j + g i j)

def total (f : T → T → T) : T :=
  (f 0 0 + f 0 1 + f 0 2) + (f 1 0 + f 1 1 + f 1 2) + (f 2 0 + f 2 1 + f 2 2)

theorem total_zero {f : T → T → T} (h : Cubic f) : total f = 0 := by
  have dist : ∀ x y z : T, x*y + x*z = x*(y+z) := by decide
  have swap : ∀ x y z w : T, x+y+(z+w) = (x+z)+(y+w) := by decide
  induction h with
  | monomial a b c =>
    have test : ∀ x y z : Fin 6, total (fun i j => col x i j * col y i j * col z i j) = 0 := by
      decide +kernel
    exact test a b c
  | @scale f x _ ih =>
    have eq : total (fun i j => x * f i j) = x * total f := by simp only [total, dist]
    rw [eq, ih]
    exact (by decide : ∀ x : T, x * 0 = 0) x
  | @add f g _ _ ih ik =>
    have triple : ∀ x y z w u v : T, x+y+(z+w)+(u+v) = (x+z+u)+(y+w+v) := by
      intro x y z w u v
      rw [swap x y z w, swap (x+z) (y+w)]
    have eq : total (fun i j => f i j + g i j) = total f + total g := by
      unfold total
      rw [triple (f 0 0), triple (f 1 0), triple (f 2 0), triple]
    rw [eq, ih, ik]
    rfl

def indicator (n : Nat) (i j : T) : T := if depth (plane i j) = some n then 1 else 0

theorem no_cubic : ¬ Cubic (indicator 1188) ∧ ¬ Cubic (indicator 1206) := by
  have one : total (indicator 1206) = 1 := by decide +kernel
  have two : total (indicator 1188) = 2 := by decide +kernel
  exact ⟨fun h => (by decide : (2:T) ≠ 0) (two.symm.trans (total_zero h)),
         fun h => (by decide : (1:T) ≠ 0) (one.symm.trans (total_zero h))⟩

end WittCarryAtlas.RR2
