import Std

/-! Cyclic derivative of the Artin test. Integer identities only. -/

namespace ArtinTest

abbrev Row := Nat → Int

def acc (z : Row) : Row
  | 0 => 0
  | k+1 => acc z k + z k

def diff (w : Row) : Row := fun j => w (j+1) - w j

def D (z : Row) : Row := acc fun j => -(j : Int) * z j

def Aug (N : Nat) (z : Row) := (N : Int) ∣ acc z N

/-- Both the row and its first difference wrap at N. Only indices below N
are tested, with the wrap conditions providing the two required boundary values. -/
def Twice (N : Nat) (z : Row) :=
  ∃ f : Row, (N : Int) ∣ f N - f 0 ∧ (N : Int) ∣ diff f N - diff f 0 ∧
    ∀ j, j < N → (N : Int) ∣ z j - diff (diff f) j

theorem primitive (z : Row) : diff (acc z) = z := by
  funext j
  simp [diff, acc]
  omega

theorem telescope (w : Row) (N : Nat) : acc (diff w) N = w N - w 0 := by
  induction N with
  | zero => simp [acc]
  | succ n ih =>
    rw [acc, ih]
    unfold diff
    omega

/-- Exact summation by parts before reduction, including the boundary term. -/
theorem weighted (w : Row) (N : Nat) : D (diff w) N = acc w N - N * w N + (w N - w 0) := by
  induction N with
  | zero => simp [D, acc]
  | succ n ih =>
    change D (diff w) n + -(n : Int)*diff w n = _
    rw [ih, Int.natCast_succ]
    change _ = (acc w n + w n) - ((n : Int)+1)*w (n+1) + (w (n+1) - w 0)
    unfold diff
    rw [Int.neg_mul, Int.mul_sub, Int.add_mul, Int.one_mul]
    omega

theorem lift_change (M : Int) (N : Nat) (z y : Row)
    (h : ∀ j, j < N → M ∣ z j - y j) :
    M ∣ acc z N - acc y N ∧ M ∣ D z N - D y N := by
  induction N with
  | zero => simp [D, acc]
  | succ n ih =>
    obtain ⟨a,b⟩ := ih fun j hj => h j (by omega)
    have last := h n (by omega)
    constructor
    · change M ∣ acc z n + z n - (acc y n + y n)
      rw [show acc z n + z n - (acc y n + y n) =
        (acc z n - acc y n) + (z n - y n) by omega]
      exact Int.dvd_add a last
    · change M ∣ D z n + -(n : Int)*z n - (D y n + -(n : Int)*y n)
      rw [show D z n + -(n : Int)*z n - (D y n + -(n : Int)*y n) =
        (D z n - D y n) - (n : Int)*(z n-y n) by grind]
      exact Int.dvd_sub b (Int.dvd_mul_of_dvd_right last)

/-- The scalar projection of the group-ring derivative identity. -/
theorem derivative {N : Nat} {z w : Row}
    (wrap : (N : Int) ∣ w N - w 0)
    (h : ∀ j, j < N → (N : Int) ∣ z j - diff w j) :
    (N : Int) ∣ D z N - acc w N := by
  have v := (lift_change N N z (diff w) h).2
  rw [weighted] at v
  have r := Int.dvd_sub (Int.dvd_add v wrap) (Int.dvd_mul_right (N : Int) (w N))
  rwa [show D z N - (acc w N - (N : Int)*w N + (w N - w 0)) +
      (w N - w 0) - (N : Int)*w N =
    D z N - acc w N by omega] at r

/-- The two moments detect exactly the image of the second cyclic difference. -/
theorem image (N : Nat) (z : Row) :
    Twice N z ↔ Aug N z ∧ (N : Int) ∣ D z N := by
  constructor
  · rintro ⟨f,wrap,wrap',same⟩
    have a := (lift_change N N z (diff (diff f)) same).1
    have d := derivative wrap' same
    rw [telescope] at a d
    exact ⟨by unfold Aug; simpa only [Int.sub_add_cancel] using Int.dvd_add a wrap',
           by simpa only [Int.sub_add_cancel] using Int.dvd_add d wrap⟩
  · rintro ⟨a,b⟩
    refine ⟨acc (acc z), ?_, ?_, ?_⟩
    · have h := derivative (N := N) (z := z) (w := acc z)
        (by simpa [acc] using (show (N : Int) ∣ acc z N from a))
        (by intro j _; simp [primitive])
      have r := Int.dvd_sub b h
      rw [show D z N - (D z N - acc (acc z) N) = acc (acc z) N by omega] at r
      simpa [acc] using r
    · rw [primitive]
      simpa [acc] using (show (N : Int) ∣ acc z N from a)
    · intro j _
      simp [primitive]

theorem linear (z y : Row) (c : Int) (N : Nat) :
    acc (fun j => z j - c*y j) N = acc z N - c*acc y N ∧
    D (fun j => z j - c*y j) N = D z N - c*D y N := by
  induction N with
  | zero => simp [D, acc]
  | succ n ih =>
    obtain ⟨a,b⟩ := ih
    constructor
    · change acc (fun j => z j - c*y j) n + (z n-c*y n) = acc z n + z n - c*(acc y n + y n)
      rw [a]
      grind
    · change D (fun j => z j - c*y j) n + -(n : Int)*(z n-c*y n) =
        D z n + -(n : Int)*z n - c*(D y n + -(n : Int)*y n)
      rw [b]
      grind

/-- Test changes with the same calibration up to c are detected by the
second-difference criterion. No trace primitive is needed in the test. -/
theorem compare_rows {N : Nat} {z y : Row} (c : Int) (a : Aug N z) (b : Aug N y) :
    Twice N (fun j => z j - c*y j) ↔ (N : Int) ∣ D z N - c*D y N := by
  rw [image, (linear z y c N).2]
  refine and_iff_right ?_
  unfold Aug
  rw [(linear z y c N).1]
  exact Int.dvd_sub a (Int.dvd_mul_of_dvd_right b)

/-- A difference primitive is enough to evaluate trace and augmentation.
Apply to each test separately and compare the resulting trace calibrations. -/
theorem trace_test {N : Nat} {z w : Row} {t : Int}
    (wrap : (N : Int) ∣ w N - w 0)
    (h : ∀ j, j < N → (N : Int) ∣ z j - diff w j)
    (tr : (N : Int) ∣ acc w N - t) :
    Aug N z ∧ (N : Int) ∣ D z N - t := by
  have a := (lift_change N N z (diff w) h).1
  rw [telescope] at a
  have b := Int.dvd_add (derivative wrap h) tr
  refine ⟨?_, ?_⟩
  · unfold Aug
    simpa only [Int.sub_add_cancel] using Int.dvd_add a wrap
  · rwa [show D z N - acc w N + (acc w N - t) = D z N - t by omega] at b

theorem test_change {N : Nat} {z y : Row} {c t : Int}
    (a : Aug N z) (b : Aug N y)
    (zc : (N : Int) ∣ D z N - c*t) (yc : (N : Int) ∣ D y N - t) :
    Twice N (fun j => z j - c*y j) := by
  rw [compare_rows c a b]
  have q : (N : Int) ∣ c*(D y N-t) := Int.dvd_mul_of_dvd_right yc
  have r := Int.dvd_sub zc q
  rwa [show D z N - c*t - c*(D y N-t) = D z N - c*D y N by grind] at r

/-- A sparse row representing a prescribed derivative. -/
def spike (t : Int) : Row
  | 0 => t
  | 1 => -t
  | _+2 => 0

theorem spike_moments (t : Int) (r : Nat) :
    acc (spike t) (r+2) = 0 ∧ D (spike t) (r+2) = t := by
  induction r with
  | zero => simp [D, acc, spike]; omega
  | succ r ih =>
    change acc (spike t) (r+2) + spike t (r+2) = 0 ∧
      D (spike t) (r+2) + -((r+2 : Nat) : Int) * spike t (r+2) = t
    simp [ih.1, ih.2, spike]

theorem normal_form {N : Nat} (size : 2 ≤ N) {z : Row} (aug : Aug N z) (t : Int) :
    Twice N (fun j => z j - spike t j) ↔ (N : Int) ∣ D z N - t := by
  obtain ⟨a,b⟩ : acc (spike t) N = 0 ∧ D (spike t) N = t := by
    have h := spike_moments t (N-2)
    rwa [show N-2+2 = N by omega] at h
  simpa [b] using compare_rows (y := spike t) 1 aug (by simp [Aug,a])

def M (n : Nat) : Int := 3^n

/-- A unit modulo 3 cancels at every power. -/
theorem cancel {a b : Int} (n : Nat) (unit : ¬ 3 ∣ b)
    (h : M n ∣ a*b) : M n ∣ a := by
  induction n with
  | zero => exact Int.one_dvd _
  | succ n ih =>
    have eq : M (n+1) = M n * 3 := Int.pow_succ _ _
    rw [eq] at h
    obtain ⟨c,r⟩ := ih (Int.dvd_trans (Int.dvd_mul_right _ _) h)
    rw [r,Int.mul_assoc] at h
    have hc := Int.dvd_of_mul_dvd_mul_left (Int.pow_ne_zero (by decide)) h
    have t : 3 ∣ c := by
      rw [Int.dvd_iff_emod_eq_zero,Int.mul_emod] at hc
      rw [Int.dvd_iff_emod_eq_zero] at unit ⊢
      rcases (show c%3 = 0 ∨ c%3 = 1 ∨ c%3 = 2 by omega) with h0|h1|h2
      · exact h0
      · rw [h1,Int.one_mul,Int.emod_emod] at hc
        contradiction
      · rcases (show b%3 = 1 ∨ b%3 = 2 by omega) with hb|hb <;>
          rw [h2,hb] at hc <;> contradiction
    rw [eq,r]
    exact Int.mul_dvd_mul_left _ t

/-- X is the evaluation with the unit denominator cleared and a is its
calibrated scale for u = 1. The sign hypothesis selects u = 2 mod 3. -/
theorem square {n : Nat} {X a u : Int}
    (unit : ¬ 3 ∣ a) (sign : 3 ∣ u-2)
    (link : M n ∣ X-a*u) :
    M n ∣ X*X - (2*a)*(2*a) ↔ M n ∣ u-2 := by
  have t : M n ∣ (X-a*u)*(X+a*u) := Int.dvd_mul_of_dvd_left link
  have e : X*X - (2*a)*(2*a) - (X-a*u)*(X+a*u) = (u-2)*(u+2)*a*a := by grind
  constructor
  · intro h
    have g := Int.dvd_sub h t
    rw [e] at g
    exact cancel n (b := u+2) (by omega) (cancel n unit (cancel n unit g))
  · intro h
    have g : M n ∣ (u-2)*(u+2)*a*a :=
      Int.dvd_mul_of_dvd_left (Int.dvd_mul_of_dvd_left (Int.dvd_mul_of_dvd_left h))
    rw [← e] at g
    simpa only [Int.sub_add_cancel] using Int.dvd_add g t

/-- The test can be calibrated by any unit, so no division of the local
test class is required. Here a absorbs the calibration. -/
theorem artin {n : Nat} {z w : Row} {t a b u : Int}
    (unit : ¬ 3 ∣ a) (sign : 3 ∣ u-2)
    (wrap : M n ∣ w (3^n) - w 0)
    (row : ∀ j, j < 3^n → M n ∣ z j - diff w j)
    (tr : M n ∣ acc w (3^n) - t)
    (fact : M n ∣ b*t-a*u) :
    M n ∣ (b*D z (3^n))*(b*D z (3^n)) - (2*a)*(2*a) ↔ M n ∣ u-2 := by
  have cast : ((3^n : Nat) : Int) = M n := by simp [M]
  have g : M n ∣ D z (3^n) - t := by
    rw [← cast] at wrap row tr ⊢
    exact (trace_test wrap row tr).2
  apply square unit sign
  have prod : M n ∣ b*(D z (3^n)-t) := Int.dvd_mul_of_dvd_right g
  have v := Int.dvd_add prod fact
  rwa [show b*(D z (3^n)-t) + (b*t-a*u) = b*D z (3^n)-a*u by grind] at v

theorem strip {n s : Nat} {x y : Int} (h : M (s+n) ∣ M s*x-M s*y) :
    M n ∣ x-y := by
  rw [show M (s+n) = M s * M n by unfold M; rw [Int.pow_add], ← Int.mul_sub] at h
  exact Int.dvd_of_mul_dvd_mul_left (Int.pow_ne_zero (by decide)) h

/-- If a nonprimitive calibration contributes 3^s, strip that factor
before squaring. Only s extra input trits are needed. -/
theorem normalize_first {n s : Nat} {X a u : Int}
    (unit : ¬ 3 ∣ a) (sign : 3 ∣ u-2)
    (link : M (s+n) ∣ X - M s*(a*u)) :
    ∃ x, X = M s*x ∧
      (M n ∣ x*x - (2*a)*(2*a) ↔ M n ∣ u-2) := by
  have small : M s ∣ M (s+n) := by
    unfold M
    rw [Int.pow_add]
    exact Int.dvd_mul_right _ _
  have hx : M s ∣ X := by
    simpa only [Int.sub_add_cancel] using
      Int.dvd_add (Int.dvd_trans small link) (Int.dvd_mul_right (M s) (a*u))
  obtain ⟨x,r⟩ := hx
  rw [r] at link
  exact ⟨x,r,square unit sign (strip link)⟩

/-- A raw square comparison at precision 2s+n is equivalent to n scalar
digits for a calibration containing 3^s. -/
theorem raw_square {n s : Nat} {x a u : Int}
    (unit : ¬ 3 ∣ a) (sign : 3 ∣ u-2)
    (link : M n ∣ x-a*u) :
    M (s+s+n) ∣ (M s*x)*(M s*x) - (2*M s*a)*(2*M s*a) ↔ M n ∣ u-2 := by
  rw [show (M s*x)*(M s*x) - (2*M s*a)*(2*M s*a) =
    M (s+s)*(x*x) - M (s+s)*((2*a)*(2*a)) by
       rw [show M (s+s) = M s * M s by unfold M; rw [Int.pow_add]]
       grind]
  constructor
  · intro h
    exact (square unit sign link).mp (strip h)
  · intro h
    have p := (square unit sign link).mpr h
    rw [← Int.mul_sub, show M (s+s+n) = M (s+s)*M n by unfold M; rw [Int.pow_add]]
    exact Int.mul_dvd_mul_left _ p

theorem loss_example :
    M 3 ∣ 15*15-6*6 ∧ ¬ M 2 ∣ 5*5-2*2 ∧ ¬ M 2 ∣ 5-2 := by decide

/-- No coherence of the test rows, calibration, or trace lifts is required. -/
theorem cofinal (u : Nat → Int)
    (coherent : ∀ n k, n ≤ k → M n ∣ u k-u n)
    (sign : ∀ k, 3 ∣ u k-2)
    (tests : ∀ n, ∃ k, n ≤ k ∧ ∃ X a : Int,
        ¬ 3 ∣ a ∧ M k ∣ X-a*u k ∧ M k ∣ X*X-(2*a)*(2*a)) :
    ∀ n, M n ∣ u n-2 := by
  intro n
  obtain ⟨k,large,X,a,ha,link,ok⟩ := tests n
  have h := (square ha (sign k) link).mp ok
  have sub : M n ∣ M k := by
    refine ⟨M (k-n), ?_⟩
    unfold M
    rw [← Int.pow_add, show n+(k-n) = k by omega]
  have r := Int.dvd_sub (Int.dvd_trans sub h) (coherent n k large)
  rwa [show u k-2-(u k-u n) = u n-2 by omega] at r

/-- One of the two sparse representatives suffices even without an
orientation choice for the derivative. -/
theorem two_rows {n : Nat} {z : Row} {t : Int} (size : 2 ≤ 3^n)
    (unit : ¬ 3 ∣ t) (aug : Aug (3^n) z) :
    M n ∣ D z (3^n)*D z (3^n)-t*t ↔
    Twice (3^n) (fun j => z j - spike t j) ∨
    Twice (3^n) (fun j => z j - spike (-t) j) := by
  rw [normal_form size aug, normal_form size aug, Int.sub_neg,
      show ((3^n : Nat) : Int) = M n by simp [M]]
  generalize D z (3^n) = x
  rw [show x*x-t*t = (x-t)*(x+t) by grind]
  constructor
  · intro h
    by_cases hp : 3 ∣ x+t
    · right
      rw [Int.mul_comm] at h
      exact cancel n (by omega) h
    · exact Or.inl (cancel n hp h)
  · rintro (h|h)
    · exact Int.dvd_mul_of_dvd_left h
    · exact Int.dvd_mul_of_dvd_right h

#print axioms primitive
#print axioms telescope
#print axioms weighted
#print axioms lift_change
#print axioms derivative
#print axioms image
#print axioms linear
#print axioms compare_rows
#print axioms trace_test
#print axioms test_change
#print axioms spike_moments
#print axioms normal_form
#print axioms cancel
#print axioms square
#print axioms artin
#print axioms strip
#print axioms normalize_first
#print axioms raw_square
#print axioms loss_example
#print axioms cofinal
#print axioms two_rows

end ArtinTest
