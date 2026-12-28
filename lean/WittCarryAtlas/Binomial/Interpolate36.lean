import WittCarryAtlas.Binomial.Basis35
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.Tactic.LinearCombination

/-! # Simultaneous sparse and midpoint interpolation -/
noncomputable section
open Polynomial
namespace WittCarryAtlas.Binomial.Interpolate36
local notation "𝔽" => ZMod 3

/-- Modulo x^n in the first component. The second is independent. -/
def cut (n : ℕ) := Ideal.span ({X^n} : Set (Polynomial 𝔽))
abbrev Jet (n : ℕ) := Polynomial 𝔽 ⧸ cut n
abbrev Joint (n : ℕ) := Jet n × 𝔽
def slot (n : ℕ) := Ideal.Quotient.mk (cut n) X

def readBoth (n : ℕ) : Polynomial 𝔽 →+* Joint n :=
  (Ideal.Quotient.mk (cut n)).prod (evalRingHom 1)

def T (n : ℕ) : Joint n := (Ring.inverse (1 + slot n), -1)

theorem nil (n : ℕ) : slot n ^ n = 0 := by
  rw [slot,← map_pow,Ideal.Quotient.eq_zero_iff_mem]
  exact Ideal.mem_span_singleton.mpr (dvd_refl _)

theorem reciprocal (n : ℕ) : T n * readBoth n (1 + X) = 1 := by
  apply Prod.ext
  · change Ring.inverse (1 + slot n) * Ideal.Quotient.mk (cut n) (1+X) = 1
    rw [map_add,map_one]
    exact Ring.inverse_mul_cancel _ (IsNilpotent.isUnit_one_add ⟨n,nil n⟩)
  · change (-1 : 𝔽) * eval 1 (1+X) = 1
    rw [eval_add,eval_one,eval_X]
    decide

theorem projector (n : ℕ) : (T n - 1)^n = (0,1) := by
  apply Prod.ext
  · change (RingHom.fst _ _) ((T n - 1)^n) = 0
    rw [map_pow]
    let u := Ring.inverse (1 + slot n)
    change (u - 1)^n = 0
    have h : u * (1 + slot n) = 1 :=
      Ring.inverse_mul_cancel _ (IsNilpotent.isUnit_one_add ⟨n,nil n⟩)
    rw [show u - 1 = (-u) * slot n by linear_combination h,mul_pow,nil,mul_zero]
  · change (RingHom.snd _ _) ((T n - 1)^n) = 1
    rw [map_pow]
    change ((-1 : 𝔽) - 1)^n = 1
    rw [show (-1 : 𝔽) - 1 = 1 by decide,one_pow]

theorem generates (n : ℕ) : Algebra.adjoin 𝔽 {T n} = ⊤ := by
  let S := Algebra.adjoin 𝔽 {T n}
  have hT : T n ∈ S := Algebra.subset_adjoin (Set.mem_singleton _)
  have he : ((0,1) : Joint n) ∈ S := by
    rw [← projector]
    exact S.pow_mem (S.sub_mem hT S.one_mem) _
  have hf : ((1,0) : Joint n) ∈ S := by
    rw [show ((1,0) : Joint n) = 1 - (0,1) by ext <;> simp]
    exact S.sub_mem S.one_mem he
  let v := 1 - T n
  have hv : v ∈ S := S.sub_mem S.one_mem hT
  let w : Joint n := (slot n,0)
  have eq : w = v * w + v * (1,0) := by
    apply Prod.ext
    · change slot n = (1 - Ring.inverse (1 + slot n)) * slot n +
        (1 - Ring.inverse (1 + slot n)) * 1
      have h := Ring.inverse_mul_cancel (1 + slot n)
        (IsNilpotent.isUnit_one_add ⟨n,nil n⟩)
      linear_combination h
    · change (0 : 𝔽) = (v.2 * 0 + v.2 * 0)
      ring
  have aux : ∀ k : ℕ, v^k * w ∈ S → w ∈ S := by
    intro k
    induction k with
    | zero => simp
    | succ k ih =>
      intro h
      apply ih
      rw [show v^k*w = v^(k+1)*w + v^(k+1)*(1,0) by
        calc
          _ = v^k*(v*w + v*(1,0)) := congrArg (v^k * ·) eq
          _ = _ := by ring]
      exact S.add_mem h (S.mul_mem (S.pow_mem hv _) hf)
  have hw := aux n (by
    rw [show v = (-1) * (T n - 1) by unfold v; ring,mul_pow,projector,mul_assoc]
    have h : ((0,1) : Joint n) * w = 0 := by ext <;> simp [w]
    rw [h,mul_zero]
    exact S.zero_mem)
  have left (p : Polynomial 𝔽) : (Ideal.Quotient.mk (cut n) p, (0 : 𝔽)) ∈ S := by
    induction p using Polynomial.induction_on' with
    | add p q hp hq =>
      rw [map_add]
      simpa using S.add_mem hp hq
    | monomial k a =>
      rw [← C_mul_X_pow_eq_monomial,map_mul,map_pow]
      have h := S.mul_mem (S.algebraMap_mem a) (S.mul_mem (S.pow_mem hw k) hf)
      convert h using 1
      apply Prod.ext
      · change _ = algebraMap 𝔽 (Jet n) a * ((RingHom.fst _ _) (w^k) * 1)
        rw [map_pow,mul_one]
        rfl
      · change (0 : 𝔽) = _ * (_ * (0 : 𝔽))
        simp
  apply top_unique
  rintro ⟨u,b⟩ _
  obtain ⟨p,rfl⟩ := Ideal.Quotient.mk_surjective u
  have hb : ((0,b) : Joint n) ∈ S := by
    simpa [Prod.algebraMap_apply] using S.mul_mem (S.algebraMap_mem b) he
  simpa using S.add_mem (left p) hb

instance finiteJet (n : ℕ) : Module.Finite 𝔽 (Jet n) :=
  (monic_X_pow n : (X^n : Polynomial 𝔽).Monic).finite_adjoinRoot

def powers (n : ℕ) : PowerBasis 𝔽 (Joint n) :=
  PowerBasis.ofAdjoinEqTop (K := 𝔽) (S := Joint n) (x := T n)
    (Algebra.IsIntegral.isIntegral (T n)) (generates n)

theorem powers_dim (n : ℕ) : (powers n).dim = n+1 := by
  rw [← PowerBasis.finrank,Module.finrank_prod,Module.finrank_self]
  exact congrArg (· + 1)
    ((finrank_quotient_span_eq_natDegree (f := (X^n : Polynomial 𝔽))).trans (natDegree_X_pow _))

theorem interpolation (n : ℕ) : Function.Bijective
    (fun c : Fin (n+1) → 𝔽 => ∑ i, algebraMap 𝔽 (Joint n) (c i) * T n ^ i.val) := by
  rw [← powers_dim n]
  have h : (fun c : Fin (powers n).dim → 𝔽 =>
      ∑ i, algebraMap 𝔽 (Joint n) (c i) * T n ^ i.val) =
      ⇑(powers n).basis.equivFun.symm := by
    funext c
    rw [Module.Basis.equivFun_symm_apply]
    apply Finset.sum_congr rfl
    intro i _
    rw [PowerBasis.basis_eq_pow,Algebra.smul_def]
    rfl
  rw [h]
  exact LinearEquiv.bijective _

section Matrices
variable {S : Type} [CommRing S]

def L (x k : S) (w : S × S) : S × S :=
  ((1+x)*w.1 + k*x*(w.1+w.2), w.1+w.2)

def triple (x a b : S) (w : S × S) := L x 0 (L x b (L x a w))

def H (x : S) (w : S × S) : S × S := ((1+x)^2*w.1,(1+x)*w.2)
def J (x : S) (w : S × S) : S × S := ((1+x)*(w.1+x^2*w.2),(1+x)^2*w.2)
def mix (x : S) (w : S × S) : S × S := ((1-x^2)*w.1+(1+x)*x*w.2,w.2-x*w.1)

theorem swapped (x : S) (w : S × S) :
    H x (J x w) = ((J x (H x w)).1 + (1+x)^2*x^3*w.2,(J x (H x w)).2) := by
  apply Prod.ext <;> dsimp [H,J] <;> ring

theorem read_triple (n : ℕ) (a b : Polynomial 𝔽) (w : Polynomial 𝔽 × Polynomial 𝔽) :
    Prod.map (readBoth n) (readBoth n) (triple X a b w) =
      triple (readBoth n X) (readBoth n a) (readBoth n b)
        (Prod.map (readBoth n) (readBoth n) w) := by
  simp [Prod.map,triple,L]

variable [CharP S 3]

private theorem three : (3 : S) = 0 := by simpa using CharP.cast_eq_zero S 3

theorem triple_H (x : S) (w : S × S) : triple x 1 (-1) w = H x w := by
  apply Prod.ext <;> dsimp [triple,L,H]
  · ring
  · linear_combination ((1+x)*w.1) * (three (S := S))

theorem triple_J (x : S) (w : S × S) : triple x (-1) 1 w = J x w := by
  apply Prod.ext <;> dsimp [triple,L,J]
  · linear_combination ((1+x)*(x*w.1-x^2*w.2)) * (three (S := S))
  · linear_combination ((1+x)*w.1-(x+x^2)*w.2) * (three (S := S))

theorem triple_mix (x : S) (w : S × S) : triple x (-1) (-1) w = mix x w := by
  apply Prod.ext <;> dsimp [triple,L,mix]
  · linear_combination (-(1+x)*x*w.2) * (three (S := S))
  · linear_combination (w.1-x*w.2) * (three (S := S))

/-- The affine sparse step at fixed p = ℓ and known updated second constant z. -/
def affine (x l q z : S) (w : S × S) : S × S :=
  ((1+x)*w.1+q*z*x*(w.2+w.1+l+z),w.2+w.1+l)

theorem affine_triple (x l a b : S) (hl : l*l = 1) (w : S × S) :
    affine x l 1 0 (affine x l (b*l) l (affine x l (-a*l) (-l) w)) =
      triple x a b w := by
  have ha : -a*l*(-l) = a := by rw [show -a*l*(-l) = a*(l*l) by ring,hl,mul_one]
  have hb : b*l*l = b := by rw [mul_assoc,hl,mul_one]
  apply Prod.ext <;> dsimp only [affine,triple,L] <;> rw [ha,hb]
  · linear_combination ((1+x)*b*x*l) * (three (S := S))
  · linear_combination ((b*x+1)*l) * (three (S := S))

end Matrices

section Blocks
variable {S : Type} [CommRing S] [Algebra 𝔽 S]

def copy (x : S) (s : Bool) (w : S × S) :=
  if s then H x (J x w) else J x (H x w)

def height (x : S) (c : 𝔽) (w : S × S) :=
  copy x (decide (c = -1)) (copy x (decide (c ≠ 0)) w)

theorem height_formula (x : S) (c : 𝔽) (w : S × S) :
    height x c w =
      ((1+x)^6*w.1 + (1+x)^5*w.2*(2*x^2+x^3*algebraMap 𝔽 S c),
        (1+x)^6*w.2) := by
  have h : algebraMap 𝔽 S c = (if decide (c ≠ 0) then 1 else 0) +
      (if decide (c = -1) then 1 else 0) := by
    conv_lhs => rw [show c = (if decide (c ≠ 0) then 1 else 0) +
      (if decide (c = -1) then 1 else 0) from
      (show ∀ u : 𝔽, u = (if decide (u ≠ 0) then 1 else 0) +
        (if decide (u = -1) then 1 else 0) by decide) c]
    simp [apply_ite (algebraMap 𝔽 S)]
  rw [h,height,copy,copy]
  split <;> split <;> apply Prod.ext <;> dsimp [H,J] <;> ring

def block (x : S) : List 𝔽 → S × S → S × S
  | [], w => w
  | c :: cs, w => block x cs (if cs = [] then height x c w else H x (height x c w))

def weight (x : S) : ℕ → S
  | 0 => 1
  | 1 => (1+x)^5
  | k+2 => weight x (k+1) * (1+x)^8

def value (r : S) : List 𝔽 → S
  | [] => 0
  | c :: cs => algebraMap 𝔽 S c + r * value r cs

theorem value_sum (r : S) {k : ℕ} (c : Fin k → 𝔽) :
    value r (List.ofFn c) = ∑ i, algebraMap 𝔽 S (c i) * r ^ i.val := by
  induction k with
  | zero => simp [value]
  | succ k ih =>
    rw [List.ofFn_succ,value,ih,Fin.sum_univ_succ,Finset.mul_sum]
    simp only [Fin.val_zero,pow_zero,mul_one,Fin.val_succ,pow_succ]
    congr 1
    apply Finset.sum_congr rfl
    intro i _
    ring

theorem variation (x r : S) (hr : r*(1+x)=1) (cs : List 𝔽) (hne : cs ≠ [])
    (u v z : S) :
    block x cs (u+z,v) =
      ((block x (List.replicate cs.length 0) (u,v)).1 +
        weight x cs.length * ((1+x)*z + x^3*v*value r cs),
       (block x (List.replicate cs.length 0) (u,v)).2) := by
  induction cs generalizing u v z with
  | nil => contradiction
  | cons c cs ih =>
    cases cs with
    | nil =>
      simp [block,weight,value,height_formula]
      ring
    | cons e es =>
      rw [List.length_cons,List.replicate_succ]
      conv_lhs => rw [block]
      conv_rhs => rw [block]
      simp only [List.length_cons,List.replicate_succ,List.cons_ne_nil,if_false,
        height_formula,H,map_zero,mul_zero,add_zero]
      let U := (1+x)^2*((1+x)^6*u + (1+x)^5*v*(2*x^2))
      let V := (1+x)*((1+x)^6*v)
      let Z := (1+x)^8*z + (1+x)^7*v*x^3*algebraMap 𝔽 S c
      have h := ih (by simp) U V Z
      simp only [List.length_cons,List.replicate_succ] at h
      rw [show (1+x)^2*((1+x)^6*(u+z) + (1+x)^5*v*(2*x^2+x^3*algebraMap 𝔽 S c)) =
          U + Z by dsimp [U,Z]; ring,h]
      conv_rhs => rw [weight,value]
      apply Prod.ext
      · dsimp only [U,V,Z]
        linear_combination -(weight x (es.length+1)*(1+x)^7*x^3*v*value r (e::es)) * hr
      · rfl

end Blocks

theorem choices (n : ℕ) : Function.Bijective
    (fun c : Fin (n+1) → 𝔽 => value (T n) (List.ofFn c)) := by
  simp_rw [value_sum]
  exact interpolation n

end WittCarryAtlas.Binomial.Interpolate36
