import WittCarryAtlas.Binary.CubicRows

/-! # Exact classification of the first three binary orders -/
noncomputable section

open Polynomial WittVector
namespace WittCarryAtlas.Binary

open Witt


variable (w : List (ZMod 2))

theorem order_test (k : ℕ) (hk : k ≤ 3) :
    d w = k ↔ (∀ i : Fin 4, i.val < k → (jet (state w) i : ZMod 2) = 0) ∧
      (jet (state w) k : ZMod 2) ≠ 0 := by
  rw [d_eq_iff,hasOrder_iff,cubic_coeff w k hk]
  apply and_congr_left'
  constructor
  · intro h i hi; rw [← cubic_coeff w i (by omega)]; exact h _ hi
  · intro h i hi
    rw [cubic_coeff w i (by omega)]
    exact h ⟨i,by omega⟩ hi

theorem order_one_state : d w = 1 ↔ state w = 0 ∨ state w = 1 := by
  rw [← Nat.cast_one (R := ℕ∞),order_test w 1 (by decide)]
  generalize state w = s
  revert s
  decide +kernel

theorem order_two_state : d w = 2 ↔ state w = 4 ∨ state w = 5 := by
  rw [← Nat.cast_ofNat (R := ℕ∞) (n := 2),order_test w 2 (by decide)]
  generalize state w = s
  revert s
  decide +kernel

theorem order_three_state : d w = 3 ↔ state w = 2 := by
  rw [← Nat.cast_ofNat (R := ℕ∞) (n := 3),order_test w 3 (by decide)]
  generalize state w = s
  revert s
  decide +kernel

theorem empty_state : state w = 0 ↔ w = [] := by
  induction w using List.reverseRec with
  | nil => simp [state]
  | append_singleton u b _ =>
    rw [state_append]
    simp only [List.append_eq_nil_iff,List.cons_ne_nil,and_false,iff_false]
    exact (by decide : ∀ s : Fin 7, ∀ t : Bool, step s t ≠ 0) _ _

theorem order_one : d w = 1 ↔ nonzeroDigits w = 0 := by
  rw [order_one_state]
  induction w using List.reverseRec with
  | nil => simp [state,nonzeroDigits]
  | append_singleton u b ih =>
    have ht : ∀ s : Fin 7, ∀ t : Bool, step s t = 0 ∨ step s t = 1 ↔
        (s = 0 ∨ s = 1) ∧ t = false := by decide
    rw [state_append,ht,ih,digits_snoc]
    rcases bit b with rfl|rfl <;> simp

theorem order_three : d w = 3 ↔ w = [1] := by
  rw [order_three_state]
  induction w using List.reverseRec with
  | nil => decide
  | append_singleton u b _ =>
    have ht : ∀ s : Fin 7, ∀ t : Bool, step s t = 2 ↔ s = 0 ∧ t = true := by decide
    rw [state_append,ht,empty_state,decide_eq_true_eq]
    constructor
    · rintro ⟨rfl,rfl⟩; rfl
    · intro he
      have hl := congrArg List.length he
      simp at hl
      subst u
      simpa using he

theorem full_order_three (v : DigitWord 2) :
    (readWord v).trailingDegree = 3 ↔ v.1 = 1 ∧ v.2.1 = [1] := by
  rcases v with ⟨a,u,b⟩
  rcases bit a with rfl|rfl
  · rw [readWord_silent (by rfl),trailingDegree_zero]
    simp
  · rw [full_active]
    simpa only [true_and,eq_self] using order_three u

theorem no_three (hn : 2 ≤ w.length) : d w ≠ 3 := by
  intro h
  rw [(order_three w).mp h] at hn
  simp at hn

theorem three_drops : d (p := 2) [1] = 3 ∧ d (p := 2) [1,0] = 2 ∧ d (p := 2) [1,1] = 2 := by
  rw [order_three,order_two_state,order_two_state]
  decide +kernel

end WittCarryAtlas.Binary
