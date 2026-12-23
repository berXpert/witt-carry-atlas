import Pole

/-! Chapter 13.18. Root degree and arbitrary-degree integral annihilators. -/

namespace Degree

open Pole

/-- d is the exponent of 3 in the Kummer root degree. The arithmetic
    identification with the relative order is an explicit external input. -/
structure Tower (t : Data) where
  d : Nat → Nat
  order : ∀ r, 1 ≤ r → ∀ a, t.agree r (3^a) ↔ d r ≤ a

variable {t : Data} (v : Tower t) {r n j : Nat}

def Tower.degree (r : Nat) := 3^(v.d r)

/-- Minimal degree for all primitive directions. -/
def Tower.primitive (r : Nat) : Nat :=
  if v.d r = 0 then 1 else 2*3^(v.d r-1)

theorem bound (hr : 1 ≤ r) : v.d r ≤ r :=
  (v.order r hr r).mp (t.bound hr)

theorem saving (hn : 1 ≤ n) (hr : n ≤ r) :
    v.d r ≤ r-n ↔ 3^n ∣ t.u n - 2 := by
  rw [← v.order r (by omega), t.shifted hn hr]

theorem full (hr : 1 ≤ r) : v.d r = 0 ↔ 3^r ∣ t.u r - 2 := by
  simpa using saving v hr (Nat.le_refl r)

theorem growth (hr : 1 ≤ r) :
    v.d (r+1) = 0 ∨ v.d (r+1) = v.d r+1 := by
  have h (a : Nat) : v.d (r+1) ≤ a+1 ↔ v.d r ≤ a := by
    rw [← v.order (r+1) (by omega), Nat.pow_succ, Nat.mul_comm, t.lift hr,
      v.order r hr]
  have h₁ := (h (v.d r)).mpr (Nat.le_refl _)
  have h₂ := h (v.d (r+1)-1)
  omega

theorem missed (hn : 1 ≤ n) (hr : n ≤ r) (fail : ¬ 3^n ∣ t.u n - 2) :
    v.d r = r-n+v.d n := by
  induction r with
  | zero => omega
  | succ r ih =>
    by_cases he : n = r+1
    · simp [he]
    have hr : n ≤ r := by omega
    have hi := ih hr
    have hf := mt (saving v hn (Nat.le_succ_of_le hr)).mp fail
    change v.d (r+1) = r+1-n+v.d n
    rcases growth v (by omega : 1 ≤ r) with hz|hg
    · exact (hf (by rw [hz]; omega)).elim
    rw [hg,hi]
    omega

theorem triples (hn : 1 ≤ n) (hr : n ≤ r) (fail : ¬ 3^n ∣ t.u n - 2) :
    v.degree (r+1) = 3*v.degree r ∧ v.primitive (r+1) = 3*v.primitive r := by
  have hg : v.d (r+1) = v.d r+1 := by
    rw [missed v hn (Nat.le_succ_of_le hr) fail, missed v hn hr fail]
    omega
  have hf : 0 < v.d r := by have := mt (saving v hn hr).mp fail; omega
  rw [Tower.degree, Tower.degree, Tower.primitive, Tower.primitive,
    hg, if_neg (by omega), if_neg (by omega),
    show v.d r+1-1=(v.d r-1)+1 by omega, Nat.pow_succ, Nat.pow_succ]
  omega

/-- An integer formulation of little-o on some unbounded sequence. -/
def Saving (f : Nat → Nat) := ∀ n, 1 ≤ n → ∃ r, n ≤ r ∧ f r ≤ 3^(r-n)

theorem root_criterion : Saving v.degree ↔ t.exactScalar := by
  constructor
  · intro h n hn
    obtain ⟨r, hr, h₁⟩ := h n hn
    apply (saving v hn hr).mp
    exact Nat.le_of_not_gt (fun h₂ => Nat.not_lt_of_ge h₁
      (Nat.pow_lt_pow_right (by decide : 1 < 3) h₂))
  · intro h n hn
    exact ⟨n, Nat.le_refl _, by simp [Tower.degree, (full v hn).mpr (h n hn)]⟩

theorem polynomial_criterion : Saving v.primitive ↔ t.exactScalar := by
  constructor
  · intro h
    apply (root_criterion v).mp
    intro n hn
    obtain ⟨r, hr, h₁⟩ := h (n+1) (by omega)
    refine ⟨r, by omega, ?_⟩
    rw [Tower.degree, show r-n = (r-(n+1))+1 by omega, Nat.pow_succ]
    unfold Tower.primitive at h₁
    split at h₁
    · rename_i eq
      rw [eq, Nat.pow_zero]
      omega
    · rw [show v.d r = v.d r-1+1 by omega, Nat.pow_succ]; omega
  · intro h n hn
    exact ⟨n, Nat.le_refl _, by simp [Tower.primitive, (full v hn).mpr (h n hn)]⟩
/-- A sparse list of exponents and signed coefficients, with repeated
    exponents permitted. -/
abbrev Poly := List (Nat × Int)

def value (w : Nat → Int) : Poly → Int
  | [] => 0
  | (e,c)::f => c*w e + value w f

def mass : Poly → Nat
  | [] => 0
  | (_,c)::f => c.natAbs + mass f

def Bit (w : Nat → Int) := ∀ e, w e = 0 ∨ w e = 1

theorem distance (f : Poly) {w z : Nat → Int} (hw : Bit w) (hz : Bit z) :
    (value w f - value z f).natAbs ≤ mass f := by
  induction f with
  | nil => simp [value, mass]
  | cons a f ih =>
    obtain ⟨e,c⟩ := a
    simp only [mass, value]
    rcases hw e with h|h <;> rcases hz e with k|k <;>
      rw [h,k] <;> simp only [Int.mul_zero, Int.mul_one] <;> omega

theorem short {p : Nat} {a : Int} (h : a.natAbs < p) (hp : (p:Int) ∣ a) :
    a = 0 := by
  rcases Int.lt_trichotomy 0 a with h₁|h₁|h₁
  · have := Int.le_of_dvd h₁ hp; omega
  · omega
  · have := Int.le_of_dvd (show -a > 0 by omega) (Int.dvd_neg.mpr hp); omega

/-- Coefficient form of annihilation on primitive roots of order 3h.
    The factor X^h-1 annihilates the imprimitive roots. The resulting
    product vanishes modulo X^(3h)-1, so each periodic mask gives zero. -/
def Masked (p h : Nat) (f : Poly) : Prop :=
  ∀ w : Nat → Int, Bit w → (∀ e, w (e+3*h) = w e) →
    (p:Int) ∣ value (fun e => w (e+h)) f - value w f

def Kills (p d : Nat) (f : Poly) : Prop :=
  ∀ a : Nat, d = a+1 → Masked p (3^a) f

variable {p h : Nat} {f : Poly}

theorem rotate (hm : mass f < p) (kill : Masked p h f)
    {w : Nat → Int} (hw : Bit w) (per : ∀ e, w (e+3*h) = w e) :
    value (fun e => w (e+h)) f = value w f := by
  apply Int.sub_eq_zero.mp
  apply short _ (kill w hw per)
  exact Nat.lt_of_le_of_lt (distance f (fun e => hw (e+h)) hw) hm

def lane (h k : Nat) (w : Nat → Int) (e : Nat) : Int :=
  if e/h % 3 = k then w e else 0

theorem lane_sum (h : Nat) (w : Nat → Int) (f : Poly) :
    value w f = value (lane h 0 w) f + value (lane h 1 w) f +
      value (lane h 2 w) f := by
  induction f with
  | nil => simp [value]
  | cons a f ih =>
    obtain ⟨e,c⟩ := a
    have hh : e/h%3=0 ∨ e/h%3=1 ∨ e/h%3=2 := by omega
    simp only [value, ih]
    rcases hh with h|h|h <;> simp [lane,h] <;> omega

theorem balanced (hm : mass f < p) (kill : Masked p h f) (hh : 0 < h)
    {w : Nat → Int} (hw : Bit w) (per : ∀ e, w (e+h) = w e)
    {k : Nat} (hk : k < 2) :
    value (lane h k w) f = value (lane h (k+1) w) f := by
  have bit : Bit (lane h (k+1) w) := by
    intro e
    simp only [lane]
    split
    · apply hw
    · omega
  have periodic (e : Nat) : lane h (k+1) w (e+3*h) = lane h (k+1) w e := by
    rw [show e+3*h=e+h+h+h by omega]
    simp only [lane, per, Nat.add_div_right _ hh]
    have eq : (e/h+1+1+1)%3=e/h%3 := by omega
    rw [eq]
  have eq : lane h k w = (fun e => lane h (k+1) w (e+h)) := by
    funext e
    simp only [lane, per, Nat.add_div_right _ hh]
    split <;> split <;> omega
  rw [eq]
  exact rotate hm kill bit periodic

theorem divisible (hm : mass f < p) (kill : Masked p h f) (hh : 0 < h)
    {w : Nat → Int} (hw : Bit w) (per : ∀ e, w (e+h) = w e) :
    (3:Int) ∣ value w f := by
  have h₁ := balanced hm kill hh hw per (k:=0) (by decide)
  have h₂ := balanced hm kill hh hw per (k:=1) (by decide)
  rw [lane_sum h w f, h₁,h₂]
  exact ⟨value (lane h 2 w) f, by simp only [Nat.reduceAdd]; omega⟩
/-- It suffices to find one low-trit class whose total coefficient
    is nonzero modulo three. -/
theorem low (kill : Kills p (v.d r) f) (hm : mass f < p)
    {w : Nat → Int} (hw : Bit w) (per : ∀ e, w (e+3^j) = w e)
    (detect : ¬ (3:Int) ∣ value w f) : v.d r ≤ j := by
  cases eq : v.d r with
  | zero => omega
  | succ a =>
    by_cases ha : j ≤ a
    · obtain ⟨q,hq⟩ := Nat.pow_dvd_pow 3 ha
      apply False.elim
      apply detect
      apply divisible hm (kill a eq) (Nat.pow_pos (by decide)) hw
      intro e
      rw [hq]
      clear hq
      induction q with
      | zero => simp
      | succ q ih => rw [Nat.mul_succ, ← Nat.add_assoc, per, ih]
    omega

theorem arbitrary_degree (hn : 1 ≤ n) (hr : n ≤ r)
    (kill : Kills p (v.d r) f) (hm : mass f < p)
    {w : Nat → Int} (hw : Bit w) (per : ∀ e, w (e+3^(r-n)) = w e)
    (detect : ¬ (3:Int) ∣ value w f) : 3^n ∣ t.u n - 2 :=
  (saving v hn hr).mp (low v kill hm hw per detect)

theorem sparse_family (h : ∀ n, 1 ≤ n → ∃ r p f w, n ≤ r ∧
    Kills p (v.d r) f ∧ mass f < p ∧ Bit w ∧
    (∀ e, w (e+3^(r-n)) = w e) ∧ ¬ (3:Int) ∣ value w f) :
    t.exactScalar := by
  intro n hn
  obtain ⟨r,p,f,w,hr,k,m,b,per,hf⟩ := h n hn
  exact arbitrary_degree v hn hr k m b per hf

def tag (k e : Nat) : Int := if e%3 = k then 1 else 0

def slope (f : Poly) : Int := value (fun e => e) f

theorem tag_bit (k : Nat) : Bit (tag k) := by
  intro e; unfold tag; split <;> omega

theorem slope_tags (f : Poly) :
    (3:Int) ∣ slope f - (value (tag 1) f + 2*value (tag 2) f) := by
  unfold slope
  induction f with
  | nil => simp [value]
  | cons a f ih =>
    obtain ⟨e,c⟩ := a
    have aux : (3:Int) ∣ (e:Int) - (tag 1 e + 2*tag 2 e) := by
      unfold tag
      split <;> split <;> omega
    have hf := Int.dvd_mul_of_dvd_right (b:=c) aux
    rw [Int.mul_sub, Int.mul_add, show c*(2*tag 2 e) = 2*(c*tag 2 e) by grind] at hf
    simp only [value]
    omega

theorem slope_obstruction {a : Nat} (kill : Masked p (3^a) f)
    (hm : mass f < p) : (3:Int) ∣ slope f := by
  have hs := slope_tags f
  cases a with
  | zero =>
    have hb : value (tag 1) f = value (tag 2) f := by
      have hh := balanced hm kill (by decide) (w:=fun _ => 1)
        (fun _ => Or.inr rfl) (fun _ => rfl) (k:=1) (by decide)
      have ht (k : Nat) : lane 1 k (fun _ => 1) = tag k := by funext e; simp [lane, tag]
      simpa [ht] using hh
    omega
  | succ a =>
    have hh (k : Nat) : (3:Int) ∣ value (tag k) f := by
      apply divisible hm kill (Nat.pow_pos (by decide)) (tag_bit k)
      intro e
      unfold tag
      rw [Nat.pow_succ, Nat.add_mul_mod_self_right]
    have h₁ := hh 1
    have h₂ := hh 2
    omega

theorem slope_test (hr : 1 ≤ r) (kill : Kills p (v.d r) f)
    (hm : mass f < p) (unit : ¬ (3:Int) ∣ slope f) :
    3^r ∣ t.u r - 2 := by
  apply (full v hr).mp
  cases eq : v.d r with
  | zero => rfl
  | succ a => exact (unit (slope_obstruction (kill a eq) hm)).elim

theorem slope_family (h : ∀ n, 1 ≤ n → ∃ r p f, n ≤ r ∧
    Kills p (v.d r) f ∧ mass f < p ∧ ¬ (3:Int) ∣ slope f) :
    t.exactScalar := by
  apply t.cofinal.mpr
  intro n hn
  obtain ⟨r,p,f,hr,k,m,s⟩ := h n hn
  refine ⟨r,hr,?_⟩
  rw [t.bridge (by omega : 1 ≤ r), Int.natCast_one, Int.mul_one]
  exact slope_test v (by omega) k m s

set_option exponentiation.threshold 24000 in
theorem ninth_residues :
    (51145:Int)^256 % 59049 = 41848 ∧
    (41848:Int)^23204 % 59049 = 28030 ∧
    (-2:Int)^16013 % 59049 = 28030 ∧
    20*16013 % 19683 = 5332 := by decide

theorem ninth (action : t.d 9 ^ t.c 9 % 59049 = 28030)
    (torsion : t.k 9 = 16013) (hr : 9 ≤ r) :
    v.degree r ≤ 3^(r-9) := by
  apply Nat.pow_le_pow_right (by decide : 0 < 3)
  apply (saving v (by decide) hr).mpr
  apply (t.exact_level (by decide : 1 ≤ 9)).mp
  rw [torsion, Int.dvd_iff_emod_eq_zero, ← Int.emod_eq_emod_iff_emod_sub_eq_zero]
  exact action.trans ninth_residues.2.2.1.symm

/-- A common integral annihilator can use the product of detector primes.
    Bezout coefficients are supplied as witnesses of coprimality. -/
theorem combine {q d : Nat} {a b : Int}
    (bez : a*p + b*q = 1) (hp : Kills p d f) (hq : Kills q d f) :
    Kills (p*q) d f := by
  intro n hn w hw per
  have dp := hp n hn w hw per
  have dq := hq n hn w hw per
  let z := value (fun e => w (e+3^n)) f - value w f
  obtain ⟨u,hu⟩ := (show (p:Int) ∣ z from dp)
  obtain ⟨v,hv⟩ := (show (q:Int) ∣ z from dq)
  refine ⟨a*v+b*u, ?_⟩
  rw [Int.natCast_mul]
  change z = _
  calc
    z = (a*p + b*q)*z := by rw [bez, Int.one_mul]
    _ = a*p*(q*v)+b*q*(p*u) := by rw [← hu, ← hv, Int.add_mul]
    _ = _ := by grind

/-- The mass cutoff is sharp even if the input is the monomial pX. -/
theorem sharp (p d : Nat) (hp : ¬3 ∣ p) :
    let f : Poly := [(1,p)]
    Kills p d f ∧ mass f = p ∧ ¬(3:Int) ∣ slope f := by
  refine ⟨?_, by simp [mass], ?_⟩
  · intro a _ w _ _
    simp only [value, Int.add_zero]
    rw [← Int.mul_sub]
    exact Int.dvd_mul_right _ _
  · simp [slope,value]
    exact fun h => hp (Int.ofNat_dvd.mp h)

#print axioms bound
#print axioms saving
#print axioms full
#print axioms growth
#print axioms missed
#print axioms triples
#print axioms root_criterion
#print axioms polynomial_criterion
#print axioms distance
#print axioms short
#print axioms rotate
#print axioms lane_sum
#print axioms balanced
#print axioms divisible
#print axioms low
#print axioms arbitrary_degree
#print axioms sparse_family
#print axioms tag_bit
#print axioms slope_tags
#print axioms slope_obstruction
#print axioms slope_test
#print axioms slope_family
#print axioms ninth_residues
#print axioms ninth
#print axioms combine
#print axioms sharp
end Degree
