import Projection

namespace Chapter14.Projection

/-- Remove the occupied value at each step of an injection. -/
private theorem count {X : Type} (f : X → Pair) (inj : Injective f)
    (xs : List X) (ys : List Pair) (nd : xs.Nodup)
    (sub : ∀ x ∈ xs, f x ∈ ys) : xs.length ≤ ys.length := by
  induction xs generalizing ys with
  | nil => simp
  | cons a xs ih =>
    obtain ⟨ha, hn⟩ := List.nodup_cons.mp nd
    have ma := sub a (by simp)
    have rest := ih (ys.erase (f a)) hn (by
      intro x hx
      have ne : f x ≠ f a := fun eq => ha (inj x a eq ▸ hx)
      exact (List.mem_erase_of_ne ne).mpr (sub x (by simp [hx])))
    have pos := List.length_pos_of_mem ma
    rw [List.length_erase_of_mem ma] at rest
    rw [List.length_cons]
    omega

variable {I : Type} {B : Vec I → Vec I → F}

/-- No dimension or spanning hypothesis is needed for this direction. -/
theorem separates (laws : Laws B) {i j : I} (good : Retained B i j)
    {x y : Vec I} (hx : Rad B x) (hy : Rad B y) (eq : proj i j x = proj i j y) :
    x = y := by
  have zero : ∀ a b : F, a - b = 0 ↔ a = b := by decide
  have h := good (diff x y)
    (Prod.ext ((zero _ _).mpr (congrArg Prod.fst eq))
              ((zero _ _).mpr (congrArg Prod.snd eq)))
    (by
      intro z _
      rw [laws.left, hx z, hy z]
      rfl)
  funext k
  exact (zero _ _).mp (congrFun h k)

/-- R can label any distinct radical vectors. In particular one can take
    X to be the radical subtype and R to be its inclusion. -/
theorem too_many (laws : Laws B) {X : Type} (R : X → Vec I)
    (inj : Injective R) (rad : ∀ p, Rad B (R p))
    (xs : List X) (nd : xs.Nodup) (big : 9 < xs.length) (i j : I) :
    ¬ Retained B i j := by
  intro good
  let ys : List Pair := [(0,0),(0,1),(0,2),(1,0),(1,1),(1,2),(2,0),(2,1),(2,2)]
  have all : ∀ a b : F, (a,b) ∈ ys := by decide
  have h := count (fun x => proj i j (R x))
    (fun x y eq => inj x y (separates laws good (rad x) (rad y) eq))
    xs ys nd (fun x _ => all _ _)
  exact Nat.not_lt_of_ge (show xs.length ≤ 9 from h) big

theorem radical_limit (laws : Laws B) (xs : List {x // Rad B x})
    (nd : xs.Nodup) (big : 9 < xs.length) (i j : I) : ¬ Retained B i j :=
  too_many laws Subtype.val (fun _ _ h => Subtype.ext h) (fun x => x.property) xs nd big i j


abbrev Quad := F × F × F × F

theorem four (laws : Laws B) (R : Quad → Vec I)
    (inj : Injective R) (rad : ∀ p, Rad B (R p)) (i j : I) : ¬ Retained B i j :=
  too_many laws R inj rad
    [(0,0,0,0),(0,0,0,1),(0,0,0,2),(0,0,1,0),(0,0,2,0),
     (0,1,0,0),(0,2,0,0),(1,0,0,0),(2,0,0,0),(1,1,1,1)]
    (by decide) (by decide) i j

/-- The four-coordinate zero Schur block as a standalone pairing. -/
theorem zero_block (i j : Fin 4) :
    ¬ Retained (fun _ _ => 0) i j := by
  let R : Quad → Vec (Fin 4) := fun p k =>
    match k with
    | 0 => p.1
    | 1 => p.2.1
    | 2 => p.2.2.1
    | 3 => p.2.2.2
  apply four _ R _ (fun _ _ => rfl)
  · exact ⟨fun _ _ _ => rfl, fun _ _ _ => rfl, fun _ _ _ => rfl⟩
  · intro p q eq
    exact Prod.ext (congrFun eq 0) (Prod.ext (congrFun eq 1)
      (Prod.ext (congrFun eq 2) (congrFun eq 3)))

#print axioms separates
#print axioms too_many
#print axioms radical_limit
#print axioms four
#print axioms zero_block

end Chapter14.Projection
