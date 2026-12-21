import WittCarryAtlas.Binary.SmallOrders

/-! # Binary populations at arbitrary lengths -/
noncomputable section

open Polynomial WittVector
namespace WittCarryAtlas.Binary

open Witt

open Finset

theorem split_sum (f : List (ZMod 2) → ℕ) (n : ℕ) :
    ∑ w ∈ interiors 2 (n+1), f w =
    ∑ w ∈ interiors 2 n, (f (w++[0]) + f (w++[1])) := by
  have he : (univ : Finset (ZMod 2)) = {0,1} := by
    ext a; simp [bit a]
  rw [sum_interiors]
  simp [he]

theorem first_count (n : ℕ) :
    (∑ w ∈ interiors 2 n, if d w = 1 then 1 else 0) = 1 := by
  simp only [order_one]
  simpa using support_count 2 n 0

/-- Exactly one word at each positive length ends at the first unit. -/
theorem first_unit_count (n : ℕ) :
    (∑ w ∈ interiors 2 (n+1), if state w = 2 ∨ state w = 3 then 1 else 0) = 1 := by
  rw [split_sum]
  refine Eq.trans ?_ (first_count n)
  apply sum_congr rfl
  intro w _
  simp only [state_append,order_one_state]
  generalize state w = s
  revert s
  decide +kernel

theorem second_count (n : ℕ) :
    (∑ w ∈ interiors 2 n, if d w = 2 then 1 else 0) = 2*(n-1) := by
  induction n with
  | zero =>
    simp only [interiors,sum_singleton,order_two_state]
    decide
  | succ n ih =>
    have he (w : List (ZMod 2)) :
        (if d (w++[0]) = 2 then 1 else 0) + (if d (w++[1]) = 2 then 1 else 0) =
        (if d w = 2 then 1 else 0) + 2*(if state w = 2 ∨ state w = 3 then 1 else 0) := by
      simp only [order_two_state,state_append]
      generalize state w = s
      revert s
      decide +kernel
    rw [split_sum]
    simp only [he,sum_add_distrib,← mul_sum,ih]
    cases n with
    | zero => rw [interiors,sum_singleton]; decide
    | succ n => rw [first_unit_count]; omega

theorem third_count (n : ℕ) :
    (∑ w ∈ interiors 2 n, if d w = 3 then 1 else 0) = if n = 1 then 1 else 0 := by
  simp [order_three,mem_interiors,eq_comm (a := n)]

theorem full_count (n k : ℕ) :
    ((digitWords 2 n).filter fun v => (readWord v).trailingDegree = k).card =
      (∑ w ∈ interiors 2 n, if d w = k then 1 else 0)*2 := by
  have he (v : DigitWord 2) : (readWord v).trailingDegree = k ↔ v.1 ≠ 0 ∧ d v.2.1 = k := by
    rcases v with ⟨a,u,b⟩
    rcases bit a with rfl|rfl
    · rw [readWord_silent (by rfl),trailingDegree_zero]
      exact iff_of_false (fun h => ENat.coe_ne_top k h.symm) (fun h => h.1 rfl)
    · rw [full_active]
      simp [d]
  rw [active_population n _ (fun w => d w = k) he]
  simp

theorem small_populations (n : ℕ) :
    ((digitWords 2 n).filter fun v => (readWord v).trailingDegree = 1).card = 2 ∧
    ((digitWords 2 n).filter fun v => (readWord v).trailingDegree = 2).card = 4*(n-1) ∧
    ((digitWords 2 n).filter fun v => (readWord v).trailingDegree = 3).card =
      if n = 1 then 2 else 0 := by
  have h₁ := full_count n 1
  have h₂ := full_count n 2
  have h₃ := full_count n 3
  norm_num only [Nat.cast_ofNat,Nat.cast_one,first_count,second_count,third_count] at h₁ h₂ h₃
  rw [h₁,h₂,h₃]
  split <;> omega

theorem silent_count (n : ℕ) :
    ((digitWords 2 n).filter fun v => readWord v = 0).card = 2^(n+1) := by
  rw [show ((digitWords 2 n).filter fun v => readWord v = 0).card =
    ∑ v ∈ digitWords 2 n, if readWord v = 0 then 1 else 0 by simp,digitWords,sum_product]
  simp only [sum_product,full_silent_iff]
  rw [sum_eq_single_of_mem (0 : ZMod 2) (mem_univ _)]
  · simp [interiors_card,ZMod.card,pow_succ]
  · intro a _ ha; simp [ha]

/-- Rises and unchanged orders balance even after arbitrary selection of parents. -/
theorem balanced (parents : Finset (List (ZMod 2))) :
    ((parents ×ˢ (univ : Finset (ZMod 2))).filter
      fun v => d (v.1++[v.2]) = d v.1).card =
    ((parents ×ˢ (univ : Finset (ZMod 2))).filter
      fun v => d v.1 < d (v.1++[v.2])).card := by
  have he : (univ : Finset (ZMod 2)) = {0,1} := by
    ext a; simp [bit a]
  have count (s : Finset (List (ZMod 2) × ZMod 2)) (P : List (ZMod 2) × ZMod 2 → Prop)
      [DecidablePred P] : (s.filter P).card = ∑ x ∈ s, if P x then 1 else 0 := by simp
  rw [count,count,sum_product,sum_product,he]
  apply sum_congr rfl
  intro w _
  rw [sum_insert (by simp),sum_singleton,sum_insert (by simp),sum_singleton]
  rcases branch_orders w with ⟨h₀,h₁,h⟩|⟨h₀,h₁⟩|⟨h₁,h₀⟩
  · simp [h₀,h₁,h.ne,not_lt_of_ge h.le]
  · simp [h₀,h₁,h₁.ne']
  · simp [h₀,h₁,h₀.ne']

theorem first_unit_iff (w : List (ZMod 2)) :
    state w = 2 ∨ state w = 3 ↔
      ∃ u : List (ZMod 2), nonzeroDigits u = 0 ∧ w = u++[1] := by
  have he : ∀ s : Fin 7, ∀ t : Bool, step s t = 2 ∨ step s t = 3 ↔
      (s = 0 ∨ s = 1) ∧ t = true := by decide
  constructor
  · induction w using List.reverseRec with
    | nil => intro h; exact False.elim ((by decide : ¬(state [] = 2 ∨ state [] = 3)) h)
    | append_singleton u b _ =>
      rw [state_append,he,decide_eq_true_eq,← order_one_state,order_one]
      rintro ⟨hu,rfl⟩
      exact ⟨u,hu,rfl⟩
  · rintro ⟨u,hu,rfl⟩
    rw [state_append,he,← order_one_state,order_one]
    exact ⟨hu,by decide⟩

theorem order_two_append (w : List (ZMod 2)) (b : ZMod 2) :
    d (w++[b]) = 2 ↔ (state w = 2 ∨ state w = 3) ∨ (d w = 2 ∧ b = 0) := by
  rw [order_two_state,order_two_state,state_append]
  generalize state w = s
  rcases bit b with rfl|rfl <;> revert s <;> decide

/-- The first one must have a successor. Every digit after that successor is zero. -/
theorem order_two (w : List (ZMod 2)) :
    d w = 2 ↔ ∃ (u : List (ZMod 2)) (b : ZMod 2) (n : ℕ),
      nonzeroDigits u = 0 ∧ w = (u++[1])++[b]++List.replicate n 0 := by
  constructor
  · induction w using List.reverseRec with
    | nil => rw [order_two_state]; intro h; exact False.elim ((by decide : ¬(state [] = 4 ∨ state [] = 5)) h)
    | append_singleton w b ih =>
      rw [order_two_append,first_unit_iff]
      rintro (⟨u,hu,rfl⟩|⟨hw,rfl⟩)
      · exact ⟨u,b,0,hu,by simp⟩
      · obtain ⟨u,c,n,hu,rfl⟩ := ih hw
        exact ⟨u,c,n+1,hu,by rw [List.replicate_succ',List.append_assoc]⟩
  · rintro ⟨u,b,n,hu,rfl⟩
    induction n with
    | zero =>
      rw [List.replicate_zero,List.append_nil,order_two_append,first_unit_iff]
      exact .inl ⟨u,hu,rfl⟩
    | succ n ih =>
      rw [List.replicate_succ',← List.append_assoc,order_two_append]
      exact .inr ⟨ih,rfl⟩

theorem high_state (w : List (ZMod 2)) :
    3 < d w ↔ state w = 3 ∨ state w = 6 := by
  have ht : 3 < d w ↔ ∀ i : Fin 4, (jet (state w) i : ZMod 2) = 0 := by
    rw [d,← Nat.cast_ofNat (R := ℕ∞) (n := 3),lt_order_iff]
    constructor
    · intro h i
      rw [← cubic_coeff w i (by omega)]
      exact h _ (Nat.le_of_lt_succ i.isLt)
    · intro h i hi
      rw [cubic_coeff w i hi]
      exact h ⟨i,Nat.lt_succ_of_le hi⟩
  rw [ht]
  generalize state w = s
  revert s
  decide +kernel

/-- A high parent either drops immediately to two on both branches,
or stays above three on every continuation. -/
theorem high_dichotomy (w : List (ZMod 2)) (hw : 3 < d w) :
    ((∃ u : List (ZMod 2), nonzeroDigits u = 0 ∧ w = u++[1]) ∧
      ∀ b : ZMod 2, d (w++[b]) = 2) ∨
    (∀ v : List (ZMod 2), 3 < d (w++v)) := by
  rcases (high_state w).mp hw with h|h
  · have he : state w = 2 ∨ state w = 3 := .inr h
    exact .inl ⟨(first_unit_iff w).mp he,fun b => (order_two_append w b).mpr (.inl he)⟩
  · right
    intro v
    apply (high_state _).mpr
    right
    induction v using List.reverseRec with
    | nil => simpa using h
    | append_singleton v b ih =>
      rw [← List.append_assoc,state_append,ih]
      exact (by decide : ∀ t : Bool, step 6 t = 6) _

end WittCarryAtlas.Binary
