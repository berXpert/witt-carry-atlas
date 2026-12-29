import WittCarryAtlas.RR33

/-! RR34. Symmetric dual tests and quadratic propagation for cubic relations. -/
namespace WittCarryAtlas.RR34

open RR21 RR32 RR33

variable {T F U M I G : Type}

private theorem sub_zero (t : Vec T) : sub t zero = t := by
  funext j
  exact (by decide : ∀ a : Fin 3, a-0=a) (t j)

def atom [DecidableEq T] (i : T) : Vec T := fun j => if j=i then 1 else 0

/-- A property closed under differences extends from the basis to all
vectors supported on the finite list. Repeated indices are harmless. -/
private theorem extend [DecidableEq T] (P : Vec T → Prop)
    (origin : P zero) (diff : ∀ a b, P a → P b → P (sub a b))
    (basis : ∀ i, P (atom i)) (l : List T) (t : Vec T)
    (support : ∀ j, j ∉ l → t j = 0) : P t := by
  induction l generalizing t with
  | nil =>
    have e : t = zero := funext fun j => support j (by simp)
    exact e.symm ▸ origin
  | cons i l ih =>
    let r : Vec T := fun j => if j=i then t i else 0
    have hr : P r := by
      have cases3 := (by decide : ∀ a : Fin 3, a=0 ∨ a=1 ∨ a=0-1) (t i)
      rcases cases3 with h | h | h
      · have e : r = zero := by funext j; simp [r,h,zero]
        exact e.symm ▸ origin
      · have e : r = atom i := by funext j; simp [r,h,atom]
        exact e.symm ▸ basis i
      · have e : r = sub zero (atom i) := by
          funext j
          by_cases hj : j=i <;> simp [r,h,hj,sub,zero,atom]
        exact e.symm ▸ diff _ _ origin (basis i)
    have rest : P (sub t r) := by
      apply ih
      intro j hj
      by_cases h : j=i
      · subst j
        simp [r,sub]
      · have ht := support j (by simp [h,hj])
        simp [sub,r,ht,h]
    have e : sub (sub t r) (sub zero r) = t := by
      funext j
      exact (by decide : ∀ a b : Fin 3, (a-b)-(0-b)=a) (t j) (r j)
    exact e ▸ diff _ _ rest (diff _ _ origin hr)

abbrev Labels (I G : Type) := I × I × G

def flip (t : Vec (Labels I G)) : Vec (Labels I G) :=
  fun p => t (p.2.1,p.1,p.2.2)

section Dual

variable [DecidableEq I] [DecidableEq G]
  (s : Square (Labels I G) F U M) (d : Map U Unit)
  (coords : List (Labels I G)) (all : ∀ p, p ∈ coords)
  (symm : ∀ i j g, d.run (s.left.run (atom (i,j,g))) =
                    d.run (s.left.run (atom (j,i,g))))

include all symm in
theorem symmetric (t : Vec (Labels I G)) :
    d.run (s.left.run t) = d.run (s.left.run (flip t)) := by
  apply extend (fun z => d.run (s.left.run z) = d.run (s.left.run (flip z)))
    _ _ _ coords t (fun j h => False.elim (h (all j)))
  · rfl
  · intro a b ha hb
    change d.run (s.left.run (sub a b)) = d.run (s.left.run (sub (flip a) (flip b)))
    rw [s.left.diff,s.left.diff,d.diff,d.diff,ha,hb]
  · rintro ⟨i,j,g⟩
    have e : flip (atom (i,j,g)) = atom (j,i,g) := by
      funext ⟨a,b,c⟩
      simp [flip,atom,and_left_comm]
    rw [e]
    exact symm i j g

include all symm in
/-- In the free multiplication kernel, opposite ordered coefficients
sum to zero. The dual therefore vanishes on its projected image. -/
theorem annihilate
    (anti : ∀ z, s.top.run z = zero → flip z = sub zero z)
    (y : Vec U) (boundary : s.boundaries.mem y) : d.run y = zero := by
  obtain ⟨z,hz,rfl⟩ := boundary
  have h := symmetric s d coords all symm z
  rw [anti z hz,s.left.diff,s.left.origin,d.diff,d.origin] at h
  funext j
  exact (by decide : ∀ a : Fin 3, a=0-a → a=0) _ (congrFun h j)

include all symm in
/-- A detected cycle yields a nonzero minimal relation in the RR33 quotient. -/
theorem independent
    (anti : ∀ z, s.top.run z = zero → flip z = sub zero z)
    (t : Vec (Labels I G)) (cycle : s.bottom.run (s.left.run t) = zero)
    (detect : d.run (s.left.run t) ≠ zero) :
    RR32.mk s.relations s.previous ⟨s.top.run t,(s.commute t).trans cycle⟩ ≠
      RR32.mk s.relations s.previous ⟨zero,s.relations.origin⟩ := by
  intro h
  have old : s.previous.mem (sub (s.top.run t) zero) := (eq_iff _ _ _ _).mp h
  rw [sub_zero] at old
  exact detect (annihilate s d coords all symm anti _ ((s.top.exchange s.left t).mp old))

end Dual

section Propagation

variable (s : Square T F U M)

private theorem replace (u v : Vec T) (e : s.left.run u = s.left.run v)
    (h : s.previous.mem (s.top.run v)) : s.previous.mem (s.top.run u) := by
  apply (s.top.exchange s.left u).mpr
  rw [e]
  exact (s.top.exchange s.left v).mp h

/-- The lifts stand for v⊗xg, v⊗Zi', v⊗D'h, Z⊗vi',
D'⊗Zj', Z⊗D'j'. The primed terms absorb scalar coefficients. -/
theorem propagate (a b c b' c' c'' : Vec T)
    (split : s.left.run a = sub (s.left.run b) (s.left.run c))
    (first : s.top.run b = s.top.run b') (vi : s.left.run b' = zero)
    (second : s.left.run c = s.left.run c')
    (third : s.top.run c' = s.top.run c'') (dj : s.left.run c'' = zero) :
    s.previous.mem (s.top.run a) := by
  have hb : s.previous.mem (s.top.run b) := ⟨b',vi,first.symm⟩
  have hc := replace s c c' second ⟨c'',dj,third.symm⟩
  apply replace s a (sub b c)
  · rw [s.left.diff,split]
  · rw [s.top.diff]
    exact s.previous.closed hb hc

end Propagation

end WittCarryAtlas.RR34
