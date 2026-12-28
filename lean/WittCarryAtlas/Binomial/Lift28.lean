import WittCarryAtlas.Binomial.Lift26
import WittCarryAtlas.Binomial.Lift27

/-! # A scalar obstruction for two configurations of ternary jets

All jets retain absolute degrees below 432. The occurrence of the two
configurations in the finite census is an external hypothesis.
-/
noncomputable section
set_option maxRecDepth 4096
open Polynomial
namespace WittCarryAtlas.Binomial.Lift28
open Witt Ternary Lift27
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
local notation "J" => jet 432

def tangent (h : ℕ) : 𝒫 := X + X^(h+1)

def row (h : ℕ) : 𝒫 := tangent h ^ 137 - X^137

theorem pivot {h : ℕ} (hh : 0 < h) :
    Van (row h) (137+h) ∧ (row h).coeff (137+h) = -1 := by
  have hs : Lift26.Step (tangent h) h 1 := by
    simpa [tangent] using Lift26.elementary hh 1
  have h1 : Lift26.part 137 = 1 := by
    rw [Lift26.part,Nat.factorization_eq_zero_of_not_dvd (by decide : ¬3 ∣ 137),pow_zero]
  simpa only [row,Lift26.reach,Lift26.unitPart,h1,mul_one,Nat.div_one,
    show ((137 : ℕ) : 𝔽) = -1 by decide] using Lift26.monomial hs 137

theorem cube_row (h : ℕ) : row h ^ 3 = tangent h ^ 411 - X^411 := by
  rw [row,sub_pow_char,← pow_mul,← pow_mul,show 137*3 = 411 by decide]

/-- Any subspace containing the six differences contains every cube
starting at degree 414. The elimination takes place before cubing. -/
theorem triangular (S : Submodule 𝔽 (V 432))
    (hs : ∀ h : ℕ, 1 ≤ h → h ≤ 6 → J (tangent h ^ 411 - X^411) ∈ S)
    (p : 𝒫) (hp : Van p 138) : J (p^3) ∈ S := by
  suffices ∀ k : ℕ, k ≤ 6 → ∀ q : 𝒫, Van q (144-k) → J (q^3) ∈ S from
    this 6 le_rfl p hp
  intro k
  induction k with
  | zero =>
    intro _ q hq
    rw [zero_iff.mpr (show Van (q^3) 432 from hq.pow 3)]
    exact S.zero_mem
  | succ k ih =>
    intro hk q hq
    let h := 6-k
    have hh : 1 ≤ h := by omega
    have hd : 144-(k+1) = 137+h := by omega
    rw [hd] at hq
    obtain ⟨hv,hc⟩ := pivot hh
    let a := q.coeff (137+h)
    have hn : Van (q+C a*row h) (144-k) := by
      apply le_order_iff.mpr
      intro i hi
      by_cases eq : i = 137+h
      · rw [eq,coeff_add,coeff_C_mul,hc,mul_neg_one]
        exact add_neg_cancel _
      · exact le_order_iff.mp (hq.add (hv.left (C a))) i (by omega)
    have hm := ih (by omega) _ hn
    rw [add_pow_char,mul_pow,cube_const,cube_row,C_mul'] at hm
    rw [map_add,map_smul] at hm
    exact (S.add_mem_iff_left (S.smul_mem a (hs h hh (by omega)))).mp hm

theorem six_slots (S : Submodule 𝔽 (V 432))
    (hs : ∀ h : ℕ, 1 ≤ h → h ≤ 6 → J (tangent h ^ 411 - X^411) ∈ S)
    (i : ℕ) (hi : 138 ≤ i) : J (X^(i*3)) ∈ S := by
  rw [pow_mul]
  exact triangular S hs _ ((show Van (X^i : 𝒫) i from
    le_order_iff.mpr (X_pow_dvd_iff.mp (dvd_refl _))).cut hi)

/-- The three scalar readings after subtracting their common translation. -/
def Triple (L : V 432 →ₗ[𝔽] 𝔽) (f : 𝒫) : Prop :=
  L (J (f^405 + f^411)) ≠ 0 ∧ L (J (-f^405 + f^411)) ≠ 0 ∧
    L (J (f^405 + f^411)) ≠ L (J (-f^405 + f^411))

theorem kills {L : V 432 →ₗ[𝔽] 𝔽} {f : 𝒫} (ht : Triple L f) :
    L (J (f^411)) = 0 := by
  have small : ∀ a b : 𝔽, a+b ≠ 0 ∧ -a+b ≠ 0 ∧ a+b ≠ -a+b → b = 0 := by decide
  simp only [Triple,map_add,map_neg] at ht
  exact small _ _ ht

def v : 𝒫 := X^414 - X^426 + X^429

/-- Separating the triple for just seven parameters forces a collision
on the second fiber already in the original parameter. -/
theorem collision (L : V 432 →ₗ[𝔽] 𝔽) (id : Triple L X)
    (steps : ∀ h : ℕ, 1 ≤ h → h ≤ 6 → Triple L (tangent h)) :
    L (J v) = 0 := by
  have hs : ∀ h : ℕ, 1 ≤ h → h ≤ 6 → J (tangent h ^ 411 - X^411) ∈ LinearMap.ker L := by
    intro h hh hb
    rw [LinearMap.mem_ker,map_sub,map_sub,kills (steps h hh hb),kills id,sub_zero]
  have zero : ∀ i : ℕ, 138 ≤ i → L (J (X^(i*3))) = 0 :=
    fun i hi => six_slots _ hs i hi
  have a : L (J (X^414)) = 0 := zero 138 le_rfl
  have b : L (J (X^426)) = 0 := zero 142 (by decide)
  have c : L (J (X^429)) = 0 := zero 143 (by decide)
  rw [v,map_add,map_sub,map_add,map_sub,a,b,c,sub_zero,add_zero]

theorem obstruction :
    ¬ ∃ L : V 432 →ₗ[𝔽] 𝔽,
      (∀ f : 𝒫, HasOrder f 1 → f.coeff 1 = 1 → Triple L f) ∧ L (J v) ≠ 0 := by
  rintro ⟨L,hL,hv⟩
  apply hv
  apply collision
  · apply hL
    · rw [hasOrder_iff]
      simp
    · simp
  · intro h hh _
    have h0 : (tangent h).coeff 0 = 0 := by simp [tangent]
    have h1 : (tangent h).coeff 1 = 1 := by
      simp [tangent,coeff_X_pow,show h ≠ 0 by omega]
    exact hL _ (hasOrder_iff.mpr ⟨fun i hi => by
      rwa [show i = 0 by omega],by rw [h1]; exact one_ne_zero⟩) h1

end WittCarryAtlas.Binomial.Lift28
