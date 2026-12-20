import WittCarryAtlas.Certificates.Orders
import WittCarryAtlas.Ternary.Difference

/-! # Computing the third difference coordinate from three checked readouts -/

open Polynomial

namespace WittCarryAtlas.Certificates

open Witt Ternary

/-- Read the auxiliary coordinate from the certificate for the zero child.
The three rows u,v,z represent A, A+B and A+B+B(w0), respectively. -/
theorem auxC_coeff {w : List ℤ} {t : Table} {N : ℕ}
    (h : check (w ++ [0]) t ((w ++ [0]).length + 2) N = true) :
    let u := entry t (w.length + 1) 0
    let v := entry t (w.length + 2) 0
    let z := entry t (w.length + 3) 0
    ∀ k ≤ N, (auxC (word w)).coeff k =
      ((z k - v k + conv (conv u (fun i => v i - u i)) v k : ℤ) : ZMod 3) := by
  have hw : word (w ++ [0]) = word w ++ [0] := by simp [word]
  have hu : ∀ k ≤ N, (A (word w)).coeff k =
      (entry t (w.length + 1) 0 k : ZMod 3) := by
    intro k hk
    have hc := check_sound h (i := w.length + 1) (by simp) hk
    rw [hw, input_append_zero] at hc
    rw [A, U_eq_coeff, show (word w).length = w.length by simp [word]]
    exact hc
  have hv := A_coeff h
  have hz := B_coeff h
  rw [hw, List.length_append] at hv hz
  have hb : ∀ k ≤ N, (B (word w)).coeff k =
      ((entry t (w.length + 2) 0 k - entry t (w.length + 1) 0 k : ℤ) : ZMod 3) := by
    intro k hk
    rw [B, coeff_sub, hu k hk, Int.cast_sub]
    exact congrArg (fun a => a - (entry t (w.length + 1) 0 k : ZMod 3)) (hv k hk)
  intro u v z k hk
  rw [sub_eq_iff_eq_add.mp (B_append_zero (word w)).symm, ← U_append_zero,
    coeff_add, hz k hk, mul_prefix (mul_prefix hu hb) hv k hk, Int.cast_add]
  rfl

end WittCarryAtlas.Certificates
