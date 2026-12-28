import Dual2

namespace Tower4
open Dual2
variable {n : Nat}

def width : Nat → Nat → Nat
  | 0, n => n
  | b+1, n => width b ((n+2)/3)

def rise : (b : Nat) → {n : Nat} → Jet (width b n) → Jet n
  | 0, _, v => v
  | b+1, _, v => cube (rise b v)

def readDown : (b : Nat) → {n : Nat} → Jet n → Jet (width b n)
  | 0, _, w => w
  | b+1, _, w => readDown b (cartier w)

theorem transpose (b : Nat) (w : Jet n) (v : Jet (width b n)) :
    pair (rise b v) w = pair v (readDown b w) := by
  induction b generalizing n with
  | zero => rfl
  | succ b ih => rw [rise, adjoint, ih]; rfl

theorem support (b : Nat) (w : Jet n) :
    (∀ i, readDown b w i = 0) ↔ ∀ j : Fin n, 3^b ∣ j.val → w j = 0 := by
  induction b generalizing n with
  | zero => simp [readDown, width]
  | succ b ih =>
    change (∀ i, readDown b (cartier w) i = 0) ↔ _
    rw [ih, Nat.pow_succ, Nat.mul_comm]
    constructor
    · intro h j hj
      obtain ⟨k,hk⟩ := hj
      rw [Nat.mul_assoc] at hk
      let i : Fin ((n+2)/3) := ⟨3^b*k, by omega⟩
      have e : j = liftIndex i := Fin.ext hk
      rw [e]
      exact h i ⟨k,rfl⟩
    · intro h i hi
      exact h (liftIndex i) (Nat.mul_dvd_mul_left _ hi)

theorem killed (b : Nat) (w : Jet n) :
    (∀ v, pair (rise b v) w = 0) ↔ ∀ j : Fin n, 3^b ∣ j.val → w j = 0 := by
  rw [← support]
  simp only [transpose]
  constructor
  · intro h i
    simpa only [Dual2.eval] using h (basis i)
  · intro h v
    rw [rep _ (additive (readDown b w))]
    simp only [Dual2.eval, h]
    suffices ∀ k (x : Jet k), pair x (fun _ => 0) = 0 from this _ v
    intro k x
    induction k with
    | zero => rfl
    | succ k ih => rw [pair, ih]; exact (show ∀ a : K, a*0+0 = 0 by decide) _

theorem graphDual (b : Nat) (a : Jet ((n+2)/3)) (w : Jet n) :
    ((∀ v, pair v a - pair (cube v) w = 0) ∧ (∀ u, pair (rise b u) w = 0)) ↔
    a = cartier w ∧ ∀ j : Fin n, 3^b ∣ j.val → w j = 0 := by
  rw [graph, killed]

end Tower4
#print axioms Tower4.transpose
#print axioms Tower4.support
#print axioms Tower4.killed
#print axioms Tower4.graphDual
