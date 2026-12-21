import WittCarryAtlas.Ternary.Model17

/-! # Polynomial representatives of the high-discrepancy parameter -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v i : 𝔽} {s n h : ℕ}
variable {j m k : ℕ}
variable {x y z t : 𝒫} {l : List 𝔽}
local notation "Steps" => List (𝔽 × 𝔽)
variable {ds : Steps} {p q r : 𝔽} {g : ℕ}

theorem First.factor17 (hx : First x n a) :
    ∃ f, x = X^n*f ∧ f.coeff 0 = a := by
  obtain ⟨f,hf⟩ := X_pow_dvd_iff.mpr (le_order_iff.mp hx.1)
  refine ⟨f,hf,?_⟩
  rw [← coeff_X_pow_mul f n 0,zero_add,← hf,hx.2.1]

theorem First.subst17 (hx : First x n a) (ht : First t k b) (hk : 0 < k) :
    First (x.comp t) (n*k) (b^n*a) := by
  obtain ⟨f,rfl,hf⟩ := hx.factor17
  have he : First (f.comp t) 0 a := by
    refine ⟨by simp [Van],?_,hx.2.2⟩
    rw [coeff_zero_eq_eval_zero,eval_comp,← coeff_zero_eq_eval_zero,
      le_order_iff.mp ht.1 0 hk,← coeff_zero_eq_eval_zero,hf]
  rw [mul_comp,pow_comp,X_comp]
  exact (ht.pow n).mul he

theorem First.cancel17 (hx : First x n a) (hv : Van (x*y) (n+m)) : Van y m := by
  unfold Van at *
  rw [trailingDegree_mul,hx.order,ENat.coe_add] at hv
  exact (ENat.add_le_add_iff_left (ENat.coe_ne_top _)).mp hv

/-- Solve t x = y to arbitrary strict precision by inverting the unit factor. -/
theorem First.divide17 (hx : First x n a) (hy : First y (n+k) b) (m : ℕ) :
    ∃ t : 𝒫, First t k (b*a⁻¹) ∧ Van (t*x-y) (n+k+m) := by
  obtain ⟨f,hf,hf'⟩ := hx.factor17
  obtain ⟨r,hr,hr'⟩ := hy.factor17
  have hcop : IsCoprime (X : 𝒫) f := irreducible_X.coprime_iff_not_dvd.mpr
    fun h => hx.2.2 (hf'.symm.trans (X_dvd_iff.mp h))
  obtain ⟨u,v,hv⟩ := hcop.pow_left (m := m+1)
  have h₀ := congrArg (fun z : 𝒫 => z.eval 0) hv
  simp only [eval_add,eval_mul,eval_pow,eval_X,zero_pow (Nat.succ_ne_zero m),
    mul_zero,zero_add,eval_one,← coeff_zero_eq_eval_zero,hf'] at h₀
  have hv' : v.coeff 0 = a⁻¹ := by
    apply mul_right_cancel₀ hx.2.2
    rwa [inv_mul_cancel₀ hx.2.2]
  have ht : First (r*v) 0 (b*a⁻¹) :=
    ⟨by simp [Van],by rw [coeff_zero_eq_eval_zero,eval_mul,← coeff_zero_eq_eval_zero,← coeff_zero_eq_eval_zero,hr',hv'],mul_ne_zero hy.2.2 (inv_ne_zero hx.2.2)⟩
  refine ⟨X^k*(r*v),?_,?_⟩
  · simpa using (first_X17 k).mul ht
  · rw [hf,hr]
    have he := ((first_X17 (n+k)).1.mul (first_X17 (m+1)).1).right (-(u*r))
    apply (he.cut (show n+k+m ≤ n+k+(m+1) by omega)).rewrite_poly
    rw [pow_add]
    linear_combination (X^n*X^k*r)*hv

theorem parameter17 (hx : First x (9*k) a) (hy : First y (17*k) b)
    (hr : Van (y^9-x^17) (157*k)) :
    ∃ t u, First t k u ∧ Van (x-t^9) (13*k) ∧ Van (y-t^17) (22*k) := by
  have hh := hy.pow 8
  rw [show 8*(17*k) = 15*(9*k)+k by omega] at hh
  obtain ⟨t,ht,h⟩ := (hx.pow 15).divide17 hh (5*k)
  refine ⟨t,_,ht,?_,?_⟩
  · have h₁ := h.cube.cube
    have h₂ := hr.raise (hx.1.pow 17) (by omega) 7
    apply (hx.pow 135).cancel17
    apply (((Van.zero (135*(9*k)+13*k)).sub (h₁.cut (by omega))).sub
      (h₂.cut (by omega))).rewrite_poly
    ring
  · have h₁ := h.raise hh.1 (by omega) 16
    apply (hx.pow 255).cancel17
    have hh' := hy.1.mul ((hr.raise (hx.1.pow 17) (by omega) 4).cube)
    apply (((Van.zero (255*(9*k)+22*k)).sub (h₁.cut (by omega))).sub
      (hh'.cut (by omega))).rewrite_poly
    ring

end WittCarryAtlas.Ternary
