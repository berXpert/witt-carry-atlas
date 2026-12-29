import WittCarryAtlas.RR35

/-! RR36. A single substitution transports the selected quotient and the
homogeneous vanishing equations of a grid, possibly with a different
correspondence of grid sites. -/
namespace WittCarryAtlas.RR36

open RR21 RR35

variable {V S T G : Type} {n : Nat}

/-- Homogeneous expressions as differences of products of linear forms.
Vanishing is tested by evaluation, without a monomial ordering. -/
inductive Form (V : Type) : Nat → Type
  | nil (d) : Form V d
  | one : Form V 0
  | diff {d} : Form V d → Form V d → Form V d
  | times {d} : Vec V → Form V d → Form V (d+1)

namespace Form

def replace (L : Vec V → Vec V) : {d : Nat} → Form V d → Form V d
  | _, .nil d => .nil d
  | _, .one => .one
  | _, .diff p q => .diff (replace L p) (replace L q)
  | _, .times u p => .times (L u) (replace L p)

def value (E : Vec V → Vec G) : {d : Nat} → Form V d → Vec G
  | _, .nil _ => zero
  | _, .one => fun _ => 1
  | _, .diff p q => sub (value E p) (value E q)
  | _, .times u p => mul (E u) (value E p)

def vanishes (E : Vec V → Vec G) (p : Form V n) := value E p = zero

theorem cancel (L R : Vec V → Vec V) (h : ∀ u, R (L u) = u) (p : Form V n) :
    replace R (replace L p) = p := by
  induction p with
  | nil _ => rfl
  | one => rfl
  | diff p q hp hq => simp only [replace,hp,hq]
  | times u p hp => simp only [replace,h,hp]

variable (E : Vec V → Vec G) (L : Vec V → Vec V) (f : G → G)
  (ev : ∀ u, pull f (E u) = E (L u))

include ev in
theorem evaluate (p : Form V n) :
    value E (replace L p) = pull f (value E p) := by
  induction p with
  | nil _ => rfl
  | one => rfl
  | diff p q hp hq =>
    simp only [replace,value,hp,hq]
    rfl
  | times u p hp =>
    simp only [replace,value,hp,← ev]
    rfl

include ev in
theorem vanishes_iff (onto : Function.Surjective f) (p : Form V n) :
    vanishes E (replace L p) ↔ vanishes E p := by
  unfold vanishes
  rw [evaluate E L f ev]
  constructor
  · intro h
    funext g
    obtain ⟨a,rfl⟩ := onto g
    exact congrFun h a
  · intro h
    rw [h]
    rfl

end Form

variable {A : Chart V S} {B : Chart V T} {Z : Vec V}

/-- Reversible selected-site changes with a surjective action on
the grid preserve its homogeneous equations in every degree. -/
theorem grid_equivalence (c : Change A B Z) (d : Change B A Z)
    (h : ∀ s, c.site (d.site s) = s) (k : ∀ t, d.site (c.site t) = t)
    (left : ∀ u, d.coord (c.coord u) = u) (right : ∀ u, c.coord (d.coord u) = u)
    (E : Vec V → Vec G) (f : G → G) (onto : Function.Surjective f)
    (ev : ∀ u, pull f (E u) = E (c.coord u)) :
    (Function.Injective c.coord ∧ Function.Surjective c.coord) ∧ c.coord Z = Z ∧
    (∀ m (p : Form V m), Form.vanishes E (Form.replace c.coord p) ↔ Form.vanishes E p) ∧
    (∀ m (p : Form V m), Form.vanishes E (Form.replace d.coord p) ↔ Form.vanishes E p) ∧
    (∀ m, Function.Injective (c.transport (n := m)) ∧
      Function.Surjective (c.transport (n := m))) ∧
    (∀ m u (x : ModuleAt A m), c.transport (act u x) = act (c.coord u) (c.transport x)) := by
  obtain ⟨bij,fix,graded,action⟩ := c.equivalence d h k left right
  have test := fun m (p : Form V m) => Form.vanishes_iff E c.coord f ev onto p
  refine ⟨bij,fix,test,?_,graded,action⟩
  intro m p
  have rev := test m (Form.replace d.coord p)
  rw [Form.cancel d.coord c.coord right] at rev
  exact rev.symm

end WittCarryAtlas.RR36
