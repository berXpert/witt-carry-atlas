import Universal

/-! Weighted extraction and matching uniform lower bounds for ternary factors. -/

noncomputable section
open PowerSeries UniversalCarry

namespace SharpCarry

abbrev Series := PowerSeries ℤ_[3]
variable {D F G R S : Series} {e m n r : ℕ}

theorem p_ne : (3 : ℤ_[3]) ≠ 0 := by norm_num

theorem p_nonunit : ¬ IsUnit (3 : ℤ_[3]) := by
  simpa using (PadicInt.prime_p (p := 3)).not_unit

/-- Coefficient bound for a modulus or partial product. -/
def Cost (e m : ℕ) (F : Series) : Prop :=
  ∀ i, (3 : ℤ_[3])^m ∣ coeff i F * 3^(i/e)

/-- Required coefficientwise precision of an input difference. -/
def Budget (e m r : ℕ) (F : Series) : Prop :=
  ∀ i ≤ r, (3 : ℤ_[3])^(m + (r-i)/e) ∣ coeff i F

theorem floors (he : 0 < e) (a b : ℕ) : a/e + b/e ≤ (a+b)/e := by
  apply (Nat.le_div_iff_mul_le he).mpr
  rw [Nat.add_mul]
  exact Nat.add_le_add (Nat.div_mul_le_self a e) (Nat.div_mul_le_self b e)

theorem cost_product (he : 0 < e) (f : Cost e m F) (g : Cost e n G) :
    Cost e (m+n) (F*G) := by
  intro k
  rw [coeff_mul, Finset.sum_mul, pow_add]
  apply Finset.dvd_sum
  rintro ⟨i,j⟩ hij
  simp only [Finset.mem_antidiagonal] at hij
  subst k
  have hp := pow_dvd_pow (3 : ℤ_[3]) (floors he i j)
  rw [pow_add] at hp
  apply dvd_trans _ (mul_dvd_mul_left _ hp)
  convert mul_dvd_mul (f i) (g j) using 1
  ring

theorem cost_layer (k : ℕ) (he : 0 < e) (hle : e ≤ 2*3^k) :
    Cost e 1 (layer k) := by
  intro i
  rw [pow_one]
  by_cases h : i < e
  · obtain ⟨P,hP⟩ := layer_shape (A := ℤ_[3]) k
    have hz : coeff i (X^(2*3^k) : Series) = 0 :=
      X_pow_dvd_iff.mp (dvd_refl _) i (h.trans_le hle)
    rw [hP, map_add, hz, zero_add, coeff_C_mul]
    exact dvd_mul_of_dvd_left (dvd_mul_right _ _) _
  · have hp : 1 ≤ i/e := (Nat.le_div_iff_mul_le he).mpr (by omega)
    exact dvd_mul_of_dvd_right (by simpa using pow_dvd_pow (3 : ℤ_[3]) hp) _

theorem cost_modulus (levels : List ℕ) (he : 0 < e)
    (hl : ∀ k ∈ levels, e ≤ 2*3^k) : Cost e levels.length (modulus levels) := by
  induction levels with
  | nil => intro i; simp
  | cons k l ih =>
    rw [List.length_cons, Nat.add_comm]
    exact cost_product he (cost_layer k he (hl k (by simp))) (ih (by
      intro a ha
      exact hl a (by simp [ha])))

theorem cost_zero (F : Series) (e : ℕ) : Cost e 0 F := by
  intro i
  simp

theorem budget_mul (he : 0 < e) (f : Cost e m F) (g : Budget e 0 r G) :
    Budget e m r (F*G) := by
  intro k hk
  rw [coeff_mul, pow_add]
  apply Finset.dvd_sum
  rintro ⟨i,j⟩ hij
  simp only [Finset.mem_antidiagonal] at hij
  have hp := floors he i (r-k)
  rw [show i+(r-k) = r-j by omega] at hp
  have hg := g j (by omega)
  rw [zero_add] at hg
  have hg' := dvd_trans (pow_dvd_pow (3 : ℤ_[3]) hp) hg
  rw [pow_add] at hg'
  apply dvd_trans _ (mul_dvd_mul_left _ hg')
  rw [← mul_assoc]
  exact mul_dvd_mul_right (f i) _

/-- Every input error within budget can be absorbed through degree r. -/
theorem prefix_budget (he : 0 < e) (hc : coeff 0 D = 3^m)
    (cost : Cost e m D) (close : Budget e m r R) (k : ℕ) (hk : k ≤ r+1) :
    success D R k ∧ Budget e 0 r (prefixQ D R k) := by
  induction k with
  | zero =>
    refine ⟨by intro j hj; omega, ?_⟩
    intro i hi
    simp [prefixQ]
  | succ k ih =>
    obtain ⟨ok, bud⟩ := ih (by omega)
    have step : coeff 0 D * (3 : ℤ_[3])^((r-k)/e) ∣ carry D R k := by
      rw [hc, ← pow_add, carry, rem, map_sub]
      exact dvd_sub (close k (by omega)) (budget_mul he cost bud k (by omega))
    have dv := dvd_trans (dvd_mul_right _ _) step
    constructor
    · intro j hj
      rcases Nat.lt_succ_iff_lt_or_eq.mp hj with hj|rfl
      · exact ok j hj
      · exact dv
    · intro j hj
      rw [prefixQ, map_add]
      apply dvd_add (bud j hj)
      rw [coeff_monomial, zero_add]
      split
      next eq =>
        subst j
        have nd : coeff 0 D ≠ 0 := hc.trans_ne (pow_ne_zero _ p_ne)
        rw [← div_spec dv, mul_dvd_mul_iff_left nd] at step
        exact step
      next => exact dvd_zero _

theorem weighted_lift (he : 0 < e) (hc : coeff 0 D = 3^m)
    (cost : Cost e m D) (close : Budget e m r R) :
    ∃ U, Below (r+1) (R + D*U) := by
  have nd : coeff 0 D ≠ 0 := hc.trans_ne (pow_ne_zero _ p_ne)
  exact (extract_iff nd).mp (prefix_budget he hc cost close (r+1) le_rfl).1

theorem compare (nd : coeff 0 D ≠ 0) {U : Series}
    (h : Below (r+1) (R-S+D*U)) :
    (success D R r ↔ success D S r) ∧
      (success D S r → coeff 0 D ∣ carry D R r - carry D S r) := by
  have eq (V : Series) : R + D*(V+U) = (S+D*V) + (R-S+D*U) := by ring
  constructor
  · rw [extract_iff nd, extract_iff nd]
    constructor
    · rintro ⟨V, hv⟩
      refine ⟨V-U, fun j hj => ?_⟩
      have a := hv j hj
      rw [← sub_add_cancel V U, eq, map_add, h _ (by omega), add_zero] at a
      exact a
    · rintro ⟨V, hv⟩
      refine ⟨V+U, fun j hj => ?_⟩
      rw [eq, map_add, hv _ hj, h _ (by omega), zero_add]
  · intro ok
    obtain ⟨V, hv⟩ := (extract_iff nd).mp ok
    have hv' : Below r (R + D*(V+U)) := by
      intro j hj
      rw [eq, map_add, hv _ hj, h _ (by omega), zero_add]
    have z := (lift_value nd hv').2
    rw [eq, map_add, h r (by omega), add_zero, (lift_value nd hv).2, map_add] at z
    refine ⟨-coeff r U, ?_⟩
    linear_combination -z

/-- Precision per coefficient, allowing every degree including zero. -/
theorem weighted (levels : List ℕ) (he : 0 < e)
    (hl : ∀ k ∈ levels, e ≤ 2*3^k)
    (close : ∀ i ≤ r, (3 : ℤ_[3])^(levels.length + (r-i)/e) ∣ coeff i R - coeff i S) :
    (success (modulus levels) R r ↔ success (modulus levels) S r) ∧
      (success (modulus levels) S r →
        (3 : ℤ_[3])^levels.length ∣ carry (modulus levels) R r - carry (modulus levels) S r) := by
  have hc := constant_modulus (A := ℤ_[3]) levels
  have nd := hc.trans_ne (pow_ne_zero _ p_ne)
  have b : Budget e levels.length r (R-S) := by
    intro j hj
    rw [map_sub]
    exact close j hj
  obtain ⟨U,h⟩ := weighted_lift he hc (cost_modulus levels he hl) b
  rw [← hc]
  exact compare nd h

theorem uniform (levels : List ℕ) (he : 0 < e)
    (hl : ∀ k ∈ levels, e ≤ 2*3^k)
    (close : ∀ i ≤ r, (3 : ℤ_[3])^(levels.length + r/e) ∣ coeff i R - coeff i S) :
    (success (modulus levels) R r ↔ success (modulus levels) S r) ∧
      (success (modulus levels) S r →
        (3 : ℤ_[3])^levels.length ∣ carry (modulus levels) R r - carry (modulus levels) S r) := by
  apply weighted levels he hl
  intro i hi
  exact dvd_trans (pow_dvd_pow _ (Nat.add_le_add_left
    (Nat.div_le_div_right (Nat.sub_le r i)) _)) (close i hi)

/-- For a positive displacement the strict gap to the next degree saves a trit. -/
theorem gap {i h : ℕ} (hi : 0 < i) (hb : i ≤ h*e) :
    i/(e+1) + 1 + (h*e-i)/e ≤ h := by
  have a : i/(e+1)*e < i := by
    have b := Nat.div_mul_le_self i (e+1)
    rw [Nat.mul_add, mul_one] at b
    generalize i/(e+1) = q at *
    by_cases hz : q = 0
    · rw [hz, zero_mul]
      exact hi
    omega
  have c : i/(e+1) + (h*e-i)/e < h := by
    apply Nat.lt_of_mul_lt_mul_right _ (a := e)
    rw [Nat.add_mul]
    have b := Nat.div_mul_le_self (h*e-i) e
    omega
  omega

/-- The leading monomial suffices. All later coefficients fit the sufficient budget. -/
theorem discard_tail {h j : ℕ}
    (gc : coeff 0 G = 3^m) (cg : Cost (e+1) m G) :
    Budget e (m+1) (j+h*e)
      (monomial j (3^(m+h)) - X^j * (C (3^h) * G)) := by
  intro i hi
  rw [map_sub, coeff_monomial, coeff_X_pow_mul']
  rcases lt_trichotomy i j with hlt|rfl|hgt
  · simp [hlt.ne, Nat.not_le.mpr hlt]
  · rw [if_pos rfl, if_pos le_rfl, Nat.sub_self, coeff_C_mul, gc, pow_add _ m h, mul_comm (3^m : ℤ_[3]), sub_self]
    exact dvd_zero _
  · rw [if_neg hgt.ne', if_pos hgt.le, coeff_C_mul, zero_sub, dvd_neg]
    have bound := gap (e := e) (h := h) (i := i-j) (by omega) (by omega)
    rw [show j+h*e-i = h*e-(i-j) by omega]
    let q := (i-j)/(e+1)
    have hq : q + 1 + (h*e-(i-j))/e ≤ h := bound
    have hp := mul_dvd_mul_right (cg (i-j)) ((3 : ℤ_[3])^(h-q))
    rw [← pow_add, mul_assoc, ← pow_add, show (i-j)/(e+1)+(h-q) = h by
      change q + (h-q) = h
      exact Nat.add_sub_of_le ((Nat.le_add_right q 1).trans ((Nat.le_add_right _ _).trans hq)), mul_comm (coeff _ _)] at hp
    generalize (h*e-(i-j))/e = w at *
    exact dvd_trans (pow_dvd_pow _ (by omega)) hp

theorem decomposition (k : ℕ) : ∃ P : Series,
    layer k = C 3 * P + X^(2*3^k) ∧ coeff 0 P = 1 := by
  obtain ⟨P, hp⟩ := layer_shape (A := ℤ_[3]) k
  refine ⟨P, hp.trans (add_comm _ _), ?_⟩
  have h := layer_constant (A := ℤ_[3]) k
  have hz : coeff 0 (X^(2*3^k) : Series) = 0 :=
    X_pow_dvd_iff.mp (dvd_refl _) 0 (by positivity)
  rw [hp, map_add, hz, zero_add, coeff_C_mul] at h
  exact mul_left_cancel₀ p_ne (h.trans (mul_one _).symm)

/-- Eliminate the smallest factor by a difference of powers. -/
theorem leading_witness (h j : ℕ) {P : Series} (hs : D = (C 3 * P + X^e)*F) :
    ∃ U, X^j * (C (3^h) * (P^h*F)) + D*U =
      X^(j+h*e) * (C ((-1 : ℤ_[3])^h)*F) := by
  obtain ⟨V,hv⟩ := sub_dvd_pow_sub_pow (C 3 * P) (-(X^e)) h
  rw [sub_neg_eq_add, mul_pow, ← neg_one_mul (X^e : Series), mul_pow] at hv
  refine ⟨-(X^j * V), ?_⟩
  rw [hs, map_pow, map_pow, map_neg, map_one, pow_add, Nat.mul_comm h e, pow_mul]
  have hmul := congrArg (fun a : Series => X^j * F * a) hv
  dsimp only at hmul
  linear_combination hmul

theorem power_nondiv (h m : ℕ) :
    ¬ (3 : ℤ_[3])^(m+1) ∣ (-1 : ℤ_[3])^h * 3^m := by
  rw [pow_succ, mul_comm ((-1 : ℤ_[3])^h), mul_dvd_mul_iff_left (pow_ne_zero _ p_ne)]
  intro dv
  have u : IsUnit ((-1 : ℤ_[3])^h) := (isUnit_one.neg).pow h
  exact p_nonunit (isUnit_iff_dvd_one.mpr (dv.trans (isUnit_iff_dvd_one.mp u)))

/-- A uniquely smallest factor and the stronger cost bound on the rest suffice. -/
theorem sharp_core {P : Series} (h j : ℕ) (he : 0 < e)
    (hs : D = (C 3 * P + X^e)*F) (pc : coeff 0 P = 1)
    (fc : coeff 0 F = 3^m) (cf : Cost (e+1) m F)
    (dc : coeff 0 D = 3^(m+1)) (cd : Cost e (m+1) D) :
    let W : Series := monomial j (3^(m+h))
    success D W (j+h*e) ∧
      (3 : ℤ_[3])^(m+1) ∣ carry D W (j+h*e) - (-1)^h * 3^m ∧
      ¬ (3 : ℤ_[3])^(m+1) ∣ carry D W (j+h*e) := by
  intro W
  have gc : coeff 0 (P^h * F) = 3^m := by
    rw [coeff_zero_eq_constantCoeff_apply] at pc fc ⊢
    rw [map_mul, map_pow, pc, one_pow, one_mul, fc]
  have cg : Cost (e+1) m (P^h * F) := by
    simpa only [zero_add] using cost_product (Nat.succ_pos _) (cost_zero (P^h) (e+1)) cf
  obtain ⟨V,hv⟩ := weighted_lift he dc cd (discard_tail (j := j) (h := h) gc cg)
  obtain ⟨U,hu⟩ := leading_witness h j hs
  let A := C ((-1 : ℤ_[3])^h) * F
  have eq : W + D*(V+U) = W - X^j * (C (3^h) * (P^h*F)) + D*V + X^(j+h*e)*A := by
    unfold A
    rw [← hu]
    ring
  have low : Below (j+h*e) (W + D*(V+U)) := by
    intro i hi
    rw [eq, map_add, hv i (by omega), coeff_X_pow_mul', if_neg (Nat.not_le.mpr hi), zero_add]
  have top : coeff (j+h*e) (W + D*(V+U)) = (-1)^h * 3^m := by
    rw [eq, map_add, hv _ (by omega), zero_add, coeff_X_pow_mul', if_pos le_rfl,
      Nat.sub_self]
    unfold A
    rw [coeff_C_mul, fc]
  have nd : coeff 0 D ≠ 0 := dc.trans_ne (pow_ne_zero _ p_ne)
  rw [(lift_value nd low).2, dc] at top
  have val : (3 : ℤ_[3])^(m+1) ∣ carry D W (j+h*e) - (-1)^h * 3^m := by
    refine ⟨-coeff (j+h*e) (V+U), ?_⟩
    rw [← top]
    ring
  exact ⟨necessary nd low, val, fun hd => power_nondiv h m ((dvd_sub_right hd).mp val)⟩

/-- The one short input perturbation has degree r % e and survives exactly at the last trit. -/
theorem sharp (levels : List ℕ) (nd : levels.Nodup) (k : ℕ)
    (hk : k ∈ levels) (hmin : ∀ i ∈ levels, k ≤ i) (r : ℕ) :
    let e := 2 * 3^k
    let W : Series := monomial (r%e) (3^(levels.length + r/e - 1))
    (∀ i, (3 : ℤ_[3])^(levels.length + r/e - 1) ∣ coeff i W) ∧
      (∀ i ≥ e, coeff i W = 0) ∧ success (modulus levels) W r ∧
      (3 : ℤ_[3])^levels.length ∣
        carry (modulus levels) W r - (-1)^(r/e) * 3^(levels.length-1) ∧
      ¬ (3 : ℤ_[3])^levels.length ∣ carry (modulus levels) W r := by
  intro e W
  have he : 0 < e := by unfold e; positivity
  refine ⟨?_, ?_, ?_⟩
  · intro i
    unfold W
    rw [coeff_monomial]
    split <;> simp
  · intro i hi
    have hl := Nat.mod_lt r he
    unfold W
    rw [coeff_monomial, if_neg (by omega)]
  let l := levels.erase k
  have perm : levels.Perm (k :: l) := List.perm_cons_erase hk
  have len : levels.length = l.length + 1 := perm.length_eq
  have nk : k ∉ l := (List.nodup_cons.mp (perm.nodup_iff.mp nd)).1
  have big (i : ℕ) (hi : i ∈ l) : e+1 ≤ 2*3^i := by
    have le := hmin i (List.mem_of_mem_erase hi)
    have lt : k < i := lt_of_le_of_ne le (by rintro rfl; contradiction)
    have v : (3 : ℕ)^k < 3^i := Nat.pow_lt_pow_right (by decide) lt
    unfold e
    omega
  have all (i : ℕ) (hi : i ∈ levels) : e ≤ 2*3^i := by
    have v := Nat.pow_le_pow_right (by decide : 0 < (3 : ℕ)) (hmin i hi)
    unfold e
    omega
  obtain ⟨P,hp,pc⟩ := decomposition k
  have hs : (modulus levels : Series) = (C 3 * P + X^e) * modulus l := by
    rw [← hp]
    exact (perm.map layer).prod_eq
  have dc := constant_modulus (A := ℤ_[3]) levels
  have cd := cost_modulus levels he all
  rw [len] at dc cd
  have b := sharp_core (r/e) (r%e) he hs pc (constant_modulus l)
    (cost_modulus l (Nat.succ_pos e) big) dc cd
  have eq : r%e + r/e*e = r := by
    rw [Nat.add_comm, Nat.mul_comm, Nat.div_add_mod]
  dsimp only at b
  rw [eq] at b
  unfold W
  rw [len, Nat.add_sub_cancel, Nat.add_right_comm l.length 1 (r/e), Nat.add_sub_cancel]
  exact b

/-- Even if both inputs are known in advance to be compatible, this many trits
are necessary and sufficient to determine the output modulo the constant term. -/
def Determines (levels : List ℕ) (r n : ℕ) : Prop :=
  ∀ R S : Series, success (modulus levels) R r → success (modulus levels) S r →
    (∀ i ≤ r, (3 : ℤ_[3])^n ∣ coeff i R - coeff i S) →
    (3 : ℤ_[3])^levels.length ∣ carry (modulus levels) R r - carry (modulus levels) S r

theorem sharp_iff (levels : List ℕ) (nd : levels.Nodup) (k : ℕ)
    (hk : k ∈ levels) (hmin : ∀ i ∈ levels, k ≤ i) (r n : ℕ) :
    Determines levels r n ↔ levels.length + r/(2*3^k) ≤ n := by
  let e := 2*3^k
  have he : 0 < e := by unfold e; positivity
  have hc := constant_modulus (A := ℤ_[3]) levels
  have hn := hc.trans_ne (pow_ne_zero _ p_ne)
  constructor
  · intro det
    by_contra h
    have small : n ≤ levels.length + r/e - 1 :=
      Nat.le_sub_one_of_lt (Nat.lt_of_not_ge h)
    let W : Series := monomial (r%e) (3^(levels.length + r/e - 1))
    obtain ⟨hw,_,ok,_,bad⟩ := sharp levels nd k hk hmin r
    have z : Below r (0 + (modulus levels : Series)*0) := by intro i _; simp
    have dz := det W 0 ok (necessary hn z) (by
      intro i hi
      rw [map_zero, sub_zero]
      exact dvd_trans (pow_dvd_pow _ small) (hw i))
    have hz := (lift_value hn z).2
    simp only [mul_zero, add_zero, map_zero] at hz
    rw [← hz, sub_zero] at dz
    exact bad dz
  · intro suff R S _ ok h
    have all (i : ℕ) (hi : i ∈ levels) : e ≤ 2*3^i :=
      Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (by decide) (hmin i hi))
    exact (uniform (R := R) (r := r) levels he all (fun i hi =>
      dvd_trans (pow_dvd_pow _ suff) (h i hi))).2 ok

/-- Detecting compatibility alone stops one coefficient earlier. -/
def DecidesPrefix (levels : List ℕ) (r n : ℕ) : Prop :=
  ∀ R S : Series, (∀ i < r, (3 : ℤ_[3])^n ∣ coeff i R - coeff i S) →
    (success (modulus levels) R r ↔ success (modulus levels) S r)

theorem empty_prefix (levels : List ℕ) (n : ℕ) : DecidesPrefix levels 0 n := by
  intro R S _
  constructor <;> intro _ i hi <;> omega

theorem prefix_iff (levels : List ℕ) (nd : levels.Nodup) (k : ℕ)
    (hk : k ∈ levels) (hmin : ∀ i ∈ levels, k ≤ i) (r n : ℕ) :
    DecidesPrefix levels (r+1) n ↔ levels.length + r/(2*3^k) ≤ n := by
  let e := 2*3^k
  have he : 0 < e := by unfold e; positivity
  have hc := constant_modulus (A := ℤ_[3]) levels
  have hn := hc.trans_ne (pow_ne_zero _ p_ne)
  constructor
  · intro det
    by_contra h
    have small : n ≤ levels.length + r/e - 1 :=
      Nat.le_sub_one_of_lt (Nat.lt_of_not_ge h)
    let W : Series := monomial (r%e) (3^(levels.length + r/e - 1))
    obtain ⟨hw,_,_,_,bad⟩ := sharp levels nd k hk hmin r
    have z : Below (r+1) (0 + (modulus levels : Series)*0) := by intro i _; simp
    have ok := (det W 0 (by
      intro i hi
      rw [map_zero, sub_zero]
      exact dvd_trans (pow_dvd_pow _ small) (hw i))).mpr (necessary hn z)
    have hz := ok r (Nat.lt_succ_self _)
    rw [hc] at hz
    exact bad hz
  · intro suff R S h
    have all (i : ℕ) (hi : i ∈ levels) : e ≤ 2*3^i :=
      Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (by decide) (hmin i hi))
    have b : Budget e levels.length r (R - S) := by
      intro i hi
      rw [map_sub]
      apply dvd_trans _ (h i (Nat.lt_succ_of_le hi))
      exact pow_dvd_pow _ ((Nat.add_le_add_left
        (Nat.div_le_div_right (Nat.sub_le r i)) _).trans suff)
    obtain ⟨U,hu⟩ := weighted_lift he hc (cost_modulus levels he all) b
    rw [extract_iff hn, extract_iff hn]
    constructor
    · rintro ⟨V,hv⟩
      refine ⟨V-U, ?_⟩
      rw [show S + modulus levels * (V-U) = R + modulus levels * V - (R-S+modulus levels*U)
        by ring]
      intro i hi
      rw [map_sub, hv i hi, hu i hi, sub_zero]
    · rintro ⟨V,hv⟩
      refine ⟨V+U, ?_⟩
      rw [show R + modulus levels * (V+U) = S + modulus levels * V + (R-S+modulus levels*U)
        by ring]
      intro i hi
      rw [map_add, hv i hi, hu i hi, add_zero]

end SharpCarry

#print axioms SharpCarry.cost_product
#print axioms SharpCarry.cost_layer
#print axioms SharpCarry.cost_modulus
#print axioms SharpCarry.budget_mul
#print axioms SharpCarry.prefix_budget
#print axioms SharpCarry.weighted_lift
#print axioms SharpCarry.compare
#print axioms SharpCarry.weighted
#print axioms SharpCarry.uniform
#print axioms SharpCarry.gap
#print axioms SharpCarry.discard_tail
#print axioms SharpCarry.decomposition
#print axioms SharpCarry.leading_witness
#print axioms SharpCarry.power_nondiv
#print axioms SharpCarry.sharp_core
#print axioms SharpCarry.sharp
#print axioms SharpCarry.sharp_iff
#print axioms SharpCarry.empty_prefix
#print axioms SharpCarry.prefix_iff
