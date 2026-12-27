import WittCarryAtlas.Binomial.List18
import Mathlib.LinearAlgebra.Quotient.Basic

/-! # Discrepancy spaces and linear transport at finite precision

The denominator is a vector subspace. No product of two classes is used.
All cutoffs are exclusive.
-/
noncomputable section
open Polynomial
namespace WittCarryAtlas.Binomial.Cohom20
open Witt Ternary Transport18 Response18 List18
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {n m k j i r s : ℕ} {p q : 𝒫} {x y β : 𝔽}

def cubes (n : ℕ) : Submodule 𝔽 𝒫 where
  carrier := {p | ∀ i < n, ¬3 ∣ i → p.coeff i = 0}
  zero_mem' := by intro i _ _; simp
  add_mem' := by
    intro p q hp hq i hi hd
    rw [coeff_add,hp i hi hd,hq i hi hd,add_zero]
  smul_mem' := by
    intro a p hp i hi hd
    rw [coeff_smul,hp i hi hd,smul_zero]

theorem mem_cubes : p ∈ cubes n ↔ ∃ u : 𝒫, Van (p-u^3) n := by
  change (∀ i < n, ¬3 ∣ i → p.coeff i = 0) ↔ _
  rw [← criterion]
  simp only [Rel,sub_zero]

abbrev H (n : ℕ) := 𝒫 ⧸ cubes n
def cls (n : ℕ) : 𝒫 →ₗ[𝔽] H n := (cubes n).mkQ

theorem onto (n : ℕ) : Function.Surjective (cls n) := (cubes n).mkQ_surjective

theorem eq_iff : cls n p = cls n q ↔ Rel p q n :=
  Iff.trans (Submodule.Quotient.eq (cubes n) (x:=p) (y:=q)) mem_cubes

theorem zero_iff : cls n p = 0 ↔ Rel p 0 n := by
  rw [← eq_iff,map_zero]

def cut (h : m ≤ n) : H n →ₗ[𝔽] H m :=
  Submodule.factor (show cubes n ≤ cubes m from
    fun _ hp i hi hd => hp i (lt_of_lt_of_le hi h) hd)

theorem cut_cls (h : m ≤ n) (p : 𝒫) : cut h (cls n p) = cls m p := rfl

theorem cut_onto (h : m ≤ n) : Function.Surjective (cut h) := by
  intro v
  obtain ⟨p,rfl⟩ := onto m v
  exact ⟨cls n p,rfl⟩

theorem cut_comp (h : m ≤ n) (g : k ≤ m) : (cut g).comp (cut h) = cut (g.trans h) := by
  apply LinearMap.ext
  intro v
  obtain ⟨p,rfl⟩ := onto n v
  rfl

/-- The fiber over zero is exactly the last monomial, which may itself be zero. -/
theorem cut_kernel (v : H (n+1)) :
    cut (Nat.le_succ n) v = 0 ↔ ∃ a : 𝔽, v = cls (n+1) (C a*X^n) := by
  obtain ⟨p,rfl⟩ := onto (n+1) v
  rw [cut_cls,zero_iff,criterion]
  constructor
  · intro h
    refine ⟨p.coeff n,eq_iff.mpr (mem_cubes.mp ?_)⟩
    intro i hi hd
    rw [coeff_sub,coeff_C_mul_X_pow]
    split
    · subst i; exact sub_self _
    · rw [h i (by omega) hd,sub_zero]
  · rintro ⟨a,ha⟩ i hi hd
    rw [(eq_iff.mp ha).read (by omega : i < n+1) hd,coeff_C_mul_X_pow]
    split <;> first | rfl | omega

theorem slot_zero (a : 𝔽) :
    cls (n+1) (C a*X^n) = 0 ↔ 3 ∣ n ∨ a = 0 := by
  rw [zero_iff,criterion]
  constructor
  · intro h
    by_cases hd : 3 ∣ n
    · exact Or.inl hd
    · exact Or.inr (by simpa using h n (by omega) hd)
  · rintro (hd|rfl) i _ hi
    · rw [coeff_C_mul_X_pow]
      split <;> first | rfl | omega
    · simp

/-- A fixed polynomial can act on this quotient by multiplication exactly
when it is a cube through the target precision. -/
theorem descends (u : 𝒫) :
    (∀ p q, cls n p = cls n q → cls n (u*p) = cls n (u*q)) ↔ cls n u = 0 := by
  constructor
  · intro h
    have hc : cls n 1 = cls n 0 := eq_iff.mpr ⟨1,by simpa using Van.zero n⟩
    simpa using h 1 0 hc
  · intro h p q hp
    obtain ⟨a,ha⟩ := zero_iff.mp h
    rw [sub_zero] at ha
    obtain ⟨b,hb⟩ := eq_iff.mp hp
    apply eq_iff.mpr
    refine ⟨a*b,?_⟩
    convert (ha.right (p-q)).add (hb.left (a^3)) using 1
    ring

private def multiply (u : 𝒫) : 𝒫 →ₗ[𝔽] 𝒫 where
  toFun p := u*p
  map_add' := mul_add u
  map_smul' := by intro a p; exact mul_smul_comm a u p

/-- The target may use any precision up to the full gain. -/
def move (x : 𝔽) (j : ℕ) (h : m ≤ n+3*j) : H n →ₗ[𝔽] H m :=
  (cubes n).mapQ (cubes m) (multiply (T x j)) (by
    intro p hp
    change T x j * p ∈ cubes m
    apply mem_cubes.mpr
    have hr : Rel p 0 n := by simpa only [Rel,sub_zero] using mem_cubes.mp hp
    simpa only [Rel,mul_zero,sub_zero] using (shift hr x j).cut h)

theorem move_cls (h : m ≤ n+3*j) (p : 𝒫) :
    move x j h (cls n p) = cls m (T x j*p) := rfl

theorem move_id (n : ℕ) : move 1 0 (le_refl n) = LinearMap.id (M := H n) (R := 𝔽) := by
  apply LinearMap.ext
  intro v
  obtain ⟨p,rfl⟩ := onto n v
  simp [move_cls,T]

theorem move_comp (h : m ≤ n+3*j) (g : k ≤ m+3*i) :
    (move y i g).comp (move x j h) = move (x*y) (j+i) (by omega : k ≤ n+3*(j+i)) := by
  apply LinearMap.ext
  intro v
  obtain ⟨p,rfl⟩ := onto n v
  rw [LinearMap.comp_apply,move_cls,move_cls,move_cls,T,T,T,map_mul C x y,Nat.mul_add,pow_add]
  congr 1
  ring

theorem natural (h : m ≤ n) (x : 𝔽) (j : ℕ) :
    (cut (Nat.add_le_add_right h (3*j))).comp (move x j (le_refl (n+3*j))) =
      (move x j (le_refl (m+3*j))).comp (cut h) := by
  apply LinearMap.ext
  intro v
  obtain ⟨p,rfl⟩ := onto n v
  rfl

theorem move_kernel (v : H n) :
    move x j (le_refl (n+3*j)) v = 0 ↔ x = 0 ∨ v = 0 := by
  obtain ⟨p,rfl⟩ := onto n v
  rw [move_cls,zero_iff,zero_iff]
  exact reflect_zero (Rel.refl _ _)

theorem injective (hx : x ≠ 0) : Function.Injective (move x j (le_refl (n+3*j))) := by
  intro v w hv
  apply sub_eq_zero.mp
  exact ((move_kernel (x:=x) (j:=j) (v-w)).mp (by rw [map_sub,hv,sub_self])).resolve_left hx

/-- Full precision gives an exact sequence for every nonzero scalar. -/
theorem exact_shift (hx : x ≠ 0) :
    LinearMap.range (move x j (le_refl (n+3*j))) =
      LinearMap.ker (cut (Nat.le_add_left (3*j) n)) := by
  ext v
  rw [LinearMap.mem_ker]
  constructor
  · rintro ⟨u,rfl⟩
    obtain ⟨p,rfl⟩ := onto n u
    rw [move_cls,cut_cls,zero_iff]
    refine ⟨0,?_⟩
    have hv : Van (X^(3*j)) (3*j) := le_order_iff.mpr (X_pow_dvd_iff.mp (dvd_refl _))
    simpa [T] using (hv.left (C x)).right p
  · obtain ⟨q,rfl⟩ := onto (n+3*j) v
    rw [cut_cls,zero_iff,Rel,sub_zero]
    rintro ⟨u,hu⟩
    obtain ⟨p,hp⟩ := X_pow_dvd_iff.mpr (le_order_iff.mp hu)
    refine ⟨cls n (C x*p),?_⟩
    rw [move_cls]
    symm
    apply eq_iff.mpr
    refine ⟨u,?_⟩
    have ht : T x j*(C x*p) = X^(3*j)*p := by
      calc
        _ = (C x)^2*(X^(3*j)*p) := by unfold T; ring
        _ = _ := by rw [← map_pow,unit_sq hx,map_one,one_mul]
    rw [ht,← hp,sub_sub_cancel,sub_self]
    exact Van.zero _

theorem factor_append (x β : 𝔽) (u v : Pairs) :
    factor x β (u++v) = factor x β u * factor x (trit β u) v := by
  induction u generalizing β with
  | nil => simp [trit,factor]
  | cons t u ih =>
    obtain ⟨a,b⟩ := t
    rw [List.cons_append,factor,factor,trit_cons,ih,← mul_assoc]

theorem gain_append (m : ℕ) (u v : Pairs) :
    gain m (u++v) = gain m u + gain (m*3^u.length) v := by
  induction u generalizing m with
  | nil => simp [gain]
  | cons t u ih =>
    obtain ⟨a,b⟩ := t
    rw [List.cons_append,gain_cons,gain_cons,ih,List.length_cons,pow_succ,
      show m*(3^u.length*3) = 3*m*3^u.length by ring,add_assoc]

/-- One may discard precision at the intermediate stage if the final
target stays within the precision available from there. -/
theorem path_comp (x β : 𝔽) (u v : Pairs)
    (hu : r ≤ n+3*gain m u) (hv : s ≤ r+3*gain (m*3^u.length) v) :
    (move (factor x (trit β u) v) (gain (m*3^u.length) v) hv).comp
      (move (factor x β u) (gain m u) hu) =
    move (factor x β (u++v)) (gain m (u++v))
      (by rw [gain_append]; omega : s ≤ n+3*gain m (u++v)) := by
  rw [move_comp,factor_append]
  simp only [gain_append]

theorem realize {w : List 𝔽} {l : Pairs} (h : Start w m x β) (hl : List18.Units l)
    (hn : n ≤ 17*m-1) :
    cls (n+3*gain m l) (E (run w l) (trit β l)) =
      move (factor x β l) (gain m l) (le_refl (n+3*gain m l)) (cls n (E w β)) :=
  eq_iff.mpr (transport h hl hn)

theorem path_kernel {l : Pairs} (hx : x ≠ 0) (hl : List18.Units l) (v : H n) :
    move (factor x β l) (gain m l) (le_refl (n+3*gain m l)) v = 0 ↔ Hit β l ∨ v = 0 := by
  rw [move_kernel,factor_zero hx hl]

end WittCarryAtlas.Binomial.Cohom20
