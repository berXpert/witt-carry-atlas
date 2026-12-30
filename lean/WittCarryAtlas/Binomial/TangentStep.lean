import WittCarryAtlas.Binomial.TangentPrefix

/-! # KJ5: the next retained coefficient in a tangent search -/
noncomputable section
namespace WittCarryAtlas.Binomial.TangentStep
open PowerSeries

variable {K : Type*} [Field K] [CharP K 3]
variable {i d n m : ℕ} {E u v w : K⟦X⟧}

omit [CharP K 3] in
theorem power_step (hi : 0 < i) (hv : v.constantCoeff = 1) (hu : u = v + X^i*w)
    (d : ℕ) : ∃ z : K⟦X⟧, u^d - v^d = X^i*z ∧ z.constantCoeff = d*w.constantCoeff := by
  have hu₀ : u.constantCoeff = 1 := by simp [hu, hv, zero_pow hi.ne']
  induction d with
  | zero => exact ⟨0, by simp, by simp⟩
  | succ d ih =>
    obtain ⟨z, hz, hc⟩ := ih
    refine ⟨z*v + u^d*w, ?_, ?_⟩
    · calc
        _ = (u^d-v^d)*v + u^d*(u-v) := by ring
        _ = _ := by rw [hz, show u-v = X^i*w by rw [hu, add_sub_cancel_left]]; ring
    · simp [hc, hv, hu₀, add_mul]

theorem invisible (hn : 3 ∣ n) (hm : ¬ 3 ∣ m) (u : K⟦X⟧) :
    coeff m (u^n) = 0 := by
  cases m with
  | zero => exact (hm (dvd_zero _)).elim
  | succ m =>
    have hz : derivative K (u^n) = 0 := by
      have hc := congrArg (C : K →+* K⟦X⟧) ((CharP.cast_eq_zero_iff K 3 n).mpr hn)
      rw [map_natCast, map_zero] at hc
      rw [derivative_pow, hc]
      simp
    have he := congrArg (coeff m) hz
    rw [coeff_derivative, ← Nat.cast_succ, map_zero] at he
    exact (mul_eq_zero.mp he).resolve_right (mt (CharP.cast_eq_zero_iff K 3 _).mp hm)

/-- The projected input can contain arbitrary earlier cube terms. -/
def Quiet (E : K⟦X⟧) (d : ℕ) : Prop :=
  ∀ n < d, ¬ 3 ∣ n → coeff n E = 0

omit [CharP K 3] in
lemma can_subst (u : K⟦X⟧) : HasSubst (X*u) :=
  .of_constantCoeff_zero' (X_dvd_iff.mp (dvd_mul_right _ _))

theorem earlier (he : Quiet E d) (hu : u = v + X^i*w)
    (hm : m < d+i) (hr : ¬ 3 ∣ m) :
    coeff m (E.subst (X*u)) = coeff m (E.subst (X*v)) := by
  rw [coeff_subst' (can_subst u), coeff_subst' (can_subst v)]
  congr 1
  funext n
  by_cases hn : 3 ∣ n
  · rw [invisible hn hr, invisible hn hr]
  by_cases h : n < d
  · rw [he n h hn]
    simp
  have hdiv : X^i ∣ u-v := ⟨w, by rw [hu, add_sub_cancel_left]⟩
  have hb := TangentPrefix.monomial_bound hdiv (r := 0) (d := n) (by simp)
  simp only [pow_zero, mul_one] at hb
  have hc := X_pow_dvd_iff.mp hb m (by omega)
  rw [map_sub, sub_eq_zero] at hc
  rw [hc]


omit [CharP K 3] in
lemma remove_head (he : Quiet E d) :
    Quiet (E - C (coeff d E)*X^d) (d+1) := by
  intro n hn hr
  rw [map_sub, coeff_mul_X_pow']
  split
  · have : n = d := by omega
    rw [this, tsub_self, coeff_zero_eq_constantCoeff_apply, constantCoeff_C, sub_self]
  · rw [he n (by omega) hr, sub_zero]

/-- The coefficient at degree i+1 of the parameter changes by w(0).
The later coefficients of the two parameters are unrestricted. -/
theorem step (he : Quiet E d) (hi : 0 < i) (hv : v.constantCoeff = 1)
    (hu : u = v + X^i*w) (hr : ¬ 3 ∣ d+i) :
    coeff (d+i) (E.subst (X*u)) = coeff (d+i) (E.subst (X*v)) +
      (d : K)*coeff d E*w.constantCoeff := by
  have ht := earlier (remove_head he) hu (m := d+i) (by omega) hr
  rw [subst_sub (can_subst u), subst_sub (can_subst v),
    subst_mul (can_subst u), subst_mul (can_subst v),
    subst_pow (can_subst u), subst_pow (can_subst v),
    subst_X (can_subst u), subst_X (can_subst v), subst_C, subst_C] at ht
  change coeff (d+i) ((E.subst (X*u) : K⟦X⟧) - C (coeff d E)*(X*u)^d) =
    coeff (d+i) ((E.subst (X*v) : K⟦X⟧) - C (coeff d E)*(X*v)^d) at ht
  rw [map_sub, map_sub, coeff_C_mul, coeff_C_mul, mul_pow, mul_pow,
    Nat.add_comm d i, coeff_X_pow_mul, coeff_X_pow_mul] at ht
  obtain ⟨z, hz, hc⟩ := power_step hi hv hu d
  have hl := congrArg (coeff i) hz
  rw [map_sub, coeff_X_pow_mul', if_pos le_rfl, tsub_self, coeff_zero_eq_constantCoeff_apply,
    hc] at hl
  rw [Nat.add_comm d i, ← sub_add_cancel (coeff (i+d) (E.subst (X*u)))
    (coeff d E * coeff i (u^d)), ht, sub_eq_iff_eq_add.mp hl]
  ring


/-- Match projected coefficients strictly below N. -/
def Fits (N : ℕ) (f g : K⟦X⟧) : Prop :=
  ∀ m < N, ¬ 3 ∣ m → coeff m f = coeff m g

variable {G : K⟦X⟧}

theorem branch (he : Quiet E d) (hi : 0 < i) (hv : v.constantCoeff = 1)
    (hd : ¬ 3 ∣ d) (hne : coeff d E ≠ 0)
    (hf : Fits (d+i) (E.subst (X*v)) G) (w : K⟦X⟧) :
    Fits (d+i+1) (E.subst (X*(v+X^i*w))) G ↔
      3 ∣ d+i ∨ w.constantCoeff =
        (coeff (d+i) G - coeff (d+i) (E.subst (X*v))) / (d * coeff d E) := by
  have hmul : (d : K) * coeff d E ≠ 0 :=
    mul_ne_zero (mt (CharP.cast_eq_zero_iff K 3 _).mp hd) hne
  constructor
  · intro h
    by_cases hr : 3 ∣ d+i
    · exact Or.inl hr
    right
    have ht := h (d+i) (by omega) hr
    rw [step he hi hv (w := w) rfl hr] at ht
    rw [eq_div_iff hmul, mul_comm, ← ht, add_sub_cancel_left]
  · intro hc m hm hr
    by_cases hm' : m < d+i
    · rw [earlier he (v := v) (w := w) rfl hm' hr]
      exact hf m hm' hr
    have hmi : m = d+i := by omega
    subst m
    have ht := (eq_div_iff hmul).mp (hc.resolve_left hr)
    rw [step he hi hv (w := w) rfl hr, mul_comm ((d : K) * coeff d E), ht, add_sub_cancel]

theorem forced (he : Quiet E d) (hi : 0 < i) (hv : v.constantCoeff = 1)
    (hd : ¬ 3 ∣ d) (hne : coeff d E ≠ 0)
    (hf : Fits (d+i) (E.subst (X*v)) G) (hr : ¬ 3 ∣ d+i) :
    ∃! c : K, Fits (d+i+1) (E.subst (X*(v+X^i*C c))) G := by
  simp only [branch he hi hv hd hne hf, hr, false_or, constantCoeff_C]
  exact existsUnique_eq

theorem coverage (P : ℕ → ℕ → Prop)
    (mono : ∀ {e t E T}, e ≤ E → t ≤ T → P e t → P E T)
    (p₁ : P 6 120) (p₂ : P 4 123)
    (n₁ : ¬ P 324 119) (n₂ : ¬ P 5 122) (n₃ : ¬ P 3 324)
    {e t : ℕ} (he : e ≤ 324) (ht : t ≤ 324) :
    P e t ↔ (6 ≤ e ∧ 120 ≤ t) ∨ (4 ≤ e ∧ 123 ≤ t) := by
  constructor
  · intro hp
    have h₁ : ¬ t ≤ 119 := fun h => n₁ (mono he h hp)
    have h₂ : ¬ (e ≤ 5 ∧ t ≤ 122) := fun h => n₂ (mono h.1 h.2 hp)
    have h₃ : ¬ e ≤ 3 := fun h => n₃ (mono h ht hp)
    omega
  · rintro (h|h)
    · exact mono h.1 h.2 p₁
    · exact mono h.1 h.2 p₂

/-- Extend a single projected match by any finite length without changing
the parameter before relative index i. -/
theorem extend_match (he : Quiet E d) (hi : 0 < i) (hv : v.constantCoeff = 1)
    (hd : ¬ 3 ∣ d) (hne : coeff d E ≠ 0)
    (hf : Fits (d+i) (E.subst (X*v)) G) (r : ℕ) :
    ∃ u : K⟦X⟧, u.constantCoeff = 1 ∧ X^i ∣ u-v ∧ Fits (d+i+r) (E.subst (X*u)) G := by
  induction r with
  | zero => exact ⟨v, hv, by simp, hf⟩
  | succ r ih =>
    obtain ⟨u, hu, hdv, hm⟩ := ih
    rw [Nat.add_assoc d i r] at hm
    have hpos : 0 < i+r := by omega
    obtain ⟨c, hc⟩ : ∃ c : K, Fits (d+(i+r)+1) (E.subst (X*(u+X^(i+r)*C c))) G := by
      by_cases hr : 3 ∣ d+(i+r)
      · exact ⟨0, (branch he hpos hu hd hne hm _).mpr (.inl hr)⟩
      · exact (forced he hpos hu hd hne hm hr).exists
    refine ⟨u+X^(i+r)*C c, by simp [hu, zero_pow hpos.ne'], ?_, ?_⟩
    · rw [add_sub_right_comm]
      exact dvd_add hdv (dvd_mul_of_dvd_left (pow_dvd_pow _ (Nat.le_add_right i r)) _)
    · rwa [show d+i+r.succ = d+(i+r)+1 by omega]

end WittCarryAtlas.Binomial.TangentStep
