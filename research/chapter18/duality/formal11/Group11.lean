import Matrix7
import Stabilizer10
import Mathlib.Algebra.Group.MinimalAxioms
import Mathlib.Data.Finset.Sort

noncomputable section
namespace Group11
open Polynomial Stabilizer10 Matrix7
open scoped Classical
local notation "K" => ZMod 3
local notation "P" => Polynomial (ZMod 3)
variable {I e n m : ℕ} {p q : P}

def f (x : Stab I e n) := X * unit x.val

def body (a b : Stab I e n) := unit a.val * (unit b.val).comp (f a)
def trim (n : ℕ) (p : P) : Stabilizer10.Jet n := fun i => p.coeff (i.val+1)

theorem trunc (a b : Stab I e n) : X^(n+1) ∣ unit (trim n (body a b)) - body a b := by
  apply X_pow_dvd_iff.mpr
  intro j hj
  rw [coeff_sub,sub_eq_zero]
  cases j with
  | zero =>
    rw [constant, body]
    change 1 = constantCoeff (unit a.val * (unit b.val).comp (f a))
    rw [map_mul, show constantCoeff (unit a.val) = 1 from constant _, one_mul]
    have h := Matrix7.firstFixed (unit b.val) (poly a.val) 0 (by simp)
    exact ((h.trans (constant _))).symm
  | succ j => exact entry _ ⟨j,by omega⟩

theorem bodyEq (a b : Stab I e n) : X * body a b = (f b).comp (f a) := by
  unfold body f
  rw [mul_comp, X_comp, mul_assoc]

theorem closed (he : e ≤ n+1) (a b : Stab I e n) :
    Fix I e (trim n (body a b)) := by
  have hb : Match (I+e) ((f b)^I) (X^I) := b.property
  have ht := descend hb (poly a.val)
  change Match (I+e) (((f b)^I).comp (f a)) ((X^I).comp (f a)) at ht
  rw [pow_comp, X_pow_comp, ← bodyEq] at ht
  obtain ⟨r,hr,_⟩ := Normal9.powers I (unit (trim n (body a b))) (body a b)
  have hd : X^(I+e) ∣ (X*unit (trim n (body a b)))^I-(X*body a b)^I := by
    rw [mul_pow, mul_pow, ← mul_sub, hr, pow_add]
    exact mul_dvd_mul (dvd_refl _) (dvd_mul_of_dvd_left
      (dvd_trans (pow_dvd_pow _ he) (trunc a b)) _)
  intro j hj h3
  have eq := X_pow_dvd_iff.mp hd j hj
  rw [coeff_sub, sub_eq_zero] at eq
  exact eq.trans ((ht j hj h3).trans (a.property j hj h3))

variable [he : Fact (e ≤ n+1)]
local instance : Mul (Stab I e n) := ⟨fun a b => ⟨_,closed he.out a b⟩⟩
local instance : One (Stab I e n) := ⟨⟨fun _ => 0, by
  intro i _ _
  simp [Stabilizer10.unit]⟩⟩

omit he in
theorem fOne : f (1 : Stab I e n) = X := by
  change X * unit (n:=n) (fun _ => 0) = X
  simp [Stabilizer10.unit]

theorem law (a b : Stab I e n) : X^(n+2) ∣ f (a*b) - (f b).comp (f a) := by
  rw [← bodyEq]
  change X^(n+2) ∣ X * unit (trim n (body a b)) - X * body a b
  rw [← mul_sub, pow_succ']
  exact mul_dvd_mul (dvd_refl _) (trunc a b)

omit he in
theorem extJet {x y : Stab I e n} (h : X^(n+2) ∣ f x - f y) : x = y := by
  apply Subtype.ext
  funext i
  have a := X_pow_dvd_iff.mp h (i.val+1+1) (by omega)
  rwa [f,f,coeff_sub,coeff_X_mul,coeff_X_mul,entry,entry,sub_eq_zero] at a

omit he in
theorem push (a : Stab I e n) (h : X^m ∣ p-q) :
    X^m ∣ p.comp (f a) - q.comp (f a) := by
  obtain ⟨r,hr⟩ := h
  rw [← sub_comp,hr,mul_comp,X_pow_comp,f,mul_pow]
  exact dvd_mul_of_dvd_left (dvd_mul_right _ _) _

theorem chain {r : P} (h : X^m ∣ p-q) (k : X^m ∣ q-r) : X^m ∣ p-r := by
  simpa only [sub_add_sub_cancel] using dvd_add h k

theorem assoc (a b c : Stab I e n) : (a*b)*c = a*(b*c) := by
  apply extJet
  apply chain (law _ _)
  apply chain (congruence (law a b) (f c))
  rw [← comp_assoc]
  apply dvd_sub_comm.mpr
  exact chain (law _ _) (push a (law b c))

theorem cancel (a : Stab I e n) : Function.Injective (fun b => a*b) := by
  intro b c h
  change a*b = a*c at h
  have hd := law a b
  rw [h] at hd
  have z := chain (dvd_sub_comm.mp hd) (law a c)
  rw [← sub_comp] at z
  apply extJet
  suffices ∀ k ≤ n+2, X^k ∣ f b - f c from this _ le_rfl
  intro k hk
  induction k with
  | zero => simp
  | succ k ih =>
    have t := ih (by omega)
    apply Normal9.nextCut t
    rw [← firstFixed _ (poly a.val) _ t]
    exact X_pow_dvd_iff.mp z k hk

theorem inverse (a : Stab I e n) : ∃ b, a*b = 1 :=
  ((Fintype.bijective_iff_injective_and_card _).mpr ⟨cancel a,rfl⟩).2 1

local instance : Inv (Stab I e n) := ⟨fun a => Classical.choose (inverse a)⟩

scoped instance group : Group (Stab I e n) :=
  Group.ofRightAxioms assoc (fun a => by
    apply extJet
    have h := law a 1
    rwa [fOne,X_comp] at h)
    (fun a => Classical.choose_spec (inverse a))

def parameters (I e n : ℕ) [Fact (e ≤ n+1)] : Parameters (Stab I e n) (n+2) where
  R a := poly a.val
  unit := by change X^(n+2) ∣ f (1 : Stab I e n) - X; rw [fOne, sub_self]; simp
  law := law

theorem lead (hi : (I : K) ≠ 0) (d : Slots I e n) :
    Step6.Lead (filtration (parameters I e n)) (d.val.val+2)
      (generator hi he.out d) := by
  obtain ⟨h,hc⟩ := firstChange hi he.out d
  let a := generator hi he.out d
  have eq : f a - X = X * (unit a.val-1) := by rw [f,mul_sub,mul_one]
  constructor
  · intro i hi'
    change coordinate (parameters I e n) i a = 0
    rw [coordinate, if_pos (by omega)]
    change (f a-X).coeff i = 0
    rw [eq]
    apply X_pow_dvd_iff.mp _ i hi'
    rw [pow_succ']
    exact mul_dvd_mul (dvd_refl _) h
  · change coordinate (parameters I e n) (d.val.val+2) a ≠ 0
    rw [coordinate, if_pos (by omega)]
    change (f a-X).coeff (d.val.val+1+1) ≠ 0
    rw [eq, coeff_X_mul, coeff_sub, coeff_one, if_neg (Nat.succ_ne_zero _),sub_zero]
    intro hz
    rw [hz, zero_mul] at hc
    exact zero_ne_one hc

def slots (I e n : ℕ) :=
  Fintype.orderIsoFinOfCardEq (Slots I e n) rfl

theorem normal (hi : (I : K) ≠ 0) :
    Function.Bijective (Step6.ordered (fun i => generator hi he.out (slots I e n i))) := by
  apply Step6.normal (count hi he.out) (fun i => (slots I e n i).val.val + 2)
  · intro i j h
    exact Nat.add_lt_add_right (show (slots I e n i).val.val < (slots I e n j).val.val
      from (slots I e n).strictMono h) _
  · intro i
    exact lead hi _

end Group11

#print axioms Group11.trunc
#print axioms Group11.closed
#print axioms Group11.law
#print axioms Group11.assoc
#print axioms Group11.cancel
#print axioms Group11.inverse
#print axioms Group11.group
#print axioms Group11.parameters
#print axioms Group11.lead
#print axioms Group11.normal
