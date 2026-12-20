import WittCarryAtlas.Witt.Experiment
import Mathlib.Algebra.BigOperators.NatAntidiagonal

/-!
# Checking finite prefixes of ternary Witt sums

Row `i`, column `r` gives the coefficients of the i-th output raised to
`3^r` over ℤ[X]. Adjacent columns are checked by truncated convolution.
Each ghost equation then determines the next output row uniquely over ℤ.
-/

open Polynomial WittVector

namespace WittCarryAtlas.Certificates

/-- Coordinate, number of cubings, degree. Missing entries count as zero. -/
abbrev Table := List (List (List ℤ))

def entry (t : Table) (i r k : ℕ) : ℤ :=
  (((t[i]?.getD [])[r]?.getD [])[k]?).getD 0

private def total (f : ℕ → ℤ) : ℕ → ℤ
  | 0 => 0
  | n + 1 => total f n + f n

private theorem total_eq (f : ℕ → ℤ) (n : ℕ) : total f n = ∑ i ∈ Finset.range n, f i := by
  induction n with
  | zero => simp [total]
  | succ n ih => rw [total, ih, Finset.sum_range_succ]

/-- A product at degree k reads neither factor beyond k. -/
def conv (a b : ℕ → ℤ) (k : ℕ) : ℤ := total (fun i => a i * b (k - i)) (k + 1)

theorem conv_coeff {a b : ℕ → ℤ} {f g : ℤ[X]} {N : ℕ}
    (ha : ∀ i ≤ N, a i = f.coeff i) (hb : ∀ i ≤ N, b i = g.coeff i) :
    ∀ k ≤ N, conv a b k = (f * g).coeff k := by
  intro k hk
  rw [conv, total_eq, coeff_mul,
    Finset.Nat.sum_antidiagonal_eq_sum_range_succ fun i j => f.coeff i * g.coeff j]
  apply Finset.sum_congr rfl
  intro i hi
  rw [Finset.mem_range] at hi
  rw [ha i (by omega), hb _ (by omega)]

/-- Convolve two certified integer prefixes after reduction. -/
theorem mul_prefix {a b : ℕ → ℤ} {f g : (ZMod 3)[X]} {N : ℕ}
    (ha : ∀ i ≤ N, f.coeff i = (a i : ZMod 3))
    (hb : ∀ i ≤ N, g.coeff i = (b i : ZMod 3)) :
    ∀ k ≤ N, (f * g).coeff k = (conv a b k : ZMod 3) := by
  intro k hk
  rw [coeff_mul,
    Finset.Nat.sum_antidiagonal_eq_sum_range_succ fun i j => f.coeff i * g.coeff j,
    conv, total_eq, Int.cast_sum]
  apply Finset.sum_congr rfl
  intro i hi
  rw [Finset.mem_range] at hi
  rw [ha i (by omega), hb _ (by omega), Int.cast_mul]

/-- A certified integer prefix can be squared directly after reduction.
At degree k only the first k+1 entries are needed. -/
theorem square_prefix {a : ℕ → ℤ} {f : (ZMod 3)[X]} {N : ℕ}
    (ha : ∀ i ≤ N, f.coeff i = (a i : ZMod 3)) :
    ∀ k ≤ N, (f ^ 2).coeff k = (conv a a k : ZMod 3) := by
  rw [pow_two]
  exact mul_prefix ha ha

private def cube (a : ℕ → ℤ) := conv (conv a a) a

private theorem cube_coeff {a : ℕ → ℤ} {f : ℤ[X]} {N : ℕ}
    (ha : ∀ i ≤ N, a i = f.coeff i) :
    ∀ k ≤ N, cube a k = (f ^ 3).coeff k := by
  rw [show f ^ 3 = f * f * f by rw [pow_succ, pow_two]]
  exact conv_coeff (conv_coeff ha ha) ha

/-- The input lift has digit one at index zero and zero padding. -/
def digit (w : List ℤ) (i : ℕ) : ℤ := (1 :: w)[i]?.getD 0

private def target (w : List ℤ) (n k : ℕ) : ℤ :=
  (if k = 0 then total (fun i => 3 ^ i * digit w i ^ (3 ^ (n - i))) (n + 1) else 0) +
    if k = 3 ^ n then 1 else 0

/-- Check the triangle i+r ≤ m and every degree 0 through N, inclusively. -/
def check (w : List ℤ) (t : Table) (m N : ℕ) : Bool :=
  (List.range (m + 1)).all fun n =>
    (List.range (N + 1)).all fun k =>
      (total (fun i => 3 ^ i * entry t i (n - i) k) (n + 1) == target w n k) &&
      (List.range n).all fun i =>
        entry t i (n - i) k == cube (entry t i (n - i - 1)) k

noncomputable section

private def liftInput (w : List ℤ) : WittVector 3 ℤ[X] :=
  WittVector.mk 3 fun i => C (digit w i)

private def lifted (w : List ℤ) := liftInput w + teichmuller 3 X

private theorem ghost_coeff (x : WittVector 3 ℤ[X]) (n k : ℕ) :
    (ghostComponent n x).coeff k =
      ∑ i ∈ Finset.range (n + 1), (3 : ℤ) ^ i * (x.coeff i ^ (3 ^ (n - i))).coeff k := by
  rw [ghostComponent_apply, aeval_wittPolynomial, finsetSum_coeff]
  apply Finset.sum_congr rfl
  intro i _
  rw [← Nat.cast_pow, coeff_natCast_mul, Nat.cast_pow]
  norm_num

private theorem target_eq (w : List ℤ) (n k : ℕ) :
    target w n k = (ghostComponent n (lifted w)).coeff k := by
  rw [lifted, map_add, ghostComponent_teichmuller, coeff_add, coeff_X_pow, ghost_coeff, target]
  congr 1
  simp only [liftInput, coeff_mk, ← map_pow, coeff_C, total_eq]
  split <;> simp_all

variable {w : List ℤ} {t : Table} {m N : ℕ}

/-- On diagonal n the entries with i < n follow by cubing the previous
diagonal. The remaining entry has multiplier 3^n in the ghost equation. -/
private theorem diagonal (h : check w t m N = true) (n : ℕ) (hn : n ≤ m) :
    ∀ i ≤ n, ∀ k ≤ N, entry t i (n - i) k =
      ((lifted w).coeff i ^ (3 ^ (n - i))).coeff k := by
  simp only [check, List.all_eq_true, List.mem_range, Nat.lt_succ_iff,
    Bool.and_eq_true, beq_iff_eq] at h
  induction n using Nat.strong_induction_on with
  | h n ih =>
    have earlier : ∀ i < n, ∀ k ≤ N, entry t i (n - i) k =
        ((lifted w).coeff i ^ (3 ^ (n - i))).coeff k := by
      intro i hi k hk
      rw [(h n hn k hk).2 i hi, show n - i - 1 = n - 1 - i by omega]
      have hp := ih (n - 1) (by omega) (by omega) i (by omega)
      rw [cube_coeff hp k hk, ← pow_mul, ← pow_succ, show n - 1 - i + 1 = n - i by omega]
    intro i hi k hk
    rcases hi.eq_or_lt with rfl | hi
    · have he := (h i hn k hk).1
      rw [total_eq, target_eq, ghost_coeff, Finset.sum_range_succ, Finset.sum_range_succ] at he
      have heq : (∑ j ∈ Finset.range i, (3 : ℤ) ^ j * entry t j (i - j) k) =
          ∑ j ∈ Finset.range i, (3 : ℤ) ^ j * ((lifted w).coeff j ^ (3 ^ (i - j))).coeff k := by
        apply Finset.sum_congr rfl
        intro j hj
        rw [earlier j (Finset.mem_range.mp hj) k hk]
      rw [heq] at he
      exact mul_left_cancel₀ (pow_ne_zero i (by decide : (3 : ℤ) ≠ 0)) (add_left_cancel he)
    · exact earlier i hi k hk

/-- Reduce any integer lifts of the digits, preserving the list length. -/
def word (w : List ℤ) : List (ZMod 3) := w.map Int.cast

private def reduce : ℤ[X] →+* (ZMod 3)[X] :=
  Polynomial.mapRingHom (Int.castRingHom (ZMod 3))

private theorem reduce_input (w : List ℤ) :
    WittVector.map reduce (liftInput w) = Witt.input (word w) := by
  apply WittVector.ext
  intro i
  rw [WittVector.map_coeff]
  cases i with
  | zero => simp [liftInput, digit, reduce, Witt.input_zero]
  | succ i =>
    simp only [liftInput, coeff_mk, digit, reduce, coe_mapRingHom, map_C,
      Witt.input, word, List.getElem?_cons_succ, List.getElem?_map]
    cases w[i]? <;> simp

/-- A passing table certifies the actual Witt sum up to the requested
coordinate and degree. Neither bound asserts anything beyond the cutoff. -/
theorem check_sound (h : check w t m N = true) {i k : ℕ} (hi : i ≤ m) (hk : k ≤ N) :
    ((Witt.input (word w) + teichmuller 3 X).coeff i).coeff k = (entry t i 0 k : ZMod 3) := by
  have he := diagonal h i hi i le_rfl k hk
  simp only [Nat.sub_self, pow_zero, pow_one] at he
  have hm : WittVector.map reduce (lifted w) = Witt.input (word w) + teichmuller 3 X := by
    rw [lifted, map_add, reduce_input, map_teichmuller]
    simp [reduce]
  rw [← hm, WittVector.map_coeff, he, reduce, coe_mapRingHom, coeff_map]
  rfl

end
end WittCarryAtlas.Certificates
