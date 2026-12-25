import WittCarryAtlas.Nonlinear.Terminal

/-! Final exponent one converts to the digit transform of squared rows. -/

noncomputable section
open Polynomial
namespace WittCarryAtlas.Independence

open Ternary
variable {n : ℕ}

theorem strip_one (a : Digits 3 n) :
    raw (extend a 1) = - ∑ w : Digits 3 n, pureWeight a w • (row w)^2 := by
  have h : (Finset.univ : Finset (ZMod 3)) = {0,1,-1} := by decide
  rw [raw_extend, ← Finset.sum_neg_distrib]
  apply Finset.sum_congr rfl
  intro w _
  rw [h, Finset.sum_insert (by decide), Finset.sum_insert (by decide), Finset.sum_singleton,
      show factor 1 0 = 0 by decide, show factor 1 1 = -1 by decide,
      show factor 1 (-1) = 1 by decide, zero_smul, neg_smul, one_smul, one_smul, zero_add,
      U_append_sign _ (b := 1) (Or.inl rfl), U_append_sign _ (b := -1) (Or.inr rfl),
      map_neg, map_one, ← smul_neg]
  congr 1
  have h3 : (3 : (ZMod 3)[X]) = 0 := by exact_mod_cast (CharP.cast_eq_zero ((ZMod 3)[X]) 3)
  unfold row Witt.A
  linear_combination Witt.U (List.ofFn w) ^ 2 * h3

theorem one_top (a : Digits 3 n) : top (extend a 1) = top a + (3^(n+1)-1) := by
  have h : extend a 1 ≠ 0 := by
    intro h
    have e := congrFun h (Fin.last n)
    simp [extend] at e
  rw [top, top, loss, if_neg h]
  simp only [extend, Fin.snoc_castSucc, Fin.snoc_last, ZMod.val_one]
  rw [show (fun i => a i) = a from rfl, pow_succ 3 (n+1)]
  have hpow := Nat.one_lt_pow (show n+1 ≠ 0 by omega) (show 1 < 3 by decide)
  have hu := (loss_bounds a).2
  omega

private theorem sum_degree (x y : Digits 3 n) :
    (row x + row y).natDegree = 3^(n+1)-1 ∧ row x + row y ≠ 0 := by
  have hv (w : Digits 3 n) : (row w).natDegree = 3^(n+1)-1 ∧
      (row w).coeff (3^(n+1)-1) = -1 := by
    obtain ⟨hd,hc⟩ := Witt.A_top (List.ofFn w)
    rw [List.length_ofFn] at hd
    exact ⟨hd, by rw [← hd]; exact hc⟩
  have hc : (row x + row y).coeff (3^(n+1)-1) ≠ 0 := by
    rw [coeff_add, (hv x).2, (hv y).2]
    decide
  have hu := natDegree_add_le (row x) (row y)
  rw [(hv x).1, (hv y).1, max_self] at hu
  exact ⟨natDegree_eq_of_le_of_coeff_ne_zero hu hc, fun e => hc (by rw [e, coeff_zero])⟩

theorem unit_one_good (i : Fin n) : Good (extend (unitDigit i) 1) := by
  let u := unitDigit (p := 3) i
  have hu : ¬ ∃ j, extend u 1 = unitDigit j := by
    rintro ⟨j,h⟩
    have e := congrFun h (Fin.last n)
    have hi := congrFun h (Fin.castSucc i)
    simp only [extend, Fin.snoc_last, Fin.snoc_castSucc, u, unitDigit, if_true] at e hi
    by_cases hj : Fin.last n = j
    · rw [← hj, if_neg (Fin.castSucc_ne_last i)] at hi
      exact one_ne_zero hi
    · rw [if_neg hj] at e
      exact one_ne_zero e
  have he : raw (extend u 1) = -(raw u * (row (-u) + row u)) := by
    rw [strip_one]
    unfold u
    simp only [raw, pure_unit, sub_smul, Finset.sum_sub_distrib]
    simp [ite_smul]
    ring
  obtain ⟨hc, hk⟩ := raw_unit_top i
  have hn : raw u ≠ 0 := fun e => hc (by change (raw u).coeff _ = 0; rw [e, coeff_zero])
  have hd : (raw u).natDegree = top u :=
    natDegree_eq_of_le_of_coeff_ne_zero (natDegree_le_iff_coeff_eq_zero.mpr hk) hc
  obtain ⟨hs, hne⟩ := sum_degree (-u) u
  have heq : top (extend u 1) = (raw (extend u 1)).natDegree := by
    rw [one_top, he, natDegree_neg, natDegree_mul hn hne, hd, hs]
  change Good (extend u 1)
  rw [Good, ← raw_eq _ hu, heq]
  refine ⟨leadingCoeff_ne_zero.mpr ?_, fun _ h => coeff_eq_zero_of_natDegree_lt h⟩
  rw [he]
  exact neg_ne_zero.mpr (mul_ne_zero hn hne)

/-- The remaining two local families have nonlinear prefixes. -/
theorem ternary_of_nonlinear_prefix (N : ℕ)
    (H : ∀ m, m < N → ∀ a : Digits 3 m, a ≠ 0 → (∀ i, a ≠ unitDigit i) →
      Good (extend a 0) ∧ Good (extend a 1)) :
    LinearIndependent (ZMod 3) (row (p := 3) (n := N)) := by
  apply ternary_of_zero_one
  intro m hm a b hb hz hu
  by_cases ha : a = 0
  · subst a
    rcases hb with rfl | rfl
    · exfalso
      apply hz
      funext i
      refine Fin.lastCases ?_ (fun j => ?_) i <;> simp [extend]
    · exfalso
      apply hu (Fin.last m)
      funext i
      refine Fin.lastCases ?_ (fun j => ?_) i <;> simp [extend, unitDigit]
  by_cases hs : ∃ j, a = unitDigit j
  · obtain ⟨j, rfl⟩ := hs
    rcases hb with rfl | rfl
    · exfalso
      apply hu j.castSucc
      funext i
      refine Fin.lastCases ?_ (fun k => ?_) i
      · simp [extend, unitDigit, Fin.ext_iff, j.isLt.ne']
      · simp [extend, unitDigit]
    · exact unit_one_good j
  have he := H m hm a ha (fun i h => hs ⟨i,h⟩)
  rcases hb with rfl | rfl
  · exact he.1
  · exact he.2

end WittCarryAtlas.Independence
