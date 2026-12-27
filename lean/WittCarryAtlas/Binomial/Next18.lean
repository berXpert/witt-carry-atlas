import WittCarryAtlas.Binomial.Bound18
import WittCarryAtlas.Algebra.OrderBounds

/-! # The next obstruction at scale 3k

The hypotheses are finite polynomial windows. The output is a test on
the matching normalized residual, without a formal series division.
-/

noncomputable section
open Polynomial

namespace WittCarryAtlas.Binomial.Next18
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {x y z u v p : 𝒫} {δ : 𝔽} {k h : ℕ}

/-- The longer versions of the entrance windows, through degree 4k inclusive. -/
structure Windows (u v x y z : 𝒫) (δ : 𝔽) (k : ℕ) : Prop where
  x_unit : x.coeff 0 = 1
  y_unit : y.coeff 0 = 1
  sign : δ ≠ 0
  entrance : X^(4*k+1) ∣ x - (z^3+C δ * X^(3*k)*y)
  left : X^(4*k+1) ∣ u - x^2*y^3
  right : X^(4*k+1) ∣ v - x^6

def F (x y z : 𝒫) := x^9-z*y^8
def E (x y z : 𝒫) (δ : 𝔽) (k : ℕ) :=
  F x y z ^ 3 - C δ * (X^(3*k)*y^25)
def G (x y z p : 𝒫) (δ : 𝔽) (k : ℕ) :=
  x^3 * F x y z - C δ * X^k * p * y^11

private theorem cube (f : 𝒫) : expand 𝔽 3 f = f^3 := by
  rw [← map_frobenius_expand 3]
  ext i
  rw [coeff_map, frobenius_def]
  exact (show ∀ a : 𝔽, a = a^3 by decide) _

private theorem through_iff {f : 𝒫} :
    (h : ℕ∞) < f.trailingDegree ↔ X^(h+1) ∣ f := by
  rw [lt_order_iff, X_pow_dvd_iff]
  simp only [Nat.lt_succ_iff]

private theorem strip {a b : 𝒫} {m : ℕ} (hx : x.coeff 0 = 1)
    (hw : X^(4*k+1) ∣ a - x^m*b) (hh : h ≤ 4*k) :
    (h : ℕ∞) < a.trailingDegree ↔ (h : ℕ∞) < b.trailingDegree := by
  have hd : X^(h+1) ∣ a - x^m*b := (pow_dvd_pow X (Nat.succ_le_succ hh)).trans hw
  have h0 : (x^m).trailingDegree = 0 := by
    rw [trailingDegree_eq_zero, coeff_zero_eq_eval_zero, eval_pow,
      ← coeff_zero_eq_eval_zero, hx, one_pow]
    exact one_ne_zero
  have he : (x^m*b).trailingDegree = b.trailingDegree := by
    rw [trailingDegree_mul, h0, zero_add]
  rw [← he, through_iff, through_iff]
  exact ⟨fun t => by simpa using dvd_sub t hd, fun t => by simpa using dvd_add hd t⟩

/-- Multiplication by x turns the comparison into a cube and a shifted unit. -/
theorem Windows.reduce (hw : Windows u v x y z δ k) :
    X^(4*k+1) ∣ (v^7-u^8) - x^15*E x y z δ k := by
  have he : E x y z δ k = x^27-z^3*y^24-C δ*(X^(3*k)*y^25) := by
    unfold E F
    rw [← cube, map_sub, cube, cube]
    ring
  rw [he, show (v^7-u^8)-x^15*(x^27-z^3*y^24-C δ*(X^(3*k)*y^25)) =
    (v^7-(x^6)^7)-(u^8-(x^2*y^3)^8) -
      (x-(z^3+C δ*X^(3*k)*y)) * (x^15*y^24) by ring]
  exact dvd_sub (dvd_sub (hw.right.trans (sub_dvd_pow_sub_pow _ _ _))
      (hw.left.trans (sub_dvd_pow_sub_pow _ _ _))) (dvd_mul_of_dvd_left hw.entrance _)

/-- All coefficient comparisons, including the possible earlier failures. -/
theorem Windows.test (hw : Windows u v x y z δ k) (hh : h ≤ 4*k) :
    (h : ℕ∞) < (v^7-u^8).trailingDegree ↔
    ∀ i ≤ h, (if 3 ∣ i then (F x y z).coeff (i/3) else 0) =
      δ * (if 3*k ≤ i then (y^25).coeff (i-3*k) else 0) := by
  rw [strip hw.x_unit hw.reduce hh, lt_order_iff]
  simp only [E, coeff_sub, sub_eq_zero, ← cube, coeff_expand (by decide : 0 < 3),
    coeff_C_mul, coeff_X_pow_mul']

/-- The first collision supplies exactly the F window needed below. -/
theorem Windows.first (hw : Windows u v x y z δ k)
    (hj : (↑(3*k) : ℕ∞) < (v^7-u^8).trailingDegree) :
    X^(k+1) ∣ F x y z - C δ * X^k := by
  apply X_pow_dvd_iff.mpr
  intro i hi
  have ht := (hw.test (show 3*k ≤ 4*k by omega)).mp hj (3*i) (by omega)
  rw [if_pos (dvd_mul_right _ _), Nat.mul_div_cancel_left _ (by decide : 0 < 3)] at ht
  rw [coeff_sub, sub_eq_zero, coeff_C_mul, coeff_X_pow, ht]
  by_cases he : i = k
  · subst i
    rw [if_pos le_rfl, if_pos rfl, Nat.sub_self, coeff_zero_eq_eval_zero, eval_pow,
      ← coeff_zero_eq_eval_zero, hw.y_unit, one_pow]
  · rw [if_neg he, if_neg (show ¬3*k ≤ 3*i by omega)]

/-- After the first collision, cube support for z through k reduces
the remaining comparison to one cube minus the monomial at 4k. -/
theorem Windows.next (hw : Windows u v x y z δ k)
    (hj₀ : (↑(3*k) : ℕ∞) < (v^7-u^8).trailingDegree) (hp : X^(k+1) ∣ z-p^3) :
    X^(4*k+1) ∣ (v^7-u^8) - x^6*((G x y z p δ k)^3-X^(4*k)) := by
  have hf := hw.first hj₀
  have hy : X^(k+1) ∣ F x y z*y^25-C δ*X^k := by
    have ht : X ∣ y^25-1 := by
      rw [X_dvd_iff, coeff_sub, coeff_one_zero, coeff_zero_eq_eval_zero, eval_pow,
        ← coeff_zero_eq_eval_zero, hw.y_unit, one_pow, sub_self]
    rw [show F x y z*y^25-C δ*X^k =
      (F x y z-C δ*X^k)*y^25 + C δ*(X^k*(y^25-1)) by ring]
    apply dvd_add (dvd_mul_of_dvd_left hf _)
    rw [pow_succ]
    exact dvd_mul_of_dvd_right (mul_dvd_mul_left _ ht) _
  have hd : X^(k+1) ∣ x^9*y^25 - (p^3*y^33+C δ*X^k) := by
    rw [show x^9*y^25 - (p^3*y^33+C δ*X^k) =
      (F x y z*y^25-C δ*X^k) + (z-p^3)*y^33 by unfold F; ring]
    exact dvd_add hy (dvd_mul_of_dvd_left hp _)
  have hg : (G x y z p δ k)^3 = x^9*(F x y z)^3-C δ*X^(3*k)*p^3*y^33 := by
    unfold G
    rw [← cube, map_sub, cube, cube, mul_pow, mul_pow, mul_pow, mul_pow,
      ← map_pow, (show ∀ d : 𝔽, d^3=d by decide) δ, ← pow_mul, ← pow_mul, Nat.mul_comm k 3]
    ring
  have he : (v^7-u^8)-x^6*((G x y z p δ k)^3-X^(4*k)) =
      ((v^7-u^8)-x^15*E x y z δ k) -
      (x^6*C δ)*(X^(3*k)*(x^9*y^25 - (p^3*y^33+C δ*X^k))) := by
    rw [hg]
    unfold E
    have hδ : (C δ : 𝒫)^2 = 1 := by
      rw [← map_pow, (show ∀ d : 𝔽, d ≠ 0 → d^2=1 by decide) δ hw.sign, map_one]
    rw [show 4*k = 3*k+k by omega, pow_add]
    conv_lhs => rw [show x^6 * (x^9 * F x y z ^ 3 - C δ * X^(3*k)*p^3*y^33 - X^(3*k)*X^k) =
      x^6*(x^9 * F x y z ^ 3 - C δ * X^(3*k)*p^3*y^33 - (C δ)^2*X^(3*k)*X^k) by rw [hδ, one_mul]]
    ring
  rw [he]
  apply dvd_sub hw.reduce
  apply dvd_mul_of_dvd_right
  rw [show 4*k+1 = 3*k+(k+1) by omega, pow_add]
  exact mul_dvd_mul_left _ hd

/-- If all earlier coefficients cancel, this is the remaining test even
when z has no cube representative. -/
theorem Windows.last (hw : Windows u v x y z δ k)
    (he : (↑(4*k) : ℕ∞) ≤ (v^7-u^8).trailingDegree) :
    (↑(4*k) : ℕ∞) < (v^7-u^8).trailingDegree ↔
      (if 3 ∣ k then (F x y z).coeff (4*k/3) else 0) = δ * (y^25).coeff k := by
  rw [hw.test le_rfl]
  have hel (i : ℕ) (hi : i < 4*k) :=
    (hw.test hi.le).mp ((ENat.coe_lt_coe.mpr hi).trans_le he) i le_rfl
  have hd : 3 ∣ 4*k ↔ 3 ∣ k := by omega
  have eq : 4*k-3*k = k := by omega
  constructor
  · intro ht
    simpa only [hd, if_pos (show 3*k ≤ 4*k by omega), eq] using ht (4*k) le_rfl
  · intro ht i hi
    rcases hi.eq_or_lt with rfl | hl
    · simpa only [hd, if_pos (show 3*k ≤ 4*k by omega), eq] using ht
    · exact hel i hl

private theorem mono {f : 𝒫} :
    (↑(4*k) : ℕ∞) < (f^3-X^(4*k)).trailingDegree ↔
      3 ∣ k ∧ HasOrder f (4*k/3) ∧ f.coeff (4*k/3) = 1 := by
  rw [← cube, lt_order_iff]
  constructor
  · intro hw
    have eq (i : ℕ) (hi : i ≤ 4*k) :
        (if 3 ∣ i then f.coeff (i/3) else 0) = (if i=4*k then (1:𝔽) else 0) := by
      simpa only [coeff_sub, sub_eq_zero, coeff_X_pow, coeff_expand (by decide : 0 < 3)]
        using hw i hi
    have ht := eq (4*k) le_rfl
    rw [if_pos rfl] at ht
    have hd : 3 ∣ 4*k := by
      by_contra h
      rw [if_neg h] at ht
      exact zero_ne_one ht
    rw [if_pos hd] at ht
    refine ⟨by omega, hasOrder_iff.mpr ⟨?_, by rw [ht]; exact one_ne_zero⟩, ht⟩
    intro i hi
    have he := eq (3*i) (by omega)
    rw [if_pos (dvd_mul_right _ _), Nat.mul_div_cancel_left _ (by decide : 0 < 3),
      if_neg (by omega : ¬3*i=4*k)] at he
    exact he
  · rintro ⟨hd, hf, ht⟩ i hi
    rw [coeff_sub, sub_eq_zero, coeff_X_pow, coeff_expand (by decide : 0 < 3)]
    rcases hi.eq_or_lt with rfl | hl
    · rw [if_pos (by omega : 3 ∣ 4*k), ht, if_pos rfl]
    rw [if_neg (by omega : ¬i=4*k)]
    split
    · exact (hasOrder_iff.mp hf).1 _ (by omega)
    · rfl

/-- Exact test with a cube representative p for z through k. -/
theorem Windows.exceeds_iff (hw : Windows u v x y z δ k)
    (hj₀ : (↑(3*k) : ℕ∞) < (v^7-u^8).trailingDegree) (hp : X^(k+1) ∣ z-p^3) :
    (↑(4*k) : ℕ∞) < (v^7-u^8).trailingDegree ↔
      3 ∣ k ∧ HasOrder (G x y z p δ k) (4*k/3) ∧ (G x y z p δ k).coeff (4*k/3) = 1 := by
  rw [strip hw.x_unit (hw.next hj₀ hp) le_rfl, mono]

/-- The prime-to-three branch cannot beat 4/189 in this class. -/
theorem Windows.bound (hw : Windows u v x y z δ k)
    (hj₀ : (↑(3*k) : ℕ∞) < (v^7-u^8).trailingDegree) (hp : X^(k+1) ∣ z-p^3)
    (hk : ¬3 ∣ k) {J d : ℕ} (hj : HasOrder (v^7-u^8) J) (hd : d = 189*k) :
    189*J ≤ 4*d := by
  have h : (v^7-u^8).trailingDegree ≤ (↑(4*k) : ℕ∞) :=
    le_of_not_gt fun he => hk ((hw.exceeds_iff hj₀ hp).mp he).1
  rw [hj, ENat.coe_le_coe] at h
  omega

/-- A single discrepancy in U against a longer constant V window gives
first coefficient -1 for the normalized comparison at any positive index. -/
theorem isolated {n : ℕ} (hn : 0 < n)
    (hu : X^n ∣ u-1) (hc : u.coeff n = -1) (hv : X^(n+1) ∣ v-1) :
    HasOrder (v^7-u^8) n ∧ (v^7-u^8).coeff n = -1 := by
  have h0 := X_pow_dvd_iff.mp hu 0 hn
  rw [coeff_sub, coeff_one_zero, sub_eq_zero] at h0
  have h1 : (u-1).coeff n = -1 := by simp [hc, coeff_one, hn.ne']
  have hf : HasOrder (u-1) n :=
    hasOrder_iff.mpr ⟨X_pow_dvd_iff.mp hu, by rw [h1]; decide⟩
  let g := ∑ i ∈ Finset.range 8, u^i * (1:𝒫)^(8-1-i)
  have hg : g.coeff 0 = -1 := by
    rw [coeff_zero_eq_eval_zero] at h0 ⊢
    simp [g, eval_finsetSum, h0]
    decide
  have hg' : HasOrder g 0 := hasOrder_iff.mpr ⟨by simp, by rw [hg]; decide⟩
  have he : u^8-1 = g*(u-1) := by
    simpa only [g, one_pow] using (geom_sum₂_mul u (1:𝒫) 8).symm
  have hU : HasOrder (u^8-1) n := by rw [he]; simpa only [zero_add] using hg'.mul hf
  have hcU : (u^8-1).coeff n = 1 := by
    rw [he]
    simpa only [zero_add, hg, h1, neg_mul_neg, one_mul] using hg'.coeff_mul hf
  have hV : X^(n+1) ∣ v^7-1 := by
    simpa only [one_pow] using hv.trans (sub_dvd_pow_sub_pow v (1:𝒫) 7)
  rw [show v^7-u^8 = (v^7-1)-(u^8-1) by ring]
  have ht : ((v^7-1)-(u^8-1)).coeff n = -1 := by
    rw [coeff_sub, X_pow_dvd_iff.mp hV n (by omega), hcU, zero_sub]
  refine ⟨hasOrder_iff.mpr ⟨?_, by rw [ht]; decide⟩, ht⟩
  intro i hi
  rw [coeff_sub, X_pow_dvd_iff.mp hV i (by omega), (hasOrder_iff.mp hU).1 i hi, sub_zero]

/-- Conditional raw-polynomial consequence at scale eighteen, k=6.
No assumption on the output residual order is needed. -/
theorem scale_eighteen {a b : 𝒫} {c : 𝔽} (hs : c ≠ 0)
    (ha : a = X^1134*u) (hb : b = C c*X^1296*v)
    (hu : X^26 ∣ u-1) (hc : u.coeff 26 = -1) (hv : X^27 ∣ v-1) :
    HasOrder (b^7-C c*a^8) 9098 ∧ (b^7-C c*a^8).coeff 9098 = -c ∧
    9098 = 8*1134+26 ∧ 4*1134 < 189*26 := by
  obtain ⟨hj, hcoeff⟩ := isolated (by decide : 0 < 26) hu hc hv
  have he : b^7-C c*a^8 = C c*X^9072*(v^7-u^8) := by
    rw [ha, hb, mul_pow, mul_pow, mul_pow, ← map_pow,
      (show ∀ t : 𝔽, t^7=t by decide) c, ← pow_mul, ← pow_mul,
      show 1296*7 = 9072 by decide, mul_sub, mul_assoc (C c) (X^9072) (u^8)]
  have hm : HasOrder (C c*X^9072) 9072 := trailingDegree_C_mul_X_pow _ hs
  rw [he]
  refine ⟨hm.mul hj, ?_, by decide, by decide⟩
  rw [mul_assoc, coeff_C_mul, show 9098 = 26+9072 by decide,
    coeff_X_pow_mul, hcoeff, mul_neg_one]

end WittCarryAtlas.Binomial.Next18
