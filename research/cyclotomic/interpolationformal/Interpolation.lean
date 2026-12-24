import Quotient
import Mathlib.RingTheory.PowerSeries.Evaluation

/-! Primitive interpolation in the integral ternary power series ring. -/
noncomputable section
open Filter Topology PowerSeries UniversalCarry SharpCarry SignedQuotient
open scoped PowerSeries.WithPiTopology

namespace SignedInterpolation

section Kernel

variable {S : Type*} [CommRing S] [IsDomain S]
variable {ε : Series →+* S} {P F : Series}

/-- If the value vanishes then the constant coefficient cannot be a unit. -/
theorem constant_dvd (h : ε F = 0) : (3 : ℤ_[3]) ∣ constantCoeff F := by
  have hnu : ¬ IsUnit (constantCoeff F) := by
    intro hu
    have hv := (PowerSeries.isUnit_iff_constantCoeff.mpr hu).map ε
    rw [h] at hv
    exact not_isUnit_zero hv
  have hv := (PadicInt.norm_lt_one_iff_dvd (p := 3) (constantCoeff F)).mp
    (PadicInt.not_isUnit_iff.mp hnu)
  simpa using hv

/-- Each step uses only the first coefficient and cancellation at the nonzero argument. -/
theorem kernel_step (hx : ε X ≠ 0) (hc : coeff 0 P = 3) (hp : ε P = 0)
    (h : ε F = 0) : ∃ u : ℤ_[3], ∃ G : Series, F = P * C u + X * G ∧ ε G = 0 := by
  obtain ⟨u,hu⟩ := constant_dvd h
  rw [coeff_zero_eq_constantCoeff_apply] at hc
  have hxdiv : X ∣ F - P * C u := by
    rw [X_dvd_iff, map_sub, map_mul, constantCoeff_C, hc, hu, sub_self]
  obtain ⟨G,hg⟩ := hxdiv
  refine ⟨u,G,by rw [← hg]; ring,?_⟩
  have hm := congrArg ε hg
  rw [map_sub, map_mul, map_mul, h, hp, zero_mul, sub_zero] at hm
  exact (mul_eq_zero.mp hm.symm).resolve_left hx

theorem kernel_prefix (hx : ε X ≠ 0) (hc : coeff 0 P = 3) (hp : ε P = 0)
    (h : ε F = 0) (n : ℕ) : ∃ Q : Series, X^n ∣ F - P * Q := by
  induction n generalizing F with
  | zero => exact ⟨0,by simp⟩
  | succ n ih =>
    obtain ⟨u,G,hf,hg⟩ := kernel_step hx hc hp h
    obtain ⟨Q,R,hr⟩ := ih hg
    refine ⟨C u + X * Q, R, ?_⟩
    rw [hf, eq_add_of_sub_eq hr, pow_succ]
    ring

/-- Compatible prefixes are forced by the nonzero constant of the divisor. -/
theorem dvd_of_prefixes (hc : coeff 0 P ≠ 0) (h : ∀ n : ℕ, ∃ Q : Series, X^n ∣ F - P * Q) :
    P ∣ F := by
  choose Q hq using h
  let G := PowerSeries.mk fun j => coeff j (Q (j+1))
  have hg (n : ℕ) : Below n (G - Q n) := by
    intro j hj
    have hd : X^(j+1) ∣ P * (Q (j+1) - Q n) := by
      rw [mul_sub, ← sub_sub_sub_cancel_left _ _ F]
      exact dvd_sub ((pow_dvd_pow _ hj).trans (hq n)) (hq _)
    rw [map_sub, sub_eq_zero]
    rw [show G = PowerSeries.mk (fun i => coeff i (Q (i+1))) by rfl, coeff_mk]
    exact sub_eq_zero.mp (by rw [← map_sub]; exact cancel hc (X_pow_dvd_iff.mp hd) j (by omega))
  refine ⟨G, ?_⟩
  ext j
  have h1 := X_pow_dvd_iff.mp (hq (j+1)) j (by omega)
  have h2 := below_mul P (hg (j+1)) j (by omega)
  rw [mul_sub, map_sub] at h2
  rw [map_sub] at h1
  exact (sub_eq_zero.mp h1).trans (sub_eq_zero.mp h2).symm

theorem kernel_iff (hx : ε X ≠ 0) (hc : coeff 0 P = 3) (hp : ε P = 0) :
    ε F = 0 ↔ P ∣ F := by
  refine ⟨fun h => dvd_of_prefixes (hc.trans_ne p_ne) (kernel_prefix hx hc hp h), ?_⟩
  rintro ⟨Q,rfl⟩
  rw [map_mul, hp, zero_mul]

end Kernel

section Root

/-- Exact order 3^(k+1) expressed by the two successive powers. -/
def ExactRoot {S : Type*} [CommRing S] (ζ : S) (k : ℕ) : Prop :=
  ζ^(3^(k+1)) = 1 ∧ ζ^(3^k) ≠ 1

variable {S : Type*} [CommRing S] {ζ : S} {k : ℕ}

theorem order_three (h : ζ ^ 3 = 1) (hn : ζ ≠ 1) {m : ℕ} (hm : ζ^m = 1) :
    3 ∣ m := by
  have hzero : ζ^(m%3) = 1 := by
    calc
      _ = ζ^(m%3) * (ζ^3)^(m/3) := by rw [h, one_pow, mul_one]
      _ = 1 := by rw [← pow_mul, ← pow_add, Nat.mod_add_div, hm]
  have hr : m%3 = 0 ∨ m%3 = 1 ∨ m%3 = 2 := by omega
  rcases hr with hv|hv|hv
  · exact Nat.dvd_of_mod_eq_zero hv
  · rw [hv,pow_one] at hzero
    exact (hn hzero).elim
  · rw [hv] at hzero
    rw [show 3 = 2+1 from rfl, pow_succ, hzero, one_mul] at h
    exact (hn h).elim

theorem ExactRoot.dvd (hz : ExactRoot ζ k) {m : ℕ} (hm : ζ^m = 1) : 3^(k+1) ∣ m := by
  induction k generalizing ζ with
  | zero =>
    simp only [ExactRoot, pow_zero, pow_one] at hz
    exact order_three hz.1 hz.2 hm
  | succ k ih =>
    have hc : ExactRoot (ζ^3) k := by
      constructor
      · rw [← pow_mul, ← pow_succ']
        exact hz.1
      · rw [← pow_mul, ← pow_succ']
        exact hz.2
    obtain ⟨u,rfl⟩ := ih hc (by rw [← pow_mul, mul_comm, pow_mul, hm, one_pow])
    have h3 : (ζ^(3^(k+1)))^3 = 1 := by rw [← pow_mul, ← pow_succ]; exact hz.1
    rw [pow_succ _ (k+1)]
    exact mul_dvd_mul_left _ (order_three h3 hz.2 (by rw [← pow_mul,hm]))

theorem shift_power (ζ : S) (n : ℕ) :
    (3 : S) ∣ (ζ-1)^(3^n) - (ζ^(3^n)-1) := by
  induction n with
  | zero => simp
  | succ n ih =>
    obtain ⟨u,hu⟩ := ih
    rw [pow_succ, pow_mul, pow_mul, eq_add_of_sub_eq hu]
    let z := ζ^(3^n)
    refine ⟨9*u^3 + 9*u^2*z - 9*u^2 + 3*u*z^2 - 6*u*z + 3*u - z^2 + z, ?_⟩
    dsimp only [z]
    ring

theorem three_eval : HasEval (3 : ℤ_[3]) := by
  rw [hasEval_def, IsTopologicallyNilpotent, Metric.tendsto_atTop]
  intro δ hδ
  obtain ⟨n,hn⟩ := small hδ
  refine ⟨n, fun m hm => ?_⟩
  rw [dist_zero_right]
  exact hn _ (pow_dvd_pow _ hm)

variable [UniformSpace S] [IsLinearTopology S S]
variable {φ : ℤ_[3] →+* S}

theorem shift_eval (hφ : Continuous φ) {n : ℕ} (hz : ζ^(3^n) = 1) :
    HasEval (ζ-1) := by
  have h := shift_power ζ n
  rw [hz, sub_self, sub_zero] at h
  obtain ⟨v,hv⟩ := h
  have h3 : HasEval (3 : S) := by simpa only [map_ofNat] using (three_eval.map hφ)
  have ht : HasEval ((ζ-1)^(3^n)) := by rw [hv]; exact HasEval.mul_right v h3
  simp only [hasEval_def, IsTopologicallyNilpotent,
    atTop_basis.tendsto_iff IsLinearTopology.hasBasis_ideal, true_and]
  intro I hi
  obtain ⟨a,ha⟩ := IsTopologicallyNilpotent.exists_pow_mem_of_mem_nhds ht hi
  rw [← pow_mul] at ha
  refine ⟨3^n*a, fun m hm => ?_⟩
  obtain ⟨u,hu⟩ := pow_dvd_pow (ζ-1) hm
  rw [hu,mul_comm]
  exact I.mul_mem_left u ha

variable [IsUniformAddGroup S] [T2Space S] [CompleteSpace S]
    [IsTopologicalRing S]

def value (hφ : Continuous φ) (hz : ExactRoot ζ k) : Series →+* S :=
  eval₂Hom hφ (shift_eval hφ hz.1)

theorem value_sum (hφ : Continuous φ) (hz : ExactRoot ζ k) (F : Series) :
    HasSum (fun j => φ (coeff j F) * (ζ-1)^j) (value hφ hz F) := by
  rw [value, coe_eval₂Hom]
  exact hasSum_eval₂ hφ (shift_eval hφ hz.1) F

theorem at_X (hφ : Continuous φ) (hz : ExactRoot ζ k) :
    value hφ hz X = ζ-1 := by
  rw [value, coe_eval₂Hom, eval₂_X]

theorem at_Y (hφ : Continuous φ) (hz : ExactRoot ζ k) :
    value hφ hz Y = ζ := by
  rw [Y, map_add, map_one, at_X]
  ring

variable [IsDomain S]

theorem at_layer (hφ : Continuous φ) (hz : ExactRoot ζ k) :
    value hφ hz (layer k) = 0 := by
  have h := hz.1
  rw [pow_succ, pow_mul] at h
  apply (mul_eq_zero.mp (show (ζ^(3^k)-1) * value hφ hz (layer k) = 0 from ?_)).resolve_left
    (sub_ne_zero.mpr hz.2)
  change (ζ^(3^k)-1) * value hφ hz (1 + Y^(3^k) + (Y^(3^k))^2) = 0
  simp only [map_add, map_pow, map_one, at_Y]
  linear_combination h

theorem eval_iff (hφ : Continuous φ) (hz : ExactRoot ζ k) (F G : Series) :
    value hφ hz F = value hφ hz G ↔ layer k ∣ F - G := by
  have hx : value hφ hz X ≠ 0 := by
    rw [at_X]
    apply sub_ne_zero.mpr
    intro h
    exact hz.2 (by rw [h,one_pow])
  rw [← sub_eq_zero, ← map_sub, kernel_iff hx (layer_constant k) (at_layer hφ hz)]

omit [IsDomain S] in
theorem at_B (hφ : Continuous φ) (hz : ExactRoot ζ k) :
    value hφ hz (B (k+1)) ≠ 0 := by
  have h : value hφ hz (omegaRow k) ≠ 0 := by
    rw [omegaRow, map_sub, map_pow, at_Y, map_one]
    exact sub_ne_zero.mpr hz.2
  rw [B]
  intro bad
  apply h
  rw [split_modulus, map_mul, map_mul, bad, mul_zero, mul_zero]

omit [IsDomain S] in
theorem at_theta (hφ : Continuous φ) (hz : ExactRoot ζ k) (a : Row) (n : ℕ) :
    value hφ hz (theta a n) =
      ∑ j ∈ Finset.range (3^n), φ (a n j) * ζ^j := by
  rw [theta, weightedRow, map_sum]
  apply Finset.sum_congr rfl
  intro j _
  rw [map_mul, map_pow, at_Y, value, coe_eval₂Hom, eval₂_C]

/-- Cross-multiplied primitive interpolation on a raw row. -/
def InterpolatesAt (hφ : Continuous φ) (hz : ExactRoot ζ k) (a : Row) (F : Series) : Prop :=
  value hφ hz (B (k+1)) * value hφ hz F =
    (-1)^((k+1)/2+1) * ∑ j ∈ Finset.range (3^(k+1)), φ (a (k+1) j) * ζ^j

theorem interpolatesAt_iff (hφ : Continuous φ) (hz : ExactRoot ζ k) {a : Row}
    (ha : FiberTrace a) (F : Series) :
    InterpolatesAt hφ hz a F ↔ layer k ∣ F - quotient (theta a) (k+1) := by
  rw [InterpolatesAt, ← eval_iff hφ hz, ← mul_right_inj' (b := value hφ hz F) (at_B hφ hz)]
  rw [← map_mul (value hφ hz) (B (k+1)) (quotient _ _), quotient_spec (trace_of_fibers ha),
    map_mul, at_theta, sign, map_pow, map_neg, map_one]

variable {roots : ℕ → S}

/-- One primitive value suffices at each positive level of one parity. -/
def Interpolates (hφ : Continuous φ) (hz : ∀ k, ExactRoot (roots k) k)
    (a : Row) (s : ℕ) (F : Series) : Prop :=
  ∀ i, InterpolatesAt hφ (hz (s+2*i)) a F

theorem interpolates_iff (hφ : Continuous φ) (hz : ∀ k, ExactRoot (roots k) k)
    {a : Row} (ha : FiberTrace a) (s : ℕ) (F : Series) :
    Interpolates hφ hz a s F ↔ Primitive (theta a) s F := by
  simp only [Interpolates, Primitive, interpolatesAt_iff hφ _ ha, branch,
    show ∀ i, s+2*i+1 = s+1+2*i from fun _ => by omega]

theorem interpolation_unique (hφ : Continuous φ) (hz : ∀ k, ExactRoot (roots k) k)
    {a : Row} (ha : FiberTrace a) {s : ℕ} (hs : s ≤ 1) :
    ∃! F, Interpolates hφ hz a s F := by
  simp only [interpolates_iff hφ hz ha]
  exact from_rows ha hs

theorem interpolates_limit (hφ : Continuous φ) (hz : ∀ k, ExactRoot (roots k) k)
    {a : Row} (ha : FiberTrace a) {s : ℕ} (hs : s ≤ 1) (F : Series) :
    Interpolates hφ hz a s F ↔ Tendsto (branch (theta a) (s+1)) atTop (𝓝 F) := by
  rw [interpolates_iff hφ hz ha, primitive_iff (trace_of_fibers ha) hs,
    matches_iff_limit (trace_of_fibers ha)]

/-- Identifying a pair via its primitive values recovers the augmentation as well. -/
theorem pair_iff (hφ : Continuous φ) (hz : ∀ k, ExactRoot (roots k) k)
    {a : Row} (ha : FiberTrace a) (Fp Fm : Series) :
    (Interpolates hφ hz a 0 Fp ∧ Interpolates hφ hz a 1 Fm) ↔
      SameRows (reconstruct Fp Fm) (theta a) := by
  have ht := trace_of_fibers ha
  have backward (P M : Series) (same : SameRows (reconstruct P M) (theta a)) :
      Interpolates hφ hz a 0 P ∧ Interpolates hφ hz a 1 M := by
    have onrow (k : ℕ) :
        InterpolatesAt hφ (hz k) a (if (k+1)%2 = 1 then P else M) := by
      obtain ⟨U,hU⟩ := same (k+1)
      let ε := value hφ (hz k)
      have he := congrArg ε hU
      rw [cyclotomic_step, map_mul, map_mul, show ε (layer k) = 0 from at_layer hφ (hz k),
        mul_zero, zero_mul, map_sub, sub_eq_zero] at he
      rw [InterpolatesAt, ← at_theta hφ (hz k), show value hφ (hz k) = ε by rfl, he, reconstruct,
        map_mul, map_mul, sign, map_pow, map_neg, map_one]
      have hs := congrArg ε (sign_sq (k+1))
      rw [map_mul, sign, map_pow, map_neg, map_one] at hs
      rw [← mul_assoc, ← mul_assoc, hs, one_mul]
    constructor
    · intro i
      simpa only [if_pos (show (0+2*i+1)%2 = 1 by omega)] using onrow (0+2*i)
    · intro i
      simpa only [if_neg (show (1+2*i+1)%2 ≠ 1 by omega)] using onrow (1+2*i)
  refine ⟨?_, backward Fp Fm⟩
  rintro ⟨hp,hm⟩
  obtain ⟨P,M,same⟩ := trace_iff_reconstruction.mp ht
  have hj := backward P M same
  have ep := (interpolation_unique hφ hz ha (by decide : 0 ≤ 1)).unique hp hj.1
  have em := (interpolation_unique hφ hz ha (by decide : 1 ≤ 1)).unique hm hj.2
  rwa [ep,em]

theorem unit_nonvanishing (hφ : Continuous φ) (hz : ExactRoot ζ k)
    {F : Series} {j : ℕ} (hj : j < 2*3^k) (hu : IsUnit (coeff j F)) :
    value hφ hz F ≠ 0 := by
  intro h
  have hd := (eval_iff hφ hz F 0).mp (by rwa [map_zero])
  rw [sub_zero] at hd
  obtain ⟨Q,hQ⟩ := hd
  obtain ⟨P,hP⟩ := layer_shape (A := ℤ_[3]) k
  have hzj : coeff j (X^(2*3^k)*Q) = 0 :=
    X_pow_dvd_iff.mp (dvd_mul_right _ _) j hj
  rw [hQ,hP,add_mul,map_add,hzj,zero_add,mul_assoc,coeff_C_mul] at hu
  exact p_nonunit (isUnit_of_mul_isUnit_left hu)

theorem character_nonvanishing (hφ : Continuous φ) (hz : ExactRoot ζ k)
    {a : Row} {F : Series} (h : InterpolatesAt hφ hz a F)
    {j : ℕ} (hj : j < 2*3^k) (hu : IsUnit (coeff j F)) :
    (∑ i ∈ Finset.range (3^(k+1)), φ (a (k+1) i) * ζ^i) ≠ 0 := by
  intro bad
  rw [InterpolatesAt,bad,mul_zero] at h
  exact mul_ne_zero (at_B hφ hz) (unit_nonvanishing hφ hz hj hu) h

end Root

section Arithmetic

/-- A paired, real-period normalized symbol with trace eigenvalue zero. -/
structure Symbol where
  f : ℚ → ℤ_[3]
  periodic : ∀ x : ℚ, f (x+1) = f x
  hecke : ∀ x : ℚ, f (x/3) + f ((x+1)/3) + f ((x+2)/3) = -f (3*x)

def Symbol.rows (s : Symbol) : Row :=
  fun n i => s.f ((4:ℚ)^i / 3^(n+1))

theorem Symbol.period (s : Symbol) (x : ℚ) (d : ℕ) : s.f (x+d) = s.f x := by
  induction d with
  | zero => simp
  | succ d ih => rw [Nat.cast_succ, ← add_assoc, s.periodic, ih]

theorem residue (i : ℕ) : ∃ v : ℕ, 4^i = 1 + 3*v := by
  induction i with
  | zero => exact ⟨0,by simp⟩
  | succ i ih =>
    obtain ⟨v,h⟩ := ih
    exact ⟨1+4*v,by rw [pow_succ,h]; ring⟩

theorem generator (n : ℕ) :
    ∃ u : ℕ, 4^(3^n) = 1 + 3^(n+1) + 3^(n+2)*u := by
  induction n with
  | zero => exact ⟨0,by decide⟩
  | succ n ih =>
    obtain ⟨u,hu⟩ := ih
    refine ⟨u + 3^n*(1+3*u)^2 + (3^n)^2*(1+3*u)^3,?_⟩
    rw [pow_succ, pow_mul, hu]
    ring

theorem child (k i : ℕ) :
    ∃ v : ℕ, 4^(3^k+i) = 4^i + 3^(k+1) + 3^(k+2)*v := by
  obtain ⟨u,hu⟩ := generator k
  obtain ⟨v,hv⟩ := residue i
  refine ⟨v+u*4^i,?_⟩
  rw [pow_add,hu,hv]
  ring

theorem children (k i : ℕ) :
    ∃ v : ℕ, 4^((3^k+3^k)+i) = 4^i + 2*3^(k+1) + 3^(k+2)*v := by
  obtain ⟨u,hu⟩ := child k i
  obtain ⟨v,hv⟩ := child k (3^k+i)
  refine ⟨u+v,?_⟩
  rw [add_assoc,hv,hu]
  ring

theorem reduce_index (n i : ℕ) :
    ∃ v : ℕ, 4^i = 4^(i%3^n) + 3^(n+1)*v := by
  induction i using Nat.strong_induction_on with
  | h i ih =>
    by_cases h : i < 3^n
    · exact ⟨0,by rw [Nat.mod_eq_of_lt h];simp⟩
    have hn : 0 < 3^n := by positivity
    obtain ⟨u,hu⟩ := ih (i-3^n) (by omega)
    obtain ⟨v,hv⟩ := child n (i-3^n)
    rw [Nat.add_sub_of_le (by omega : 3^n ≤ i)] at hv
    rw [← Nat.mod_eq_sub_mod (by omega : 3^n ≤ i)] at hu
    refine ⟨u+1+3*v, ?_⟩
    rw [hv,hu]
    ring

theorem Symbol.fiberTrace (s : Symbol) : FiberTrace s.rows := by
  intro n i _
  obtain ⟨u,hu⟩ := child (n+1) i
  obtain ⟨v,hv⟩ := children (n+1) i
  obtain ⟨w,hw⟩ := reduce_index n i
  let x := (4:ℚ)^i / 3^(n+2)
  have h1 : (4:ℚ)^(3^(n+1)+i) / 3^(n+2+1) = (x+1)/3 + u := by
    have h := congrArg (Nat.cast : ℕ → ℚ) hu
    push_cast at h
    rw [h]
    dsimp only [x]
    field_simp
    ring
  have h2 : (4:ℚ)^(3^(n+1)+3^(n+1)+i) / 3^(n+2+1) = (x+2)/3 + v := by
    have h := congrArg (Nat.cast : ℕ → ℚ) hv
    push_cast at h
    rw [h]
    dsimp only [x]
    field_simp
    ring
  have h3 : 3*x = (4:ℚ)^(i%3^n) / 3^(n+1) + w := by
    have h := congrArg (Nat.cast : ℕ → ℚ) hw
    push_cast at h
    dsimp only [x]
    rw [h]
    field_simp
    ring
  have h0 : (4:ℚ)^i / 3^(n+2+1) = x/3 := by
    dsimp only [x]
    rw [pow_succ, div_div]
  simp only [Symbol.rows, h0, h1, h2, s.period, s.hecke, h3]

end Arithmetic

section Identification

variable {S : Type*} [CommRing S] [UniformSpace S] [IsLinearTopology S S]
    [IsUniformAddGroup S] [T2Space S] [CompleteSpace S] [IsTopologicalRing S]
    [IsDomain S] {φ : ℤ_[3] →+* S} {roots : ℕ → S}

/-- A paired periodic symbol satisfying the zero-eigenvalue Hecke law has
    a unique pair of integral signed interpolants. -/
theorem Symbol.interpolation (s : Symbol) (hφ : Continuous φ)
    (hz : ∀ k, ExactRoot (roots k) k) :
    ∃! F : Series × Series,
      Interpolates hφ hz s.rows 0 F.1 ∧ Interpolates hφ hz s.rows 1 F.2 := by
  simp only [pair_iff hφ hz s.fiberTrace]
  exact signed_pair_iff.mp (trace_of_fibers s.fiberTrace)

/-- Any two integral analytic candidates satisfying primitive interpolation
    coincide with the signed pair determined by the raw rows. -/
theorem Symbol.identify (s : Symbol) (hφ : Continuous φ)
    (hz : ∀ k, ExactRoot (roots k) k) {Fp Fm Gp Gm : Series}
    (hp : Interpolates hφ hz s.rows 0 Fp) (hm : Interpolates hφ hz s.rows 1 Fm)
    (hg : SameRows (reconstruct Gp Gm) (theta s.rows)) :
    Fp = Gp ∧ Fm = Gm :=
  reconstruction_unique ((pair_iff hφ hz s.fiberTrace Fp Fm).mp ⟨hp,hm⟩) hg

theorem Symbol.carry_from_values (s : Symbol) (hφ : Continuous φ)
    (hz : ∀ k, ExactRoot (roots k) k) {F : Series} {a r : ℕ} (ha : a ≤ 1)
    (hf : Interpolates hφ hz s.rows a F) (hzr : Below r F)
    (i : ℕ) {R : Series} (hr : D (a+1+2*i) ∣ R - branch (theta s.rows) (a+1) i) :
    success (D (a+1+2*i)) R r ∧
      (3 : ℤ_[3])^((a+1+2*i+1)/2) ∣ coeff r F - carry (D (a+1+2*i)) R r := by
  have h := (primitive_iff (trace_of_fibers s.fiberTrace) ha F).mp
    ((interpolates_iff hφ hz s.fiberTrace a F).mp hf)
  exact SignedQuotient.extract h hzr i hr

variable {K : Type*} [Field K] [TopologicalSpace K] [T2Space K]
    {ψ : S →+* K} {ζ : S} {k : ℕ}

omit [IsDomain S] in
theorem field_sum (hφ : Continuous φ) (hz : ExactRoot ζ k) (hψ : Continuous ψ)
    (F : Series) :
    (∑' j, ψ (φ (coeff j F)) * (ψ ζ - 1)^j) = ψ (value hφ hz F) := by
  simpa only [Function.comp_apply, map_mul, map_pow, map_sub, map_one] using ((value_sum hφ hz F).map ψ hψ).tsum_eq

theorem field_eval_iff (hφ : Continuous φ) (hz : ExactRoot ζ k) (hψ : Continuous ψ)
    (hi : Function.Injective ψ) (F G : Series) :
    (∑' j, ψ (φ (coeff j F)) * (ψ ζ - 1)^j) = (∑' j, ψ (φ (coeff j G)) * (ψ ζ - 1)^j) ↔
      layer k ∣ F - G := by
  rw [field_sum hφ hz hψ, field_sum hφ hz hψ, hi.eq_iff, eval_iff]

omit [IsDomain S] in
theorem field_at_iff (hφ : Continuous φ) (hz : ExactRoot ζ k) (hψ : Continuous ψ)
    (hi : Function.Injective ψ) (a : Row) (F : Series) :
    (∑' j, ψ (φ (coeff j F)) * (ψ ζ - 1)^j) =
      ((-1)^((k+1)/2+1) * ∑ j ∈ Finset.range (3^(k+1)), ψ (φ (a (k+1) j)) * (ψ ζ)^j) /
        ψ (value hφ hz (B (k+1))) ↔ InterpolatesAt hφ hz a F := by
  have hn : ψ (value hφ hz (B (k+1))) ≠ 0 := by
    rw [← map_zero ψ]
    exact fun h => at_B hφ hz (hi h)
  rw [field_sum hφ hz hψ, eq_div_iff hn, mul_comm, InterpolatesAt]
  conv_rhs => rw [← hi.eq_iff]
  simp only [map_mul, map_sum, map_pow, map_neg, map_one]

def FieldInterpolation (ψ : S →+* K) (hφ : Continuous φ) (hz : ∀ k, ExactRoot (roots k) k)
    (a : Row) (b : ℕ) (F : Series) : Prop :=
  ∀ i, let k := b + 2*i
       (∑' j, ψ (φ (coeff j F)) * (ψ (roots k) - 1)^j) =
         ((-1)^((k+1)/2+1) * ∑ j ∈ Finset.range (3^(k+1)), ψ (φ (a (k+1) j)) * (ψ (roots k))^j) /
           ψ (value hφ (hz k) (B (k+1)))

theorem Symbol.field_pair_iff (s : Symbol) (hφ : Continuous φ)
    (hz : ∀ k, ExactRoot (roots k) k) (hψ : Continuous ψ) (hi : Function.Injective ψ)
    (Fp Fm : Series) :
    (FieldInterpolation ψ hφ hz s.rows 0 Fp ∧ FieldInterpolation ψ hφ hz s.rows 1 Fm) ↔
      SameRows (reconstruct Fp Fm) (theta s.rows) := by
  simp only [FieldInterpolation, field_at_iff hφ _ hψ hi]
  exact pair_iff hφ hz s.fiberTrace Fp Fm

theorem Symbol.field_interpolation (s : Symbol) (hφ : Continuous φ)
    (hz : ∀ k, ExactRoot (roots k) k) (hψ : Continuous ψ) (hi : Function.Injective ψ) :
    ∃! F : Series × Series,
      FieldInterpolation ψ hφ hz s.rows 0 F.1 ∧ FieldInterpolation ψ hφ hz s.rows 1 F.2 := by
  simp only [s.field_pair_iff hφ hz hψ hi]
  exact signed_pair_iff.mp (trace_of_fibers s.fiberTrace)

end Identification

end SignedInterpolation

#print axioms SignedInterpolation.constant_dvd
#print axioms SignedInterpolation.kernel_step
#print axioms SignedInterpolation.kernel_prefix
#print axioms SignedInterpolation.dvd_of_prefixes
#print axioms SignedInterpolation.kernel_iff
#print axioms SignedInterpolation.order_three
#print axioms SignedInterpolation.ExactRoot.dvd
#print axioms SignedInterpolation.shift_power
#print axioms SignedInterpolation.three_eval
#print axioms SignedInterpolation.shift_eval
#print axioms SignedInterpolation.value_sum
#print axioms SignedInterpolation.at_X
#print axioms SignedInterpolation.at_Y
#print axioms SignedInterpolation.at_layer
#print axioms SignedInterpolation.eval_iff
#print axioms SignedInterpolation.at_B
#print axioms SignedInterpolation.at_theta
#print axioms SignedInterpolation.interpolatesAt_iff
#print axioms SignedInterpolation.interpolates_iff
#print axioms SignedInterpolation.interpolation_unique
#print axioms SignedInterpolation.interpolates_limit
#print axioms SignedInterpolation.pair_iff
#print axioms SignedInterpolation.unit_nonvanishing
#print axioms SignedInterpolation.character_nonvanishing
#print axioms SignedInterpolation.Symbol.period
#print axioms SignedInterpolation.residue
#print axioms SignedInterpolation.generator
#print axioms SignedInterpolation.child
#print axioms SignedInterpolation.children
#print axioms SignedInterpolation.reduce_index
#print axioms SignedInterpolation.Symbol.fiberTrace
#print axioms SignedInterpolation.Symbol.interpolation
#print axioms SignedInterpolation.Symbol.identify
#print axioms SignedInterpolation.Symbol.carry_from_values
#print axioms SignedInterpolation.field_sum
#print axioms SignedInterpolation.field_eval_iff
#print axioms SignedInterpolation.field_at_iff
#print axioms SignedInterpolation.Symbol.field_pair_iff
#print axioms SignedInterpolation.Symbol.field_interpolation
