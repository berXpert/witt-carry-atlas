import WittCarryAtlas.RR21

/-! RR31. Three slice equations and the obstruction to a common grid equation. -/
namespace WittCarryAtlas.RR31

open RR21

variable {P : Type}
abbrev Tuple (P : Type) := Vec (Fin 3 × P)

variable (S : Fin 3 → P → Prop) (L M N : Space P)

/-- P indexes parent sites. S i selects the parents seen in slice i. -/
def matchesOn (y : Tuple P) (r : Fin 3 → Vec P) : Prop :=
  ∀ i p, S i p → y (i,p) = r i p

def separate : Space (Fin 3 × P) where
  mem y := ∃ r, (∀ i, L.mem (r i)) ∧ matchesOn S y r
  origin := ⟨fun _ => zero,fun _ => L.origin,fun _ _ _ => rfl⟩
  closed := by
    rintro x y ⟨r,hr,e⟩ ⟨s,hs,f⟩
    refine ⟨fun i => sub (r i) (s i), fun i => L.closed (hr i) (hs i), ?_⟩
    intro i p h
    change x (i,p) - y (i,p) = r i p - s i p
    rw [e i p h, f i p h]

def poly (u v w : Vec P) (i : Fin 3) : Vec P :=
  fun p => u p + i * v p + i * i * w p

/-- Use L, M, N for parent grid readings in degrees d, d-1, d-2. -/
def joint : Space (Fin 3 × P) where
  mem y := ∃ u v w, L.mem u ∧ M.mem v ∧ N.mem w ∧ matchesOn S y (poly u v w)
  origin := by
    refine ⟨zero,zero,zero,L.origin,M.origin,N.origin,?_⟩
    intro i p _
    exact (by decide : ∀ a : Fin 3, 0 = 0 + a * 0 + a * a * 0) i
  closed := by
    rintro x y ⟨u,v,w,hu,hv,hw,e⟩ ⟨a,b,c,ha,hb,hc,f⟩
    refine ⟨_,_,_,L.closed hu ha,M.closed hv hb,N.closed hw hc,?_⟩
    intro i p h
    change x (i,p) - y (i,p) = _
    rw [e i p h, f i p h]
    have dist : ∀ a b c d t : Fin 3, (a+t*b)-(c+t*d) = (a-c)+t*(b-d) := by decide
    unfold poly sub
    rw [dist,dist]

def slope (r : Fin 3 → Vec P) := sub (r 2) (r 1)
def curve (r : Fin 3 → Vec P) := sub (sub (r 1) (r 0)) (slope r)

theorem interpolate (r : Fin 3 → Vec P) (i : Fin 3) :
    poly (r 0) (slope r) (curve r) i = r i := by
  funext p
  have h : ∀ a b c t : Fin 3, a + t*(c-b) + t*t*((b-a)-(c-b)) =
      if t = 0 then a else if t = 1 then b else c := by decide
  unfold poly curve slope sub
  rw [h]
  rcases (by decide : ∀ j : Fin 3, j = 0 ∨ j = 1 ∨ j = 2) i with e|e|e <;>
    subst i <;> rfl

private theorem values (u v w : Vec P) (hu : L.mem u) (hv : L.mem v)
    (hw : L.mem w) (i : Fin 3) : L.mem (poly u v w i) := by
  rcases (by decide : ∀ j : Fin 3, j = 0 ∨ j = 1 ∨ j = 2) i with e|e|e
  · have f : poly u v w i = u := by
      subst i
      funext p
      exact (by decide : ∀ a b c : Fin 3, a + 0*b + 0*0*c = a) (u p) (v p) (w p)
    rwa [f]
  · have f : poly u v w i = sub (sub u (sub zero v)) (sub zero w) := by
      subst i
      funext p
      exact (by decide : ∀ a b c : Fin 3, a + 1*b + 1*1*c = a-(0-b)-(0-c)) (u p) (v p) (w p)
    rw [f]
    exact L.closed (L.closed hu (L.closed L.origin hv)) (L.closed L.origin hw)
  · have f : poly u v w i = sub (sub u v) (sub zero w) := by
      subst i
      funext p
      exact (by decide : ∀ a b c : Fin 3, a + 2*b + 2*2*c = a-b-(0-c)) (u p) (v p) (w p)
    rw [f]
    exact L.closed (L.closed hu hv) (L.closed L.origin hw)

/-- Gluing requires a choice of extensions whose first and second
interpolation coefficients satisfy the smaller degree bounds. -/
theorem glue (ml : ∀ v, M.mem v → L.mem v) (nl : ∀ w, N.mem w → L.mem w)
    (y : Tuple P) :
    (joint S L M N).mem y ↔ ∃ r, (∀ i, L.mem (r i)) ∧ matchesOn S y r ∧
      M.mem (slope r) ∧ N.mem (curve r) := by
  constructor
  · rintro ⟨u,v,w,hu,hv,hw,e⟩
    refine ⟨poly u v w,values L u v w hu (ml _ hv) (nl _ hw),e,?_,?_⟩
    · have f : slope (poly u v w) = v := by
        funext p
        exact (by decide : ∀ a b c : Fin 3,
          (a+2*b+2*2*c)-(a+1*b+1*1*c) = b) (u p) (v p) (w p)
      rwa [f]
    · have f : curve (poly u v w) = w := by
        funext p
        exact (by decide : ∀ a b c : Fin 3,
          (a+1*b+1*1*c)-(a+0*b+0*0*c)-((a+2*b+2*2*c)-(a+1*b+1*1*c)) = c)
            (u p) (v p) (w p)
      rwa [f]
  · rintro ⟨r,hr,e,hs,hc⟩
    refine ⟨_,_,_,hr 0,hs,hc,?_⟩
    intro i p h
    rw [interpolate]
    exact e i p h

/-- For interpolation of local degree-d witnesses in total degree d+1,
the slope bound is automatic. General degree-(d+1) agreement instead
uses the larger constant space and the full criterion above. -/
theorem one_more (nl : ∀ w, N.mem w → L.mem w) (y : Tuple P) :
    (joint S L L N).mem y ↔
      ∃ r, (∀ i, L.mem (r i)) ∧ matchesOn S y r ∧ N.mem (curve r) := by
  rw [glue S L L N (fun _ h => h) nl]
  constructor
  · rintro ⟨r,h,e,_,c⟩
    exact ⟨r,h,e,c⟩
  · rintro ⟨r,h,e,c⟩
    exact ⟨r,h,e,L.closed (h 2) (h 1),c⟩

/-- All separate witnesses glue with two extra degrees. -/
theorem two_more (y : Tuple P) :
    (joint S L L L).mem y ↔ (separate S L).mem y := by
  rw [one_more S L L (fun _ h => h)]
  constructor
  · rintro ⟨r,h,e,_⟩
    exact ⟨r,h,e⟩
  · rintro ⟨r,h,e⟩
    exact ⟨r,h,e,L.closed (L.closed (h 1) (h 0)) (L.closed (h 2) (h 1))⟩

private theorem vanishes {A : Type} (B : Space A) (x : Vec A) :
    cls B x = cls B zero ↔ B.mem x := by
  have e : sub x zero = x := by
    funext i
    exact (by decide : ∀ t : Fin 3, t-0 = t) (x i)
  rw [equal,e]

variable (ml : ∀ v, M.mem v → L.mem v) (nl : ∀ w, N.mem w → L.mem w)

/-- Pass from a joint class to its three independent slice classes. -/
def split : Q (joint S L M N) → Q (separate S L) :=
  Quotient.lift (cls _) (by
    intro x y h
    obtain ⟨r,h,e,_⟩ := (glue S L M N ml nl _).mp h
    exact (equal _ _ _).mpr ⟨r,h,e⟩)

abbrev Obstruction :=
  {q : Q (joint S L M N) // split S L M N ml nl q = cls _ zero}

def obstruction (y : Tuple P) (h : (separate S L).mem y) : Obstruction S L M N ml nl :=
  ⟨cls _ y,(vanishes (separate S L) y).mpr h⟩

theorem survives (y : Tuple P) (h : (separate S L).mem y) :
    obstruction S L M N ml nl y h ≠
      obstruction S L M N ml nl zero (separate S L).origin ↔
    ¬ (joint S L M N).mem y := by
  rw [Ne,Subtype.ext_iff]
  exact not_congr (vanishes _ _)

variable {A : Type} (E : Space A) (read : Vec A → Tuple P)
    (linear : ∀ x y, read (sub x y) = sub (read x) (read y))
    (descend : ∀ x, E.mem x → (joint S L M N).mem (read x))

/-- Evaluate a parent class jointly on all chosen sites. -/
def liftParent : Q E → Q (joint S L M N) :=
  Quotient.lift (fun x => cls _ (read x)) (by
    intro x y h
    apply (equal _ _ _).mpr
    rw [← linear]
    exact descend _ h)

/-- Restrict the parent map to the intersection of the three kernels. -/
def induced (q : {x : Q E //
    split S L M N ml nl (liftParent S L M N E read linear descend x) = cls _ zero}) :
    Obstruction S L M N ml nl :=
  ⟨liftParent S L M N E read linear descend q.val,q.property⟩

theorem induced_injective (reflects : ∀ x, (joint S L M N).mem (read x) → E.mem x) :
    Function.Injective (induced S L M N ml nl E read linear descend) := by
  have inj : Function.Injective (liftParent S L M N E read linear descend) := by
    intro a b
    refine Quotient.inductionOn₂ a b ?_
    intro x y h
    apply (equal _ _ _).mpr
    apply reflects
    rw [linear]
    exact (equal _ (read x) (read y)).mp h
  intro x y h
  exact Subtype.ext (inj (congrArg Subtype.val h))

end WittCarryAtlas.RR31
