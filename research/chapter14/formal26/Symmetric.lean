import Bounds

namespace Chapter14.Symmetric
open Chapter14.Planes Chapter14.Bounds

set_option maxHeartbeats 12000000
set_option maxRecDepth 8192

def bit (x : K) := (x != 0).toNat
def size (t : Form) := bit t.a + bit t.b + bit t.c + bit t.d + bit t.e + bit t.f

def D (t : Form) : Int :=
  let s : Int := size t
  let j : Int := h t
  40 - 16*s + 4*(s*(s-1)/2) - 12*j + 8*j*(s-2) - 4*(s*(s-1)*(s-2)*(s-3)/24)

def F (t : Form) : Int :=
  4 - 4 * single t + (if size t = 0 then 36 else 0)

def slack (t : Form) : Int :=
  (if size t = 1 then 20 else 0) + (if size t = 2 ∧ h t = 0 then 8 else 0)

theorem row : ∀ a b c d e f : K, let t := Form.mk a b c d e f
    D t = F t + slack t ∧ (predicted t : Int) ≤ F t ∧ F t ≤ D t ∧ D t ≤ 40 := by
  decide

theorem majorizes (t : Form) : (L t : Int) ≤ D t := by
  rw [(identities t.a t.b t.c t.d t.e t.f).1]
  have ht := row t.a t.b t.c t.d t.e t.f
  exact Int.le_trans ht.2.1 ht.2.2.1

-- none contributes zero, some t contributes the signed order-four margin.
def margin : Option Form → Int
  | none => 0
  | some t => 4 - D t

def joint (l : List (Option Form)) := (l.map margin).sum
def selected (l : List (Option Form)) := l.filterMap id

theorem certificate (l : List (Option Form)) :
    joint l + 36 * (zeros (selected l) : Int) ≤ 4 * (good (selected l) : Int) := by
  unfold joint zeros good selected
  induction l with
  | nil => decide
  | cons r l ih =>
    cases r with
    | none => simpa [margin] using ih
    | some t =>
      have ht : (predicted t : Int) ≤ D t :=
        Int.le_trans (row t.a t.b t.c t.d t.e t.f).2.1 (row t.a t.b t.c t.d t.e t.f).2.2.1
      cases s : singular t <;> cases z : zero t <;>
        simp [predicted, margin, s, z] at ht ⊢ <;> omega

theorem witness (l : List (Option Form)) (pos : 0 < joint l) :
    9 * zeros (selected l) < good (selected l) ∧ 0 < good (selected l) := by
  have := certificate l
  omega

theorem sufficient (l : List (Option Form)) (pos : 0 < joint l) :
    lineSum (selected l) < 4 * (selected l).length ∧
    planeSum (selected l) < 49 * (selected l).length := by
  have ht := threshold (selected l)
  have hl := ht.2.mpr (witness l pos).1
  exact ⟨hl,ht.1.mp hl⟩

#print axioms row
#print axioms majorizes
#print axioms certificate
#print axioms witness
#print axioms sufficient

-- Mass per individual support, in units of 1/729.
def w : Nat → Nat
  | 0 => 9
  | 3 => 18
  | 5 => 54
  | 6 => 36
  | _ => 0

def nz (l : List Bool) := (l.map Bool.toNat).sum
def choices := [false, true]

-- The permutation can move the two hidden bits into any pair of positions.
def mass (weight : Nat → Nat) (p : List Bool → List Bool) (seen : List Bool) :=
  (choices.map fun u =>
    (choices.map fun v => weight (nz (p (u :: v :: seen)))).sum).sum

theorem fixed : ∀ a b c d : Bool, let seen := [a,b,c,d]
    mass w id seen = mass (2 ^ ·) id seen ∧ mass w id seen = 9 * 2 ^ nz seen := by
  decide

theorem equivSize {l r : List Bool} (h : l.Perm r) : nz l = nz r := by
  unfold nz
  induction h with
  | nil => rfl
  | cons _ _ ih => simp [ih]
  | swap => simp [Nat.add_left_comm]
  | trans _ _ ih jh => exact ih.trans jh

theorem permuted (p : List Bool → List Bool) (hp : ∀ l, (p l).Perm l)
    (weight : Nat → Nat) (seen : List Bool) : mass weight p seen = mass weight id seen := by
  have h : ∀ l, nz (p l) = nz l := fun l => equivSize (hp l)
  simp [mass,h]

theorem projections (p : List Bool → List Bool) (hp : ∀ l, (p l).Perm l)
    (a b c d : Bool) :
    mass w p [a,b,c,d] = mass (2 ^ ·) p [a,b,c,d] ∧
    mass w p [a,b,c,d] = 9 * 2 ^ nz [a,b,c,d] := by
  rw [permuted p hp w, permuted p hp (2 ^ ·)]
  exact fixed a b c d

def signed (onBit neg : Bool) : K := if onBit then (if neg then 2 else 1) else 0

-- With all three terms present, force three +1's. For af and cd alone,
-- negate cd. The two other doubletons cancel with the default signs.
def realize (a b c d e f : Bool) : Form :=
  ⟨signed a false, signed b (a && f && c && d), signed c (a && f && !(b && e)),
   signed d false, signed e false, signed f false⟩

def support (t : Form) := [t.a,t.b,t.c,t.d,t.e,t.f].map (· != 0)

theorem attains : ∀ a b c d e f : Bool, let t := realize a b c d e f
    support t = [a,b,c,d,e,f] ∧ size t = nz [a,b,c,d,e,f] ∧
    (predicted t : Int) = F t ∧ (w (size t) = 0 ∨ F t = D t) := by
  decide

def examples := choices.flatMap fun a => choices.flatMap fun b =>
  choices.flatMap fun c => choices.flatMap fun d =>
  choices.flatMap fun e => choices.map fun f => realize a b c d e f

def weighted (weight : Nat → Nat) (cost : Form → Int) :=
  (examples.map fun t => (weight (size t) : Int) * cost t).sum

theorem extremizer :
    examples.length = 64 ∧
    weighted w (fun _ => 1) = 729 ∧ weighted (2 ^ ·) (fun _ => 1) = 729 ∧
    weighted w (fun t => predicted t) = 2376 ∧
    weighted w D = 2376 ∧ weighted (2 ^ ·) D = 2376 ∧
    27 * (2376 : Int) = 88 * 729 := by decide

#print axioms projections
#print axioms attains
#print axioms extremizer
end Chapter14.Symmetric
