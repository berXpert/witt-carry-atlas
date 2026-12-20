import WittCarryAtlas.Ternary.OpposedOrders

/-! # Passing through the right neighbor at increased precision -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
local notation "Steps" => List (𝔽 × 𝔽)

variable {l : List (List 𝔽)} {S R : List 𝔽} {p n t N : ℕ}

theorem cancelled_bound (hv : validBlocks l) (hc : blockSign l = 0) :
    Van (A (baseWord l)) ((9*W (baseWord l)+7)/8) := by
  have hh : ↑(W (baseWord l)) < d (baseWord l) := by
    apply lt_of_le_of_ne (run_law _).1
    intro eq
    exact HasOrder.coeff_ne_zero (f := A _) eq.symm ((blockSign_eq hv).trans hc)
  have hg := d_gap _ hh
  rw [d_eq_natTrailingDegree, show (8 : ℕ∞) = ↑(8 : ℕ) by rfl, ← ENat.coe_mul,
    ENat.coe_le_coe] at hg
  change _ ≤ d _
  rw [d_eq_natTrailingDegree,ENat.coe_le_coe]
  omega

theorem raised_window (hv : validBlocks l) (hc : blockSign l = 0)
    (hw : 4 ≤ W (baseWord l)) (hr : R ≠ []) (hu : 0 ∉ R) (hn : 48*N < 59*W (baseWord (R::l))) :
    Van (A (baseWord (R::l)) - (crossing R l + C (mu R)*A (baseWord l)^H R.length)) (N+1) := by
  rw [base_weight l hu] at hn
  have he := ghost_crossing_wide hv hr (N := N) (by omega)
  apply Van.of_eq
  intro i hi
  have hh : i ≤ N := by omega
  rw [baseWord, A_trailing_zero _ (N := N) (by rw [W_run _ _ (base_boundary _) hu]; omega) i hh,mu]
  split
  · rename_i ho
    rw [crossing, if_neg (by unfold paired posEven; omega), zero_add]
    exact (ghost_odd_window (base_boundary _) R hr hu (j := 0) ho
      (N := N) (by rw [add_zero]; omega)).head i hh
  · have hk := Nat.mul_le_mul_right (H R.length)
      (show 59*W (baseWord l) ≤ 8*(4*W (baseWord l)+3*((9*W (baseWord l)+7)/8)) by omega)
    rw [mul_assoc, mul_assoc 8] at hk
    exact (ghost_even_window_gain (base_boundary _) R hr hu (j := 0) (by omega)
      (cancelled_bound hv hc) (by omega) (N := N) (by rw [add_zero]; omega)
      (by rw [add_zero]; omega) he).head i hh

theorem raised_crossing (hv : validBlocks l) (hc : blockSign l.tail = 0)
    (hu : 0 ∉ R) (hn : 64*N < 81*W (baseWord (R::l))) : Van (crossing R l) (N+1) := by
  rw [base_weight l hu] at hn
  rw [crossing]
  split
  · rename_i hp
    have ht := pair_weight hv hp
    have he := cancelled_bound (l := l.tail) (fun _ h => hv _ (List.mem_of_mem_tail h)) hc
    apply ((he.pow _).left _).cut
    have hk := Nat.mul_le_mul_right (H ((l.headD []).length+R.length+1))
      (show 9*W (baseWord l.tail) ≤ 8*((9*W (baseWord l.tail)+7)/8) by omega)
    rw [mul_assoc, mul_assoc 8, mul_comm ((9*_+7)/8)] at hk
    omega
  · exact Van.zero _

theorem incoming_match (hv : validBlocks l) (hu : 0 ∉ S) (hs : posEven S.length)
    (hm : mu S ≠ 0) (hw : W (baseWord l ++ S) = 2*p) (n t : ℕ) :
    Van (A (baseWord (S::l))^(18*3^n*3^t) - (incoming l S ^ (3^n))^(4*3^t))
      (38*3^n*p*3^t+1) := by
  let y := C (mu S) * A (baseWord l)^H S.length
  have hp : 0 < p := by have := W_pos (baseWord l ++ S); omega
  rw [W_run _ _ (base_boundary _) hu] at hw
  have hy : Van y (2*p) := by
    rw [← hw, mul_comm]
    exact ((van_A _).pow _).left _
  have hx := van_A (baseWord (S::l))
  rw [base_weight l hu, hw] at hx
  have he : Van (A (baseWord (S::l))-y) ((9*(2*p)+7)/8) := by
    apply Van.of_eq
    intro i hi
    rw [block_window hv (List.ne_nil_of_length_pos hs.1) hu (N := i) (by omega) i le_rfl,
      coeff_add, crossing_below hv (by omega), zero_add]
  have hh := (he.squares hx hy).frob (2+n+t)
  rw [← pow_mul, ← pow_mul, pow_add, pow_add,
    show 2*(3^2*3^n*3^t) = 18*3^n*3^t by ring] at hh
  have hz : y^18 = incoming l S^4 := by
    unfold y incoming
    have hh := head_unit_of_pos hu hs.1
    rw [mul_pow, mul_pow, ← map_pow, ← map_pow,
      show (mu S)^18 = 1 by rw [show 18 = 2*9 by decide, pow_mul, unit_sq hm, one_pow],
      show (-S.headD 0)^4 = 1 by rw [show 4 = 2*2 by decide, pow_mul, unit_sq (neg_ne_zero.mpr hh), one_pow],
      ← pow_mul, ← pow_mul, show H S.length*18 = H (S.length+3)*4 by have := (left_sizes hs).2; omega]
  rw [pow_mul y _ (3^t), pow_mul y 18, hz, ← pow_mul _ 4, mul_comm 4,
    pow_mul _ (3^n), ← pow_mul _ 4] at hh
  apply hh.cut
  have hk := Nat.mul_lt_mul_of_pos_right
    (show 38*p < 9*((9*(2*p)+7)/8 + 2*p) by omega) (show 0 < 3^n*3^t by positivity)
  ring_nf at hk ⊢
  omega

end WittCarryAtlas.Ternary
