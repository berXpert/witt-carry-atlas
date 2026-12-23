import Std

/-! Chapter 13.16. Relative Artin orders and the scalar criterion. -/

namespace Pole

/-- Cancellation against any 3-adic unit, over integers. -/
theorem cancel (n : Nat) {x y : Int} (hx : ¬ 3 ∣ x) :
    3^n ∣ x*y ↔ 3^n ∣ y := by
  induction n generalizing y with
  | zero => simp
  | succ n ih =>
    rw [Int.pow_succ, Int.mul_comm (3^n)]
    refine ⟨fun h => ?_, Int.dvd_mul_of_dvd_right⟩
    have hm := Int.dvd_trans (Int.dvd_mul_right 3 (3^n)) h
    rw [Int.dvd_iff_emod_eq_zero, Int.mul_emod] at hm
    rw [Int.dvd_iff_emod_eq_zero] at hx
    have hy : 3 ∣ y := by
      rcases (show x % 3 = 1 ∨ x % 3 = 2 by omega) with h₁ | h₁ <;>
        rw [h₁] at hm <;> omega
    obtain ⟨z, hz⟩ := hy
    rw [hz, show x*(3*z) = 3*(x*z) by grind,
      Int.mul_dvd_mul_iff_left (by decide : (3:Int) ≠ 0)] at h
    rw [hz, Int.mul_dvd_mul_iff_left (by decide : (3:Int) ≠ 0)]
    exact (ih).mp h

theorem powers {n r : Nat} (h : n ≤ r) : (3:Int)^n ∣ 3^r := by
  have t := (Int.ofNat_dvd).mpr (Nat.pow_dvd_pow 3 h)
  simpa using t

theorem linear (a : Nat) : (9:Int) ∣ (-2)^a - 1 + 3*a := by
  induction a with
  | zero => decide
  | succ a ih =>
    obtain ⟨b,hb⟩ := ih
    refine ⟨a-2*b, ?_⟩
    rw [Int.pow_succ, Int.natCast_succ]
    omega

theorem principal (a : Nat) : (3:Int) ∣ (-2)^a - 1 := by
  have h := linear a
  omega

theorem cube (n : Nat) {x : Int} (hx : 3 ∣ x-1) :
    3^(n+1) ∣ x^3 - 1 ↔ 3^n ∣ x-1 := by
  obtain ⟨z,hz⟩ := hx
  have hu : ¬ 3 ∣ 1+3*(z+z*z) := by omega
  rw [Int.pow_succ, Int.mul_comm (3^n),
    show x^3 - 1 = 3*((1+3*(z+z*z))*(x-1)) by
      rw [show x = 1+3*z by omega]; grind,
    Int.mul_dvd_mul_iff_left (by decide : (3:Int) ≠ 0)]
  exact cancel n hu

theorem order (n a : Nat) : (3:Int)^(n+1) ∣ (-2)^a - 1 ↔ 3^n ∣ (a:Int) := by
  induction n generalizing a with
  | zero => simpa using principal a
  | succ n ih =>
    by_cases h : (3:Int) ∣ a
    · obtain ⟨q, rfl⟩ := (Int.ofNat_dvd (m:=3) (n:=a)).mp h
      rw [Nat.mul_comm, Int.pow_mul, cube (n+1) (principal q), ih,
        Int.natCast_mul, Int.pow_succ, Int.mul_comm (3^n), Int.mul_comm (q:Int)]
      exact (Int.mul_dvd_mul_iff_left (by decide : (3:Int) ≠ 0)).symm
    · have h₁ := powers (show 2 ≤ n+1+1 by omega)
      have h₂ := powers (show 1 ≤ n+1 by omega)
      have h₃ := linear a
      constructor
      · intro p
        have h₄ : (9:Int) ∣ (-2)^a - 1 := Int.dvd_trans h₁ p
        omega
      · intro p
        exact (h (Int.dvd_trans h₂ p)).elim

theorem shift (n a b : Nat) :
    (3:Int)^(n+1) ∣ (-2)^(a+b) - (-2)^b ↔ 3^n ∣ (a:Int) := by
  have h := principal b
  rw [Int.pow_add (-2), show (-2:Int)^a*(-2)^b - (-2)^b = (-2)^b*((-2)^a-1) by grind,
    cancel (n+1) (by omega : ¬ (3:Int) ∣ (-2)^b)]
  exact order n a

theorem compare (n a b : Nat) :
    (3:Int)^(n+1) ∣ (-2)^a - (-2)^b ↔ 3^n ∣ (a:Int)-b := by
  rcases Nat.le_total b a with h | h
  · have p := shift n (a-b) b
    rw [Nat.sub_add_cancel h, Int.ofNat_sub h] at p
    exact p
  · have p := shift n (b-a) a
    rw [Nat.sub_add_cancel h, Int.ofNat_sub h] at p
    rw [← Int.dvd_neg, Int.neg_sub, p, ← Int.neg_sub (b:=(b:Int)) (a:=(a:Int)), Int.dvd_neg]

theorem raise_power {m x y : Int} (h : m ∣ x-y) (w : Nat) :
    m ∣ x^w - y^w := by
  induction w with
  | zero => simp
  | succ w ih =>
    rw [Int.pow_succ, Int.pow_succ,
      show x^w*x-y^w*y = (x^w-y^w)*x + y^w*(x-y) by grind]
    exact Int.dvd_add (Int.dvd_mul_of_dvd_left ih) (Int.dvd_mul_of_dvd_right h)

theorem replace {m x y z : Int} (h : m ∣ x-y) :
    m ∣ x-z ↔ m ∣ y-z := by
  constructor
  · intro a
    rw [show y-z=(x-z)-(x-y) by omega]
    exact Int.dvd_sub a h
  · intro a
    rw [show x-z=(x-y)+(y-z) by omega]
    exact Int.dvd_add h a

/-- Divisibility for scaled powers from height and signed projection. -/
theorem scalar {r k b w : Nat} {u : Int}
    (unit : ¬ 3 ∣ (b:Int)) (proj : 3^r ∣ 2*(k:Int)-u*b) :
    3^r ∣ ((b:Int)-k)*w ↔ 3^r ∣ (u-2)*w := by
  rw [← cancel r (by decide : ¬ (3:Int) ∣ -2), ← cancel r (y:=(u-2)*w) unit]
  have h : (3:Int)^r ∣ -2*(((b:Int)-k)*w) - b*((u-2)*w) := by
    rw [show -2*(((b:Int)-k)*w) - b*((u-2)*w) = (2*(k:Int)-u*b)*w by grind]
    exact Int.dvd_mul_of_dvd_left proj
  simpa using replace (z:=0) h

/-- The rational and torsion inputs are distinct. b is the rational exponent
    in the unsmoothed convention, d is the pole denominator. -/
structure Data where
  d : Nat → Int
  c : Nat → Nat
  k : Nat → Nat
  b : Nat → Nat
  u : Nat → Int
  coherent : ∀ n r, 1 ≤ n → n ≤ r → 3^n ∣ u r - u n
  rational : ∀ r, 1 ≤ r → 3^(r+1) ∣ d r ^ c r - (-2)^b r
  unit : ∀ r, 1 ≤ r → ¬ 3 ∣ (b r:Int)
  proj : ∀ r, 1 ≤ r → 3^r ∣ 2*(k r:Int) - u r * b r

namespace Data
variable (t : Data)

def agree (r w : Nat) : Prop :=
  (3:Int)^(r+1) ∣ (t.d r ^ t.c r)^w - ((-2)^t.k r)^w

def exactScalar : Prop := ∀ n, 1 ≤ n → 3^n ∣ t.u n - 2

theorem bridge {r : Nat} (hr : 1 ≤ r) (w : Nat) :
    t.agree r w ↔ 3^r ∣ (t.u r - 2)*w := by
  unfold agree
  rw [replace (raise_power (t.rational r hr) w), ← Int.pow_mul, ← Int.pow_mul,
    compare, Int.natCast_mul, Int.natCast_mul, ← Int.sub_mul]
  exact scalar (w:=w) (t.unit r hr) (t.proj r hr)

theorem exact_level {r : Nat} (hr : 1 ≤ r) :
    (3:Int)^(r+1) ∣ t.d r ^ t.c r - (-2)^t.k r ↔ 3^r ∣ t.u r - 2 := by
  simpa [agree, Int.pow_one] using t.bridge hr 1

theorem shifted {n r : Nat} (hn : 1 ≤ n) (hr : n ≤ r) :
    t.agree r (3^(r-n)) ↔ 3^n ∣ t.u n - 2 := by
  rw [t.bridge (by omega : 1 ≤ r)]
  have h : (3:Int)^r = 3^(r-n) * 3^n := by
    rw [← Int.pow_add, Nat.sub_add_cancel hr]
  rw [h, Int.natCast_pow, Int.cast_ofNat_Int, Int.mul_comm (t.u r - 2),
    Int.mul_dvd_mul_iff_left (Int.pow_ne_zero (by decide : (3:Int) ≠ 0))]
  exact replace (t.coherent n r hn hr)

/-- It suffices for the index of the relative action's subgroup to be unbounded. -/
theorem index :
    t.exactScalar ↔ ∀ n, 1 ≤ n → ∃ r, n ≤ r ∧ t.agree r (3^(r-n)) := by
  constructor
  · intro h n hn
    exact ⟨n, Nat.le_refl _, (t.shifted hn (Nat.le_refl _)).mpr (h n hn)⟩
  · intro h n hn
    obtain ⟨r, hr, eq⟩ := h n hn
    exact (t.shifted hn hr).mp eq

theorem cofinal :
    t.exactScalar ↔ ∀ n, 1 ≤ n → ∃ r, n ≤ r ∧ t.agree r 1 := by
  constructor
  · intro h n hn
    exact ⟨n, Nat.le_refl _, (t.bridge hn 1).mpr (by simpa using h n hn)⟩
  · intro h n hn
    obtain ⟨r, hr, eq⟩ := h n hn
    have a : 3^r ∣ t.u r - 2 := by simpa using (t.bridge (by omega) 1).mp eq
    exact (replace (z:=2) (t.coherent n r hn hr)).mp (Int.dvd_trans (powers hr) a)


/-- Exact order growth from the coherence of u; the signs of b may alternate. -/
theorem lift {r : Nat} (hr : 1 ≤ r) (w : Nat) :
    t.agree (r+1) (3*w) ↔ t.agree r w := by
  have h : 3^r ∣ (t.u (r+1) - 2)*w - (t.u r - 2)*w := by
    rw [← Int.sub_mul, show t.u (r+1) - 2 - (t.u r - 2) = t.u (r+1) - t.u r by omega]
    exact Int.dvd_mul_of_dvd_left (t.coherent r (r+1) hr (by omega))
  rw [t.bridge (by omega : 1 ≤ r+1), t.bridge hr, Int.natCast_mul, Int.cast_ofNat_Int,
    Int.pow_succ, Int.mul_comm (3^r),
    show (t.u (r+1) - 2)*(3*(w:Int)) = 3*((t.u (r+1)-2)*w) by grind,
    Int.mul_dvd_mul_iff_left (by decide : (3:Int) ≠ 0)]
  simpa using replace (z:=0) h

theorem rigid {r : Nat} (hr : 1 ≤ r) (fail : ¬t.agree (r+1) 1) (w : Nat) :
    t.agree (r+1) w ↔ 3 ∣ w ∧ t.agree r (w/3) := by
  by_cases h : 3 ∣ w
  · have p := t.lift hr (w/3)
    rw [Nat.mul_div_cancel' h] at p
    simp [p, h]
  · have hw : ¬ (3:Int) ∣ (w:Int) := fun hd => h (Int.ofNat_dvd.mp hd)
    have hu : ¬3^(r+1) ∣ t.u (r+1) - 2 := by
      rw [t.bridge (by omega : 1 ≤ r+1)] at fail
      simpa using fail
    rw [t.bridge (by omega : 1 ≤ r+1), Int.mul_comm (t.u (r+1)-2), cancel _ hw]
    simp [h, hu]

/-- A witness that the two orders at r and r+1 are equal. -/
def plateau (r : Nat) : Prop :=
  ∃ w : Nat, t.agree (r+1) w ∧ (3 ∣ w → ¬t.agree r (w/3))

theorem plateau_iff {r : Nat} (hr : 1 ≤ r) :
    t.plateau r ↔ t.agree (r+1) 1 := by
  constructor
  · rintro ⟨w, h, hn⟩
    apply Classical.byContradiction
    intro hf
    obtain ⟨hw, hu⟩ := (t.rigid hr hf w).mp h
    exact hn hw hu
  · exact fun h => ⟨1, h, by intro hz; omega⟩

theorem plateaux :
    t.exactScalar ↔ ∀ n, 1 ≤ n → ∃ r, n ≤ r ∧ t.plateau r := by
  constructor
  · intro h n hn
    have hp : 1 ≤ n+1 := by omega
    exact ⟨n, Nat.le_refl _, (t.plateau_iff hn).mpr
      ((t.bridge hp 1).mpr (by simpa using h (n+1) hp))⟩
  · intro h
    apply t.cofinal.mpr
    intro n hn
    obtain ⟨r, hr, p⟩ := h n hn
    exact ⟨r+1, by omega, (t.plateau_iff (by omega : 1 ≤ r)).mp p⟩


theorem bound {r : Nat} (hr : 1 ≤ r) : t.agree r (3^r) := by
  rw [t.bridge hr, Int.natCast_pow, Int.cast_ofNat_Int]
  exact Int.dvd_mul_left _ _

end Data

theorem depth {n r : Nat} (hn : n ≤ r) {z a : Int} (hz : ¬ 3^(r-n+1) ∣ z)
    (ha : 3^r ∣ z*a) : 3^n ∣ a := by
  induction r generalizing z with
  | zero =>
    have h : n = 0 := by omega
    simp [h]
  | succ r ih =>
    by_cases h : 3 ∣ z
    · obtain ⟨w, hw⟩ := h
      have hnr : n ≤ r := by
        apply Classical.byContradiction
        intro h'
        rw [show r+1-n = 0 by omega] at hz
        exact hz ⟨w,hw⟩
      rw [Int.pow_succ, Int.mul_comm (3^r), hw, Int.mul_assoc,
        Int.mul_dvd_mul_iff_left (by decide : (3:Int) ≠ 0)] at ha
      apply ih hnr _ ha
      rw [show r+1-n+1 = (r-n+1)+1 by omega, Int.pow_succ,
        Int.mul_comm (3^(r-n+1)), hw,
        Int.mul_dvd_mul_iff_left (by decide : (3:Int) ≠ 0)] at hz
      exact hz
    · exact Int.dvd_trans (powers hn) ((cancel _ h).mp ha)

namespace Data
variable (t : Data)

/-- Equality of two real scalar actions on one coordinate of a torsion point. -/
def coordinate (r : Nat) (z : Int) : Prop :=
  3^(r+1) ∣ z * (t.d r ^ t.c r - (-2)^t.k r)

theorem fixed {n r : Nat} (hn : 1 ≤ n) (hr : n ≤ r) {z : Int}
    (hz : ¬3^(r-n+1) ∣ z) (h : t.coordinate r z) : 3^n ∣ t.u n - 2 := by
  have p : (3:Int)^(n+1) ∣ t.d r ^ t.c r - (-2)^t.k r := by
    apply depth (r:=r+1) (by omega : n+1 ≤ r+1) _ h
    rw [show r+1-(n+1) = r-n by omega]
    exact hz
  have hp := Int.dvd_trans (powers (show n+1 ≤ r+1 by omega)) (t.rational r (by omega))
  have hq := (compare n (t.b r) (t.k r)).mp ((replace hp).mp p)
  have pp := Int.dvd_trans (powers hr) (t.proj r (by omega))
  have u := (scalar (w:=1) (t.unit r (by omega)) pp).mp (by simpa using hq)
  exact (replace (z:=2) (t.coherent n r hn hr)).mp (by simpa using u)

theorem points :
    t.exactScalar ↔ ∀ n, 1 ≤ n → ∃ r, n ≤ r ∧
      ∃ z : Int, ¬3^(r-n+1) ∣ z ∧ t.coordinate r z := by
  constructor
  · intro h n hn
    refine ⟨n, Nat.le_refl _, 1, ?_, ?_⟩
    · rw [Nat.sub_self]; decide
    · simpa [coordinate] using (t.exact_level hn).mpr (h n hn)
  · intro h n hn
    obtain ⟨r, hr, z, hz, p⟩ := h n hn
    exact t.fixed hn hr hz p

end Data

set_option exponentiation.threshold 900

/-- These are residues from exact.txt and odd.txt, not proofs of their computation. -/
theorem five_checks :
    (9:Int) ∣ 2^8 - (-2)^2 ∧
    (27:Int) ∣ 25^16 - (-2)^7 ∧
    (81:Int) ∣ 29^92 - (-2)^2 ∧
    (243:Int) ∣ 191^124 - (-2)^25 ∧
    (729:Int) ∣ 434^848 - (-2)^218 := by decide

theorem alternative_lifts :
    ¬ (729:Int) ∣ 434^848 - (-2)^56 ∧
    ¬ (729:Int) ∣ 434^848 - (-2)^137 := by decide

#print axioms cancel
#print axioms powers
#print axioms linear
#print axioms principal
#print axioms cube
#print axioms order
#print axioms shift
#print axioms compare
#print axioms raise_power
#print axioms replace
#print axioms scalar
#print axioms Data.bridge
#print axioms Data.exact_level
#print axioms Data.shifted
#print axioms Data.index
#print axioms Data.cofinal
#print axioms Data.lift
#print axioms Data.rigid
#print axioms Data.plateau_iff
#print axioms Data.plateaux
#print axioms Data.bound
#print axioms depth
#print axioms Data.fixed
#print axioms Data.points
#print axioms five_checks
#print axioms alternative_lifts
end Pole
