import Std

/-!
Signed cancellation by ternary carries. All streams are integer lifts.
The residue pattern of E34 is a hypothesis, not an interpolation theorem.
-/

namespace SignedTransport

/-- The analytic pair (a,b) and regulator pair (x,y), plus first. -/
structure Quad where
  a : Int
  b : Int
  x : Int
  y : Int

def det (p : Quad) : Int := p.a * p.y - p.b * p.x

def lift (p : Quad) (m : Int) (d : Quad) : Quad :=
  ⟨p.a + m*d.a, p.b + m*d.b, p.x + m*d.x, p.y + m*d.y⟩

def linear (p d : Quad) : Int :=
  d.a * p.y + p.a * d.y - d.b * p.x - p.b * d.x

def passes (n : Nat) (p : Quad) : Prop := (3 : Int)^n ∣ det p

/-- Only interpreted as an exact carry when passes n p holds. -/
def carry (n : Nat) (p : Quad) : Int := det p / 3^n

def pattern (p : Quad) : Prop :=
  3 ∣ p.a - 2 ∧ 3 ∣ p.b ∧ 3 ∣ p.x - 1 ∧ 3 ∣ p.y

theorem expand (p d : Quad) (m : Int) :
    det (lift p m d) = det p + m * (linear p d + m * det d) := by
  unfold det linear lift
  dsimp only
  grind

theorem factor {n : Nat} {p : Quad} (h : passes n p) (d : Quad) :
    det (lift p (3^n) d) = 3^n * (carry n p + linear p d + 3^n * det d) := by
  have hc : 3^n * carry n p = det p := Int.mul_ediv_cancel_of_dvd h
  rw [expand]
  grind

/-- The exact update includes the quadratic term, even when it is
invisible in the single-trit test. -/
theorem update {n : Nat} {p : Quad} (h : passes n p) (d : Quad)
    (hs : passes (n+1) (lift p (3^n) d)) :
    3 * carry (n+1) (lift p (3^n) d) = carry n p + linear p d + 3^n * det d := by
  have he : 3^(n+1) * carry (n+1) (lift p (3^n) d) = det (lift p (3^n) d) :=
    Int.mul_ediv_cancel_of_dvd hs
  rw [Int.pow_succ, Int.mul_assoc, factor h] at he
  exact Int.eq_of_mul_eq_mul_left (Int.pow_ne_zero (by decide)) he

theorem three_dvd {n : Nat} (hn : 1 ≤ n) : (3 : Int) ∣ 3^n := by
  cases n with
  | zero => omega
  | succ k => exact ⟨3^k, by rw [Int.pow_succ, Int.mul_comm]⟩

theorem step {n : Nat} {p : Quad} (hn : 1 ≤ n) (h : passes n p) (d : Quad) :
    passes (n+1) (lift p (3^n) d) ↔ 3 ∣ carry n p + linear p d := by
  unfold passes
  rw [factor h, Int.pow_succ, Int.mul_dvd_mul_iff_left (Int.pow_ne_zero (by decide))]
  have hd : 3 ∣ 3^n * det d := Int.dvd_mul_of_dvd_left (three_dvd hn)
  omega

/-- Preservation of the first trit for arbitrary lifts. -/
theorem keep {n : Nat} {p : Quad} (hn : 1 ≤ n) (hp : pattern p) (d : Quad) :
    pattern (lift p (3^n) d) := by
  obtain ⟨s, hs⟩ := three_dvd hn
  obtain ⟨⟨i, hi⟩, ⟨j, hj⟩, ⟨k, hk⟩, ⟨l, hl⟩⟩ := hp
  refine ⟨⟨i+s*d.a, ?_⟩, ⟨j+s*d.b, ?_⟩, ⟨k+s*d.x, ?_⟩, ⟨l+s*d.y, ?_⟩⟩ <;>
    simp only [lift] <;> grind

theorem initial {p : Quad} (hp : pattern p) : passes 1 p := by
  unfold passes det
  rw [Int.pow_one]
  exact Int.dvd_sub (Int.dvd_mul_of_dvd_right hp.2.2.2) (Int.dvd_mul_of_dvd_left hp.2.1)

theorem reduce {p : Quad} (hp : pattern p) (d : Quad) :
    3 ∣ linear p d - (2*d.y - d.b) := by
  obtain ⟨⟨i, hi⟩, ⟨j, hj⟩, ⟨k, hk⟩, ⟨l, hl⟩⟩ := hp
  refine ⟨d.a*l + i*d.y - d.b*k - j*d.x, ?_⟩
  unfold linear
  grind

/-- Exactly one residue of the next analytic minus digit works. -/
theorem next_digit {n : Nat} {p : Quad} (hn : 1 ≤ n) (h : passes n p)
    (hp : pattern p) (d : Quad) :
    passes (n+1) (lift p (3^n) d) ↔ d.b % 3 = (carry n p + 2*d.y) % 3 := by
  rw [step hn h]
  have := reduce hp d
  omega

/-- Any n-trit compatible pair with the given first trit has a good
and a bad extension with the same next digits in the other three slots. -/
theorem sharp {n : Nat} {p : Quad} (hn : 1 ≤ n) (h : passes n p)
    (hp : pattern p) (i k l : Int) :
    let j := (carry n p + 2*l) % 3
    0 ≤ j ∧ j < 3 ∧ passes (n+1) (lift p (3^n) ⟨i,j,k,l⟩) ∧
      ¬ passes (n+1) (lift p (3^n) ⟨i,(j+1)%3,k,l⟩) := by
  dsimp only
  rw [next_digit hn h hp, next_digit hn h hp]
  dsimp only
  omega

/-- Arbitrary integer representatives, indexed by the number of known trits.
Level zero is unused. There is no assumption of determinant divisibility. -/
structure Stream where
  level : Nat → Quad
  digit : Nat → Quad
  lifts : ∀ n, 1 ≤ n → level (n+1) = lift (level n) (3^n) (digit n)

def cancels (s : Stream) : Prop := ∀ n, 1 ≤ n → passes n (s.level n)

/-- An induction over positive precision. -/
theorem onward {P : Nat → Prop} (base : P 1)
    (advance : ∀ n, 1 ≤ n → P n → P (n+1)) :
    ∀ n, 1 ≤ n → P n := by
  intro n hn
  cases n with
  | zero => omega
  | succ n =>
    induction n with
    | zero => exact base
    | succ n ih => exact advance (n+1) (by omega) (ih (by omega))

theorem all_iff (s : Stream) :
    cancels s ↔ passes 1 (s.level 1) ∧
      ∀ n, 1 ≤ n → 3 ∣ carry n (s.level n) + linear (s.level n) (s.digit n) := by
  constructor
  · intro h
    refine ⟨h 1 (by decide), ?_⟩
    intro n hn
    rw [← step hn (h n hn), ← s.lifts n hn]
    exact h (n+1) (by omega)
  · rintro ⟨h, digits⟩
    refine onward (P := fun n => passes n (s.level n)) h ?_
    intro n hn hp
    rw [s.lifts n hn, step hn hp]
    exact digits n hn

/-- The E34 first trit makes both new plus digits invisible at this step.
The preceding carry must still be computed on the full prefix. -/
theorem signed_iff (s : Stream) (hp : pattern (s.level 1)) :
    cancels s ↔ ∀ n, 1 ≤ n →
      (s.digit n).b % 3 = (carry n (s.level n) + 2*(s.digit n).y) % 3 := by
  have pat : ∀ n, 1 ≤ n → pattern (s.level n) := by
    refine onward (P := fun n => pattern (s.level n)) hp ?_
    intro n hn h
    rw [s.lifts n hn]
    exact keep hn h _
  constructor
  · intro h n hn
    rw [← next_digit hn (h n hn) (pat n hn), ← s.lifts n hn]
    exact h (n+1) (by omega)
  · intro digits
    refine onward (P := fun n => passes n (s.level n)) (initial hp) ?_
    intro n hn h
    rw [s.lifts n hn, next_digit hn h (pat n hn)]
    exact digits n hn

/-- A certificate by integer recurrence alone. No test of a higher-level
determinant occurs in the right-hand side. -/
theorem recurrence (s : Stream) :
    cancels s ↔ ∃ c : Nat → Int, det (s.level 1) = 3*c 1 ∧
      ∀ n, 1 ≤ n → 3*c (n+1) = c n + linear (s.level n) (s.digit n) +
        3^n * det (s.digit n) := by
  constructor
  · intro h
    refine ⟨fun n => carry n (s.level n), ?_, ?_⟩
    · have he : 3^1 * carry 1 (s.level 1) = det (s.level 1) :=
        Int.mul_ediv_cancel_of_dvd (h 1 (by decide))
      rw [Int.pow_one] at he
      exact he.symm
    · intro n hn
      dsimp only
      rw [s.lifts n hn]
      apply update (h n hn)
      rw [← s.lifts n hn]
      exact h (n+1) (by omega)
  · rintro ⟨c, base, recurrenceStep⟩
    have certificate : ∀ n, 1 ≤ n → det (s.level n) = 3^n * c n := by
      refine onward (P := fun n => det (s.level n) = 3^n * c n) ?_ ?_
      · dsimp only [Int.pow_one]
        exact base
      · intro n hn ih
        rw [s.lifts n hn, expand, ih, Int.pow_succ, Int.mul_assoc, recurrenceStep n hn]
        grind
    intro n hn
    exact ⟨c n, certificate n hn⟩

/-- Conditional check at four trits. Discarding the carry would incorrectly
reject the actual fifth trits, and accept the zero extension. -/
theorem fifth :
    let p : Quad := ⟨47,69,64,75⟩
    pattern p ∧ passes 4 p ∧ carry 4 p = -11 ∧
    passes 5 (lift p 81 ⟨0,0,1,1⟩) ∧ ¬ passes 5 (lift p 81 ⟨0,0,0,0⟩) := by
  unfold pattern passes
  decide

/-- Equal ten-trit prefixes admit all-precision cancellation at a
different scalar. The entries are literal integers in this example. -/
theorem alternate_scalar :
    let m : Int := 3^10
    let p : Quad := ⟨6608,44538,3304,22269⟩
    let q := lift p m ⟨3304,22269,0,0⟩
    det q = 0 ∧ q.a = (2+m)*q.x ∧ q.b = (2+m)*q.y ∧
      ¬ (3 : Int)^11 ∣ q.a - 2*q.x := by
  decide

#print axioms expand
#print axioms factor
#print axioms update
#print axioms three_dvd
#print axioms step
#print axioms keep
#print axioms initial
#print axioms reduce
#print axioms next_digit
#print axioms sharp
#print axioms onward
#print axioms all_iff
#print axioms signed_iff
#print axioms recurrence
#print axioms fifth
#print axioms alternate_scalar

end SignedTransport
