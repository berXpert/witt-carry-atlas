import WittCarryAtlas.RR21

/-! RR22. Split the monomials of a fixed homogeneous degree according
to whether they involve an extra coordinate. Project by setting it to
zero. The residual vanishing condition ignores the extra terms. -/
namespace WittCarryAtlas.RR22

open RR21

variable {M N : Type}

def project (x : Vec (Sum M N)) : Vec M := fun i => x (.inl i)

def extend (x : Vec M) : Vec (Sum M N)
  | .inl i => x i
  | .inr _ => 0

def residual (J : Space M) : Space (Sum M N) where
  mem x := J.mem (project x)
  origin := J.origin
  closed := fun h k => J.closed h k

def minus (S : Space M) : Q S → Q S → Q S :=
  Quotient.lift₂ (fun x y => cls S (sub x y)) (by
    intro x y u v a b
    apply (equal S _ _).mpr
    have e : sub (sub x y) (sub u v) = sub (sub x u) (sub y v) := by
      funext i
      exact (by decide : ∀ a b c d : Fin 3, (a-b)-(c-d) = (a-c)-(b-d))
        (x i) (y i) (u i) (v i)
    rw [e]
    exact S.closed a b)

variable (I J : Space M) (G : Space (Sum M N))

/-- Grid vanishing survives setting the new variable to zero.
Old grid equations also hold on the extended grid. -/
structure Grid where
  restricts : ∀ x, G.mem x → I.mem (project x)
  extendsOld : ∀ x, I.mem x → G.mem (extend x)

variable (h : Grid I G)
include h

/-- Membership in the new ideal sum depends only on the old coefficients. -/
theorem membership (x : Vec (Sum M N)) :
    (join G (residual J)).mem x ↔ (join I J).mem (project x) := by
  constructor
  · rintro ⟨u,v,hu,hv,rfl⟩
    exact ⟨project u, project v, h.restricts u hu, hv, rfl⟩
  · rintro ⟨u,v,hu,hv,eq⟩
    refine ⟨extend u, sub (extend u) x, h.extendsOld u hu, ?_, ?_⟩
    · change J.mem (sub u (project x))
      rw [eq]
      have e : sub u (sub u v) = v := by
        funext i
        exact (by decide : ∀ a b : Fin 3, a-(a-b) = b) (u i) (v i)
      rwa [e]
    · funext i
      exact (by decide : ∀ a b : Fin 3, b = a-(a-b)) (extend u i) (x i)

def down : Q (join G (residual J)) → Q (join I J) :=
  Quotient.lift (fun x => cls (join I J) (project x)) (by
    intro x y e
    exact (equal _ _ _).mpr ((membership I J G h (sub x y)).mp e))

def up : Q (join I J) → Q (join G (residual J)) :=
  Quotient.lift (fun x => cls (join G (residual J)) (extend x)) (by
    intro x y e
    exact (equal _ _ _).mpr ((membership I J G h _).mpr e))

theorem preserves_sub (x y : Q (join G (residual J))) :
    down I J G h (minus _ x y) = minus _ (down I J G h x) (down I J G h y) := by
  refine Quotient.inductionOn₂ x y ?_
  intro a b
  rfl

theorem down_up (x : Q (join I J)) :
    down I J G h (up I J G h x) = x := by
  refine Quotient.inductionOn x ?_
  intro a
  rfl

theorem up_down (x : Q (join G (residual J))) :
    up I J G h (down I J G h x) = x := by
  refine Quotient.inductionOn x ?_
  intro a
  exact (equal _ _ _).mpr ((membership I J G h _).mpr
    ((equal (join I J) (project a) (project a)).mp rfl))

theorem bijective : Function.Injective (down I J G h) ∧
    Function.Surjective (down I J G h) := by
  constructor
  · intro x y e
    exact (up_down I J G h x).symm.trans
      ((congrArg (up I J G h) e).trans (up_down I J G h y))
  · intro x
    exact ⟨up I J G h x, down_up I J G h x⟩

end WittCarryAtlas.RR22
