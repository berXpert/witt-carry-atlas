import Failure

namespace Chapter14.Lift
open Projection

abbrev Res := Fin 4
abbrev Index (I : Type) := Sum I Res
variable {I : Type}

def join (u : Vec I) (v : Vec Res) : Vec (Index I) := Sum.elim u v
def neg {J : Type} (x : Vec J) : Vec J := fun i => 0 - x i

/-- Blocks act on columns. Only a right inverse and preservation of negatives
    by the two blocks in the first column are needed. -/
structure Blocks (I : Type) where
  U : Vec I → Vec I
  inv : Vec I → Vec I
  C : Vec Res → Vec I
  D : Vec I → Vec Res
  W : Vec Res → Vec Res
  solve : ∀ z, U (inv z) = z
  negU : ∀ z, U (neg z) = neg (U z)
  negD : ∀ z, D (neg z) = neg (D z)

variable (M : Blocks I) {B : Vec (Index I) → Vec (Index I) → F}

def ZeroSchur := ∀ v, M.W v = M.D (M.inv (M.C v))

/-- Compatibility of the pairing with the two block rows. -/
def Models (form : Vec (Index I) → Vec (Index I) → F) :=
  ∀ u v, (∀ i, M.U u i + M.C v i = 0) → (∀ j, M.D u j + M.W v j = 0) →
    ∀ y, form y (join u v) = 0

def lift (v : Vec Res) := join (neg (M.inv (M.C v))) v

theorem injective : Injective (lift M) := by
  intro v w h
  funext k
  exact congrFun h (.inr k)

theorem radical (laws : Laws B) (model : Models M B) (zero : ZeroSchur M)
    (v : Vec Res) : Rad B (lift M v) := by
  have cancel : ∀ a : F, (0 - a) + a = 0 := by decide
  intro y
  apply laws.swap
  apply model
  · intro i
    rw [M.negU, M.solve]
    exact cancel _
  · intro j
    rw [M.negD, zero v]
    exact cancel _

def unpack (p : Quad) : Vec Res
  | 0 => p.1
  | 1 => p.2.1
  | 2 => p.2.2.1
  | 3 => p.2.2.2

theorem failure (laws : Laws B) (model : Models M B) (zero : ZeroSchur M)
    (i j : Index I) : ¬ Retained B i j := by
  apply four laws (fun p => lift M (unpack p)) _ (fun p => radical M laws model zero _) i j
  intro p q h
  have eq := injective M _ _ h
  exact Prod.ext (congrFun eq 0) (Prod.ext (congrFun eq 1)
    (Prod.ext (congrFun eq 2) (congrFun eq 3)))

namespace Control

-- The pairing is the determinant of the two sums of forced and residual pairs.
abbrev J := Fin 2
def turn (x : Vec J) : Vec J := fun i => if i = 0 then x 1 else 0 - x 0
def front (v : Vec Res) : Vec J := fun i => if i = 0 then v 0 else v 1
def pad (z : Vec J) : Vec Res
  | 0 => z 0
  | 1 => z 1
  | 2 => 0
  | 3 => 0

def exampleBlocks : Blocks J where
  U := turn
  inv := fun z => fun i => if i = 0 then 0 - z 1 else z 0
  C := fun v => turn (front v)
  D := fun u => pad (turn u)
  W := fun v => pad (turn (front v))
  solve := by
    have nn : ∀ a : F, 0 - (0 - a) = a := by decide
    intro z
    funext i
    match i with
    | 0 => rfl
    | 1 => exact nn _
  negU := by
    intro z
    funext i
    match i with
    | 0 | 1 => rfl
  negD := by
    intro z
    funext i
    match i with
    | 0 | 1 | 2 | 3 => rfl

theorem control_zero : ZeroSchur exampleBlocks := by
  intro v
  change pad (exampleBlocks.C v) = pad (exampleBlocks.U (exampleBlocks.inv (exampleBlocks.C v)))
  rw [exampleBlocks.solve]

-- A nonzero column forces a nonzero correction at the first forced coordinate.
example : exampleBlocks.C (unpack (1,0,0,0)) 1 = 2 := by decide
example : exampleBlocks.W (unpack (1,0,0,0)) 1 = 2 := by decide
example : lift exampleBlocks (unpack (1,0,0,0)) (.inl 0) = 2 := by decide

abbrev V := Vec (Index J)
def a (x : V) := x (.inl 0) + x (.inr 0)
def b (x : V) := x (.inl 1) + x (.inr 1)
def form (x y : V) := a x * b y - b x * a y

-- Without the forced correction the same residual vector fails the kernel test.
example : form (join (fun _ => 0) (unpack (1,0,0,0)))
    (join (fun i => if i = 1 then 1 else 0) (fun _ => 0)) = 1 := by decide

private theorem da (x y : V) : a (diff x y) = a x - a y := by
  have h : ∀ u v w z : F, (u-v)+(w-z) = (u+w)-(v+z) := by decide
  exact h _ _ _ _

private theorem db (x y : V) : b (diff x y) = b x - b y := by
  have h : ∀ u v w z : F, (u-v)+(w-z) = (u+w)-(v+z) := by decide
  exact h _ _ _ _

set_option maxHeartbeats 1000000 in
theorem control_laws : Laws form where
  left := by
    have h : ∀ u v w z c d : F,
        (u-v)*c - (w-z)*d = (u*c-w*d) - (v*c-z*d) := by decide
    intro x y z
    unfold form
    rw [da, db]
    exact h _ _ _ _ _ _
  right := by
    have h : ∀ u v w z c d : F,
        c*(u-v) - d*(w-z) = (c*u-d*w) - (c*v-d*z) := by decide
    intro x y z
    unfold form
    rw [da, db]
    exact h _ _ _ _ _ _
  swap := by
    have h : ∀ u v w z : F, u*z-v*w = 0 → w*v-z*u = 0 := by decide
    intro x y
    exact h (a x) (b x) (a y) (b y)

theorem control_model : Models exampleBlocks form := by
  intro u v top _ y
  have h : ∀ x z : F, (0-x)+(0-z) = 0 → x+z = 0 := by decide
  have ha : a (join u v) = 0 := h (u 0) (v 0) (top 1)
  have hb : b (join u v) = 0 := top 0
  have hz : ∀ x z : F, x*0-z*0 = 0 := by decide
  unfold form
  rw [ha, hb]
  exact hz _ _

theorem control_failure (i j : Index J) : ¬ Retained form i j :=
  failure exampleBlocks control_laws control_model control_zero i j

end Control

#print axioms injective
#print axioms radical
#print axioms failure
#print axioms Control.control_failure

end Chapter14.Lift
