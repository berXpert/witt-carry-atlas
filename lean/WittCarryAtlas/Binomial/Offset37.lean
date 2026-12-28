import WittCarryAtlas.Algebra.Order
import Mathlib.Algebra.Polynomial.Expand
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.NoncommRing
import Mathlib.Algebra.CharP.Lemmas
import Mathlib.LinearAlgebra.Matrix.Notation
import Mathlib.Algebra.Field.ZMod

/-! # Offset-one propagation and positive commutator lifts -/
noncomputable section
namespace WittCarryAtlas.Binomial.Offset37
local notation "𝔽" => ZMod 3

section Lifting
variable {S R : Type} [CommRing S] [Ring R] [Algebra S R]
variable {x : S} {a b i : ℕ} {U V D E : R}

/-- The optional higher terms need not commute with the directions. -/
def Lift (x : S) (a : ℕ) (D U : R) : Prop :=
  ∃ F : R, U = 1 + x^a • (D + x • F)

private theorem trim (hx : x^(i+1) = 0) (D F : R) :
    x^i • (D + x • F) = x^i • D := by
  rw [smul_add,smul_smul,← pow_succ,hx,zero_smul,add_zero]

private theorem prod_trim (hx : x^(i+1) = 0) (D F E G : R) :
    x^i • ((D+x • F)*(E+x • G)) = x^i • (D*E) := by
  rw [← smul_mul_assoc,trim hx,smul_mul_assoc,← mul_smul_comm,trim hx,mul_smul_comm]

theorem bracket (hx : x^(a+b+1) = 0) (hu : Lift x a D U) (hv : Lift x b E V) :
    U*V - V*U = x^(a+b) • (D*E-E*D) := by
  obtain ⟨F,rfl⟩ := hu
  obtain ⟨G,rfl⟩ := hv
  rw [show ∀ A B : R, (1+A)*(1+B)-(1+B)*(1+A) = A*B-B*A from
    fun A B => by noncomm_ring]
  rw [smul_mul_smul_comm,smul_mul_smul_comm,mul_comm (x^b),← pow_add,
    prod_trim hx,prod_trim hx,smul_sub]

private theorem fix (hx : x^(i+1) = 0) (ha : 0 < a) (hu : Lift x a D U) (B : R) :
    (x^i • B)*U^2 = x^i • B := by
  obtain ⟨F,rfl⟩ := hu
  have h : (x^i • B)*(1+x^a • (D+x • F)) = x^i • B := by
    rw [mul_add,mul_one,smul_mul_smul_comm,← pow_add,pow_eq_zero_of_le (show i+1 ≤ i+a by omega) hx,
      zero_smul,add_zero]
  rw [sq,← mul_assoc,h,h]

variable [CharP R 3]

private theorem cube (x : S) (a : ℕ) (D : R) :
    (1 + x^a • D)^3 = 1 + x^(3*a) • D^3 := by
  rw [(Commute.one_left _).add_pow_prime_eq (by decide : Nat.Prime 3),
    CharP.cast_eq_zero R 3,zero_mul,zero_mul,zero_mul,add_zero,one_pow,smul_pow,
    ← pow_mul,Nat.mul_comm a]

theorem cube_lift (hx : x^(3*a+1) = 0) (hu : Lift x a D U) :
    U^3 = 1 + x^(3*a) • D^3 := by
  obtain ⟨F,rfl⟩ := hu
  rw [cube]
  rw [pow_succ,pow_succ D,← smul_mul_assoc, sq,prod_trim hx,smul_mul_assoc,
    ← mul_smul_comm,trim hx,mul_smul_comm,sq]

theorem cube_vanish (hx : x^(i+1) = 0) (ha : i < 3*a) (hu : Lift x a D U) :
    U^3 = 1 := by
  rw [cube_lift (pow_eq_zero_of_le (by omega) hx) hu,
    pow_eq_zero_of_le (by omega) hx,zero_smul,add_zero]

theorem positive (hx : x^(a+b+1) = 0) (ha : a+b < 3*a) (hb : a+b < 3*b)
    (hu : Lift x a D U) (hv : Lift x b E V) :
    U*V*U^2*V^2 = 1 + x^(a+b) • (D*E-E*D) := by
  have he : U*V = V*U + x^(a+b) • (D*E-E*D) := by
    rw [← bracket hx hu hv,add_comm,sub_add_cancel]
  rw [he,add_mul,add_mul,fix hx (by omega) hu,fix hx (by omega) hv,
    mul_assoc V U,← pow_succ',cube_vanish hx ha hu,mul_one,← pow_succ',cube_vanish hx hb hv]

theorem alternatives (hx : x^(a+b+1) = 0) (ha : a+b < 3*a) (hb : a+b < 3*b)
    (hu : Lift x a D U) (hv : Lift x b E V) :
    V*U*V^2*U^2 = 1 - x^(a+b) • (D*E-E*D) ∧ V^3*U^3 = 1 := by
  constructor
  · rw [positive (by rwa [Nat.add_comm b a]) (by omega) (by omega) hv hu,
      Nat.add_comm b a,← neg_sub (D*E),smul_neg,← sub_eq_add_neg]
  · rw [cube_vanish hx hb hv,cube_vanish hx ha hu,one_mul]
end Lifting

abbrev Mat := Matrix (Fin 2) (Fin 2) 𝔽
def H : Mat := !![1,0;0,-1]
def K : Mat := !![0,-1;1,0]
def S : Mat := !![0,1;1,0]

theorem directions :
    K*S-S*K = H ∧ H*S-S*H = K ∧ H*K-K*H = S ∧
    H^3 = H ∧ K^3 = -K ∧ S^3 = S := by
  refine ⟨?_,?_,?_,?_,?_,?_⟩ <;> ext i j <;> fin_cases i <;> fin_cases j <;> decide

/-- The same directions inside any ring receiving the constant matrices. -/
theorem directions_map {R : Type} [Ring R] (f : Mat →+* R) :
    f K*f S-f S*f K = f H ∧ f H*f S-f S*f H = f K ∧ f H*f K-f K*f H = f S ∧
    f H^3 = f H ∧ f K^3 = -f K ∧ f S^3 = f S := by
  obtain ⟨h,k,s,c,d,e⟩ := directions
  simp only [← map_mul,← map_sub,← map_pow,h,k,s,c,d,e,map_neg,and_self]

section Offset
open Polynomial
local notation "𝒫" => Polynomial 𝔽
variable {A B : 𝒫} {m g j : ℕ}

/-- No coefficients below m+g except possibly the one at m. -/
def Sparse (A : 𝒫) (m g : ℕ) := ∀ i < m+g, i ≠ m → A.coeff i = 0

theorem Sparse.read (h : Sparse A m g) (hj : 0 < j) (hj' : j < 2*g) :
    (A^2).coeff (2*m+j) = -(A.coeff m * A.coeff (m+j)) := by
  rw [sq,coeff_mul,
    Finset.Nat.sum_antidiagonal_eq_sum_range_succ fun i k => A.coeff i * A.coeff k]
  have hs : ({m,m+j} : Finset ℕ) ⊆ Finset.range (2*m+j+1) := by
    intro i hi
    simp only [Finset.mem_insert,Finset.mem_singleton] at hi
    rw [Finset.mem_range]
    omega
  rw [← Finset.sum_subset hs]
  · rw [Finset.sum_insert (by simp [hj.ne']),Finset.sum_singleton,
      show 2*m+j-m = m+j by omega,show 2*m+j-(m+j) = m by omega,
      mul_comm (A.coeff (m+j)),(show ∀ t : 𝔽, t+t = -t by decide) _]
  · intro i hi hn
    rw [Finset.mem_range] at hi
    simp only [Finset.mem_insert,Finset.mem_singleton] at hn
    by_cases he : i < m+g
    · rw [h i he (by omega),zero_mul]
    · rw [h (2*m+j-i) (by omega) (by omega),mul_zero]

theorem Sparse.square (h : Sparse A m g) : Sparse (A^2) (2*m) g := by
  intro i hi hne
  rw [sq,coeff_mul]
  apply Finset.sum_eq_zero
  rintro ⟨a,b⟩ hab
  rw [Finset.mem_antidiagonal] at hab
  dsimp
  by_cases ha : a < m+g ∧ a ≠ m
  · rw [h a ha.1 ha.2,zero_mul]
  · rw [h b (by omega) (by omega),mul_zero]

private theorem cube_empty (A : 𝒫) (hn : ¬3 ∣ j) : (A^3).coeff j = 0 := by
  have he : expand 𝔽 3 A = A^3 := by
    rw [← map_frobenius_expand 3]
    ext i
    rw [coeff_map, frobenius_def]
    exact (show ∀ z : 𝔽, z=z^3 by decide) _
  rw [← he,coeff_expand (by decide : 0 < 3),if_neg hn]

/-- Transfer for the two prescribed output coefficients. The input beta is arbitrary. -/
theorem propagation (p q : 𝔽) (hg : m+1 < 2*g)
    (ha : Sparse A (2*m) g) (hb : Sparse B (4*m) g) (hl : A.coeff (2*m) ≠ 0)
    (A' B' : 𝒫)
    (hx : A'.coeff (9*m+1) = (A^3 + C p*A^4 - C q*(B-C p*A^2)^2).coeff (9*m+1))
    (hy : B'.coeff (15*m+1) = ((B-C p*A^2)^3).coeff (15*m+1)) :
    A'.coeff (9*m+1) =
      p*A.coeff (2*m)*(1+q*(B.coeff (4*m)-p))*A.coeff (3*m+1) +
        q*(B.coeff (4*m)-p)*B.coeff (5*m+1) ∧
    B'.coeff (15*m+1) = 0 := by
  have hA : HasOrder A (2*m) :=
    hasOrder_iff.mpr ⟨fun i hi => ha i (by omega) (by omega),hl⟩
  have h0 := hA.coeff_sq
  rw [show 2*(2*m)=4*m by omega,
    (show ∀ z : 𝔽, z ≠ 0 → z^2 = 1 by decide) _ hl] at h0
  have h1 := ha.read (by omega : 0 < m+1) hg
  rw [show 2*(2*m)+(m+1)=5*m+1 by omega,show 2*m+(m+1)=3*m+1 by omega] at h1
  have h2 := ha.square
  rw [show 2*(2*m)=4*m by omega] at h2
  have h3 : Sparse (B-C p*A^2) (4*m) g := by
    intro i hi hn
    rw [coeff_sub,coeff_C_mul,h2 i hi hn,hb i hi hn,mul_zero,sub_zero]
  have h4 := h2.read (by omega : 0 < m+1) hg
  have h5 := h3.read (by omega : 0 < m+1) hg
  rw [show 2*(4*m)+(m+1)=9*m+1 by omega,show 4*m+(m+1)=5*m+1 by omega] at h4 h5
  constructor
  · rw [hx,coeff_sub,coeff_add,cube_empty A (by omega),coeff_C_mul,coeff_C_mul,
      show A^4 = (A^2)^2 by ring,h4,h5,coeff_sub,coeff_sub,coeff_C_mul,coeff_C_mul,h0,h1]
    ring
  · rw [hy,cube_empty _ (by omega)]

theorem survival (p l q z : 𝔽) (hp : p ≠ 0) (hl : l ≠ 0) (hq : q ≠ 0) :
    p*l*(1+q*z) ≠ 0 ↔ z = 0 ∨ q = z :=
  (show ∀ a b c d : 𝔽, a ≠ 0 → b ≠ 0 → c ≠ 0 →
    (a*b*(1+c*d) ≠ 0 ↔ d = 0 ∨ c = d) by decide) p l q z hp hl hq
end Offset
end WittCarryAtlas.Binomial.Offset37
