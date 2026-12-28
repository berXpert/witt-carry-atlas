import WittCarryAtlas.Binomial.Lift32

/-! # A finite certificate for the mixed representatives of lifts28

Each row consists of a sign, the orbit label, and the 27 consecutive
parent trits at 405 through 431. No exhaustiveness of histories is assumed.
-/
noncomputable section
set_option maxRecDepth 4096
open Polynomial
namespace WittCarryAtlas.Binomial.Lift33
open Witt Ternary Lift27 Lift29 Lift32
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
local notation "J" => jet 432
variable {s u b l : 𝔽} {f : 𝒫} {t : List 𝔽}

def rows : List (𝔽 × 𝔽 × List 𝔽) := [
    (1, 0, [1,2,0,2,0,0,0,0,0,0,0,0,0,0,0,0,0,2,0,2,0,2,0,0,0,0,0]),
    (1, 0, [1,2,0,2,0,0,0,0,0,1,0,0,0,0,0,0,0,2,0,2,0,0,0,0,0,0,0]),
    (1, 0, [1,2,0,2,0,0,0,0,0,2,0,0,0,0,0,0,0,2,0,2,0,1,0,0,0,0,0]),
    (1, 0, [2,2,0,2,0,0,0,0,0,0,0,0,0,0,0,0,0,2,0,2,0,2,0,0,0,0,0]),
    (1, 0, [2,2,0,2,0,0,0,0,0,1,0,0,0,0,0,0,0,2,0,2,0,0,0,0,0,0,0]),
    (1, 0, [2,2,0,2,0,0,0,0,0,2,0,0,0,0,0,0,0,2,0,2,0,1,0,0,0,0,0]),
    (1, 1, [1,2,0,2,0,0,0,0,0,0,0,0,0,0,0,0,0,2,2,2,0,2,0,0,2,0,0]),
    (1, 1, [1,2,0,2,0,0,0,0,0,1,0,0,0,0,0,0,0,2,2,2,0,0,0,0,2,0,0]),
    (1, 1, [1,2,0,2,0,0,0,0,0,2,0,0,0,0,0,0,0,2,2,2,0,1,0,0,2,0,0]),
    (1, 1, [2,2,0,2,0,0,0,0,0,0,0,0,0,0,0,0,0,2,1,2,0,2,0,0,1,0,0]),
    (1, 1, [2,2,0,2,0,0,0,0,0,1,0,0,0,0,0,0,0,2,1,2,0,0,0,0,1,0,0]),
    (1, 1, [2,2,0,2,0,0,0,0,0,2,0,0,0,0,0,0,0,2,1,2,0,1,0,0,1,0,0]),
    (2, 0, [1,1,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,1,0,1,0,0,0,0,0]),
    (2, 0, [1,1,0,1,0,0,0,0,0,1,0,0,0,0,0,0,0,1,0,1,0,2,0,0,0,0,0]),
    (2, 0, [1,1,0,1,0,0,0,0,0,2,0,0,0,0,0,0,0,1,0,1,0,0,0,0,0,0,0]),
    (2, 0, [2,1,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,1,0,1,0,0,0,0,0]),
    (2, 0, [2,1,0,1,0,0,0,0,0,1,0,0,0,0,0,0,0,1,0,1,0,2,0,0,0,0,0]),
    (2, 0, [2,1,0,1,0,0,0,0,0,2,0,0,0,0,0,0,0,1,0,1,0,0,0,0,0,0,0]),
    (2, 1, [1,1,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,0,1,0,0,1,0,0]),
    (2, 1, [1,1,0,1,0,0,0,0,0,1,0,0,0,0,0,0,0,1,1,1,0,2,0,0,1,0,0]),
    (2, 1, [1,1,0,1,0,0,0,0,0,2,0,0,0,0,0,0,0,1,1,1,0,0,0,0,1,0,0]),
    (2, 1, [2,1,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,1,2,1,0,1,0,0,2,0,0]),
    (2, 1, [2,1,0,1,0,0,0,0,0,1,0,0,0,0,0,0,0,1,2,1,0,2,0,0,2,0,0]),
    (2, 1, [2,1,0,1,0,0,0,0,0,2,0,0,0,0,0,0,0,1,2,1,0,0,0,0,2,0,0]) ]

/-- The Q coefficient is zero or −us. The raw reading at 426
contains the contribution −s from the translated origin. -/
def model (s u b q : 𝔽) : List 𝔽 :=
  [u,-s,0,-s,0,0,0,0,0,b,0,0,0,0,0,0,0,-s,q,-s,0,b-s,0,0,q,0,0]

def valid (s l : 𝔽) (t : List 𝔽) : Prop :=
  let u := t[0]?.getD 0
  let b := t[9]?.getD 0
  s ≠ 0 ∧ u ≠ 0 ∧ ((l = 0 ∧ t = model s u b 0) ∨ (l = 1 ∧ t = model s u b (-(u*s))))

instance (s l : 𝔽) (t : List 𝔽) : Decidable (valid s l t) := by
  unfold valid
  infer_instance

set_option maxHeartbeats 1500000 in
theorem certificate : ∀ r ∈ rows, valid r.1 r.2.1 r.2.2 := by decide +kernel

/-- Substitute the parameter into the actual contiguous list. -/
def walk (f : 𝒫) (i : ℕ) : List 𝔽 → V 432
  | [] => 0
  | a :: as => a • J (f^i) + walk f (i+1) as

def parent (s : 𝔽) (f : 𝒫) (t : List 𝔽) : V 432 :=
  s • J (f^324 - f^402) + walk f 405 t

theorem decode (s u b q : 𝔽) (f : 𝒫) :
    parent s f (model s u b q) =
    J (C s*origin f) + u • J (f^405) + b • P f + q • Q f := by
  simp only [parent,model,walk,Nat.reduceAdd,zero_smul,zero_add,add_zero,neg_smul,sub_smul,
    origin,P,Q,C_mul',map_smul,map_sub,map_add,smul_add,smul_sub]
  abel

theorem membership (h : (s,l,t) ∈ rows) (f : 𝒫) :
    s ≠ 0 ∧ ∃ u b : 𝔽, u ≠ 0 ∧
      ((l = 0 ∧ parent s f t = J (C s*origin f) + u • J (f^405) + b • P f) ∨
       (l = 1 ∧ parent s f t = J (C s*origin f) + u • (J (f^405) - s • Q f) + b • P f)) := by
  obtain ⟨hs,hu,hv⟩ := certificate _ h
  refine ⟨hs,t[0]?.getD 0,t[9]?.getD 0,hu,?_⟩
  change (l = 0 ∧ t = model s _ _ _) ∨ (l = 1 ∧ t = model s _ _ _) at hv
  rcases hv with ⟨hl,ht⟩|⟨hl,ht⟩
  · left
    refine ⟨hl,?_⟩
    conv => lhs; rw [ht,decode,zero_smul,add_zero]
  · right
    refine ⟨hl,?_⟩
    conv => lhs; rw [ht,decode,neg_smul]
    rw [smul_sub,smul_smul]
    abel

/-- All seven nonzero entries of the common child from the census. -/
def fullChild (f : 𝒫) := child f + (f^1270 + f^1286 - f^1288)

private theorem extra (hf : HasOrder f 1) (i : ℕ) (hi : i ≤ 423) (a b c : ℕ)
    (ha : 1269 < a) (hb : 1269 < b) (hc : 1269 < c) :
    (child f + (f^a + f^b - f^c)).coeff (3*i) = (child f).coeff (3*i) := by
  have hv : Van f 1 := le_of_eq hf.symm
  have hz (n : ℕ) (hn : 1269 < n) : (f^n).coeff (3*i) = 0 :=
    le_order_iff.mp (hv.pow n) _ (by omega)
  rw [coeff_add,coeff_sub,coeff_add,hz a ha,hz b hb,hz c hc,add_zero,sub_zero,add_zero]

theorem child_prefix (hf : HasOrder f 1) (i : ℕ) (hi : i ≤ 423) :
    (fullChild f).coeff (3*i) = Lift32.H f i := by
  unfold fullChild Lift32.H
  exact extra hf i hi 1270 1286 1288 (by decide) (by decide) (by decide)


private theorem even_pow {e : 𝔽} (he : e ≠ 0) (f : 𝒫) (n : ℕ) (hn : 2 ∣ n) :
    (C e*f)^n = f^n := by
  have h : e^n = 1 := by obtain ⟨i,rfl⟩ := hn; rw [pow_mul,unit_sq he,one_pow]
  rw [mul_pow,← map_pow,h,map_one,one_mul]

private theorem odd_pow {e : 𝔽} (he : e ≠ 0) (f : 𝒫) (n : ℕ) (hn : n%2 = 1) :
    (C e*f)^n = C e * f^n := by
  have h : e^n = e := by
    obtain ⟨i,hi⟩ : ∃ i, n = 2*i+1 := ⟨n/2,by omega⟩
    rw [hi,pow_succ,pow_mul,unit_sq he,one_pow,one_mul]
  rw [mul_pow,← map_pow,h]

theorem signed_orbit {e : 𝔽} (he : e ≠ 0) (hs : s ≠ 0) (hf : Tangent f) :
    Lift30.Labels (Lift31.reading s (Lift32.H (C e*f))) (J (C s*origin (C e*f)))
      (J ((C e*f)^405)) (P (C e*f)) (Q (C e*f)) s 0 1 := by
  have hE : Lift32.H (C e*f) = Lift32.H f := by
    funext i
    simp (disch := decide) only [compressed,root,even_pow he]
  have hW : origin (C e*f) = origin f := by
    simp (disch := decide) only [origin,even_pow he]
  have hP : P (C e*f) = P f := by simp (disch := decide) only [P,even_pow he]
  have hQ : Q (C e*f) = e • Q f := by
    rw [Q,Q,odd_pow he f 423 (by decide),odd_pow he f 429 (by decide),
      ← mul_add,C_mul',map_smul]
  rw [hE,hW,hP,hQ,odd_pow he f 405 (by decide),C_mul' e,map_smul]
  intro u hu b
  have hr := Lift32.orbit hs hf (u*e) (mul_ne_zero hu he) b
  rw [smul_smul,smul_comm s e,← smul_sub,smul_smul]
  exact hr

theorem invertible (hs : s ≠ 0) (hf : HasOrder f 1) :
    Lift30.Labels (Lift31.reading s (Lift32.H f)) (J (C s*origin f))
      (J (f^405)) (P f) (Q f) s 0 1 := by
  let e := f.coeff 1
  have he : e ≠ 0 := hf.coeff_ne_zero
  have h0 := (hasOrder_iff.mp hf).1 0 (by decide)
  have ht : Tangent (C e*f) := by
    apply le_order_iff.mpr
    intro i hi
    rw [coeff_sub,coeff_C_mul]
    rcases show i = 0 ∨ i = 1 by omega with rfl|rfl
    · simp [h0]
    · rw [coeff_X_one,show f.coeff 1 = e by rfl,← sq,unit_sq he,sub_self]
  have h := signed_orbit he hs ht
  rwa [← mul_assoc,← map_mul,← sq,unit_sq he,map_one,one_mul] at h

theorem listed (h : (s,l,t) ∈ rows) (hf : HasOrder f 1) :
    Lift31.reading s (fun i => (fullChild f).coeff (3*i)) (parent s f t) = l := by
  have e : Lift31.reading s (fun i => (fullChild f).coeff (3*i)) = Lift31.reading s (Lift32.H f) := by
    funext y
    simp only [Lift31.reading,Lift31.cubic,child_prefix hf 407 (by decide),child_prefix hf 409 (by decide),
      child_prefix hf 411 (by decide),child_prefix hf 414 (by decide),child_prefix hf 423 (by decide)]
  rw [e]
  obtain ⟨hs,u,b,hu,hv⟩ := membership h f
  have hr := invertible hs hf u hu b
  rcases hv with ⟨hl,ht⟩|⟨hl,ht⟩
  · rw [hl,ht,hr.1]
  · rw [hl,ht,hr.2]

end WittCarryAtlas.Binomial.Lift33
