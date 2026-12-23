import Degree

/-! 13.19. Compatible chains of integral annihilators, at sparse levels. -/
namespace Annihilator

open Degree
variable {t : Pole.Data} (v : Tower t) {n r j k h : Nat}

def Period (j : Nat) (w : Nat → Int) := ∀ e, w (e + 3^j) = w e

theorem stretch {w : Nat → Int} (per : Period j w) (hj : j ≤ k) : Period k w := by
  obtain ⟨a,ha⟩ := Nat.pow_dvd_pow 3 hj
  intro e
  rw [ha]
  clear ha
  induction a with
  | zero => simp
  | succ a ih => rw [Nat.mul_succ, ← Nat.add_assoc, per, ih]

theorem subbit {w : Nat → Int} (hw : Bit w) : Bit (lane h k w) := by
  intro e
  unfold lane
  split
  · exact hw e
  · exact Or.inl rfl

theorem subper {w : Nat → Int} (per : Period j w) :
    Period (j+1) (lane (3^j) k w) := by
  intro e
  have hh : 0 < 3^j := Nat.pow_pos (by decide)
  rw [Nat.pow_succ, Nat.mul_comm, show e + 3*3^j = e + 3^j + 3^j + 3^j by omega]
  unfold lane
  unfold Period at per
  simp only [per, Nat.add_div_right _ hh]
  rw [show e/3^j+1+1+1=e/3^j+3 by omega, Nat.add_mod_right]

/-- Each nontrivial order triples the sum on a mask that ignores its top trit. -/
theorem triple {p : Nat} {f : Poly} {w : Nat → Int} (hw : Bit w)
    (per : Period j w) (kill : Masked p (3^j) f) (hm : mass f < p) :
    value w f = 3 * value (lane (3^j) 0 w) f := by
  have a := balanced hm kill (Nat.pow_pos (by decide)) hw per (k:=0) (by decide)
  have b := balanced hm kill (Nat.pow_pos (by decide)) hw per (k:=1) (by decide)
  have := lane_sum (3^j) w f
  simp only [Nat.reduceAdd] at a b
  omega

def Content (j k : Nat) (f : Poly) : Prop :=
  ∀ w, Bit w → Period j w → (3:Int)^k ∣ value w f

/-- Transfer only tests divisibility of folded coefficients, allowing
    arbitrary integral mixing among the folds of the same period. -/
def Transfers (r : Nat) (f g : Poly) : Prop :=
  ∀ j k, j ≤ r → k ≤ r → Content j k g → Content j k f

theorem projects {f g : Poly} (hp : ∀ w, Bit w → Period r w →
    (3:Int)^r ∣ value w f - value w g) : Transfers r f g := by
  intro j k hj hk hg w hw per
  have a := Pole.powers hk
  have b := Int.dvd_trans a (hp w hw (stretch per hj))
  have c := Int.dvd_add b (hg w hw per)
  rwa [Int.sub_add_cancel] at c

/-- One finite window. The level gap can be arbitrarily large. -/
structure Chain (k : Nat) where
  level : Nat → Nat
  f : Nat → Poly
  p : Nat → Nat
  pos : 1 ≤ level 0
  step : ∀ i, i+1 < k → level i < level (i+1)
  kill : ∀ i, i < k → Kills (p i) (v.d (level i)) (f i)
  small : ∀ i, i < k → mass (f i) < p i
  carry : ∀ i, i+1 < k → Transfers (level i) (f i) (f (i+1))

variable {v} {i : Nat}

theorem chain_level (s : Chain v k) (hi : i < k) : s.level 0 ≤ s.level i := by
  induction i with
  | zero => exact Nat.le_refl _
  | succ i ih => exact Nat.le_trans (ih (by omega)) (Nat.le_of_lt (s.step i hi))

/-- With a failed scalar digit at n, every level r≥n has a nontrivial
    degree and every gap increases its exponent by exactly the gap. -/
theorem rise (v : Tower t) (hn : 1 ≤ n) (hr : n ≤ r) (fail : ¬3^n ∣ t.u n - 2) :
    r-n < v.d r := Nat.lt_of_not_ge (mt (saving v hn hr).mp fail)

theorem follows (v : Tower t) (hn : 1 ≤ n) (hr : n ≤ r) (hr' : r < j)
    (fail : ¬3^n ∣ t.u n - 2) :
    v.d r < v.d j := by
  rw [missed v hn hr fail, missed v hn (by omega : n ≤ j) fail]
  omega

theorem propagate (s : Chain v k) (hn : 1 ≤ n) (hr : n ≤ s.level 0)
    (fail : ¬3^n ∣ t.u n - 2) (hi : i < k) {a : Nat} (length : i+a ≤ k)
    (cap : a ≤ s.level i) (hj : j < v.d (s.level i)) :
    Content j a (s.f i) := by
  induction a generalizing i j with
  | zero => intro w _ _; simp
  | succ a ih =>
    have hr' := Nat.le_trans hr (chain_level s hi)
    have dp := bound v (Nat.le_trans hn hr')
    obtain ⟨b,hb⟩ := Nat.exists_eq_succ_of_ne_zero (by omega : v.d (s.level i) ≠ 0)
    intro w hw per
    rw [triple hw (stretch per (show j ≤ b by omega)) (s.kill i hi b hb) (s.small i hi)]
    rw [Int.pow_succ, Int.mul_comm ((3:Int)^a), Int.mul_dvd_mul_iff_left (by decide : (3:Int) ≠ 0)]
    have need : Content (b+1) a (s.f i) := by
      by_cases ha : a = 0
      · subst a; intro z _ _; simp
      have hnext : i+1 < k := by omega
      have hstep := s.step i hnext
      have hd := follows v hn hr' hstep fail
      exact s.carry i hnext (b+1) a (by omega) (by omega)
        (ih hnext (by omega) (by omega) (by omega))
    exact need _ (subbit hw) (subper (stretch per (by omega : j ≤ b)))

/-- At the first sampled level, a single folded coefficient of low
    enough valuation forces agreement by n. -/
theorem force (s : Chain v k) (hk : 1 ≤ k) (cap : k ≤ s.level 0)
    (hn : 1 ≤ n) (space : n+j ≤ s.level 0)
    {w : Nat → Int} (hw : Bit w) (per : Period j w)
    (lowval : ¬(3:Int)^k ∣ value w (s.f 0)) :
    3^n ∣ t.u n - 2 := by
  apply Classical.byContradiction
  intro fail
  have hr : n ≤ s.level 0 := by omega
  have hd := rise v hn hr fail
  apply lowval
  exact propagate s hn hr fail (i:=0) (by omega) (by omega) cap (by omega : j < v.d (s.level 0)) w hw per

/-- The same polynomial automatically works for transfer. -/
theorem identity (r : Nat) (f : Poly) : Transfers r f f :=
  fun _ _ _ _ h => h

/-- Multiplication by an integer factor in the indicated projection
    is allowed. -/
theorem rescale {f g : Poly} (b : Int) (hp : ∀ w, Bit w → Period r w →
    (3:Int)^r ∣ value w f - b * value w g) : Transfers r f g := by
  intro j k hj hk hg w hw per
  have delta := Int.dvd_trans (Pole.powers hk) (hp w hw (stretch per hj))
  have hsum := Int.dvd_add delta (Int.dvd_mul_of_dvd_right (b:=b) (hg w hw per))
  rwa [Int.sub_add_cancel] at hsum

/-- Removing a common coefficient does not decrease the required
    precision when the common factor is prime to three. -/
theorem primitive_scale {f g : Poly} (a b : Int) (unit : ¬3 ∣ a)
    (hp : ∀ w, Bit w → Period r w →
    (3:Int)^r ∣ a * value w f - b * value w g) : Transfers r f g := by
  intro j k hj hk hg w hw per
  have delta := Int.dvd_trans (Pole.powers hk) (hp w hw (stretch per hj))
  have hsum := Int.dvd_add delta (Int.dvd_mul_of_dvd_right (b:=b) (hg w hw per))
  rw [Int.sub_add_cancel, Pole.cancel _ unit] at hsum
  exact hsum

theorem opposite {w : Nat → Int} (hw : Bit w) : Bit (fun e => 1-w e) := by
  intro e
  have := hw e
  change 1 - w e = 0 ∨ 1 - w e = 1
  omega

theorem parts (w : Nat → Int) (f : Poly) :
    value (fun _ => 1) f = value w f + value (fun e => 1-w e) f := by
  induction f with
  | nil => simp [value]
  | cons x f ih =>
    obtain ⟨e,c⟩ := x
    simp only [value, Int.mul_sub, Int.mul_one]
    omega

/-- A zero-sum polynomial spends at least twice the absolute value of any
    binary mask sum. -/
theorem twice {w : Nat → Int} {f : Poly} (hw : Bit w)
    (zero : value (fun _ => 1) f = 0) : 2*(value w f).natAbs ≤ mass f := by
  have h := distance f hw (opposite hw)
  have := parts w f
  omega

theorem light (s : Chain v k) (hk : 1 ≤ k) (cap : k ≤ s.level 0)
    (hn : 1 ≤ n) (space : n+j ≤ s.level 0)
    {w : Nat → Int} (hw : Bit w) (per : Period j w)
    (zero : value (fun _ => 1) (s.f 0) = 0)
    (hm : mass (s.f 0) < 2*3^k) (nz : value w (s.f 0) ≠ 0) :
    3^n ∣ t.u n - 2 := by
  apply force s hk cap hn space hw per
  intro hd
  have h := twice hw zero
  apply nz
  apply Degree.short (p:=3^k) (by omega)
  simpa using hd

theorem windows (v : Tower t) (evidence : ∀ n, 1 ≤ n →
    ∃ (k j : Nat) (s : Chain v k) (w : Nat → Int),
      1 ≤ k ∧ k ≤ s.level 0 ∧ n+j ≤ s.level 0 ∧ Bit w ∧ Period j w ∧
      ¬(3:Int)^k ∣ value w (s.f 0)) : t.exactScalar := by
  intro n hn
  obtain ⟨k,j,s,w,hk,cap,space,hw,per,lowval⟩ := evidence n hn
  exact force s hk cap hn space hw per lowval

/-- A short explicit integral annihilator for order 1 or 3h. -/
def filter (h : Nat) : Poly :=
  [(1,1),(0,-1),(h+1,1),(h,-1),(2*h+1,1),(2*h,-1)]

theorem filter_value (w : Nat → Int) :
    value w (filter h) = (w 1 + w (h+1) + w (2*h+1)) -
                         (w 0 + w h + w (2*h)) := by
  simp [value,filter]
  omega

theorem filter_mask (p h : Nat) : Masked p h (filter h) := by
  intro w _ per
  rw [filter_value,filter_value]
  simp only [show 2*h+1+h=1+3*h by omega, show 2*h+h=0+3*h by omega,
    show h+1+h=2*h+1 by omega, show h+h=2*h by omega, per, Nat.add_comm 1 h]
  have q : ∀ a b : Int, a=b → (p:Int) ∣ a-b := by
    intro a b hab
    rw [hab,Int.sub_self]
    exact Int.dvd_zero _
  apply q
  rw [Nat.zero_add]
  omega

theorem filter_low (h : Nat) :
    mass (filter (3*h)) = 6 ∧ value (fun _ => 1) (filter (3*h)) = 0 ∧
    value (tag 1) (filter (3*h)) = 3 := by
  refine ⟨rfl,?_,?_⟩
  · rw [filter_value]; decide
  · rw [filter_value]
    have u (n : Nat) : tag 1 (3*n) = 0 ∧ tag 1 (3*n+1) = 1 := by
      unfold tag
      constructor <;> split <;> omega
    rw [show 2*(3*h)=3*(2*h) by omega,(u h).1,(u h).2,(u (2*h)).1,(u (2*h)).2]
    decide

/-- Threshold sharpness for a single fold. -/
theorem sharp (p h : Nat) :
    Masked p (3*h) (filter (3*h)) ∧
    mass (filter (3*h)) = 2*3^1 ∧
    value (tag 1) (filter (3*h)) = 3^1 :=
  ⟨filter_mask p _,(filter_low h).1,(filter_low h).2.2⟩

/-- Two levels suffice for the same six terms with shift divisible by 3.
    All three low coefficients vanish mod 3, so the single-fold mod 3
    criterion alone would give no result at period 3. -/
theorem two (s : Chain v 2) (hn : 1 ≤ n) (space : n+1 ≤ s.level 0)
    (hf : s.f 0 = filter (3*h)) : 3^n ∣ t.u n - 2 := by
  have ht : Period 1 (tag 1) := by
    intro e
    simp [tag]
  apply force s (by decide) (by omega) hn space (tag_bit 1) ht
  rw [hf,(filter_low h).2.2]
  decide

#print axioms stretch
#print axioms subbit
#print axioms subper
#print axioms triple
#print axioms projects
#print axioms chain_level
#print axioms rise
#print axioms follows
#print axioms propagate
#print axioms force
#print axioms identity
#print axioms rescale
#print axioms primitive_scale
#print axioms opposite
#print axioms parts
#print axioms twice
#print axioms light
#print axioms windows
#print axioms filter_value
#print axioms filter_mask
#print axioms filter_low
#print axioms sharp
#print axioms two
end Annihilator
