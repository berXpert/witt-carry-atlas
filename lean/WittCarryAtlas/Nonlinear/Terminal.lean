import WittCarryAtlas.Cycle16.Maximal

/-! Stripping final ternary exponent two, including the linear exception. -/

noncomputable section
open Polynomial
namespace WittCarryAtlas.Independence

open Ternary Geometry.Reconstruction
variable {n : ℕ}

def extend (a : Digits 3 n) (b : ZMod 3) : Digits 3 (n+1) :=
  Fin.snoc a b

def factor (a w : ZMod 3) : ZMod 3 :=
  if a = 0 then (if w = 0 then 1 else 0) else -(w ^ (3-1-a.val))

def pureWeight (a w : Digits 3 n) : ZMod 3 := ∏ i, factor (a i) (w i)

def raw (a : Digits 3 n) : (ZMod 3)[X] :=
  ∑ w : Digits 3 n, pureWeight a w • row w

def Good (a : Digits 3 n) : Prop :=
  (transformed a).coeff (top a) ≠ 0 ∧
    ∀ k : ℕ, top a < k → (transformed a).coeff k = 0

theorem raw_eq (a : Digits 3 n) (ha : ¬ ∃ i, a = unitDigit i) :
    raw a = transformed a := by
  simp only [raw, transformed, weight, if_neg ha, pureWeight, factor]

theorem row_extend (w : Digits 3 n) (b : ZMod 3) :
    row (extend w b) = Witt.U (List.ofFn w ++ [b]) := by
  rw [row, List.ofFn_succ']
  simp [extend, List.concat_eq_append]

theorem raw_extend (a : Digits 3 n) (b : ZMod 3) :
    raw (extend a b) = ∑ w : Digits 3 n, pureWeight a w •
      (∑ x : ZMod 3, factor b x • Witt.U (List.ofFn w ++ [x])) := by
  rw [raw, ← (Fin.snocEquiv (fun _ : Fin (n+1) => ZMod 3)).sum_comp,
      Fintype.sum_prod_type, Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro w _
  rw [Finset.smul_sum]
  apply Finset.sum_congr rfl
  intro x _
  change pureWeight (extend a b) (extend w x) • row (extend w x) = _
  rw [row_extend, ← mul_smul]
  simp [pureWeight, Fin.prod_univ_castSucc, extend]

theorem strip_two (a : Digits 3 n) : raw (extend a (-1)) = -raw a := by
  have h : (Finset.univ : Finset (ZMod 3)) = {0,1,-1} := by decide
  rw [raw_extend, raw, ← Finset.sum_neg_distrib]
  apply Finset.sum_congr rfl
  intro w _
  have hf (x : ZMod 3) : factor (-1) x = -1 := by
    simp [factor, show (-1 : ZMod 3).val = 2 by decide]
  rw [h, Finset.sum_insert (by decide), Finset.sum_insert (by decide), Finset.sum_singleton, ← add_assoc]
  simp only [hf, neg_smul, one_smul, ← neg_add, sum_three_children, smul_neg, row]

theorem two_nonunit (a : Digits 3 n) :
    ¬ ∃ i, extend a (-1) = unitDigit i := by
  rintro ⟨i,h⟩
  have e := congrFun h (Fin.last n)
  simp only [extend, Fin.snoc_last, unitDigit] at e
  split at e <;> revert e <;> decide

theorem two_top (a : Digits 3 n) : top (extend a (-1)) = top a := by
  have h : extend a (-1) ≠ 0 := by
    intro h
    have e := congrFun h (Fin.last n)
    simp [extend] at e
  rw [top, top, loss, if_neg h]
  simp only [extend, Fin.snoc_castSucc, Fin.snoc_last, show (-1 : ZMod 3).val = 2 by decide]
  rw [show (fun i => a i) = a from rfl]
  rw [pow_succ 3 (n+1)]
  have hpow := Nat.one_lt_pow (show n+1 ≠ 0 by omega) (show 1 < 3 by decide)
  omega


theorem pure_unit (i : Fin n) (w : Digits 3 n) :
    pureWeight (unitDigit i) w =
      (if w = -unitDigit i then 1 else 0) - (if w = unitDigit i then 1 else 0) := by
  by_cases h : ∀ j, j ≠ i → w j = 0
  · have he : w = unitDigit i ↔ w i = 1 := by
      constructor
      · rintro rfl; simp [unitDigit]
      · intro hv; funext j; by_cases hj : j = i
        · simp [unitDigit, hj, hv]
        · simp [unitDigit, hj, h j hj]
    have hm : w = -unitDigit i ↔ w i = -1 := by
      constructor
      · rintro rfl; simp [unitDigit]
      · intro hv; funext j; by_cases hj : j = i
        · simp [unitDigit, hj, hv]
        · simp [unitDigit, hj, h j hj]
    rw [pureWeight, Finset.prod_eq_single i]
    · simp only [unitDigit, if_true] at he hm ⊢
      rw [if_congr hm rfl rfl, if_congr he rfl rfl]
      exact (by decide : ∀ x : ZMod 3, factor 1 x =
        (if x = -1 then 1 else 0) - (if x = 1 then 1 else 0)) (w i)
    · intro j _ hj
      simp [unitDigit, factor, hj, h j hj]
    · simp
  · push Not at h
    obtain ⟨j, hji, hw⟩ := h
    have hn : w ≠ -unitDigit i := by
      intro h; apply hw; simp [h, unitDigit, hji]
    have hp : w ≠ unitDigit i := by
      intro h; apply hw; simp [h, unitDigit, hji]
    rw [if_neg hn, if_neg hp, sub_zero, pureWeight]
    apply Finset.prod_eq_zero (Finset.mem_univ j)
    simp [unitDigit, factor, hji, hw]

theorem raw_unit_top (i : Fin n) :
    (raw (unitDigit i)).coeff (top (unitDigit (p := 3) i)) ≠ 0 ∧
    ∀ k : ℕ, top (unitDigit (p := 3) i) < k →
      (raw (unitDigit i)).coeff k = 0 := by
  let a := List.ofFn (-unitDigit (p := 3) i)
  let b := List.ofFn (unitDigit (p := 3) i)
  have hl : a.length = b.length := by simp [a, b]
  have hi : i.val < a.length := by simp [a]
  have hpre (j : ℕ) (hj : j < i.val) : a[j]? = b[j]? := by
    rw [List.getElem?_eq_getElem (show j < a.length by omega),
      List.getElem?_eq_getElem (show j < b.length by omega)]
    simp [a, b, unitDigit, Fin.ext_iff, hj.ne]
  have hne : a[i.val] ≠ b[i.val]'(by omega) := by
    simpa [a, b, unitDigit] using (by decide : (-1 : ZMod 3) ≠ 1)
  obtain ⟨hd, _, hn⟩ := first_difference hl hi hpre hne
  have he : raw (unitDigit i) = Witt.A a - Witt.A b := by
    simp only [raw, pure_unit, sub_smul, Finset.sum_sub_distrib]
    simp [ite_smul, a, b, row, Witt.A]
  rw [he, top, unit_loss, ← Nat.sub_sub]
  rw [D, show a.length = n by simp [a], Nat.add_sub_add_right] at hd
  rw [← hd]
  exact ⟨leadingCoeff_ne_zero.mpr hn, fun _ h => coeff_eq_zero_of_natDegree_lt h⟩

theorem good_extend_two (a : Digits 3 n) (ha : Good a) : Good (extend a (-1)) := by
  have h : (raw a).coeff (top a) ≠ 0 ∧
      ∀ k : ℕ, top a < k → (raw a).coeff k = 0 := by
    by_cases hu : ∃ i, a = unitDigit i
    · obtain ⟨i, rfl⟩ := hu
      exact raw_unit_top i
    · rw [raw_eq a hu]
      exact ha
  rw [Good, ← raw_eq _ (two_nonunit a), strip_two, two_top]
  simp only [coeff_neg, ne_eq, neg_eq_zero]
  exact h


/-- It suffices to handle nonlinear exponent vectors with terminal zero
or one, uniformly through the requested length. -/
theorem ternary_of_zero_one (N : ℕ)
    (H : ∀ m, m < N → ∀ a : Digits 3 m, ∀ b : ZMod 3, (b = 0 ∨ b = 1) →
      extend a b ≠ 0 → (∀ i, extend a b ≠ unitDigit i) → Good (extend a b)) :
    LinearIndependent (ZMod 3) (row (p := 3) (n := N)) := by
  have aux (k : ℕ) (hk : k ≤ N) (w : Digits 3 k) : Good w := by
    induction k with
    | zero =>
      have hz : w = 0 := by funext i; exact Fin.elim0 i
      rw [hz]
      exact zero_top
    | succ k ih =>
      refine Fin.snocCases (motive := fun w : Digits 3 (k+1) => Good w) ?_ w
      intro a b
      change Good (extend a b)
      by_cases hz : extend a b = 0
      · rw [hz]; exact zero_top
      by_cases hu : ∃ i, extend a b = unitDigit i
      · obtain ⟨i,hi⟩ := hu
        rw [hi]; exact unit_top i
      by_cases hb : b = -1
      · rw [hb]; exact good_extend_two a (ih (by omega) a)
      have hc : ∀ x : ZMod 3, x ≠ -1 → x = 0 ∨ x = 1 := by decide
      exact H k hk a b (hc b hb) hz (fun i h => hu ⟨i,h⟩)
  exact universal_of_topTerms (aux N le_rfl)

end WittCarryAtlas.Independence
