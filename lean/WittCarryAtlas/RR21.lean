import Std

/-! RR21. Exactness for two ternary subspaces, e.g. the degree-d
pieces of two homogeneous ideals in a common monomial basis. -/
namespace WittCarryAtlas.RR21

abbrev Vec (M : Type) := M → Fin 3

variable {M : Type}

def zero : Vec M := fun _ => 0
def sub (x y : Vec M) : Vec M := fun m => x m - y m

private theorem self_sub (x : Vec M) : sub x x = zero := by
  funext m
  exact (by decide : ∀ a : Fin 3, a - a = 0) (x m)

private theorem sub_zero (x : Vec M) : sub x zero = x := by
  funext m
  exact (by decide : ∀ a : Fin 3, a - 0 = a) (x m)

private theorem swap (x y u v : Vec M) :
    sub (sub x y) (sub u v) = sub (sub x u) (sub y v) := by
  funext m
  exact (by decide : ∀ a b c d : Fin 3, (a-b)-(c-d) = (a-c)-(b-d))
    (x m) (y m) (u m) (v m)

structure Space (M : Type) where
  mem : Vec M → Prop
  origin : mem zero
  closed : ∀ {x y}, mem x → mem y → mem (sub x y)

variable (I J : Space M)

def meet : Space M where
  mem x := I.mem x ∧ J.mem x
  origin := ⟨I.origin, J.origin⟩
  closed h k := ⟨I.closed h.1 k.1, J.closed h.2 k.2⟩

/-- Differences give the sum, as the second space is closed under negation. -/
def join : Space M where
  mem x := ∃ u v, I.mem u ∧ J.mem v ∧ x = sub u v
  origin := ⟨zero, zero, I.origin, J.origin, (self_sub _).symm⟩
  closed := by
    rintro x y ⟨u,v,hu,hv,rfl⟩ ⟨p,q,hp,hq,rfl⟩
    exact ⟨_, _, I.closed hu hp, J.closed hv hq, swap u v p q⟩

def congruence : Setoid (Vec M) where
  r x y := I.mem (sub x y)
  iseqv := by
    constructor
    · intro x
      rw [self_sub]
      exact I.origin
    · intro x y h
      have e : sub y x = sub zero (sub x y) := by
        funext m
        exact (by decide : ∀ a b : Fin 3, b-a = 0-(a-b)) (x m) (y m)
      rw [e]
      exact I.closed I.origin h
    · intro x y z h k
      have e : sub x z = sub (sub x y) (sub zero (sub y z)) := by
        funext m
        exact (by decide : ∀ a b c : Fin 3, a-c = (a-b)-(0-(b-c))) (x m) (y m) (z m)
      rw [e]
      exact I.closed h (I.closed I.origin k)

abbrev Q := Quotient (congruence I)
abbrev cls := Quotient.mk (congruence I)

theorem equal (x y : Vec M) : cls I x = cls I y ↔ I.mem (sub x y) :=
  ⟨Quotient.exact, Quotient.sound (s := congruence I)⟩

def diagonal : Q (meet I J) → Q I × Q J :=
  Quotient.lift (fun x => (cls I x, cls J x)) (by
    intro x y h
    change I.mem (sub x y) ∧ J.mem (sub x y) at h
    exact Prod.ext ((equal I x y).mpr h.1) ((equal J x y).mpr h.2))

theorem injective : Function.Injective (diagonal I J) := by
  intro a b
  refine Quotient.inductionOn₂ a b ?_
  intro x y h
  exact (equal (meet I J) x y).mpr
    ⟨(equal I x y).mp (congrArg Prod.fst h), (equal J x y).mp (congrArg Prod.snd h)⟩

def difference (p : Q I × Q J) : Q (join I J) :=
  Quotient.lift₂ (fun x y => cls (join I J) (sub x y)) (by
    intro x y u v h k
    exact (equal (join I J) _ _).mpr ⟨sub x u, sub y v, h, k, swap x y u v⟩) p.1 p.2

theorem surjective : Function.Surjective (difference I J) := by
  intro a
  refine Quotient.inductionOn a ?_
  intro x
  exact ⟨(cls I x, cls J zero), congrArg (cls (join I J)) (sub_zero x)⟩

theorem kernel (p : Q I × Q J) :
    difference I J p = cls (join I J) zero ↔ ∃ z, diagonal I J z = p := by
  constructor
  · obtain ⟨a,b⟩ := p
    refine Quotient.inductionOn₂ a b ?_
    intro x y h
    have h' := (equal (join I J) (sub x y) zero).mp h
    rw [sub_zero] at h'
    obtain ⟨u,v,hu,hv,e⟩ := h'
    have f : sub x u = sub y v := by
      funext m
      exact (by decide : ∀ a b c d : Fin 3, a-b = c-d → a-c = b-d)
        (x m) (y m) (u m) (v m) (congrFun e m)
    have g : ∀ a b : Vec M, sub a (sub a b) = b := by
      intro a b
      funext m
      exact (by decide : ∀ c d : Fin 3, c-(c-d) = d) (a m) (b m)
    refine ⟨cls (meet I J) (sub x u), Eq.symm (Prod.ext ?_ ?_)⟩
    · apply (equal I x (sub x u)).mpr
      rwa [g]
    · apply (equal J y (sub x u)).mpr
      rwa [f,g]
  · rintro ⟨z,rfl⟩
    refine Quotient.inductionOn z ?_
    intro x
    exact congrArg (cls (join I J)) (self_sub x)

end WittCarryAtlas.RR21
