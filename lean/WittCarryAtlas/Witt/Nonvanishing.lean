import Mathlib.Tactic.LinearCombination
import WittCarryAtlas.Witt.Experiment
import WittCarryAtlas.Algebra.OrderBounds

/-!
# Highest terms of normalized Witt responses

Compare the two highest possible powers in the integral ghost equation.
The multiplier p^n is cancelled over ℤ before changing the coefficient ring.
-/

noncomputable section

open Polynomial WittVector

namespace WittCarryAtlas.Witt

variable {p : ℕ} [hp : Fact p.Prime]

/-- Only the two endpoint coordinates can reach degree p^n - 1. -/
private theorem ghost_high (y : WittVector p ℤ[X]) {n k : ℕ} (hn : 0 < n)
    (hk : p ^ n - 1 ≤ k)
    (h : ∀ i, 0 < i → i < n → (y.coeff i).natDegree ≤ p ^ i - 1) :
    (ghostComponent n y).coeff k =
      (y.coeff 0 ^ (p ^ n)).coeff k + (↑(p ^ n : ℕ) : ℤ) * (y.coeff n).coeff k := by
  rw [ghostComponent_apply, aeval_wittPolynomial, Finset.sum_range_succ, coeff_add,
    finsetSum_coeff, Finset.sum_eq_single_of_mem 0 (Finset.mem_range.mpr hn)]
  · simp only [pow_zero, one_mul, Nat.sub_zero, Nat.sub_self, pow_one,
      ← Nat.cast_pow, coeff_natCast_mul]
  intro i hi hi0
  rw [Finset.mem_range] at hi
  rw [← Nat.cast_pow, coeff_natCast_mul, coeff_eq_zero_of_natDegree_lt, mul_zero]
  rw [natDegree_pow]
  refine lt_of_lt_of_le (lt_of_le_of_lt (Nat.mul_le_mul_left _ (h i (by omega) hi)) ?_) hk
  rw [Nat.mul_sub, ← pow_add, Nat.sub_add_cancel hi.le, mul_one]
  have := Nat.one_lt_pow (by omega : n - i ≠ 0) hp.out.one_lt
  have := Nat.one_lt_pow hn.ne' hp.out.one_lt
  omega

/-- The coefficient of X^N cancels, leaving the binomial coefficient N one place below. -/
private theorem binomial_high {N k : ℕ} (hN : 1 < N) (hk : N - 1 ≤ k) :
    ((1 + X : ℤ[X]) ^ N).coeff k =
      (X ^ N : ℤ[X]).coeff k + (N : ℤ) * (if k = N - 1 then 1 else 0) := by
  rw [coeff_one_add_X_pow, coeff_X_pow]
  rcases eq_or_lt_of_le hk with rfl | h
  · rw [Nat.choose_symm (by omega : 1 ≤ N), Nat.choose_one_right, if_neg (by omega)]
    simp
  rcases eq_or_lt_of_le (by omega : N ≤ k) with rfl | h'
  · simp [show N ≠ N - 1 by omega]
  · simp [Nat.choose_eq_zero_of_lt h', h'.ne', show k ≠ N - 1 by omega]

/-- Evaluation at zero removes the perturbation, even for nonconstant inputs. -/
theorem response_coeff_zero {R : Type*} [CommRing R] (x : WittVector p R[X]) (n : ℕ) :
    (response x X n).coeff 0 = 0 := by
  change constantCoeff (response x X n) = 0
  rw [map_response]
  simp [response]

private theorem integral_high (a : ℕ → ℤ) (ha : a 0 = 1) {n : ℕ} (hn : 0 < n) :
    ∀ k, p ^ n - 1 ≤ k →
      (response (WittVector.mk p (fun i => C (a i))) X n).coeff k =
        if k = p ^ n - 1 then -1 else 0 := by
  let x := WittVector.mk p (fun i => C (a i))
  let y := x + teichmuller p X
  have hx (i : ℕ) : (x.coeff i).natDegree = 0 := natDegree_C _
  have hx0 : x.coeff 0 = 1 := by simp [x, ha]
  have hy0 : y.coeff 0 = 1 + X := by
    unfold y
    rw [add_coeff_zero, hx0, teichmuller_coeff_zero]
  induction n using Nat.strong_induction_on with
  | h n ih =>
    intro k hk
    have hN := Nat.one_lt_pow hn.ne' hp.out.one_lt
    have hy (i : ℕ) (hi : 0 < i) (hin : i < n) : (y.coeff i).natDegree ≤ p ^ i - 1 := by
      apply natDegree_le_iff_coeff_eq_zero.mpr
      intro j hj
      have eq := ih i hin hi j hj.le
      change (y.coeff i - x.coeff i).coeff j = _ at eq
      rwa [coeff_sub, coeff_eq_zero_of_natDegree_lt (show (x.coeff i).natDegree < j by
        rw [hx]; omega), sub_zero, if_neg hj.ne'] at eq
    have eq := congrArg (fun f : ℤ[X] => f.coeff k)
      (map_add (ghostComponent n) x (teichmuller p X))
    dsimp only at eq
    rw [ghost_high y hn hk hy, hy0, binomial_high hN hk, ghostComponent_teichmuller,
      coeff_add, ghost_high x hn hk (fun i _ _ => by rw [hx]; exact Nat.zero_le _),
      hx0, one_pow, coeff_one, if_neg (by omega : k ≠ 0), zero_add] at eq
    change (y.coeff n - x.coeff n).coeff k = _
    rw [coeff_sub]
    apply mul_left_cancel₀ (show (↑(p ^ n : ℕ) : ℤ) ≠ 0 by omega)
    split_ifs at eq ⊢ <;> linear_combination eq

/-- Exact top term over the integers, with arbitrary later constant digits. -/
theorem integral_response_top (a : ℕ → ℤ) (ha : a 0 = 1) {n : ℕ} (hn : 0 < n) :
    let f := response (WittVector.mk p (fun i => C (a i))) X n
    f.natDegree = p ^ n - 1 ∧ f.leadingCoeff = -1 := by
  dsimp only
  have hc := integral_high (p := p) a ha hn _ le_rfl
  rw [if_pos rfl] at hc
  have hd := natDegree_eq_of_le_of_coeff_ne_zero
    (natDegree_le_iff_coeff_eq_zero.mpr fun k hk =>
      (integral_high (p := p) a ha hn k hk.le).trans (if_neg hk.ne'))
    (hc.trans_ne (neg_ne_zero.mpr one_ne_zero))
  exact ⟨hd, by rw [leadingCoeff, hd, hc]⟩

/-- At any positive index, normalized constant digits give the same highest term.
The lift uses the least nonnegative representatives, including exactly 1 at zero. -/
theorem response_top (a : ℕ → ZMod p) (ha : a 0 = 1) {n : ℕ} (hn : 0 < n) :
    let f := response (WittVector.mk p (fun i => C (a i))) X n
    f.natDegree = p ^ n - 1 ∧ f.leadingCoeff = -1 := by
  let b : ℕ → ℤ := fun i => (a i).val
  have hb : b 0 = 1 := by simp only [b, ha, ZMod.val_one'' hp.out.ne_one, Nat.cast_one]
  let φ := Int.castRingHom (ZMod p)
  let x := WittVector.mk p (fun i => C (b i))
  have hx : WittVector.map (mapRingHom φ) x = WittVector.mk p (fun i => C (a i)) := by
    apply WittVector.ext
    intro i
    rw [WittVector.map_coeff, coe_mapRingHom]
    change (C (↑(a i).val : ℤ)).map (Int.castRingHom (ZMod p)) = C (a i)
    rw [map_C]
    congr 1
    exact (Int.cast_natCast _).trans (ZMod.natCast_zmod_val _)
  have hm := map_response (mapRingHom φ) x X n
  rw [hx, coe_mapRingHom, Polynomial.map_X] at hm
  dsimp only
  rw [← hm]
  obtain ⟨hd, hc⟩ := integral_response_top (p := p) b hb hn
  rw [leadingCoeff, hd] at hc
  have he : ((response x X n).map φ).coeff (p ^ n - 1) = -1 := by
    rw [coeff_map, show (response x X n).coeff _ = _ from hc, map_neg, map_one]
  have hd' := natDegree_eq_of_le_of_coeff_ne_zero (natDegree_map_le.trans_eq hd)
    (he.trans_ne (neg_ne_zero.mpr one_ne_zero))
  exact ⟨hd', by rw [leadingCoeff, hd', he]⟩

variable (w : List (ZMod p))

/-- The terminal readout has index |w|+1, including for empty and zero-padded words. -/
theorem A_top :
    (A w).natDegree = p ^ (w.length + 1) - 1 ∧ (A w).leadingCoeff = -1 := by
  let a : ℕ → ZMod p := fun
    | 0 => 1
    | i + 1 => w[i]?.getD 0
  have he : input w = WittVector.mk p (fun i => C (a i)) := by
    apply WittVector.ext
    rintro (_ | i)
    · simp [a]
    · rfl
  rw [A, U, he]
  exact response_top a rfl (Nat.succ_pos _)

/-- The next readout has strictly larger degree, so subtraction preserves its top term. -/
theorem B_top :
    (B w).natDegree = p ^ (w.length + 2) - 1 ∧ (B w).leadingCoeff = -1 := by
  obtain ⟨hd, hc⟩ := A_top (w ++ [0])
  rw [List.length_append, List.length_singleton] at hd
  have hlt : (A w).natDegree < (A (w ++ [0])).natDegree := by
    rw [hd, (A_top w).1]
    have hstep : p ^ (w.length + 1) < p ^ (w.length + 1 + 1) :=
      Nat.pow_lt_pow_right hp.out.one_lt (Nat.lt_succ_self _)
    have hpos : 1 < p ^ (w.length + 1) :=
      Nat.one_lt_pow (Nat.succ_ne_zero _) hp.out.one_lt
    omega
  exact ⟨(natDegree_sub_eq_left_of_natDegree_lt hlt).trans hd,
    (leadingCoeff_sub_of_degree_lt (degree_lt_degree hlt)).trans hc⟩

theorem A_ne_zero : A w ≠ 0 :=
  leadingCoeff_ne_zero.mp ((A_top w).2.trans_ne (neg_ne_zero.mpr one_ne_zero))

theorem B_ne_zero : B w ≠ 0 :=
  leadingCoeff_ne_zero.mp ((B_top w).2.trans_ne (neg_ne_zero.mpr one_ne_zero))

private theorem order_bounds {f : (ZMod p)[X]} {N : ℕ} (h : f ≠ 0)
    (h0 : f.coeff 0 = 0) (hd : f.natDegree = N) :
    1 ≤ f.trailingDegree ∧ f.trailingDegree ≤ ↑N := by
  subst N
  refine ⟨le_order_iff (m := 1) |>.mpr ?_, trailingDegree_le_of_ne_zero (leadingCoeff_ne_zero.mpr h)⟩
  intro i hi
  rwa [show i = 0 by omega]

theorem d_bounds : 1 ≤ d w ∧ d w ≤ ↑(p ^ (w.length + 1) - 1 : ℕ) :=
  order_bounds (A_ne_zero w) (response_coeff_zero _ _) (A_top w).1

theorem e_bounds : 1 ≤ e w ∧ e w ≤ ↑(p ^ (w.length + 2) - 1 : ℕ) := by
  apply order_bounds (B_ne_zero w) _ (B_top w).1
  rw [B, coeff_sub, A, U, U, response_coeff_zero, response_coeff_zero, sub_zero]

theorem d_eq_natTrailingDegree : d w = (A w).natTrailingDegree :=
  trailingDegree_eq_natTrailingDegree (A_ne_zero w)

theorem e_eq_natTrailingDegree : e w = (B w).natTrailingDegree :=
  trailingDegree_eq_natTrailingDegree (B_ne_zero w)

@[simp] theorem d_ne_top : d w ≠ ⊤ := by
  rw [d_eq_natTrailingDegree]
  exact ENat.coe_ne_top _

@[simp] theorem e_ne_top : e w ≠ ⊤ := by
  rw [e_eq_natTrailingDegree]
  exact ENat.coe_ne_top _

end WittCarryAtlas.Witt
