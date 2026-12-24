import Std

/-! Integral convolution, extraction and weighted three-adic precision. -/
namespace Transport

abbrev Seq := Nat → Int

def total (f : Seq) : Nat → Int
  | 0 => 0
  | n+1 => total f n + f n

theorem total_eq {f g : Seq} {n : Nat} (h : ∀ k < n, f k = g k) :
    total f n = total g n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [total, total, ih (by intros; apply h; omega), h n (by omega)]

theorem total_dvd {f g : Seq} {n : Nat} {d : Int} (h : ∀ k < n, d ∣ f k - g k) :
    d ∣ total f n - total g n := by
  induction n with
  | zero => simp [total]
  | succ n ih =>
    rw [total, total, show total f n + f n - (total g n + g n) =
      total f n - total g n + (f n - g n) by omega]
    exact Int.dvd_add (ih (by intros; apply h; omega)) (h n (by omega))

def tail (D q : Seq) (n : Nat) : Int :=
  total (fun k => D (k+1) * q (n-(k+1))) n

def conv (D q : Seq) (n : Nat) := D 0 * q n + tail D q n

/-- Totalized recurrence. Use the first failure as a stop signal. -/
def carry (D R : Seq) (n : Nat) : Int :=
  R n - total (fun k => if _h : k < n then
    D (k+1) * (carry D R (n-(k+1)) / D 0) else 0) n
termination_by n
decreasing_by omega

def quotient (D R : Seq) (n : Nat) : Int := carry D R n / D 0

def success (D R : Seq) (r : Nat) := ∀ j < r, D 0 ∣ carry D R j

theorem step (D R : Seq) (j : Nat) :
    carry D R j = R j - tail D (quotient D R) j := by
  rw [carry]
  unfold tail
  congr 1
  apply total_eq
  intro k hk
  simp [hk, quotient]

variable {D R S q : Seq} {r : Nat}

theorem unique (hd : D 0 ≠ 0) (sol : ∀ j < r, conv D q j = R j) :
    ∀ j < r, q j = quotient D R j := by
  intro j hj
  induction j using Nat.strongRecOn with
  | ind j ih =>
    have h : tail D (quotient D R) j = tail D q j := by
      apply total_eq
      intro k hk
      rw [ih (j-(k+1)) (by omega) (by omega)]
    rw [quotient, step, h, ← sol j hj, conv, Int.add_sub_cancel, Int.mul_ediv_cancel_left _ hd]

theorem value (hd : D 0 ≠ 0) (sol : ∀ j < r, conv D q j = R j) :
    R r - conv D q r = carry D R r - D 0 * q r := by
  have h : tail D q r = tail D (quotient D R) r := by
    apply total_eq
    intro k hk
    rw [unique hd sol (r-(k+1)) (by omega)]
  rw [step, conv, h]
  omega

theorem extract_iff (hd : D 0 ≠ 0) :
    success D R r ↔ ∃ p, ∀ j < r, conv D p j = R j := by
  constructor
  · intro h
    refine ⟨quotient D R, fun j hj => ?_⟩
    rw [conv, quotient, Int.mul_ediv_cancel' (h j hj), step]
    omega
  · rintro ⟨p,h⟩ j hj
    have hv := value (r := j) hd (q := p) (R := R) (by intros; apply h; omega)
    rw [h j hj] at hv
    exact ⟨p j, by omega⟩

/-- Every integer in the output class is attained by a lift. -/
theorem attain (hd : D 0 ≠ 0) (ok : success D R r) (z : Int) :
    ∃ p, (∀ j < r, conv D p j = R j) ∧
      R r - conv D p r = carry D R r + D 0 * z := by
  obtain ⟨q,hq⟩ := (extract_iff hd).mp ok
  let p := fun i => if i = r then -z else q i
  have sol (j : Nat) (hj : j < r) : conv D p j = R j := by
    have ht : tail D p j = tail D q j := by
      apply total_eq
      intro k hk
      simp [p, show j-(k+1) ≠ r by omega]
    rw [← hq j hj, conv, conv, ht]
    simp [p, Nat.ne_of_lt hj]
  refine ⟨p, sol, ?_⟩
  rw [value hd sol]
  simp [p, Int.mul_neg]

theorem division {x y d w : Int} (hd : d ≠ 0) (h : d*w ∣ x-y) :
    w ∣ x/d - y/d := by
  obtain ⟨k,hk⟩ := h
  rw [Int.mul_assoc] at hk
  rw [show x = y + d * (w*k) by omega, Int.add_mul_ediv_left _ _ hd]
  exact ⟨k, by omega⟩

/-- Input precisions d * w j propagate unchanged to the carries. -/
theorem weighted (hd : D 0 ≠ 0) (w : Seq)
    (cost : ∀ j ≤ r, ∀ i, 0 < i → i ≤ j → D 0 * w j ∣ D i * w (j-i))
    (close : ∀ j ≤ r, D 0 * w j ∣ R j - S j) :
    ∀ j ≤ r, D 0 * w j ∣ carry D R j - carry D S j := by
  intro j hj
  induction j using Nat.strongRecOn with
  | ind j ih =>
    have ht : D 0 * w j ∣ tail D (quotient D R) j - tail D (quotient D S) j := by
      apply total_dvd
      intro k hk
      rw [← Int.mul_sub]
      apply Int.dvd_trans (cost j hj (k+1) (by omega) (by omega))
      exact Int.mul_dvd_mul (Int.dvd_refl _) (division hd (ih (j-(k+1)) (by omega) (by omega)))
    rw [step, step, show R j - tail D (quotient D R) j - (S j - tail D (quotient D S) j) =
      R j - S j - (tail D (quotient D R) j - tail D (quotient D S) j) by omega]
    exact Int.dvd_sub (close j hj) ht

def W (e k : Nat) : Int := 3 ^ (k / e)

def Bound (D : Seq) (e : Nat) := ∀ k, D 0 ∣ D k * W e k

variable {e : Nat}

theorem factor_bound (he : 0 < e) (hc : D 0 = 3) (low : ∀ k < e, 3 ∣ D k) :
    Bound D e := by
  intro k
  rw [hc]
  by_cases hk : k < e
  · exact Int.dvd_mul_of_dvd_left (low k hk)
  · have hx : 1 ≤ k/e := (Nat.le_div_iff_mul_le he).mpr (by simp; omega)
    apply Int.dvd_mul_of_dvd_right
    unfold W
    rw [show k/e = 1 + (k/e - 1) by omega, Int.pow_add, Int.pow_one]
    apply Int.dvd_mul_right

theorem combine (he : 0 < e) (x y : Nat) : W e x * W e y ∣ W e (x+y) := by
  have h : x/e + y/e ≤ (x+y)/e := by
    apply (Nat.le_div_iff_mul_le he).mpr
    rw [Nat.add_mul]
    exact Nat.add_le_add (Nat.div_mul_le_self x e) (Nat.div_mul_le_self y e)
  unfold W
  rw [← Int.pow_add]
  exact ⟨3 ^ ((x+y)/e - (x/e+y/e)), by rw [← Int.pow_add, Nat.add_sub_of_le h]⟩

theorem total_mul {n : Nat} {f : Seq} {d w : Int} (h : ∀ k < n, d ∣ f k * w) :
    d ∣ total f n * w := by
  induction n with
  | zero => simp [total]
  | succ n ih =>
    rw [total, Int.add_mul]
    exact Int.dvd_add (ih (by intros; apply h; omega)) (h n (by omega))

theorem product_bound (he : 0 < e) (hD : Bound D e) (hS : Bound S e) :
    Bound (conv D S) e := by
  intro n
  have term (i : Nat) (hi : i ≤ n) : D 0 * S 0 ∣ D i * S (n-i) * W e n := by
    have cm := combine he i (n-i)
    rw [Nat.add_sub_of_le hi] at cm
    apply Int.dvd_trans _ (Int.mul_dvd_mul_left _ cm)
    have eq : D i * S (n-i) * (W e i * W e (n-i)) = D i * W e i * (S (n-i) * W e (n-i)) := by
      ac_rfl
    rw [eq]
    exact Int.mul_dvd_mul (hD i) (hS (n-i))
  have unit : conv D S 0 = D 0 * S 0 := by simp [conv, tail, total]
  rw [unit, conv, Int.add_mul]
  exact Int.dvd_add (term 0 (Nat.zero_le _)) (total_mul (fun k hk => term (k+1) hk))

/-- The input trits are m + floor((r-j)/e) when D 0 = 3^m.
Compatibility and the output residue are both stable. -/
theorem precision (he : 0 < e) (hd : D 0 ≠ 0) (b : Bound D e)
    (close : ∀ j ≤ r, D 0 * W e (r-j) ∣ R j - S j) :
    (success D R r ↔ success D S r) ∧ carry D R r % D 0 = carry D S r % D 0 := by
  have cost (j : Nat) (hj : j ≤ r) (i : Nat) (_hi : 0 < i) (hij : i ≤ j) :
      D 0 * W e (r-j) ∣ D i * W e (r-(j-i)) := by
    have cm := combine he i (r-j)
    rw [show i + (r-j) = r-(j-i) by omega] at cm
    apply Int.dvd_trans _ (Int.mul_dvd_mul_left _ cm)
    rw [← Int.mul_assoc]
    exact Int.mul_dvd_mul_right _ (b i)
  have congruence (j : Nat) (hj : j ≤ r) : D 0 ∣ carry D R j - carry D S j :=
    Int.dvd_trans (Int.dvd_mul_right _ _)
      (weighted hd (fun i => W e (r-i)) cost close j hj)
  have eq (j : Nat) (hj : j ≤ r) : carry D R j % D 0 = carry D S j % D 0 :=
    Int.emod_eq_emod_iff_emod_sub_eq_zero.mpr
      (Int.dvd_iff_emod_eq_zero.mp (congruence j hj))
  refine ⟨?_, eq r (Nat.le_refl _)⟩
  unfold success
  apply forall_congr'
  intro j
  apply forall_congr'
  intro hj
  rw [Int.dvd_iff_emod_eq_zero, Int.dvd_iff_emod_eq_zero, eq j (by omega)]

/-- Low coefficients of the level 1 and 3 product. -/
def odd : Seq
  | 0 => 9
  | 1 => 90
  | 2 => 651
  | _ => 0

def sample (s : Int) : Seq
  | 0 => 9
  | 1 => s
  | _ => 0

example : success odd (sample 0) 2 := by
  intro j hj
  have : j = 0 ∨ j = 1 := by omega
  rcases this with rfl|rfl <;> simp [carry, odd, sample, total]

example : carry odd (sample 0) 2 = 249 := by
  simp [carry, odd, sample, total]

example : ¬ success odd (sample 3) 2 := by
  intro h
  have hv := h 1 (by decide)
  simp [carry, odd, sample, total] at hv

end Transport
