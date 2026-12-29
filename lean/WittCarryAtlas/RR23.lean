import WittCarryAtlas.RR22

/-! RR23. Compatibility in a fixed degree after reduction in a and b.
The four blocks index the old coefficients, a, a² and the b terms.
The grid places no conditions on the b terms. -/
namespace WittCarryAtlas.RR23

open RR21
open RR22 (minus)

variable {M N P B : Type}

abbrev Blocks (M N P B : Type) := Sum M (Sum N (Sum P B))

def pack (m : Vec M) (n : Vec N) (p : Vec P) (b : Vec B) :
    Vec (Blocks M N P B) :=
  Sum.elim m (Sum.elim n (Sum.elim p b))

def old (x : Vec (Blocks M N P B)) : Vec M := fun i => x (.inl i)
def lin (x : Vec (Blocks M N P B)) : Vec N := fun i => x (.inr (.inl i))
def sq (x : Vec (Blocks M N P B)) : Vec P := fun i => x (.inr (.inr (.inl i)))
def tailB (x : Vec (Blocks M N P B)) : Vec B := fun i => x (.inr (.inr (.inr i)))

def blocks (U : Space M) (V : Space N) (W : Space P) (L : Space B) :
    Space (Blocks M N P B) where
  mem x := U.mem (old x) ∧ V.mem (lin x) ∧ W.mem (sq x) ∧ L.mem (tailB x)
  origin := ⟨U.origin, V.origin, W.origin, L.origin⟩
  closed h k :=
    ⟨U.closed h.1 k.1, V.closed h.2.1 k.2.1,
     W.closed h.2.2.1 k.2.2.1, L.closed h.2.2.2 k.2.2.2⟩

def allB (B : Type) : Space B where
  mem _ := True
  origin := trivial
  closed _ _ := trivial

variable (I J : Space M) (K L : Space N) (S T : Space P) (H : Space B)

abbrev total := join (blocks I K S (allB B)) (blocks J L T H)

/-- The residual b equations H can be arbitrary. -/
theorem membership (x : Vec (Blocks M N P B)) :
    (total I J K L S T H).mem x ↔
    (join I J).mem (old x) ∧ (join K L).mem (lin x) ∧ (join S T).mem (sq x) := by
  constructor
  · rintro ⟨u,v,⟨i,k,s,_⟩,⟨j,l,t,_⟩,rfl⟩
    exact ⟨⟨old u, old v, i, j, rfl⟩, ⟨lin u, lin v, k, l, rfl⟩,
      ⟨sq u, sq v, s, t, rfl⟩⟩
  · rintro ⟨⟨m,m',i,j,e⟩,⟨n,n',k,l,f⟩,⟨p,p',s,t,g⟩⟩
    refine ⟨pack m n p (tailB x), pack m' n' p' zero,
      ⟨i,k,s,trivial⟩, ⟨j,l,t,H.origin⟩, ?_⟩
    funext a
    rcases a with a | (a | (a | a))
    · exact congrFun e a
    · exact congrFun f a
    · exact congrFun g a
    · exact (by decide : ∀ z : Fin 3, z = z - 0) (tailB x a)

def splitQ : Q (total I J K L S T H) →
    Q (join I J) × Q (join K L) × Q (join S T) :=
  Quotient.lift (fun x =>
    (cls (join I J) (old x), cls (join K L) (lin x), cls (join S T) (sq x))) (by
      intro x y h
      obtain ⟨u,v,w⟩ := (membership I J K L S T H (sub x y)).mp h
      exact Prod.ext ((equal _ _ _).mpr u)
        (Prod.ext ((equal _ _ _).mpr v) ((equal _ _ _).mpr w)))

theorem injective : Function.Injective (splitQ I J K L S T H) := by
  intro a b
  refine Quotient.inductionOn₂ a b ?_
  intro x y e
  apply (equal _ x y).mpr
  apply (membership I J K L S T H _).mpr
  exact ⟨(equal (join I J) (old x) (old y)).mp (congrArg Prod.fst e),
    (equal (join K L) (lin x) (lin y)).mp (congrArg (fun z => z.2.1) e),
    (equal (join S T) (sq x) (sq y)).mp (congrArg (fun z => z.2.2) e)⟩

theorem surjective : Function.Surjective (splitQ I J K L S T H) := by
  rintro ⟨a,b,c⟩
  refine Quotient.inductionOn₂ a b ?_
  intro m n
  refine Quotient.inductionOn c ?_
  intro p
  exact ⟨cls _ (pack m n p zero), rfl⟩

theorem preserves_sub (x y : Q (total I J K L S T H)) :
    let f := splitQ I J K L S T H
    f (minus _ x y) =
      (minus _ (f x).1 (f y).1, minus _ (f x).2.1 (f y).2.1,
       minus _ (f x).2.2 (f y).2.2) := by
  refine Quotient.inductionOn₂ x y ?_
  intro a b
  rfl

end WittCarryAtlas.RR23
