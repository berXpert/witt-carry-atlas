import Std

/-! Eight-entry criterion for a rotated ternary row at conductor 81. -/
namespace Balanced

abbrev Row := Nat → Int

def fact : Nat → Nat
  | 0 => 1
  | n+1 => (n+1) * fact n

def binom (j i : Nat) : Int :=
  if j ≤ i then ↑(fact i / (fact j * fact (i-j))) else 0

def sum9 (f : Row) : Int :=
  f 0 + f 1 + f 2 + f 3 + f 4 + f 5 + f 6 + f 7 + f 8

/-- Top entries t r, bottom t (8-r), column sum 3 * h r.
The middle trace lifts h need not be symmetric. -/
def evalRow (t h w : Row) : Int :=
  sum9 fun r => t (8-r) * w r + (3 * h r - t r - t (8-r)) * w (9+r) +
    t r * w (18+r)

def kernel (w : Row) (r : Nat) : Int :=
  w (18+r) + w (8-r) - w (9+r) - w (17-r)

def dot (t w : Row) : Int := sum9 fun r => t r * w r

theorem regroup (t h w : Row) :
    evalRow t h w = dot t (kernel w) + 3 * dot h (fun r => w (9+r)) := by
  simp [evalRow, dot, sum9, kernel]
  grind

def a (t : Row) := t 5 - t 3
def b (t : Row) := t 7 - t 1
def c (t : Row) := t 8 - t 0
def d (t : Row) := t 2 - t 6

def xz (t : Row) := 2 * (a t + c t + d t)
def yz (t : Row) := 2 * (b t + c t - d t)
def xxyz (t : Row) := 2 * (c t - d t)
def xyyz (t : Row) := 2 * (c t + d t)

def predicted (t : Row) : Nat → Int
  | 10 => xz t
  | 11 => -xz t
  | 12 => yz t
  | 13 => xz t + yz t
  | 14 => -xz t - xxyz t
  | 15 => -yz t
  | 16 => -yz t - xyyz t
  | 17 => xxyz t + xyyz t
  | _ => 0

def basis (r i : Nat) : Int := if r = i then 1 else 0

set_option maxHeartbeats 2000000 in
theorem matrix :
    ∀ j : Fin 18, ∀ r : Fin 9,
      3 ∣ kernel (binom j) r - predicted (basis r) j := by decide

theorem reconstruct (t : Row) (j : Fin 18) :
    dot t (fun r => predicted (basis r) j) = predicted t j := by
  have cases' : j.val < 10 ∨ j.val = 10 ∨ j.val = 11 ∨ j.val = 12 ∨ j.val = 13 ∨
      j.val = 14 ∨ j.val = 15 ∨ j.val = 16 ∨ j.val = 17 := by omega
  rcases cases' with k|k|k|k|k|k|k|k|k
  · have aux (s : Row) : predicted s j = 0 := by unfold predicted; split <;> omega
    simp [dot, sum9, aux]
  all_goals simp [dot, sum9, k, predicted, xz, yz, xxyz, xyyz, a, b, c, d, basis] <;> omega

theorem dot_congr (t u v : Row) (h : ∀ r : Fin 9, 3 ∣ u r - v r) :
    3 ∣ dot t u - dot t v := by
  have aux (r : Fin 9) : 3 ∣ t r * u r - t r * v r := by
    rw [← Int.mul_sub]
    exact Int.dvd_mul_of_dvd_right (h r)
  have l := Int.dvd_add (Int.dvd_add (aux 0) (aux 1)) (aux 2)
  have m := Int.dvd_add (Int.dvd_add (Int.dvd_add l (aux 3)) (aux 4)) (aux 5)
  have hc := Int.dvd_add (Int.dvd_add (Int.dvd_add m (aux 6)) (aux 7)) (aux 8)
  suffices he : dot t u - dot t v =
      sum9 (fun r => t r * u r - t r * v r) by
    rw [he]
    exact hc
  simp [dot, sum9]
  omega

theorem transform (t h : Row) (j : Fin 18) :
    3 ∣ evalRow t h (binom j) - predicted t j := by
  have step := dot_congr t (kernel (binom j)) (fun r => predicted (basis r) j) (matrix j)
  rw [reconstruct] at step
  rw [regroup]
  omega

/-- A result of 12 denotes a lower bound. -/
def delay (t : Row) : Nat :=
  if ¬ 3 ∣ xz t then 4 else if ¬ 3 ∣ yz t then 6 else
    if ¬ 3 ∣ xxyz t then 8 else if ¬ 3 ∣ xyyz t then 10 else 12

theorem all_zero (t : Row) :
    delay t = 12 ↔ 3 ∣ a t ∧ 3 ∣ b t ∧ 3 ∣ c t ∧ 3 ∣ d t := by
  unfold delay xz yz xxyz xyyz
  split <;> repeat' first | split | omega

theorem criterion (t h : Row) (j : Fin 18) (hj : j.val ≤ delay t + 6) :
    3 ∣ evalRow t h (binom j) ↔ j.val < delay t + 6 := by
  have eq := transform t h j
  suffices aux : 3 ∣ predicted t j ↔ j.val < delay t + 6 by omega
  clear eq
  unfold delay at *
  unfold predicted
  split <;> (repeat' split at hj) <;> simp_all <;> omega

def lower (weights F : Row) : Nat → Int
  | 0 => 0
  | i+1 => lower weights F i + weights i * F i

theorem lower_dvd (weights F : Row) (k : Nat) (prior : ∀ i, i < k → 3 ∣ F i) :
    3 ∣ lower weights F k := by
  induction k with
  | zero => simp [lower]
  | succ k ih =>
    exact Int.dvd_add (ih (by intros; apply prior; omega))
      (Int.dvd_mul_of_dvd_right (prior k (by omega)))

/-- Conditional transfer under a unitriangular change of coordinates
and a shift by six degrees. -/
theorem signed (t h F : Row) (weights : Nat → Row)
    (shift : ∀ k : Nat, k < 12 →
      3 ∣ evalRow t h (binom (k+6)) - F k - lower (weights k) F k) :
    (∀ k, k < delay t → 3 ∣ F k) ∧ (delay t < 12 → ¬ 3 ∣ F (delay t)) := by
  have transfer (k : Nat) (hk : k < 12) (prior : ∀ i, i < k → 3 ∣ F i) :
      3 ∣ F k ↔ 3 ∣ evalRow t h (binom (k+6)) := by
    have h1 := shift k hk
    have h2 := lower_dvd (weights k) F k prior
    omega
  have bound : delay t ≤ 12 := by unfold delay; repeat' first | split | omega
  have below (k) (hk : k < delay t) : 3 ∣ F k := by
    induction k using Nat.strongRecOn with
    | ind k ih =>
      rw [transfer k (by omega) (fun i hi => ih i hi (by omega))]
      exact (criterion t h ⟨k+6, by omega⟩ (by simp; omega)).mpr (by simp; omega)
  refine ⟨below, fun hl => ?_⟩
  rw [transfer _ hl below]
  exact fun he => (Nat.lt_irrefl _) ((criterion t h ⟨delay t + 6, by omega⟩ (by simp)).mp he)

/-- Set the opposite top entries to zero to realize a difference table. -/
def model (a b c d : Int) : Row
  | 5 => a
  | 7 => b
  | 8 => c
  | 2 => d
  | _ => 0

example : delay (model 2 1 0 0) = 4 := by decide
example : delay (model 2 0 0 1) = 6 := by decide
example : delay (model 0 1 1 2) = 8 := by decide
example : delay (model 1 0 1 1) = 10 := by decide
example : delay (model 0 0 0 0) = 12 := by decide

end Balanced
