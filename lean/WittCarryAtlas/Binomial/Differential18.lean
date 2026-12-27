import WittCarryAtlas.Binomial.Child18
import Mathlib.Algebra.Polynomial.Derivative

/-! # The intrinsic derivative test and the cubical obstruction -/
noncomputable section
open Polynomial
namespace WittCarryAtlas.Binomial.Differential18
open Witt Ternary Recovery18 Parent18
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {b : 𝔽} {k i m n : ℕ} {f g e p q : 𝒫}

/-- First order in the parameter preserves the complete order, including infinity. -/
theorem order_comp (p : 𝒫) (hf : HasOrder f 1) :
    (p.comp f).trailingDegree = p.trailingDegree := by
  by_cases hz : p = 0
  · rw [hz, zero_comp]
  let d := p.natTrailingDegree
  have hp : HasOrder p d := trailingDegree_eq_natTrailingDegree hz
  obtain ⟨u,hu⟩ := X_pow_dvd_iff.mpr (hasOrder_iff.mp hp).1
  have h0 : u.coeff 0 ≠ 0 := by
    rw [← coeff_X_pow_mul u d 0, zero_add, ← hu]
    exact hp.coeff_ne_zero
  have hc : (u.comp f).trailingDegree = 0 := by
    rw [trailingDegree_eq_zero, coeff_zero_eq_eval_zero, eval_comp,
      ← coeff_zero_eq_eval_zero, (hasOrder_iff.mp hf).1 0 (by decide),
      ← coeff_zero_eq_eval_zero]
    exact h0
  have hh : First f 1 (f.coeff 1) := ⟨le_of_eq (Eq.symm hf), rfl, hf.coeff_ne_zero⟩
  rw [hp]
  conv_lhs => rw [hu, mul_comp, pow_comp, X_comp, trailingDegree_mul, hc, add_zero]
  simpa only [mul_one] using (hh.pow d).order

/-- The first derivative index is invariant, including a zero derivative. -/
theorem derivative_order (p : 𝒫) (hf : HasOrder f 1) :
    (derivative (p.comp f)).trailingDegree = (derivative p).trailingDegree := by
  have hu : (derivative f).trailingDegree = 0 := by
    rw [trailingDegree_eq_zero, coeff_derivative]
    simpa using hf.coeff_ne_zero
  rw [derivative_comp, trailingDegree_mul, hu, zero_add, order_comp _ hf]

private theorem diff_van (hp : Van p (n+1)) : Van (derivative p) n := by
  apply le_order_iff.mpr
  intro i hi
  rw [coeff_derivative, le_order_iff.mp hp _ (by omega), zero_mul]

private theorem diff_cube (q : 𝒫) : derivative (q^3) = 0 := by
  rw [derivative_pow, show (↑(3:ℕ) : 𝔽) = 0 by decide, map_zero, zero_mul, zero_mul]

/-- Test precisely the nonmultiples of three up to and including n. -/
theorem nonmultiple :
    Van (derivative p) n ↔ ∀ i ≤ n, ¬3 ∣ i → p.coeff i = 0 := by
  constructor
  · intro h i hi hd
    cases i with
    | zero => exact (hd (dvd_zero _)).elim
    | succ i =>
      have hc := le_order_iff.mp h i (by omega)
      rw [coeff_derivative, ← Nat.cast_succ, mul_eq_zero] at hc
      exact hc.resolve_right (mt (ZMod.natCast_eq_zero_iff _ 3).mp hd)
  · intro h
    apply le_order_iff.mpr
    intro i hi
    rw [coeff_derivative, ← Nat.cast_succ, mul_eq_zero]
    by_cases hd : 3 ∣ i+1
    · exact Or.inr ((ZMod.natCast_eq_zero_iff _ 3).mpr hd)
    exact Or.inl (h _ hi hd)

/-- Exact first index rather than just a cutoff or a sentinel. -/
theorem first_index :
    HasOrder (derivative p) n ↔
      (∀ i ≤ n, ¬3 ∣ i → p.coeff i = 0) ∧ p.coeff (n+1) ≠ 0 ∧ ¬3 ∣ n+1 := by
  rw [← nonmultiple, Van, le_order_iff, hasOrder_iff, coeff_derivative,
    ← Nat.cast_succ, mul_ne_zero_iff, ne_eq, ne_eq, ZMod.natCast_eq_zero_iff]

/-- The kernel on a jet is exactly the set of cubes on that jet.
The forward direction constructs a root by contracting the indices. -/
theorem cube_iff :
    Van (derivative p) n ↔ ∃ q : 𝒫, Van (p-q^3) (n+1) := by
  constructor
  · intro h
    refine ⟨contract 3 p, Van.of_eq ?_⟩
    intro i hi
    rw [← expand_cube, coeff_expand (by decide : 0 < 3)]
    split
    · rename_i hd
      rw [coeff_contract (by decide : 3 ≠ 0), Nat.div_mul_cancel hd]
    · exact nonmultiple.mp h _ (by omega) (by assumption)
  · rintro ⟨q,hq⟩
    have hd := diff_van hq
    rwa [map_sub, diff_cube, sub_zero] at hd

/-- Differentiation loses one coefficient. The leading term of g is
not needed for the differential identity. -/
theorem child_diff (hw : Parent w k) (hb : b ≠ 0) (hn : n+1 ≤ 144*k) :
    Van (derivative (E w b k) - G w b k * derivative (G w b k)) n := by
  have hh := diff_van ((hw.discrepancy hb).cut hn)
  rw [map_sub, map_sub, derivative_C_mul, diff_cube, mul_zero, derivative_pow,
    show (↑(2:ℕ) : 𝔽) = -1 by decide, map_neg, map_one, neg_one_mul,
    show 2-1 = (1:ℕ) by decide, pow_one, neg_mul, zero_sub, neg_neg] at hh
  exact hh

theorem child_depth (hw : Parent w k) (hb : b ≠ 0) : HasOrder (G w b k) (54*k) := by
  have hpos := depth_pos w
  rw [hw.first] at hpos
  have ha := depth_first w
  rw [hw.first] at ha
  have hd := second_first w
  rw [hw.second] at hd
  have hs := ha.2.2
  apply hasOrder_iff.mpr
  constructor
  · intro i hi
    rw [hw.read hb (by omega), le_order_iff.mp hd.1 _ hi,
      le_order_iff.mp (ha.pow 2).1 _ (by omega), mul_zero, sub_zero, mul_zero]
  · rw [hw.read hb (by omega), le_order_iff.mp (ha.pow 2).1 _ (by omega),
      mul_zero, sub_zero]
    exact mul_ne_zero hs hd.order.coeff_ne_zero

/-- Either oriented coordinate detects the same obstruction, at shifted
cutoffs, in every order-one polynomial parameter. -/
theorem shift (hw : Parent w k) (hb : b ≠ 0) (hf : HasOrder f 1)
    (hm : 54*k+m+1 ≤ 144*k) :
    Van (derivative ((E w b k).comp f)) (54*k+m) ↔
    Van (derivative ((G w b k).comp f)) m := by
  unfold Van
  rw [derivative_order _ hf, derivative_order _ hf]
  have ht := child_diff hw hb hm
  have he : Van (derivative (E w b k)) (54*k+m) ↔
      Van (G w b k * derivative (G w b k)) (54*k+m) := by
    constructor
    · intro h
      simpa using h.sub ht
    · intro h
      simpa using ht.add h
  unfold Van at he
  rw [he, trailingDegree_mul, child_depth hw hb, ENat.coe_add,
    ENat.add_le_add_iff_left (ENat.coe_ne_top _)]

/-- Recompute orientation from the transformed child itself. -/
theorem at486 (hw : Parent w 9) (hb : b ≠ 0) (hf : HasOrder f 1) :
    let a := (A (w++[b])).comp f
    let d := (B (w++[b])).comp f
    Van (derivative (orientE a d 972)) 1244 ↔ Van (derivative (orientG a d 972)) 758 := by
  have ht := hw.trigger hb
  obtain ⟨_,hg,he⟩ := orient hf ht.order (by omega) (A (w++[b]))
  dsimp only
  rw [show 972 = 108*9 by decide, hg, he]
  exact shift (m := 758) hw hb hf (by decide)

/-- Equivalently a cube test on the two jets. -/
theorem cubes486 (hw : Parent w 9) (hb : b ≠ 0) (hf : HasOrder f 1) :
    let a := (A (w++[b])).comp f
    let d := (B (w++[b])).comp f
    (∃ q : 𝒫, Van (orientE a d 972-q^3) 1245) ↔
    (∃ q : 𝒫, Van (orientG a d 972-q^3) 759) := by
  have h := at486 hw hb hf
  dsimp only at h ⊢
  rw [cube_iff, cube_iff] at h
  exact h

/-- The measured rule, without an assumption that it succeeds on a word. -/
def rule (s : 𝔽) (g e : 𝒫) : 𝔽 := by
  classical
  exact if ¬Van (derivative e) 1244 ∨
    (g.coeff 648 = -g.coeff 486 ∧ g.coeff 702 = 0 ∧
     e.coeff 1134 = 0 ∧ e.coeff 1188 = 0) then s else -s

/-- Restricted support only through the five queried ordinary coefficients. -/
structure Early (g e : 𝒫) : Prop where
  sum : Supported g 702 {486,648,702}
  discrepancy : Supported e 1188 {1134,1188}

private theorem Early.sum_read (hs : Early g e) (hf : HasOrder f 1) (hi : i ≤ 702) :
    (g.comp f).coeff i = g.coeff i := by
  have hp : Protected g i := by
    intro j hj hn
    have hh := hs.sum j (hj.le.trans hi) hn
    simp only [Finset.mem_insert, Finset.mem_singleton] at hh
    rcases hh with rfl | rfl | rfl
    · exact ⟨5, by decide, by change ¬243 ∣ i; omega⟩
    · exact ⟨4, by decide, by change ¬81 ∣ i; omega⟩
    · omega
  by_cases hz : g.coeff i = 0
  · rw [hp.weight hf, hz, zero_mul]
  have hh := hs.sum i hi hz
  simp only [Finset.mem_insert, Finset.mem_singleton] at hh
  exact hp.read hf (by omega)

/-- No invariant raw readings beyond the initial windows are assumed. -/
theorem Early.invariant (hs : Early g e) (hf : HasOrder f 1) (s : 𝔽) :
    rule s (g.comp f) (e.comp f) = rule s g e := by
  have he := hs.discrepancy.window hf (by decide)
  unfold rule Van
  simp only [derivative_order _ hf, hs.sum_read hf (by decide : 648 ≤ 702),
    hs.sum_read hf (by decide : 486 ≤ 702), hs.sum_read hf (le_refl 702),
    he 1134 (by decide), he 1188 le_rfl]
  split_ifs <;> rfl

/-- Transfer a successful original reading to the reparametrized child.
The original decoder's success and sparse support are separate inputs. -/
theorem transfer (hw : Parent w 9) (hb : b ≠ 0) (hf : HasOrder f 1)
    (hs : Early (G w b 9) (E w b 9))
    (hr : rule ((A w).coeff 324) (G w b 9) (E w b 9) = b) :
    let a := (A (w++[b])).comp f
    let d := (B (w++[b])).comp f
    let s := d.coeff 972
    let g := orientG a d 972
    let e := orientE a d 972
    rule s g e = b ∧ rule s g e + s * g.coeff 648 = (B w).coeff 648 := by
  have ht := hw.trigger hb
  obtain ⟨ht',hg,he⟩ := orient hf ht.order (by omega) (A (w++[b]))
  dsimp only
  rw [show 972 = 108*9 by decide, hg, he, ht', ht.2.1]
  change rule ((A w).coeff 324) ((G w b 9).comp f) ((E w b 9).comp f) = b ∧
    rule ((A w).coeff 324) ((G w b 9).comp f) ((E w b 9).comp f) +
      (A w).coeff 324 * ((G w b 9).comp f).coeff 648 = (B w).coeff 648
  rw [hs.invariant hf, hr, hs.sum_read hf (by decide)]
  exact ⟨rfl, eq_sub_iff_add_eq.mp (hw.digit hb)⟩

end WittCarryAtlas.Binomial.Differential18
