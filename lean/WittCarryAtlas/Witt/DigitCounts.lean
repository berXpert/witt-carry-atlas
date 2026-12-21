import WittCarryAtlas.Witt.DoublingLaw
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma

/-! # Counting interior words by support size and first coefficient -/
noncomputable section
open Polynomial WittVector
namespace WittCarryAtlas.Witt

variable {p : ℕ} [hp : Fact p.Prime] {k r j n m : ℕ}

open Finset
variable {a b z : ZMod p}

def interiors (p : ℕ) [Fact p.Prime] : ℕ → Finset (List (ZMod p))
  | 0 => {[]}
  | n+1 => (interiors p n ×ˢ univ).image fun t : List (ZMod p) × ZMod p => t.1 ++ [t.2]

theorem mem_interiors {w : List (ZMod p)} : w ∈ interiors p n ↔ w.length = n := by
  induction n generalizing w with
  | zero => simp [interiors]
  | succ n ih =>
    simp only [interiors,mem_image,mem_product,mem_univ,and_true,Prod.exists,ih]
    constructor
    · rintro ⟨u,b,hu,rfl⟩; simp [hu]
    · intro hw
      obtain ⟨u,b,rfl⟩ := (List.eq_nil_or_concat w).resolve_left (by rintro rfl; simp at hw)
      exact ⟨u,b,by simpa using hw,List.concat_eq_append.symm⟩

theorem sum_interiors (f : List (ZMod p) → ℕ) (n : ℕ) :
    ∑ w ∈ interiors p (n+1), f w =
      ∑ w ∈ interiors p n, ∑ b : ZMod p, f (w++[b]) := by
  rw [interiors,sum_image,sum_product]
  rintro ⟨u,b⟩ _ ⟨v,c⟩ _ h
  obtain ⟨rfl,he⟩ := List.append_inj' (show u++[b] = v++[c] from h) rfl
  simp only [List.cons.injEq] at he
  rw [he.1]

theorem interiors_card (p : ℕ) [Fact p.Prime] (n : ℕ) : (interiors p n).card = p^n := by
  induction n with
  | zero => simp [interiors]
  | succ n ih =>
    simpa [ih,pow_succ,ZMod.card] using sum_interiors (p := p) (fun _ => 1) n

theorem sum_zero_units (a b : ℕ) :
    ∑ i : ZMod p, (if i = 0 then a else b) = a+(p-1)*b := by
  rw [← add_sum_erase _ _ (mem_univ 0)]
  simp only [ite_true]
  rw [sum_congr rfl (g := fun _ => b) (fun i hi => if_neg (mem_erase.mp hi).1)]
  simp [card_erase_of_mem,ZMod.card]

theorem support_count (p : ℕ) [Fact p.Prime] (n k : ℕ) :
    (∑ w ∈ interiors p n, if nonzeroDigits w = k then 1 else 0) =
      n.choose k * (p-1)^k := by
  induction n generalizing k with
  | zero => cases k <;> rw [interiors,sum_singleton] <;> simp [nonzeroDigits]
  | succ n ih =>
    rw [sum_interiors]
    have step (w : List (ZMod p)) :
        (∑ b : ZMod p, if nonzeroDigits (w++[b]) = k then 1 else 0) =
        (if nonzeroDigits w = k then 1 else 0) +
        (p-1)*(if nonzeroDigits w + 1 = k then 1 else 0) := by
      rw [← sum_zero_units (p := p)]
      apply sum_congr rfl
      intro b _
      rw [digits_snoc]; split <;> simp
    simp only [step,sum_add_distrib,← mul_sum,ih]
    cases k with
    | zero => simp
    | succ k =>
      simp only [Nat.succ.injEq,ih,Nat.choose_succ_succ,pow_succ]
      ring

theorem nextLow_iff (h : 5 ≤ p) (hb : b ≠ 0) (hz : z ≠ 0) (a : ZMod p) :
    nextLow a b = z ↔ b = a^2/(2*z) := by
  rw [nextLow,if_neg hb,div_eq_iff (mul_ne_zero (two_unit h) hb),
    eq_div_iff (mul_ne_zero (two_unit h) hz),eq_comm (a := a^2)]
  rw [show z*(2*b) = b*(2*z) by ring]

theorem firstValue_step_count (h : 5 ≤ p) (hz : z ≠ 0) (w : List (ZMod p)) (k : ℕ) :
    (∑ b : ZMod p, if nonzeroDigits (w++[b]) = k+1 ∧ firstValue (w++[b]) = z then 1 else 0) =
      (if nonzeroDigits w = k+1 ∧ firstValue w = z then 1 else 0) +
      (if nonzeroDigits w = k then 1 else 0) := by
  let t := firstValue w ^ 2 / (2*z)
  have ht : t ≠ 0 := div_ne_zero (pow_ne_zero _ (firstValue_ne h w)) (mul_ne_zero (two_unit h) hz)
  rw [← add_sum_erase _ _ (mem_univ 0)]
  congr 1
  · simp [digits_snoc,firstValue_snoc,nextLow]
  · rw [sum_eq_single_of_mem t (mem_erase.mpr ⟨ht,mem_univ _⟩)]
    · simp [digits_snoc,firstValue_snoc,ht,nextLow_iff h ht hz,show firstValue w^2/(2*z) = t by rfl]
    · intro b hb hbt
      have h₀ := (mem_erase.mp hb).1
      exact if_neg (fun e => hbt ((nextLow_iff h h₀ hz _).mp (by rw [← firstValue_snoc]; exact e.2)))

theorem firstValue_count (h : 5 ≤ p) (hz : z ≠ 0) (n k : ℕ) :
    (∑ w ∈ interiors p n, if nonzeroDigits w = k+1 ∧ firstValue w = z then 1 else 0) =
    n.choose (k+1) * (p-1)^k := by
  induction n with
  | zero => simp [interiors,nonzeroDigits]
  | succ n ih =>
    rw [sum_interiors]
    simp only [firstValue_step_count h hz,sum_add_distrib,ih,support_count,Nat.choose_succ_succ]
    ring

end WittCarryAtlas.Witt
