import WittCarryAtlas.Ternary.Sharp17
import Mathlib.Algebra.Polynomial.Derivative

/-! # Polynomial pair model and obstruction in characteristic three -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v i : 𝔽} {s n h : ℕ}
variable {j m k : ℕ}
variable {x y z t : 𝒫} {l : List 𝔽}
local notation "Steps" => List (𝔽 × 𝔽)
variable {ds : Steps} {p q r : 𝔽} {g : ℕ}

/-- As in validSteps, the most recent pair comes first. -/
def model17 (x y : 𝒫) : Steps → 𝒫 × 𝒫
  | [] => (x,y)
  | (i,c)::ds =>
    let v := model17 x y ds
    (modA17 v.1 v.2 i c, modB17 v.1 v.2 i)

def res17 (v : 𝒫 × 𝒫) := v.2^9-v.1^17

theorem First.plus_high (hx : First x n a) (hy : Van y m) (hn : n < m) :
    First (x+y) n a := hx.congr (by simpa using hy : Van (x+y-x) m) hn

theorem model17_step (hx : First x (9*k) a) (hy : First y (17*k) b) (hk : 0 < k)
    (i c : 𝔽) : First (modA17 x y i c) (9*(3*k)) a ∧
    First (modB17 x y i) (17*(3*k)) b := by
  have ha := hx.pow 3
  have hb := hy.pow 3
  rw [show ∀ z : 𝔽, z^3 = z by decide,show 3*(9*k) = 9*(3*k) by omega] at ha
  rw [show ∀ z : 𝔽, z^3 = z by decide,show 3*(17*k) = 17*(3*k) by omega] at hb
  constructor
  · apply ha.congr (m := 34*k) _ (by omega)
    have h₁ := (hy.1.pow 2).left (C c)
    have h₂ := (hy.1.left (C i*C c)).mul (hx.1.pow 2)
    have h₃ := (hx.1.pow 4).left (C (i-c))
    apply ((((Van.zero (34*k)).sub (h₁.cut (by omega))).sub
      (h₂.cut (by omega))).add (h₃.cut (by omega))).rewrite_poly
    unfold modA17; ring
  · apply hb.congr (m := 54*k) _ (by omega)
    rw [modB17,sub_right_comm,sub_self]
    exact (Van.zero _).sub (((hx.1.pow 6).left _).cut (by omega))

theorem derivative_modB17 (x y : 𝒫) (i : 𝔽) : derivative (modB17 x y i) = 0 := by
  simp only [modB17,map_sub,derivative_C_mul,derivative_pow]
  rw [show (↑(3:ℕ):𝔽) = 0 by decide,show (↑(6:ℕ):𝔽) = 0 by decide]; simp

theorem derivative_modA17 (x y : 𝒫) (i c : 𝔽) :
    derivative (modA17 x y i c) =
      (C i*C c*y*x+C (i-c)*x^3)*derivative x +
      (C c*y-C i*C c*x^2)*derivative y := by
  simp only [modA17,map_add,map_sub,derivative_mul,derivative_C,derivative_pow]
  rw [show (↑(3:ℕ):𝔽) = 0 by decide,show (↑(2:ℕ):𝔽) = -1 by decide,show (↑(4:ℕ):𝔽) = 1 by decide]
  simp only [map_zero,map_neg,map_one]; norm_num; ring

theorem derivative_model_cube (hy : derivative y = 0) (x : 𝒫) (i c : 𝔽) :
    derivative (modA17 x y i c) = (C i*C c*y*x+C (i-c)*x^3)*derivative x := by
  rw [derivative_modA17,hy,mul_zero,add_zero]

theorem derivative_res17 (x y : 𝒫) :
    derivative (y^9-x^17) = x^16 * derivative x := by
  rw [map_sub,derivative_pow,derivative_pow,show (↑(9:ℕ):𝔽) = 0 by decide,
    show (↑(17:ℕ):𝔽) = -1 by decide]
  simp

theorem derivative_obstruct (hx : First (derivative x) n a) :
    x.coeff (n+1) ≠ 0 ∧ x.trailingDegree ≤ ↑(n+1) := by
  have hn : x.coeff (n+1) ≠ 0 := by
    intro hz
    have h := hx.2.1
    rw [coeff_derivative,hz,zero_mul] at h
    exact hx.2.2 h.symm
  exact ⟨hn,le_of_not_gt fun h => hn (coeff_eq_zero_of_lt_trailingDegree h)⟩

/-- Track the gap g from the degree 13k, with no normalization of the signs. -/
def Primitive17 (v : 𝒫 × 𝒫) (k g : ℕ) :=
  (∃ a, First v.1 (9*k) a) ∧ (∃ b, First v.2 (17*k) b) ∧ derivative v.2 = 0 ∧
  ∃ n u, n+g = 13*k ∧ First (derivative v.1) n u

theorem Primitive17.step (h : Primitive17 (x,y) k g) (hk : 0 < k)
    (hi : i ≠ 0) (hc : c ≠ 0) :
    Primitive17 (modA17 x y i c,modB17 x y i) (3*k) g := by
  obtain ⟨⟨a,ha⟩,⟨b,hb⟩,hy,n,u,hn,hu⟩ := h
  obtain ⟨hx',hy'⟩ := model17_step ha hb hk i c
  refine ⟨⟨_,hx'⟩,⟨_,hy'⟩,derivative_modB17 _ _ _,(17*k+9*k)+n,(i*(c*b)*a)*u,by omega,?_⟩
  rw [derivative_model_cube hy]
  have hf := ((hb.scale hc).scale hi).mul ha
  rw [← mul_assoc (C i)] at hf
  exact (hf.plus_high ((ha.1.pow 3).left _) (by omega)).mul hu


theorem Primitive17.iterate (h : Primitive17 (x,y) k g) (hk : 0 < k)
    (hd : validSteps ds) : Primitive17 (model17 x y ds) (3^ds.length*k) g := by
  induction ds with
  | nil => simpa only [model17,List.length_nil,pow_zero,one_mul] using h
  | cons z ds ih =>
    obtain ⟨i,c⟩ := z
    obtain ⟨⟨hi,hc⟩,ht⟩ := List.forall_mem_cons.mp hd
    rw [model17,List.length_cons,pow_succ',mul_assoc]
    exact (ih ht).step (by positivity) hi hc

theorem Primitive17.orders {v : 𝒫 × 𝒫} (hv : Primitive17 v k g) :
    HasOrder (derivative v.1) (13*k-g) ∧
    HasOrder (derivative (res17 v)) (157*k-g) ∧
    (res17 v).coeff (157*k-g+1) ≠ 0 ∧ (res17 v).trailingDegree ≤ ↑(157*k-g+1 : ℕ) := by
  obtain ⟨⟨a,ha⟩,_,_,n,u,hn,hu⟩ := hv
  have hf := (ha.pow 16).mul hu
  rw [show 16*(9*k)+n = 157*k-g by omega] at hf
  have hr : First (derivative (res17 v)) (157*k-g) (a^16*u) := by
    rw [res17,derivative_res17]; exact hf
  exact ⟨by rw [show 13*k-g = n by omega]; exact hu.order,hr.order,derivative_obstruct hr⟩

theorem first_X17 (n : ℕ) : First (X^n : 𝒫) n 1 :=
  ⟨le_order_iff.mpr fun i hi => by rw [coeff_X_pow,if_neg (by omega)],by simp,one_ne_zero⟩

theorem primitive_start (hx : First x 9 a) (hy : First y 17 b) (i : 𝔽) (hc : c ≠ 0) :
    Primitive17 (modA17 x y i c,modB17 x y i) 3 6 := by
  obtain ⟨ha,hb⟩ := model17_step (k := 1) hx hy (by decide) i c
  have hd : First (derivative y) 16 (-b) := by
    refine ⟨le_order_iff.mpr fun j hj => ?_,?_,neg_ne_zero.mpr hy.2.2⟩
    · rw [coeff_derivative,le_order_iff.mp hy.1 _ (by omega),zero_mul]
    · rw [coeff_derivative,hy.2.1,show (↑(16:ℕ)+1:𝔽) = -1 by decide,mul_neg_one]
  have he : Van (derivative x) 8 := le_order_iff.mpr fun j hj => by
    rw [coeff_derivative,le_order_iff.mp hx.1 _ (by omega),zero_mul]
  have hf := (hy.scale hc).mul hd
  refine ⟨⟨_,ha⟩,⟨_,hb⟩,derivative_modB17 _ _ _,33,(c*b)*(-b),rfl,?_⟩
  apply hf.congr (m := 34) _ (by decide)
  have h₁ := ((hy.1.left (C i*C c)).mul hx.1).mul he
  have h₂ := ((hx.1.pow 3).left (C (i-c))).mul he
  have h₃ := ((hx.1.pow 2).left (C i*C c)).mul hd.1
  rw [derivative_modA17]
  apply ((h₁.add (h₂.cut (by decide))).sub h₃).rewrite_poly
  ring

theorem model17_positive (hx : First x 9 a) (hy : First y 17 b)
    (hd : validSteps ds) (hn : ds ≠ []) :
    Primitive17 (model17 x y ds) (3^ds.length) 6 := by
  induction ds with
  | nil => contradiction
  | cons z ds ih =>
    obtain ⟨i,c⟩ := z
    obtain ⟨⟨hi,hc⟩,ht⟩ := List.forall_mem_cons.mp hd
    rw [model17,List.length_cons,pow_succ']
    by_cases h : ds = []
    · subst ds
      exact primitive_start hx hy i hc
    exact (ih ht h).step (by positivity) hi hc

theorem model17_exact (hd : validSteps ds) (hn : ds ≠ []) :
    let v := model17 (X^9) (X^17) ds
    HasOrder (derivative v.1) (13*3^ds.length-6) ∧
    HasOrder (derivative (res17 v)) (157*3^ds.length-6) ∧
    (res17 v).coeff (157*3^ds.length-5) ≠ 0 ∧
    (res17 v).trailingDegree ≤ ↑(157*3^ds.length-5 : ℕ) := by
  have hp : 0 < 3^ds.length := by positivity
  rw [show 157*3^ds.length-5 = 157*3^ds.length-6+1 by omega]
  exact (model17_positive (first_X17 9) (first_X17 17) hd hn).orders

end WittCarryAtlas.Ternary
