import WittCarryAtlas.Ternary.RunGaps
import Mathlib.Algebra.CharP.Lemmas

/-! # Polynomial windows for partially read nonzero runs -/

noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt

private def correction (w : List (ZMod 3)) (b : ZMod 3) (j : ℕ) :=
  (scalarD j (digitLift b)).comp (rational (zeroLift (A w)))

variable {N j : ℕ} {v : List (ZMod 3)} {b : ZMod 3}

private theorem subst_term (w : List (ZMod 3)) {k t : ℕ} {z : ℤ}
    (h : AgreeThrough 3 t (scalarD j (digitLift b)) (C (z : ℚ) * X^k))
    (hN : N < (t+1)*W w) :
    Through N (correction w b j) (C (z : ZMod 3) * A w^k) := by
  have hc := h.comp_zeroLift (u := A w) (run_law w).1 hN
  rw [mul_comp, C_comp, pow_comp, X_comp, show C (z : ℚ) * rational (zeroLift (A w)) ^ k =
    rational (C z * zeroLift (A w) ^ k) by simp [rational]] at hc
  have he := (through_int _ _).transfer hc
  rw [map_mul, map_pow, reduce_zeroLift, reducePoly, coe_mapRingHom, map_C,
    Int.coe_castRingHom] at he
  exact he

private theorem odd_term (w : List (ZMod 3)) (hb : b ≠ 0) (hj : (j+1)%2 = 1)
    (hN : 3*N < 4*(W w * H (j+1))) :
    Through N (correction w b j) (C b * A w ^ H (j+1)) := by
  obtain ⟨s,rfl⟩ : ∃ s, j = 2*s := ⟨j/2, by omega⟩
  rw [H_odd] at *
  have h : N < (3*3^s-1+1)*W w := by
    have hq : 0 < 3^s := by positivity
    rw [Nat.sub_add_cancel (by omega)]
    ring_nf at hN ⊢
    omega
  have he := subst_term w (scalarD_even_window (digitLift_sign hb) s) h
  rw [cast_digitLift] at he
  exact he

private theorem even_term (w : List (ZMod 3)) (hb : b ≠ 0) (hj : (j+1)%2 = 0)
    (hN : 4*N < 5*(W w * H (j+1))) :
    Through N (correction w b j) (C (-b) * A w ^ H (j+1)) := by
  obtain ⟨s,rfl⟩ : ∃ s, j = 2*s+1 := ⟨j/2, by omega⟩
  rw [H_even] at *
  have h : N < (5*3^s-1+1)*W w := by
    have hq : 0 < 3^s := by positivity
    rw [Nat.sub_add_cancel (by omega)]
    ring_nf at hN ⊢
    omega
  have ha := scalarD_odd_window (digitLift_sign hb) s
  rw [← Int.cast_neg] at ha
  have he := subst_term w ha h
  rw [Int.cast_neg, cast_digitLift] at he
  exact he

private theorem skip_split {R : List (ZMod 3)} (hv : activeRun v = [])
    (hR : 0 ∉ R) (hr : 0 < R.length) (hb : b ≠ 0)
    (hs : ¬(R.length%2 = 1 ∧ (j+1)%2 = 1))
    (hN : 3*N < 4*(W v * H (R.length+(j+1)))) :
    Through N (correction (v ++ R) b j) 0 := by
  apply ((scalar_unit_at hb j).comp (u := A (v ++ R)) (run_law _).1 (W_pos _)).below
  rw [W_run v R hv hR, mul_assoc]
  have h := congrArg (W v * ·) (H_split_cost R.length (j+1) hr (by omega) hs)
  dsimp at h
  rw [mul_left_comm _ 3, mul_left_comm _ 4] at h
  omega

theorem ghost_odd_window (hv : activeRun v = []) (R : List (ZMod 3))
    (hr : R ≠ []) (hu : 0 ∉ R) (hj : (R.length+j)%2 = 1)
    (hN : 3*N < 4*(W v * H (R.length+j))) :
    Through N (wordGhost (v ++ R) j) (C (-R.headD 0) * A v ^ H (R.length+j)) := by
  induction R using List.reverseRec generalizing j with
  | nil => contradiction
  | append_singleton R a ih =>
    simp only [List.mem_append, List.mem_singleton, not_or] at hu
    rw [List.length_append, List.length_singleton, add_assoc, add_comm 1 j] at hj hN ⊢
    rw [← List.append_assoc]
    apply Through.transfer _ (wordGhost_append _ _ _ _)
    by_cases h : R = []
    · subst R
      simp only [List.length_nil, zero_add, List.append_nil] at hj hN ⊢
      have ht := ghost_start_odd v hv hj (N := N) (by omega)
      simpa [List.headD] using ht.sub (odd_term v (Ne.symm hu.2) hj hN)
    · have ht := ih h hu.1 hj hN
      have he := skip_split hv hu.1 (List.length_pos_iff.mpr h) (Ne.symm hu.2)
        (j := j) (by omega) hN
      rw [show (R ++ [a]).headD 0 = R.headD 0 by cases R <;> simp_all [List.headD]]
      simpa only [sub_zero] using ht.sub he

/-- Squaring gains m positions before Frobenius multiplies precision by q. -/
private theorem square_gain {x y : (ZMod 3)[X]} {m r : ℕ}
    (hx : (r : ℕ∞) ≤ x.trailingDegree) (hy : (r : ℕ∞) ≤ y.trailingDegree)
    (he : ∀ i, 3*i < 4*m → x.coeff i = y.coeff i) (s : ℕ)
    (hN : 6*N < (4*m+3*r) * (2*3^s)) :
    ∀ i ≤ N, (x^(2*3^s)).coeff i = (y^(2*3^s)).coeff i := by
  let t := (4*m+2)/3
  have ht : (t : ℕ∞) ≤ (x-y).trailingDegree := by
    apply le_order_iff.mpr
    intro i hi
    rw [coeff_sub, he i (by unfold t at hi; omega), sub_self]
  have hs := order_mul_ge ht (order_add_ge hx hy)
  rw [show (x-y)*(x+y) = x^2-y^2 by ring] at hs
  have h := order_pow_ge hs (3^s)
  rw [sub_pow_char_pow, ← pow_mul, ← pow_mul] at h
  have hl : 4*m+3*r ≤ 3*(t+r) := by unfold t; omega
  have hh := Nat.mul_le_mul_left (3^s) hl
  have hn : N < 3^s*(t+r) := by
    ring_nf at hN hh ⊢
    omega
  intro i hi
  exact sub_eq_zero.mp (by rw [← coeff_sub]; exact le_order_iff.mp h i (hi.trans_lt hn))


theorem square_frobenius_window {x y : (ZMod 3)[X]} {m : ℕ}
    (hx : (m : ℕ∞) ≤ x.trailingDegree) (hy : (m : ℕ∞) ≤ y.trailingDegree)
    (he : ∀ i, 3*i < 4*m → x.coeff i = y.coeff i) (s : ℕ)
    (hN : 6*N < 7*(m * (2*3^s))) :
    ∀ i ≤ N, (x^(2*3^s)).coeff i = (y^(2*3^s)).coeff i := by
  exact square_gain hx hy he s (by rw [show 4*m+3*m = 7*m by omega, mul_assoc]; exact hN)

private theorem tied_split {R : List (ZMod 3)} (hv : activeRun v = []) (hu : 0 ∉ R)
    (hr : R.length%2 = 1) (hj : (j+1)%2 = 1) (hb : b ≠ 0)
    {m : ℕ} (hm : (m : ℕ∞) ≤ (A v).trailingDegree) (hl : 3*m ≤ 4*W v)
    (hN : 4*N < 5*(W v * H (R.length+(j+1))))
    (hg : 6*N < (4*W v+3*m)*H (R.length+(j+1))) :
    Through N (correction (v ++ R) b j) (C b * A v ^ H (R.length+(j+1))) := by
  have ht := (H_split R.length (j+1)).2.mpr (.inr (.inr ⟨hr,hj⟩))
  rw [ht, ← mul_assoc (W v), ← W_run v R hv hu] at hN
  rw [ht, ← mul_assoc, add_mul, mul_assoc 4, mul_assoc 3, ← W_run v R hv hu] at hg
  apply (odd_term (v ++ R) hb hj (N := N) (by omega)).change
  let y := C (-R.headD 0) * A v ^ H R.length
  have hy : (↑(m * H R.length) : ℕ∞) ≤ y.trailingDegree := by
    rw [mul_comm m]
    apply le_order_iff.mpr
    intro i hi
    unfold y
    rw [coeff_C_mul, le_order_iff.mp (order_pow_ge hm _) i hi, mul_zero]
  have hp : ∀ i, 3*i < 4*W (v ++ R) → (A (v ++ R)).coeff i = y.coeff i := by
    intro i hi
    rw [W_run v R hv hu] at hi
    exact (ghost_odd_window hv R (by intro he; simp [he] at hr) hu
      (j := 0) hr hi).head i le_rfl
  have hh : R.headD 0 ≠ 0 := by
    cases R with
    | nil => simp at hr
    | cons a l => simpa [List.headD] using (show a ≠ 0 by intro h; subst a; simp at hu)
  have hs : (-R.headD 0)^H (j+1) = 1 := by
    rw [pow_H]
    exact (show ∀ a : ZMod 3, a ≠ 0 → (-a)^2 = 1 by decide) _ hh
  have he : y^H (j+1) = A v ^ H (R.length+(j+1)) := by
    unfold y
    rw [mul_pow, ← map_pow, hs, map_one, one_mul, ← pow_mul, ht]
  obtain ⟨s,hq⟩ : ∃ s, H (j+1) = 2*3^s :=
    ⟨j/2, by rw [show j+1 = 2*(j/2)+1 by omega, H_odd]⟩
  have hx : (↑(m * H R.length) : ℕ∞) ≤ (A (v ++ R)).trailingDegree := by
    apply le_order_iff.mpr
    intro i hi
    have ht' := Nat.mul_le_mul_right (H R.length) hl
    rw [mul_assoc, mul_assoc, ← W_run v R hv hu] at ht'
    rw [hp i (by omega), le_order_iff.mp hy i hi]
  rw [hq] at hg
  intro i hi
  rw [coeff_C_mul, coeff_C_mul, ← he, hq, square_gain hx hy hp s hg i hi]

/-- The incoming ghost is explicit. This also covers unfinished even totals. -/
theorem ghost_even_window_gain (hv : activeRun v = []) (R : List (ZMod 3))
    (hr : R ≠ []) (hu : 0 ∉ R) (hj : (R.length+j)%2 = 0)
    {m : ℕ} (hm : (m : ℕ∞) ≤ (A v).trailingDegree) (hl : 3*m ≤ 4*W v)
    (hN : 4*N < 5*(W v * H (R.length+j)))
    (hg : 6*N < (4*W v+3*m)*H (R.length+j)) {E : (ZMod 3)[X]}
    (he : Through N (wordGhost v (R.length+j)) E) :
    Through N (wordGhost (v ++ R) j)
      (E + C (R.headD 0 - evenSum R) * A v ^ H (R.length+j)) := by
  induction R using List.reverseRec generalizing j with
  | nil => contradiction
  | append_singleton R a ih =>
    simp only [List.mem_append, List.mem_singleton, not_or] at hu
    rw [List.length_append, List.length_singleton, add_assoc, add_comm 1 j] at hj hN hg he ⊢
    rw [← List.append_assoc, evenSum_append]
    apply Through.transfer _ (wordGhost_append _ _ _ _)
    by_cases h : R = []
    · subst R
      simp only [List.length_nil, zero_add, List.append_nil] at hj hN hg he ⊢
      simpa [List.headD, evenSum, sub_eq_add_neg] using he.sub (even_term v (Ne.symm hu.2) hj hN)
    · have ht := ih h hu.1 hj hN hg he
      rw [show (R ++ [a]).headD 0 = R.headD 0 by cases R <;> simp_all [List.headD]]
      split
      · rename_i hrOdd
        have hh := ht.sub (tied_split hv hu.1 hrOdd (j := j) (by omega) (Ne.symm hu.2) hm hl hN hg)
        rw [show R.headD 0 - (evenSum R + a) = R.headD 0 - evenSum R - a by abel,
          map_sub, sub_mul, ← add_sub_assoc]
        exact hh
      · have hh := skip_split hv hu.1 (List.length_pos_iff.mpr h) (Ne.symm hu.2)
          (j := j) (N := N) (by omega) (by omega)
        simpa only [add_zero, sub_zero] using ht.sub hh

/-- The incoming ghost is explicit. This also covers unfinished even totals. -/
theorem ghost_even_window (hv : activeRun v = []) (R : List (ZMod 3))
    (hr : R ≠ []) (hu : 0 ∉ R) (hj : (R.length+j)%2 = 0)
    (hN : 6*N < 7*(W v * H (R.length+j))) {E : (ZMod 3)[X]}
    (he : Through N (wordGhost v (R.length+j)) E) :
    Through N (wordGhost (v ++ R) j)
      (E + C (R.headD 0 - evenSum R) * A v ^ H (R.length+j)) := by
  apply ghost_even_window_gain hv R hr hu hj (run_law v).1 (by omega) (by omega) _ he
  rw [show 4*W v+3*W v = 7*W v by omega, mul_assoc]
  exact hN

theorem A_run_window (hv : activeRun v = []) (R : List (ZMod 3))
    (hr : R ≠ []) (hu : 0 ∉ R) (hN : 6*N < 7*(W v * H R.length))
    {E : (ZMod 3)[X]} (he : Through N (wordGhost v R.length) E)
    (ho : R.length%2 = 1 → E = 0) :
    ∀ i ≤ N, (A (v ++ R)).coeff i = (E + C (mu R) * A v ^ H R.length).coeff i := by
  rw [mu]
  split
  · rename_i h
    rw [ho h, zero_add]
    exact (ghost_odd_window hv R hr hu (j := 0) h (N := N) (by rw [add_zero]; omega)).head
  · exact (ghost_even_window hv R hr hu (j := 0) (by omega) hN he).head

end WittCarryAtlas.Ternary
