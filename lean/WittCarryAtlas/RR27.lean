import WittCarryAtlas.RR26

/-! RR27. A horizontal certificate forces each projected slice to preserve
the parent compatibility quotient. -/
namespace WittCarryAtlas.RR27

open RR21

abbrev Site (P : Type) := P × Fin 3 × Fin 3

variable {P M N : Type}

def slice (F : Site P → Prop) (a : Fin 3) (p : P) : Prop :=
  ∃ b, F (p,a,b)

/-- Parent space in degree d, lifted space in degree d+2. -/
structure Model (P M N : Type) where
  old : Vec M → P → Fin 3
  read : Vec N → Site P → Fin 3
  I : Space M
  J : Space M
  G : Space N
  R : Space N
  grid : P → Prop
  cert : P → Prop
  gridEq : ∀ x, (∀ p, grid p → old x p = 0) → I.mem x
  enough : ∀ x, (∀ p, cert p → old x p = 0) → (join I J).mem x
  horizontal : ∀ y, G.mem y → ∀ p, grid p → ∀ a, read y (p,a,0) = 0
  lines : ∀ y, R.mem y → ∀ p, cert p → ∀ a, read y (p,a,0) = 0
  oldSub : ∀ x y p, old (sub x y) p = old x p - old y p
  readSub : ∀ x y q, read (sub x y) q = read x q - read y q
  mul : ∀ x k, ∃ f, ∀ p a b, read f (p,a,b) = ((a-k)*(a-k)-1) * old x p
  coeff : ∀ y, ∃ t, ∀ p, old t p =
    0 - (read y (p,0,0) + read y (p,1,0) + read y (p,2,0))

/-- The monic quadratic selector has coefficient one at a². -/
theorem recover (k x : Fin 3) (r : Fin 3 → Fin 3)
    (h : ∀ a, ((a-k)*(a-k)-1)*x = 0 - r a) :
    x = 0 - (0 - (r 0 + r 1 + r 2)) := by
  have e (a : Fin 3) : r a = 0 - ((a-k)*(a-k)-1)*x :=
    (by decide : ∀ u v : Fin 3, u = 0 - v → v = 0 - u) _ _ (h a)
  rw [e 0, e 1, e 2]
  exact (by decide : ∀ k x : Fin 3, x = 0 - (0 -
    ((0 - ((0-k)*(0-k)-1)*x) + (0 - ((1-k)*(1-k)-1)*x) +
    (0 - ((2-k)*(2-k)-1)*x)))) k x

variable (m : Model P M N) (F : Site P → Prop)

/-- Apply the RR26 restriction criterion in degree d+2. The residual
part of a decomposition recovers a parent equation on the certificate. -/
theorem project (keep : ∀ f, (∀ q, F q → m.read f q = 0) → (join m.G m.R).mem f)
    (k : Fin 3) (x : Vec M) (hx : ∀ p, slice F k p → m.old x p = 0) :
    (join m.I m.J).mem x := by
  obtain ⟨f,hf⟩ := m.mul x k
  have van : ∀ q, F q → m.read f q = 0 := by
    rintro ⟨p,a,b⟩ hp
    rw [hf]
    by_cases ha : a = k
    · subst a
      rw [hx p ⟨b,hp⟩]
      exact (by decide : ∀ u : Fin 3, u * 0 = 0) _
    · exact (by decide : ∀ a k z : Fin 3, a ≠ k → ((a-k)*(a-k)-1)*z = 0) a k _ ha
  obtain ⟨g,r,hg,hr,e⟩ := keep f van
  obtain ⟨t,ht⟩ := m.coeff r
  have jt : (join m.I m.J).mem t := by
    apply m.enough
    intro p hp
    rw [ht, m.lines r hr p hp, m.lines r hr p hp, m.lines r hr p hp]
    rfl
  have hi : m.I.mem (sub x (sub zero t)) := by
    apply m.gridEq
    intro p hp
    have rel (a : Fin 3) : ((a-k)*(a-k)-1)*m.old x p = 0 - m.read r (p,a,0) := by
      rw [← hf p a 0, e, m.readSub, m.horizontal g hg p hp a]
    have h := recover k _ (fun a => m.read r (p,a,0)) rel
    have z : m.old zero p = 0 := by
      have hz : sub zero zero = (zero : Vec M) := by funext i; rfl
      have he := m.oldSub zero zero p
      rw [hz] at he
      exact (by decide : ∀ u : Fin 3, u = u - u → u = 0) _ he
    rw [m.oldSub, m.oldSub, z, ht, h]
    exact (by decide : ∀ u : Fin 3, u - u = 0) _
  have hj : (join m.I m.J).mem (sub x (sub zero t)) := by
    refine ⟨_,_,hi,m.J.origin,?_⟩
    funext i
    exact (by decide : ∀ u : Fin 3, u = u - 0) _
  have eq : sub (sub x (sub zero t)) t = x := by
    funext i
    exact (by decide : ∀ u v : Fin 3, (u - (0 - v)) - v = u) (x i) (t i)
  exact eq ▸ (join m.I m.J).closed hj jt

/-- Lifting any bound on distinct projected parents does not require
a unique b value or agreement of the parent sets across slices. -/
theorem triple (lower : ∀ a, ∃ f : Fin 192 → Subtype (slice F a), Function.Injective f) :
    ∃ f : Fin 576 → Subtype F, Function.Injective f := by
  let f (a : Fin 3) := Classical.choose (lower a)
  have inj (a : Fin 3) : Function.Injective (f a) := Classical.choose_spec (lower a)
  let a (i : Fin 576) : Fin 3 := ⟨i.val / 192, by omega⟩
  let j (i : Fin 576) : Fin 192 := ⟨i.val % 192, by omega⟩
  let p (i : Fin 576) := f (a i) (j i)
  let lift (i : Fin 576) : Subtype F :=
    ⟨((p i).val, a i, Classical.choose (p i).property), Classical.choose_spec (p i).property⟩
  refine ⟨lift, ?_⟩
  intro i k e
  have ha : a i = a k := congrArg (fun q : Subtype F => q.val.2.1) e
  have hp : (f (a i) (j i)).val = (f (a k) (j k)).val :=
    congrArg (fun q : Subtype F => q.val.1) e
  rw [ha] at hp
  have hj := inj _ (Subtype.ext hp)
  have h₁ : i.val / 192 = k.val / 192 := congrArg Fin.val ha
  have h₂ : i.val % 192 = k.val % 192 := congrArg Fin.val hj
  omega

/-- Compose the degreewise implication with a parent minimum. -/
theorem lower_bound {M N : Nat → Type} (models : ∀ d, Model P (M d) (N d))
    (residual : P → Prop) (selected : ∀ q, F q → residual q.1)
    (parent : ∀ S : P → Prop, (∀ p, S p → residual p) →
      (∀ d x, (∀ p, S p → (models d).old x p = 0) →
        (join (models d).I (models d).J).mem x) →
      ∃ f : Fin 192 → Subtype S, Function.Injective f)
    (keep : ∀ d y, (∀ q, F q → (models d).read y q = 0) →
      (join (models d).G (models d).R).mem y) :
    ∃ f : Fin 576 → Subtype F, Function.Injective f := by
  apply triple F
  intro k
  apply parent (slice F k)
  · rintro p ⟨b,hb⟩
    exact selected (p,k,b) hb
  intro d
  exact project (models d) F (keep d) k

end WittCarryAtlas.RR27
