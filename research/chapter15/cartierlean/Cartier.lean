import Std

/-! Coefficient-level Cartier calculations in characteristic three.
The geometric identification is an input. Orders throughout are in s. -/

namespace Chapter15.Cartier

abbrev K := Fin 3
abbrev Series := Nat → K

def First (u : Series) (n : Nat) : Prop :=
  (∀ i, i < n → u i = 0) ∧ u n ≠ 0

theorem first_unique {u : Series} {m n : Nat} (hm : First u m) (hn : First u n) :
    m = n := by
  by_cases h : m < n
  · exact False.elim (hm.2 (hn.1 m h))
  by_cases h' : n < m
  · exact False.elim (hn.2 (hm.1 n h'))
  omega

-- Multiplication by s. This handles the missing degree -1 without truncating it to 0.
def shift (u : Series) : Series
  | 0 => 0
  | n+1 => u n

def cubicProduct (u : Series) (a b : K) : Series := fun n =>
  shift (shift (shift u)) n + a * shift (shift u) n + b * shift u n

-- Extract s^(3j+2) ds. The inverse of Frobenius is the identity over K.
theorem cube_trit : ∀ x : K, x * x * x = x := by decide

def Q (u : Series) (a b : K) : Series := fun j =>
  cubicProduct u a b (3*j+2)

def left (u : Series) (j : Nat) : K := shift u (3*j)
def right (u : Series) (j : Nat) : K := u (3*j+1)

theorem extract (u : Series) (a b : K) (j : Nat) :
    Q u a b j = left u j + a * u (3*j) + b * right u j := by rfl

theorem left_zero (u : Series) : left u 0 = 0 := rfl

theorem left_pos (u : Series) {j : Nat} (hj : 0 < j) :
    left u j = u (3*j-1) := by
  unfold left
  generalize he : 3*j = n
  cases n with
  | zero => omega
  | succ n => rfl

theorem product_nonzero : ∀ a b : K, a ≠ 0 → b ≠ 0 → a * b ≠ 0 := by decide

theorem reduce_zero : ∀ a b x : K, (0 : K) + a * x + b * 0 = a * x := by decide

theorem ordinary {u : Series} {a : K} (b : K) {j : Nat}
    (ha : a ≠ 0) (hu : First u (3*j)) (hodd : u (3*j+1) = 0) :
    First (Q u a b) j ∧ Q u a b j = a * u (3*j) := by
  have h : ∀ i, i ≤ j → Q u a b i = a * u (3*i) := by
    intro i hi
    have hl : left u i = 0 := by
      by_cases h0 : i = 0
      · rw [h0, left_zero]
      · rw [left_pos u (by omega), hu.1 _ (by omega)]
    have hr : right u i = 0 := by
      unfold right
      by_cases he : i = j
      · rw [he, hodd]
      · exact hu.1 _ (by omega)
    rw [extract, hl, hr, reduce_zero]
  refine ⟨⟨?_, ?_⟩, h j (by omega)⟩
  · intro i hi
    rw [h i (by omega), hu.1 _ (by omega)]
    exact (show ∀ x : K, x * 0 = 0 by decide) a
  · rw [h j (by omega)]
    exact product_nonzero _ _ ha hu.2

-- The Atlas leading order and evenness provide the two coefficient hypotheses.
theorem ordinary_atlas {u : Series} {a : K} (b : K) (k : Nat) (ha : a ≠ 0)
    (hu : First u (4*3^(k+1))) (heven : ∀ i, i%2 = 1 → u i = 0) :
    First (Q u a b) (4*3^k) := by
  have hm : 4*3^(k+1) = 3*(4*3^k) := by
    rw [Nat.pow_succ]
    omega
  rw [hm] at hu
  exact (ordinary b ha hu (heven _ (by omega))).1

-- The coefficients of s A'(s).
def euler (u : Series) : Series := fun n =>
  (⟨n % 3, Nat.mod_lt n (by decide)⟩ : K) * u n

theorem euler_zero (u : Series) (n : Nat) :
    euler u n = 0 ↔ n % 3 = 0 ∨ u n = 0 := by
  have h : ∀ a b : K, a * b = 0 ↔ a.val = 0 ∨ b = 0 := by decide
  apply h

theorem earlier {u : Series} {p : Nat} (hp : First (euler u) p)
    {i : Nat} (hi : i < p) (hm : i % 3 ≠ 0) : u i = 0 :=
  ((euler_zero u i).mp (hp.1 i hi)).resolve_left hm

theorem active {u : Series} {p : Nat} (hp : First (euler u) p) : u p ≠ 0 :=
  fun h => hp.2 ((euler_zero u p).mpr (Or.inr h))

theorem supersingular_formula (u : Series) (b : K) (j : Nat) :
    Q u 0 b j = left u j + b * right u j := by
  rw [extract]
  rw [show ∀ x y : K, x + 0 * y = x by decide]

theorem prior {u : Series} {p j : Nat} (hp : First (euler u) p)
    (hj : 3*j ≤ p+1) (b : K) : ∀ i, i < j → Q u 0 b i = 0 := by
  intro i hi
  have hl : left u i = 0 := by
    by_cases h0 : i = 0
    · rw [h0, left_zero]
    · rw [left_pos u (by omega)]
      exact earlier hp (by omega) (by omega)
  have hr : right u i = 0 := earlier hp (show 3*i+1 < p by omega) (by omega)
  rw [supersingular_formula, hl, hr]
  exact (show ∀ x : K, 0 + x * 0 = 0 by decide) b

theorem residue_one {u : Series} {j : Nat} {b : K}
    (hb : b ≠ 0) (hp : First (euler u) (3*j+1)) :
    First (Q u 0 b) j ∧ Q u 0 b j = b * u (3*j+1) := by
  have hl : left u j = 0 := by
    by_cases h0 : j = 0
    · rw [h0, left_zero]
    · rw [left_pos u (by omega)]
      exact earlier hp (by omega) (by omega)
  have hs : Q u 0 b j = b * u (3*j+1) := by
    rw [supersingular_formula, hl, right]
    exact (show ∀ x : K, 0 + x = x by decide) _
  refine ⟨⟨prior hp (by omega) b, ?_⟩, hs⟩
  rw [hs]
  exact product_nonzero _ _ hb (active hp)

theorem derivative_law {u : Series} {p c : Nat} {b : K} (hb : b ≠ 0)
    (hp : First (euler u) p) (hc : First (Q u 0 b) c) :
    p % 3 = 1 ↔ p = 3*c+1 := by
  constructor
  · intro hr
    have he : p = 3*(p/3)+1 := by omega
    rw [he] at hp
    have := first_unique (residue_one hb hp).1 hc
    omega
  · omega

-- Compare the two marked models with b = 1 or b = -1 (= 2).
theorem recover_pair (u : Series) (j : Nat) :
    left u j = 0 - (Q u 0 1 j + Q u 0 2 j) ∧
    right u j = Q u 0 2 j - Q u 0 1 j := by
  rw [supersingular_formula, supersingular_formula]
  exact (show ∀ x y : K, x = 0 - (x + 1*y + (x + 2*y)) ∧
    y = x + 2*y - (x + 1*y) by decide) _ _

def Quiet (u : Series) (j : Nat) : Prop :=
  ∀ i, i < j → Q u 0 1 i = 0 ∧ Q u 0 2 i = 0

theorem quiet_iff (u : Series) (j : Nat) :
    Quiet u j ↔ ∀ i, i+1 < 3*j → euler u i = 0 := by
  constructor
  · intro h i hi
    have hv : ∀ k, k < j → left u k = 0 ∧ right u k = 0 := by
      intro k hk
      have hh := h k hk
      rw [supersingular_formula, supersingular_formula] at hh
      exact (show ∀ x y : K, x + 1*y = 0 ∧ x + 2*y = 0 → x = 0 ∧ y = 0 by decide)
        _ _ hh
    rw [euler_zero]
    by_cases hm : i % 3 = 0
    · exact Or.inl hm
    right
    by_cases hr : i % 3 = 1
    · have hh := (hv (i/3) (by omega)).2
      rw [right, show 3*(i/3)+1 = i by omega] at hh
      exact hh
    · have hh := (hv ((i+1)/3) (by omega)).1
      rw [left_pos u (by omega), show 3*((i+1)/3)-1 = i by omega] at hh
      exact hh
  · intro h i hi
    have hl : left u i = 0 := by
      by_cases hi0 : i = 0
      · rw [hi0, left_zero]
      rw [left_pos u (by omega)]
      exact ((euler_zero u _).mp (h (3*i-1) (by omega))).resolve_left (by omega)
    have hr : right u i = 0 :=
      ((euler_zero u _).mp (h (3*i+1) (by omega))).resolve_left (by omega)
    rw [supersingular_formula, supersingular_formula, hl, hr]
    decide

theorem opposite_heads (u : Series) (j : Nat) :
    First (euler u) (3*j+1) ↔
      First (Q u 0 1) j ∧ First (Q u 0 2) j ∧ Q u 0 1 j ≠ Q u 0 2 j := by
  constructor
  · intro h
    obtain ⟨hp, hp'⟩ := residue_one (b := 1) (by decide) h
    obtain ⟨hm, hm'⟩ := residue_one (b := 2) (by decide) h
    refine ⟨hp, hm, ?_⟩
    rw [hp', hm']
    exact (show ∀ x : K, x ≠ 0 → 1*x ≠ 2*x by decide) _ (active h)
  · rintro ⟨hp, hm, hd⟩
    have hq : Quiet u j := fun i hi => ⟨hp.1 i hi, hm.1 i hi⟩
    have heads := And.intro hp.2 (And.intro hm.2 hd)
    rw [supersingular_formula, supersingular_formula] at heads
    have both := (show ∀ x y : K, x + 1*y ≠ 0 ∧ x + 2*y ≠ 0 ∧ x + 1*y ≠ x + 2*y →
        x = 0 ∧ y ≠ 0 by decide) _ _ heads
    constructor
    · intro i hi
      by_cases h : i+1 < 3*j
      · exact (quiet_iff u j).mp hq i h
      rw [euler_zero]
      by_cases he : i = 3*j
      · left; omega
      have hl := both.1
      rw [left_pos u (by omega), show 3*j-1 = i by omega] at hl
      exact Or.inr hl
    · intro hz
      exact both.2 (((euler_zero u _).mp hz).resolve_left (by omega))

-- With residue two, the first pair contains a nonzero left entry.
-- At the two models either both trits agree and survive, or precisely one cancels.
theorem residue_two (u : Series) {j : Nat} (hj : 0 < j) :
    First (euler u) (3*j-1) ↔ Quiet u j ∧
      (let x := Q u 0 1 j
       let y := Q u 0 2 j
       (x = y ∧ x ≠ 0) ∨ (x = 0 ∧ y ≠ 0) ∨ (x ≠ 0 ∧ y = 0)) := by
  have classify : ∀ a b : K,
      (let x := a + 1*b
       let y := a + 2*b
       (x = y ∧ x ≠ 0) ∨ (x = 0 ∧ y ≠ 0) ∨ (x ≠ 0 ∧ y = 0)) ↔ a ≠ 0 := by decide
  rw [supersingular_formula, supersingular_formula, classify, left_pos u hj, quiet_iff]
  constructor
  · intro h
    exact ⟨fun i hi => h.1 i (by omega), active h⟩
  · rintro ⟨hz, ha⟩
    refine ⟨fun i hi => hz i (by omega), ?_⟩
    intro he
    exact ha (((euler_zero u _).mp he).resolve_left (by omega))

end Chapter15.Cartier
