import WittCarryAtlas.RR32

/-! RR33. Degreewise minimal relation classes from a commuting square. -/
namespace WittCarryAtlas.RR33

open RR21 RR32

variable {T F U M : Type}

private theorem self_sub (x : Vec T) : sub x x = zero := by
  funext i
  exact (by decide : ∀ a : Fin 3, a-a=0) (x i)

private theorem sub_zero (x : Vec T) : sub x zero = x := by
  funext i
  exact (by decide : ∀ a : Fin 3, a-0=a) (x i)

structure Map (T F : Type) where
  run : Vec T → Vec F
  diff : ∀ x y, run (sub x y) = sub (run x) (run y)

namespace Map

theorem origin (m : Map T F) : m.run zero = zero := by
  calc
    _ = m.run (sub zero zero) := congrArg m.run (self_sub _).symm
    _ = _ := (m.diff _ _).trans (self_sub _)

def ker (m : Map T F) : Space T where
  mem x := m.run x = zero
  origin := m.origin
  closed := by
    intro x y hx hy
    rw [m.diff,hx,hy,self_sub]

def image (m : Map T F) (W : Space T) : Space F where
  mem x := ∃ y, W.mem y ∧ m.run y = x
  origin := ⟨zero,W.origin,m.origin⟩
  closed := by
    rintro _ _ ⟨u,hu,rfl⟩ ⟨v,hv,rfl⟩
    exact ⟨_,W.closed hu hv,m.diff u v⟩

theorem exchange (a : Map T F) (b : Map T U) (t : Vec T) :
    (a.image b.ker).mem (a.run t) ↔ (b.image a.ker).mem (b.run t) := by
  constructor
  · rintro ⟨y,hy,e⟩
    change b.run y = zero at hy
    exact ⟨sub t y, by change a.run _ = zero; rw [a.diff,e,self_sub],
      by rw [b.diff,hy,sub_zero]⟩
  · rintro ⟨y,hy,e⟩
    change a.run y = zero at hy
    exact ⟨sub t y, by change b.run _ = zero; rw [b.diff,e,self_sub],
      by rw [a.diff,hy,sub_zero]⟩

end Map

/-- T = V ⊗ F_{d-1}, F = F_d, U = V ⊗ M_{d-1}, M = M_d.
The top and bottom maps multiply by a variable. -/
structure Square (T F U M : Type) where
  top : Map T F
  left : Map T U
  right : Map F M
  bottom : Map U M
  commute : ∀ t, right.run (top.run t) = bottom.run (left.run t)
  ontoTop : Function.Surjective top.run
  ontoLeft : Function.Surjective left.run

namespace Square

variable (s : Square T F U M)

abbrev relations := s.right.ker
abbrev previous := s.top.image s.left.ker
abbrev cycles := s.bottom.ker
abbrev boundaries := s.left.image s.top.ker
abbrev New := Classes s.relations s.previous
abbrev Homology := Classes s.cycles s.boundaries

theorem previous_relation {x : Vec F} (h : s.previous.mem x) :
    s.relations.mem x := by
  obtain ⟨t,ht,rfl⟩ := h
  change s.left.run t = zero at ht
  change s.right.run _ = zero
  rw [s.commute,ht,s.bottom.origin]

theorem boundary_cycle {x : Vec U} (h : s.boundaries.mem x) :
    s.cycles.mem x := by
  obtain ⟨t,ht,rfl⟩ := h
  change s.top.run t = zero at ht
  change s.bottom.run _ = zero
  rw [← s.commute,ht,s.right.origin]

/-- Old multiples and boundaries give exactly the same test on lifts. -/
theorem test (t u : Vec T) :
    s.previous.mem (sub (s.top.run t) (s.top.run u)) ↔
    s.boundaries.mem (sub (s.left.run t) (s.left.run u)) := by
  rw [← s.top.diff,← s.left.diff]
  exact s.top.exchange s.left _

noncomputable def lift (x : Vec F) := Classical.choose (s.ontoTop x)

theorem lifts (x : Vec F) : s.top.run (s.lift x) = x :=
  Classical.choose_spec (s.ontoTop x)

noncomputable def represent (x : Subtype s.relations.mem) : Subtype s.cycles.mem :=
  ⟨s.left.run (s.lift x.val), by
    change s.bottom.run _ = zero
    rw [← s.commute,s.lifts]
    exact x.property⟩

theorem compare (x y : Subtype s.relations.mem) :
    s.previous.mem (sub x.val y.val) ↔
    s.boundaries.mem (sub (s.represent x).val (s.represent y).val) := by
  have e := s.test (s.lift x.val) (s.lift y.val)
  rw [s.lifts,s.lifts] at e
  exact e

noncomputable def toHomology : s.New → s.Homology :=
  Quotient.lift (fun x => RR32.mk _ _ (s.represent x)) (by
    intro x y h
    exact (eq_iff _ _ _ _).mpr ((s.compare x y).mp h))

/-- Every lift gives the same class, without requiring a linear section. -/
theorem on_lift (t : Vec T) (h : s.relations.mem (s.top.run t)) :
    s.toHomology (RR32.mk _ _ ⟨s.top.run t,h⟩) =
      RR32.mk _ _ ⟨s.left.run t,(s.commute t).symm.trans h⟩ := by
  apply (eq_iff _ _ _ _).mpr
  apply (s.test (s.lift (s.top.run t)) t).mp
  rw [s.lifts,self_sub]
  exact s.previous.origin

theorem respects_diff (x y : Subtype s.relations.mem) :
    s.toHomology (RR32.mk _ _ ⟨sub x.val y.val,s.relations.closed x.property y.property⟩) =
      RR32.mk _ _ ⟨sub (s.represent x).val (s.represent y).val,
        s.cycles.closed (s.represent x).property (s.represent y).property⟩ := by
  apply (eq_iff _ _ _ _).mpr
  have e := s.test (s.lift (sub x.val y.val)) (sub (s.lift x.val) (s.lift y.val))
  rw [s.top.diff,s.lifts,s.lifts,s.lifts,s.left.diff,self_sub] at e
  exact e.mp s.previous.origin

theorem bijective : Function.Injective s.toHomology ∧ Function.Surjective s.toHomology := by
  constructor
  · intro x y
    refine Quotient.inductionOn₂ x y ?_
    intro u v h
    exact (eq_iff _ _ u v).mpr ((s.compare u v).mpr
      ((eq_iff _ _ (s.represent u) (s.represent v)).mp h))
  · intro x
    refine Quotient.inductionOn x ?_
    rintro ⟨v,hv⟩
    obtain ⟨t,rfl⟩ := s.ontoLeft v
    have h : s.relations.mem (s.top.run t) := (s.commute t).trans hv
    exact ⟨_,s.on_lift t h⟩

end Square
end WittCarryAtlas.RR33
