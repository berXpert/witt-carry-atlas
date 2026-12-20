import WittCarryAtlas.Witt.LiftStability

/-! # The manuscript rows and the effect of choosing representatives -/

noncomputable section

open Polynomial WittVector

namespace WittCarryAtlas.Witt

/-- Row zero is R₀. Each subsequent row subtracts the preceding residual. -/
def carryRow (p n : ℕ) (x u : ℕ → ℤ[X]) : ℕ → ℚ[X]
  | 0 => residual p n 0 x u
  | j+1 => residual p n (j+1) x u - residual p n j x u

variable {p : ℕ} [Fact p.Prime]

theorem response_at_zero {R : Type*} [CommRing R] (x : WittVector p R) (t : R) :
    response x t 0 = t := by
  rw [response, add_coeff_zero, teichmuller_coeff_zero, add_sub_cancel_left]

theorem carryRow_eq (w : List ℤ) (j : ℕ) :
    carryRow p (w.length+1) (integralInput p w).coeff (response (integralInput p w) X) j =
      normalized (row (integralSuffix p w)) j := by
  cases j with
  | zero => rw [carryRow, residual_eq_suffix, normalized_zero, normalized_zero, row_zero]
  | succ j => rw [carryRow, residual_eq_suffix, residual_eq_suffix, normalized_row_succ]

theorem carryRow_congr {n : ℕ} {x u y v : ℕ → ℤ[X]}
    (hx : ∀ i < n, reducePoly p (x i) = reducePoly p (y i))
    (hu : ∀ i < n, reducePoly p (u i) = reducePoly p (v i)) (j : ℕ) :
    LiftEq p (carryRow p n x u j) (carryRow p n y v j) := by
  cases j with
  | zero => exact residual_congr hx hu 0
  | succ j => exact (residual_congr hx hu (j+1)).sub (residual_congr hx hu j)

omit [Fact p.Prime] in
private theorem extend_prefix (n j : ℕ) (x u : ℕ → ℤ[X]) :
    residual p (n+1) j x u = residual p n (j+1) x u - carryF p (j+1) (x n) (u n) := by
  rw [residual, residual, Finset.sum_range_succ, show n+1+j=n+(j+1) by omega,
    Nat.add_sub_cancel_left, sub_add_eq_sub_sub]

omit [Fact p.Prime] in
/-- For consistent prefix representatives only row zero has a possible error.
Here u n need not even be a lift of the correct response. -/
theorem carryRow_error (n j : ℕ) (x u : ℕ → ℤ[X]) :
    carryRow p (n+1) x u j =
      carryRow p n x u (j+1) - carryF p (j+1) (x n) (u n) + carryF p j (x n) (u n) +
      (if j = 0 then residual p n 0 x u - rational (u n) else 0) := by
  cases j with
  | zero =>
    have hf : carryF p 0 (x n) (u n) = rational (u n) := by
      simp [carryF, scaled]
    rw [carryRow, extend_prefix, carryRow, hf, if_pos rfl]
    abel
  | succ j =>
    rw [carryRow, carryRow, extend_prefix, extend_prefix, if_neg (Nat.succ_ne_zero _)]
    abel

/-- With compatible representatives the error is an integral multiple of p.
Combined with carryRow_congr this allows independent choices at each cut. -/
theorem carryRow_advance (a : WittVector p ℤ[X]) {n : ℕ} (x u : ℕ → ℤ[X])
    (hx : ∀ i < n, reducePoly p (x i) = reducePoly p (a.coeff i))
    (hu : ∀ i ≤ n, reducePoly p (u i) = reducePoly p (response a X i)) (j : ℕ) :
    LiftEq p (carryRow p (n+1) x u j)
      (carryRow p n x u (j+1) - carryF p (j+1) (x n) (u n) + carryF p j (x n) (u n)) := by
  rw [LiftEq, carryRow_error, add_sub_cancel_left]
  split
  · obtain ⟨f,hf,hr⟩ := residual_integral a hx (fun i hi => hu i hi.le)
    have h : reducePoly p f = reducePoly p (u n) := by
      rw [hu n le_rfl, map_response, hr]
      simp [reducePoly]
    obtain ⟨z,hz⟩ := reduce_eq_iff.mp h
    exact ⟨z, by rw [hf, ← map_sub, hz]⟩
  · exact ⟨0, by simp⟩

end WittCarryAtlas.Witt
