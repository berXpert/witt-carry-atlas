import WittCarryAtlas.RR36

/-! RR37. Fixing each grid reading preserves individual evaluation fibers.
Within each fiber, intertwining transports each multiplication image. -/
namespace WittCarryAtlas.RR37

open RR21 RR35 RR36

variable {V S T G : Type} {A : Chart V S} {B : Chart V T}
  {Z : Vec V} {n : Nat}

/-- Preserving every evaluation is exactly congruence to the identity
modulo the subspace of linear grid equations. -/
theorem pointwise_iff (E : Vec V → Vec G)
    (linear : ∀ a b, E (sub a b) = sub (E a) (E b)) (L : Vec V → Vec V) :
    (∀ u, E (L u) = E u) ↔ ∀ u, E (sub (L u) u) = zero := by
  constructor
  · intro h u
    rw [linear,h]
    funext i
    exact (by decide : ∀ a : Fin 3, a-a=0) _
  · intro h u
    have v := h u
    rw [linear] at v
    funext i
    exact (by decide : ∀ a b : Fin 3, a-b=0 → a=b) _ _ (congrFun v i)

/-- Sufficient condition for simultaneous transport with the identity
on the grid. All grid readings are preserved, including nonzero ones. -/
theorem pointwise_equivalence (c : Change A B Z) (d : Change B A Z)
    (h : ∀ s, c.site (d.site s) = s) (k : ∀ t, d.site (c.site t) = t)
    (left : ∀ u, d.coord (c.coord u) = u) (right : ∀ u, c.coord (d.coord u) = u)
    (E : Vec V → Vec G) (fix : ∀ u, E (c.coord u) = E u) :
    (Function.Injective c.coord ∧ Function.Surjective c.coord) ∧ c.coord Z = Z ∧
    (∀ m (p : Form V m), Form.value E (Form.replace c.coord p) = Form.value E p) ∧
    (∀ m (p : Form V m), Form.value E (Form.replace d.coord p) = Form.value E p) ∧
    (∀ m, Function.Injective (c.transport (n := m)) ∧
      Function.Surjective (c.transport (n := m))) ∧
    (∀ m u (x : ModuleAt A m), c.transport (act u x) = act (c.coord u) (c.transport x)) := by
  obtain ⟨bij,z,graded,action⟩ := c.equivalence d h k left right
  have rev (u) : E (d.coord u) = E u := by
    rw [← fix (d.coord u), right]
  refine ⟨bij,z,?_,?_,graded,action⟩
  · exact fun _ p => Form.evaluate E c.coord id (fun u => (fix u).symm) p
  · exact fun _ p => Form.evaluate E d.coord id (fun u => (rev u).symm) p

section Presentation

/-- M d indexes a basis of the degree-d free module. Only the stated
multiplication and generators of the relation submodule are needed. -/
structure Presentation (V : Type) (M : Nat → Type) where
  times : ∀ {d}, Vec V → Vec (M d) → Vec (M (d+1))
  linear : ∀ {d} u (x y : Vec (M d)), times u (sub x y) = sub (times u x) (times u y)
  gen : ∀ {d}, Vec (M d) → Prop

variable {M N : Nat → Type}

inductive Relation (P : Presentation V M) : (d : Nat) → Vec (M d) → Prop
  | origin (d) : Relation P d zero
  | generator {d} {x : Vec (M d)} : P.gen x → Relation P d x
  | diff {d x y} : Relation P d x → Relation P d y → Relation P d (sub x y)
  | times {d x} (u) : Relation P d x → Relation P (d+1) (P.times u x)

def relations (P : Presentation V M) (d : Nat) : Space (M d) where
  mem := Relation P d
  origin := .origin d
  closed := .diff

abbrev Presented (P : Presentation V M) (d : Nat) := RR21.Q (relations P d)

variable {P : Presentation V M} {R : Presentation V N}

def multiply (u : Vec V) : Presented P n → Presented P (n+1) :=
  Quotient.lift (fun x => cls (relations P (n+1)) (P.times u x)) (by
    intro x y h
    apply (RR21.equal _ _ _).mpr
    rw [← P.linear]
    exact Relation.times u h)

/-- A free map compatible with variable substitution only has to send
the listed generators to relations, which may include old multiples. -/
structure Transfer (P : Presentation V M) (R : Presentation V N) where
  coord : Vec V → Vec V
  run : ∀ {d}, Vec (M d) → Vec (N d)
  origin : ∀ d, run (d := d) zero = zero
  diff : ∀ {d} (x y : Vec (M d)), run (sub x y) = sub (run x) (run y)
  times : ∀ {d} u (x : Vec (M d)), run (P.times u x) = R.times (coord u) (run x)
  check : ∀ {d} (x : Vec (M d)), P.gen x → Relation R d (run x)

namespace Transfer

variable (a : Transfer P R)

theorem preserves {x} (h : Relation P n x) : Relation R n (a.run x) := by
  induction h with
  | origin d => rw [a.origin]; exact .origin d
  | generator e => exact a.check _ e
  | diff _ _ i j => rw [a.diff]; exact .diff i j
  | times u _ i => rw [a.times]; exact .times _ i

def descend : Presented P n → Presented R n :=
  Quotient.lift (fun x => cls (relations R n) (a.run x)) (by
    intro x y h
    apply (RR21.equal _ _ _).mpr
    rw [← a.diff]
    exact a.preserves h)

theorem intertwine (u : Vec V) (x : Presented P n) :
    a.descend (multiply u x) = multiply (a.coord u) (a.descend x) := by
  refine Quotient.inductionOn x ?_
  intro v
  exact congrArg (cls _) (a.times u v)

theorem onto (h : Function.Surjective (a.run (d := n))) :
    Function.Surjective (a.descend (n := n)) := by
  intro y
  refine Quotient.inductionOn y ?_
  intro v
  obtain ⟨u,rfl⟩ := h v
  exact ⟨cls _ u,rfl⟩

theorem inverse (b : Transfer R P) (h : ∀ x : Vec (M n), b.run (a.run x) = x)
    (x : Presented P n) : b.descend (a.descend x) = x := by
  refine Quotient.inductionOn x ?_
  intro v
  exact congrArg (cls _) (h v)

end Transfer
end Presentation

section Size

variable {X Y : Type}

/-- An enumeration without repetition. -/
def Size (X : Type) (k : Nat) : Prop :=
  ∃ list : Fin k → X, Function.Injective list ∧ Function.Surjective list

theorem size_iff {k} (f : X → Y) (inj : Function.Injective f) (onto : Function.Surjective f) :
    Size X k ↔ Size Y k := by
  constructor
  · rintro ⟨e,i,s⟩
    refine ⟨fun a => f (e a), fun _ _ h => i (inj h), ?_⟩
    intro y
    obtain ⟨x,rfl⟩ := onto y
    obtain ⟨a,rfl⟩ := s x
    exact ⟨a,rfl⟩
  · rintro ⟨e,i,s⟩
    let g (a) := Classical.choose (onto (e a))
    have p (a) : f (g a) = e a := Classical.choose_spec (onto (e a))
    refine ⟨g,?_,?_⟩
    · intro a b h
      apply i
      rw [← p,← p,h]
    · intro x
      obtain ⟨a,h⟩ := s (f x)
      exact ⟨a,inj ((p a).trans h)⟩

end Size

section Strata

variable {X Y X' Y' : Type}

/-- The dimension-r test for an image over the ternary field. -/
def Rank (f : X → Y) (r : Nat) : Prop :=
  Size {y : Y // ∃ x, f x = y} (3^r)

theorem rank_iff (f : X → Y) (g : X' → Y') (p : X → X') (q : Y → Y')
    (ps : Function.Surjective p) (qi : Function.Injective q)
    (comm : ∀ x, q (f x) = g (p x)) (r : Nat) : Rank f r ↔ Rank g r := by
  let map : {y : Y // ∃ x, f x = y} → {y : Y' // ∃ x, g x = y} :=
    fun y => ⟨q y.val,by
      obtain ⟨x,h⟩ := y.property
      exact ⟨p x,(comm x).symm.trans (congrArg q h)⟩⟩
  apply size_iff map
  · intro a b h
    exact Subtype.ext (qi (congrArg Subtype.val h))
  · rintro ⟨_,x',rfl⟩
    obtain ⟨x,rfl⟩ := ps x'
    exact ⟨⟨f x,x,rfl⟩,Subtype.ext (comm x)⟩

/-- Count linear forms of rank r with one prescribed grid reading. -/
def Fiber (E : Vec V → Vec G) (w : Vec G) (f : Vec V → X → Y) (r : Nat) :=
  {u : Vec V // E u = w ∧ Rank (f u) r}

/-- Necessity for arbitrary graded intertwiners in two successive
degrees. There is no assumption that they arise from a site map. -/
theorem counts_iff (E : Vec V → Vec G) (w : Vec G) (L : Vec V → Vec V)
    (li : Function.Injective L) (ls : Function.Surjective L) (fix : ∀ u, E (L u) = E u)
    (f : Vec V → X → Y) (g : Vec V → X' → Y') (p : X → X') (q : Y → Y')
    (ps : Function.Surjective p) (qi : Function.Injective q)
    (comm : ∀ u x, q (f u x) = g (L u) (p x)) (r k : Nat) :
    Size (Fiber E w f r) k ↔ Size (Fiber E w g r) k := by
  have test (u) := rank_iff (f u) (g (L u)) p q ps qi (comm u) r
  let map : Fiber E w f r → Fiber E w g r := fun u =>
    ⟨L u.val,(fix u.val).trans u.property.1,(test u.val).mp u.property.2⟩
  apply size_iff map
  · intro a b h
    exact Subtype.ext (li (congrArg Subtype.val h))
  · rintro ⟨v,hv,h⟩
    obtain ⟨u,rfl⟩ := ls v
    exact ⟨⟨u,(fix u).symm.trans hv,(test u).mpr h⟩,rfl⟩

end Strata
end WittCarryAtlas.RR37
