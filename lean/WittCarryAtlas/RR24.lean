import WittCarryAtlas.RR22

/-! RR24. Compare two compatibility quotients on the same grid.
In each degree, pass from either residual ideal to their sum. -/
namespace WittCarryAtlas.RR24

open RR21
open RR22 (minus)

variable {M : Type}

private theorem right_zero (x : Vec M) : sub x zero = x := by
  funext i
  exact (by decide : ∀ a : Fin 3, a - 0 = a) (x i)

private theorem commute (A B : Space M) (x : Vec M) :
    (join A B).mem x ↔ (join B A).mem x := by
  have rev (U V : Space M) : (join U V).mem x → (join V U).mem x := by
    rintro ⟨u,v,hu,hv,rfl⟩
    refine ⟨_, _, V.closed V.origin hv, U.closed U.origin hu, ?_⟩
    funext i
    exact (by decide : ∀ a b : Fin 3, a-b = (0-b)-(0-a)) (u i) (v i)
  exact ⟨rev A B, rev B A⟩

private theorem regroup (I A B : Space M) (x : Vec M) :
    (join I (join A B)).mem x ↔ (join (join I A) B).mem x := by
  have eqn (i a b : Vec M) : sub i (sub a b) = sub (sub i a) (sub zero b) := by
    funext j
    exact (by decide : ∀ a b c : Fin 3, a-(b-c) = (a-b)-(0-c)) (i j) (a j) (b j)
  constructor
  · rintro ⟨i,_,hi,⟨a,b,ha,hb,rfl⟩,rfl⟩
    exact ⟨_, _, ⟨i,a,hi,ha,rfl⟩, B.closed B.origin hb, eqn i a b⟩
  · rintro ⟨_,b,⟨i,a,hi,ha,rfl⟩,hb,rfl⟩
    refine ⟨i,_,hi,⟨a,_,ha,B.closed B.origin hb,rfl⟩,?_⟩
    funext j
    exact (by decide : ∀ a b c : Fin 3, (a-b)-c = a-(b-(0-c))) (i j) (a j) (b j)

variable (I J₀ J₁ : Space M)

abbrev common := join I (join J₀ J₁)

def residual (side : Bool) := if side then J₁ else J₀

variable (side : Bool)

/-- Either presentation of the same common vanishing space. -/
theorem presentation (x : Vec M) :
    (common I J₀ J₁).mem x ↔
    (join (join I (residual J₀ J₁ side)) (residual J₀ J₁ (!side))).mem x := by
  cases side
  · exact regroup I J₀ J₁ x
  · apply Iff.trans _ (regroup I J₁ J₀ x)
    constructor
    · rintro ⟨i,t,hi,ht,rfl⟩
      exact ⟨i,t,hi,(commute J₀ J₁ t).mp ht,rfl⟩
    · rintro ⟨i,t,hi,ht,rfl⟩
      exact ⟨i,t,hi,(commute J₀ J₁ t).mpr ht,rfl⟩

abbrev source := join I (residual J₀ J₁ side)

def project : Q (source I J₀ J₁ side) → Q (common I J₀ J₁) :=
  Quotient.lift (cls (common I J₀ J₁)) (by
    intro x y h
    apply (equal _ x y).mpr
    apply (presentation I J₀ J₁ side _).mpr
    exact ⟨_,_,h,(residual J₀ J₁ (!side)).origin,(right_zero _).symm⟩)

theorem surjective : Function.Surjective (project I J₀ J₁ side) := by
  intro q
  refine Quotient.inductionOn q ?_
  intro x
  exact ⟨cls _ x,rfl⟩

theorem preserves_sub (p q : Q (source I J₀ J₁ side)) :
    project I J₀ J₁ side (minus _ p q) =
    minus _ (project I J₀ J₁ side p) (project I J₀ J₁ side q) := by
  refine Quotient.inductionOn₂ p q ?_
  intro x y
  rfl

/-- The lost classes are exactly the images of the other residual equations. -/
theorem kernel (p : Q (source I J₀ J₁ side)) :
    project I J₀ J₁ side p = cls (common I J₀ J₁) zero ↔
    ∃ t, (residual J₀ J₁ (!side)).mem t ∧ cls (source I J₀ J₁ side) t = p := by
  constructor
  · refine Quotient.inductionOn p ?_
    intro x h
    have hx := (equal (common I J₀ J₁) x zero).mp h
    rw [right_zero] at hx
    obtain ⟨u,v,hu,hv,rfl⟩ := (presentation I J₀ J₁ side x).mp hx
    refine ⟨_, (residual J₀ J₁ (!side)).closed (residual J₀ J₁ (!side)).origin hv, ?_⟩
    apply Eq.symm
    apply (equal _ _ _).mpr
    have e : sub (sub u v) (sub zero v) = u := by
      funext j
      exact (by decide : ∀ a b : Fin 3, (a-b)-(0-b) = a) (u j) (v j)
    rwa [e]
  · rintro ⟨t,ht,rfl⟩
    apply (equal (common I J₀ J₁) t zero).mpr
    rw [right_zero]
    apply (presentation I J₀ J₁ side t).mpr
    refine ⟨_,_,(source I J₀ J₁ side).origin,
      (residual J₀ J₁ (!side)).closed (residual J₀ J₁ (!side)).origin ht,?_⟩
    funext j
    exact (by decide : ∀ a : Fin 3, a = 0-(0-a)) (t j)

end WittCarryAtlas.RR24
