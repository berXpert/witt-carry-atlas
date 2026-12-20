import WittCarryAtlas.Certificates.Ghost

/-! # Reading finite orders from checked coefficient prefixes -/

open Polynomial

namespace WittCarryAtlas.Certificates

open Witt

variable {w : List ℤ} {t : Table} {N : ℕ}

/-- Read the terminal coordinate and its successor from the same certified sum. -/
theorem A_coeff (h : check w t (w.length + 2) N = true) :
    ∀ k ≤ N, (A (word w)).coeff k = (entry t (w.length + 1) 0 k : ZMod 3) := by
  intro k hk
  rw [A, U_eq_coeff, show (word w).length = w.length by simp [word]]
  exact check_sound h (by omega) hk

/-- Compute the second row by subtraction before reducing modulo three. -/
theorem B_coeff (h : check w t (w.length + 2) N = true) :
    ∀ k ≤ N, (B (word w)).coeff k =
      ((entry t (w.length + 2) 0 k - entry t (w.length + 1) 0 k : ℤ) : ZMod 3) := by
  intro k hk
  rw [B_eq_sub_coeff, show (word w).length = w.length by simp [word], coeff_sub,
    check_sound h le_rfl hk, check_sound h (by omega) hk, Int.cast_sub]

/-- Certify a first coefficient inside the prefix. An all-zero prefix
cannot pass this test, even when the full polynomial is nonzero. -/
theorem first_of_prefix {f : (ZMod 3)[X]} {a : ℕ → ℤ}
    (h : ∀ k ≤ N, f.coeff k = (a k : ZMod 3)) (n : ℕ) (c : ZMod 3)
    (hn : n ≤ N) (hc : c ≠ 0) (hz : ∀ k : Fin n, (a k.val : ZMod 3) = 0)
    (he : (a n : ZMod 3) = c) :
    HasOrder f n ∧ f.coeff n = c := by
  have hfc := (h n hn).trans he
  refine ⟨hasOrder_iff.mpr ⟨?_, hfc ▸ hc⟩, hfc⟩
  exact fun k hk => (h k (hk.le.trans hn)).trans (hz ⟨k, hk⟩)

/-- An all-zero prefix proves only a strict lower bound, allowing infinity. -/
theorem above_of_prefix {f : (ZMod 3)[X]} {a : ℕ → ℤ}
    (h : ∀ k ≤ N, f.coeff k = (a k : ZMod 3))
    (hz : ∀ k : Fin (N + 1), (a k.val : ZMod 3) = 0) :
    (N : ℕ∞) < f.trailingDegree :=
  lt_order_iff.mpr fun k hk => (h k hk).trans (hz ⟨k, Nat.lt_succ_of_le hk⟩)

end WittCarryAtlas.Certificates
