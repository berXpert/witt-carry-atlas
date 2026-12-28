import Dimension

namespace Chapter14.FixedPair

abbrev F := Fin 3
abbrev Pair := F × F
abbrev Four := Pair × Pair

def Injective {X : Type} (f : X → X) := ∀ x y, f x = f y → x = y

/-- Supplied matrix in prime order 11, 23. -/
def fixed (v : Pair) : Pair := (v.2, 2 * v.1)
def inverse (v : Pair) : Pair := (2 * v.2, v.1)

theorem invertible (v : Pair) : inverse (fixed v) = v ∧ fixed (inverse v) = v := by
  constructor <;> apply Prod.ext <;> simp only [inverse, fixed] <;> grind -lia -linarith only

private theorem cancel : ∀ a b c : F, a ≠ 0 → a*b = a*c → b = c := by decide

def scale (p x : Pair) : Pair := (p.1*x.1, p.2*x.2)
def Units (p : Pair) := p.1 ≠ 0 ∧ p.2 ≠ 0

theorem scaling {p : Pair} (hp : Units p) : Injective (scale p) := by
  intro x y h
  exact Prod.ext (cancel _ _ _ hp.1 (congrArg Prod.fst h))
    (cancel _ _ _ hp.2 (congrArg Prod.snd h))

theorem fixed_scaled (p q : Pair) (hp : Units p) (hq : Units q) :
    Injective (fun x => scale p (fixed (scale q x))) := by
  intro x y h
  apply scaling hq
  have eq := scaling hp _ _ h
  exact (invertible _).1.symm.trans ((congrArg inverse eq).trans (invertible _).1)

theorem four_support {r s u : Nat} (p q : Pair) (hp : Units p) (hq : Units q)
    (sections : 2 ≤ r) (kummer : r ≤ s) (comparison : s + u = 4)
    (minor : Injective (fun x => scale p (fixed (scale q x))) → 2 ≤ u) :
    r = 2 ∧ s = 2 ∧ u = 2 :=
  dimension (g := 4) (b := 2)
    ⟨sections, kummer, comparison, minor (fixed_scaled p q hp hq)⟩ (by decide)

/-- Alternating four-prime minor, normalized to entry (1,2) = 1.
    a,b,c,d are entries 13,14,23,24 and e is entry 34. -/
def block (a b c d e : F) (v : Four) : Four :=
  let x := v.1.1
  let y := v.1.2
  let z := v.2.1
  let t := v.2.2
  ((y+a*z+b*t, 0-x+c*z+d*t), (0-a*x-c*y+e*t, 0-b*x-d*y-e*z))

def schur (a b c d e : F) : F := e - a*d + b*c

variable (a b c d e : F)

/-- Eliminate the two forced outputs. -/
def reduce (w : Four) : Pair :=
  (w.2.1 - a*w.1.2 + c*w.1.1, w.2.2 - b*w.1.2 + d*w.1.1)

theorem elimination (v : Four) :
    reduce a b c d (block a b c d e v) =
      (schur a b c d e * v.2.2, 0 - schur a b c d e * v.2.1) := by
  apply Prod.ext <;> simp only [reduce, block, schur] <;> grind -lia -linarith only

theorem criterion : Injective (block a b c d e) ↔ schur a b c d e ≠ 0 := by
  constructor
  · intro inj h
    have eq : block a b c d e ((c,0-a),(1,0)) = block a b c d e ((0,0),(0,0)) := by
      unfold schur at h
      apply Prod.ext <;> apply Prod.ext <;> simp only [block] <;> grind -lia -linarith only
    exact absurd (congrArg Prod.snd (inj _ _ eq)) (by change (1,0) ≠ ((0,0) : Pair); decide)
  · intro nz x y eq
    have h := congrArg (reduce a b c d) eq
    rw [elimination, elimination] at h
    have et : x.2.2 = y.2.2 := cancel _ _ _ nz (congrArg Prod.fst h)
    have ez : x.2.1 = y.2.1 := by
      apply cancel _ _ _ nz
      have hs := congrArg Prod.snd h
      dsimp at hs
      grind -lia -linarith only
    have top := congrArg Prod.fst eq
    simp only [block, et, ez, Prod.mk.injEq] at top
    exact Prod.ext (Prod.ext (by grind -lia -linarith only) (by grind -lia -linarith only))
      (Prod.ext ez et)

theorem six_support {r s u : Nat} (nz : schur a b c d e ≠ 0)
    (sections : 2 ≤ r) (kummer : r ≤ s) (comparison : s + u = 6)
    (minor : Injective (block a b c d e) → 4 ≤ u) :
    r = 2 ∧ s = 2 ∧ u = 4 :=
  dimension (g := 6) (b := 4)
    ⟨sections, kummer, comparison, minor ((criterion a b c d e).mpr nz)⟩ (by decide)

-- Nonzero raw entry cancelled by the correction, then zero raw entry rescued.
example : ¬ Injective (block 1 0 0 1 1) := by rw [criterion]; decide
example : Injective (block 1 0 0 1 0) := by rw [criterion]; decide

#print axioms invertible
#print axioms fixed_scaled
#print axioms four_support
#print axioms elimination
#print axioms criterion
#print axioms six_support

end Chapter14.FixedPair
