import Step6
import Mathlib.Algebra.Polynomial.Expand
import Mathlib.Algebra.Polynomial.Div
import Mathlib.Tactic.Ring

noncomputable section
namespace Matrix7
open Polynomial Step6
local notation "K" => ZMod 3
local notation "P" => Polynomial (ZMod 3)
variable {m : ℕ} {p q f g : P}

def param (r : P) := X * (1+X*r)
def poly (v : Jet m) : P := ∑ i : Fin m, C (v i) * X^i.val

theorem coeffPoly (v : Jet m) (i : Fin m) : (poly v).coeff i.val = v i := by
  unfold poly
  rw [finsetSum_coeff, Finset.sum_eq_single i]
  · simp
  · intro j _ h
    rw [coeff_C_mul_X_pow, if_neg (fun e => h (Fin.ext e.symm))]
  · simp

def Match (m : ℕ) (p q : P) := ∀ i < m, ¬3 ∣ i → p.coeff i = q.coeff i

theorem expandCube (x : P) : expand K 3 x = x^3 := by
  rw [← map_frobenius_expand 3]
  ext i
  rw [coeff_map,frobenius_def]
  exact (show ∀ a : K, a = a^3 by decide) _

theorem description : Match m p q ↔ ∃ r : P, X^m ∣ p-q-r^3 := by
  constructor
  · intro h
    refine ⟨contract 3 (p-q), X_pow_dvd_iff.mpr ?_⟩
    intro i hi
    rw [coeff_sub, sub_eq_zero, ← expandCube, coeff_expand (by decide : 0 < 3)]
    split
    · rename_i hd
      rw [coeff_contract (by decide : 3 ≠ 0), Nat.div_mul_cancel hd]
    · rw [coeff_sub, h i hi (by assumption), sub_self]
  · rintro ⟨r,hr⟩ i hi hd
    have e := X_pow_dvd_iff.mp hr i hi
    rwa [coeff_sub, ← expandCube, coeff_expand (by decide : 0 < 3), if_neg hd,
      sub_zero, coeff_sub, sub_eq_zero] at e

theorem descend (h : Match m p q) (r : P) :
    Match m (p.comp (param r)) (q.comp (param r)) := by
  obtain ⟨a,b,hb⟩ := description.mp h
  refine description.mpr ⟨a.comp (param r), ?_⟩
  rw [← pow_comp, ← sub_comp, ← sub_comp, hb, mul_comp, pow_comp, X_comp]
  exact dvd_mul_of_dvd_left (pow_dvd_pow_of_dvd (dvd_mul_right _ _) m) _

def applyJet (r : P) (v : Jet m) : Jet m := fun i =>
  if 3 ∣ i.val then v i else ((poly v).comp (param r)).coeff i.val

theorem truncate (r : P) (v : Jet m) :
    Match m (poly (applyJet r v)) ((poly v).comp (param r)) := by
  intro i hi hd
  rw [coeffPoly _ (⟨i,hi⟩ : Fin m)]
  exact if_neg hd

theorem congruence (h : X^m ∣ f-g) (p : P) :
    X^m ∣ p.comp f - p.comp g := by
  induction p using Polynomial.induction_on' with
  | add p q hp hq =>
    rw [add_comp, add_comp, add_sub_add_comm]
    exact dvd_add hp hq
  | monomial n a =>
    rw [monomial_comp, monomial_comp, ← mul_sub]
    apply dvd_mul_of_dvd_right
    induction n with
    | zero => simp
    | succ n ih =>
      rw [show f^(n+1)-g^(n+1) = (f^n-g^n)*f + g^n*(f-g) by ring]
      exact dvd_add (dvd_mul_of_dvd_left ih _) (dvd_mul_of_dvd_right h _)

theorem compose (r s t : P) (h : X^m ∣ param t - (param s).comp (param r))
    (v : Jet m) : applyJet t v = applyJet r (applyJet s v) := by
  funext i
  by_cases hi : 3 ∣ i.val
  · simp [applyJet, hi]
  · have e := descend (truncate s v) r i.val i.isLt hi
    rw [comp_assoc] at e
    have a := X_pow_dvd_iff.mp (congruence h (poly v)) i.val i.isLt
    rw [coeff_sub, sub_eq_zero] at a
    unfold applyJet
    rw [if_neg hi, if_neg hi]
    exact a.trans e.symm

theorem triangle (r : P) (j k : ℕ) :
    ((param r)^j).coeff k =
      if k < j then 0 else ((1+X*r)^j).coeff (k-j) := by
  rw [param, mul_pow, coeff_X_pow_mul']
  split <;> split <;> first | rfl | omega

theorem diagonal (r : P) (i : ℕ) : ((param r)^i).coeff i = 1 := by
  rw [triangle, if_neg (lt_irrefl _), Nat.sub_self]
  change constantCoeff ((1+X*r)^i) = 1
  rw [map_pow,map_add,map_mul]
  simp

theorem coeffAction (r : P) (v : Jet m) (k : ℕ) :
    ((poly v).comp (param r)).coeff k =
      ∑ i : Fin m, ((param r)^i.val).coeff k * v i := by
  unfold poly
  rw [← coe_compRingHom_apply, map_sum, finsetSum_coeff]
  apply Finset.sum_congr rfl
  intro i _
  rw [coe_compRingHom_apply, mul_comp, C_comp, X_pow_comp, coeff_C_mul, mul_comm]

variable {G : Type}

def entries (R : G → P) (g : G) (k i : Fin m) : K :=
  if 3 ∣ k.val then 0 else ((param (R g))^i.val).coeff k.val

theorem matrixEq (R : G → P) (g : G) (v : Jet m) :
    applyJet (R g) v = matrix (entries R) g v := by
  funext k
  unfold applyJet matrix
  split
  next h => simp [entries,h]
  next h =>
    rw [coeffAction]
    conv_rhs => lhs; rw [show v k = ∑ i : Fin m, if i = k then v i else 0 by simp]
    rw [← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro i _
    rcases lt_trichotomy i k with hi|rfl|hi
    · simp [hi,hi.ne,entries,h]
    · simp [diagonal]
    · rw [triangle, if_pos (show k.val < i.val from hi)]
      simp [hi.ne',not_lt.mpr hi.le]

variable [Group G]

structure Parameters (G : Type) [Group G] (m : ℕ) where
  R : G → P
  unit : X^m ∣ param (R 1) - X
  law : ∀ g h, X^m ∣ param (R (g*h)) - (param (R h)).comp (param (R g))

variable (S : Parameters G m)

def action : Triangular G m where
  act := matrix (entries S.R)
  lower g k v w h := matrixLower k v (entries S.R) g w h
  mul g h v := by
    rw [← matrixEq, ← matrixEq, ← matrixEq]
    exact compose _ _ _ (S.law g h) v

theorem concrete (g : G) (v : Jet m) (k : Fin m) (hk : ¬3 ∣ k.val) :
    (action S).act g v k = ((poly v).comp (param (S.R g))).coeff k.val := by
  change matrix (entries S.R) g v k = _
  rw [← matrixEq]
  exact if_neg hk

theorem retained (v : Jet m) (k : Fin m) (hk : ¬3 ∣ k.val)
    (hs : Stays (action S) k v) (w : Jet m) (hw : Agrees k w v) (g : G) :
    (∀ i ≤ k, (action S).act g w i = w i) ↔
      ((poly v).comp (param (S.R g))).coeff k.val = v k := by
  rw [extension (action S) k v hs w hw]
  change (action S).act g v k - v k = 0 ↔ _
  rw [concrete S g v k hk, sub_eq_zero]

theorem firstFixed (p r : P) (k : ℕ) (h : X^k ∣ p) :
    (p.comp (param r)).coeff k = p.coeff k := by
  obtain ⟨a,rfl⟩ := h
  have e : (a.comp (param r)).coeff 0 = a.coeff 0 := by
    have h0 : X^1 ∣ param r - 0 := by rw [pow_one,sub_zero]; exact dvd_mul_right _ _
    have hh := X_pow_dvd_iff.mp (congruence h0 a) 0 (by decide)
    rw [coeff_sub, sub_eq_zero, comp_zero] at hh
    simpa [← coeff_zero_eq_eval_zero] using hh
  rw [mul_comp, X_pow_comp, show (param r)^k = X^k * (1+X*r)^k from mul_pow _ _ _,
    mul_assoc, coeff_X_pow_mul', coeff_X_pow_mul', if_pos le_rfl, if_pos le_rfl, Nat.sub_self]
  change constantCoeff ((1+X*r)^k * a.comp (param r)) = a.coeff 0
  rw [map_mul, map_pow, map_add, map_mul, show constantCoeff (X : P) = 0 by simp, zero_mul, add_zero, map_one,
    one_pow, one_mul]
  exact e

def coordinate (k : ℕ) (g : G) : K :=
  if k < m then (param (S.R g)-X).coeff k else 0

theorem leadingAdd (k : ℕ) (g h : G) (hh : ∀ i < k, coordinate S i h = 0) :
    coordinate S k (g*h) = coordinate S k g + coordinate S k h := by
  by_cases hk : k < m
  · have hd : X^k ∣ param (S.R h)-X := by
      apply X_pow_dvd_iff.mpr
      intro i hi
      simpa only [coordinate, if_pos (lt_trans hi hk)] using hh i hi
    have e := X_pow_dvd_iff.mp (S.law g h) k hk
    rw [coeff_sub, sub_eq_zero] at e
    have a := firstFixed _ (S.R g) k hd
    rw [sub_comp, X_comp, coeff_sub, coeff_sub] at a
    simp only [coordinate, if_pos hk, coeff_sub, e]
    rw [← a]
    ring
  · simp [coordinate,hk]

def filtration : Step6.Filter G where
  c := coordinate S
  one k := by
    unfold coordinate
    split
    next hk => exact X_pow_dvd_iff.mp S.unit k hk
    · rfl
  add k g h _ hh := leadingAdd S k g h hh

theorem corrected [Fintype G] {n : ℕ} (card : Fintype.card G = 3^n)
    (D : Fin n → ℕ) (g : Fin n → G) (hd : StrictMono D)
    (hg : ∀ i, Lead (filtration S) (D i) (g i))
    (v : Jet m) (k : Fin m) (hs : Stays (action S) k v)
    (p : Fin n) (hp : (displacement (action S) k v hs).δ (g p) ≠ 0)
    (last : ∀ i, p < i → (displacement (action S) k v hs).δ (g i) = 0)
    (w : Jet m) (hw : Agrees k w v) (x : G) :
    (∀ i ≤ k, (action S).act x w i = w i) ↔
      ∃! a : Fin n → K, a p = 0 ∧
        ordered (correct (displacement (action S) k v hs) g p) a = x := by
  rw [extension (action S) k v hs w hw]
  exact kernel _ card D g hd hg p hp last x

theorem cubeColumn (r : P) (i j : ℕ) (hi : 3 ∣ i) (hj : ¬3 ∣ j) :
    ((param r)^i).coeff j = 0 := by
  obtain ⟨u,rfl⟩ := hi
  rw [Nat.mul_comm, pow_mul, ← expandCube, coeff_expand (by decide : 0 < 3), if_neg hj]

theorem projected (g : G) (v : Jet m) (k : Fin m) (hk : ¬3 ∣ k.val) :
    (action S).act g v k =
      ∑ i : Fin m, if 3 ∣ i.val then 0 else ((param (S.R g))^i.val).coeff k.val * v i := by
  rw [concrete S g v k hk, coeffAction]
  apply Finset.sum_congr rfl
  intro i _
  split
  next hi => rw [cubeColumn _ _ _ hi hk, zero_mul]
  · rfl

end Matrix7

#print axioms Matrix7.description
#print axioms Matrix7.descend
#print axioms Matrix7.compose
#print axioms Matrix7.triangle
#print axioms Matrix7.diagonal
#print axioms Matrix7.matrixEq
#print axioms Matrix7.action
#print axioms Matrix7.concrete
#print axioms Matrix7.retained
#print axioms Matrix7.firstFixed
#print axioms Matrix7.filtration
#print axioms Matrix7.corrected
#print axioms Matrix7.projected
