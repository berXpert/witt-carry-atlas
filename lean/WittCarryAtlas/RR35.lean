import WittCarryAtlas.RR32

/-! RR35. Pullback along a site correspondence transports all homogeneous
readings once it matches linear variables and the degree-one generators. -/
namespace WittCarryAtlas.RR35

open RR21 RR32

variable {V S T : Type}

structure Chart (V S : Type) where
  eval : Vec V → Vec S
  linear : ∀ u v, eval (sub u v) = sub (eval u) (eval v)
  gen : Vec S → Prop

def mul (x y : Vec S) : Vec S := fun s => x s * y s

/-- With b=false take ordinary child readings. With b=true also allow
the extra degree-one readings and all their polynomial multiples. -/
inductive Read (A : Chart V S) (b : Bool) : Nat → Vec S → Prop
  | nil (n) : Read A b n zero
  | one : Read A b 0 (fun _ => 1)
  | extra {x} : b = true → A.gen x → Read A b 1 x
  | diff {n x y} : Read A b n x → Read A b n y → Read A b n (sub x y)
  | times {n x} (u) : Read A b n x → Read A b (n+1) (mul (A.eval u) x)

def piece (A : Chart V S) (b : Bool) (n : Nat) : Space S where
  mem := Read A b n
  origin := .nil n
  closed := .diff

abbrev ModuleAt (A : Chart V S) (n : Nat) :=
  Classes (piece A true n) (piece A false n)

variable {A : Chart V S} {B : Chart V T} {n : Nat}

def act (u : Vec V) : ModuleAt A n → ModuleAt A (n+1) :=
  Quotient.lift (fun x => RR32.mk _ _ ⟨mul (A.eval u) x.val,Read.times u x.property⟩) (by
    intro x y h
    apply (eq_iff _ _ _ _).mpr
    have e : sub (mul (A.eval u) x.val) (mul (A.eval u) y.val) =
        mul (A.eval u) (sub x.val y.val) := by
      funext s
      exact (by decide : ∀ a b c : Fin 3, a*b-a*c=a*(b-c)) _ _ _
    change Read A false (n+1) (sub (mul _ _) (mul _ _))
    rw [e]
    exact .times u h)

def pull (f : T → S) (x : Vec S) : Vec T := fun t => x (f t)

/-- A generator may land in a linear combination of generators plus
a child linear reading. No assumption about higher pieces is needed. -/
structure Change (A : Chart V S) (B : Chart V T) (Z : Vec V) where
  site : T → S
  coord : Vec V → Vec V
  linear : ∀ u v, coord (sub u v) = sub (coord u) (coord v)
  fixes : coord Z = Z
  eval : ∀ u, pull site (A.eval u) = B.eval (coord u)
  gen : ∀ x, A.gen x → Read B true 1 (pull site x)

namespace Change

variable {Z : Vec V} (c : Change A B Z)

theorem preserves {b x} (h : Read A b n x) :
    Read B b n (pull c.site x) := by
  induction h with
  | nil n => exact .nil n
  | one => exact .one
  | extra he hg => subst b; exact c.gen _ hg
  | diff _ _ hx hy => exact .diff hx hy
  | @times n x u _ ih =>
    change Read B b (n+1) (mul (pull c.site (A.eval u)) (pull c.site x))
    rw [c.eval]
    exact .times _ ih

def transport : ModuleAt A n → ModuleAt B n :=
  Quotient.lift (fun x => RR32.mk _ _ ⟨pull c.site x.val,c.preserves x.property⟩) (by
    intro x y h
    exact (eq_iff _ _ _ _).mpr (c.preserves (b := false) (n := n)
      (x := sub x.val y.val) h))

theorem intertwine (u : Vec V) (x : ModuleAt A n) :
    c.transport (act u x) = act (c.coord u) (c.transport x) := by
  refine Quotient.inductionOn x ?_
  intro a
  apply congrArg (RR32.mk (piece B true (n+1)) (piece B false (n+1)))
  apply Subtype.ext
  change mul (pull c.site (A.eval u)) (pull c.site a.val) =
    mul (B.eval (c.coord u)) (pull c.site a.val)
  rw [c.eval]

theorem homogenizer (x : ModuleAt A n) :
    c.transport (act Z x) = act Z (c.transport x) := by
  rw [c.intertwine,c.fixes]

theorem diff (x y : Subtype (piece A true n).mem) :
    c.transport (RR32.mk _ _ ⟨sub x.val y.val,Read.diff x.property y.property⟩) =
      RR32.mk _ _ ⟨sub (pull c.site x.val) (pull c.site y.val),
        Read.diff (c.preserves x.property) (c.preserves y.property)⟩ := rfl

variable (d : Change B A Z)

theorem inverse (h : ∀ s, c.site (d.site s) = s) (x : ModuleAt A n) :
    d.transport (c.transport x) = x := by
  refine Quotient.inductionOn x ?_
  intro a
  apply congrArg (RR32.mk (piece A true n) (piece A false n))
  apply Subtype.ext
  funext s
  exact congrArg a.val (h s)

theorem bijective (h : ∀ s, c.site (d.site s) = s)
    (k : ∀ t, d.site (c.site t) = t) (m : Nat) :
    Function.Injective (c.transport (n := m)) ∧
    Function.Surjective (c.transport (n := m)) := by
  constructor
  · intro x y e
    exact (c.inverse d h x).symm.trans ((congrArg d.transport e).trans (c.inverse d h y))
  · intro y
    exact ⟨d.transport y,d.inverse c k y⟩

/-- A reversible certificate gives a single invertible substitution for
all degrees, preserving the distinguished variable literally. -/
theorem equivalence (h : ∀ s, c.site (d.site s) = s)
    (k : ∀ t, d.site (c.site t) = t)
    (left : ∀ u, d.coord (c.coord u) = u)
    (right : ∀ v, c.coord (d.coord v) = v) :
    (Function.Injective c.coord ∧ Function.Surjective c.coord) ∧ c.coord Z = Z ∧
    (∀ m, Function.Injective (c.transport (n := m)) ∧
      Function.Surjective (c.transport (n := m))) ∧
    (∀ m u (x : ModuleAt A m), c.transport (act u x) = act (c.coord u) (c.transport x)) := by
  refine ⟨⟨?_,fun v => ⟨d.coord v,right v⟩⟩,c.fixes,c.bijective d h k,fun _ => c.intertwine⟩
  intro u v e
  exact (left u).symm.trans ((congrArg d.coord e).trans (left v))

end Change
end WittCarryAtlas.RR35
