import Cartier

namespace Chapter15.Units
open Chapter15.Cartier

-- Concrete series over Fin 3. A prefix of length n excludes degree n.
def Agree (n : Nat) (a b : Series) : Prop := ∀ i, i < n → a i = b i
def IsUnit (a : Series) : Prop := a 0 ≠ 0
def tail (a : Series) : Series := fun i => a (i+1)
def plus (a b : Series) : Series := fun i => a i + b i
def diff (a b : Series) : Series := fun i => a i - b i
def sc (c : K) (a : Series) : Series := fun i => c * a i
def one : Series := fun i => if i = 0 then 1 else 0

-- Cauchy multiplication, peeling off the first term of the left input.
def mul (a b : Series) : Nat → K
  | 0 => a 0 * b 0
  | n+1 => a 0 * b (n+1) + mul (tail a) b n

theorem mul_head (a b : Series) : mul a b 0 = a 0 * b 0 := rfl

theorem mul_step (a b : Series) (n : Nat) :
    mul a b (n+1) = a 0 * b (n+1) + mul (tail a) b n := rfl

theorem mul_right (a b : Series) (n : Nat) :
    mul a b (n+1) = b 0 * a (n+1) + mul a (tail b) n := by
  induction n generalizing a with
  | zero => simp only [mul_step, mul_head, tail]; grind
  | succ n ih =>
    rw [mul_step, ih, mul_step a (tail b)]
    unfold tail
    grind

theorem mul_comm (a b : Series) : mul a b = mul b a := by
  funext n
  induction n generalizing a with
  | zero => exact Fin.mul_comm _ _
  | succ n ih => rw [mul_step, mul_right b a, ih]

theorem mul_one (a : Series) : mul a one = a := by
  funext n
  induction n generalizing a with
  | zero => change a 0 * 1 = a 0; grind
  | succ n ih =>
    rw [mul_step, ih]
    simp only [one, Nat.succ_ne_zero, if_false, tail]
    grind

theorem mul_plus (a b c : Series) : mul (plus a b) c = plus (mul a c) (mul b c) := by
  funext n
  induction n generalizing a b with
  | zero => simp only [plus, mul_head]; grind
  | succ n ih =>
    rw [mul_step, show tail (plus a b) = plus (tail a) (tail b) by rfl, ih]
    simp only [plus, mul_step]
    grind

theorem mul_diff (a b c : Series) : mul (diff a b) c = diff (mul a c) (mul b c) := by
  funext n
  induction n generalizing a b with
  | zero => simp only [diff, mul_head]; grind
  | succ n ih =>
    rw [mul_step, show tail (diff a b) = diff (tail a) (tail b) by rfl, ih]
    simp only [diff, mul_step]
    grind

theorem mul_sc (d : K) (a b : Series) : mul (sc d a) b = sc d (mul a b) := by
  funext n
  induction n generalizing a with
  | zero => simp only [sc, mul_head]; grind
  | succ n ih =>
    rw [mul_step, show tail (sc d a) = sc d (tail a) by rfl, ih]
    simp only [sc, mul_step]
    grind

theorem mul_assoc (a b c : Series) : mul (mul a b) c = mul a (mul b c) := by
  funext n
  induction n generalizing a with
  | zero => simp only [mul_head]; grind
  | succ n ih =>
    have ht : tail (mul a b) = plus (sc (a 0) (tail b)) (mul (tail a) b) := rfl
    rw [mul_step, mul_head, ht, mul_plus, mul_sc, plus, ih, mul_step a (mul b c), mul_step b c]
    simp only [sc]
    grind

theorem mul_agree {n : Nat} {a b : Series} (hab : Agree n a b) (u : Series) :
    Agree n (mul u a) (mul u b) := by
  intro i hi
  induction i generalizing u with
  | zero => rw [mul_head, mul_head, hab 0 hi]
  | succ i ih => rw [mul_step, mul_step, hab (i+1) hi, ih (tail u) (by omega)]

end Chapter15.Units
