import WittCarryAtlas.Binomial.Next18

/-! # Testing the full interval after the second collision

At k = 6D the second collision passes degree 24D. Every index
from 24D+1 through 26D must be tested to pass the next threshold.
-/

noncomputable section
open Polynomial

namespace WittCarryAtlas.Binomial.Scaled18
open Next18
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {x y z u v : 𝒫} {δ : 𝔽} {D r : ℕ}

/-- Congruences include degree 26D. Only the normalization of x is needed. -/
structure Windows (u v x y z : 𝒫) (δ : 𝔽) (D : ℕ) : Prop where
  unit : x.coeff 0 = 1
  sign : δ ≠ 0
  entrance : X^(26*D+1) ∣ x - (z^3+C δ * X^(18*D)*y)
  left : X^(26*D+1) ∣ u - x^2*y^3
  right : X^(26*D+1) ∣ v - x^6

/-- The coefficient of the reduced comparison at 24D+i. -/
def gap (x y z : 𝒫) (δ : 𝔽) (D i : ℕ) : 𝔽 :=
  (if 3 ∣ i then (F x y z).coeff (8*D+i/3) else 0) - δ*(y^25).coeff (6*D+i)

private theorem cube (f : 𝒫) : expand 𝔽 3 f = f^3 := by
  rw [← map_frobenius_expand 3]
  ext i
  rw [coeff_map, frobenius_def]
  exact (show ∀ a : 𝔽, a = a^3 by decide) _

theorem gap_eq (x y z : 𝒫) (δ : 𝔽) (D i : ℕ) :
    gap x y z δ D i = (E x y z δ (6*D)).coeff (24*D+i) := by
  rw [gap, E, coeff_sub, ← cube, coeff_expand (by decide : 0 < 3),
    coeff_C_mul, coeff_X_pow_mul', if_pos (by omega : 3*(6*D) ≤ 24*D+i),
    show 24*D+i-3*(6*D) = 6*D+i by omega,
    show (24*D+i)/3 = 8*D+i/3 by omega]
  simp only [show 3 ∣ 24*D+i ↔ 3 ∣ i by omega]

/-- The earlier reduction with the longer output and entrance windows. -/
theorem Windows.reduce (hw : Windows u v x y z δ D) :
    X^(26*D+1) ∣ (v^7-u^8) - x^15*E x y z δ (6*D) := by
  have he : E x y z δ (6*D) = x^27-z^3*y^24-C δ*(X^(18*D)*y^25) := by
    unfold E F
    rw [← cube, map_sub, cube, cube, show 3*(6*D) = 18*D by omega]
    ring
  rw [he, show (v^7-u^8)-x^15*(x^27-z^3*y^24-C δ*(X^(18*D)*y^25)) =
    (v^7-(x^6)^7)-(u^8-(x^2*y^3)^8) -
      (x-(z^3+C δ*X^(18*D)*y)) * (x^15*y^24) by ring]
  exact dvd_sub (dvd_sub (hw.right.trans (sub_dvd_pow_sub_pow _ _ _))
      (hw.left.trans (sub_dvd_pow_sub_pow _ _ _))) (dvd_mul_of_dvd_left hw.entrance _)

private theorem strip (hw : Windows u v x y z δ D) {h : ℕ} (hh : h ≤ 26*D) :
    (h : ℕ∞) < (v^7-u^8).trailingDegree ↔
    (h : ℕ∞) < (E x y z δ (6*D)).trailingDegree := by
  have hd := (pow_dvd_pow (X : 𝒫) (Nat.succ_le_succ hh)).trans hw.reduce
  have h0 : (x^15).trailingDegree = 0 := by
    rw [trailingDegree_eq_zero, coeff_zero_eq_eval_zero, eval_pow,
      ← coeff_zero_eq_eval_zero, hw.unit, one_pow]
    exact one_ne_zero
  have he : (x^15*E x y z δ (6*D)).trailingDegree = (E x y z δ (6*D)).trailingDegree := by
    rw [trailingDegree_mul, h0, zero_add]
  have hdiv (a : 𝒫) : (h : ℕ∞) < a.trailingDegree ↔ X^(h+1) ∣ a := by
    rw [lt_order_iff, X_pow_dvd_iff]
    simp only [Nat.lt_succ_iff]
  rw [← he, hdiv, hdiv]
  exact ⟨fun t => by simpa using dvd_sub t hd, fun t => by simpa using dvd_add hd t⟩

/-- After the second collision, test any prefix of the remaining 2D indices. -/
theorem Windows.prefix (hw : Windows u v x y z δ D)
    (hj : (↑(24*D) : ℕ∞) < (v^7-u^8).trailingDegree) (hr : r ≤ 2*D) :
    (↑(24*D+r) : ℕ∞) < (v^7-u^8).trailingDegree ↔
      ∀ i, 0 < i → i ≤ r → gap x y z δ D i = 0 := by
  have hl := lt_order_iff.mp ((strip hw (show 24*D ≤ 26*D by omega)).mp hj)
  rw [strip hw (by omega), lt_order_iff]
  constructor
  · intro he i _ hi
    rw [gap_eq]
    exact he _ (by omega)
  · intro he i hi
    by_cases hc : i ≤ 24*D
    · exact hl i hc
    have ht := he (i-24*D) (by omega) (by omega)
    rwa [gap_eq, Nat.add_sub_of_le (by omega : 24*D ≤ i)] at ht

/-- The first failed comparison locates the exact order. -/
theorem Windows.first_failure (hw : Windows u v x y z δ D)
    (hj : (↑(24*D) : ℕ∞) < (v^7-u^8).trailingDegree)
    (hr : 0 < r) (hr' : r ≤ 2*D)
    (ha : ∀ i, 0 < i → i < r → gap x y z δ D i = 0)
    (hb : gap x y z δ D r ≠ 0) :
    HasOrder (v^7-u^8) (24*D+r) ∧ (v^7-u^8).coeff (24*D+r) = gap x y z δ D r := by
  have hprev := (hw.prefix hj (show r-1 ≤ 2*D by omega)).mpr
    (fun i hi hi' => ha i hi (by omega))
  have he := (strip hw (by omega : 24*D+(r-1) ≤ 26*D)).mp hprev
  have ht : (↑(24*D+r) : ℕ∞) ≤ (E x y z δ (6*D)).trailingDegree :=
    le_order_iff.mpr fun i hi => lt_order_iff.mp he i (by omega)
  have hc := X_pow_dvd_iff.mp hw.reduce (24*D+r) (by omega)
  rw [coeff_sub, sub_eq_zero] at hc
  have h0 : (x^15).coeff 0 = 1 := by
    rw [coeff_zero_eq_eval_zero, eval_pow, ← coeff_zero_eq_eval_zero, hw.unit, one_pow]
  have ht' := coeff_mul_of_order_ge (show (↑(0:ℕ) : ℕ∞) ≤ (x^15).trailingDegree by simp) ht
  rw [zero_add, h0, one_mul, ← gap_eq] at ht'
  rw [ht'] at hc
  exact ⟨hasOrder_iff.mpr ⟨fun i hi => lt_order_iff.mp hprev i (by omega), hc ▸ hb⟩, hc⟩

/-- The strict scaled target is equivalent to passing every index. -/
theorem Windows.scaled_iff (hw : Windows u v x y z δ D)
    (hj : (↑(24*D) : ℕ∞) < (v^7-u^8).trailingDegree)
    {J d : ℕ} (ho : HasOrder (v^7-u^8) J) (hd : d = 1134*D) :
    567*J > 13*d ↔ ∀ i, 0 < i → i ≤ 2*D → gap x y z δ D i = 0 := by
  rw [← hw.prefix hj le_rfl, ho, ENat.coe_lt_coe]
  omega

/-- At the final index the cube contributes exactly when 3 divides D.
All earlier tests are hypotheses. -/
theorem Windows.end_test (hw : Windows u v x y z δ D)
    (hj : (↑(24*D) : ℕ∞) < (v^7-u^8).trailingDegree) (hD : 0 < D)
    (ha : ∀ i, 0 < i → i < 2*D → gap x y z δ D i = 0) :
    (↑(26*D) : ℕ∞) < (v^7-u^8).trailingDegree ↔
      (if 3 ∣ D then (F x y z).coeff (26*D/3) else 0) = δ*(y^25).coeff (8*D) := by
  have he : gap x y z δ D (2*D) = 0 ↔
      (if 3 ∣ D then (F x y z).coeff (26*D/3) else 0) = δ*(y^25).coeff (8*D) := by
    simp only [gap, sub_eq_zero, show 3 ∣ 2*D ↔ 3 ∣ D by omega,
      show 8*D+2*D/3 = 26*D/3 by omega, show 6*D+2*D = 8*D by omega]
  rw [← he, show 26*D = 24*D+2*D by omega, hw.prefix hj le_rfl]
  constructor
  · exact fun h => h _ (by omega) le_rfl
  · intro h i hi hi'
    exact hi'.eq_or_lt.elim (fun e => e.symm ▸ h) (ha i hi)

/-- At D=1 there is no cube term at either index. -/
theorem Windows.one (hw : Windows u v x y z δ 1)
    (hj : (24 : ℕ∞) < (v^7-u^8).trailingDegree) :
    (26 : ℕ∞) < (v^7-u^8).trailingDegree ↔
      (y^25).coeff 7 = 0 ∧ (y^25).coeff 8 = 0 := by
  have ht := hw.prefix hj (show 2 ≤ 2*1 by decide)
  have h1 : gap x y z δ 1 1 = 0 ↔ (y^25).coeff 7 = 0 := by
    rw [gap, if_neg (by decide : ¬3 ∣ 1), zero_sub, neg_eq_zero, mul_eq_zero,
      or_iff_right hw.sign]
  have h2 : gap x y z δ 1 2 = 0 ↔ (y^25).coeff 8 = 0 := by
    rw [gap, if_neg (by decide : ¬3 ∣ 2), zero_sub, neg_eq_zero, mul_eq_zero,
      or_iff_right hw.sign]
  rw [← h1, ← h2]
  refine ht.trans ⟨fun h => ⟨h 1 (by decide) (by decide), h 2 (by decide) le_rfl⟩, ?_⟩
  rintro ⟨ha,hb⟩ i hi hi'
  rcases show i=1 ∨ i=2 by omega with rfl | rfl
  · exact ha
  · exact hb

end WittCarryAtlas.Binomial.Scaled18
