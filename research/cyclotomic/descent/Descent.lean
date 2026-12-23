import Std

/-! The cyclic cubic calculation in 13.14 and the exact arithmetic still needed. -/

namespace CubicCarry
open Lean.Grind

section Orbit
variable {K : Type} [Field K]

def hil (_x y z : K) : K := 1 + y*z + z
def nm (x y z : K) : K := hil x y z * hil y z x * hil z x y
def tr (x y z : K) : K := x + y + z
def pair (x y z : K) : K := x*y + y*z + z*x
def content (x y z : K) : K := 3 + tr x y z + pair x y z
def lin (x y z : K) : K := 9 + 6*(tr x y z + pair x y z) + tr x y z * pair x y z
def disc (x y z : K) : K := (y-x)*(z-y)*(x-z)

/-- Evaluate the cyclic Hilbert 90 sum on the constant 1. -/
theorem cycle {x y z : K} (h : x*y*z = 1) : hil y z x = x * hil x y z := by
  unfold hil
  grind

/-- Inversion of the orbit preserves vanishing when it comes from an involution.
    No nontrivial cube roots of unity and 3 ≠ 0 suffice for nonvanishing. -/
theorem regular {x y z : K} (h : x*y*z = 1)
    (inv : hil x y z = 0 → hil (y*z) (z*x) (x*y) = 0)
    (tors : ∀ t : K, t^3 = 1 → t = 1) (ch : (3 : K) ≠ 0) :
    hil x y z ≠ 0 := by
  intro hz
  have hu := inv hz
  unfold hil at hz hu
  have hx : 1 + x + x*y = 0 := by grind
  have hy : 1 + y + x*y = 0 := by grind
  have hxy : x = y := by grind
  have hone := tors x (by grind)
  grind

theorem orbit_norm {x y z : K} (h : x*y*z = 1) :
    nm x y z = 6 + 3*(tr x y z + pair x y z) + x^2*y + y^2*z + z^2*x := by
  unfold nm hil tr pair
  grind

theorem norm_product {x y z : K} (h : x*y*z = 1) :
    nm x y z * nm x z y = content x y z ^ 3 := by
  have a : hil x y z * hil z y x = content x y z := by unfold hil content tr pair; grind
  have b : hil y z x * hil x z y = content x y z := by unfold hil content tr pair; grind
  have c : hil z x y * hil y x z = content x y z := by unfold hil content tr pair; grind
  unfold nm
  grind

theorem norm_sum_diff {x y z : K} (h : x*y*z = 1) :
    nm x y z + nm x z y = lin x y z ∧ nm x y z - nm x z y = disc x y z := by
  rw [orbit_norm h, orbit_norm (show x*z*y = 1 by grind)]
  unfold lin disc tr pair
  grind

theorem reciprocal_norm {x y z : K} (h : x*y*z = 1) :
    nm (y*z) (z*x) (x*y) = nm x z y := by
  unfold nm hil
  grind

theorem norm_quotient {x y z c : K} (h : x*y*z = 1) :
    (c*y)*(c*z)^2 * nm x y z = (c*hil x y z)^3 := by
  have a := cycle h
  have b := cycle (show y*z*x = 1 by grind)
  unfold nm
  grind

theorem unscaled {x y z c : K} :
    disc (c*x) (c*y) (c*z) = c^3 * disc x y z ∧
    tr (c*x) (c*y) (c*z) * pair (c*x) (c*y) (c*z) =
      c^3 * tr x y z * pair x y z := by
  unfold disc tr pair
  grind

/-- One relation in the ground field, with input ST and signed D independent
    of the choice of cube-root normalization. -/
theorem resolvent {x y z : K} (h : x*y*z = 1) :
    (6 * content x y z + tr x y z * pair x y z - 9)^2 - disc x y z ^ 2 =
      4 * content x y z ^ 3 := by
  have h₁ := norm_sum_diff h
  have h₂ := norm_product h
  have he : 6 * content x y z + tr x y z * pair x y z - 9 = lin x y z := by
    unfold lin content
    grind
  grind

/-- Equality up to a cube factor. Apply to nonzero elements. -/
def Related (a b : K) : Prop := ∃ t : K, a = b * t^3

/-- An expression in ground field quantities represents the same cube class.
    Here the numerator and denominator are 2N and 2αN. -/
theorem oriented {a b q : K} (h : a*b = q^3) (hn : b ≠ 0)
    (c₂ : (2 : K) ≠ 0) :
    Related (((a+b + (a-b))/(a+b - (a-b)))^2) a := by
  refine ⟨q/b, ?_⟩
  have hd : a+b - (a-b) = 2*b := by grind
  have he : a+b + (a-b) = 2*a := by grind
  rw [hd, he, Field.div_eq_mul_inv, Field.div_eq_mul_inv]
  have nz : 2*b ≠ 0 := by grind
  have hi := Field.mul_inv_cancel nz
  have hb := Field.mul_inv_cancel hn
  grind

theorem norm_class {x y z : K} (h : x*y*z = 1) (hn : nm x z y ≠ 0)
    (c₂ : (2 : K) ≠ 0) :
    Related (((lin x y z + disc x y z)/(lin x y z - disc x y z))^2) (nm x y z) := by
  have ⟨hs,hd⟩ := norm_sum_diff h
  rw [← hs, ← hd]
  exact oriented (norm_product h) hn c₂

/-- Cube test for a quotient after eliminating the cyclic correction. -/
theorem cube_transfer {t r n v : K} (h : r*n = v^3) (hn : n ≠ 0) (hv : v ≠ 0) :
    (∃ w, t*r = w^3) ↔ Related t n := by
  constructor
  · rintro ⟨w, hw⟩
    refine ⟨w/v, ?_⟩
    rw [Field.div_eq_mul_inv]
    have := Field.mul_inv_cancel hv
    grind
  · rintro ⟨w, hw⟩
    exact ⟨w*v, by grind⟩

/-- Absence of a primitive cube root in characteristic zero rules out a
    nonzero solution of the associated quadratic discriminant equation. -/
theorem no_sqrt {a b : K} (h : a^2 = -3 * b^2)
    (tors : ∀ t : K, t^3 = 1 → t = 1) (two : (2 : K) ≠ 0) (three : (3 : K) ≠ 0) :
    b = 0 := by
  apply Classical.byContradiction
  intro hb
  have h2 : 2*b ≠ 0 := by grind
  let w := (a-b)/(2*b)
  have hw : 2*b*w = a-b := by
    unfold w
    rw [Field.div_eq_mul_inv]
    have := Field.mul_inv_cancel h2
    grind
  have hq : w^2 + w + 1 = 0 := by grind
  have h1 := tors w (by grind)
  grind

def Poly (p d q : K) : Prop := (6*q+p-9)^2 - d^2 = 4*q^3

theorem other_root {u v p d : K}
    (h : Poly p d u) (h' : Poly p d v) (ne : u ≠ v) :
    (2*(u-3) + (v-3))^2 = -3 * ((v-3)^2 - 4*p) := by
  unfold Poly at h h'
  have hf : (u-v) * ((2*(u-3) + (v-3))^2 + 3*((v-3)^2 - 4*p)) = 0 := by grind
  grind

/-- Cyclicity is used only to propagate equality to 1 along the orbit. -/
theorem unique_resolvent {x y z q : K} (h : x*y*z = 1)
    (cyc : (x = 1 → y = 1) ∧ (y = 1 → z = 1) ∧ (z = 1 → x = 1))
    (tors : ∀ t : K, t^3 = 1 → t = 1) (two : (2 : K) ≠ 0) (three : (3 : K) ≠ 0)
    (hq : q ≠ 0) (hp : Poly (tr x y z * pair x y z) (disc x y z) q) :
    q = content x y z := by
  apply Classical.byContradiction
  intro hne
  have hd := other_root hp (resolvent h) hne
  unfold content at hd
  have hs : tr x y z = pair x y z := by
    have hh : (2*(q-3) + (tr x y z + pair x y z))^2 =
        -3 * (tr x y z - pair x y z)^2 := by grind
    have hh' := no_sqrt hh tors two three
    grind
  have he : (x-1)*(y-1)*(z-1) = 0 := by unfold tr pair at hs; grind
  have hx : x = 1 := by grind
  have hy := cyc.1 hx
  have hz := cyc.2.1 hy
  unfold tr pair at hd
  have eq : (2*q)^2 = 0 := by grind
  have cancel {a b : K} (ha : a ≠ 0) (hp : a*b = 0) : b = 0 := by
    have := Field.mul_inv_cancel ha
    grind
  have hp : 2*(q*(2*q))=0 := by grind
  exact hq (cancel two (cancel hq (cancel two hp)))

theorem norm_closed {x y z : K} (h : x*y*z = 1) :
    2 * nm x y z =
      6 * content x y z + tr x y z * pair x y z - 9 + disc x y z := by
  obtain ⟨h₁,h₂⟩ := norm_sum_diff h
  unfold lin at h₁
  unfold content
  grind

theorem content_ne {x y z : K} (h : x*y*z = 1) (ha : hil x y z ≠ 0)
    (hb : hil (y*z) (z*x) (x*y) ≠ 0) : content x y z ≠ 0 := by
  have hp : hil x y z * hil (y*z) (z*x) (x*y) = content x y z := by
    unfold hil content tr pair
    grind
  grind

theorem nonzero {x y z : K} (h : x*y*z = 1) (ha : hil x y z ≠ 0) :
    nm x y z ≠ 0 := by
  have h₁ := cycle h
  have h₂ := cycle (show y*z*x=1 by grind)
  unfold nm
  grind

/-- A fixed ratio of two Hilbert solutions contributes a ground-field cube. -/
theorem change_solution {x y a b c u v w : K}
    (h₁ : b = x*a) (h₂ : c = y*b) (h₃ : v = x*u) (h₄ : w = y*v)
    (ha : a ≠ 0) : u*v*w = (a*b*c) * (u/a)^3 := by
  rw [Field.div_eq_mul_inv]
  have := Field.mul_inv_cancel ha
  grind

/-- One action on the ambient field, retaining only the properties used here. -/
structure Action (K : Type) [Field K] where
  act : K → K
  mul : ∀ x y, act (x*y) = act x * act y
  fixes : ∀ w, w^3 = 1 → act w = w

theorem act_cubed (g : Action K) (x : K) : g.act (x^3) = g.act x ^ 3 := by
  rw [show x^3=x*x*x by grind, g.mul, g.mul]
  grind

theorem ratio {x y : K} (hy : y ≠ 0) (h : x^3 = y^3) :
    ∃ t : K, t^3 = 1 ∧ x = t*y := by
  refine ⟨x/y, ?_⟩
  rw [Field.div_eq_mul_inv]
  have hi := Field.mul_inv_cancel hy
  grind

/-- If g fixes a cube and α inverts it up to a ground-field cube, the root is
    fixed by g. Both actions fix μ₃ and commute at this root. -/
theorem descend (g α : Action K) {w v : K} (hw : w ≠ 0) (hv : v ≠ 0)
    (hg : g.act (w^3) = w^3) (hα : α.act (w^3) * w^3 = v^3)
    (comm : α.act (g.act w) = g.act (α.act w)) (fixed : g.act v = v) :
    g.act w = w := by
  rw [act_cubed] at hg hα
  obtain ⟨t, ht, tx⟩ := ratio hw hg
  have hx : (α.act w * w)^3 = v^3 := by grind
  obtain ⟨r, hr, rx⟩ := ratio hv hx
  have gx := congrArg g.act rx
  rw [g.mul, g.mul, g.fixes r hr, fixed, ← comm, tx, α.mul, α.fixes t ht] at gx
  have t₂ : t^2 = 1 := by grind
  grind

end Orbit

section Witt
variable {K : Type} [Field K]

/-- Integer lifts of a single additive row modulo 3, defined on nonzero elements. -/
structure Row (K : Type) [Field K] where
  val : K → Int
  add : ∀ {a b}, a ≠ 0 → b ≠ 0 → 3 ∣ val (a*b) - val a - val b

theorem nz {a b : K} (ha : a ≠ 0) (hb : b ≠ 0) : a*b ≠ 0 := by
  grind

theorem nzpow {a : K} (ha : a ≠ 0) (n : Nat) : a^n ≠ 0 := by
  induction n with
  | zero => grind
  | succ m ih =>
    rw [Semiring.pow_succ]
    exact nz ih ha

theorem read_pow (r : Row K) {a : K} (ha : a ≠ 0) (n : Nat) :
    3 ∣ r.val (a^n) - (n : Int) * r.val a := by
  induction n with
  | zero =>
    have h := r.add ha (show (1:K) ≠ 0 by grind)
    rw [Semiring.mul_one] at h
    rw [Semiring.pow_zero]
    omega
  | succ m ih =>
    have h := r.add (nzpow ha m) ha
    rw [Semiring.pow_succ, Int.natCast_succ, Int.add_mul, Int.one_mul]
    omega

theorem read_class (r : Row K) {a b : K} (ha : a ≠ 0) (h : Related a b) :
    3 ∣ r.val a - r.val b := by
  obtain ⟨t, ht⟩ := h
  have hn : t ≠ 0 := by grind
  have hb : b ≠ 0 := by grind
  have h₁ := read_pow r hn 3
  have h₂ := r.add hb (nzpow hn 3)
  rw [← ht] at h₂
  omega

/-- Y = norm * F^j * M^d modulo cubes. Use the lower row and Miller sign. -/
theorem read_carry (r : Row K) {Y N F M : K} {j d : Nat} {s : Int}
    (hy : Y ≠ 0) (hn : N ≠ 0) (hf : F ≠ 0) (hm : M ≠ 0)
    (desc : Related Y (N * F^j * M^d))
    (pivot : 3 ∣ r.val M - s) :
    3 ∣ r.val Y - (j : Int)*r.val F - r.val N - (d : Int)*s := by
  have h₁ := read_class r hy desc
  have h₂ := r.add (nz hn (nzpow hf j)) (nzpow hm d)
  have h₃ := r.add hn (nzpow hf j)
  have h₄ := read_pow r hf j
  have h₅ := read_pow r hm d
  have h₆ : 3 ∣ (d : Int)*(r.val M - s) := Int.dvd_mul_of_dvd_right pivot
  rw [Int.mul_sub] at h₆
  omega

end Witt

theorem cancel {N x : Int} (hn : N ≠ 0) :
    3*N ∣ N*x ↔ 3 ∣ x := by
  rw [Int.mul_comm 3 N]
  exact ⟨Int.dvd_of_mul_dvd_mul_left hn, Int.mul_dvd_mul_left N⟩

/-- j' = -j + Nd and b j - s a = Nk. The row inputs r and u are the
    Y/F^j coordinate and the descended Hilbert norm coordinate. -/
theorem calibrated {N j d a b k s r u f g : Int} (hn : N ≠ 0) (ht : 3 ∣ N)
    (sign : s*s = 1) (old : b*j - s*a = N*k) (coord : 3 ∣ r-u-d*s) :
    3*N ∣ (b+N*f)*(-j + N*d) + s*(a+N*g) ↔
    3 ∣ -k - f*j + s*(g + b*(r-u)) := by
  have he : (b+N*f)*(-j + N*d) + s*(a+N*g) =
      N*(-k - f*j + s*(g + b*(r-u)) + N*(f*d) - (s*b)*(r-u-d*s)) := by grind
  rw [he, cancel hn]
  have h₁ : 3 ∣ N*(f*d) := Int.dvd_mul_of_dvd_left ht
  have h₂ : 3 ∣ (s*b)*(r-u-d*s) := Int.dvd_mul_of_dvd_right coord
  omega

abbrev Stream := Nat → Int

def step : Stream
  | 0 => 3
  | n+1 => 3 * step n

theorem size (n : Nat) : step n = 3^(n+1) := by
  induction n with
  | zero => decide
  | succ n ih => rw [step, ih, Int.pow_succ 3 (n+1), Int.mul_comm]

theorem properties (n : Nat) : step n ≠ 0 ∧ 3 ∣ step n := by
  induction n with
  | zero => decide
  | succ n ih =>
    rw [step]
    exact ⟨Int.mul_ne_zero (by decide) ih.1, Int.dvd_mul_right 3 _⟩

/-- n=0 is the first modulus 3. a, b are height numerator and denominator
    lifts with increments g, f. No all-level assumption on their match. -/
theorem all_levels (a b f g j d s r u : Stream)
    (base : step 0 ∣ b 0 * j 0 - s 0 * a 0)
    (sa : ∀ n, a (n+1) = a n + step n * g n)
    (sb : ∀ n, b (n+1) = b n + step n * f n)
    (sj : ∀ n, j (n+1) = -j n + step n * d n)
    (ss : ∀ n, s (n+1) = -s n) (unit : ∀ n, s n * s n = 1)
    (row : ∀ n, 3 ∣ r n - u n - d n * s n) :
    (∀ n, step n ∣ b n * j n - s n * a n) ↔
    (∀ n k, b n * j n - s n * a n = step n * k →
      3 ∣ -k - f n * j n + s n * (g n + b n * (r n - u n))) := by
  have lift (n k) (hk : b n * j n - s n * a n = step n * k) :
      step (n+1) ∣ b (n+1) * j (n+1) - s (n+1) * a (n+1) ↔
      3 ∣ -k - f n * j n + s n * (g n + b n * (r n - u n)) := by
    rw [step, sa, sb, sj, ss, Int.neg_mul, Int.sub_neg]
    exact calibrated (properties n).1 (properties n).2 (unit n) hk (row n)
  constructor
  · exact fun h n k hk => (lift n k hk).mp (h (n+1))
  · intro good n
    induction n with
    | zero => exact base
    | succ n ih =>
      obtain ⟨k,hk⟩ := ih
      exact (lift n k hk).mpr (good n k hk)

/-- Inverting the orientation negates the norm trit. A nonzero trit
    cannot pass the height calibration in both orientations. -/
theorem orientation {s b t u : Int} (hs : s*s = 1) (hb : 3 ∣ b*b - 1)
    (left : 3 ∣ t - s*b*u) (right : 3 ∣ t + s*b*u) : 3 ∣ u := by
  have h : 3 ∣ s*b*u := by omega
  have h₁ : 3 ∣ s*b*(s*b*u) := Int.dvd_mul_of_dvd_right h
  have h₂ : 3 ∣ (b*b-1)*u := Int.dvd_mul_of_dvd_left hb
  have he : s*b*(s*b*u) = (b*b-1)*u + u := by grind
  omega

#print axioms cycle
#print axioms regular
#print axioms orbit_norm
#print axioms norm_product
#print axioms norm_sum_diff
#print axioms reciprocal_norm
#print axioms norm_quotient
#print axioms unscaled
#print axioms resolvent
#print axioms oriented
#print axioms norm_class
#print axioms cube_transfer
#print axioms no_sqrt
#print axioms other_root
#print axioms unique_resolvent
#print axioms norm_closed
#print axioms content_ne
#print axioms nonzero
#print axioms change_solution
#print axioms act_cubed
#print axioms ratio
#print axioms descend
#print axioms nz
#print axioms nzpow
#print axioms read_pow
#print axioms read_class
#print axioms read_carry
#print axioms cancel
#print axioms calibrated
#print axioms size
#print axioms properties
#print axioms all_levels
#print axioms orientation

end CubicCarry
