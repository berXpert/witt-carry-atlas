import WittCarryAtlas.RR22
import WittCarryAtlas.RR32

/-! RR39. Compare compatibility quotients without assuming a zero section.
In each degree M indexes the old monomials and N the remaining monomials. -/
namespace WittCarryAtlas.RR39

open RR21
open RR22 (extend project minus)
open RR32 (Classes mk eq_iff)

variable {M N : Type}

private theorem minus_zero (x : Vec M) : sub x zero = x := by
  funext i
  exact (by decide : ∀ a : Fin 3, a - 0 = a) (x i)

private theorem minus_iff (x y : Vec M) : sub x y = zero ↔ x = y := by
  constructor
  · intro h
    funext i
    exact (by decide : ∀ a b : Fin 3, a - b = 0 → a = b) _ _ (congrFun h i)
  · rintro rfl
    funext i
    exact (by decide : ∀ a : Fin 3, a - a = 0) (x i)

private theorem extend_sub (x y : Vec M) :
    extend (N := N) (sub x y) = sub (extend x) (extend y) := by
  funext i
  cases i <;> rfl

private theorem extend_zero : extend (M := M) (N := N) zero = zero := by
  funext i
  cases i <;> rfl

def tail (f : Vec (Sum M N)) : Vec N := fun j => f (.inr j)

private theorem pure (f : Vec (Sum M N)) (h : tail f = zero) :
    extend (project f) = f := by
  funext i
  cases i with
  | inl => rfl
  | inr j => exact (congrFun h j).symm

variable (C : Space (Sum M N))

/-- Parent coefficients whose pure lift lies in the child equation sum. -/
def contracted : Space M where
  mem x := C.mem (extend x)
  origin := by rw [extend_zero]; exact C.origin
  closed := by
    intro x y hx hy
    rw [extend_sub]
    exact C.closed hx hy

/-- Coefficients of new monomials in child equations, ignoring old terms. -/
def tails : Space N where
  mem y := ∃ f, C.mem f ∧ tail f = y
  origin := ⟨zero,C.origin,rfl⟩
  closed := by
    rintro _ _ ⟨u,hu,rfl⟩ ⟨v,hv,rfl⟩
    exact ⟨_,C.closed hu hv,rfl⟩

variable (G R : Space (Sum M N))

theorem contracted_join (x : Vec M) :
    (contracted (join G R)).mem x ↔ ∃ g r, G.mem g ∧ R.mem r ∧
      tail g = tail r ∧ x = sub (project g) (project r) := by
  constructor
  · rintro ⟨g,r,hg,hr,h⟩
    exact ⟨g,r,hg,hr,(minus_iff _ _).mp (congrArg tail h.symm),congrArg project h⟩
  · rintro ⟨g,r,hg,hr,t,rfl⟩
    exact ⟨g,r,hg,hr,pure (sub g r) ((minus_iff _ _).mpr t)⟩

theorem tails_join (y : Vec N) :
    (tails (join G R)).mem y ↔ (join (tails G) (tails R)).mem y := by
  constructor
  · rintro ⟨_,⟨g,r,hg,hr,rfl⟩,rfl⟩
    exact ⟨_,_,⟨g,hg,rfl⟩,⟨r,hr,rfl⟩,rfl⟩
  · rintro ⟨_,_,⟨g,hg,rfl⟩,⟨r,hr,rfl⟩,rfl⟩
    exact ⟨_,⟨g,r,hg,hr,rfl⟩,rfl⟩

variable (P : Space M)

def includeLoss : Classes (contracted C) P → Q P :=
  Quotient.lift (fun x => cls P x.val) (by
    intro x y h
    exact (equal P _ _).mpr h)

theorem includeLoss_injective : Function.Injective (includeLoss C P) := by
  intro a b
  refine Quotient.inductionOn₂ a b ?_
  intro x y h
  exact (eq_iff _ _ _ _).mpr ((equal P _ _).mp h)

def gain : Q C → Q (tails C) :=
  Quotient.lift (fun f => cls (tails C) (tail f)) (by
    intro x y h
    exact (equal _ _ _).mpr ⟨sub x y,h,rfl⟩)

theorem gain_onto : Function.Surjective (gain C) := by
  intro q
  refine Quotient.inductionOn q ?_
  intro y
  exact ⟨cls C (Sum.elim zero y),rfl⟩

theorem gain_minus (a b : Q C) :
    gain C (minus C a b) = minus (tails C) (gain C a) (gain C b) := by
  refine Quotient.inductionOn₂ a b ?_
  intro x y
  rfl

variable (h : ∀ x, P.mem x → C.mem (extend x))
include h

def liftParent : Q P → Q C :=
  Quotient.lift (fun x => cls C (extend x)) (by
    intro x y he
    apply (equal C _ _).mpr
    rw [← extend_sub]
    exact h _ he)

theorem lift_minus (a b : Q P) :
    liftParent C P h (minus P a b) = minus C (liftParent C P h a) (liftParent C P h b) := by
  refine Quotient.inductionOn₂ a b ?_
  intro x y
  exact congrArg (cls C) (extend_sub x y)

theorem exact_parent (q : Q P) :
    liftParent C P h q = cls C zero ↔ ∃ a, includeLoss C P a = q := by
  constructor
  · refine Quotient.inductionOn q ?_
    intro x hx
    have e := (equal C (extend x) zero).mp hx
    rw [minus_zero] at e
    exact ⟨mk _ _ ⟨x,e⟩,rfl⟩
  · rintro ⟨a,rfl⟩
    refine Quotient.inductionOn a ?_
    intro x
    apply (equal C (extend x.val) zero).mpr
    rw [minus_zero]
    exact x.property

theorem exact_child (q : Q C) :
    gain C q = cls (tails C) zero ↔ ∃ b, liftParent C P h b = q := by
  constructor
  · refine Quotient.inductionOn q ?_
    intro f hf
    have e := (equal (tails C) (tail f) zero).mp hf
    rw [minus_zero] at e
    obtain ⟨r,hr,tr⟩ := e
    refine ⟨cls P (project (sub f r)),Eq.symm ?_⟩
    apply (equal C f (extend (project (sub f r)))).mpr
    rw [pure (sub f r) ((minus_iff _ _).mpr tr.symm)]
    have eq : sub f (sub f r) = r := by
      funext i
      exact (by decide : ∀ a b : Fin 3, a-(a-b)=b) (f i) (r i)
    rwa [eq]
  · rintro ⟨b,rfl⟩
    refine Quotient.inductionOn b ?_
    intro x
    rfl

end WittCarryAtlas.RR39
