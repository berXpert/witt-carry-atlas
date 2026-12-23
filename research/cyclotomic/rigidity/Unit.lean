import Std

/-!
Integer implications for a hypothetical exact common scalar. The equations
and height bounds are inputs. No arithmetic conjecture is assumed as an axiom.
-/

namespace ScalarRigidity

def M (n : Nat) : Int := 3^n

theorem three (n : Nat) : 3 ∣ M (n+1) := by
  exact ⟨M n, by unfold M; rw [Int.pow_succ, Int.mul_comm]⟩

theorem oddM (n : Nat) : M n % 2 = 1 := by
  unfold M
  induction n with
  | zero => decide
  | succ n ih => rw [Int.pow_succ, Int.mul_emod, ih]; decide

theorem size (n : Nat) : 3 ≤ M (n+1) := by
  exact Int.le_of_dvd (Int.pow_pos (by decide)) (three n)

theorem cancel (n : Nat) {a b : Int} (hb : ¬3 ∣ b)
    (h : M n ∣ a*b) : M n ∣ a := by
  induction n with
  | zero => exact Int.one_dvd a
  | succ n ih =>
    have hm : M (n+1) = M n * 3 := Int.pow_succ _ _
    rw [hm] at h
    obtain ⟨t, ht⟩ := ih (Int.dvd_trans (Int.dvd_mul_right _ _) h)
    rw [ht, Int.mul_assoc] at h
    have hc := Int.dvd_of_mul_dvd_mul_left (Int.pow_ne_zero (by decide)) h
    have hd : 3 ∣ t := by
      rw [Int.dvd_iff_emod_eq_zero, Int.mul_emod] at hc
      have h₁ : t % 3 = 0 ∨ t % 3 = 1 ∨ t % 3 = 2 := by omega
      rcases h₁ with h₁|h₁|h₁ <;> rw [h₁] at hc <;> omega
    rw [hm, ht]
    exact Int.mul_dvd_mul_left _ hd

theorem even_lift {n : Nat} {z : Int} (h : M n ∣ z) (hz : 2 ∣ z) :
    2*M n ∣ z := by
  obtain ⟨t, rfl⟩ := h
  rw [Int.dvd_iff_emod_eq_zero, Int.mul_emod, oddM] at hz
  have he : 2 ∣ t := by omega
  rw [Int.mul_comm 2]
  exact Int.mul_dvd_mul_left _ he

/-- Candidate scalar 2(a/b)^2 agrees with 2 modulo 3^n, b a unit. -/
def fits (n : Nat) (a b : Int) : Prop := M n ∣ 2*a*a - 2*b*b

theorem split (n : Nat) {a b : Int} (hb : ¬3 ∣ b)
    (oa : a % 2 = 1) (ob : b % 2 = 1) (h : fits n a b) :
    2*M n ∣ a-b ∨ 2*M n ∣ a+b := by
  have fact : M n ∣ (a-b)*(a+b) := by
    apply cancel n (b := 2) (by decide)
    rw [show (a-b)*(a+b)*2 = 2*a*a - 2*b*b by grind]
    exact h
  by_cases h₁ : 3 ∣ a+b
  · right
    rw [Int.mul_comm] at fact
    exact even_lift (cancel n (by omega) fact) (by omega)
  · left
    exact even_lift (cancel n h₁ fact) (by omega)

/-- Minimal possible positive odd root above 1 in the integral-square model. -/
theorem gap (n : Nat) {j : Int} (hj : 1 < j) (oj : j % 2 = 1)
    (h : fits n j 1) : 2*M n-1 ≤ j := by
  rcases split n (by decide : ¬(3 : Int) ∣ 1) oj (by decide) h with h|h
  · have := Int.le_of_dvd (by omega) h
    omega
  · have := Int.le_of_dvd (by omega) h
    omega

theorem gap_sharp (n : Nat) :
    let j := 2*M (n+1)-1
    1 < j ∧ j % 2 = 1 ∧ fits (n+1) j 1 := by
  dsimp only
  have := size n
  refine ⟨by omega, by omega, 8*(M (n+1)-1), ?_⟩
  grind

/-- A conditional exact-unit criterion allowing nonintegral rational squares. -/
theorem rigid (n : Nat) {a b : Int} (pa : 0 < a) (pb : 0 < b)
    (oa : a % 2 = 1) (ob : b % 2 = 1) (hb : ¬3 ∣ b)
    (ha' : a ≤ M (n+1)+1) (hb' : b ≤ M (n+1)+1)
    (h : fits (n+1) a b) : a = b := by
  have := three n
  have := oddM (n+1)
  have := size n
  rcases split (n+1) hb oa ob h with h|h
  · by_cases ha : a = b
    · exact ha
    rcases (show a < b ∨ b < a by omega) with hlt|hlt
    · have := Int.le_of_dvd (by omega) (Int.dvd_neg.mpr h)
      omega
    · have := Int.le_of_dvd (by omega) h
      omega
  · have := Int.le_of_dvd (by omega) h
    omega

theorem rigid_sharp (n : Nat) :
    let m := M (n+1)
    let a := m+2
    let b := m-2
    0 < b ∧ b < a ∧ a % 2 = 1 ∧ b % 2 = 1 ∧ ¬3 ∣ b ∧
      fits (n+1) a b ∧ 2*a*a ≠ 2*b*b := by
  dsimp only
  have := three n
  have := oddM (n+1)
  have := size n
  have he : 2*(M (n+1)+2)*(M (n+1)+2) -
      2*(M (n+1)-2)*(M (n+1)-2) = M (n+1)*16 := by grind
  exact ⟨by omega, by omega, by omega, by omega, by omega, ⟨16, he⟩, by omega⟩

/-- A positive multiple of every entry, still equal to 1 mod 3. -/
theorem multiple (S : List Int) (hS : ∀ p ∈ S, ¬3 ∣ p) :
    ∃ D : Int, 0 < D ∧ D % 3 = 1 ∧ ∀ p ∈ S, p ∣ D := by
  induction S with
  | nil => exact ⟨1, by decide, by decide, by simp⟩
  | cons a S ih =>
    obtain ⟨D, pos, d, inc⟩ := ih fun p hp => hS p (by simp [hp])
    have ha := hS a (by simp)
    have ha' : a % 3 = 1 ∨ a % 3 = 2 := by omega
    refine ⟨a*a*D, Int.mul_pos ?_ pos, ?_, ?_⟩
    · by_cases h : 0 < a
      · exact Int.mul_pos h h
      · have hn : 0 < -a := by omega
        have := Int.mul_pos hn hn
        rwa [Int.neg_mul_neg] at this
    · rw [Int.mul_emod, d, Int.mul_emod a a]
      rcases ha' with ha'|ha' <;> rw [ha'] <;> decide
    · intro p hp
      rcases List.mem_cons.mp hp with h|h
      · subst p
        exact ⟨a*D, by grind⟩
      · exact Int.dvd_trans (inc p h) (Int.dvd_mul_left _ _)

theorem lift (n : Nat) {D c L : Int} (pos : 0 < D) (d : D % 3 = 1)
    (hc : c % 3 = 2) (hL : 0 ≤ L) :
    ∃ j : Int, L < j ∧ j % 2 = 1 ∧ j % 3 = 1 ∧ D ∣ j-1 ∧
      M (n+1) ∣ 2*j*j-c := by
  induction n with
  | zero =>
    let j := 1+6*D*(L+1)
    have h : 1*(L+1) ≤ 6*D*(L+1) :=
      Int.mul_le_mul (by omega) (by omega) (by omega) (by omega)
    have hl : L < j := by unfold j; omega
    have eq : j = 1+6*(D*(L+1)) := by unfold j; grind
    have h3 : j % 3 = 1 := by omega
    refine ⟨j, hl, by omega, h3, ⟨6*(L+1), by grind⟩, ?_⟩
    change (3 : Int) ∣ 2*j*j-c
    have he : (2*j*j) % 3 = 2 := by
      rw [Int.mul_emod, h3, Int.mul_emod 2 j, h3]
      decide
    omega
  | succ n ih =>
    obtain ⟨j, hj, oj, uj, vj, b, hb⟩ := ih
    let m := M (n+1)
    let t := b % 3
    let j' := j+2*m*D*t
    have ht : 0 ≤ t := by unfold t; omega
    have hm : 3 ≤ m := size n
    have dm : 3 ∣ m := three n
    have hj' : L < j' := by
      have := Int.mul_nonneg (Int.mul_nonneg (by omega : 0 ≤ 2*m) (by omega : 0 ≤ D)) ht
      unfold j'
      omega
    have h2 : j' = j+2*(m*D*t) := by unfold j'; grind
    have h3 : 3 ∣ j'-j :=
      Int.dvd_trans dm ⟨2*D*t, by unfold j'; grind⟩
    refine ⟨j', hj', by omega, by omega, ?_, ?_⟩
    · obtain ⟨a, ha⟩ := vj
      exact ⟨a+2*m*t, by unfold j'; grind⟩
    have h8 : (8*j*D*t) % 3 = (2*t) % 3 := by
      rw [Int.mul_emod, Int.mul_emod (8*j) D, d, Int.mul_emod 8 j, uj]
      change (2*(t%3))%3 = (2*t)%3
      omega
    have hdiv : 3 ∣ b+8*j*D*t := by unfold t at *; omega
    obtain ⟨a, ha⟩ := hdiv
    obtain ⟨r, hr⟩ := dm
    have hp : M (n+1+1) = m*3 := Int.pow_succ _ _
    change 2*j*j-c = m*b at hb
    refine ⟨a+8*r*D*D*t*t, ?_⟩
    rw [hp]
    unfold j'
    grind

/-- Arbitrarily large odd roots avoiding every prime in a finite list
realize every finite block of digits with first scalar trit 2. -/
theorem flexible (n : Nat) (S : List Int) (hS : ∀ p ∈ S, ¬3 ∣ p)
    {c L : Int} (hc : c % 3 = 2) (hL : 0 ≤ L) :
    ∃ j : Int, L < j ∧ j % 2 = 1 ∧ j % 3 = 1 ∧
      (∀ p ∈ S, p ∣ j*j-1) ∧ M (n+1) ∣ 2*j*j-c := by
  obtain ⟨D, pos, d, inc⟩ := multiple S hS
  obtain ⟨j, hj, oj, uj, vj, fit⟩ := lift n pos d hc hL
  refine ⟨j, hj, oj, uj, ?_, fit⟩
  intro p hp
  have hd := Int.dvd_trans (inc p hp) vj
  exact Int.dvd_trans hd ⟨j+1, by grind⟩

/-- Exactly the local condition for a small square root of s/2 mod M n. -/
def root (n : Nat) (s a b : Int) : Prop :=
  0 < a ∧ 0 < b ∧ a % 2 = 1 ∧ b % 2 = 1 ∧ ¬3 ∣ a ∧ ¬3 ∣ b ∧
    M n ∣ 2*a*a-s*b*b

theorem coprod {a b : Int} (ha : ¬3 ∣ a) (hb : ¬3 ∣ b) : ¬3 ∣ a*b := by
  rw [Int.dvd_iff_emod_eq_zero, Int.mul_emod]
  have h₁ : a % 3 = 1 ∨ a % 3 = 2 := by omega
  have h₂ : b % 3 = 1 ∨ b % 3 = 2 := by omega
  rcases h₁ with h₁|h₁ <;> rcases h₂ with h₂|h₂ <;> rw [h₁,h₂] <;> decide

theorem adjacent {n : Nat} {s t a b c d : Int}
    (h : root (n+1) s a b) (k : root (n+1+1) t c d)
    (hst : M (n+1) ∣ t-s)
    (ha : a*d ≤ M (n+1)+1) (hc : c*b ≤ M (n+1)+1) : a*d = c*b := by
  obtain ⟨pa, pb, oa, ob, _, ub, u, hu⟩ := h
  obtain ⟨pc, pd, oc, od, uc, _, v, hv⟩ := k
  obtain ⟨w, hw⟩ := hst
  refine rigid n (Int.mul_pos pa pd) (Int.mul_pos pc pb)
    (by rw [Int.mul_emod, oa, od]; decide)
    (by rw [Int.mul_emod, oc, ob]; decide)
    (coprod uc ub) ha hc ?_
  have he : M (n+1+1) = M (n+1)*3 := Int.pow_succ _ _
  rw [he] at hv
  refine ⟨u*d*d-3*v*b*b-w*b*b*d*d, ?_⟩
  grind

/-- No fixed rational scalar is presumed. The individual root fractions
can be chosen anew at each precision, subject to the two size bounds. -/
theorem stream (N : Nat) (s a b : Nat → Int)
    (roots : ∀ k, root (N+k+1) (s k) (a k) (b k))
    (init : s 0 = 2)
    (coherent : ∀ k, M (N+k+1) ∣ s (k+1)-s k)
    (bound : ∀ k, a k * b (k+1) ≤ M (N+k+1)+1 ∧
      a (k+1) * b k ≤ M (N+k+1)+1) :
    ∀ k, a k = b k ∧ M (N+k+1) ∣ s k-2 := by
  have equal : ∀ k, a k = b k := by
    intro k
    induction k with
    | zero =>
      have r := roots 0
      rw [init] at r
      obtain ⟨pa,pb,oa,ob,_,ub,h⟩ := r
      obtain ⟨pc,pd,_⟩ := roots 1
      obtain ⟨bd,be⟩ := bound 0
      have h₁ := Int.mul_le_mul (Int.le_refl (a 0)) (show 1 ≤ b 1 by omega)
        (by decide) (by omega)
      have h₂ := Int.mul_le_mul (show 1 ≤ a 1 by omega) (Int.le_refl (b 0))
        (by omega) (by omega)
      exact rigid N pa pb oa ob ub (Int.le_trans (by simpa using h₁) bd)
        (Int.le_trans (by simpa using h₂) be) h
    | succ k ih =>
      have he := adjacent (roots k) (roots (k+1)) (coherent k)
        (bound k).1 (bound k).2
      rw [ih, Int.mul_comm (b k)] at he
      exact Int.eq_of_mul_eq_mul_right (Int.ne_of_gt (roots k).2.1) he.symm
  intro k
  obtain ⟨_,_,_,_,_,ub,h⟩ := roots k
  refine ⟨equal k, cancel _ (coprod ub ub) ?_⟩
  rw [equal k] at h
  rw [show (s k-2)*(b k*b k) = -(2*b k*b k-s k*b k*b k) by grind]
  exact Int.dvd_neg.mpr h

/-- The supplied 13.8 inputs force a unique common residue. -/
theorem supplied (c : Int) :
    (M 24 ∣ 134448320414-c*67224160207 ∧
      M 24 ∣ 277857357900-c*138928678950) ↔ M 24 ∣ c-2 := by
  constructor
  · intro h
    apply cancel 24 (b := 67224160207) (by decide)
    rw [show (c-2)*67224160207 = -(134448320414-c*67224160207) by grind]
    exact Int.dvd_neg.mpr h.1
  · rintro ⟨q,hq⟩
    exact ⟨⟨-q*67224160207, by grind⟩, ⟨-q*138928678950, by grind⟩⟩

theorem cutoff :
    M 24 = 282429536481 ∧
    (2*M 24-1)*(2*M 24-1) = 319065772306360321307521 := by decide

#print axioms three
#print axioms oddM
#print axioms size
#print axioms cancel
#print axioms even_lift
#print axioms split
#print axioms gap
#print axioms gap_sharp
#print axioms rigid
#print axioms rigid_sharp
#print axioms multiple
#print axioms lift
#print axioms flexible
#print axioms coprod
#print axioms adjacent
#print axioms stream
#print axioms supplied
#print axioms cutoff

end ScalarRigidity
