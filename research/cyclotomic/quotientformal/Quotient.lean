import Sharp
import Mathlib.RingTheory.PowerSeries.PiTopology

/-! Compatibility and integral limits of the two signed quotient towers at 3. -/
noncomputable section

open Filter Topology PowerSeries UniversalCarry SharpCarry
open scoped PowerSeries.WithPiTopology

namespace SignedQuotient

abbrev Row := ℕ → ℕ → ℤ_[3]

def Y : Series := 1 + X
def omegaRow (n : ℕ) : Series := Y^(3^n) - 1
def weightedRow (a : ℕ → ℤ_[3]) (m : ℕ) : Series :=
  ∑ j ∈ Finset.range m, C (a j) * Y^j
def theta (a : Row) (n : ℕ) := weightedRow (a n) (3^n)

/-- At each index of the intermediate level, the three entries above it
    sum to the negative of the entry two levels back. -/
def FiberTrace (a : Row) : Prop :=
  ∀ n i : ℕ, i < 3^(n+1) →
    a (n+2) i + a (n+2) (3^(n+1)+i) + a (n+2) ((3^(n+1)+3^(n+1))+i) =
      -a n (i % 3^n)

def Trace (Θ : ℕ → Series) : Prop :=
  ∀ n, omegaRow (n+1) ∣ Θ (n+2) + layer n * Θ n

theorem split_row (a : ℕ → ℤ_[3]) (m : ℕ) :
    weightedRow a (m*3) =
      ∑ j ∈ Finset.range m,
        (C (a j) + Y^m*C (a (m+j)) + (Y^m)^2*C (a (m+m+j))) * Y^j := by
  rw [weightedRow, show m*3 = m+m+m by omega, Finset.sum_range_add, Finset.sum_range_add]
  simp only [← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i _
  simp only [pow_add]
  ring

theorem fold_row (a : ℕ → ℤ_[3]) (m : ℕ) :
    Y^m - 1 ∣ weightedRow a (m*3) -
      weightedRow (fun j => a j + a (m+j) + a (m+m+j)) m := by
  rw [split_row, weightedRow, ← Finset.sum_sub_distrib]
  apply Finset.dvd_sum
  intro i _
  refine ⟨(C (a (m+i)) + (Y^m+1)*C (a (m+m+i))) * Y^i, ?_⟩
  simp only [map_add]
  ring

theorem repeat_row (a : ℕ → ℤ_[3]) (n : ℕ) :
    weightedRow (fun j => -a (j % 3^n)) (3^(n+1)) =
      -(layer n * weightedRow a (3^n)) := by
  rw [pow_succ, split_row, weightedRow, Finset.mul_sum, ← Finset.sum_neg_distrib]
  apply Finset.sum_congr rfl
  intro i hi
  simp only [Nat.add_assoc, Nat.add_mod_left, Nat.mod_eq_of_lt (Finset.mem_range.mp hi),
    map_neg, layer, Y]
  ring

theorem trace_of_fibers {a : Row} (h : FiberTrace a) : Trace (theta a) := by
  intro n
  have hf := fold_row (a (n+2)) (3^(n+1))
  have eq : weightedRow (fun i => a (n+2) i + a (n+2) (3^(n+1)+i) +
      a (n+2) (3^(n+1)+3^(n+1)+i)) (3^(n+1)) =
        weightedRow (fun j => -a n (j % 3^n)) (3^(n+1)) := by
    apply Finset.sum_congr rfl
    intro i hi
    dsimp
    rw [h n i (Finset.mem_range.mp hi)]
  rw [eq, repeat_row, sub_neg_eq_add, ← pow_succ] at hf
  exact hf

/-- Layers of the same parity as n, with layer k at conductor 3^(k+1). -/
def D : ℕ → Series
  | 0 => 1
  | 1 => layer 0
  | n+2 => D n * layer (n+1)

/-- Opposite factors below n. -/
def B : ℕ → Series
  | 0 => 1
  | n+1 => D n

def sign (n : ℕ) : Series := (-1)^(n/2+1)

theorem sign_step (n : ℕ) : sign (n+2) = -sign n := by
  unfold sign
  rw [show (n+2)/2+1 = n/2+1+1 by omega, pow_succ, mul_neg_one]

theorem D_succ (n : ℕ) : D (n+1) = B n * layer n := by
  cases n <;> simp only [D, B, one_mul]

theorem B_step (n : ℕ) : B (n+2) = B n * layer n := D_succ n

theorem D_constant (n : ℕ) : coeff 0 (D n) = 3^((n+1)/2) := by
  induction n using Nat.twoStepInduction with
  | zero => simp [D]
  | one => simp [D, layer_constant]
  | more n ih _ =>
    rw [D, coeff_zero_eq_constantCoeff_apply, map_mul, ← coeff_zero_eq_constantCoeff_apply,
      ← coeff_zero_eq_constantCoeff_apply, ih, layer_constant,
      show (n+2+1)/2 = (n+1)/2+1 by omega, pow_succ]

theorem D_ne (n : ℕ) : D n ≠ 0 := by
  intro hz
  have h := D_constant n
  rw [hz, map_zero] at h
  exact pow_ne_zero _ p_ne h.symm

theorem B_ne (n : ℕ) : B n ≠ 0 := by
  cases n with
  | zero => simp [B]
  | succ n => exact D_ne n

theorem cyclotomic_step (n : ℕ) :
    omegaRow (n+1) = omegaRow n * layer n := by
  rw [omegaRow, omegaRow, pow_succ, pow_mul]
  simp only [Y, layer]
  ring

theorem split_modulus (n : ℕ) : omegaRow n = B n * (X * D n) := by
  induction n with
  | zero => simp [omegaRow, Y, B, D]
  | succ n ih =>
    rw [cyclotomic_step, ih, D_succ, B]
    ring

theorem trace_modulus (n : ℕ) : omegaRow (n+1) = B (n+2) * (X * D n) := by
  rw [cyclotomic_step, split_modulus, B_step]
  ring

variable {Θ : ℕ → Series}

theorem opposite_dvd (h : Trace Θ) (n : ℕ) : B n ∣ Θ n := by
  induction n using Nat.twoStepInduction with
  | zero => exact one_dvd _
  | one => exact one_dvd _
  | more n ih _ =>
    obtain ⟨s,hs⟩ := h n
    obtain ⟨u,hu⟩ := ih
    refine ⟨X * D n * s - u, ?_⟩
    rw [eq_sub_of_add_eq hs, trace_modulus, hu, B_step]
    ring

def quotient (Θ : ℕ → Series) (n : ℕ) : Series := exactDiv (B n) (sign n * Θ n)

theorem quotient_spec (h : Trace Θ) (n : ℕ) :
    B n * quotient Θ n = sign n * Θ n :=
  div_spec (dvd_mul_of_dvd_right (opposite_dvd h n) _)

theorem compatible (h : Trace Θ) (n : ℕ) :
    X * D n ∣ quotient Θ (n+2) - quotient Θ n := by
  apply (mul_dvd_mul_iff_left (B_ne (n+2))).mp
  rw [← trace_modulus, mul_sub, quotient_spec h, sign_step]
  have eq : B (n+2) * quotient Θ n = layer n * (sign n * Θ n) := by
    rw [B_step, mul_comm (B n), mul_assoc, quotient_spec h]
  rw [eq, show -sign n * Θ (n+2) - layer n * (sign n * Θ n) =
    -sign n * (Θ (n+2) + layer n * Θ n) by ring]
  exact dvd_mul_of_dvd_right (h n) _


/-! A closedness and convergence argument for nested products.
    Growth is compatible with shifting the tower and dividing by its initial term. -/

def Grows (M : ℕ → Series) : Prop :=
  (∀ i, M i ≠ 0) ∧ ∀ i, ∃ k, M (i+1) = M i * layer k

def Refines (M P : ℕ → Series) : Prop := ∀ i, M i ∣ P (i+1) - P i

variable {M P : ℕ → Series}

theorem nested (g : Grows M) {i j : ℕ} (h : i ≤ j) : M i ∣ M j := by
  induction j, h using Nat.le_induction with
  | base => exact dvd_refl _
  | succ j _ ih =>
    obtain ⟨k,hk⟩ := g.2 j
    rw [hk]
    exact dvd_mul_of_dvd_left ih _

theorem refines_later (g : Grows M) (h : Refines M P) {i j : ℕ} (hij : i ≤ j) :
    M i ∣ P j - P i := by
  induction j, hij using Nat.le_induction with
  | base => simp
  | succ j hj ih =>
    rw [← sub_add_sub_cancel (P (j+1)) (P j) (P i)]
    exact dvd_add ((nested g hj).trans (h j)) ih

theorem cost (g : Grows M) (i : ℕ) : Cost 2 i (M i) := by
  induction i with
  | zero => exact cost_zero _ _
  | succ i ih =>
    obtain ⟨k,hk⟩ := g.2 i
    rw [hk]
    exact cost_product (by decide) ih
      (cost_layer k (by decide) (Nat.le_mul_of_pos_right _ (by positivity)))

/-- At a fixed degree j the product loses at most floor(j/2) trits. -/
theorem coefficient_bound (g : Grows M) {i : ℕ} {F : Series} (h : M i ∣ F)
    (j b : ℕ) (hb : b + j/2 ≤ i) : (3 : ℤ_[3])^b ∣ coeff j F := by
  obtain ⟨u,rfl⟩ := h
  have cf : Cost 2 i (M i * u) := cost_product (by decide) (cost g i) (cost_zero u 2)
  have d := (pow_dvd_pow (3 : ℤ_[3]) hb).trans (cf j)
  rw [pow_add, mul_dvd_mul_iff_right (pow_ne_zero _ p_ne)] at d
  exact d

theorem small {ε : ℝ} (hε : 0 < ε) : ∃ b : ℕ,
    ∀ z : ℤ_[3], (3 : ℤ_[3])^b ∣ z → ‖z‖ < ε := by
  have lt : ‖(3 : ℤ_[3])‖ < 1 := by
    simpa using (PadicInt.norm_lt_one_iff_dvd (p := 3) 3).mpr (by norm_num)
  obtain ⟨b,hb⟩ := exists_pow_lt_of_lt_one hε lt
  refine ⟨b, ?_⟩
  rintro _ ⟨z,rfl⟩
  rw [norm_mul, norm_pow]
  exact lt_of_le_of_lt (mul_le_of_le_one_right (by positivity) (PadicInt.norm_le_one z)) hb

theorem converges (g : Grows M) (h : Refines M P) :
    ∃ F, Tendsto P atTop (𝓝 F) := by
  have hc (j : ℕ) : CauchySeq (fun i => coeff j (P i)) := by
    rw [Metric.cauchySeq_iff']
    intro ε hε
    obtain ⟨b,hb⟩ := small hε
    refine ⟨b+j/2, ?_⟩
    intro i hi
    rw [dist_eq_norm, ← map_sub]
    exact hb _ (coefficient_bound g (refines_later g h hi) j b le_rfl)
  choose f hf using fun j => cauchySeq_tendsto_of_complete (hc j)
  refine ⟨PowerSeries.mk f, ?_⟩
  rw [WithPiTopology.tendsto_iff_coeff_tendsto]
  intro j
  simpa using hf j

theorem agreement_limit (g : Grows M) {F : Series} (h : ∀ i, M i ∣ F - P i) :
    Tendsto P atTop (𝓝 F) := by
  rw [WithPiTopology.tendsto_iff_coeff_tendsto]
  intro j
  rw [Metric.tendsto_atTop]
  intro ε hε
  obtain ⟨b,hb⟩ := small hε
  refine ⟨b+j/2, ?_⟩
  intro i hi
  rw [dist_comm, dist_eq_norm, ← map_sub]
  exact hb _ (coefficient_bound g (h i) j b hi)

/-- Taking quotients at a fixed level gives another tower of the same kind. -/
theorem tail_tower (g : Grows M) (h : Refines M P) (m : ℕ) :
    ∃ N Q : ℕ → Series, Grows N ∧ Refines N Q ∧
      ∀ i, P (i+m) - P m = M m * Q i := by
  choose N hN using fun i => nested g (Nat.le_add_left m i)
  choose Q hQ using fun i => refines_later g h (Nat.le_add_left m i)
  refine ⟨N,Q, ⟨?_,?_⟩, ?_, hQ⟩
  · intro i h0
    exact g.1 (i+m) (by rw [hN, h0, mul_zero])
  · intro i
    obtain ⟨k,hk⟩ := g.2 (i+m)
    refine ⟨k, mul_left_cancel₀ (g.1 m) ?_⟩
    rw [← hN, show i+1+m = i+m+1 by omega, hk, hN i, mul_assoc]
  · intro i
    apply (mul_dvd_mul_iff_left (g.1 m)).mp
    rw [← hN, mul_sub, ← hQ, ← hQ, sub_sub_sub_cancel_right, show i+1+m = i+m+1 by omega]
    exact h (i+m)

/-- Closedness here follows by converging the integral quotient tower itself. -/
theorem limit_congruence (g : Grows M) (h : Refines M P)
    {F : Series} (hf : Tendsto P atTop (𝓝 F)) (m : ℕ) :
    M m ∣ F - P m := by
  obtain ⟨N,Q,gn,hn,hq⟩ := tail_tower g h m
  obtain ⟨U,hu⟩ := converges gn hn
  refine ⟨U, ?_⟩
  have hs := ((tendsto_add_atTop_iff_nat m).mpr hf).sub (tendsto_const_nhds (x := P m))
  have heq : (fun i => P (i+m) - P m) = (fun i => M m * Q i) := funext hq
  rw [heq] at hs
  exact tendsto_nhds_unique hs (tendsto_const_nhds.mul hu)

theorem complete_tower (g : Grows M) (h : Refines M P) :
    ∃! F, ∀ i, M i ∣ F - P i := by
  obtain ⟨F,hf⟩ := converges g h
  exact ⟨F,limit_congruence g h hf,fun _ hx => tendsto_nhds_unique (agreement_limit g hx) hf⟩


/-! The branch starting at level s. Taking s = 1 and s = 2 gives the
    two signs in Pollack order. -/

def branch (Θ : ℕ → Series) (s i : ℕ) := quotient Θ (s+2*i)

theorem grows_D (s : ℕ) : Grows (fun i => D (s+2*i)) := by
  refine ⟨fun i => D_ne _, ?_⟩
  intro i
  exact ⟨s+2*i+1, by dsimp only; rw [show s+2*(i+1) = s+2*i+2 by omega, D]⟩

theorem grows_XD (s : ℕ) : Grows (fun i => X * D (s+2*i)) := by
  refine ⟨fun i => mul_ne_zero X_ne_zero (D_ne _), ?_⟩
  intro i
  obtain ⟨k,hk⟩ := (grows_D s).2 i
  refine ⟨k, ?_⟩
  dsimp only at hk ⊢
  rw [hk, mul_assoc]

theorem branch_refines (h : Trace Θ) (s : ℕ) :
    Refines (fun i => X * D (s+2*i)) (branch Θ s) := by
  intro i
  rw [branch, branch, show s+2*(i+1) = s+2*i+2 by omega]
  exact compatible h _

def Matches (Θ : ℕ → Series) (s : ℕ) (F : Series) : Prop :=
  ∀ i, D (s+2*i) ∣ F - branch Θ s i

theorem strong_iff_limit (h : Trace Θ) (s : ℕ) (F : Series) :
    (∀ i, X * D (s+2*i) ∣ F - branch Θ s i) ↔ Tendsto (branch Θ s) atTop (𝓝 F) :=
  ⟨agreement_limit (grows_XD s), limit_congruence (grows_XD s) (branch_refines h s)⟩

theorem matches_iff_limit (h : Trace Θ) (s : ℕ) (F : Series) :
    Matches Θ s F ↔ Tendsto (branch Θ s) atTop (𝓝 F) := by
  refine ⟨agreement_limit (grows_D s), ?_⟩
  intro hf i
  exact (dvd_mul_left _ _).trans ((strong_iff_limit h s F).mpr hf i)

theorem signed_limit (h : Trace Θ) (s : ℕ) : ∃! F, Matches Θ s F := by
  apply complete_tower (grows_D s)
  intro i
  exact (dvd_mul_left _ _).trans (branch_refines h s i)

theorem augmentation (h : Trace Θ) {s : ℕ} {F : Series} (hf : Matches Θ s F) (i : ℕ) :
    coeff 0 F = coeff 0 (branch Θ s i) := by
  obtain ⟨u,hu⟩ := (strong_iff_limit h s F).mpr ((matches_iff_limit h s F).mp hf) i
  apply sub_eq_zero.mp
  rw [← map_sub, hu, coeff_zero_eq_constantCoeff_apply]
  simp

theorem representative {s : ℕ} {F : Series} (hf : Matches Θ s F)
    (i : ℕ) {R : Series} (hr : D (s+2*i) ∣ R - branch Θ s i) :
    D (s+2*i) ∣ F - R := by
  simpa only [sub_sub_sub_cancel_right] using dvd_sub (hf i) hr

theorem extract {s r : ℕ} {F : Series} (hf : Matches Θ s F) (hz : Below r F)
    (i : ℕ) {R : Series} (hr : D (s+2*i) ∣ R - branch Θ s i) :
    success (D (s+2*i)) R r ∧
      (3 : ℤ_[3])^((s+2*i+1)/2) ∣ coeff r F - carry (D (s+2*i)) R r := by
  obtain ⟨U,hU⟩ := representative hf i hr
  have nd : coeff 0 (D (s+2*i)) ≠ 0 := (D_constant _).trans_ne (pow_ne_zero _ p_ne)
  have eq : F = R + D (s+2*i)*U := by rw [← hU, add_sub_cancel]
  rw [eq] at hz ⊢
  refine ⟨necessary nd hz, coeff r U, ?_⟩
  rw [(lift_value nd hz).2, D_constant, add_sub_cancel_left]

/-! Upgrading congruences at separate primitive layers without a CRT over ℤ₃. -/

theorem remove_X_pow {n : ℕ} {V : Series} (h : (3 : Series) ∣ X^n * V) :
    (3 : Series) ∣ V := by
  obtain ⟨U,hU⟩ := h
  refine ⟨PowerSeries.mk (fun j => coeff (j+n) U), PowerSeries.ext fun j => ?_⟩
  rw [← map_ofNat (C : ℤ_[3] →+* Series) 3, coeff_C_mul, coeff_mk]
  rw [← coeff_X_pow_mul V n j, hU, ← map_ofNat (C : ℤ_[3] →+* Series) 3, coeff_C_mul]

theorem remove_layer {k : ℕ} {V : Series} (h : (3 : Series) ∣ layer k * V) :
    (3 : Series) ∣ V := by
  obtain ⟨U,hU⟩ := layer_shape (A := ℤ_[3]) k
  rw [hU, map_ofNat, add_mul] at h
  apply remove_X_pow (n := 2*3^k)
  have d := dvd_sub h (dvd_mul_of_dvd_left (dvd_mul_right (3 : Series) U) V)
  simpa only [add_sub_cancel_right] using d

theorem remove_D {n : ℕ} {V : Series} (h : (3 : Series) ∣ D n * V) :
    (3 : Series) ∣ V := by
  induction n using Nat.twoStepInduction generalizing V with
  | zero => simpa [D] using h
  | one => exact remove_layer (k := 0) h
  | more n ih _ =>
    rw [D, mul_assoc] at h
    exact remove_layer (ih h)

theorem saturated {n : ℕ} {V : Series} (h : D n ∣ 3 * V) : D n ∣ V := by
  obtain ⟨U,hU⟩ := h
  obtain ⟨Z,hZ⟩ := remove_D (n := n) (V := U) (by rw [← hU]; exact dvd_mul_right _ _)
  have nz : (3 : Series) ≠ 0 := by
    intro he
    have e := congrArg (constantCoeff (R := ℤ_[3])) he
    simp only [map_ofNat, map_zero] at e
    exact p_ne e
  refine ⟨Z,mul_left_cancel₀ nz ?_⟩
  rw [hU,hZ]
  ring

theorem layer_mod_D (n : ℕ) : D n ∣ layer (n+1) - 3 := by
  let A := Y^(3^(n+1))
  have he : (layer (n+1) : Series) - 3 = omegaRow (n+1) * (A + 2) := by
    simp only [A, omegaRow, layer, Y]
    ring
  rw [he, trace_modulus]
  exact dvd_mul_of_dvd_left (dvd_mul_of_dvd_right (dvd_mul_left _ _) _) _

theorem join_layers {n : ℕ} {V : Series} (old : D n ∣ V) (top : layer (n+1) ∣ V) :
    D (n+2) ∣ V := by
  obtain ⟨U,rfl⟩ := top
  have d := dvd_sub old (dvd_mul_of_dvd_left (layer_mod_D n) U)
  rw [sub_mul, sub_sub_cancel] at d
  rw [D, mul_comm (D n)]
  exact mul_dvd_mul_left _ (saturated d)

def Primitive (Θ : ℕ → Series) (s : ℕ) (F : Series) : Prop :=
  ∀ i, layer (s+2*i) ∣ F - branch Θ (s+1) i

theorem primitive_iff (h : Trace Θ) {s : ℕ} (hs : s ≤ 1) (F : Series) :
    Primitive Θ s F ↔ Matches Θ (s+1) F := by
  constructor
  · intro hp i
    induction i with
    | zero =>
      have h0 := hp 0
      rcases (show s = 0 ∨ s = 1 by omega) with rfl|rfl
      · exact h0
      · simpa only [Nat.mul_zero, Nat.add_zero, D, one_mul] using h0
    | succ i ih =>
      have hprev : D (s+1+2*i) ∣ branch Θ (s+1) (i+1) - branch Θ (s+1) i :=
        (dvd_mul_left _ _).trans (branch_refines h _ _)
      have hd := dvd_sub ih hprev
      rw [sub_sub_sub_cancel_right] at hd
      rw [show s+1+2*(i+1) = s+1+2*i+2 by omega]
      apply join_layers hd
      rw [show s+1+2*i+1 = s+2*(i+1) by omega]
      exact hp _
  · intro hf i
    have hd := hf i
    rw [show s+1+2*i = s+2*i+1 by omega, D_succ] at hd
    exact (dvd_mul_left _ _).trans hd

/-- Fiber trace suffices for both signs. The primitive conditions refer
    to integral divisibility at individual layers, not analytic values. -/
theorem from_rows {a : Row} (h : FiberTrace a) {s : ℕ} (hs : s ≤ 1) :
    ∃! F, Primitive (theta a) s F := by
  have ht := trace_of_fibers h
  simp only [primitive_iff ht hs]
  exact signed_limit ht _


/-! Changing lifts in the original group rings does not change the limit. -/

def SameRows (Θ Ψ : ℕ → Series) : Prop :=
  ∀ n, omegaRow n ∣ Ψ n - Θ n

variable {Ψ : ℕ → Series}

theorem change_trace (h : Trace Θ) (same : SameRows Θ Ψ) : Trace Ψ := by
  intro n
  have ht : omegaRow (n+1) ∣ Ψ (n+2) - Θ (n+2) :=
    dvd_trans (by rw [cyclotomic_step (n+1)]; exact dvd_mul_right _ _) (same _)
  have hb : omegaRow (n+1) ∣ layer n * (Ψ n - Θ n) := by
    rw [cyclotomic_step, mul_comm (omegaRow n)]
    exact mul_dvd_mul_left _ (same n)
  convert dvd_add (h n) (dvd_add ht hb) using 1
  ring

theorem change_quotient (h : Trace Θ) (same : SameRows Θ Ψ) (n : ℕ) :
    X * D n ∣ quotient Ψ n - quotient Θ n := by
  apply (mul_dvd_mul_iff_left (B_ne n)).mp
  rw [← split_modulus, mul_sub, quotient_spec (change_trace h same), quotient_spec h, ← mul_sub]
  exact dvd_mul_of_dvd_right (same n) _

theorem change_limit (h : Trace Θ) (same : SameRows Θ Ψ) (s : ℕ) (F : Series) :
    Matches Θ s F ↔ Matches Ψ s F := by
  have hv (i : ℕ) : D (s+2*i) ∣ branch Ψ s i - branch Θ s i :=
    (dvd_mul_left _ _).trans (change_quotient h same _)
  constructor
  · intro hf i
    simpa only [sub_sub_sub_cancel_right] using dvd_sub (hf i) (hv i)
  · intro hf i
    simpa only [sub_add_sub_cancel] using dvd_add (hf i) (hv i)

/-- Positive exponents k+1 of the primitive factors in this sign, indexed
    by their zero-based k. The first sign starts at level one. -/
theorem both_signs {a : Row} (h : FiberTrace a) :
    (∃! Fplus, Primitive (theta a) 0 Fplus) ∧
    (∃! Fminus, Primitive (theta a) 1 Fminus) :=
  ⟨from_rows h (by decide), from_rows h (by decide)⟩


/-- Recover every group-ring row, including its augmentation. -/
def reconstruct (Fplus Fminus : Series) (n : ℕ) : Series :=
  sign n * B n * (if n%2 = 1 then Fplus else Fminus)

theorem exact_trace (Fplus Fminus : Series) : Trace (reconstruct Fplus Fminus) := by
  intro n
  have he : reconstruct Fplus Fminus (n+2) + layer n * reconstruct Fplus Fminus n = 0 := by
    rw [reconstruct, reconstruct, B_step, sign_step, Nat.add_mod_right]
    ring
  rw [he]
  exact dvd_zero _

theorem sign_sq (n : ℕ) : sign n * sign n = 1 := by
  rw [sign, ← mul_pow, neg_mul_neg, one_mul, one_pow]

theorem reconstruct_row (h : Trace Θ) (n : ℕ) {F : Series}
    (hf : X * D n ∣ F - quotient Θ n) :
    omegaRow n ∣ Θ n - sign n * B n * F := by
  have eq : sign n * B n * quotient Θ n = Θ n := by
    rw [mul_assoc, quotient_spec h, ← mul_assoc, sign_sq, one_mul]
  obtain ⟨U,hU⟩ := hf
  refine ⟨-sign n * U, ?_⟩
  rw [split_modulus, eq_add_of_sub_eq hU, mul_add, eq]
  ring

theorem trace_iff_reconstruction :
    Trace Θ ↔ ∃ Fplus Fminus, SameRows (reconstruct Fplus Fminus) Θ := by
  constructor
  · intro h
    obtain ⟨Fp,hp,_⟩ := complete_tower (grows_XD 1) (branch_refines h 1)
    obtain ⟨Fm,hm,_⟩ := complete_tower (grows_XD 0) (branch_refines h 0)
    refine ⟨Fp,Fm,?_⟩
    intro n
    rw [reconstruct]
    apply reconstruct_row h
    rcases Nat.mod_two_eq_zero_or_one n with he|he
    · rw [if_neg (show n%2 ≠ 1 by omega)]
      have ht := hm (n/2)
      rw [branch, show 0+2*(n/2) = n by omega] at ht
      exact ht
    · rw [if_pos he]
      have ht := hp (n/2)
      rw [branch, show 1+2*(n/2) = n by omega] at ht
      exact ht
  · rintro ⟨Fp,Fm,hs⟩
    exact change_trace (exact_trace Fp Fm) hs

theorem reconstruction_unique {Fp Fm Gp Gm : Series}
    (hf : SameRows (reconstruct Fp Fm) Θ) (hg : SameRows (reconstruct Gp Gm) Θ) :
    Fp = Gp ∧ Fm = Gm := by
  have he (n : ℕ) :
      D n ∣ (if n%2 = 1 then Fp else Fm) - (if n%2 = 1 then Gp else Gm) := by
    have d := dvd_sub (hg n) (hf n)
    rw [sub_sub_sub_cancel_left, reconstruct, reconstruct, ← mul_sub, split_modulus] at d
    have d' := dvd_mul_of_dvd_left d (sign n)
    rw [show ∀ z : Series, sign n * B n * z * sign n = B n * z from fun z => by
      calc
        _ = sign n * sign n * (B n * z) := by ring
        _ = _ := by rw [sign_sq, one_mul]] at d'
    exact (dvd_mul_left _ _).trans ((mul_dvd_mul_iff_left (B_ne n)).mp d')
  constructor
  · apply tendsto_nhds_unique (agreement_limit (P := fun _ => Gp) (grows_D 1) _) tendsto_const_nhds
    intro i
    simpa only [if_pos (show (1+2*i)%2 = 1 by omega)] using he (1+2*i)
  · apply tendsto_nhds_unique (agreement_limit (P := fun _ => Gm) (grows_D 0) _) tendsto_const_nhds
    intro i
    simpa only [if_neg (show (0+2*i)%2 ≠ 1 by omega)] using he (0+2*i)

theorem signed_pair_iff :
    Trace Θ ↔ ∃! F : Series × Series, SameRows (reconstruct F.1 F.2) Θ := by
  rw [trace_iff_reconstruction]
  constructor
  · rintro ⟨Fp,Fm,hf⟩
    exact ⟨(Fp,Fm),hf,fun _ hg => Prod.ext (reconstruction_unique hg hf).1
      (reconstruction_unique hg hf).2⟩
  · rintro ⟨F,hf,_⟩
    exact ⟨F.1,F.2,hf⟩

end SignedQuotient

#print axioms SignedQuotient.trace_of_fibers
#print axioms SignedQuotient.D_constant
#print axioms SignedQuotient.cyclotomic_step
#print axioms SignedQuotient.split_modulus
#print axioms SignedQuotient.trace_modulus
#print axioms SignedQuotient.opposite_dvd
#print axioms SignedQuotient.quotient_spec
#print axioms SignedQuotient.compatible
#print axioms SignedQuotient.refines_later
#print axioms SignedQuotient.coefficient_bound
#print axioms SignedQuotient.converges
#print axioms SignedQuotient.agreement_limit
#print axioms SignedQuotient.tail_tower
#print axioms SignedQuotient.limit_congruence
#print axioms SignedQuotient.complete_tower
#print axioms SignedQuotient.branch_refines
#print axioms SignedQuotient.strong_iff_limit
#print axioms SignedQuotient.matches_iff_limit
#print axioms SignedQuotient.signed_limit
#print axioms SignedQuotient.augmentation
#print axioms SignedQuotient.representative
#print axioms SignedQuotient.extract
#print axioms SignedQuotient.saturated
#print axioms SignedQuotient.layer_mod_D
#print axioms SignedQuotient.join_layers
#print axioms SignedQuotient.primitive_iff
#print axioms SignedQuotient.from_rows
#print axioms SignedQuotient.change_trace
#print axioms SignedQuotient.change_quotient
#print axioms SignedQuotient.change_limit
#print axioms SignedQuotient.both_signs
#print axioms SignedQuotient.exact_trace
#print axioms SignedQuotient.reconstruct_row
#print axioms SignedQuotient.trace_iff_reconstruction
#print axioms SignedQuotient.reconstruction_unique
#print axioms SignedQuotient.signed_pair_iff
