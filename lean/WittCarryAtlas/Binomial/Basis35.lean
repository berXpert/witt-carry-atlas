import Mathlib.Algebra.Field.ZMod
import WittCarryAtlas.Binomial.Shear34
import Mathlib.RingTheory.AdjoinRoot
import Mathlib.RingTheory.Adjoin.PowerBasis

/-! # Swapped blocks and their basis on sparse ternary jets -/
noncomputable section
open Polynomial WittCarryAtlas.Binomial.Shear34
namespace WittCarryAtlas.Binomial.Basis35
local notation "𝔽" => ZMod 3

variable {m : ℕ} {l : 𝔽}

def t (m : ℕ) (l : 𝔽) := scalar m l * x m
def a (m : ℕ) (l : 𝔽) := 1 - t m l
def b (m : ℕ) (l : 𝔽) := 1 + t m l
def ratio (m : ℕ) (l : 𝔽) := Ring.inverse (a m l) * b m l
def rev (m : ℕ) (l : 𝔽) := Ring.inverse (b m l) * a m l

theorem unit_a (m : ℕ) (l : 𝔽) : IsUnit (a m l) := by
  rw [show a m l = den m l (-1) by simp [a,t,den]; ring]
  exact unit_den m l (-1)

theorem unit_b (m : ℕ) (l : 𝔽) : IsUnit (b m l) := by
  simpa [den,b,t] using unit_den m l 1

theorem ar (m : ℕ) (l : 𝔽) : a m l * ratio m l = b m l := by
  rw [ratio,← mul_assoc,Ring.mul_inverse_cancel _ (unit_a m l),one_mul]

theorem br (m : ℕ) (l : 𝔽) : b m l * rev m l = a m l := by
  rw [rev,← mul_assoc,Ring.mul_inverse_cancel _ (unit_b m l),one_mul]

theorem inverse_ratio (m : ℕ) (l : 𝔽) : ratio m l * rev m l = 1 := by
  apply (unit_a m l).mul_left_cancel
  rw [← mul_assoc,ar,br,mul_one]

private theorem twice (m : ℕ) (l : 𝔽) : t m l + t m l = -t m l := by
  rw [t,← add_mul,← map_add,show l+l = -l from
    (show ∀ z : 𝔽, z+z = -z by decide) l,map_neg]
  ring

theorem generates (m : ℕ) (hl : l ≠ 0) : Algebra.adjoin 𝔽 {ratio m l} = ⊤ := by
  let S := Algebra.adjoin 𝔽 {ratio m l}
  let v := ratio m l - 1
  have hv : v ∈ S := S.sub_mem (Algebra.subset_adjoin (Set.mem_singleton _)) S.one_mem
  have he : a m l * v = -t m l := by
    rw [show v = ratio m l - 1 from rfl,mul_sub,ar,mul_one,b,a,← twice]
    ring
  have hn : v^(m+1) = 0 := by
    apply ((unit_a m l).pow (m+1)).mul_left_cancel
    rw [← mul_pow,he,show -t m l = (-scalar m l)*x m by unfold t; ring,mul_pow,nil,mul_zero,mul_zero]
  have step : ∀ n : ℕ, v^n*t m l ∈ S → t m l ∈ S := by
    intro n
    induction n with
    | zero => simp
    | succ n ih =>
      intro h
      apply ih
      have eq : t m l = v*t m l - v := by
        rw [a] at he
        calc
          _ = -((1-t m l)*v) := by rw [he,neg_neg]
          _ = _ := by ring
      rw [show v^n*t m l = v^(n+1)*t m l - v^(n+1) by
        calc
          _ = v^n*(v*t m l - v) := congrArg (v^n * ·) eq
          _ = _ := by ring]
      exact S.sub_mem h (S.pow_mem hv _)
  have ht := step (m+1) (by rw [hn,zero_mul]; exact S.zero_mem)
  have hx : x m ∈ S := by
    have h : scalar m l * t m l ∈ S := S.mul_mem (S.algebraMap_mem l) ht
    rw [t,← mul_assoc,← map_mul,show l*l = 1 from
      (show ∀ z : 𝔽, z ≠ 0 → z*z = 1 by decide) l hl,map_one,one_mul] at h
    exact h
  apply top_unique
  have htop : Algebra.adjoin 𝔽 {x m} = ⊤ :=
    AdjoinRoot.adjoinRoot_eq_top (f := (X^(m+1) : Polynomial 𝔽))
  rw [← htop]
  exact Algebra.adjoin_le (Set.singleton_subset_iff.mpr hx)

def powers (m : ℕ) (hl : l ≠ 0) : PowerBasis 𝔽 (R m) := by
  letI : Module.Finite 𝔽 (R m) :=
    (monic_X_pow (m+1) : (X^(m+1) : Polynomial 𝔽).Monic).finite_adjoinRoot
  exact PowerBasis.ofAdjoinEqTop (K := 𝔽) (S := R m) (x := ratio m l) (Algebra.IsIntegral.isIntegral (R := 𝔽) (A := R m) (ratio m l)) (generates m hl)

theorem powers_gen (m : ℕ) (hl : l ≠ 0) : (powers m hl).gen = ratio m l := rfl

theorem powers_dim (m : ℕ) (hl : l ≠ 0) : (powers m hl).dim = m+1 := by
  rw [← PowerBasis.finrank]
  exact (finrank_quotient_span_eq_natDegree (f := (X^(m+1) : Polynomial 𝔽))).trans
    (natDegree_X_pow _)

def plus (l : 𝔽) (w : State m) : State m :=
  (a m l * (w.1 - x m * w.2), b m l * w.2)

def minus (l : 𝔽) (w : State m) : State m :=
  (b m l * (w.1 - x m * w.2), a m l * w.2)

theorem pair_formulas (hl : l ≠ 0) (w : State m) (hw : ct m w.1 = l) (hz : ct m w.2 = 0) :
    T m l (-1) 1 (T m l 1 1 w) = plus l w ∧
    T m l 1 1 (T m l (-1) (-1) w) = minus l w := by
  constructor
  · simpa [plus,a,b,t,den] using two_pair hl one_ne_zero w hw hz
  · have h := two_pair hl (p := -1) (by decide) w hw hz
    rw [neg_neg] at h
    rw [h]
    apply Prod.ext <;> simp [minus,a,b,t,den] <;> ring

def d (m : ℕ) (l : 𝔽) := a m l * b m l
def delta (m : ℕ) (l : 𝔽) := x m * (ratio m l - rev m l)
def off (m : ℕ) (l : 𝔽) := -x m * (1 + ratio m l)

def copy (l : 𝔽) (swap : Bool) (w : State m) :=
  if swap then plus l (minus l w) else minus l (plus l w)

theorem copy_formula (l : 𝔽) (s : Bool) (w : State m) :
    copy l s w =
      (d m l * (w.1 + w.2 * (off m l + delta m l * (if s then 1 else 0))),
        d m l * w.2) := by
  cases s
  · simp only [copy,plus,minus,d,off,Bool.false_eq_true,if_false,mul_zero,add_zero]
    apply Prod.ext
    · dsimp
      rw [← ar m l]
      ring
    · dsimp; ring
  · simp only [copy,plus,minus,d,off,delta,if_true,mul_one]
    apply Prod.ext
    · dsimp
      rw [← br m l]
      ring
    · dsimp; ring

def height (l c : 𝔽) (w : State m) :=
  copy l (decide (c = -1)) (copy l (decide (c ≠ 0)) w)

theorem height_formula (l c : 𝔽) (w : State m) :
    height l c w =
      (d m l ^ 2 * (w.1 + w.2 * (off m l + off m l + delta m l * scalar m c)),
        d m l ^ 2 * w.2) := by
  have h : scalar m c = (if decide (c ≠ 0) then 1 else 0) +
      (if decide (c = -1) then 1 else 0) := by
    conv_lhs => rw [show c = (if decide (c ≠ 0) then 1 else 0) +
      (if decide (c = -1) then 1 else 0) from
      (show ∀ u : 𝔽, u = (if decide (u ≠ 0) then 1 else 0) +
        (if decide (u = -1) then 1 else 0) by decide) c]
    simp [apply_ite (scalar m)]
  rw [height,copy_formula,copy_formula,h]
  apply Prod.ext <;> dsimp <;> ring

def value (m : ℕ) (l : 𝔽) : List 𝔽 → R m
  | [] => 0
  | c :: cs => scalar m c + ratio m l * value m l cs

def block (l : 𝔽) : List 𝔽 → State m → State m
  | [], w => w
  | c :: cs, w =>
    block l cs (if cs = [] then height l c w else plus l (height l c w))

def diag (m : ℕ) (l : 𝔽) : ℕ → R m
  | 0 => 1
  | n+1 => diag m l n * (if n = 0 then 1 else a m l) * d m l ^ 2

theorem unit_diag (m : ℕ) (l : 𝔽) (n : ℕ) : IsUnit (diag m l n) := by
  induction n with
  | zero => exact isUnit_one
  | succ n ih =>
    rw [diag]
    exact (ih.mul (by split; exact isUnit_one; exact unit_a _ _)).mul
      (((unit_a m l).mul (unit_b m l)).pow 2)

theorem variation (l : 𝔽) (cs : List 𝔽) (u v z : R m) :
    block l cs (u+z,v) =
      ((block l (List.replicate cs.length 0) (u,v)).1 +
        diag m l cs.length * (z + x m * v * (ratio m l - rev m l) * value m l cs),
       (block l (List.replicate cs.length 0) (u,v)).2) := by
  induction cs generalizing u v z with
  | nil => simp [block,diag,value]
  | cons c cs ih =>
    cases cs with
    | nil =>
      simp [block,diag,value,height_formula,delta]
      ring
    | cons e es =>
      rw [List.length_cons,List.replicate_succ]
      conv_lhs => rw [block]
      conv_rhs => rw [block]
      simp only [List.length_cons,List.replicate_succ,List.cons_ne_nil,if_false,
        height_formula,plus,map_zero,mul_zero,add_zero]
      let U := a m l * (d m l ^ 2 * (u + v * (off m l + off m l)) -
        x m * (d m l ^ 2 * v))
      let V := b m l * (d m l ^ 2 * v)
      let Z := a m l * d m l ^ 2 * (z + v * delta m l * scalar m c)
      have h := ih U V Z
      simp only [List.length_cons,List.replicate_succ] at h
      rw [show a m l * (d m l ^ 2 * (u + z + v * (off m l + off m l +
          delta m l * scalar m c)) - x m * (d m l ^ 2 * v)) = U + Z by
          dsimp [U,Z]; ring,h]
      conv_rhs => rw [diag,value,if_neg (Nat.succ_ne_zero _)]
      apply Prod.ext
      · dsimp only [U,V,Z,delta]
        rw [← ar m l]
        ring
      · rfl

theorem swapped (l : 𝔽) (cs : List 𝔽) (w : State m) :
    block l cs w =
      ((block l (List.replicate cs.length 0) w).1 +
        x m * diag m l cs.length * w.2 * (ratio m l - rev m l) * value m l cs,
       (block l (List.replicate cs.length 0) w).2) := by
  have h := variation l cs w.1 w.2 0
  rw [add_zero,zero_add,Prod.mk.eta] at h
  rw [h]
  congr 1
  ring

theorem factor (m : ℕ) (l : 𝔽) :
    d m l * delta m l = x m ^ 2 * scalar m l := by
  have h : d m l * (ratio m l - rev m l) = t m l := by
    calc
      _ = b m l * (a m l * ratio m l) - a m l * (b m l * rev m l) := by unfold d; ring
      _ = (t m l + t m l) + (t m l + t m l) := by rw [ar,br,a,b]; ring
      _ = t m l := by rw [twice,← neg_add,twice,neg_neg]
  calc
    _ = x m * (d m l * (ratio m l - rev m l)) := by unfold delta; ring
    _ = _ := by rw [h,t]; ring

theorem value_sum (m : ℕ) (l : 𝔽) {r : ℕ} (c : Fin r → 𝔽) :
    value m l (List.ofFn c) = ∑ i, scalar m (c i) * ratio m l ^ i.val := by
  induction r with
  | zero => simp [value]
  | succ r ih =>
    rw [List.ofFn_succ,value,ih,Fin.sum_univ_succ,Finset.mul_sum]
    simp only [Fin.val_zero,pow_zero,mul_one,Fin.val_succ,pow_succ]
    congr 1
    apply Finset.sum_congr rfl
    intro i _
    ring

theorem value_bijective (m : ℕ) (hl : l ≠ 0) :
    Function.Bijective (fun c : Fin (m+1) → 𝔽 => value m l (List.ofFn c)) := by
  rw [← powers_dim m hl]
  have h : (fun c : Fin (powers m hl).dim → 𝔽 => value m l (List.ofFn c)) =
      ⇑(powers m hl).basis.equivFun.symm := by
    funext c
    rw [value_sum,Module.Basis.equivFun_symm_apply]
    apply Finset.sum_congr rfl
    intro i _
    rw [PowerBasis.basis_eq_pow,powers_gen,Algebra.smul_def]
    rfl
  rw [h]
  exact LinearEquiv.bijective _
end WittCarryAtlas.Binomial.Basis35
