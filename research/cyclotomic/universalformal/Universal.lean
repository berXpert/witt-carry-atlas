import Mathlib.RingTheory.PowerSeries.Substitution
import Mathlib.RingTheory.PowerSeries.Inverse
import Mathlib.RingTheory.PowerSeries.Basic
import Mathlib.NumberTheory.Padics.PadicIntegers
import Mathlib.Tactic.Ring

/-! Exact division in the coefficient ring. Only a successful prefix is meaningful. -/

noncomputable section
open PowerSeries

namespace UniversalCarry

variable {A : Type*} [CommRing A]

def Below (r : ℕ) (F : PowerSeries A) : Prop := ∀ j < r, coeff j F = 0

variable {D R S F : PowerSeries A} {r : ℕ}

theorem at_boundary (D : PowerSeries A) (h : Below r F) :
    coeff r (D * F) = coeff 0 D * coeff r F := by
  rw [coeff_mul]
  refine Finset.sum_eq_single_of_mem (0,r) (by simp) ?_
  rintro ⟨i,j⟩ hij hne
  simp only [Finset.mem_antidiagonal] at hij
  have hj : j < r := by
    by_contra! hge
    exact hne (Prod.ext (by dsimp; omega) (by dsimp; omega))
  simp [h j hj]

theorem below_mul (D : PowerSeries A) (h : Below r F) : Below r (D * F) := by
  intro j hj
  rw [at_boundary D (show Below j F from fun i hi => h i (hi.trans hj)), h j hj, mul_zero]

theorem cancel [IsDomain A] (hd : coeff 0 D ≠ 0) (h : Below r (D * F)) : Below r F := by
  intro j hj
  induction j using Nat.strong_induction_on with
  | h j ih =>
    have low : Below j F := fun i hi => ih i hi (hi.trans hj)
    exact (mul_eq_zero.mp ((at_boundary D low).symm.trans (h j hj))).resolve_left hd

open scoped Classical in
def exactDiv (d x : A) : A := if h : d ∣ x then Classical.choose h else 0

theorem div_spec {d x : A} (h : d ∣ x) : d * exactDiv d x = x := by
  rw [exactDiv, dif_pos h]
  exact (Classical.choose_spec h).symm

/-- Quotient coefficients are appended in increasing order. -/
def prefixQ (D R : PowerSeries A) : ℕ → PowerSeries A
  | 0 => 0
  | n+1 => let q := prefixQ D R n
           q + monomial n (exactDiv (coeff 0 D) (coeff n (R - D * q)))

def rem (D R : PowerSeries A) (r : ℕ) := R - D * prefixQ D R r
def carry (D R : PowerSeries A) (r : ℕ) := coeff r (rem D R r)
def success (D R : PowerSeries A) (r : ℕ) : Prop :=
  ∀ j < r, coeff 0 D ∣ carry D R j

theorem prefix_bound (D R : PowerSeries A) {j : ℕ} (hj : r ≤ j) :
    coeff j (prefixQ D R r) = 0 := by
  induction r with
  | zero => simp [prefixQ]
  | succ r ih =>
    have hne : j ≠ r := by omega
    simp [prefixQ, ih (by omega), coeff_monomial, hne]

theorem prefix_ok (ok : success D R r) : Below r (rem D R r) := by
  induction r with
  | zero => intro j hj; omega
  | succ r ih =>
    have hr := ih (fun i hi => ok i (by omega))
    let c := exactDiv (coeff 0 D) (carry D R r)
    have step : rem D R (r+1) = rem D R r - D * monomial r c := by
      simp only [rem, prefixQ, c, carry, mul_add, sub_add_eq_sub_sub]
    have low : Below r (monomial r c) := by
      intro i hi
      simp [coeff_monomial, hi.ne]
    intro j hj
    rw [step, map_sub]
    rcases Nat.lt_succ_iff_lt_or_eq.mp hj with hl | rfl
    · rw [hr _ hl, below_mul D low _ hl, sub_zero]
    · rw [at_boundary D low, coeff_monomial, if_pos rfl, div_spec (ok _ hj), carry, sub_self]

variable [IsDomain A]

theorem necessary (hd : coeff 0 D ≠ 0) {U : PowerSeries A}
    (h : Below r (R + D * U)) : success D R r := by
  intro j hj
  induction j using Nat.strong_induction_on with
  | h j ih =>
    have low := prefix_ok (show success D R j from fun i hi => ih i hi (hi.trans hj))
    have eq : rem D R j = R + D * U - D * (U + prefixQ D R j) := by
      unfold rem
      ring
    have vanish : Below j (D * (U + prefixQ D R j)) := by
      intro i hi
      have hz := low i hi
      rw [eq, map_sub, h i (hi.trans hj), zero_sub, neg_eq_zero] at hz
      exact hz
    refine ⟨-coeff j (U + prefixQ D R j), ?_⟩
    rw [carry, eq, map_sub, h j hj, zero_sub, at_boundary D (cancel hd vanish), mul_neg]

theorem extract_iff (hd : coeff 0 D ≠ 0) :
    success D R r ↔ ∃ U, Below r (R + D * U) := by
  constructor
  · intro ok
    exact ⟨-prefixQ D R r, by rw [mul_neg, ← sub_eq_add_neg]; exact prefix_ok ok⟩
  · rintro ⟨U, h⟩
    exact necessary hd h

theorem compare_lifts (hd : coeff 0 D ≠ 0) (hF : Below r F) (hG : Below r (F + D * S)) :
    Below r S ∧ coeff r (F + D * S) = coeff r F + coeff 0 D * coeff r S := by
  have low : Below r S := by
    apply cancel hd
    intro j hj
    have h := hG j hj
    rwa [map_add, hF _ hj, zero_add] at h
  exact ⟨low, by rw [map_add, at_boundary D low]⟩

theorem lift_value (hd : coeff 0 D ≠ 0) {U : PowerSeries A}
    (h : Below r (R + D * U)) :
    Below r (U + prefixQ D R r) ∧
    coeff r (R + D * U) = carry D R r + coeff 0 D * coeff r U := by
  have eq : rem D R r + D * (U + prefixQ D R r) = R + D * U := by
    unfold rem
    ring
  have p := compare_lifts (S := U + prefixQ D R r) hd (prefix_ok (necessary hd h))
    (by rw [eq]; exact h)
  rw [eq, map_add (coeff r) U, prefix_bound D R le_rfl, add_zero] at p
  exact p

/-- The entire output coset is attainable. -/
theorem attainable (hd : coeff 0 D ≠ 0) (ok : success D R r) (x : A) :
    (∃ U, Below r (R + D * U) ∧ coeff r (R + D * U) = x) ↔
      coeff 0 D ∣ x - carry D R r := by
  constructor
  · rintro ⟨U,h,rfl⟩
    exact ⟨coeff r U, by rw [(lift_value hd h).2]; ring⟩
  · rintro ⟨c,hc⟩
    refine ⟨monomial r c - prefixQ D R r, ?_⟩
    rw [show R + D * (monomial r c - prefixQ D R r) = rem D R r + D * monomial r c by
      unfold rem; ring]
    have low : Below r (monomial r c) := fun j hj => by simp [coeff_monomial, hj.ne]
    constructor
    · intro j hj
      rw [map_add, prefix_ok ok _ hj, below_mul D low _ hj, add_zero]
    · rw [map_add, at_boundary D low, coeff_monomial_same, ← hc, carry]
      ring

theorem shift_iff (hd : coeff 0 D ≠ 0) (S : PowerSeries A) :
    success D (R + D * S) r ↔ success D R r := by
  rw [extract_iff hd, extract_iff hd]
  constructor
  · rintro ⟨U,h⟩
    exact ⟨S + U, by rwa [mul_add, ← add_assoc]⟩
  · rintro ⟨U,h⟩
    exact ⟨U - S, by rw [show R + D * S + D * (U - S) = R + D * U by ring]; exact h⟩

theorem shift (hd : coeff 0 D ≠ 0) (ok : success D R r) (S : PowerSeries A) :
    carry D (R + D * S) r = carry D R r + coeff 0 D * coeff r S := by
  have h := prefix_ok ((shift_iff hd S).mpr ok)
  have eq : rem D (R + D * S) r = R + D * (S - prefixQ D (R + D * S) r) := by
    unfold rem
    ring
  rw [eq] at h
  rw [carry, eq, (lift_value hd h).2, map_sub, prefix_bound _ _ le_rfl, sub_zero]

/-- Transport to a nested modulus, retaining the full new quotient prefix. -/
theorem refine_product (hd : coeff 0 D ≠ 0) {B : PowerSeries A}
    (ok : success (D * B) (R + D * S) r) :
    success D R r ∧ carry (D * B) (R + D * S) r =
      carry D R r + coeff 0 D * (coeff r S - coeff r (B * prefixQ (D * B) (R + D * S) r)) := by
  have h := prefix_ok ok
  have eq : rem (D * B) (R + D * S) r =
      R + D * (S - B * prefixQ (D * B) (R + D * S) r) := by
    unfold rem
    ring
  rw [eq] at h
  exact ⟨necessary hd h, by rw [carry, eq, (lift_value hd h).2, map_sub]⟩

section Cyclotomic

/-- Index k starts at zero, corresponding to conductor 3^(k+1). -/
def layer (k : ℕ) : PowerSeries A :=
  let Y := (1 + X : PowerSeries A) ^ (3^k)
  1 + Y + Y^2

omit [IsDomain A] in
theorem frobenius (k : ℕ) :
    ∃ P : PowerSeries A, (1 + X : PowerSeries A) ^ (3^k) = 1 + X^(3^k) + 3 * P := by
  induction k with
  | zero => exact ⟨0, by simp⟩
  | succ k ih =>
    obtain ⟨P,h⟩ := ih
    let U := (X : PowerSeries A) ^ (3^k)
    refine ⟨U + U^2 + 3 * (1+U)^2 * P + 9 * (1+U) * P^2 + 9 * P^3, ?_⟩
    rw [pow_succ, pow_mul, h, pow_mul]
    dsimp only [U]
    ring

omit [IsDomain A] in
theorem layer_shape (k : ℕ) :
    ∃ P : PowerSeries A, layer k = X^(2*3^k) + C (3 : A) * P := by
  obtain ⟨P,h⟩ := frobenius (A := A) k
  let U := (X : PowerSeries A) ^ (3^k)
  refine ⟨1 + U + 3 * P + 2 * U * P + 3 * P^2, ?_⟩
  simp only [layer, h, U, map_ofNat]
  rw [Nat.mul_comm 2, pow_mul]
  ring

omit [IsDomain A] in
theorem layer_constant (k : ℕ) : coeff 0 (layer k : PowerSeries A) = 3 := by
  rw [coeff_zero_eq_constantCoeff_apply]
  simp [layer]
  ring

/-- At equality r = 2*3^k the correction includes the constant term. -/
theorem next_trit (hd : coeff 0 D ≠ 0) (k : ℕ)
    (ok : success (D * layer k) (R + D * S) r) :
    let Q := prefixQ (D * layer k) (R + D * S) r
    let boundary := if 2*3^k ≤ r then coeff (r - 2*3^k) Q else 0
    success D R r ∧ coeff 0 D * 3 ∣
      carry (D * layer k) (R + D * S) r -
        (carry D R r + coeff 0 D * (coeff r S - boundary)) := by
  intro Q boundary
  obtain ⟨old,eq⟩ := refine_product hd ok
  refine ⟨old, ?_⟩
  obtain ⟨P,h⟩ := layer_shape (A := A) k
  have hb : coeff r (layer k * Q) = boundary + 3 * coeff r (P * Q) := by
    rw [h, add_mul, map_add, coeff_X_pow_mul', mul_assoc, coeff_C_mul]
  refine ⟨-coeff r (P * Q), ?_⟩
  rw [eq]
  change carry D R r + coeff 0 D * (coeff r S - coeff r (layer k * Q)) - _ = _
  rw [hb]
  ring

def modulus (levels : List ℕ) : PowerSeries A := (levels.map layer).prod

omit [IsDomain A] in
theorem constant_modulus (levels : List ℕ) :
    coeff 0 (modulus levels : PowerSeries A) = 3^levels.length := by
  induction levels with
  | nil => simp [modulus]
  | cons k ks ih =>
    change coeff 0 (layer k * modulus ks : PowerSeries A) = _
    rw [at_boundary _ (show Below 0 (modulus ks : PowerSeries A) from by intro j hj; omega),
      layer_constant, ih, List.length_cons, pow_succ']

theorem padic_extract (levels : List ℕ) (R : PowerSeries ℤ_[3]) (r : ℕ) :
    (∀ j < r, (3 : ℤ_[3])^levels.length ∣ carry (modulus levels) R j) ↔
      ∃ U, X^r ∣ R + modulus levels * U := by
  have hd : coeff 0 (modulus levels : PowerSeries ℤ_[3]) ≠ 0 := by
    rw [constant_modulus]
    exact pow_ne_zero _ (by norm_num)
  have e := extract_iff (R := R) (r := r) hd
  simp only [success, constant_modulus, Below] at e
  simp only [X_pow_dvd_iff]
  exact e

end Cyclotomic

section Coordinates

/-- Change of variable T ↦ T·V. -/
def changeVar (V F : PowerSeries A) : PowerSeries A := F.subst (X * V)

omit [IsDomain A] in
theorem constant_change (V F : PowerSeries A) :
    constantCoeff (changeVar V F) = constantCoeff F := by
  have hs : HasSubst (X * V) := HasSubst.of_constantCoeff_zero' (by simp)
  unfold changeVar
  conv_lhs => rw [eq_X_mul_shift_add_const F, subst_add hs, subst_mul hs, subst_X hs, subst_C]
  change constantCoeff (X * V * changeVar V _ + C (constantCoeff F)) = _
  simp

omit [IsDomain A] in
theorem leading (V : PowerSeries A) (h : Below r F) :
    Below r (changeVar V F) ∧
      coeff r (changeVar V F) = constantCoeff V ^ r * coeff r F := by
  have hs : HasSubst (X * V) := HasSubst.of_constantCoeff_zero' (by simp)
  obtain ⟨G,rfl⟩ := X_pow_dvd_iff.mpr h
  have eq : changeVar V (X ^ r * G) = X ^ r * (V ^ r * changeVar V G) := by
    unfold changeVar
    rw [subst_mul hs, subst_pow hs, subst_X hs, mul_pow, mul_assoc]
  rw [eq]
  constructor
  · exact X_pow_dvd_iff.mp (dvd_mul_right _ _)
  · rw [coeff_X_pow_mul', coeff_X_pow_mul', if_pos le_rfl, if_pos le_rfl, Nat.sub_self,
      coeff_zero_eq_constantCoeff_apply, coeff_zero_eq_constantCoeff_apply, map_mul,
      map_pow, constant_change]

/-- Substituting into both the representative and modulus transports
the successful prefix and its output class. -/
theorem coordinate_carry (V : PowerSeries A) (hd : coeff 0 D ≠ 0) (ok : success D R r) :
    success (changeVar V D) (changeVar V R) r ∧
    coeff 0 D ∣ carry (changeVar V D) (changeVar V R) r - constantCoeff V ^ r * carry D R r := by
  have hs : HasSubst (X * V) := HasSubst.of_constantCoeff_zero' (by simp)
  have hc : coeff 0 (changeVar V D) = coeff 0 D := by
    rw [coeff_zero_eq_constantCoeff_apply, constant_change, coeff_zero_eq_constantCoeff_apply]
  have hn : coeff 0 (changeVar V D) ≠ 0 := hc.trans_ne hd
  have eq : changeVar V (rem D R r) =
      changeVar V R + changeVar V D * (-changeVar V (prefixQ D R r)) := by
    unfold changeVar rem
    rw [subst_sub hs, subst_mul hs, mul_neg, sub_eq_add_neg]
  obtain ⟨low, val⟩ := leading V (prefix_ok ok)
  rw [eq] at low val
  rw [(lift_value hn low).2, hc] at val
  refine ⟨necessary hn low, -coeff r (-changeVar V (prefixQ D R r)), ?_⟩
  unfold carry
  rw [← val, carry]
  ring

def reverseUnit : PowerSeries A := -(1 + X : PowerSeries A).invOfUnit 1

omit [IsDomain A] in
theorem inverse_generator :
    (1 + X : PowerSeries A) * (1 + X * reverseUnit) = 1 := by
  have hi := mul_invOfUnit (1 + X : PowerSeries A) 1 (by simp)
  unfold reverseUnit
  calc
    _ = 1 + X - X * ((1 + X) * (1 + X : PowerSeries A).invOfUnit 1) := by ring
    _ = 1 := by rw [hi]; ring

theorem inverse_carry (hd : coeff 0 D ≠ 0) (ok : success D R r) :
    success (changeVar reverseUnit D) (changeVar reverseUnit R) r ∧
    coeff 0 D ∣ carry (changeVar reverseUnit D) (changeVar reverseUnit R) r -
      (-1)^r * carry D R r := by
  have h : constantCoeff (reverseUnit : PowerSeries A) = -1 := by
    simp [reverseUnit, constantCoeff_invOfUnit]
  simpa only [h] using coordinate_carry reverseUnit hd ok

omit [IsDomain A] in
theorem reverse_layer (k : ℕ) : (layer k : PowerSeries A) ∣ changeVar reverseUnit (layer k) := by
  let a := (1 + X : PowerSeries A)^(3^k)
  let b := (1 + X * reverseUnit : PowerSeries A)^(3^k)
  have h : a * b = 1 := by
    dsimp only [a,b]
    rw [← mul_pow, inverse_generator, one_pow]
  have hs : HasSubst (X * (reverseUnit : PowerSeries A)) :=
    HasSubst.of_constantCoeff_zero' (by simp)
  refine ⟨b^2, ?_⟩
  have one : subst (X * reverseUnit : PowerSeries A) (1 : PowerSeries A) = 1 := by
    rw [← coe_substAlgHom hs, map_one]
  simp only [changeVar, layer, subst_add hs, subst_pow hs, one, subst_X hs]
  change 1 + b + b^2 = (1 + a + a^2) * b^2
  calc
    _ = (a*b)^2 + (a*b)*b + b^2 := by rw [h]; ring
    _ = _ := by ring

omit [IsDomain A] in
theorem reverse_product (levels : List ℕ) :
    (modulus levels : PowerSeries A) ∣ changeVar reverseUnit (modulus levels) := by
  have hs : HasSubst (X * (reverseUnit : PowerSeries A)) :=
    HasSubst.of_constantCoeff_zero' (by simp)
  induction levels with
  | nil => simp [modulus]
  | cons k ks ih =>
    change (layer k * modulus ks : PowerSeries A) ∣ changeVar reverseUnit (layer k * modulus ks)
    rw [changeVar, subst_mul hs]
    exact mul_dvd_mul (reverse_layer k) ih

/-- With a cyclotomic product the original modulus may be kept. -/
theorem inverse_fixed (levels : List ℕ)
    (hd : coeff 0 (modulus levels : PowerSeries A) ≠ 0)
    (ok : success (modulus levels) R r) :
    success (modulus levels) (changeVar reverseUnit R) r ∧
    (3 : A)^levels.length ∣ carry (modulus levels) (changeVar reverseUnit R) r -
      (-1)^r * carry (modulus levels) R r := by
  obtain ⟨H, hH⟩ := reverse_product (A := A) levels
  have hs : HasSubst (X * (reverseUnit : PowerSeries A)) :=
    HasSubst.of_constantCoeff_zero' (by simp)
  have hv : constantCoeff (reverseUnit : PowerSeries A) = -1 := by
    simp [reverseUnit, constantCoeff_invOfUnit]
  let U := -(H * changeVar reverseUnit (prefixQ (modulus levels) R r))
  have eq : changeVar reverseUnit (rem (modulus levels) R r) =
      changeVar reverseUnit R + modulus levels * U := by
    unfold U changeVar rem
    rw [subst_sub hs, subst_mul hs, show subst (X * reverseUnit : PowerSeries A) (modulus levels) =
        modulus levels * H from hH, mul_neg, ← mul_assoc, sub_eq_add_neg]
  obtain ⟨low, val⟩ := leading reverseUnit (prefix_ok ok)
  rw [eq] at low val
  rw [(lift_value hd low).2, hv, constant_modulus] at val
  refine ⟨necessary hd low, -coeff r U, ?_⟩
  unfold carry
  rw [← val, carry]
  ring

end Coordinates

section Signed

/-- Pairs are ordered plus, minus. -/
def det (a x : A × A) := a.1 * x.2 - a.2 * x.1
def scale (d : A) (x : A × A) : A × A := (d*x.1, d*x.2)
def dot (u a : A × A) := u.1*a.1 + u.2*a.2
def changeBasis (u v a : A × A) := (dot u a, dot v a)
def scalarMatch (m s : A) (a x : A × A) :=
  m ∣ a.1 - s*x.1 ∧ m ∣ a.2 - s*x.2

variable {a x u v : A × A} {d m s : A}

omit [IsDomain A] in
theorem basis (a x u v : A × A) :
    det (changeBasis u v a) (changeBasis u v x) = det u v * det a x := by
  simp only [det, changeBasis, dot]
  ring

omit [IsDomain A] in
theorem basis_iff (h : IsUnit (det u v)) :
    m ∣ det (changeBasis u v a) (changeBasis u v x) ↔ m ∣ det a x := by
  rw [basis]
  constructor
  · intro he
    obtain ⟨w,hw⟩ := h
    rw [← hw] at he
    simpa only [← mul_assoc, Units.inv_mul, one_mul] using dvd_mul_of_dvd_right he (↑w⁻¹ : A)
  · exact fun he => dvd_mul_of_dvd_right he _

theorem common_power (hd : d ≠ 0) :
    d * m ∣ det a (scale d x) ↔ m ∣ det a x := by
  rw [show det a (scale d x) = d * det a x by simp only [scale, det]; ring,
      mul_dvd_mul_iff_left hd]

omit [IsDomain A] in
theorem primitive (hu : dot u x = 1) :
    scalarMatch m s a x ↔ m ∣ det a x ∧ m ∣ s - dot u a := by
  unfold dot at hu
  constructor
  · rintro ⟨ha,hb⟩
    constructor
    · have h := dvd_sub (dvd_mul_of_dvd_left ha x.2) (dvd_mul_of_dvd_left hb x.1)
      convert h using 1
      unfold det
      ring
    · have h := dvd_neg.mpr (dvd_add (dvd_mul_of_dvd_right ha u.1) (dvd_mul_of_dvd_right hb u.2))
      convert h using 1
      unfold dot
      calc
        _ = s*(u.1*x.1 + u.2*x.2) - (u.1*a.1 + u.2*a.2) := by rw [hu, mul_one]
        _ = _ := by ring
  · rintro ⟨hc,hs⟩
    constructor
    · have h := dvd_sub (dvd_mul_of_dvd_right hc u.2) (dvd_mul_of_dvd_left hs x.1)
      convert h using 1
      simp only [dot, det]
      calc
        _ = a.1*(u.1*x.1 + u.2*x.2) - s*x.1 := by rw [hu, mul_one]
        _ = _ := by ring
    · have h := dvd_sub (dvd_neg.mpr (dvd_mul_of_dvd_right hc u.1)) (dvd_mul_of_dvd_left hs x.2)
      convert h using 1
      simp only [dot, det]
      calc
        _ = a.2*(u.1*x.1 + u.2*x.2) - s*x.2 := by rw [hu, mul_one]
        _ = _ := by ring

/-- The carry c is supplied by exact division of the old determinant.
The test works with either sign, and without a unit pivot. -/
theorem determinant_step (hm : m ≠ 0) (hd : d ∣ m) {c : A} (hc : det a x = m*c)
    (i j : A × A) :
    m*d ∣ det (a + scale m i) (x + scale m j) ↔ d ∣ c + det i x + det a j := by
  have eq : det (a + scale m i) (x + scale m j) =
      det a x + m*(det i x + det a j + m*det i j) := by
    simp only [det, scale, Prod.fst_add, Prod.snd_add]
    ring
  rw [eq, hc, ← mul_add, mul_dvd_mul_iff_left hm, ← add_assoc, ← add_assoc]
  exact dvd_add_left (dvd_mul_of_dvd_left hd _)

/-- Two independently extracted signs suffice for any common precision.
No pivot, rank assumption, or arithmetic relation is used. -/
theorem signed_pair {D₁ D₂ R₁ R₂ U₁ U₂ : PowerSeries A}
    (h₁ : coeff 0 D₁ ≠ 0) (h₂ : coeff 0 D₂ ≠ 0)
    (l₁ : Below r (R₁ + D₁ * U₁)) (l₂ : Below r (R₂ + D₂ * U₂))
    (p₁ : m ∣ coeff 0 D₁) (p₂ : m ∣ coeff 0 D₂) (x : A × A) :
    m ∣ det (coeff r (R₁ + D₁ * U₁), coeff r (R₂ + D₂ * U₂)) x ↔
      m ∣ det (carry D₁ R₁ r, carry D₂ R₂ r) x := by
  rw [(lift_value h₁ l₁).2, (lift_value h₂ l₂).2]
  simp only [det]
  have h := dvd_sub (dvd_mul_of_dvd_left (dvd_mul_of_dvd_left p₁ (coeff r U₁)) x.2)
    (dvd_mul_of_dvd_left (dvd_mul_of_dvd_left p₂ (coeff r U₂)) x.1)
  conv_rhs => rw [← dvd_add_left h]
  ring_nf

end Signed

end UniversalCarry

#print axioms UniversalCarry.extract_iff
#print axioms UniversalCarry.lift_value
#print axioms UniversalCarry.attainable
#print axioms UniversalCarry.shift_iff
#print axioms UniversalCarry.shift
#print axioms UniversalCarry.refine_product
#print axioms UniversalCarry.next_trit
#print axioms UniversalCarry.padic_extract
#print axioms UniversalCarry.leading
#print axioms UniversalCarry.inverse_generator
#print axioms UniversalCarry.inverse_carry
#print axioms UniversalCarry.basis_iff
#print axioms UniversalCarry.common_power
#print axioms UniversalCarry.inverse_fixed
#print axioms UniversalCarry.primitive
#print axioms UniversalCarry.determinant_step
#print axioms UniversalCarry.signed_pair
