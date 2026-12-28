import Std

namespace Chapter14.Projection

abbrev F := Fin 3
abbrev Pair := F × F
abbrev Vec (I : Type) := I → F

def Injective {X Y : Type} (f : X → Y) := ∀ x y, f x = f y → x = y

private def pairs : List Pair :=
  [(0,0),(0,1),(0,2),(1,0),(1,1),(1,2),(2,0),(2,1),(2,2)]

private theorem covers (f : Pair → Pair) (inj : Injective f)
    (xs ys : List Pair) (nd : xs.Nodup) (len : xs.length = ys.length)
    (sub : ∀ x ∈ xs, f x ∈ ys) (t : Pair) (mem : t ∈ ys) :
    ∃ x, f x = t := by
  induction xs generalizing ys with
  | nil =>
    cases ys <;> simp_all
  | cons a xs ih =>
    obtain ⟨ha, hn⟩ := List.nodup_cons.mp nd
    by_cases h : t = f a
    · exact ⟨a, h.symm⟩
    have ma := sub a (by simp)
    apply ih (ys.erase (f a)) hn
    · rw [List.length_erase_of_mem ma, ← len, List.length_cons]
      omega
    · intro x hx
      have ne : f x ≠ f a := fun eq => ha (inj x a eq ▸ hx)
      exact (List.mem_erase_of_ne ne).mpr (sub x (by simp [hx]))
    · exact (List.mem_erase_of_ne h).mpr mem

private theorem onto (f : Pair → Pair) (inj : Injective f) (t : Pair) :
    ∃ x, f x = t := by
  have all : ∀ q : Pair, q ∈ pairs := by
    have h : ∀ a b : F, (a,b) ∈ pairs := by decide
    exact fun q => h q.1 q.2
  exact covers f inj pairs pairs (by decide) rfl (fun x _ => all _) t (all _)

variable {I : Type}
def diff (x y : Vec I) : Vec I := fun i => x i - y i
def proj (i j : I) (x : Vec I) : Pair := (x i, x j)
def Rad (B : Vec I → Vec I → F) (x : Vec I) := ∀ y, B x y = 0

/-- Only the subtraction and zero-symmetry laws of an alternating form are used. -/
structure Laws (B : Vec I → Vec I → F) : Prop where
  left : ∀ x y z, B (diff x y) z = B x z - B y z
  right : ∀ x y z, B x (diff y z) = B x y - B x z
  swap : ∀ x y, B x y = 0 → B y x = 0

/-- A bijective enumeration by F₃². No choice of linear basis is needed. -/
structure Plane (B : Vec I → Vec I → F) (R : Pair → Vec I) : Prop where
  inj : Injective R
  rad : ∀ p, Rad B (R p)
  full : ∀ x, Rad B x → ∃ p, R p = x

def Retained (B : Vec I → Vec I → F) (i j : I) :=
  ∀ x, proj i j x = (0,0) → (∀ y, proj i j y = (0,0) → B x y = 0) →
    x = fun _ => 0

private theorem sub_zero : ∀ a b : F, a - b = 0 ↔ a = b := by decide
private theorem zero_sub : ∀ a : F, a - 0 = a := by decide

private theorem deleted (i j : I) (x y : Vec I) (h : proj i j x = proj i j y) :
    proj i j (diff x y) = (0,0) := by
  exact Prod.ext ((sub_zero _ _).mpr (congrArg Prod.fst h))
    ((sub_zero _ _).mpr (congrArg Prod.snd h))

variable {B : Vec I → Vec I → F} {R : Pair → Vec I}

theorem projection_iff (laws : Laws B) (plane : Plane B R) (i j : I) :
    Retained B i j ↔ Injective (fun p => proj i j (R p)) := by
  constructor
  · intro good p q eq
    have h := good _ (deleted i j (R p) (R q) eq) (by
      intro y _
      rw [laws.left, plane.rad p y, plane.rad q y, zero_sub])
    apply plane.inj
    funext k
    exact (sub_zero _ _).mp (congrFun h k)
  · intro inj x hx orth
    have rad : Rad B x := by
      intro y
      obtain ⟨p, hp⟩ := onto _ inj (proj i j y)
      have h := orth _ (deleted i j y (R p) hp.symm)
      rwa [laws.right, laws.swap _ _ (plane.rad p x), zero_sub] at h
    obtain ⟨p, rfl⟩ := plane.full x rad
    have z : Rad B (fun _ => 0) := by
      intro y
      have eq : diff (R p) (R p) = (fun _ => 0) := by
        funext k
        exact (sub_zero _ _).mpr rfl
      rw [← eq, laws.left, plane.rad p y]
      rfl
    obtain ⟨q, hq⟩ := plane.full _ z
    have eq : p = q := inj p q (by dsimp; rw [hq]; exact hx)
    exact eq ▸ hq

/-- false = A, true = B. Permit independent nonzero scalings. -/
def readAxis (side : Bool) (a : F) (p : Pair) : F :=
  a * (if side then p.2 else p.1)

private theorem cancel : ∀ a x y : F, a ≠ 0 → a*x = a*y → x = y := by decide

theorem axes (s t : Bool) (a b : F) (ha : a ≠ 0) (hb : b ≠ 0) :
    Injective (fun p => (readAxis s a p, readAxis t b p)) ↔ s ≠ t := by
  constructor
  · intro h eq
    subst t
    cases s
    · exact absurd (h (0,0) (0,1) rfl) (by decide)
    · exact absurd (h (0,0) (1,0) rfl) (by decide)
  · intro ne p q eq
    have x := cancel a _ _ ha (congrArg Prod.fst eq)
    have y := cancel b _ _ hb (congrArg Prod.snd eq)
    cases s <;> cases t
    · exact absurd rfl ne
    · exact Prod.ext x y
    · exact Prod.ext y x
    · exact absurd rfl ne

theorem deletion_iff (laws : Laws B) (plane : Plane B R) (i j : I)
    (s t : Bool) (a b : F) (ha : a ≠ 0) (hb : b ≠ 0)
    (hi : ∀ p, R p i = readAxis s a p) (hj : ∀ p, R p j = readAxis t b p) :
    Retained B i j ↔ s ≠ t := by
  rw [projection_iff laws plane]
  have eq : (fun p => proj i j (R p)) = fun p => (readAxis s a p, readAxis t b p) :=
    funext fun p => Prod.ext (hi p) (hj p)
  rw [eq]
  exact axes s t a b ha hb

-- Both directions across octics and both same-octic failures.
example : Injective (fun p => (readAxis false 1 p, readAxis true 2 p)) :=
  (axes _ _ _ _ (by decide) (by decide)).mpr (by decide)
example : Injective (fun p => (readAxis true 2 p, readAxis false 1 p)) :=
  (axes _ _ _ _ (by decide) (by decide)).mpr (by decide)
example : ¬ Injective (fun p => (readAxis false 1 p, readAxis false 2 p)) :=
  fun h => (axes _ _ _ _ (by decide) (by decide)).mp h rfl
example : ¬ Injective (fun p => (readAxis true 2 p, readAxis true 1 p)) :=
  fun h => (axes _ _ _ _ (by decide) (by decide)).mp h rfl

#print axioms projection_iff
#print axioms axes
#print axioms deletion_iff

end Chapter14.Projection
