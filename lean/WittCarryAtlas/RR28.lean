import WittCarryAtlas.RR26

/-! RR28. Local obstructions to preserving the compatibility quotient. -/
namespace WittCarryAtlas.RR28

open RR21 RR26

variable {M P : Type}

/-- In one degree, P indexes all residual sites, and I is the
coefficient subspace of grid equations. -/
structure Model (M P : Type) where
  read : Vec M → P → Fin 3
  I : Space M
  linear : ∀ x y p, read (sub x y) p = read x p - read y p

namespace Model

variable (m : Model M P)

def equations (F : P → Prop) : Space M where
  mem x := ∀ p, F p → m.read x p = 0
  origin := by
    intro p _
    have e : sub (zero : Vec M) zero = zero := by
      funext i
      rfl
    have h := m.linear zero zero p
    rw [e] at h
    exact (by decide : ∀ t : Fin 3, t = t-t → t = 0) _ h
  closed := by
    intro x y hx hy p hp
    rw [m.linear, hx p hp, hy p hp]
    rfl

def allEq := m.equations (fun _ => True)

def restrict (F : P → Prop) :=
  restrictQ m.I m.allEq (m.equations F) (fun _ h p _ => h p trivial)

def supported (U : P → Prop) (x : Vec M) :=
  ∀ p, ¬ U p → m.read x p = 0

/-- Grant all points outside U in addition to F. -/
def grant (U F : P → Prop) (p : P) := ¬ U p ∨ F p

/-- Every class killed after granting the complement has a representative
supported in U that vanishes on the selected sites, and conversely. -/
theorem kernel (U F : P → Prop) (q : Q (join m.I m.allEq)) :
    m.restrict (grant U F) q = cls _ zero ↔
      ∃ x, m.supported U x ∧ (∀ p, F p → m.read x p = 0) ∧
        cls (join m.I m.allEq) x = q := by
  constructor
  · refine Quotient.inductionOn q ?_
    intro y h
    obtain ⟨i,k,hi,hk,e⟩ :=
      (class_zero (join m.I (m.equations (grant U F))) y).mp h
    have hx : (m.equations (grant U F)).mem (sub y i) := by
      have eq : sub y i = sub zero k := by
        rw [e]
        funext j
        exact (by decide : ∀ a b : Fin 3, (a-b)-a = 0-b) (i j) (k j)
      rw [eq]
      exact (m.equations _).closed (m.equations _).origin hk
    refine ⟨sub y i, fun p hp => hx p (.inl hp), fun p hp => hx p (.inr hp), ?_⟩
    symm
    apply (equal _ _ _).mpr
    refine ⟨i,zero,hi,m.allEq.origin,?_⟩
    funext j
    exact (by decide : ∀ a b : Fin 3, a-(a-b) = b-0) (y j) (i j)
  · rintro ⟨x,hs,hf,rfl⟩
    apply (class_zero (join m.I (m.equations (grant U F))) x).mpr
    have hx : (m.equations (grant U F)).mem x :=
      fun p hp => Or.elim hp (hs p) (hf p)
    refine ⟨zero,_,m.I.origin,(m.equations _).closed (m.equations _).origin hx,?_⟩
    funext j
    exact (by decide : ∀ a : Fin 3, a = 0-(0-a)) (x j)

/-- The chart test uses only supported readings and supported grid readings. -/
def localTest (U F : P → Prop) : Prop :=
  ∀ x, m.supported U x → (∀ p, U p → F p → m.read x p = 0) →
    ∃ i, m.I.mem i ∧ m.supported U i ∧ ∀ p, U p → m.read i p = m.read x p

theorem local_iff (U F : P → Prop) :
    Function.Injective (m.restrict (grant U F)) ↔ m.localTest U F := by
  unfold restrict
  rw [criterion]
  constructor
  · intro h x hs hf
    have hx : (m.equations (grant U F)).mem x := by
      intro p hp
      by_cases u : U p
      · exact hf p u (hp.resolve_left (fun n => n u))
      · exact hs p u
    obtain ⟨i,j,hi,hj,e⟩ := h x hx
    have he (p : P) : m.read i p = m.read x p := by
      rw [e,m.linear,hj p trivial]
      exact (by decide : ∀ a : Fin 3, a = a-0) _
    exact ⟨i,hi,fun p hp => (he p).trans (hs p hp),fun p _ => he p⟩
  · intro h x hx
    have hs : m.supported U x := fun p hp => hx p (.inl hp)
    obtain ⟨i,hi,hs',he⟩ := h x hs (fun p _ hp => hx p (.inr hp))
    refine ⟨i,sub i x,hi,?_,?_⟩
    · intro p _
      rw [m.linear]
      by_cases u : U p
      · rw [he p u]
        exact (by decide : ∀ a : Fin 3, a-a = 0) _
      · rw [hs' p u,hs p u]
        rfl
    · funext j
      exact (by decide : ∀ a b : Fin 3, a = b-(b-a)) (x j) (i j)

/-- Granting all other charts gives a necessary test on each chart. -/
theorem necessary (U F : P → Prop) (keep : Function.Injective (m.restrict F)) :
    m.localTest U F := by
  apply (m.local_iff U F).mp
  unfold restrict at *
  rw [criterion] at keep ⊢
  exact fun x hx => keep x (fun p hp => hx p (.inr hp))

end Model

/-- Combine local lower bounds across pairwise disjoint charts. -/
theorem add_bounds {A : Type} {B : A → Type} (U : A → P → Prop) (F : P → Prop)
    (disjoint : ∀ a b p, U a p → U b p → a = b)
    (bounds : ∀ a, ∃ f : B a → {p // U a p ∧ F p}, Function.Injective f) :
    ∃ f : Sigma B → Subtype F, Function.Injective f := by
  let g (a : A) := Classical.choose (bounds a)
  refine ⟨fun ⟨a,x⟩ => ⟨(g a x).val,(g a x).property.2⟩,?_⟩
  rintro ⟨a,x⟩ ⟨b,y⟩ h
  have e : (g a x).val = (g b y).val := congrArg Subtype.val h
  have ab := disjoint a b _ (g a x).property.1 (e.symm ▸ (g b y).property.1)
  subst b
  have xy : x = y := Classical.choose_spec (bounds a) (Subtype.ext e)
  rw [xy]

end WittCarryAtlas.RR28
