import WittCarryAtlas.RR22

/-! RR25. Degree-one detection by five residual observations at cut 51.
Use new coordinates A = U51, B = U51 + V51, in this order. -/
namespace WittCarryAtlas.RR25

open RR21
open RR22 (project extend minus)

/-- The first three old points form a ternary line. The final two have the
same old coordinates. An equation on all five has zero A and B coefficients. -/
theorem detect (r s t d a b : Fin 3) (line : r + s + t = 0)
    (p₀ : r - b = 0) (p₁ : s - a = 0) (p₂ : t - a = 0)
    (q₁ : d + b = 0) (q₂ : d - b = 0) : a = 0 ∧ b = 0 := by
  have hb : b = 0 :=
    (by decide : ∀ x y : Fin 3, x + y = 0 → x - y = 0 → y = 0) d b q₁ q₂
  rw [hb] at p₀
  exact ⟨(by decide : ∀ x y z u : Fin 3, x + y + z = 0 → x - 0 = 0 →
    y - u = 0 → z - u = 0 → u = 0) r s t a line p₀ p₁ p₂, hb⟩

variable {M : Type}

abbrev Extended (M : Type) := Sum M Bool

def A (f : Vec (Extended M)) := f (.inr false)
def B (f : Vec (Extended M)) := f (.inr true)

/-- I and J are old grid and residual equations, G and R the new ones. -/
structure Charts (I J : Space M) (G R : Space (Extended M)) where
  grid : ∀ f, G.mem f ↔ I.mem (project f) ∧ A f = 0
  old : ∀ v, R.mem (extend v) ↔ J.mem v
  five : ∀ f, R.mem f → ∃ r s t d : Fin 3,
    r + s + t = 0 ∧ r - B f = 0 ∧ s - A f = 0 ∧ t - A f = 0 ∧
    d + B f = 0 ∧ d - B f = 0

variable (I J : Space M) (G R : Space (Extended M)) (h : Charts I J G R)
include h

theorem residual_eq (f : Vec (Extended M)) (hf : R.mem f) :
    J.mem (project f) ∧ A f = 0 ∧ B f = 0 := by
  obtain ⟨r,s,t,d,e,p,q,u,v,w⟩ := h.five f hf
  obtain ⟨ha,hb⟩ := detect r s t d _ _ e p q u v w
  have eq : extend (project f) = f := by
    funext i
    rcases i with i | (_ | _)
    · rfl
    · exact ha.symm
    · exact hb.symm
  exact ⟨(h.old _).mp (eq.symm ▸ hf), ha, hb⟩

/-- B is unrestricted in the grid equations. Only A survives as a new class. -/
theorem membership (f : Vec (Extended M)) :
    (join G R).mem f ↔ (join I J).mem (project f) ∧ A f = 0 := by
  constructor
  · rintro ⟨u,v,hu,hv,rfl⟩
    obtain ⟨i,ha⟩ := (h.grid u).mp hu
    obtain ⟨j,hb,_⟩ := residual_eq I J G R h v hv
    refine ⟨⟨_,_,i,j,rfl⟩,?_⟩
    change A u - A v = 0
    rw [ha,hb]
    rfl
  · rintro ⟨⟨u,v,i,j,eq⟩,ha⟩
    let g : Vec (Extended M) := Sum.elim u (fun b => if b then B f else 0)
    refine ⟨g,extend v,(h.grid g).mpr ⟨i,rfl⟩,(h.old v).mpr j,?_⟩
    funext k
    rcases k with k | (_ | _)
    · exact congrFun eq k
    · exact ha
    · exact (by decide : ∀ b : Fin 3, b = b - 0) (B f)

def splitQ : Q (join G R) → Q (join I J) × Fin 3 :=
  Quotient.lift (fun f => (cls (join I J) (project f), A f)) (by
    intro f g e
    obtain ⟨p,a⟩ := (membership I J G R h (sub f g)).mp e
    exact Prod.ext ((equal _ _ _).mpr p)
      ((by decide : ∀ x y : Fin 3, x-y=0 → x=y) (A f) (A g) a))

theorem injective : Function.Injective (splitQ I J G R h) := by
  intro x y
  refine Quotient.inductionOn₂ x y ?_
  intro f g e
  apply (equal _ _ _).mpr
  apply (membership I J G R h _).mpr
  have a : A f = A g := congrArg Prod.snd e
  refine ⟨(equal _ _ _).mp (congrArg Prod.fst e),?_⟩
  exact (by decide : ∀ x y : Fin 3, x=y → x-y=0) _ _ a

theorem surjective : Function.Surjective (splitQ I J G R h) := by
  rintro ⟨p,a⟩
  refine Quotient.inductionOn p ?_
  intro f
  exact ⟨cls _ (Sum.elim f (fun b => if b then 0 else a)),rfl⟩

theorem preserves_sub (p q : Q (join G R)) :
    splitQ I J G R h (minus _ p q) =
      (minus _ (splitQ I J G R h p).1 (splitQ I J G R h q).1,
       (splitQ I J G R h p).2 - (splitQ I J G R h q).2) := by
  refine Quotient.inductionOn₂ p q ?_
  intro x y
  rfl

end WittCarryAtlas.RR25
