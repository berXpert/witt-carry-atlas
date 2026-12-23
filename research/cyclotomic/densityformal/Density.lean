import Pole

/-! Chapter 13.17. Complementary denominator actions and bounds from collisions.
    All normalized powers use the unsmoothed exponent convention of 13.16. -/

namespace Density

open Pole

/-- Removing a group of factors whose *combined* Artin action is trivial.
    Both parts may depend on the observed coordinate. -/
def Complement (t : Data) (r : Nat) (d : Int) : Prop :=
  ∃ e : Int, t.d r = d * e ∧ 3^(r+1) ∣ e ^ t.c r - 1

theorem remove {t : Data} {r : Nat} {d : Int} (hd : Complement t r d) :
    3^(r+1) ∣ d ^ t.c r - t.d r ^ t.c r := by
  obtain ⟨e,h,h₁⟩ := hd
  rw [h, Int.mul_pow, show d^t.c r - d^t.c r * e^t.c r =
    (-(d^t.c r))*(e^t.c r-1) by grind]
  exact Int.dvd_mul_of_dvd_right h₁

theorem residual {t : Data} {r : Nat} {d : Int} (hd : Complement t r d)
    (hr : 1 ≤ r) (x : Nat) :
    3^(r+1) ∣ (d ^ t.c r)^x - ((-2:Int)^t.k r)^x ↔
    3^r ∣ (t.u r - 2)*x := by
  rw [Pole.replace (raise_power (remove hd) x)]
  exact t.bridge hr x

/-- Equality of the two relative actions, with denominators cleared. -/
def Coincide (t : Data) (r x y : Nat) (dx dy : Int) : Prop :=
  3^(r+1) ∣ (dx ^ t.c r)^x * ((-2:Int)^t.k r)^y -
             (dy ^ t.c r)^y * ((-2:Int)^t.k r)^x

theorem cross {t : Data} {r x y : Nat} {dx dy : Int}
    (hr : 1 ≤ r) (hx : Complement t r dx) (hy : Complement t r dy) :
    Coincide t r x y dx dy ↔ 3^r ∣ (t.u r - 2)*((x:Int)-y) := by
  have aux (d : Int) (h : Complement t r d) (i j : Nat) :
      3^(r+1) ∣ (d ^ t.c r)^i * ((-2:Int)^t.k r)^j -
                 (-2:Int)^(t.b r*i + t.k r*j) := by
    have h₁ := (Pole.replace (remove h)).mpr (t.rational r hr)
    rw [Int.pow_add (-2), Int.pow_mul, Int.pow_mul, ← Int.sub_mul]
    exact Int.dvd_mul_of_dvd_left (raise_power h₁ i)
  unfold Coincide
  rw [Pole.replace (aux dx hx x y), ← Int.dvd_neg, Int.neg_sub,
      Pole.replace (aux dy hy y x), ← Int.dvd_neg, Int.neg_sub, Pole.compare]
  simp only [Int.natCast_add, Int.natCast_mul]
  rw [show (t.b r:Int)*x + t.k r*y - (t.b r*y + t.k r*(x:Int)) =
      ((t.b r:Int)-t.k r)*((x:Int)-y) by grind,
    ← cancel r (by decide : ¬ (3:Int) ∣ -2),
    ← cancel r (y:=(t.u r - 2)*((x:Int)-y)) (t.unit r hr)]
  have h : 3^r ∣ -2*(((t.b r:Int)-t.k r)*((x:Int)-y)) -
        t.b r*((t.u r-2)*((x:Int)-y)) := by
    rw [show -2*(((t.b r:Int)-t.k r)*((x:Int)-y)) -
        t.b r*((t.u r-2)*((x:Int)-y)) =
        (2*(t.k r:Int)-t.u r*t.b r)*((x:Int)-y) by grind]
    exact Int.dvd_mul_of_dvd_left (t.proj r hr)
  simpa using Pole.replace (z:=0) h

/-- Finite injection bound, without adding a library dependency. -/
theorem subset_size {xs ys : List Nat} (h : xs.Nodup)
    (sub : ∀ x, x ∈ xs → x ∈ ys) : xs.length ≤ ys.length := by
  induction xs generalizing ys with
  | nil => simp
  | cons x xs ih =>
    obtain ⟨hx,hxs⟩ := List.nodup_cons.mp h
    have hy := sub x (by simp)
    have hi : xs.length ≤ (ys.erase x).length := by
      apply ih hxs
      intro j hj
      have hjx : j ≠ x := by intro h₁; subst j; contradiction
      exact (List.mem_erase_of_ne hjx).mpr (sub j (by simp [hj]))
    rw [List.length_erase_of_mem hy] at hi
    have := List.length_pos_of_mem hy
    simp only [List.length_cons]
    omega

theorem unique_codes {xs : List Nat} {f : Nat → Nat} (h : xs.Nodup)
    (inj : ∀ x, x ∈ xs → ∀ y, y ∈ xs → f x = f y → x = y) :
    (xs.map f).Nodup := by
  rw [List.nodup_iff_pairwise_ne, List.pairwise_map]
  exact List.Pairwise.imp_of_mem
    (fun {x y} hx hy hxy h₁ => hxy (inj x hx y hy h₁)) h

/-- Split a coordinate into a high digit block of size g and a low block of
    size q. If the observed label fixes the low block, at most g coordinates
    can carry the same label. -/
theorem packing {xs : List Nat} {q g colors : Nat} {label : Nat → Nat}
    (hq : 0 < q) (h : xs.Nodup)
    (size : ∀ x, x ∈ xs → x < g*q) (bound : ∀ x, x ∈ xs → label x < colors)
    (low : ∀ x, x ∈ xs → ∀ y, y ∈ xs → label x = label y → x % q = y % q) :
    xs.length ≤ colors*g := by
  let code := fun x => label x*g + x/q
  have top (x : Nat) (hx : x ∈ xs) := (Nat.div_lt_iff_lt_mul hq).mpr (size x hx)
  have hu : (xs.map code).Nodup := by
    apply unique_codes h
    intro x hx y hy he
    have eq : label x = label y := by
      unfold code at he
      rcases Nat.lt_trichotomy (label x) (label y) with hl|hl|hl
      · have hb := Nat.mul_le_mul_right g hl
        rw [Nat.succ_mul] at hb
        exact False.elim ((Nat.ne_of_lt (Nat.lt_add_right (y/q)
          (Nat.lt_of_lt_of_le (Nat.add_lt_add_left (top x hx) _) hb))) he)
      · exact hl
      · have hb := Nat.mul_le_mul_right g hl
        rw [Nat.succ_mul] at hb
        exact False.elim ((Nat.ne_of_lt (Nat.lt_add_right (x/q)
          (Nat.lt_of_lt_of_le (Nat.add_lt_add_left (top y hy) _) hb))) he.symm)
    have hl := low x hx y hy eq
    unfold code at he
    rw [eq] at he
    have hh : x/q=y/q := by omega
    calc
      x = x%q+q*(x/q) := (Nat.mod_add_div x q).symm
      _ = y := by rw [hl, hh, Nat.mod_add_div]
  have hs : (xs.map code).length ≤ (List.range (colors*g)).length := by
    apply subset_size hu
    intro a ha
    obtain ⟨x,hx,rfl⟩ := List.mem_map.mp ha
    apply List.mem_range.mpr
    have hb := Nat.mul_le_mul_right g (bound x hx)
    rw [Nat.succ_mul] at hb
    unfold code
    have := top x hx
    omega
  simpa using hs

/-- Same labels imply equality of relative complementary actions.
    No label is required to represent the identity. -/
structure Sample (t : Data) (r : Nat) where
  xs : List Nat
  d : Nat → Int
  label : Nat → Nat
  colors : Nat
  distinct : xs.Nodup
  range : ∀ x, x ∈ xs → x < 3^r
  neutral : ∀ x, x ∈ xs → Complement t r (d x)
  bound : ∀ x, x ∈ xs → label x < colors
  same : ∀ x, x ∈ xs → ∀ y, y ∈ xs → label x = label y →
    Coincide t r x y (d x) (d y)

variable {t : Data} {n r : Nat}

/-- If the first n digits fail to match, equal observations agree on
    the lowest r-n+1 trits of the Kummer displacement. -/
theorem separation (s : Sample t r) (hn : 1 ≤ n) (hr : n ≤ r)
    (fail : ¬3^n ∣ t.u n - 2) (x : Nat) (hx : x ∈ s.xs)
    (y : Nat) (hy : y ∈ s.xs) (eq : s.label x = s.label y) :
    x % 3^(r-n+1) = y % 3^(r-n+1) := by
  have h := (cross (by omega : 1 ≤ r) (s.neutral x hx) (s.neutral y hy)).mp
    (s.same x hx y hy eq)
  rw [Int.mul_comm] at h
  rw [← Int.ofNat_inj, Int.natCast_emod, Int.natCast_emod,
      Int.emod_eq_emod_iff_emod_sub_eq_zero, ← Int.dvd_iff_emod_eq_zero,
      Int.natCast_pow, Int.cast_ofNat_Int]
  apply Classical.byContradiction
  intro low
  exact fail ((Pole.replace (z:=2) (t.coherent n r hn hr)).mp (Pole.depth hr low h))

theorem cap (s : Sample t r) (hn : 1 ≤ n) (hr : n ≤ r)
    (fail : ¬3^n ∣ t.u n - 2) :
    s.xs.length ≤ s.colors * 3^(n-1) := by
  apply packing (Nat.pow_pos (by decide)) s.distinct _ s.bound (separation s hn hr fail)
  intro x hx
  rw [← Nat.pow_add, show n-1+(r-n+1)=r by omega]
  exact s.range x hx

theorem force (s : Sample t r) (hn : 1 ≤ n) (hr : n ≤ r)
    (big : s.colors * 3^(n-1) < s.xs.length) : 3^n ∣ t.u n - 2 :=
  Classical.byContradiction fun fail => Nat.not_lt_of_ge (cap s hn hr fail) big

theorem unbounded (h : ∀ n, 1 ≤ n → ∃ r, n ≤ r ∧
    ∃ s : Sample t r, s.colors * 3^(n-1) < s.xs.length) : t.exactScalar := by
  intro n hn
  obtain ⟨r, hr, s, hs⟩ := h n hn
  exact force s hn hr hs

/-- Count successful coordinates in the conditional cyclic quotient. -/
def successes (t : Data) (r : Nat) : List Nat :=
  (List.range (3^r)).filter (fun x => decide (3^r ∣ (t.u r - 2)*(x:Int)))

theorem mem_success {x : Nat} : x ∈ successes t r ↔
    x < 3^r ∧ 3^r ∣ (t.u r - 2)*(x:Int) := by
  simp [successes]

theorem keep_all (t : Data) (r : Nat) : Complement t r (t.d r) :=
  ⟨1, by simp, by simp [Int.one_pow]⟩

def kernel (t : Data) (r : Nat) (hr : 1 ≤ r) : Sample t r where
  xs := successes t r
  d _ := t.d r
  label _ := 0
  colors := 1
  distinct := List.Pairwise.filter _ List.nodup_range
  range _ h := (mem_success.mp h).1
  neutral _ _ := keep_all t r
  bound _ _ := by decide
  same x hx y hy _ := by
    apply (cross hr (keep_all t r) (keep_all t r)).mpr
    rw [Int.mul_sub]
    exact Int.dvd_sub (mem_success.mp hx).2 (mem_success.mp hy).2

theorem lower (hn : 1 ≤ n) (hr : n ≤ r) (good : 3^n ∣ t.u n - 2) :
    3^n ≤ (successes t r).length := by
  have h := (t.bridge (by omega : 1 ≤ r) _).mp ((t.shifted hn hr).mpr good)
  let xs := List.range (3^n)
  let f (z : Nat) := 3^(r-n)*z
  have hp : 0 < 3^(r-n) := Nat.pow_pos (by decide)
  have hu : (xs.map f).Nodup :=
    unique_codes List.nodup_range fun _ _ _ _ he => Nat.mul_left_cancel hp he
  have hs : (xs.map f).length ≤ (successes t r).length := by
    apply subset_size hu
    intro a ha
    obtain ⟨z,hz,rfl⟩ := List.mem_map.mp ha
    apply mem_success.mpr
    constructor
    · have he := Nat.mul_lt_mul_of_pos_left (List.mem_range.mp hz) hp
      rw [← Nat.pow_add, Nat.sub_add_cancel hr] at he
      exact he
    · unfold f
      rw [Int.natCast_mul, ← Int.mul_assoc]
      exact Int.dvd_mul_of_dvd_left h
  simpa [xs] using hs

theorem upper (hn : 1 ≤ n) (hr : n ≤ r) (fail : ¬3^n ∣ t.u n - 2) :
    (successes t r).length ≤ 3^(n-1) := by
  simpa [kernel] using cap (kernel t r (by omega)) hn hr fail

theorem threshold (hn : 1 ≤ n) (hr : n ≤ r) :
    3^(n-1) < (successes t r).length ↔ 3^n ∣ t.u n - 2 := by
  constructor
  · exact fun big => Classical.byContradiction fun bad =>
      Nat.not_lt_of_ge (upper hn hr bad) big
  · intro h
    exact Nat.lt_of_lt_of_le
      (Nat.pow_lt_pow_right (by decide) (by omega : n-1 < n)) (lower hn hr h)

theorem sharp (hn : 1 ≤ n) (hr : n+1 ≤ r) (good : 3^n ∣ t.u n - 2)
    (bad : ¬3^(n+1) ∣ t.u (n+1) - 2) : (successes t r).length = 3^n :=
  Nat.le_antisymm (upper (by omega) hr bad) (lower hn (by omega) good)

theorem count_le (s : Sample t r) : s.xs.length ≤ 3^r := by
  simpa using subset_size (ys:=List.range (3^r)) s.distinct
    (fun x hx => List.mem_range.mpr (s.range x hx))

theorem zero_passes (t : Data) (r : Nat) : 1 ≤ (successes t r).length := by
  apply List.length_pos_of_mem (a:=0)
  exact mem_success.mpr ⟨Nat.pow_pos (by decide), by simp⟩

/-- At most as many coordinates can carry each label as there are successes.
    The labels themselves need not be successes. -/
theorem density (s : Sample t r) (hr : 1 ≤ r) :
    s.xs.length ≤ s.colors * (successes t r).length := by
  have step (j : Nat) (hj : j ≤ r) :
      3^j ∣ t.u j - 2 ∨ s.xs.length ≤ s.colors * (successes t r).length := by
    induction j with
    | zero => left; simp
    | succ j ih =>
      by_cases good : 3^(j+1) ∣ t.u (j+1) - 2
      · exact Or.inl good
      right
      rcases ih (by omega) with prev | done
      · apply Nat.le_trans (cap s (by omega) hj good)
        apply Nat.mul_le_mul_left
        by_cases zero : j = 0
        · subst j; exact zero_passes t r
        exact lower (by omega : 1 ≤ j) (by omega) prev
      exact done
  rcases step r (Nat.le_refl r) with h | done
  · by_cases empty : s.xs = []
    · simp [empty]
    obtain ⟨x,hx⟩ := List.exists_mem_of_ne_nil _ empty
    have c : 1 ≤ s.colors := Nat.le_trans (Nat.succ_pos _) (s.bound x hx)
    have h₁ := Nat.mul_le_mul_right (3^r) c
    rw [Nat.one_mul] at h₁
    exact Nat.le_trans (count_le s)
      (Nat.le_trans h₁ (Nat.mul_le_mul_left _ (lower hr (Nat.le_refl r) h)))
  exact done

theorem cofinal :
    t.exactScalar ↔ ∀ n, 1 ≤ n → ∃ r, n ≤ r ∧ 3^(n-1) < (successes t r).length := by
  constructor
  · intro h n hn
    exact ⟨n, Nat.le_refl _, (threshold hn (Nat.le_refl n)).mpr (h n hn)⟩
  · intro h n hn
    obtain ⟨r, hr, big⟩ := h n hn
    exact (threshold hn hr).mp big

/- The last inert symbol checks under the supplied arithmetic actions. -/
set_option exponentiation.threshold 800 in
theorem last_two :
    (2187:Int) ∣ 709 - (-2)^25 ∧ (6561:Int) ∣ 1786 - (-2)^704 := by decide

theorem seven (action : t.d 7 ^ t.c 7 % 6561 = 1786)
    (torsion : t.k 7 = 704) (hr : 7 ≤ r) :
    2187 ≤ (successes t r).length := by
  apply lower (by decide) hr
  apply (t.exact_level (by decide : 1 ≤ 7)).mp
  rw [torsion]
  have h : (3:Int)^8 ∣ t.d 7 ^ t.c 7 - 1786 := by
    rw [Int.dvd_iff_emod_eq_zero, ← Int.emod_eq_emod_iff_emod_sub_eq_zero]
    exact action
  exact (Pole.replace h).mpr last_two.2

/-- Enough for an auxiliary polynomial of small degree. The root bound is
    supplied externally by the labels. Two residues in three are units. -/
theorem primitive_samples (h : ∀ C : Nat, ∃ r, 1 ≤ r ∧ ∃ s : Sample t r,
    2*3^(r-1) ≤ s.xs.length ∧ C*s.colors < 3^r) : t.exactScalar := by
  apply unbounded
  intro n hn
  obtain ⟨r,hr,s,hs,small⟩ := h (3^n)
  have hp : 0 < 2*3^(r-1) := Nat.mul_pos (by decide) (Nat.pow_pos (by decide))
  have hc : 1 ≤ s.colors := by
    have pos := Nat.lt_of_lt_of_le hp hs
    obtain ⟨x,hx⟩ := List.exists_mem_of_ne_nil _
      (show s.xs ≠ [] by intro he; rw [he] at pos; simp at pos)
    exact Nat.le_trans (Nat.succ_pos _) (s.bound x hx)
  have hnr : n ≤ r := by
    apply Classical.byContradiction
    intro hbad
    have h₁ := Nat.pow_le_pow_right (by decide : 0 < 3) (by omega : r ≤ n)
    have h₂ := Nat.mul_le_mul_left (3^n) hc
    rw [Nat.mul_one] at h₂
    omega
  refine ⟨r, hnr, s, ?_⟩
  rw [show 3^n = 3^(n-1)*3 by rw [← Nat.pow_succ, show (n-1).succ = n by omega],
      show 3^r = 3^(r-1)*3 by rw [← Nat.pow_succ, show (r-1).succ = r by omega],
      Nat.mul_comm _ s.colors, ← Nat.mul_assoc] at small
  have h₃ : s.colors * 3^(n-1) < 3^(r-1) := Nat.lt_of_mul_lt_mul_right small
  omega

set_option exponentiation.threshold 3800 in
theorem eighth_action : (19683:Int) ∣ 7270 - (-2)^3670 := by decide

theorem eight (action : t.d 8 ^ t.c 8 % 19683 = 7270)
    (torsion : t.k 8 = 3670) (hr : 8 ≤ r) :
    6561 ≤ (successes t r).length := by
  apply lower (by decide) hr
  apply (t.exact_level (by decide : 1 ≤ 8)).mp
  rw [torsion]
  have h : (3:Int)^9 ∣ t.d 8 ^ t.c 8 - 7270 := by
    rw [Int.dvd_iff_emod_eq_zero, ← Int.emod_eq_emod_iff_emod_sub_eq_zero]
    exact action
  exact (Pole.replace h).mpr eighth_action

set_option exponentiation.threshold 3100 in
theorem eighth_rational : (11779:Int)^256 % 19683 = 2482 ∧
    (2482:Int)^3040 % 19683 = 7270 := by decide

#print axioms eighth_rational
#print axioms eighth_action
#print axioms eight
#print axioms primitive_samples
#print axioms remove
#print axioms residual
#print axioms cross
#print axioms subset_size
#print axioms unique_codes
#print axioms packing
#print axioms separation
#print axioms cap
#print axioms force
#print axioms unbounded
#print axioms mem_success
#print axioms keep_all
#print axioms lower
#print axioms upper
#print axioms threshold
#print axioms sharp
#print axioms count_le
#print axioms zero_passes
#print axioms density
#print axioms cofinal
#print axioms last_two
#print axioms seven

end Density
