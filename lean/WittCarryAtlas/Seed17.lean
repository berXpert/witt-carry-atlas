import Std

/-!
Chapter 17. The finite-state consequences of the two-seed calculation.
The arithmetic input for actual Witt words is the unformalized series
argument in research/chapter17/ancestry/README.md. We prove the digit
calculus generically, exposing that input in `Realizes`.
-/

namespace WittCarryAtlas.Seed17

inductive Root where
  | r120 | r210

inductive Digit where
  | one | two
  deriving DecidableEq

inductive Residue where
  | zero | one | two
  deriving DecidableEq

abbrev Block := Digit × Digit

def value : Digit → Nat
  | .one => 1
  | .two => 2

def code : Residue → Nat
  | .zero => 0
  | .one => 1
  | .two => 2

def seed : Digit → Residue
  | .one => .one
  | .two => .two

def step : Residue → Digit → Residue
  | .zero, .one => .two
  | .zero, .two => .one
  | .one, .one => .zero
  | .one, .two => .two
  | .two, .one => .one
  | .two, .two => .zero

theorem step_mod_three (r : Residue) (p : Digit) :
    code (step r p) = (code r + 3 - value p) % 3 := by
  cases r <;> cases p <;> decide

def beta (b : Digit) (xs : List Block) : Residue :=
  (xs.map Prod.fst).foldl step (seed b)

theorem beta_start (b : Digit) : beta b [] = seed b := rfl

theorem beta_append (b p q : Digit) (xs : List Block) :
    beta b (xs ++ [(p,q)]) = step (beta b xs) p := by
  simp [beta, List.foldl_append]

def depth (n : Nat) : Nat := 8 * 3^n

theorem depth_next (n : Nat) : depth (n+1) = 3 * depth n := by
  simp [depth, Nat.pow_succ, Nat.mul_comm, Nat.mul_assoc]

theorem quarter (n : Nat) : depth n / 4 = 2 * 3^n := by
  unfold depth
  omega

def predictedGap (b : Digit) (xs : List Block) : Nat :=
  if beta b xs = .zero then 0 else depth xs.length / 4

/-- The precise external input: the measured absolute child-order gap
equals the predicted gap on the two seed families. -/
def Realizes (gap : Root → Digit → List Block → Nat) : Prop :=
  ∀ a b xs, gap a b xs = predictedGap b xs

section
variable {gap : Root → Digit → List Block → Nat} (h : Realizes gap)
include h

theorem flag_iff (a : Root) (b : Digit) (xs : List Block) :
    gap a b xs ≠ 0 ↔ beta b xs ≠ .zero := by
  rw [h, predictedGap, quarter]
  have hp : 0 < 3^xs.length := Nat.pow_pos (by decide)
  split <;> simp_all <;> omega

theorem ignores_second_digits (a a' : Root) (b : Digit) (xs ys : List Block)
    (he : xs.map Prod.fst = ys.map Prod.fst) :
    gap a b xs = gap a' b ys := by
  have hl : xs.length = ys.length := by simpa using congrArg List.length he
  simp only [h a b xs, h a' b ys, predictedGap, beta, he, hl]
  rfl

theorem opposite_flags (a a' : Root) (b b' : Digit) (xs ys : List Block)
    (hne : ¬ (gap a b xs ≠ 0 ↔ gap a' b' ys ≠ 0)) :
    b ≠ b' ∨ xs.map Prod.fst ≠ ys.map Prod.fst := by
  by_cases hb : b = b'
  · subst b'
    exact Or.inr fun he => hne (by rw [ignores_second_digits h a a' b xs ys he])
  · exact Or.inl hb

theorem triples_when_active (a : Root) (b p q : Digit) (xs : List Block)
    (h₀ : beta b xs ≠ .zero) (h₁ : step (beta b xs) p ≠ .zero) :
    gap a b (xs ++ [(p,q)]) = 3 * gap a b xs := by
  simp only [h a b xs, h a b (xs ++ [(p,q)]), predictedGap, beta_append, if_neg h₀, if_neg h₁, quarter]
  simp [Nat.pow_succ, Nat.mul_comm, Nat.mul_left_comm]
end

/-- Number of positive leaves under r after k arbitrary unit pairs.
The four summands represent 11, 12, 21 and 22. -/
def count : Nat → Residue → Nat
  | 0, r => if r = .zero then 0 else 1
  | k+1, r => count k (step r .one) + count k (step r .one) +
               count k (step r .two) + count k (step r .two)

theorem count_symmetry (k : Nat) : count k .one = count k .two := by
  induction k with
  | zero => rfl
  | succ k ih =>
    simp only [count, step]
    omega

theorem count_sum (k : Nat) : count k .zero + 2 * count k .one = 2 * 4^k := by
  induction k with
  | zero => rfl
  | succ k ih =>
    have hs := count_symmetry k
    simp only [count, step, Nat.pow_succ]
    omega

/-- Two roots, each with two choices for b. -/
def positive (k : Nat) : Nat := 2 * (count k .one + count k .two)
def population (k : Nat) : Nat := 4 * 4^k

theorem census_recurrence (k : Nat) : positive (k+1) + 2 * positive k = 4 * population k := by
  have hs := count_sum k
  have he := count_symmetry k
  simp only [positive, population, count, step]
  omega

theorem positive_twelve : positive 4 = 704 := by decide
theorem positive_fourteen : positive 5 = 2688 := by decide


/-- The actual four-way enumeration used to interpret count. -/
def tails : Nat → List (List Block)
  | 0 => [[]]
  | k+1 =>
    (tails k).map (List.cons (.one,.one)) ++ (tails k).map (List.cons (.one,.two)) ++
    (tails k).map (List.cons (.two,.one)) ++ (tails k).map (List.cons (.two,.two))

theorem tails_occurrence (k : Nat) (xs : List Block) :
    (tails k).countP (fun ys => decide (ys = xs)) = if xs.length = k then 1 else 0 := by
  induction k generalizing xs with
  | zero => cases xs <;> simp [tails]
  | succ k ih =>
    cases xs with
    | nil => simp [tails, List.countP_map, Function.comp_def]
    | cons d ds =>
      obtain ⟨p,q⟩ := d
      cases p <;> cases q <;>
        simp [tails, List.countP_map, Function.comp_def, ih]

def active (r : Residue) (xs : List Block) : Bool :=
  decide ((xs.map Prod.fst).foldl step r ≠ .zero)

theorem count_eq_enumeration (k : Nat) (r : Residue) :
    (tails k).countP (active r) = count k r := by
  induction k generalizing r with
  | zero => cases r <;> rfl
  | succ k ih =>
    simp only [tails, List.countP_map, List.countP_append, count]
    rw [← ih (step r .one), ← ih (step r .two)]
    rfl

theorem realized_count {gap : Root → Digit → List Block → Nat} (h : Realizes gap)
    (a : Root) (b : Digit) (k : Nat) :
    (tails k).countP (fun xs => decide (gap a b xs ≠ 0)) = count k (seed b) := by
  rw [← count_eq_enumeration]
  apply List.countP_congr
  intro xs _
  simp [active, flag_iff h, beta]

end WittCarryAtlas.Seed17
