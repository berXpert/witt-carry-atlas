import Std

namespace Chapter14.Saving

abbrev F := Fin 3
abbrev Idx := Fin 5
abbrev Reply := F × F × F × F

/-- First row 0,1,1,1,1,0 is given. Entries 12,13,14,23,24,34,15,25,35,45
    of the unseen submatrix (positions 1 to 5). -/
structure State where
  x : F
  y : F
  z : F
  u : F
  v : F
  w : F
  a : F
  b : F
  c : F
  d : F

/-- Store incident entries in upper-triangle orientation, removing known data. -/
def ask (m : State) : Idx → Reply
  | 0 => (m.x,m.y,m.z,m.a)
  | 1 => (m.x,m.u,m.v,m.b)
  | 2 => (m.y,m.u,m.w,m.c)
  | 3 => (m.z,m.v,m.w,m.d)
  | 4 => (m.a,m.b,m.c,m.d)

/-- First-row expansion, with pf4 on each remaining four-coordinate block. -/
def pf4 (a b c d e f : F) := a*f - b*e + c*d
def pf (m : State) :=
  pf4 m.u m.v m.b m.w m.c m.d - pf4 m.y m.z m.a m.w m.c m.d +
  pf4 m.x m.z m.a m.v m.b m.d - pf4 m.x m.y m.a m.u m.b m.c

theorem collect (m : State) : pf m =
    m.x*(m.d-m.c) - m.y*(m.d-m.b) + m.z*(m.c-m.b) +
    m.u*(m.d-m.a) - m.v*(m.c-m.a) + m.w*(m.b-m.a) := by
  unfold pf pf4
  grind -lia -linarith only

theorem four_fixed (m n : State)
    (h0 : ask m 0 = ask n 0) (h1 : ask m 1 = ask n 1)
    (h2 : ask m 2 = ask n 2) (h3 : ask m 3 = ask n 3) : m = n := by
  cases m
  cases n
  simp only [ask, Prod.mk.injEq] at *
  grind

private theorem repeat_trit : ∀ a b c d : F,
    a=b ∨ a=c ∨ a=d ∨ b=c ∨ b=d ∨ c=d := by decide

/-- Choose two equal positions in the first reply, before either further query. -/
theorem three_adaptive (a b c d : F) :
    ∃ i j : Idx, i ≠ j ∧ i ≠ 4 ∧ j ≠ 4 ∧
      ∀ m n, ask m 4 = (a,b,c,d) → ask n 4 = (a,b,c,d) →
        ask m i = ask n i → ask m j = ask n j → pf m = pf n := by
  rcases repeat_trit a b c d with h|h|h|h|h|h
  · refine ⟨0,1,by decide,by decide,by decide,?_⟩
    intro m n hm hn hi hj
    rw [collect, collect]
    simp only [ask, Prod.mk.injEq] at hm hn hi hj
    grind -lia -linarith only
  · refine ⟨0,2,by decide,by decide,by decide,?_⟩
    intro m n hm hn hi hj
    rw [collect, collect]
    simp only [ask, Prod.mk.injEq] at hm hn hi hj
    grind -lia -linarith only
  · refine ⟨0,3,by decide,by decide,by decide,?_⟩
    intro m n hm hn hi hj
    rw [collect, collect]
    simp only [ask, Prod.mk.injEq] at hm hn hi hj
    grind -lia -linarith only
  · refine ⟨1,2,by decide,by decide,by decide,?_⟩
    intro m n hm hn hi hj
    rw [collect, collect]
    simp only [ask, Prod.mk.injEq] at hm hn hi hj
    grind -lia -linarith only
  · refine ⟨1,3,by decide,by decide,by decide,?_⟩
    intro m n hm hn hi hj
    rw [collect, collect]
    simp only [ask, Prod.mk.injEq] at hm hn hi hj
    grind -lia -linarith only
  · refine ⟨2,3,by decide,by decide,by decide,?_⟩
    intro m n hm hn hi hj
    rw [collect, collect]
    simp only [ask, Prod.mk.injEq] at hm hn hi hj
    grind -lia -linarith only

/-- The first ten pairs vary one of the ten edges. Four more allow
    the adversary to fix its first answer before knowing query two. -/
def witness (t : F) : Fin 14 → State
  | 0 => ⟨t,0,0,0,0,0,0,0,0,1⟩
  | 1 => ⟨0,t,0,0,0,0,0,0,0,1⟩
  | 2 => ⟨0,0,t,0,0,0,0,0,1,0⟩
  | 3 => ⟨0,0,0,t,0,0,0,0,0,1⟩
  | 4 => ⟨0,0,0,0,t,0,0,0,1,0⟩
  | 5 => ⟨0,0,0,0,0,t,0,1,0,0⟩
  | 6 => ⟨0,0,0,1,0,0,t,0,0,0⟩
  | 7 => ⟨0,0,0,0,0,1,0,t,0,0⟩
  | 8 => ⟨1,0,0,0,0,0,0,0,t,0⟩
  | 9 => ⟨1,0,0,0,0,0,0,0,0,t⟩
  | 10 => ⟨0,t,0,0,0,0,0,0,1,1⟩
  | 11 => ⟨0,0,0,0,t,0,0,0,1,1⟩
  | 12 => ⟨0,0,0,0,0,t,1,0,0,0⟩
  | 13 => ⟨t,0,0,0,0,0,0,0,1,0⟩

theorem opposite : ∀ k, pf (witness 0 k) = 0 ∧ pf (witness 1 k) ≠ 0 := by decide

set_option maxHeartbeats 2000000 in
theorem fixed_obstruction : ∀ i j k : Idx, ∃ h : Fin 14,
    ask (witness 0 h) i = ask (witness 1 h) i ∧
    ask (witness 0 h) j = ask (witness 1 h) j ∧
    ask (witness 0 h) k = ask (witness 1 h) k := by decide

theorem three_fail (i j k : Idx) :
    ∃ m n, pf m = 0 ∧ pf n ≠ 0 ∧ ask m i = ask n i ∧
      ask m j = ask n j ∧ ask m k = ask n k := by
  obtain ⟨h,answers⟩ := fixed_obstruction i j k
  exact ⟨witness 0 h, witness 1 h, (opposite h).1, (opposite h).2, answers⟩

def reply (i : Idx) : Reply := if i = 4 then (0,0,1,1) else (0,0,0,0)

set_option maxHeartbeats 2000000 in
theorem adversary : ∀ i j : Idx, ∃ h : Fin 14,
    ask (witness 0 h) i = reply i ∧ ask (witness 1 h) i = reply i ∧
    ask (witness 0 h) j = ask (witness 1 h) j := by decide

theorem two_fail (i : Idx) (next : Reply → Idx) :
    ∃ m n, pf m = 0 ∧ pf n ≠ 0 ∧ ask m i = ask n i ∧
      ask m (next (ask m i)) = ask n (next (ask n i)) := by
  obtain ⟨h,h0,h1,h2⟩ := adversary i (next (reply i))
  exact ⟨witness 0 h, witness 1 h, (opposite h).1, (opposite h).2,
    h0.trans h1.symm, by rw [h0,h1]; exact h2⟩

#print axioms collect
#print axioms four_fixed
#print axioms three_adaptive
#print axioms opposite
#print axioms three_fail
#print axioms two_fail

end Chapter14.Saving
