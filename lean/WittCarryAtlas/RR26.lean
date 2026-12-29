import WittCarryAtlas.RR21

/-! RR26. Detect loss of a compatibility class after deleting observations. -/
namespace WittCarryAtlas.RR26

open RR21

variable {M : Type}

private theorem left_mem (I J : Space M) (x : Vec M) (h : I.mem x) :
    (join I J).mem x := by
  refine ⟨x,zero,h,J.origin,?_⟩
  funext m
  exact (by decide : ∀ a : Fin 3, a = a-0) (x m)

theorem class_zero (I : Space M) (x : Vec M) :
    cls I x = cls I zero ↔ I.mem x := by
  have e : sub x zero = x := by
    funext m
    exact (by decide : ∀ a : Fin 3, a-0 = a) (x m)
  rw [equal, e]

/- I is the grid equation space, J the full residual equations,
and K the equations on a chosen subset. -/
variable (I J K : Space M) (inc : ∀ x, J.mem x → K.mem x)

def restrictQ : Q (join I J) → Q (join I K) :=
  Quotient.lift (cls (join I K)) (by
    intro x y h
    obtain ⟨i,j,hi,hj,e⟩ := (show (join I J).mem (sub x y) from h)
    exact (equal _ x y).mpr ⟨i,j,hi,inc j hj,e⟩)

theorem surjective : Function.Surjective (restrictQ I J K inc) := by
  intro q
  refine Quotient.inductionOn q ?_
  intro x
  exact ⟨cls _ x,rfl⟩

theorem lost (x : Vec M) (vanishes : K.mem x)
    (survives : cls (join I J) x ≠ cls (join I J) zero) :
    ¬ Function.Injective (restrictQ I J K inc) := by
  intro inj
  apply survives
  apply inj
  apply (class_zero (join I K) x).mpr
  refine ⟨_,_,I.origin,K.closed K.origin vanishes,?_⟩
  funext m
  exact (by decide : ∀ a : Fin 3, a = 0-(0-a)) (x m)

theorem criterion :
    Function.Injective (restrictQ I J K inc) ↔
      ∀ x, K.mem x → (join I J).mem x := by
  constructor
  · intro inj x hx
    apply (class_zero _ _).mp
    exact Classical.byContradiction fun h => lost I J K inc x hx h inj
  · intro h a b
    refine Quotient.inductionOn₂ a b ?_
    intro x y eq
    obtain ⟨i,k,hi,hk,e⟩ := (equal (join I K) x y).mp eq
    apply (equal (join I J) x y).mpr
    rw [e]
    exact (join I J).closed (left_mem I J i hi) (h k hk)

/-- A preserving subset must meet the support of every witness. -/
theorem hits {P : Type} (F : P → Prop) (eval : Vec M → P → Fin 3)
    (vanishing : ∀ x, (∀ p, F p → eval x p = 0) → K.mem x)
    (inj : Function.Injective (restrictQ I J K inc))
    (x : Vec M) (survives : cls (join I J) x ≠ cls (join I J) zero) :
    ∃ p, F p ∧ eval x p ≠ 0 := by
  refine Classical.byContradiction fun h => lost I J K inc x ?_ survives inj
  apply vanishing
  intro p hp
  exact Classical.byContradiction fun hn => h ⟨p,hp,hn⟩

/-- A disjoint family of witnesses injects into any preserving subset. -/
theorem disjoint_bound {P A : Type} (F : P → Prop) (eval : Vec M → P → Fin 3)
    (vanishing : ∀ x, (∀ p, F p → eval x p = 0) → K.mem x)
    (inj : Function.Injective (restrictQ I J K inc))
    (w : A → Vec M)
    (survives : ∀ a, cls (join I J) (w a) ≠ cls (join I J) zero)
    (disjoint : ∀ a b p, eval (w a) p ≠ 0 → eval (w b) p ≠ 0 → a = b) :
    ∃ f : A → Subtype F, Function.Injective f := by
  have exists_hit (a : A) : ∃ p : Subtype F, eval (w a) p.val ≠ 0 := by
    obtain ⟨p,hp,hn⟩ := hits I J K inc F eval vanishing inj (w a) (survives a)
    exact ⟨⟨p,hp⟩, hn⟩
  let f (a : A) := Classical.choose (exists_hit a)
  have hf (a : A) : eval (w a) (f a).val ≠ 0 := Classical.choose_spec (exists_hit a)
  refine ⟨f, ?_⟩
  intro a b e
  exact disjoint a b (f b).val (e ▸ hf a) (hf b)

end WittCarryAtlas.RR26
