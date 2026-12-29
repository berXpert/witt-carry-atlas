import Std

/-! Joint support of three quotient tests in Chapter 19. -/
namespace WittCarryAtlas.RR13

abbrev Triple := Fin 3 × Fin 3 × Fin 3

/-- Representatives with first nonzero entry one, in RR12 order. -/
def directions : List Triple :=
  [(0,0,1), (0,1,0), (0,1,1), (0,1,2),
   (1,0,0), (1,0,1), (1,0,2), (1,1,0), (1,1,1), (1,1,2),
   (1,2,0), (1,2,1), (1,2,2)]

/-- v gives the three weights at one occupied site. -/
def hit (v d : Triple) : Nat :=
  if v.1*d.1 + v.2.1*d.2.1 + v.2.2*d.2.2 = 0 then 0 else 1

def support (vs : List Triple) (d : Triple) : Nat :=
  (vs.map (fun v => hit v d)).sum

theorem nine : ∀ x y z : Fin 3, (x,y,z) ≠ (0,0,0) →
    (directions.map (hit (x,y,z))).sum = 9 := by decide +kernel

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

theorem incidence (vs : List Triple) (nz : ∀ v ∈ vs, v ≠ (0,0,0)) :
    (directions.map (support vs)).sum = 9 * vs.length := by
  induction vs with
  | nil => rfl
  | cons v vs ih =>
    obtain ⟨x,y,z⟩ := v
    rw [split, nine x y z (nz _ (by simp)), ih (fun v h => nz v (by simp [h]))]
    simp only [List.length_cons]
    omega

/-- The thirteen lower bounds are supplied by the external RR12 argument. -/
def cost (d : Triple) : Nat :=
  if d.2.2 = 0 then (if d.2.1 = 0 then 15 else 20)
  else (if d.1 = 0 then 24 else 30)

private theorem total (vs ds : List Triple)
    (h : ∀ d ∈ ds, cost d ≤ support vs d) :
    (ds.map cost).sum ≤ (ds.map (support vs)).sum := by
  induction ds with
  | nil => exact Nat.le_refl _
  | cons d ds ih =>
    simp only [List.map_cons, List.sum_cons]
    exact Nat.add_le_add (h d (by simp)) (ih (fun e he => h e (by simp [he])))

theorem joint_bound (vs : List Triple) (nz : ∀ v ∈ vs, v ≠ (0,0,0))
    (h : ∀ d ∈ directions, cost d ≤ support vs d) : 37 ≤ vs.length := by
  have lower := total vs directions h
  have costs : (directions.map cost).sum = 327 := by decide
  rw [costs, incidence vs nz] at lower
  omega

end WittCarryAtlas.RR13
