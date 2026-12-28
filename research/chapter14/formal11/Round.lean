import Std

namespace Chapter14.Round

abbrev F := Fin 3

/-- Rank certificate by enumeration of the image of a trit-linear map. -/
def Rank {X Y : Type} (M : X → Y) (t : Nat) :=
  ∃ ys : List Y, ys.Nodup ∧ ys.length = 3^t ∧ (∀ x, M x ∈ ys) ∧
    (∀ y ∈ ys, ∃ x, M x = y)

variable {X Y : Type}

private theorem count [DecidableEq Y] (xs ys : List Y) (nd : xs.Nodup)
    (sub : ∀ y ∈ xs, y ∈ ys) : xs.length ≤ ys.length := by
  induction xs generalizing ys with
  | nil => simp
  | cons a xs ih =>
    obtain ⟨ha, hn⟩ := List.nodup_cons.mp nd
    have ma := sub a (by simp)
    have rest := ih (ys.erase a) hn (by
      intro y hy
      have ne : y ≠ a := fun h => ha (h ▸ hy)
      exact (List.mem_erase_of_ne ne).mpr (sub y (by simp [hy])))
    have pos := List.length_pos_of_mem ma
    rw [List.length_erase_of_mem ma] at rest
    rw [List.length_cons]
    omega

/-- Adding a column maps (x,k) to M x + k v. Only translation by
    the three possible multiples and the identity at k=0 are needed. -/
def extend (M : X → Y) (shift : F → Y → Y) (x : X × F) := shift x.2 (M x.1)

theorem one_column {M : X → Y} {shift : F → Y → Y} {t s : Nat}
    (id0 : ∀ y, shift 0 y = y) (rect : Rank M t) (full : Rank (extend M shift) s) :
    t ≤ s ∧ s ≤ t+1 := by
  classical
  obtain ⟨xs, xn, xl, xc, xi⟩ := rect
  obtain ⟨ys, yn, yl, yc, yi⟩ := full
  constructor
  · apply (Nat.pow_le_pow_iff_right (a := 3) (by decide)).mp
    rw [← xl, ← yl]
    apply count _ _ xn
    intro y hy
    obtain ⟨x, rfl⟩ := xi y hy
    simpa only [extend, id0] using yc (x, 0)
  · let zs := xs ++ xs.map (shift 1) ++ xs.map (shift 2)
    have bound : ys.length ≤ zs.length := by
      apply count _ _ yn
      intro y hy
      obtain ⟨⟨x,k⟩, rfl⟩ := yi y hy
      simp only [zs, List.mem_append, List.mem_map, extend]
      match k with
      | 0 => exact .inl (.inl (by rw [id0]; exact xc x))
      | 1 => exact .inl (.inr ⟨_, xc x, rfl⟩)
      | 2 => exact .inr ⟨_, xc x, rfl⟩
    apply (Nat.pow_le_pow_iff_right (a := 3) (by decide)).mp
    simp only [zs, List.length_append, List.length_map, xl, yl] at bound
    rw [Nat.pow_succ]
    omega

theorem round_even {t s : Nat} (interval : t ≤ s ∧ s ≤ t+1) (even : s % 2 = 0) :
    s = t + t % 2 := by omega

theorem predict {M : X → Y} {shift : F → Y → Y} {t s u n d : Nat}
    (id0 : ∀ y, shift 0 y = y) (rect : Rank M t) (full : Rank (extend M shift) s)
    (even : s % 2 = 0) (eliminate : u = 4 + s) (comparison : d + u = 4 + n) :
    u = 4 + t + t % 2 ∧ d + (t + t % 2) = n := by
  have eq := round_even (one_column id0 rect full) even
  omega

-- The bound alone permits odd rank: adjoining one nonzero column to zero.
example : Rank (fun _ : Unit => (0 : F)) 0 :=
  ⟨[0], by decide, rfl, fun _ => by simp, by simp⟩

example : Rank (extend (fun _ : Unit => (0 : F)) (fun k y => y+k)) 1 := by
  refine ⟨[0,1,2], by decide, rfl, ?_, ?_⟩
  · have h : ∀ k : F, 0+k ∈ [0,1,2] := by decide
    exact fun x => h x.2
  · intro y _
    exact ⟨((),y), by simp only [extend]; grind -lia -linarith only⟩

abbrev Pair := F × F
abbrev Triple := F × F × F
abbrev Quad := F × F × F × F

-- Retained row order 47,61,59,71. Only the first three lifts are supplied.
def low (x : Triple) : Quad :=
  let (a,b,c) := x
  (2*b+c,a+2*c,2*a+b,b+2*c)

def high (x : Triple) : Quad :=
  let (a,b,c) := x
  (c,c,2*a+2*b,2*b+2*c)

def pairs := [0,1,2].flatMap fun a : F => [0,1,2].map fun b : F => (a,b)
def triples := [0,1,2].flatMap fun a : F => pairs.map fun p => (a,p)

set_option maxHeartbeats 1000000 in
theorem singular_rank : Rank low 2 := by
  let f := fun p : Pair => low (p.1,p.2,0)
  refine ⟨pairs.map f, by decide +revert, rfl, ?_, ?_⟩
  · rintro ⟨a,b,c⟩
    have all : ∀ i j : F, (i,j) ∈ pairs := by decide
    apply List.mem_map.mpr
    refine ⟨_, all (a-c) (b-c), ?_⟩
    simp only [f, low, Prod.mk.injEq]
    grind -lia -linarith only
  · intro y hy
    obtain ⟨p, _, rfl⟩ := List.mem_map.mp hy
    exact ⟨(p.1,p.2,0), rfl⟩

set_option maxHeartbeats 1000000 in
theorem successful_rank : Rank high 3 := by
  refine ⟨triples.map high, by decide, rfl, ?_, ?_⟩
  · have all : ∀ i j k : F, (i,j,k) ∈ triples := by decide
    exact fun x => List.mem_map.mpr ⟨x, all _ _ _, rfl⟩
  · intro y hy
    obtain ⟨p, _, rfl⟩ := List.mem_map.mp hy
    exact ⟨p, rfl⟩

/-- Arbitrary missing fourth trit column. -/
def shiftBy (v : Quad) (k : F) (y : Quad) : Quad :=
  (y.1+k*v.1, y.2.1+k*v.2.1, y.2.2.1+k*v.2.2.1, y.2.2.2+k*v.2.2.2)

theorem shift_zero (v y : Quad) : shiftBy v 0 y = y := by
  rcases y with ⟨a,b,c,d⟩
  simp only [shiftBy, Prod.mk.injEq]
  grind -lia -linarith only

theorem singular (v : Quad) {s u d : Nat}
    (full : Rank (extend low (shiftBy v)) s) (even : s % 2 = 0)
    (eliminate : u = 4+s) (comparison : d+u = 10) :
    s = 2 ∧ u = 6 ∧ d = 4 := by
  have h := predict (n := 6) (shift_zero v) singular_rank full even eliminate comparison
  omega

theorem successful (v : Quad) {s u d : Nat}
    (full : Rank (extend high (shiftBy v)) s) (even : s % 2 = 0)
    (eliminate : u = 4+s) (comparison : d+u = 10) :
    s = 4 ∧ u = 8 ∧ d = 2 := by
  have h := predict (n := 6) (shift_zero v) successful_rank full even eliminate comparison
  omega

#print axioms one_column
#print axioms round_even
#print axioms predict
#print axioms singular_rank
#print axioms successful_rank
#print axioms singular
#print axioms successful

end Chapter14.Round
