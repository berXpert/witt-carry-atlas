import Mathlib.LinearAlgebra.Matrix.CharP
import WittCarryAtlas.Ternary.OpposedTransfer

/-! # Forward returning blocks and their commutators -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
local notation "Steps" => List (𝔽 × 𝔽)
local notation "Mat" => Matrix (Fin 2) (Fin 2) 𝒫

def returning (P : Mat) :=
  ∃ l : Steps, validSteps l ∧ balance 1 1 l = 0 ∧ endDigit 1 l = 1 ∧ transfer 1 1 l = P

variable {P Q A B : Mat} {j s t : ℕ}

theorem returning.mul (hp : returning P) (hq : returning Q) : returning (P*Q) := by
  obtain ⟨l,hl,hb,he,rfl⟩ := hp
  obtain ⟨k,hk,hc,hf,rfl⟩ := hq
  have h (u : Steps) : balance 1 1 (u++k) = balance 1 1 u ∧
      endDigit 1 (u++k) = endDigit 1 u ∧ transfer 1 1 (u++k) = transfer 1 1 u * transfer 1 1 k := by
    induction u with
    | nil => rw [List.nil_append,hf,hc]; simp [balance,endDigit,transfer]
    | cons p u ih =>
      obtain ⟨a,b⟩ := p
      simp only [List.cons_append,balance,transfer,ih.1,ih.2.1,ih.2.2,mul_assoc]
      exact ⟨trivial,rfl,trivial⟩
  exact ⟨l++k,fun p hi => (List.mem_append.mp hi).elim (hl p) (hk p),(h l).1.trans hb,
    (h l).2.1.trans he,(h l).2.2⟩

theorem returning.pow (hp : returning P) (n : ℕ) : returning (P^n) := by
  induction n with
  | zero => exact ⟨[],by simp [validSteps],sub_self _,rfl,(pow_zero P).symm⟩
  | succ n ih => rw [pow_succ]; exact ih.mul hp

/-- Congruence modulo X^j with an explicit polynomial matrix remainder. -/
def near (j : ℕ) (P Q : Mat) := ∃ R : Mat, P = Q + (X : 𝒫)^j • R

private theorem near.refl (j : ℕ) (P : Mat) : near j P P := ⟨0,by simp⟩
private theorem near.lower (h : near j P Q) (hs : s ≤ j) : near s P Q := by
  obtain ⟨R,rfl⟩ := h
  exact ⟨(X : 𝒫)^(j-s) • R,by rw [smul_smul, ← pow_add,Nat.add_sub_of_le hs]⟩

private theorem near.mul (h : near j P A) (g : near j Q B) : near j (P*Q) (A*B) := by
  obtain ⟨R,hr⟩ := h
  obtain ⟨S,hs⟩ := g
  exact ⟨A*S+R*Q,by rw [hr,add_mul,smul_mul_assoc,smul_add,← add_assoc,← mul_smul_comm _ A S,
    ← mul_add,← hs]⟩

private theorem near.sub (h : near j P A) (g : near j Q B) : near j (P-Q) (A-B) := by
  obtain ⟨R,rfl⟩ := h
  obtain ⟨S,rfl⟩ := g
  exact ⟨R-S,by rw [smul_sub]; abel⟩

/-- A finite forward power supplies an inverse to any prescribed precision. -/
theorem returning.inverse (hp : returning P) (h : near 1 P 1) (j : ℕ) :
    ∃ Q, returning Q ∧ near 1 Q 1 ∧ near j (P*Q) 1 := by
  have hpow (n : ℕ) : near 1 (P^n) 1 := by
    induction n with
    | zero => rw [pow_zero]; exact near.refl _ _
    | succ n ih => rw [pow_succ]; simpa using ih.mul h
  refine ⟨P^(3^j-1),hp.pow _,hpow _,?_⟩
  rw [← pow_succ',Nat.sub_add_cancel (Nat.one_le_pow _ _ (by decide))]
  obtain ⟨R,rfl⟩ := h
  apply near.lower (j := 3^j) _ (Nat.lt_pow_self (by decide : 1 < 3)).le
  refine ⟨R^(3^j),?_⟩
  rw [pow_one,add_pow_char_pow_of_commute 3 j (Commute.one_left _), one_pow, smul_pow]

def realizes (j : ℕ) (L : Mat) := ∃ P, returning P ∧ near (j+1) P (1+(X : 𝒫)^j • L)

private theorem split_loop (h : realizes j A) (hj : 0 < j) :
    ∃ P R, returning P ∧ near 1 P 1 ∧ P = 1+(X : 𝒫)^j • R ∧ near 1 R A := by
  obtain ⟨P,hp,S,rfl⟩ := h
  rw [pow_succ, mul_smul,add_assoc,← smul_add] at hp
  exact ⟨_,_,hp,near.lower (j := j) ⟨_,rfl⟩ hj,rfl,S,by rw [pow_one]⟩

theorem returning_bracket (hs : 0 < s) (ht : 0 < t) (ha : realizes s A) (hb : realizes t B) :
    realizes (s+t) (A*B-B*A) := by
  obtain ⟨P,R,hp,hp1,hR,hr⟩ := split_loop ha hs
  obtain ⟨Q,S,hq,hq1,hS,hs'⟩ := split_loop hb ht
  obtain ⟨U,hu,hu1,hpu⟩ := hp.inverse hp1 (s+t+1)
  obtain ⟨V,hv,hv1,hqv⟩ := hq.inverse hq1 (s+t+1)
  refine ⟨P*Q*U*V,((hp.mul hq).mul hu).mul hv,?_⟩
  have he : P*Q-Q*P = (X : 𝒫)^(s+t) • (R*S-S*R) := by
    rw [hR,hS,add_mul,add_mul,one_mul,one_mul,mul_add,mul_add,mul_one,mul_one,
      smul_mul_assoc,smul_mul_assoc,mul_smul_comm,mul_smul_comm,smul_smul,smul_smul,
      mul_comm (X^t : 𝒫),← pow_add,smul_sub]
    abel
  have hh := (((hr.mul hs').sub (hs'.mul hr)).mul hu1).mul hv1
  rw [mul_one,mul_one] at hh
  obtain ⟨E,hE⟩ := hh
  have hi := ((near.refl _ Q).mul hpu).mul (near.refl _ V)
  rw [mul_one] at hi
  obtain ⟨F,hF⟩ := hi
  obtain ⟨G,hG⟩ := hqv
  refine ⟨G+F+E,?_⟩
  rw [show P*Q*U*V = Q*(P*U)*V + (P*Q-Q*P)*U*V by rw [sub_mul,sub_mul,← mul_assoc Q P U]; abel,
    hF,hG,he,smul_mul_assoc,smul_mul_assoc,hE,pow_one,smul_add,smul_smul,← pow_succ,
    smul_add,smul_add]
  abel

end WittCarryAtlas.Ternary
