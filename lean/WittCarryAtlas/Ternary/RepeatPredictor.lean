import WittCarryAtlas.Algebra.OrderBounds
import WittCarryAtlas.Ternary.UnitResponse

/-! # Predicting a cancellation on two equal unit digits -/

open Polynomial

namespace WittCarryAtlas.Ternary

open Witt

variable {z : List (ZMod 3)} {b : ZMod 3} {m : ℕ}

/-- Through degree 6m only three terms of the exact identity survive. -/
theorem repeat_prefix (hb : IsSign b) (hm : 0 < m) (hx : d z = m)
    (hj : ↑(3 * m : ℕ) ≤ e z) {i : ℕ} (hi : i ≤ 6 * m) :
    (A (z ++ [b,b])).coeff i = (auxC z).coeff i - (A z ^ 2 * K z).coeff i -
      b * (B z ^ 2).coeff i := by
  have ha := (d_eq_iff z m).mp hx
  have hj' : ↑(3 * m : ℕ) ≤ (B z).trailingDegree := hj
  have vanish {f : (ZMod 3)[X]} {k : ℕ} (hf : (k : ℕ∞) ≤ f.trailingDegree)
      (hk : i < k) := le_order_iff.mp hf i hk
  rw [A_repeat_sign z hb, coeff_sub, coeff_add, coeff_sub, coeff_sub, coeff_sub,
    coeff_sub, coeff_C_mul, coeff_C_mul, mul_assoc (C b), coeff_C_mul,
    vanish (order_pow_ge ha.ge 7) (by omega), vanish (order_pow_ge ha.ge 8) (by omega),
    vanish (order_mul_ge ha.sq.ge (order_pow_ge hj' 2)) (by omega),
    vanish (order_mul_ge (order_pow_ge ha.ge 4) hj') (by omega)]
  ring

/-- Below 6m the coefficient is that of -A²K. -/
private theorem repeat_below (hb : IsSign b) (hm : 0 < m) (hx : d z = m)
    (hj : ↑(3 * m : ℕ) ≤ e z) (hu : ↑(6 * m : ℕ) ≤ (auxC z).trailingDegree)
    {i : ℕ} (hi : i < 6 * m) :
    (A (z ++ [b,b])).coeff i = -(A z ^ 2 * K z).coeff i := by
  have hj' : ↑(3 * m : ℕ) ≤ (B z).trailingDegree := hj
  rw [repeat_prefix hb hm hx hj hi.le, le_order_iff.mp hu i hi,
    le_order_iff.mp (order_pow_ge hj' 2) i (by omega), mul_zero, sub_zero, zero_sub]

/-- If the error appears before 4m, the answer is independent of the sign. -/
theorem repeat_order_of_K_lt (hb : IsSign b) (hm : 0 < m) (hx : d z = m)
    (hj : ↑(3 * m : ℕ) ≤ e z) (hu : ↑(6 * m : ℕ) ≤ (auxC z).trailingDegree)
    (hk : (K z).trailingDegree < ↑(4 * m : ℕ)) :
    d (z ++ [b,b]) = ↑(2 * m : ℕ) + (K z).trailingDegree := by
  obtain ⟨r, hr⟩ := ENat.ne_top_iff_exists.mp (ne_top_of_lt hk)
  rw [← hr] at hk ⊢
  have hp := ((d_eq_iff _ _).mp hx).sq.mul (show HasOrder (K z) r from hr.symm)
  have hl : 2 * m + r < 6 * m := by
    have := ENat.coe_lt_coe.mp hk
    omega
  rw [← ENat.coe_add, d_eq_iff]
  refine hasOrder_iff.mpr ⟨?_, ?_⟩
  · intro i hi
    rw [repeat_below hb hm hx hj hu (hi.trans hl), (hasOrder_iff.mp hp).1 i hi, neg_zero]
  · rw [repeat_below hb hm hx hj hu hl, neg_ne_zero]
    exact hp.coeff_ne_zero

/-- If K vanishes below 4m, the square of B contributes exactly one at 6m. -/
theorem B_of_K_ge (hm : 0 < m) (hx : d z = m)
    (hk : ↑(4 * m : ℕ) ≤ (K z).trailingDegree) :
    e z = ↑(3 * m : ℕ) ∧ (B z ^ 2).coeff (6 * m) = 1 := by
  have ha := (d_eq_iff z m).mp hx
  have hc : HasOrder (A z ^ 3) (3 * m) := by
    rw [pow_succ, show 3 * m = 2 * m + m by omega]
    exact ha.sq.mul ha
  have hj : HasOrder (B z) (3 * m) := by
    have eqn (i : ℕ) (hi : i ≤ 3 * m) : (B z).coeff i = (A z ^ 3).coeff i := by
      have h := le_order_iff.mp hk i (by omega)
      rwa [K, coeff_sub, sub_eq_zero] at h
    refine hasOrder_iff.mpr ⟨fun i hi => (eqn i hi.le).trans ((hasOrder_iff.mp hc).1 i hi), ?_⟩
    rw [eqn _ le_rfl]
    exact hc.coeff_ne_zero
  refine ⟨hj, ?_⟩
  rw [show 6 * m = 2 * (3 * m) by omega, hj.coeff_sq]
  exact ZMod.pow_card_sub_one_eq_one hj.coeff_ne_zero

/-- Includes infinite order of K, C, or the resulting repeated response. -/
theorem repeat_at_six (hb : IsSign b) (hm : 0 < m) (hx : d z = m)
    (hu : ↑(6 * m : ℕ) ≤ (auxC z).trailingDegree)
    (hk : ↑(4 * m : ℕ) ≤ (K z).trailingDegree) :
    ↑(6 * m : ℕ) ≤ d (z ++ [b,b]) ∧
      (A (z ++ [b,b])).coeff (6 * m) = (auxC z).coeff (6 * m) - (K z).coeff (4 * m) - b := by
  have ha := (d_eq_iff z m).mp hx
  obtain ⟨he, hsq⟩ := B_of_K_ge hm hx hk
  have hj := he.ge
  constructor
  · apply le_order_iff.mpr
    intro i hi
    rw [repeat_below hb hm hx hj hu hi,
      le_order_iff.mp (order_mul_ge ha.sq.ge hk) i (by omega), neg_zero]
  · have hp := coeff_mul_of_order_ge ha.sq.ge hk
    rw [show 2 * m + 4 * m = 6 * m by omega, ha.coeff_sq,
      ZMod.pow_card_sub_one_eq_one ha.coeff_ne_zero, one_mul] at hp
    rw [repeat_prefix hb hm hx hj le_rfl, hp, hsq, mul_one]

/-- Full criterion, including the early-error case. -/
theorem repeat_gt_iff (hb : IsSign b) (hm : 0 < m) (hx : d z = m)
    (hj : ↑(3 * m : ℕ) ≤ e z) (hu : ↑(6 * m : ℕ) ≤ (auxC z).trailingDegree) :
    ↑(6 * m : ℕ) < d (z ++ [b,b]) ↔
      ↑(4 * m : ℕ) ≤ (K z).trailingDegree ∧ b = (auxC z).coeff (6 * m) - (K z).coeff (4 * m) := by
  rcases lt_or_ge (K z).trailingDegree ↑(4 * m : ℕ) with hk | hk
  · have hl : d (z ++ [b,b]) < ↑(6 * m : ℕ) := by
      rw [repeat_order_of_K_lt hb hm hx hj hu hk, show 6 * m = 2 * m + 4 * m by omega,
        ENat.coe_add]
      exact (ENat.add_lt_add_iff_left (ENat.coe_ne_top _)).mpr hk
    simp only [not_lt.mpr hl.le, not_le.mpr hk, false_and]
  obtain ⟨ho, hc⟩ := repeat_at_six hb hm hx hu hk
  rw [and_iff_right hk, d, lt_order_iff]
  constructor
  · intro h
    exact (sub_eq_zero.mp (hc.symm.trans (h _ le_rfl))).symm
  · intro he i hi
    rcases hi.eq_or_lt with rfl | hi
    · rw [hc, he, sub_self]
    · exact le_order_iff.mp ho i hi

/-- In the late-error case, unequal coefficients give a unique cancelling
sign. Equal coefficients make both signs stop at exactly 6m. -/
theorem repeat_sign_cases (hm : 0 < m) (hx : d z = m)
    (hu : ↑(6 * m : ℕ) ≤ (auxC z).trailingDegree)
    (hk : ↑(4 * m : ℕ) ≤ (K z).trailingDegree) :
    if (auxC z).coeff (6 * m) = (K z).coeff (4 * m) then
      ∀ b : ZMod 3, IsSign b → d (z ++ [b,b]) = ↑(6 * m : ℕ)
    else ∃! b : ZMod 3, IsSign b ∧ ↑(6 * m : ℕ) < d (z ++ [b,b]) := by
  have hj := (B_of_K_ge hm hx hk).1.ge
  split
  · next h =>
      intro b hb
      apply le_antisymm _ (repeat_at_six hb hm hx hu hk).1
      apply le_of_not_gt
      rw [repeat_gt_iff hb hm hx hj hu, h, sub_self, and_iff_right hk]
      rcases hb with rfl | rfl <;> decide
  · next h =>
      have hs : IsSign ((auxC z).coeff (6*m) - (K z).coeff (4*m)) :=
        sq_eq_one_iff.mp (ZMod.pow_card_sub_one_eq_one (sub_ne_zero.mpr h))
      refine ⟨_, ⟨hs, (repeat_gt_iff hs hm hx hj hu).mpr ⟨hk, rfl⟩⟩, ?_⟩
      exact fun b h => ((repeat_gt_iff h.1 hm hx hj hu).mp h.2).2

/-- The experimental coefficient symmetry is explicit here and only here. -/
theorem repeat_gt_iff_of_symmetry (hb : IsSign b) (hm : 0 < m) (hx : d z = m)
    (hu : ↑(6 * m : ℕ) ≤ (auxC z).trailingDegree)
    (hk : ↑(4 * m : ℕ) ≤ (K z).trailingDegree)
    (hs : (auxC z).coeff (6 * m) = -(K z).coeff (4 * m)) :
    ↑(6 * m : ℕ) < d (z ++ [b,b]) ↔ b = (K z).coeff (4 * m) := by
  have hj := (B_of_K_ge hm hx hk).1.ge
  have h : ∀ c : ZMod 3, -c - c = c := by decide
  rw [repeat_gt_iff hb hm hx hj hu, and_iff_right hk, hs, h]

end WittCarryAtlas.Ternary
