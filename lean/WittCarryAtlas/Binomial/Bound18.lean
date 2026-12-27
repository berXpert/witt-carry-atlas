import WittCarryAtlas.Algebra.Order
import Mathlib.Algebra.Polynomial.Expand
import Mathlib.Algebra.Field.ZMod
import Mathlib.Tactic.Ring

/-! # Conditional normalized contact at the double-zero entrance

The input consists of two normalized output windows and one first-order
discrepancy. The digit-to-window implication is a separate question.
-/

open Polynomial
namespace WittCarryAtlas.Binomial.Bound18
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {x y z u v : 𝒫} {s : ℕ}

private theorem cube (f : 𝒫) : expand 𝔽 3 f = f^3 := by
  rw [← map_frobenius_expand 3]
  ext i
  rw [coeff_map, frobenius_def]
  exact (show ∀ a : 𝔽, a = a^3 by decide) _

/-- The factor 26 is -1 modulo three, so reversing the difference
restores the original first coefficient. -/
theorem correction (hx : x.coeff 0 = 1) (hz : z.coeff 0 = 1)
    (h : HasOrder (x-z^3) s) :
    HasOrder ((z^3)^26-x^26) s ∧ ((z^3)^26-x^26).coeff s = (x-z^3).coeff s := by
  let g := ∑ i ∈ Finset.range 26, x^i * (z^3)^(26-1-i)
  have hg : (-g).coeff 0 = 1 := by
    rw [coeff_zero_eq_eval_zero] at hx hz ⊢
    simp [g, eval_finsetSum, hx, hz]
    decide
  have hg' : HasOrder (-g) 0 := hasOrder_iff.mpr ⟨by simp, by rw [hg]; exact one_ne_zero⟩
  have he : (z^3)^26-x^26 = (-g)*(x-z^3) := by
    rw [neg_mul, show g*(x-z^3) = x^26-(z^3)^26 from geom_sum₂_mul _ _ _, neg_sub]
  rw [he]
  exact ⟨by simpa only [zero_add] using hg'.mul h,
    by simpa only [zero_add, hg, one_mul] using hg'.coeff_mul h⟩

private theorem cube_tie {f g : 𝒫} (hg : HasOrder g s) :
    (s : ℕ∞) < (f^3-g).trailingDegree ↔
      ∃ n : ℕ, s = 3*n ∧ HasOrder f n ∧ f.coeff n = g.coeff s := by
  rw [← cube]
  constructor
  · intro h
    have eq (i : ℕ) (hi : i ≤ s) : (expand 𝔽 3 f).coeff i = g.coeff i :=
      sub_eq_zero.mp (by rw [← coeff_sub]; exact lt_order_iff.mp h i hi)
    have hd : 3 ∣ s := by
      by_contra hn
      have he := eq s le_rfl
      rw [coeff_expand (by decide : 0 < 3), if_neg hn] at he
      exact hg.coeff_ne_zero he.symm
    obtain ⟨n, rfl⟩ := hd
    have he := eq (3*n) le_rfl
    rw [coeff_expand_mul' (by decide : 0 < 3)] at he
    refine ⟨n, rfl, hasOrder_iff.mpr ⟨?_, ?_⟩, he⟩
    · intro i hi
      rw [← coeff_expand_mul' (by decide : 0 < 3), eq _ (by omega),
        (hasOrder_iff.mp hg).1 _ (by omega)]
    · rw [he]; exact hg.coeff_ne_zero
  · rintro ⟨n, rfl, hf, he⟩
    rw [lt_order_iff]
    intro i hi
    rw [coeff_sub, sub_eq_zero]
    rcases hi.eq_or_lt with rfl | hl
    · rw [coeff_expand_mul' (by decide : 0 < 3), he]
    rw [(hasOrder_iff.mp hg).1 i hl, coeff_expand (by decide : 0 < 3)]
    split
    · exact (hasOrder_iff.mp hf).1 _ (by omega)
    · rfl

/-- Exact collision test for the comparison after removing the common unit. -/
theorem collision_iff (hx : x.coeff 0 = 1) (hz : z.coeff 0 = 1)
    (h : HasOrder (x-z^3) s) :
    (s : ℕ∞) < (x^26-y^24).trailingDegree ↔
      ∃ n : ℕ, s = 3*n ∧ HasOrder (z^26-y^8) n ∧
        (z^26-y^8).coeff n = (x-z^3).coeff s := by
  obtain ⟨hg, he⟩ := correction hx hz h
  have hid : x^26-y^24 = (z^26-y^8)^3 - ((z^3)^26-x^26) := by
    rw [← cube, map_sub, cube, cube]
    ring
  rw [hid, cube_tie hg, he]

/-- Normalized output coefficients agree through degree s inclusive with
x² y³ and x⁶, where x, y and z model N(A(v00)), N(A(v)) and N(A(u)). -/
structure Windows (u v x y z : 𝒫) (s : ℕ) : Prop where
  x_unit : x.coeff 0 = 1
  z_unit : z.coeff 0 = 1
  first : HasOrder (x-z^3) s
  left : X^(s+1) ∣ u - x^2*y^3
  right : X^(s+1) ∣ v - x^6

private theorem through_iff {f : 𝒫} :
    (s : ℕ∞) < f.trailingDegree ↔ X^(s+1) ∣ f := by
  rw [lt_order_iff, X_pow_dvd_iff]
  simp only [Nat.lt_succ_iff]

/-- The two output windows suffice to decide whether the matching-sign
excess exceeds the scale, including infinite excess. -/
theorem Windows.exceeds_iff (hw : Windows u v x y z s) :
    (s : ℕ∞) < (v^7-u^8).trailingDegree ↔
      ∃ n : ℕ, s = 3*n ∧ HasOrder (z^26-y^8) n ∧
        (z^26-y^8).coeff n = (x-z^3).coeff s := by
  rw [← collision_iff hw.x_unit hw.z_unit hw.first (y := y)]
  have h0 : (x^16).trailingDegree = 0 := by
    rw [trailingDegree_eq_zero, coeff_zero_eq_eval_zero, eval_pow,
      ← coeff_zero_eq_eval_zero, hw.x_unit, one_pow]
    exact one_ne_zero
  have he : (x^16*(x^26-y^24)).trailingDegree = (x^26-y^24).trailingDegree := by
    rw [trailingDegree_mul, h0, zero_add]
  rw [← he, through_iff, through_iff]
  have hd : X^(s+1) ∣ (v^7-u^8) - x^16*(x^26-y^24) := by
    rw [show (v^7-u^8) - x^16*(x^26-y^24) =
      (v^7-(x^6)^7) - (u^8-(x^2*y^3)^8) by ring]
    exact dvd_sub (hw.right.trans (sub_dvd_pow_sub_pow _ _ _))
      (hw.left.trans (sub_dvd_pow_sub_pow _ _ _))
  exact ⟨fun h => by simpa using dvd_sub h hd, fun h => by simpa using dvd_add hd h⟩

/-- At scales prime to three the normalized excess cannot exceed 1/63. -/
theorem Windows.bound (hw : Windows u v x y z s) (hs : ¬3 ∣ s)
    {J d : ℕ} (hj : HasOrder (v^7-u^8) J) (hd : d = 63*s) : 63*J ≤ d := by
  have h : (v^7-u^8).trailingDegree ≤ (s : ℕ∞) := by
    by_contra! h
    obtain ⟨n, hn, _⟩ := hw.exceeds_iff.mp h
    exact hs ⟨n, hn⟩
  rw [hj] at h
  rw [hd]
  exact Nat.mul_le_mul_left 63 (ENat.coe_le_coe.mp h)

/-- At the reported scale-six windows the normalized output comparison
has first term -t⁸. Only the output windows are used. -/
theorem scale_six_units (hu : X^8 ∣ u-1) (hc : u.coeff 8 = -1)
    (hv : X^9 ∣ v-1) :
    HasOrder (v^7-u^8) 8 ∧ (v^7-u^8).coeff 8 = -1 := by
  have h0 := X_pow_dvd_iff.mp hu 0 (by decide)
  rw [coeff_sub, coeff_one_zero, sub_eq_zero] at h0
  have h8 : (u-1).coeff 8 = -1 := by simp [hc, coeff_one]
  have hf : HasOrder (u-1) 8 :=
    hasOrder_iff.mpr ⟨X_pow_dvd_iff.mp hu, by rw [h8]; decide⟩
  let g := ∑ i ∈ Finset.range 8, u^i * (1:𝒫)^(8-1-i)
  have hg : g.coeff 0 = -1 := by
    rw [coeff_zero_eq_eval_zero] at h0 ⊢
    simp [g, eval_finsetSum, h0]
    decide
  have hg' : HasOrder g 0 := hasOrder_iff.mpr ⟨by simp, by rw [hg]; decide⟩
  have he : u^8-1 = g*(u-1) := by
    simpa only [g, one_pow] using (geom_sum₂_mul u (1:𝒫) 8).symm
  have hU : HasOrder (u^8-1) 8 := by rw [he]; exact hg'.mul hf
  have hcU : (u^8-1).coeff 8 = 1 := by
    rw [he, show 8 = 0+8 by rfl, hg'.coeff_mul hf, hg, h8, neg_mul_neg, one_mul]
  have hV : X^9 ∣ v^7-1 := by
    simpa only [one_pow] using hv.trans (sub_dvd_pow_sub_pow v (1:𝒫) 7)
  rw [show v^7-u^8 = (v^7-1)-(u^8-1) by ring]
  have ht : ((v^7-1)-(u^8-1)).coeff 8 = -1 := by
    rw [coeff_sub, X_pow_dvd_iff.mp hV 8 (by decide), hcU, zero_sub]
  refine ⟨hasOrder_iff.mpr ⟨?_, by rw [ht]; decide⟩, ht⟩
  intro i hi
  rw [coeff_sub, X_pow_dvd_iff.mp hV i (by omega), (hasOrder_iff.mp hU).1 i hi, sub_zero]

/-- Both signs at once. The factorization and the two finite windows
are input assumptions on the raw response polynomials a and b. -/
theorem scale_six {a b : 𝒫} {c : 𝔽} (hs : c ≠ 0)
    (ha : a = X^378*u) (hb : b = C c*X^432*v)
    (hu : X^8 ∣ u-1) (hc : u.coeff 8 = -1) (hv : X^9 ∣ v-1) :
    HasOrder (b^7-C c*a^8) 3032 ∧ (b^7-C c*a^8).coeff 3032 = -c ∧
    3032 = 8*378+8 ∧ 378 < 63*8 := by
  obtain ⟨hj, hcoeff⟩ := scale_six_units hu hc hv
  have he : b^7-C c*a^8 = C c*X^3024*(v^7-u^8) := by
    rw [ha, hb, mul_pow, mul_pow, mul_pow, ← map_pow,
      (show ∀ t : 𝔽, t^7=t by decide) c, ← pow_mul, ← pow_mul,
      show 432*7 = 3024 by decide,
      mul_sub, mul_assoc (C c) (X^3024) (u^8)]
  have hm : HasOrder (C c*X^3024) 3024 := trailingDegree_C_mul_X_pow _ hs
  rw [he]
  refine ⟨hm.mul hj, ?_, by decide, by decide⟩
  rw [mul_assoc, coeff_C_mul, show 3032 = 8+3024 by decide,
    coeff_X_pow_mul, hcoeff, mul_neg_one]

end WittCarryAtlas.Binomial.Bound18
