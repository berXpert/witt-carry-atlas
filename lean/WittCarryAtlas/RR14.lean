import Std

/-! Projective line sums for joint support in Chapter 19. -/
namespace WittCarryAtlas.RR14

abbrev Triple := Fin 3 × Fin 3 × Fin 3

/-- Same normalization and order as RR12 and RR13. -/
def directions : List Triple :=
  [(0,0,1), (0,1,0), (0,1,1), (0,1,2),
   (1,0,0), (1,0,1), (1,0,2), (1,1,0), (1,1,1), (1,1,2),
   (1,2,0), (1,2,1), (1,2,2)]

def hit (v d : Triple) : Nat :=
  if v.1*d.1 + v.2.1*d.2.1 + v.2.2*d.2.2 = 0 then 0 else 1

def line (t : Triple) : List Triple := directions.filter (fun d => hit t d == 0)

def support (vs : List Triple) (d : Triple) : Nat :=
  (vs.map (fun v => hit v d)).sum

/-- A nonzero column lies in the class of t exactly when it is t or -t. -/
def parallel (t v : Triple) : Bool :=
  v == t || v == (-t.1, -t.2.1, -t.2.2)

def multiplicity (t : Triple) (vs : List Triple) : Nat :=
  (vs.filter (parallel t)).length

theorem four : ∀ t : Triple, t ≠ (0,0,0) → (line t).length = 4 := by
  rintro ⟨a,b,c⟩
  exact (show ∀ x y z : Fin 3, (x,y,z) ≠ (0,0,0) → (line (x,y,z)).length = 4
    by decide +kernel) a b c

set_option maxHeartbeats 2000000 in
theorem column : ∀ t v : Triple, t ≠ (0,0,0) → v ≠ (0,0,0) →
    ((line t).map (hit v)).sum = (if parallel t v then 0 else 3) := by
  rintro ⟨a,b,c⟩ ⟨d,e,f⟩
  exact (show ∀ i j k x y z : Fin 3, (i,j,k) ≠ (0,0,0) → (x,y,z) ≠ (0,0,0) →
      ((line (i,j,k)).map (hit (x,y,z))).sum = (if parallel (i,j,k) (x,y,z) then 0 else 3)
    by decide +kernel) a b c d e f

private theorem split (ds : List Triple) (v : Triple) (vs : List Triple) :
    (ds.map (support (v :: vs))).sum =
      (ds.map (hit v)).sum + (ds.map (support vs)).sum := by
  induction ds with
  | nil => rfl
  | cons d ds ih =>
    simp only [List.map_cons, List.sum_cons, ih]
    unfold support
    simp only [List.map_cons, List.sum_cons]
    omega

theorem line_sum (t : Triple) (ht : t ≠ (0,0,0))
    (vs : List Triple) (nz : ∀ v ∈ vs, v ≠ (0,0,0)) :
    ((line t).map (support vs)).sum + 3 * multiplicity t vs = 3 * vs.length := by
  induction vs with
  | nil =>
    have empty : ∀ ds : List Triple, (ds.map (support [])).sum = 0 := by
      intro ds
      induction ds with
      | nil => rfl
      | cons d ds ih => simp [ih, support]
    simp [empty, multiplicity]
  | cons v vs ih =>
    have h := ih (fun w hw => nz w (by simp [hw]))
    rw [split, column t v ht (nz v (by simp))]
    unfold multiplicity at *
    cases e : parallel t v <;> simp [e] <;> omega

theorem line_support (t : Triple) (ht : t ≠ (0,0,0))
    (vs : List Triple) (nz : ∀ v ∈ vs, v ≠ (0,0,0)) :
    ((line t).map (support vs)).sum = 3 * (vs.length - multiplicity t vs) := by
  have h := line_sum t ht vs nz
  omega

theorem grid_filter (t : Triple) (ht : t ≠ (0,0,0))
    (vs : List Triple) (nz : ∀ v ∈ vs, v ≠ (0,0,0)) (size : vs.length = 14) :
    ((line t).map (support vs)).sum % 3 = 0 ∧
    ((line t).map (support vs)).sum ≤ 42 := by
  have h := line_sum t ht vs nz
  omega

theorem inversion (t : Triple) (ht : t ≠ (0,0,0))
    (vs : List Triple) (nz : ∀ v ∈ vs, v ≠ (0,0,0)) :
    multiplicity t vs = vs.length - ((line t).map (support vs)).sum / 3 := by
  have h := line_sum t ht vs nz
  omega

end WittCarryAtlas.RR14
