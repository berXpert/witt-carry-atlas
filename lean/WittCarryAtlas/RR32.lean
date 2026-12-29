import WittCarryAtlas.RR21

/-! RR32. In one degree, K consists of joint grid readings, L of separate
grid readings and C of child polynomial readings on the selected sites. -/
namespace WittCarryAtlas.RR32

open RR21

variable {M : Type} (D I : Space M)

/-- Classes of readings in D modulo the equations in I. -/
def rel : Setoid (Subtype D.mem) where
  r x y := I.mem (sub x.val y.val)
  iseqv := by
    constructor
    · exact fun x => (congruence I).iseqv.1 x.val
    · exact fun h => (congruence I).iseqv.2 h
    · exact fun h k => (congruence I).iseqv.3 h k

abbrev Classes := Quotient (rel D I)
abbrev mk := Quotient.mk (rel D I)

theorem eq_iff (x y : Subtype D.mem) :
    mk D I x = mk D I y ↔ I.mem (sub x.val y.val) :=
  ⟨Quotient.exact, Quotient.sound (s := rel D I)⟩

private theorem minus_zero (x : Vec M) : sub x zero = x := by
  funext i
  exact (by decide : ∀ a : Fin 3, a-0=a) (x i)

variable (C L K : Space M) (kc : ∀ x, K.mem x → C.mem x)

/-- Inclusion of the child kernel into the obstruction space. -/
def realize : Classes (meet C L) K → Classes L K :=
  Quotient.lift (fun x => mk L K ⟨x.val,x.property.2⟩) (by
    intro x y h
    exact (eq_iff L K _ _).mpr h)

theorem realize_injective : Function.Injective (realize C L K) := by
  intro p q
  refine Quotient.inductionOn₂ p q ?_
  intro x y h
  exact (eq_iff _ _ x y).mpr ((eq_iff L K _ _).mp h)

abbrev Coker := Classes L (meet C L)

/-- Quotient by realizable obstructions. -/
def project : Classes L K → Coker C L :=
  Quotient.lift (mk L (meet C L)) (by
    intro x y h
    exact (eq_iff _ _ _ _).mpr ⟨kc _ h,L.closed x.property y.property⟩)

theorem project_onto : Function.Surjective (project C L K kc) := by
  intro q
  refine Quotient.inductionOn q ?_
  intro x
  exact ⟨mk _ _ x,rfl⟩

theorem fiber (x y : Subtype L.mem) :
    project C L K kc (mk L K x) = project C L K kc (mk L K y) ↔
      C.mem (sub x.val y.val) := by
  exact (eq_iff _ (meet C L) x y).trans
    ⟨fun h => h.1, fun h => ⟨h,L.closed x.property y.property⟩⟩

theorem kernel (q : Classes L K) :
    project C L K kc q = mk L (meet C L) ⟨zero,L.origin⟩ ↔
      ∃ p, realize C L K p = q := by
  constructor
  · refine Quotient.inductionOn q ?_
    intro x h
    have hx : C.mem (sub x.val zero) := (fiber C L K kc x ⟨zero,L.origin⟩).mp h
    rw [minus_zero] at hx
    exact ⟨mk (meet C L) K ⟨x.val,hx,x.property⟩,rfl⟩
  · rintro ⟨p,rfl⟩
    refine Quotient.inductionOn p ?_
    intro x
    apply (fiber C L K kc ⟨x.val,x.property.2⟩ ⟨zero,L.origin⟩).mpr
    rw [minus_zero]
    exact x.property.1

include kc in
theorem onto_iff :
    Function.Surjective (realize C L K) ↔ ∀ x, L.mem x → C.mem x := by
  constructor
  · intro h x hx
    have g := (kernel C L K kc _).mpr (h (mk L K ⟨x,hx⟩))
    have e : C.mem (sub x zero) := (fiber C L K kc ⟨x,hx⟩ ⟨zero,L.origin⟩).mp g
    rwa [minus_zero] at e
  · intro h q
    refine Quotient.inductionOn q ?_
    intro x
    exact ⟨mk (meet C L) K ⟨x.val,h x.val x.property,x.property⟩,rfl⟩

/-- The cokernel is represented inside all readings modulo child readings. -/
def ambient : Coker C L → Q C :=
  Quotient.lift (fun x => cls C x.val) (by
    intro x y h
    exact (equal C x.val y.val).mpr ((show (meet C L).mem _ from h).1))

theorem ambient_injective : Function.Injective (ambient C L) := by
  intro p q
  refine Quotient.inductionOn₂ p q ?_
  intro x y h
  exact (eq_iff L (meet C L) x y).mpr
    ⟨(equal C x.val y.val).mp h,L.closed x.property y.property⟩

theorem ambient_range (v : Vec M) :
    (∃ p, ambient C L p = cls C v) ↔ (join L C).mem v := by
  constructor
  · rintro ⟨p,h⟩
    revert h
    refine Quotient.inductionOn p ?_
    intro x h
    refine ⟨x.val,sub x.val v,x.property,(equal C _ _).mp h,?_⟩
    funext i
    exact (by decide : ∀ a b : Fin 3, b=a-(a-b)) (x.val i) (v i)
  · rintro ⟨x,y,hx,hy,rfl⟩
    refine ⟨mk L (meet C L) ⟨x,hx⟩,(equal C x _).mpr ?_⟩
    have e : sub x (sub x y) = y := by
      funext i
      exact (by decide : ∀ a b : Fin 3, a-(a-b)=b) (x i) (y i)
    rwa [e]

end WittCarryAtlas.RR32
