import WittCarryAtlas.RR21

/-! RR30. Minimal homogeneous generators from the degreewise quotients
by linear multiples. Work with representatives in ternary spaces. -/
namespace WittCarryAtlas.RR30

open RR21

variable {M : Nat → Type} {X : Type}

/-- E gives parent equations, K the preimage of a restriction kernel.
The indices X give the degree-one operators, including homogenization. -/
structure Model (M : Nat → Type) (X : Type) where
  E : ∀ d, Space (M d)
  K : ∀ d, Space (M d)
  incl : ∀ d x, (E d).mem x → (K d).mem x
  mul : ∀ d, X → Vec (M d) → Vec (M (d+1))
  linear : ∀ d i u v, mul d i (sub u v) = sub (mul d i u) (mul d i v)
  stableE : ∀ d i u, (E d).mem u → (E (d+1)).mem (mul d i u)
  stableK : ∀ d i u, (K d).mem u → (K (d+1)).mem (mul d i u)

abbrev Family (M : Nat → Type) := ∀ d, Vec (M d) → Prop

namespace Model
variable (m : Model M X) (G : Family M)

/-- Generate an ideal by repeated multiplication and ternary span. -/
inductive Generated : Family M where
  | eqn (d u) : (m.E d).mem u → Generated d u
  | seed (d u) : G d u → Generated d u
  | diff (d u v) : Generated d u → Generated d v → Generated d (sub u v)
  | step (d i u) : Generated d u → Generated (d+1) (m.mul d i u)

/-- Span in each degree, allowing all linear multiples of the preceding
kernel piece for free. At degree zero only the first three rules apply. -/
inductive Local : Family M where
  | eqn (d u) : (m.E d).mem u → Local d u
  | seed (d u) : G d u → Local d u
  | diff (d u v) : Local d u → Local d v → Local d (sub u v)
  | prev (d i u) : (m.K d).mem u → Local (d+1) (m.mul d i u)

def Generates : Prop := ∀ d u, m.Generated G d u ↔ (m.K d).mem u

def Spans : Prop := ∀ d u, m.Local G d u ↔ (m.K d).mem u

/-- Each degree can be tested without knowing how the previous kernel
piece was generated. -/
theorem criterion : m.Generates G ↔ m.Spans G := by
  constructor
  · intro h d u
    constructor
    · intro a
      induction a with
      | eqn => exact m.incl _ _ ‹_›
      | seed d u g => exact (h d u).mp (.seed d u g)
      | diff d _ _ _ _ l r => exact (m.K d).closed l r
      | prev => exact m.stableK _ _ _ ‹_›
    · intro k
      have a := (h d u).mpr k
      clear k
      induction a with
      | eqn => exact .eqn _ _ ‹_›
      | seed => exact .seed _ _ ‹_›
      | diff _ _ _ _ _ l r => exact .diff _ _ _ l r
      | step d i v g _ => exact .prev d i v ((h d v).mp g)
  · intro h d u
    constructor
    · intro a
      induction a with
      | eqn => exact m.incl _ _ ‹_›
      | seed d u g => exact (h d u).mp (.seed d u g)
      | diff d _ _ _ _ l r => exact (m.K d).closed l r
      | step _ _ _ _ k => exact m.stableK _ _ _ k
    · induction d using Nat.strongRecOn with
      | ind d ih =>
        intro k
        have a := (h d u).mpr k
        clear k
        induction a with
        | eqn => exact .eqn _ _ ‹_›
        | seed => exact .seed _ _ ‹_›
        | diff _ _ _ _ _ l r => exact .diff _ _ _ (l ih) (r ih)
        | prev d i v q => exact .step d i v (ih d (by omega) v q)

def withoutSeed (d : Nat) (u : Vec (M d)) : Family M :=
  fun n v => G n v ∧ (⟨n,v⟩ : Sigma (fun k => Vec (M k))) ≠ ⟨d,u⟩

def Minimal : Prop :=
  m.Generates G ∧ ∀ d u, G d u → ¬ m.Generates (withoutSeed G d u)

def Independent : Prop :=
  ∀ d u, G d u → ¬ m.Local (withoutSeed G d u) d u

private theorem transport {H : Family M} (h : ∀ n v, G n v → m.Local H n v)
    {n v} (a : m.Local G n v) : m.Local H n v := by
  induction a with
  | eqn => exact .eqn _ _ ‹_›
  | seed => exact h _ _ ‹_›
  | diff _ _ _ _ _ l r => exact .diff _ _ _ l r
  | prev => exact .prev _ _ _ ‹_›

/-- For a generating family an element can be deleted precisely when
its residue is in the span of the other residues of that degree. -/
theorem redundant (gen : m.Generates G) (d : Nat) (u : Vec (M d)) (gu : G d u) :
    m.Generates (withoutSeed G d u) ↔ m.Local (withoutSeed G d u) d u := by
  have s := (m.criterion G).mp gen
  rw [criterion]
  constructor
  · intro h
    exact (h d u).mpr ((s d u).mp (.seed d u gu))
  · intro hu n v
    constructor
    · intro a
      exact (s n v).mp (m.transport _ (fun k w b => .seed k w b.1) a)
    · intro k
      refine m.transport G ?_ ((s n v).mpr k)
      intro j w g
      by_cases e : (⟨j,w⟩ : Sigma (fun i => Vec (M i))) = ⟨d,u⟩
      · cases e
        exact hu
      · exact .seed j w ⟨g,e⟩

/-- Homogeneous minimal generation is equivalent to choosing bases
modulo the parent equations and all degree-one multiples. -/
theorem minimal_iff : m.Minimal G ↔ m.Spans G ∧ m.Independent G := by
  constructor
  · rintro ⟨gen,h⟩
    exact ⟨(m.criterion G).mp gen,
      fun d u gu a => h d u gu ((m.redundant G gen d u gu).mpr a)⟩
  · rintro ⟨s,h⟩
    have gen := (m.criterion G).mpr s
    exact ⟨gen, fun d u gu a => h d u gu ((m.redundant G gen d u gu).mp a)⟩

end Model
end WittCarryAtlas.RR30
