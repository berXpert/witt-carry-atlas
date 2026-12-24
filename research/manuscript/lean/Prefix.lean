import Interpolation

/-! Finite primitive values and coefficientwise precision in Chapters 13B–C. -/
noncomputable section
open PowerSeries UniversalCarry SharpCarry SignedQuotient SignedInterpolation

namespace Manuscript13

variable {a i r : ℕ} {Θ : ℕ → Series} {F P R : Series}

/-- Prefix form of primitive reconstruction. Only a finite set of divisibilities is used. -/
theorem finite_join (h : Trace Θ) (ha : a ≤ 1)
    (top : ∀ j ≤ i, layer (a+2*j) ∣ F - branch Θ (a+1) j) :
    D (a+1+2*i) ∣ F - branch Θ (a+1) i := by
  induction i with
  | zero =>
    have h0 := top 0 le_rfl
    rcases (show a = 0 ∨ a = 1 by omega) with rfl|rfl
    · exact h0
    · simpa only [Nat.mul_zero, Nat.add_zero, D, one_mul] using h0
  | succ i ih =>
    have prev : D (a+1+2*i) ∣ branch Θ (a+1) (i+1) - branch Θ (a+1) i :=
      (dvd_mul_left _ _).trans (branch_refines h _ _)
    have old := dvd_sub (ih fun j hj => top j (by omega)) prev
    rw [sub_sub_sub_cancel_right] at old
    rw [show a+1+2*(i+1) = a+1+2*i+2 by omega]
    apply join_layers old
    rw [show a+1+2*i+1 = a+2*(i+1) by omega]
    exact top _ le_rfl

/-- The minimum factor degree is two on plus and six on minus. -/
theorem branch_cost (ha : a ≤ 1) (i : ℕ) :
    Cost (2*3^a) (i+1) (D (a+1+2*i)) := by
  have he : 0 < 2*3^a := by positivity
  induction i with
  | zero =>
    have base : D (a+1+2*0) = layer a := by
      rcases (show a = 0 ∨ a = 1 by omega) with rfl|rfl <;> simp [D]
    rw [base]
    exact cost_layer a he le_rfl
  | succ i ih =>
    rw [show a+1+2*(i+1) = a+1+2*i+2 by omega, D]
    apply cost_product he ih
    apply cost_layer _ he
    exact Nat.mul_le_mul_left 2 (Nat.pow_le_pow_right (by decide) (by omega))

/-- The exact representative P can be replaced by a lift R of the finite input digits. -/
theorem budget_extract (ha : a ≤ 1) (hz : Below r F) (hp : D (a+1+2*i) ∣ F - P)
    (close : Budget (2*3^a) (i+1) r (R-P)) :
    success (D (a+1+2*i)) R r ∧
      (3 : ℤ_[3])^(i+1) ∣ coeff r F - carry (D (a+1+2*i)) R r := by
  have hc := D_constant (a+1+2*i)
  rw [show (a+1+2*i+1)/2 = i+1 by omega] at hc
  have hn := hc.trans_ne (pow_ne_zero _ p_ne)
  obtain ⟨U, hu⟩ := weighted_lift (by positivity) hc (branch_cost ha i) close
  obtain ⟨V, hv⟩ := hp
  have eq : F = P + D (a+1+2*i)*V := by rw [← hv,add_sub_cancel]
  rw [eq] at hz ⊢
  have ok := necessary hn hz
  have cmp := SharpCarry.compare hn hu
  refine ⟨cmp.1.mpr ok, ?_⟩
  rw [(lift_value hn hz).2, ← hc]
  have step := dvd_sub (dvd_mul_right _ (coeff r V)) (cmp.2 ok)
  convert step using 1
  ring

variable {S : Type*} [CommRing S] [UniformSpace S] [IsLinearTopology S S]
    [IsUniformAddGroup S] [T2Space S] [CompleteSpace S] [IsTopologicalRing S]
    [IsDomain S] {φ : ℤ_[3] →+* S}
    {K : Type*} [Field K] [TopologicalSpace K] [T2Space K] {ψ : S →+* K}

/-- At each index in the prefix one root and one exact field identity suffice.
No roots beyond the last index, nor compatibility of the chosen roots, are assumed. -/
def FieldPrefix (ψ : S →+* K) (hφ : Continuous φ) (rows : Row) (a i : ℕ) (F : Series) : Prop :=
  ∀ j ≤ i, let k := a + 2*j
            ∃ ζ : S, ∃ hz : ExactRoot ζ k,
              (∑' t, ψ (φ (coeff t F)) * (ψ ζ - 1)^t) =
                ((-1)^((k+1)/2+1) * ∑ t ∈ Finset.range (3^(k+1)),
                  ψ (φ (rows (k+1) t)) * (ψ ζ)^t) / ψ (value hφ hz (B (k+1)))

/-- Combine field interpolation on a finite prefix of one sign, lower zeros,
and the weighted trit budget for any representative of the signed quotient. -/
theorem carry_from_prefix (s : SignedInterpolation.Symbol) (hφ : Continuous φ)
    (hψ : Continuous ψ) (hi : Function.Injective ψ)
    (ha : a ≤ 1) (hz : Below r F) (hf : FieldPrefix ψ hφ s.rows a i F)
    (hp : D (a+1+2*i) ∣ P - branch (theta s.rows) (a+1) i)
    (close : Budget (2*3^a) (i+1) r (R-P)) :
    success (D (a+1+2*i)) R r ∧
      (3 : ℤ_[3])^(i+1) ∣ coeff r F - carry (D (a+1+2*i)) R r := by
  have top (j : ℕ) (hj : j ≤ i) :
      layer (a+2*j) ∣ F - branch (theta s.rows) (a+1) j := by
    obtain ⟨ζ, hζ, hval⟩ := hf j hj
    rw [branch, show a+1+2*j = a+2*j+1 by omega]
    exact (interpolatesAt_iff hφ hζ s.fiberTrace F).mp
      ((field_at_iff hφ hζ hψ hi s.rows F).mp hval)
  have d := dvd_sub (finite_join (trace_of_fibers s.fiberTrace) ha top) hp
  rw [sub_sub_sub_cancel_right] at d
  exact budget_extract ha hz d close

end Manuscript13

#print axioms Manuscript13.finite_join
#print axioms Manuscript13.branch_cost
#print axioms Manuscript13.budget_extract
#print axioms Manuscript13.carry_from_prefix
