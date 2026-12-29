import Std

/-! Plane tests on readable depth classes. The plane rows and class partition
are supplied by the RR6 enumeration. -/
namespace WittCarryAtlas.RR6

abbrev T := Fin 3

/-- Polynomials in the two plane coordinates of total degree at most three. -/
inductive Cubic : (T → T → T) → Prop where
  | monomial (a b : Fin 4) (h : a.val + b.val ≤ 3) :
      Cubic (fun i j => i ^ a.val * j ^ b.val)
  | scale {f} (x : T) : Cubic f → Cubic (fun i j => x * f i j)
  | add {f g} : Cubic f → Cubic g → Cubic (fun i j => f i j + g i j)

def total (f : T → T → T) : T :=
  (f 0 0 + f 0 1 + f 0 2) + (f 1 0 + f 1 1 + f 1 2) + (f 2 0 + f 2 1 + f 2 2)

theorem total_zero {f : T → T → T} (h : Cubic f) : total f = 0 := by
  have dist : ∀ x y z : T, x*y + x*z = x*(y+z) := by decide
  have swap : ∀ x y z w : T, x+y+(z+w) = (x+z)+(y+w) := by decide
  induction h with
  | monomial a b h =>
    have test : ∀ x y : Fin 4, x.val + y.val ≤ 3 →
        total (fun i j => i ^ x.val * j ^ y.val) = 0 := by decide +kernel
    exact test a b h
  | @scale f x _ ih =>
    have eq : total (fun i j => x * f i j) = x * total f := by simp only [total, dist]
    rw [eq, ih]
    exact (by decide : ∀ x : T, x * 0 = 0) x
  | @add f g _ _ ih ik =>
    have triple : ∀ x y z w u v : T, x+y+(z+w)+(u+v) = (x+z+u)+(y+w+v) := by
      intro x y z w u v
      rw [swap x y z w, swap (x+z) (y+w)]
    have eq : total (fun i j => f i j + g i j) = total f + total g := by
      unfold total
      rw [triple (f 0 0), triple (f 1 0), triple (f 2 0), triple]
    rw [eq, ih, ik]
    rfl

/-- Given values p at 30618 and q at all later classes, square the
first graph coefficient z to recover the indicator of 30618. -/
theorem interpolate : ∀ p q z : T, q + (p-q)*z^2 = if z = 0 then q else p := by
  decide

/-- Each pair (i,j) encodes a row with 2 at i and 1 at j, zero elsewhere.
Indices start at 0. The order follows the full-cut plane output. -/
def equalRows : List (Fin 9 × Fin 9) :=
  [(3,4),(2,7),(2,6),(2,4),(1,8),(1,7),(1,5)]

def oppositeRows : List (Fin 6 × Fin 6) :=
  [(2,3),(1,5),(1,4),(1,3)]

def Passes {n : Nat} (rows : List (Fin n × Fin n)) (f : Fin n → T) : Prop :=
  ∀ e ∈ rows, 2 * f e.1 + f e.2 = 0

theorem edge : ∀ a b : T, 2*a+b = 0 ↔ a = b := by decide

/-- The first coordinate is free and every later value equals the second. -/
def Form {n : Nat} (f : Fin (n+2) → T) : Prop :=
  ∀ i, f i = if i = 0 then f 0 else f 1

theorem equal_kernel (f : Fin 9 → T) : Passes equalRows f ↔ Form f := by
  simp only [Passes, equalRows, List.forall_mem_cons, edge]
  constructor
  · rintro ⟨a,b,c,d,e,g,h,_⟩ i
    have t := b.trans g.symm
    match i with
    | 0 => rfl
    | 1 => rfl
    | 2 => exact t
    | 3 => exact a.trans (d.symm.trans t)
    | 4 => exact d.symm.trans t
    | 5 => exact h.symm
    | 6 => exact c.symm.trans t
    | 7 => exact g.symm
    | 8 => exact e.symm
  · intro h
    exact ⟨(h 3).trans (h 4).symm, (h 2).trans (h 7).symm, (h 2).trans (h 6).symm,
      (h 2).trans (h 4).symm, (h 8).symm, (h 7).symm, (h 5).symm, by simp⟩

theorem opposite_kernel (f : Fin 6 → T) : Passes oppositeRows f ↔ Form f := by
  simp only [Passes, oppositeRows, List.forall_mem_cons, edge]
  constructor
  · rintro ⟨a,b,c,d,_⟩ i
    match i with
    | 0 => rfl
    | 1 => rfl
    | 2 => exact a.trans d.symm
    | 3 => exact d.symm
    | 4 => exact c.symm
    | 5 => exact b.symm
  · intro h
    exact ⟨(h 2).trans (h 3).symm, (h 5).symm, (h 4).symm, (h 3).symm, by simp⟩

/-- Coarsening can merge any later classes, provided class zero remains separate. -/
theorem projected {n m : Nat} {rows : List (Fin (n+2) × Fin (n+2))}
    (kernel : ∀ f, Passes rows f ↔ Form f)
    (p : Fin (n+2) → Fin (m+2)) (onto : ∀ j, ∃ i, p i = j)
    (first : ∀ i, p i = 0 ↔ i = 0) (f : Fin (m+2) → T) :
    Passes rows (f ∘ p) ↔ Form f := by
  rw [kernel]
  constructor
  · intro h j
    by_cases hj : j = 0
    · simp [hj]
    rw [if_neg hj]
    obtain ⟨i,rfl⟩ := onto j
    obtain ⟨k,hk⟩ := onto 1
    have hi := (not_congr (first i)).mp hj
    have hn : k ≠ 0 := (not_congr (first k)).mp (by rw [hk]; simp)
    have ei := h i
    have ek := h k
    rw [if_neg hi] at ei
    rw [if_neg hn] at ek
    rw [← hk]
    exact ei.trans ek.symm
  · intro h i
    by_cases hi : i = 0
    · simp [hi]
    rw [if_neg hi]
    have h1 : (1 : Fin (n+2)) ≠ 0 := by simp
    simp only [Function.comp_apply]
    rw [h (p i), h (p 1), if_neg ((not_congr (first i)).mpr hi), if_neg ((not_congr (first 1)).mpr h1)]

end WittCarryAtlas.RR6
