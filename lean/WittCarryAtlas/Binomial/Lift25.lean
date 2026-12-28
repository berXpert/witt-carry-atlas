import WittCarryAtlas.Binomial.Lift24
import WittCarryAtlas.Binomial.Recovery18
import Mathlib.Algebra.Polynomial.Derivative

/-! # The first changing slot under a ternary parameter substitution

The normalized quadratic coefficient is f₂/f₁. All earlier slots,
including the intervening zeros, are invariant.
-/
noncomputable section
open Polynomial
namespace WittCarryAtlas.Binomial.Lift25
open Witt Ternary Recovery18
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {f p g Y E : 𝒫} {i j m d r : ℕ} {S : Finset ℕ} {c : 𝔽}

def quad (f : 𝒫) : 𝔽 := f.coeff 2 / f.coeff 1

def weight (p : 𝒫) (d : ℕ) (S : Finset ℕ) : 𝔽 :=
  ∑ i ∈ S, ((i / (d-i) : ℕ) : 𝔽) * p.coeff i

/-- The next possible contribution from each support point is at d. -/
def Grid (d : ℕ) (S : Finset ℕ) :=
  ∀ i ∈ S, ∃ r ≤ 5, i + 3^r = d ∧ 3^r ∣ i ∧ 2 ∣ (i / 3^r) ∧ 0 < i / 3^r

def ys : Finset ℕ := {324,378,396,402,404}
def es : Finset ℕ := {1134,1188,1206,1212,1214}
def gs : Finset ℕ := {486,648,702,720,726,728}

private theorem gridY : Grid 405 ys := by unfold Grid ys; decide
private theorem gridE : Grid 1215 es := by unfold Grid es; decide
private theorem gridG : Grid 729 gs := by unfold Grid gs; decide

private theorem even_power (hf : HasOrder f 1) (hi : 2 ∣ i) :
    f.coeff 1 ^ i = 1 := by
  obtain ⟨k,rfl⟩ := hi
  rw [pow_mul,unit_sq hf.coeff_ne_zero,one_pow]

private theorem diag (hf : HasOrder f 1) (n : ℕ) : (f^n).coeff n = (f.coeff 1)^n := by
  induction n with
  | zero => simp
  | succ n ih =>
    have hv : Van f 1 := le_of_eq hf.symm
    have hn : Van (f^n) n := by simpa using hv.pow n
    rw [pow_succ,coeff_mul_of_order_ge hn hv,ih,pow_succ]

private theorem linear (p : 𝒫) (m : ℕ) :
    (p^m).coeff 1 = (m : 𝔽) * (p.coeff 0)^(m-1) * p.coeff 1 := by
  have h := congrArg (eval 0) (derivative_pow p m)
  simp only [eval_mul,eval_pow,eval_C,← coeff_zero_eq_eval_zero,coeff_derivative,
    Nat.cast_zero,zero_add,mul_one] at h
  exact h

/-- The coefficient one degree past the leading term of an even power. -/
theorem next (hf : HasOrder f 1) (hm : 0 < m) (he : 2 ∣ m) :
    (f^m).coeff (m+1) = (m : 𝔽) * quad f := by
  obtain ⟨p,hp⟩ := X_pow_dvd_iff.mpr (hasOrder_iff.mp hf).1
  rw [pow_one] at hp
  have hp0 : p.coeff 0 = f.coeff 1 := by rw [hp,coeff_X_mul]
  have hp1 : p.coeff 1 = f.coeff 2 := by rw [hp,coeff_X_mul]
  have hi : (f.coeff 1)^(m-1) = (f.coeff 1)⁻¹ := by
    apply eq_inv_of_mul_eq_one_left
    rw [← pow_succ,Nat.sub_add_cancel hm,even_power hf he]
  rw [hp,mul_pow,Nat.add_comm,coeff_X_pow_mul,linear,hp0,hp1,hi,quad,← hp,div_eq_mul_inv]
  ring

private theorem grid_coeff (f : 𝒫) (r i j : ℕ) :
    (f^(i*3^r)).coeff (j*3^r) = (f^i).coeff j := by
  induction r with
  | zero => simp
  | succ r ih =>
    rw [pow_succ,← Nat.mul_assoc,← Nat.mul_assoc,pow_mul,← expand_cube,
      coeff_expand_mul (by decide : 0 < 3),ih]

theorem first_change (hf : HasOrder f 1) (hg : Grid d S) (hi : i ∈ S) :
    (f^i).coeff d = ((i / (d-i) : ℕ) : 𝔽) * quad f := by
  obtain ⟨r,_,hd,hdiv,he,hp⟩ := hg i hi
  have hm := Nat.div_mul_cancel hdiv
  have hh : d = (i/3^r+1)*3^r := by rw [Nat.add_mul,one_mul,hm,hd]
  have hl : d-i = 3^r := by omega
  rw [hl]
  calc
    _ = (f^((i/3^r)*3^r)).coeff ((i/3^r+1)*3^r) := by rw [hm,← hh]
    _ = _ := by rw [grid_coeff,next hf hp he]

theorem invariant (hf : HasOrder f 1) (hg : Grid d S)
    (hp : Supported p (d-1) S) (hj : j < d) :
    (p.comp f).coeff j = p.coeff j := by
  have hprot : Protected p j := by
    intro i hi hn
    obtain ⟨r,_,hd,hdiv,_⟩ := hg i (hp i (by omega) hn)
    refine ⟨r,hdiv,fun h => ?_⟩
    have := Nat.le_of_dvd (Nat.sub_pos_of_lt hi) (Nat.dvd_sub h hdiv)
    omega
  by_cases hz : p.coeff j = 0
  · rw [hprot.weight hf,hz,zero_mul]
  obtain ⟨r,_,_,hdiv,he,_⟩ := hg j (hp j (by omega) hz)
  apply hprot.read hf
  simpa only [Nat.div_mul_cancel hdiv] using dvd_mul_of_dvd_left he (3^r)

private theorem collect (hf : HasOrder f 1) (hp : Supported p (d-1) S) :
    (p.comp f).coeff d = ∑ i ∈ insert d S, p.coeff i * (f^i).coeff d := by
  rw [comp_eq_sum_left,sum_def,finsetSum_coeff]
  simp only [coeff_C_mul]
  let t := insert d S
  trans ∑ i ∈ p.support ∪ t, p.coeff i * (f^i).coeff d
  · apply Finset.sum_subset Finset.subset_union_left
    intro i _ hi
    rw [notMem_support_iff.mp hi,zero_mul]
  · symm
    apply Finset.sum_subset Finset.subset_union_right
    intro i hi hn
    have hmem := (Finset.mem_union.mp hi).resolve_right hn
    have hlt : d < i := by
      by_contra h
      apply hn
      apply Finset.mem_insert.mpr
      by_cases he : i = d
      · exact Or.inl he
      exact Or.inr (hp i (by omega) (mem_support_iff.mp hmem))
    have hv : Van (f^i) i := by simpa using (show Van f 1 from le_of_eq hf.symm).pow i
    rw [le_order_iff.mp hv d hlt,mul_zero]

theorem law (hf : HasOrder f 1) (hg : Grid d S) (hp : Supported p (d-1) S)
    (hd : Odd d) :
    (p.comp f).coeff d = f.coeff 1 * p.coeff d + quad f * weight p d S := by
  have hn : d ∉ S := by
    intro h
    obtain ⟨r,_,he,_⟩ := hg d h
    have : 0 < 3^r := Nat.pow_pos (by decide : 0 < 3)
    omega
  have hh : (f.coeff 1)^d = f.coeff 1 := by
    obtain ⟨k,hk⟩ := hd
    rw [hk,pow_succ,even_power hf (dvd_mul_right _ _),one_mul]
  rw [collect hf hp,Finset.sum_insert hn,diag hf,hh,mul_comm (p.coeff d),weight,Finset.mul_sum]
  congr 1
  apply Finset.sum_congr rfl
  intro i hi
  rw [first_change hf hg hi]
  ring

theorem early (hf : HasOrder f 1) (hy : Supported Y 404 ys) (he : Supported E 1214 es)
    (hg : Supported g 728 gs) :
    Van (Y.comp f-Y) 405 ∧ Van (E.comp f-E) 1215 ∧ Van (g.comp f-g) 729 :=
  ⟨Van.of_eq (fun _ hj => invariant hf gridY hy hj),
    Van.of_eq (fun _ hj => invariant hf gridE he hj),
    Van.of_eq (fun _ hj => invariant hf gridG hg hj)⟩

theorem parent (hf : HasOrder f 1) (hy : Supported Y 404 ys) :
    (Y.comp f).coeff 405 = f.coeff 1 * Y.coeff 405 + quad f * weight Y 405 ys :=
  law hf gridY hy ⟨202,rfl⟩

theorem discrepancy (hf : HasOrder f 1) (he : Supported E 1214 es) :
    (E.comp f).coeff 1215 = f.coeff 1 * E.coeff 1215 + quad f * weight E 1215 es :=
  law hf gridE he ⟨607,rfl⟩

theorem response (hf : HasOrder f 1) (hg : Supported g 728 gs) :
    (g.comp f).coeff 729 = f.coeff 1 * g.coeff 729 + quad f * weight g 729 gs :=
  law hf gridG hg ⟨364,rfl⟩

theorem tangent_test (hf : HasOrder f 1) (ht : f.coeff 1 = 1)
    (hy : Supported Y 404 ys) (he : Supported E 1214 es) :
    (Van (E.comp f-E) 1216 ∧ (Y.comp f).coeff 405 ≠ Y.coeff 405) ↔
      weight E 1215 es = 0 ∧ weight Y 405 ys ≠ 0 ∧ f.coeff 2 ≠ 0 := by
  have hv : Van (E.comp f-E) 1216 ↔ (E.comp f).coeff 1215 = E.coeff 1215 := by
    constructor
    · exact fun h => h.eq _ (by decide)
    · intro h
      apply Van.of_eq
      intro i hi
      rcases Nat.lt_or_eq_of_le (Nat.lt_succ_iff.mp hi) with hlt|rfl
      · exact invariant hf gridE he hlt
      · exact h
  rw [hv,parent hf hy,discrepancy hf he,quad,ht,div_one,one_mul,one_mul]
  simp only [ne_eq,add_eq_left,mul_eq_zero]
  tauto

theorem tangent_exists (hy : Supported Y 404 ys) (he : Supported E 1214 es) :
    (∃ f : 𝒫, HasOrder f 1 ∧ f.coeff 1 = 1 ∧ Van (E.comp f-E) 1216 ∧
      (Y.comp f).coeff 405 ≠ Y.coeff 405) ↔
      weight E 1215 es = 0 ∧ weight Y 405 ys ≠ 0 := by
  constructor
  · rintro ⟨f,hf,ht,hv⟩
    obtain ⟨a,b,_⟩ := (tangent_test hf ht hy he).mp hv
    exact ⟨a,b⟩
  · rintro ⟨a,b⟩
    let t : 𝒫 := X+X^2
    have ht : t.coeff 1 = 1 := by simp [t,coeff_X_pow]
    have hf : HasOrder t 1 := by
      apply hasOrder_iff.mpr
      refine ⟨?_,by rw [ht]; exact one_ne_zero⟩
      intro i hi
      rw [show i = 0 by omega]
      simp [t,coeff_X_pow]
    refine ⟨t,hf,ht,(tangent_test hf ht hy he).mpr ⟨a,b,?_⟩⟩
    simp [t,coeff_X_pow,coeff_X]

/-- Width three can add a genuine condition even when the first test vanishes. -/
theorem later (hf : HasOrder f 1) (h : Van (((X^1216 : 𝒫).comp f)-X^1216) 1218) :
    f.coeff 2 = 0 := by
  have hh := h.eq 1217 (by decide)
  rw [pow_comp,X_comp,coeff_X_pow,if_neg (by decide),next hf (by decide) (by decide),
    show ((1216:ℕ):𝔽) = 1 by decide,one_mul,quad] at hh
  exact (div_eq_zero_iff.mp hh).resolve_right hf.coeff_ne_zero

theorem width_three (hy : Supported Y 404 ys) (hf : HasOrder f 1)
    (ht : f.coeff 1 = 1) (h : Van (((X^1216 : 𝒫).comp f)-X^1216) 1218) :
    (Y.comp f).coeff 405 = Y.coeff 405 := by
  rw [parent hf hy,quad,later hf h,zero_div,zero_mul,ht,one_mul,add_zero]

end WittCarryAtlas.Binomial.Lift25
