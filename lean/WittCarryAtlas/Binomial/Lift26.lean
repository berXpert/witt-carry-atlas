import WittCarryAtlas.Binomial.Lift18
import Mathlib.Data.Nat.Factorization.Basic

/-! # First possible movement and tied contributions under substitution

All precisions are exclusive. A parameter may have arbitrary higher terms.
-/
noncomputable section
open Polynomial
namespace WittCarryAtlas.Binomial.Lift26
open Witt Ternary
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {f p q : 𝒫} {h n m i : ℕ} {c a b : 𝔽}

def part (i : ℕ) := 3 ^ i.factorization 3
def unitPart (i : ℕ) := i / part i
def reach (h i : ℕ) := i + h * part i

/-- L is a lower bound for the minimum over positive support exponents.
Equality at some exponent is needed only to interpret L as the minimum. -/
def Bound (p : 𝒫) (h L : ℕ) := ∀ i ∈ p.support, i ≠ 0 → L ≤ reach h i

def weight (p : 𝒫) (h L : ℕ) : 𝔽 :=
  ∑ i ∈ p.support, if reach h i = L then p.coeff i * (unitPart i : 𝔽) else 0

theorem minimum (h : ℕ) (hp : (p.support.erase 0).Nonempty) :
    ∃ i ∈ p.support, i ≠ 0 ∧ Bound p h (reach h i) := by
  obtain ⟨i,hi,hmin⟩ := Finset.exists_min_image _ (reach h) hp
  exact ⟨i,(Finset.mem_erase.mp hi).2,(Finset.mem_erase.mp hi).1,
    fun j hj hz => hmin j (Finset.mem_erase.mpr ⟨hz,hj⟩)⟩

def Step (f : 𝒫) (h : ℕ) (c : 𝔽) :=
  0 < h ∧ Van (f-X) (1+h) ∧ (f-X).coeff (1+h) = c

theorem elementary (hh : 0 < h) (c : 𝔽) :
    Step (X+C c*X^(h+1)) h c := by
  refine ⟨hh,?_,?_⟩
  · rw [add_sub_cancel_left,Nat.add_comm 1]
    exact Lift18.slot_van _ _
  · rw [add_sub_cancel_left,Nat.add_comm 1]
    exact Lift18.slot_read _ _

private theorem xp (i : ℕ) : Van (X^i) i :=
  le_order_iff.mpr (X_pow_dvd_iff.mp (dvd_refl _))

private theorem powers (hf : Step f h c) (i : ℕ) :
    Van (f^i-X^i) (i+h) ∧ (f^i-X^i).coeff (i+h) = (i : 𝔽)*c := by
  obtain ⟨hh,hv,hc⟩ := hf
  have hx : First (X : 𝒫) 1 1 :=
    ⟨by simpa using xp 1,by simp,one_ne_zero⟩
  have hf := hx.congr hv (by omega)
  induction i with
  | zero => simp [Van.zero]
  | succ i ih =>
    have he : f^(i+1)-X^(i+1) = (f^i-X^i)*f + X^i*(f-X) := by ring
    have h1 := ih.1.mul hf.1
    have h2 := (xp i).mul hv
    rw [he]
    constructor
    · exact (h1.cut (by omega)).add (h2.cut (by omega))
    · rw [coeff_add,show i+1+h = i+h+1 by omega,coeff_mul_of_order_ge ih.1 hf.1,
        ih.2,hf.2.1,show i+h+1 = i+(1+h) by omega,
        coeff_mul_of_order_ge (xp i) hv,coeff_X_pow_self,hc,Nat.cast_succ]
      ring

private theorem frob (p : 𝒫) (i r : ℕ) :
    (p^(3^r)).coeff (3^r*i) = p.coeff i := by
  induction r with
  | zero => simp
  | succ r ih =>
    rw [pow_succ, pow_mul,← expand_cube,Nat.mul_comm (3^r) 3,Nat.mul_assoc,
      coeff_expand_mul' (by decide : 0 < 3),ih]

theorem monomial (hf : Step f h c) (i : ℕ) :
    Van (f^i-X^i) (reach h i) ∧
    (f^i-X^i).coeff (reach h i) = (unitPart i : 𝔽)*c := by
  have eq : part i * unitPart i = i := Nat.ordProj_mul_ordCompl_eq_self i 3
  have ht : reach h i = part i * (unitPart i+h) := by
    rw [Nat.mul_add,eq,reach,Nat.mul_comm h]
  have he : f^i-X^i = (f^(unitPart i)-X^(unitPart i))^(3^i.factorization 3) := by
    rw [sub_pow_char_pow,← pow_mul,← pow_mul,
      show unitPart i * 3^i.factorization 3 = i from (Nat.mul_comm _ _).trans eq]
  rw [he,ht]
  have hv := powers hf (unitPart i)
  exact ⟨hv.1.pow _,(frob _ _ _).trans hv.2⟩

private theorem diff (p f : 𝒫) :
    p.comp f-p = ∑ i ∈ p.support, C (p.coeff i)*(f^i-X^i) := by
  calc
    _ = p.comp f-p.comp X := by rw [comp_X]
    _ = _ := by
      rw [comp_eq_sum_left,comp_eq_sum_left,sum_def,sum_def,← Finset.sum_sub_distrib]
      exact Finset.sum_congr rfl (fun _ _ => (mul_sub _ _ _).symm)

theorem invariant (hf : Step f h c) (hp : Bound p h n) :
    Van (p.comp f-p) n := by
  rw [diff]
  apply le_order_iff.mpr
  intro j hj
  rw [finsetSum_coeff]
  apply Finset.sum_eq_zero
  intro i hi
  by_cases hz : i = 0
  · simp [hz]
  rw [coeff_C_mul,le_order_iff.mp (monomial hf i).1 j (hj.trans_le (hp i hi hz)),mul_zero]

theorem law (hf : Step f h c) (hp : Bound p h n) :
    (p.comp f-p).coeff n = weight p h n * c := by
  rw [diff,finsetSum_coeff,weight,Finset.sum_mul]
  apply Finset.sum_congr rfl
  intro i hi
  rw [coeff_C_mul]
  split
  · rename_i he
    rw [← he,(monomial hf i).2,mul_assoc]
  · rename_i he
    by_cases hz : i = 0
    · simp [hz]
    rw [le_order_iff.mp (monomial hf i).1 n (lt_of_le_of_ne (hp i hi hz) (Ne.symm he)),
      mul_zero,zero_mul]

theorem cancellation (hf : Step f h c) (hp : Bound p h n) :
    Van (p.comp f-p) (n+1) ↔ weight p h n = 0 ∨ c = 0 := by
  rw [← mul_eq_zero,← law hf hp]
  constructor
  · intro hv
    exact le_order_iff.mp hv n (by omega)
  · intro he
    apply le_order_iff.mpr
    intro j hj
    rcases Nat.lt_or_eq_of_le (Nat.lt_succ_iff.mp hj) with hlt|rfl
    · exact le_order_iff.mp (invariant hf hp) j hlt
    · exact he

theorem unique_weight (hi : i ∈ p.support) (hz : i ≠ 0)
    (he : reach h i = n) (hu : ∀ j ∈ p.support, j ≠ 0 → reach h j = n → j = i) :
    weight p h n ≠ 0 := by
  rw [weight,Finset.sum_eq_single_of_mem i hi]
  · rw [if_pos he]
    apply mul_ne_zero (mem_support_iff.mp hi)
    rw [Ne,ZMod.natCast_eq_zero_iff]
    exact Nat.not_dvd_ordCompl (by decide : Nat.Prime 3) hz
  · intro j hj hji
    by_cases hj0 : j = 0
    · simp [hj0,unitPart]
    exact if_neg (fun eq => hji (hu j hj hj0 eq))

theorem first (hf : Step f h c) (hp : Bound p h n)
    (hw : weight p h n ≠ 0) (hc : c ≠ 0) :
    First (p.comp f-p) n (weight p h n*c) :=
  ⟨invariant hf hp,law hf hp,mul_ne_zero hw hc⟩

/-- Two desired changes at their respective first slots have to use
the same parameter. If the first weight is nonzero it determines c. -/
theorem joint (hh : 0 < h) (hp : Bound p h n) (hq : Bound q h m)
    (hw : weight p h n ≠ 0) (a b : 𝔽) :
    (∃ c : 𝔽, (p.comp (X+C c*X^(h+1))-p).coeff n = a ∧
      (q.comp (X+C c*X^(h+1))-q).coeff m = b) ↔
      weight q h m*a = weight p h n*b := by
  simp only [law (elementary hh _) hp,law (elementary hh _) hq]
  constructor
  · rintro ⟨c,rfl,rfl⟩
    ring
  · intro he
    refine ⟨a/weight p h n,mul_div_cancel₀ _ hw,?_⟩
    rw [← mul_div_assoc,he,mul_div_cancel_left₀ _ hw]

/-- The contributions of X³ and X⁵ at degree six are c and −c. -/
theorem tied (hf : Step f 1 c) :
    (f^3-X^3).coeff 6 = c ∧ (f^5-X^5).coeff 6 = -c ∧
      Van (((X^3+X^5 : 𝒫).comp f)-(X^3+X^5)) 7 := by
  have h3 := monomial hf 3
  have h5 := monomial hf 5
  have a : part 3 = 3 := by
    rw [part,(show Nat.Prime 3 by decide).factorization_self,pow_one]
  have b : part 5 = 1 := by
    rw [part,Nat.factorization_eq_zero_of_not_dvd (by decide : ¬3 ∣ 5),pow_zero]
  simp only [reach,unitPart,a,b,show 3+1*3 = 6 by decide,
    show ((3/3 : ℕ) : 𝔽) = 1 by decide,show ((5/1 : ℕ) : 𝔽) = -1 by decide,
    one_mul,neg_one_mul] at h3 h5
  refine ⟨h3.2,h5.2,?_⟩
  rw [add_comp,pow_comp,pow_comp,X_comp,add_sub_add_comm]
  apply le_order_iff.mpr
  intro j hj
  rcases Nat.lt_or_eq_of_le (Nat.lt_succ_iff.mp hj) with hj|rfl
  · exact le_order_iff.mp (h3.1.add h5.1) j hj
  · rw [coeff_add,h3.2,h5.2,add_neg_cancel]

end WittCarryAtlas.Binomial.Lift26
