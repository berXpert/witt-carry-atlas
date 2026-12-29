import WittCarryAtlas.RR27
import WittCarryAtlas.RR28

/-! RR29. The projected slice quotient surjects onto the quotient for
the parents carrying horizontal lines, even for incomparable sets. -/
namespace WittCarryAtlas.RR29

open RR21 RR27

/-- The old reading has degree bound d and the lifted reading d+2.
The set O need not preserve the full parent quotient. -/
structure Lines (P M N : Type) where
  old : RR28.Model M P
  lift : RR28.Model N (Site P)
  grid : P → Prop
  O : P → Prop
  R : Site P → Prop
  gridEq : ∀ x, (∀ p, grid p → old.read x p = 0) → old.I.mem x
  horizontal : ∀ y, lift.I.mem y → ∀ p, grid p → ∀ a, lift.read y (p,a,0) = 0
  lines : ∀ p, O p → ∀ a, R (p,a,0)
  mul : ∀ x k, ∃ f, ∀ p a b, lift.read f (p,a,b) = ((a-k)*(a-k)-1) * old.read x p
  coeff : ∀ y, ∃ t, ∀ p, old.read t p =
    0 - (lift.read y (p,0,0) + lift.read y (p,1,0) + lift.read y (p,2,0))

namespace Lines

variable {P M N : Type} (m : Lines P M N)

/-- Specialize RR27 to the equation space of O itself. -/
def chart : RR27.Model P M N where
  old := m.old.read
  read := m.lift.read
  I := m.old.I
  J := m.old.equations m.O
  G := m.lift.I
  R := m.lift.equations m.R
  grid := m.grid
  cert := m.O
  gridEq := m.gridEq
  enough := by
    intro x hx
    have h : (m.old.equations m.O).mem x := hx
    refine ⟨zero,_,m.old.I.origin,(m.old.equations m.O).closed
      (m.old.equations m.O).origin h,?_⟩
    funext i
    exact (by decide : ∀ a : Fin 3, a = 0-(0-a)) (x i)
  horizontal := m.horizontal
  lines := fun _ h p hp a => h _ (m.lines p hp a)
  oldSub := m.old.linear
  readSub := m.lift.linear
  mul := m.mul
  coeff := m.coeff

variable (F : Site P → Prop) (inside : ∀ q, F q → m.R q)

def restrict :=
  RR26.restrictQ m.lift.I (m.lift.equations m.R) (m.lift.equations F)
    (fun _ h q hq => h q (inside q hq))

def ideal (S : P → Prop) := join m.old.I (m.old.equations S)

variable (keep : Function.Injective (m.restrict F inside)) (k : Fin 3)

include keep in
theorem project (x : Vec M) (hx : (m.old.equations (slice F k)).mem x) :
    (m.ideal m.O).mem x := by
  exact RR27.project m.chart F ((RR26.criterion _ _ _ _).mp keep) k x hx

include keep in
theorem inclusion (x : Vec M) (hx : (m.ideal (slice F k)).mem x) :
    (m.ideal m.O).mem x := by
  obtain ⟨i,j,hi,hj,rfl⟩ := hx
  apply (m.ideal m.O).closed _ (m.project F inside keep k j hj)
  refine ⟨i,zero,hi,(m.old.equations m.O).origin,?_⟩
  funext l
  exact (by decide : ∀ a : Fin 3, a = a-0) (i l)

/-- Keep the representative. No inclusion of O in the slice is required. -/
def toChart : Q (m.ideal (slice F k)) → Q (m.ideal m.O) :=
  Quotient.lift (cls (m.ideal m.O)) (fun x y h =>
    (equal _ x y).mpr (m.inclusion F inside keep k _ h))

theorem onto : Function.Surjective (m.toChart F inside keep k) := by
  intro q
  refine Quotient.inductionOn q ?_
  intro x
  exact ⟨cls _ x,rfl⟩

theorem kernel (x : Vec M) :
    m.toChart F inside keep k (cls _ x) = cls _ zero ↔ (m.ideal m.O).mem x :=
  RR26.class_zero _ x

end Lines
end WittCarryAtlas.RR29
