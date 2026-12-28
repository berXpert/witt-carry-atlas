import WittCarryAtlas.Binomial.Lift29

/-! # Orbit-constant readings on the mixed ternary fibers

The occurrence of three translated copies over the same visible child
and the recovery of the shear and center from child data are external.
-/
noncomputable section
open Polynomial
namespace WittCarryAtlas.Binomial.Lift30
open Witt Ternary Lift27 Lift29
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
local notation "J" => jet 432
local notation "Y" => V 432

variable {D : Type*} {s ε c d : 𝔽} {W A R S : Y} {F : Y → D}

/-- One value on each of the two six-point sets. R is the common
direction and S the direction distinguishing the two sets. -/
def Labels (F : Y → D) (W A R S : Y) (s : 𝔽) (l r : D) :=
  ∀ u : 𝔽, u ≠ 0 → ∀ b : 𝔽,
    F (W + u • A + b • R) = l ∧ F (W + u • (A - s • S) + b • R) = r

/-- Outputs may depend on the translated fiber. The reader cannot
distinguish the orbits even on one translate if it labels all three. -/
theorem collapse (l r : 𝔽 → D)
    (hl : ∀ q : 𝔽, Labels F (W + q • S) A R S s (l q) (r q)) (q : 𝔽) :
    l q = r q := by
  have eq (t : 𝔽) (u : 𝔽) (hu : u ≠ 0) : l (t-u*s) = r t := by
    rw [← (hl (t-u*s) u hu 0).1,← (hl t u hu 0).2]
    congr 1
    rw [smul_sub,smul_smul,sub_smul]
    abel
  have a := eq (q+s) 1 one_ne_zero
  have b := eq (q+s) (-1) (neg_ne_zero.mpr one_ne_zero)
  have e : q+s-(-1)*s = q-1*s :=
    (show ∀ x y : 𝔽, x+y-(-1)*y = x-1*y by decide) q s
  rw [one_mul,add_sub_cancel_right] at a
  rw [e] at b
  exact a.trans (b.symm.trans (eq q 1 one_ne_zero))

theorem obstruction (W A R S : Y) (s : 𝔽) :
    ¬ ∃ F : Y → D, ∀ q : 𝔽, ∃ l r : D,
      Labels F (W + q • S) A R S s l r ∧ l ≠ r := by
  rintro ⟨F,h⟩
  choose l r hr using h
  exact (hr 0).2 (collapse l r (fun q => (hr q).1) 0)

/-- Even with the center supplied an affine form cannot work. -/
theorem affine (L : Y →ₗ[𝔽] 𝔽) (a l r : 𝔽)
    (hl : Labels (fun y => L y + a) W A R S s l r) : l = r := by
  have hp := hl 1 one_ne_zero 0
  have hn := hl (-1) (neg_ne_zero.mpr one_ne_zero) 0
  simp only [zero_smul,add_zero,one_smul,neg_one_smul,map_add,map_neg] at hp hn
  have pair (v t : 𝔽) (h : L W + v + a = t) (k : L W + -v + a = t) : t = L W + a := by
    have e : v = -v := add_left_cancel (add_right_cancel (h.trans k.symm))
    have hz := (show ∀ x : 𝔽, x = -x → x = 0 by decide) v e
    simpa [hz] using h.symm
  exact (pair _ _ hp.1 hn.1).trans (pair _ _ hp.2 hn.2).symm

def slot (i : ℕ) (hi : i < 432) : Y →ₗ[𝔽] 𝔽 :=
  (tail 432).liftQ
    ({ toFun := fun p => p.coeff i
       map_add' := by intro p q; exact coeff_add _ _ _
       map_smul' := by intro a p; exact coeff_smul _ _ _ } : 𝒫 →ₗ[𝔽] 𝔽)
    (fun p hp => le_order_iff.mp (show Van p 432 from hp) i hi)

theorem slot_jet (i : ℕ) (hi : i < 432) (p : 𝒫) :
    slot i hi (J p) = p.coeff i := rfl

def T (c : 𝔽) : Y →ₗ[𝔽] 𝔽 := slot 423 (by decide) - c • slot 414 (by decide)

def square (c d : 𝔽) (y : Y) : 𝔽 := (T c y - d)^2

theorem directions (c : 𝔽) :
    T c (J (X^405)) = 0 ∧ T c (P X) = -c ∧ T c (Q X) = 1 := by
  simp [T,P,Q,slot_jet,coeff_X_pow]

theorem centered (hs : s ≠ 0) (he : ε ≠ 0) (hd : T c W = d) :
    Labels (square c d) W (ε • J (X^405)) (P X + c • Q X) (ε • Q X) s 0 1 := by
  intro u hu b
  obtain ⟨ha,hp,hq⟩ := directions c
  have h : (u * (s * ε))^2 = 1 := unit_sq (mul_ne_zero hu (mul_ne_zero hs he))
  simp only [square,map_add,map_sub,map_smul,hd,ha,hp,hq,smul_eq_mul,
    mul_one,neg_add_cancel,mul_zero,add_zero,sub_self,zero_sub,mul_neg]
  rw [add_sub_cancel_left,neg_sq,h]
  simp

theorem substituted {f : 𝒫} (hf : Lift26.Step f 1 c)
    (hs : s ≠ 0) (he : ε ≠ 0) (hd : T c W = d) :
    Labels (square c d) W (ε • J (f^405)) (P f) (ε • Q f) s 0 1 := by
  have ht : Tangent f := hf.2.1
  rw [fixedA ht,moveP hf,fixedQ ht]
  exact centered hs he hd

set_option maxRecDepth 4096 in
/-- No reader of the prefix up to and including 422 can detect the
second orbit. The discarded direction starts at 423. -/
theorem short (G : V 423 → D) (l r : D)
    (hl : Labels (fun y => G (cut (by decide : 423 ≤ 432) y))
      W A R (ε • Q X) s l r) : l = r := by
  have hq : cut (by decide : 423 ≤ 432) (Q X) = 0 := by
    change jet 423 (X^423 + X^429) = 0
    rw [zero_iff]
    have hx (i : ℕ) : Van (X^i : 𝒫) i :=
      le_order_iff.mpr (X_pow_dvd_iff.mp (dvd_refl _))
    exact (hx 423).add ((hx 429).cut (by decide))
  obtain ⟨hu,hv⟩ := hl 1 one_ne_zero 0
  simp only [map_add,map_sub,map_smul,hq,smul_zero,sub_zero] at hu hv
  exact hu.symm.trans hv

end WittCarryAtlas.Binomial.Lift30
