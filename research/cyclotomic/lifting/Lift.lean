import Std

/-! Three-child distribution and the next Artin trit. Integer identities only. -/

namespace ArtinLift

abbrev Row := Nat → Int

def acc (z : Row) : Row
  | 0 => 0
  | k+1 => acc z k + z k

def D (z : Row) : Row := acc fun i => -(i : Int) * z i

def shift (z : Row) (N : Nat) : Row := fun i => z (N+i)

/-- Integer representatives need only add up modulo N in each fiber. -/
def Child (N : Nat) (z y r : Row) :=
  ∀ i, i < N → y i + shift y N i + shift y (N+N) i = z i + (N : Int)*r i

def carry (N : Nat) (y r : Row) : Int :=
  D r N - acc (shift y N) N - 2*acc (shift y (N+N)) N

theorem split_acc (z : Row) (N k : Nat) :
    acc z (N+k) = acc z N + acc (shift z N) k := by
  induction k with
  | zero => simp [acc]
  | succ k ih => rw [Nat.add_succ, acc, ih]; simp [shift, acc, Int.add_assoc]

theorem split_D (z : Row) (N k : Nat) :
    D z (N+k) = D z N + D (shift z N) k - (N : Int)*acc (shift z N) k := by
  induction k with
  | zero => simp [D, acc]
  | succ k ih =>
    simp only [D, acc] at ih ⊢
    unfold shift at *
    grind

theorem fiber_sum {N : Nat} {z y r : Row} (h : Child N z y r) (k : Nat) (hk : k ≤ N) :
    acc y k + acc (shift y N) k + acc (shift y (N+N)) k = acc z k + (N : Int)*acc r k ∧
    D y k + D (shift y N) k + D (shift y (N+N)) k = D z k + (N : Int)*D r k := by
  induction k with
  | zero => simp [D, acc]
  | succ k ih =>
    obtain ⟨ha,hd⟩ := ih (by omega)
    have hi := h k hk
    simp only [D, acc] at hd ⊢
    grind

/-- Exact derivative transition with the correction for representative changes. -/
theorem transition {N : Nat} {z y r : Row} (h : Child N z y r) :
    acc y (3*N) = acc z N + (N : Int)*acc r N ∧
    D y (3*N) = D z N + (N : Int)*carry N y r := by
  obtain ⟨ha,hd⟩ := fiber_sum h N (by omega)
  rw [show 3*N = N+N+N by omega, split_acc, split_acc y N N, split_D, split_D y N N,
    Int.natCast_add]
  unfold carry
  grind

theorem cancel {M x : Int} (hm : M ≠ 0) : 3*M ∣ M*x ↔ 3 ∣ x := by
  rw [Int.mul_comm 3 M]
  exact ⟨Int.dvd_of_mul_dvd_mul_left hm, Int.mul_dvd_mul_left M⟩

/-- The raw exponent reverses orientation between adjacent levels. -/
theorem exponent {M p c j j' d k v w C : Int} (hm : M ≠ 0)
    (old : p*j-c*v = M*k) (step : j' = -j+M*d) (row : w = v+M*C) :
    3*M ∣ p*j'+c*w ↔ 3 ∣ p*d+c*C-k := by
  rw [show p*j'+c*w = M*(p*d+c*C-k) by grind]
  exact cancel hm

/-- h is the inverse of p modulo 3M. Every matching exponent reduces to
the negative of the parent, and exactly one new trit is possible. -/
theorem unique_exponent {M p c j j' h k v w C : Int}
    (inv : 3*M ∣ h*p-1) (old : p*j-c*v = M*k) (row : w = v+M*C) :
    3*M ∣ p*j'+c*w ↔ 3*M ∣ j' - (-j + M*(h*(k-c*C))) := by
  constructor
  · intro test
    have a : 3*M ∣ h*(p*j'+c*w) := Int.dvd_mul_of_dvd_right test
    have b : 3*M ∣ (h*p-1)*(j'+j) := Int.dvd_mul_of_dvd_left inv
    rw [show j' - (-j + M*(h*(k-c*C))) = h*(p*j'+c*w) - (h*p-1)*(j'+j) by grind]
    exact Int.dvd_sub a b
  · intro test
    have a : 3*M ∣ p*(j' - (-j + M*(h*(k-c*C)))) := Int.dvd_mul_of_dvd_right test
    have b : 3*M ∣ (h*p-1)*(M*(k-c*C)) := Int.dvd_mul_of_dvd_left inv
    rw [show p*j'+c*w = p*(j' - (-j + M*(h*(k-c*C)))) + (h*p-1)*(M*(k-c*C)) by grind]
    exact Int.dvd_add a b

/-- 13.12 input exponents. This checks arithmetic on the supplied values. -/
theorem recorded :
    (5 : Int) = -1+3*2 ∧ (13 : Int) = -5+9*2 ∧
    (3 : Int) ∣ 1^2-1360^2*1 ∧ (9 : Int) ∣ 5^2-1360^2*7 ∧
    (27 : Int) ∣ 13^2-1360^2*16 := by decide

/-- b*D = 2*a with moving lifts for both calibration factors. -/
theorem next_digit {M a b f g k v C : Int} (hm : M ≠ 0) (ht : 3 ∣ M)
    (old : b*v-2*a = M*k) :
    3*M ∣ (b+M*f)*(v+M*C)-2*(a+M*g) ↔ 3 ∣ k+b*C+f*v-2*g := by
  rw [show (b+M*f)*(v+M*C)-2*(a+M*g) = M*((k+b*C+f*v-2*g)+M*(f*C)) by grind,
    cancel hm]
  have h : 3 ∣ M*(f*C) := Int.dvd_mul_of_dvd_left ht
  exact ⟨fun hh => by simpa using Int.dvd_sub hh h, fun hh => Int.dvd_add hh h⟩

def size (n : Nat) := 3^(n+1)
def modulus (n : Nat) := (size n : Int)

theorem size_step (n : Nat) : size (n+1) = 3*size n := by
  unfold size
  rw [Nat.pow_succ 3 (n+1), Nat.mul_comm]

theorem mod_step (n : Nat) : modulus (n+1) = 3*modulus n := by
  simp [modulus, size_step]

theorem mod_props (n : Nat) : modulus n ≠ 0 ∧ 3 ∣ modulus n := by
  induction n with
  | zero => decide
  | succ n ih =>
    rw [mod_step]
    exact ⟨Int.mul_ne_zero (by decide) ih.1, Int.dvd_mul_right 3 _⟩

/-- A conditional induction starting at N = 3. Each test concerns a single
new trit, including the quotient k discarded at the preceding level. -/
theorem all_levels (z r : Nat → Row) (a b f g : Row)
    (rows : ∀ n, Child (size n) (z n) (z (n+1)) (r n))
    (sa : ∀ n, a (n+1) = a n + modulus n * g n)
    (sb : ∀ n, b (n+1) = b n + modulus n * f n)
    (base : modulus 0 ∣ b 0 * D (z 0) (size 0) - 2*a 0) :
    (∀ n, modulus n ∣ b n * D (z n) (size n) - 2*a n) ↔
    (∀ n k, b n * D (z n) (size n) - 2*a n = modulus n*k →
      3 ∣ k + b n * carry (size n) (z (n+1)) (r n) + f n * D (z n) (size n) - 2*g n) := by
  have step (n : Nat) (k : Int) (hk : b n * D (z n) (size n) - 2*a n = modulus n*k) :
      (modulus (n+1) ∣ b (n+1) * D (z (n+1)) (size (n+1)) - 2*a (n+1)) ↔
      (3 ∣ k + b n * carry (size n) (z (n+1)) (r n) + f n * D (z n) (size n) - 2*g n) := by
    rw [size_step, mod_step, (transition (rows n)).2, sa, sb]
    exact next_digit (mod_props n).1 (mod_props n).2 hk
  constructor
  · exact fun h n k hk => (step n k hk).mp (h (n+1))
  · intro h n
    induction n with
    | zero => exact base
    | succ n ih =>
      obtain ⟨k,hk⟩ := ih
      exact (step n k hk).mpr (h n k hk)

/-- Redistribute c from child N to child zero, preserving each parent exactly. -/
def fork (N : Nat) (z : Row) (c : Int) : Row :=
  fun i => if i < N then z i + (if i = 0 then c else 0) else if i = N then -c else 0

theorem fork_child {N : Nat} (hn : 0 < N) (z : Row) (c : Int) :
    Child N z (fork N z c) (fun _ => 0) := by
  intro i hi
  simp only [shift, fork]
  grind

theorem acc_zero (N : Nat) : acc (fun _ => 0) N = 0 := by
  induction N <;> simp_all [acc]

theorem acc_spike (N : Nat) (c : Int) :
    acc (fun i => if i = 0 then c else 0) (N+1) = c := by
  induction N <;> simp_all [acc]

theorem fork_carry {N : Nat} (hn : 0 < N) (z : Row) (c : Int) :
    carry N (fork N z c) (fun _ => 0) = c := by
  have s : shift (fork N z c) N = fun i => if i = 0 then -c else 0 := by
    funext i
    simp [shift, fork]
    omega
  have t : shift (fork N z c) (N+N) = fun _ => 0 := by
    funext i
    simp only [shift, fork]
    grind
  unfold carry
  rw [s, t]
  cases N with
  | zero => omega
  | succ n => simp [D, acc_zero, acc_spike]

/-- Any entire sequence of derivative carries occurs for exact distributions. -/
def tower (z c : Row) : Nat → Row
  | 0 => z
  | n+1 => fork (size n) (tower z c n) (c n)

theorem unrestricted (z c : Row) (n : Nat) :
    Child (size n) (tower z c n) (tower z c (n+1)) (fun _ => 0) ∧
    acc (tower z c (n+1)) (size (n+1)) = acc z 3 ∧
    D (tower z c (n+1)) (size (n+1)) = D (tower z c n) (size n) + modulus n * c n := by
  have one (k : Nat) : 0 < size k := Nat.pow_pos (by decide)
  have preserve (k : Nat) :
      acc (tower z c (k+1)) (size (k+1)) = acc (tower z c k) (size k) := by
    rw [size_step, tower, (transition (fork_child (one k) _ _)).1, acc_zero]
    simp
  refine ⟨fork_child (one n) _ _, ?_, ?_⟩
  · induction n with
    | zero => exact preserve 0
    | succ n ih => rw [preserve, ih]
  · rw [size_step, tower, (transition (fork_child (one n) _ _)).2, fork_carry (one n)]
    rfl

#print axioms split_acc
#print axioms split_D
#print axioms fiber_sum
#print axioms transition
#print axioms cancel
#print axioms exponent
#print axioms unique_exponent
#print axioms recorded
#print axioms next_digit
#print axioms size_step
#print axioms mod_step
#print axioms mod_props
#print axioms all_levels
#print axioms fork_child
#print axioms acc_zero
#print axioms acc_spike
#print axioms fork_carry
#print axioms unrestricted

end ArtinLift
