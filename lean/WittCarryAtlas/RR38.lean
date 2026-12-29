import WittCarryAtlas.RR37

/-! RR38. Joint multiplication tests with a fixed grid, homogenizer
and flag of prefixes. The same variable change acts on every probe. -/
namespace WittCarryAtlas.RR38

open RR21 RR37

variable {V G I J X Y X' Y' : Type}

/-- For the paired jet filtration, weight zero is reserved for Z.
The two coordinates at the same offset have equal positive weights. -/
def Cut (weight : V → Nat) (d : Nat) (u : Vec V) : Prop :=
  ∀ i, d < weight i → u i = 0

/-- Each output coordinate only depends on input coefficients from
its own weight or higher. This is the coefficient action on forms. -/
theorem cut_iff (weight : V → Nat) (L : Vec V → Vec V) (hz : L zero = zero) :
    (∀ d u, Cut weight d u → Cut weight d (L u)) ↔
    (∀ i u, (∀ j, weight i ≤ weight j → u j = 0) → L u i = 0) := by
  constructor
  · intro h i u hu
    by_cases hi : weight i = 0
    · have z : u = zero := funext fun j => hu j (by omega)
      rw [z,hz]
      rfl
    · apply h (weight i - 1) u _ i (by omega)
      exact fun j hj => hu j (by omega)
  · intro h d u hu i hi
    apply h i u
    exact fun j hj => hu j (by omega)

structure Filtered (E : Vec V → Vec G) (weight : V → Nat) (Z : Vec V)
    (L : Vec V → Vec V) : Prop where
  inj : Function.Injective L
  onto : Function.Surjective L
  linear : ∀ x y, L (sub x y) = sub (L x) (L y)
  fixes : L Z = Z
  grid : ∀ u, E (L u) = E u
  cuts : ∀ d u, Cut weight d (L u) ↔ Cut weight d u

variable {E : Vec V → Vec G} {weight : V → Nat} {Z : Vec V} {L : Vec V → Vec V}

/-- A forward and reverse prefix check with explicit inverses. -/
theorem certificate (R : Vec V → Vec V)
    (left : ∀ u, R (L u) = u) (right : ∀ u, L (R u) = u)
    (linear : ∀ x y, L (sub x y) = sub (L x) (L y)) (fixes : L Z = Z)
    (ev : ∀ a b, E (sub a b) = sub (E a) (E b))
    (grid : ∀ u, E (sub (L u) u) = zero)
    (fwd : ∀ d u, Cut weight d u → Cut weight d (L u))
    (rev : ∀ d u, Cut weight d u → Cut weight d (R u)) :
    Filtered E weight Z L := by
  refine ⟨fun a b h => (left a).symm.trans ((congrArg R h).trans (left b)),
    fun u => ⟨R u,right u⟩,linear,fixes,(pointwise_iff E ev L).mpr grid,?_⟩
  intro d u
  refine ⟨?_,fwd d u⟩
  intro h
  have e := rev d (L u) h
  rw [left] at e
  exact e

/-- A linear combination of the same marked variables and Z. -/
inductive Probe (I : Type)
  | z
  | var (i : I)
  | diff (a b : Probe I)

def Probe.eval (z : Vec V) (m : I → Vec V) : Probe I → Vec V
  | .z => z
  | .var i => m i
  | .diff a b => sub (a.eval z m) (b.eval z m)

theorem Probe.transport (c : Filtered E weight Z L) (m : I → Vec V) (a : Probe I) :
    L (a.eval Z m) = a.eval Z (L ∘ m) := by
  induction a with
  | z => exact c.fixes
  | var i => rfl
  | diff a b h k => rw [eval,c.linear,h,k,eval]

/-- A tuple with prescribed grid readings, cutoffs and joint ranks. -/
def Marked (E : Vec V → Vec G) (weight : V → Nat) (Z : Vec V)
    (d : I → Nat) (w : I → Vec G) (a : J → Probe I)
    (f : Vec V → X → Y) (r : J → Nat) :=
  {m : I → Vec V // (∀ i, Cut weight (d i) (m i) ∧ E (m i) = w i) ∧
                    (∀ j, Rank (f ((a j).eval Z m)) (r j))}

/-- An arbitrary graded intertwiner preserves joint rank counts in
the marked fibers, even if there is no map between selected sites. -/
theorem marked_counts_iff (c : Filtered E weight Z L)
    (d : I → Nat) (w : I → Vec G) (a : J → Probe I)
    (f : Vec V → X → Y) (g : Vec V → X' → Y') (p : X → X') (q : Y → Y')
    (ps : Function.Surjective p) (qi : Function.Injective q)
    (comm : ∀ u x, q (f u x) = g (L u) (p x)) (r : J → Nat) (k : Nat) :
    Size (Marked E weight Z d w a f r) k ↔ Size (Marked E weight Z d w a g r) k := by
  have test (m : I → Vec V) (j : J) :
      Rank (f ((a j).eval Z m)) (r j) ↔ Rank (g ((a j).eval Z (L ∘ m))) (r j) := by
    rw [← Probe.transport c]
    exact rank_iff _ _ p q ps qi (comm _) _
  let map : Marked E weight Z d w a f r → Marked E weight Z d w a g r := fun m =>
    ⟨L ∘ m.val, fun i => ⟨(c.cuts _ _).mpr (m.property.1 i).1,
      (c.grid _).trans (m.property.1 i).2⟩, fun j => (test _ j).mp (m.property.2 j)⟩
  apply size_iff map
  · intro u v h
    exact Subtype.ext (funext fun i => c.inj (congrFun (congrArg Subtype.val h) i))
  · intro v
    let u (i) := Classical.choose (c.onto (v.val i))
    have e : L ∘ u = v.val := funext fun i => Classical.choose_spec (c.onto (v.val i))
    refine ⟨⟨u,?_,?_⟩,Subtype.ext e⟩
    · intro i
      have h := v.property.1 i
      rw [← e] at h
      exact ⟨(c.cuts _ _).mp h.1, (c.grid _).symm.trans h.2⟩
    · intro j
      apply (test _ j).mpr
      rw [e]
      exact v.property.2 j

/-- The three marked variables have grid readings x, U45 and U0.
Weight 1 is the first pair and weight 21 the last pair. -/
inductive Label
  | x
  | t
  | y

def cuts : Label → Nat
  | .x => 1
  | _ => 21

def readings (x t y : Vec G) : Label → Vec G
  | .x => x
  | .t => t
  | .y => y

/-- Addition written using only differences. -/
def plus (a b : Probe I) : Probe I := .diff a (.diff (.diff a a) b)

theorem plus_eval (a b : Probe I) (m : I → Vec V) (z : Vec V) (i : V) :
    (plus a b).eval z m i = a.eval z m i + b.eval z m i := by
  exact (by decide : ∀ u v : Fin 3, u-((u-u)-v) = u+v) _ _

def tests : Fin 4 → Probe Label
  | 0 => plus (.var .x) .z
  | 1 => .var .t
  | 2 => .var .y
  | _ => plus (plus (.var .y) (.var .x)) (.var .t)

def ranks : Fin 4 → Nat
  | 0 => 3
  | 1 => 1
  | _ => 2

/-- Count the triples (X,T,Y) with the prescribed readings and weights
where X+Z, T, Y and Y+X+T have ranks 3, 1, 2 and 2 respectively. -/
theorem slope_counts_iff (c : Filtered E weight Z L) (x t y : Vec G)
    (f : Vec V → X → Y) (g : Vec V → X' → Y') (p : X → X') (q : Y → Y')
    (ps : Function.Surjective p) (qi : Function.Injective q)
    (comm : ∀ u a, q (f u a) = g (L u) (p a)) (k : Nat) :
    Size (Marked E weight Z cuts (readings x t y) tests f ranks) k ↔
    Size (Marked E weight Z cuts (readings x t y) tests g ranks) k :=
  marked_counts_iff c cuts (readings x t y) tests f g p q ps qi comm ranks k

end WittCarryAtlas.RR38
