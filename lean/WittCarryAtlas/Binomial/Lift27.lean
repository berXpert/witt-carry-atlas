import WittCarryAtlas.Ternary.OpposedPrecision
import Mathlib.LinearAlgebra.Quotient.Basic

/-! # The actual-minus-formal residual on arbitrary ternary jets

V n retains coefficients 0 through n−1. No realization by words is assumed.
-/
noncomputable section
open Polynomial
namespace WittCarryAtlas.Binomial.Lift27
open Witt Ternary
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {u a : 𝔽} {m n : ℕ} {p f : 𝒫}

def tail (n : ℕ) : Submodule 𝔽 𝒫 where
  carrier := {p | Van p n}
  zero_mem' := Van.zero _
  add_mem' := fun hp hq => Van.add hp hq
  smul_mem' := by
    intro a p hp
    rw [← C_mul']
    exact Van.left hp _

abbrev V (n : ℕ) := 𝒫 ⧸ tail n
def jet (n : ℕ) := (tail n).mkQ

theorem onto (n : ℕ) : Function.Surjective (jet n) := (tail n).mkQ_surjective

theorem zero_iff : jet n p = 0 ↔ Van p n := by
  rw [← map_zero (jet n)]
  change (Submodule.Quotient.mk p : V n) = Submodule.Quotient.mk 0 ↔ _
  rw [Submodule.Quotient.eq,sub_zero]
  rfl

def raw (u : 𝔽) : 𝒫 →ₗ[𝔽] 𝒫 where
  toFun p := C u*p-p^3
  map_add' := by intro p q; rw [add_pow_char]; ring
  map_smul' := by
    intro a p
    change C u*(a • p)-(a • p)^3 = a • (C u*p-p^3)
    rw [← C_mul',← C_mul',mul_pow,cube_const]
    ring

theorem raw_apply (u : 𝔽) (p : 𝒫) : raw u p = C u*p-p^3 := rfl

theorem raw_const (u a : 𝔽) : raw u (C a) = C ((u-1)*a) := by
  rw [raw_apply,cube_const,map_mul,map_sub,map_one]
  ring

def R (u : 𝔽) (n : ℕ) : V n →ₗ[𝔽] V n :=
  (tail n).mapQ (tail n) (raw u) (by
    intro p hp
    have hv : Van p n := hp
    exact (hv.left (C u)).sub ((hv.pow 3).cut (by omega)))

theorem R_jet (u : 𝔽) (n : ℕ) (p : 𝒫) : R u n (jet n p) = jet n (raw u p) := rfl

def constants (n : ℕ) : 𝔽 →ₗ[𝔽] V n :=
  (jet n).comp
    ({ toFun := C
       map_add' := map_add C
       map_smul' := by intro a b; change C (a*b) = a • C b; rw [map_mul,← C_mul'] } :
       𝔽 →ₗ[𝔽] 𝒫)

def read0 (hn : 0 < n) : V n →ₗ[𝔽] 𝔽 :=
  (tail n).liftQ
    ({ toFun := fun p => p.coeff 0
       map_add' := by intro p q; exact coeff_add _ _ _
       map_smul' := by intro a p; exact coeff_smul _ _ _ } : 𝒫 →ₗ[𝔽] 𝔽)
    (fun p hp => le_order_iff.mp (show Van p n from hp) 0 hn)

theorem read_jet (hn : 0 < n) (p : 𝒫) : read0 hn (jet n p) = p.coeff 0 := rfl

theorem split (hn : 0 < n) : Function.LeftInverse (read0 hn) (constants n) := by
  intro a
  exact coeff_C_zero

theorem scalar (hn : 0 < n) (u : 𝔽) (v : V n) :
    read0 hn (R u n v) = (u-1)*read0 hn v := by
  obtain ⟨p,rfl⟩ := onto n v
  rw [R_jet,read_jet,read_jet,raw_apply,coeff_sub,coeff_C_mul,
    coeff_zero_eq_eval_zero (p^3),eval_pow,← coeff_zero_eq_eval_zero,
    show (p.coeff 0)^3 = p.coeff 0 from (show ∀ a : 𝔽, a^3 = a by decide) _]
  ring

private theorem van_one (h : p.coeff 0 = 0) : Van p 1 :=
  le_order_iff.mpr fun i hi => by rwa [show i = 0 by omega]

private theorem unitC (hu : u ≠ 0) : (C u : 𝒫)*C u = 1 := by
  rw [← map_mul,← sq,unit_sq hu,map_one]

/-- No nonzero positive-order jet is killed by either unit residual. -/
theorem positive (hu : u ≠ 0) (hp : Van p 1) (hr : Van (raw u p) n) : Van p n := by
  induction n with
  | zero => simp [Van]
  | succ n ih =>
    by_cases hz : n = 0
    · subst n; exact hp
    have h := ih (hr.cut (by omega))
    have hv := hr.add ((h.pow 3).cut (show n+1 ≤ 3*n by omega))
    rw [raw_apply,sub_add_cancel] at hv
    have h1 := hv.left (C u)
    rwa [← mul_assoc,unitC hu,one_mul] at h1

/-- Adding u times the error cubes the remaining error, up to a unit. -/
theorem solve (hu : u ≠ 0) (ha : p.coeff 0 = (u-1)*a) (n : ℕ) :
    ∃ q, Van (p-raw u q) n := by
  induction n with
  | zero => exact ⟨0,by simp [Van]⟩
  | succ n ih =>
    by_cases hz : n = 0
    · subst n
      exact ⟨C a,van_one (by rw [raw_const,coeff_sub,coeff_C_zero,ha,sub_self])⟩
    obtain ⟨q,hq⟩ := ih
    refine ⟨q+C u*(p-raw u q),?_⟩
    rw [map_add,raw_apply u (C u*(p-raw u q)),← mul_assoc,unitC hu,one_mul]
    convert ((hq.left (C u)).pow 3).cut (show n+1 ≤ 3*n by omega) using 1
    ring

theorem kernel (hn : 0 < n) (hu : u ≠ 0) (v : V n) :
    R u n v = 0 ↔ ∃ a, (u-1)*a = 0 ∧ v = constants n a := by
  constructor
  · intro hv
    have hc := scalar hn u v
    rw [hv,map_zero] at hc
    refine ⟨read0 hn v,hc.symm,?_⟩
    obtain ⟨p,rfl⟩ := onto n v
    rw [read_jet] at hc ⊢
    change jet n p = jet n (C (p.coeff 0))
    rw [← sub_eq_zero,← map_sub,zero_iff]
    apply positive hu (van_one (by rw [coeff_sub,coeff_C_zero,sub_self]))
    rw [map_sub,raw_const,← hc,map_zero,sub_zero]
    exact zero_iff.mp hv
  · rintro ⟨a,ha,rfl⟩
    change jet n (raw u (C a)) = 0
    rw [raw_const,ha,map_zero,map_zero]

theorem image (hn : 0 < n) (hu : u ≠ 0) (v : V n) :
    v ∈ LinearMap.range (R u n) ↔ ∃ a, read0 hn v = (u-1)*a := by
  constructor
  · rintro ⟨q,rfl⟩
    exact ⟨_,scalar hn _ _⟩
  · obtain ⟨p,rfl⟩ := onto n v
    rintro ⟨a,ha⟩
    obtain ⟨q,hq⟩ := solve hu (p:=p) ha n
    refine ⟨jet n q,?_⟩
    rw [R_jet,eq_comm,← sub_eq_zero,← map_sub,zero_iff]
    exact hq

theorem exact_one (hn : 0 < n) :
    Function.Injective (constants n) ∧
    LinearMap.range (constants n) = LinearMap.ker (R 1 n) ∧
    LinearMap.range (R 1 n) = LinearMap.ker (read0 hn) ∧
    Function.Surjective (read0 hn) := by
  refine ⟨(split hn).injective,?_,?_,(split hn).surjective⟩
  · ext v
    rw [LinearMap.mem_ker,kernel hn one_ne_zero]
    simp [LinearMap.mem_range,eq_comm]
  · ext v
    rw [LinearMap.mem_ker,image hn one_ne_zero]
    simp

theorem negative (hn : 0 < n) : Function.Bijective (R (-1) n) := by
  constructor
  · intro v w he
    have hh := (kernel hn (by decide : (-1:𝔽) ≠ 0) (v-w)).mp
      (by rw [map_sub,he,sub_self])
    obtain ⟨a,ha,hv⟩ := hh
    rw [show (-1:𝔽)-1 = 1 by decide,one_mul] at ha
    rw [ha,map_zero] at hv
    exact sub_eq_zero.mp hv
  · intro v
    apply (image hn (by decide : (-1:𝔽) ≠ 0) v).mpr
    exact ⟨read0 hn v,by rw [show (-1:𝔽)-1 = 1 by decide,one_mul]⟩

def cut (h : m ≤ n) : V n →ₗ[𝔽] V m :=
  Submodule.factor (show tail n ≤ tail m from fun _ hp => Van.cut hp h)

theorem cut_onto (h : m ≤ n) : Function.Surjective (cut h) := by
  intro v
  obtain ⟨p,rfl⟩ := onto m v
  exact ⟨jet n p,rfl⟩

theorem forget (h : m ≤ n) (u : 𝔽) :
    (cut h).comp (R u n) = (R u m).comp (cut h) := by
  apply LinearMap.ext
  intro v
  obtain ⟨p,rfl⟩ := onto n v
  rfl

theorem endpoints (h : m ≤ n) (hm : 0 < m) :
    (cut h).comp (constants n) = constants m ∧ (read0 hm).comp (cut h) = read0 (hm.trans_le h) := by
  refine ⟨rfl,?_⟩
  apply LinearMap.ext
  intro v
  obtain ⟨p,rfl⟩ := onto n v
  rfl

private def substRaw (f : 𝒫) : 𝒫 →ₗ[𝔽] 𝒫 where
  toFun p := C (f.coeff 1) * p.comp f
  map_add' := by intro p q; rw [add_comp,mul_add]
  map_smul' := by
    intro a p
    change C (f.coeff 1)*(a • p).comp f = a • (C (f.coeff 1)*p.comp f)
    rw [← C_mul',← C_mul',mul_comp,C_comp]
    ring

def action (hf : HasOrder f 1) (n : ℕ) : V n →ₗ[𝔽] V n :=
  (tail n).mapQ (tail n) (substRaw f) (by
    intro p hp
    change Van (C (f.coeff 1)*p.comp f) n
    obtain ⟨q,hq⟩ := X_pow_dvd_iff.mpr (le_order_iff.mp (show Van p n from hp))
    rw [hq,mul_comp,pow_comp,X_comp]
    have hv : Van f 1 := le_of_eq hf.symm
    simpa using ((hv.pow n).right (q.comp f)).left (C (f.coeff 1)))

theorem action_jet (hf : HasOrder f 1) (n : ℕ) (p : 𝒫) :
    action hf n (jet n p) = jet n (C (f.coeff 1)*p.comp f) := rfl

theorem natural (hf : HasOrder f 1) (n : ℕ) (u : 𝔽) :
    (R u n).comp (action hf n) = (action hf n).comp (R u n) := by
  apply LinearMap.ext
  intro v
  obtain ⟨p,rfl⟩ := onto n v
  rw [LinearMap.comp_apply,LinearMap.comp_apply,action_jet,R_jet,R_jet,action_jet,
    raw_apply,raw_apply,mul_pow,cube_const,sub_comp,mul_comp,C_comp,pow_comp]
  congr 1
  ring

theorem action_cut (hf : HasOrder f 1) (h : m ≤ n) :
    (cut h).comp (action hf n) = (action hf m).comp (cut h) := by
  apply LinearMap.ext
  intro v
  obtain ⟨p,rfl⟩ := onto n v
  rfl

theorem action_ends (hf : HasOrder f 1) (hn : 0 < n) (a : 𝔽) (v : V n) :
    action hf n (constants n a) = constants n (f.coeff 1*a) ∧
    read0 hn (action hf n v) = f.coeff 1 * read0 hn v := by
  constructor
  · change action hf n (jet n (C a)) = jet n (C _)
    rw [action_jet,C_comp,map_mul C (f.coeff 1) a]
  · obtain ⟨p,rfl⟩ := onto n v
    have hz := le_order_iff.mp (show Van f 1 from le_of_eq hf.symm) 0 (by decide)
    rw [action_jet,read_jet,read_jet,coeff_C_mul,coeff_zero_eq_eval_zero,
      eval_comp,← coeff_zero_eq_eval_zero f,hz,coeff_zero_eq_eval_zero]

/-- Any odd multiple of 81 supplies the same signed action through 81 slots. -/
theorem offset (hf : HasOrder f 1) (hm : Odd m) (hn : n ≤ 81) (p : 𝒫) :
    Van (((X^(m*81)*p).comp f)-X^(m*81)*(C (f.coeff 1)*p.comp f)) (m*81+n) := by
  obtain ⟨q,hq⟩ := X_pow_dvd_iff.mpr (hasOrder_iff.mp hf).1
  rw [pow_one] at hq
  have ha : q.coeff 0 = f.coeff 1 := by rw [hq,coeff_X_mul]
  have he : Van (q^m-C (f.coeff 1)) 1 := by
    apply van_one
    rw [coeff_sub,coeff_C_zero,coeff_zero_eq_eval_zero,eval_pow,← coeff_zero_eq_eval_zero,ha]
    obtain ⟨j,hj⟩ := hm
    rw [hj,pow_succ,pow_mul,unit_sq hf.coeff_ne_zero,one_pow,one_mul,sub_self]
  have hq' := he.frob 4
  rw [pow_const,← pow_mul,show 3^4 = 81 by decide,mul_one] at hq'
  have hx : Van (X^(m*81)) (m*81) := le_order_iff.mpr (X_pow_dvd_iff.mp (dvd_refl _))
  rw [mul_comp,pow_comp,X_comp]
  have ht : f^(m*81) = X^(m*81)*q^(m*81) := by rw [hq,mul_pow]
  rw [ht]
  convert (hx.mul (hq'.cut hn)).right (p.comp f) using 1
  ring

end WittCarryAtlas.Binomial.Lift27
