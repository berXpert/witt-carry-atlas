import Normal9
import Mathlib.Data.Fintype.Pi

noncomputable section
namespace Stabilizer10
open Polynomial Normal9
open scoped Classical
local notation "K" => ZMod 3
local notation "P" => Polynomial (ZMod 3)
variable {I n e : ℕ}

abbrev Jet (n : ℕ) := Fin n → K

def unit (v : Jet n) : P := 1 + X * ∑ i : Fin n, C (v i) * X^i.val
def power (I : ℕ) (v : Jet n) : Jet n := fun i => ((unit v)^I).coeff (i.val+1)

theorem constant (v : Jet n) : (unit v).coeff 0 = 1 := by simp [unit]

theorem entry (v : Jet n) (i : Fin n) : (unit v).coeff (i.val+1) = v i := by
  rw [unit, coeff_add, coeff_one, if_neg (Nat.succ_ne_zero _), zero_add, coeff_X_mul,
      finsetSum_coeff, Finset.sum_eq_single i]
  · simp
  · intro j _ h
    rw [coeff_C_mul_X_pow, if_neg (fun h' => h (Fin.ext h'.symm))]
  · simp

theorem reflect (hi : (I : K) ≠ 0) {W U : P} (hw : W.coeff 0 = 1) (hu : U.coeff 0 = 1)
    (h : X^n ∣ W^I-U^I) : X^n ∣ W-U := by
  apply rigidity (V:=1) (by simp) hi hw hu
  simpa only [err,one_comp,mul_one,sub_sub_sub_cancel_right] using h

theorem bijection (hi : (I : K) ≠ 0) :
    Function.Bijective (power I (n:=n)) := by
  rw [Fintype.bijective_iff_injective_and_card]
  refine ⟨?_,rfl⟩
  intro v w h
  have e : X^(n+1) ∣ (unit v)^I - (unit w)^I := by
    apply X_pow_dvd_iff.mpr
    intro j hj
    rw [coeff_sub, sub_eq_zero]
    cases j with
    | zero => rw [(Shift8.coeffPow (constant v) I).1, (Shift8.coeffPow (constant w) I).1]
    | succ j => exact congrFun h ⟨j,by omega⟩
  have z := reflect hi (constant v) (constant w) e
  funext i
  have a := X_pow_dvd_iff.mp z (i.val+1) (by omega)
  rwa [coeff_sub, entry, entry, sub_eq_zero] at a

def Free (I e : ℕ) (i : Fin n) := e ≤ i.val+1 ∨ 3 ∣ I+(i.val+1)
abbrev Slots (I e n : ℕ) := {i : Fin n // Free I e i}

def Fix (I e : ℕ) (v : Jet n) :=
  ∀ j < I+e, ¬3 ∣ j → ((X * unit v)^I).coeff j = (X^I : P).coeff j

abbrev Stab (I e n : ℕ) := {v : Jet n // Fix I e v}

theorem criterion (he : e ≤ n+1) (v : Jet n) :
    Fix I e v ↔ ∀ i, ¬Free I e i → power I v i = 0 := by
  constructor
  · intro h i hi
    unfold Free at hi
    have a := h (I+(i.val+1)) (by omega) (by omega)
    rw [mul_pow, coeff_X_pow_mul', if_pos (by omega),
      Nat.add_sub_cancel_left, coeff_X_pow, if_neg (by omega)] at a
    exact a
  · intro h j hj hd
    rw [mul_pow, coeff_X_pow_mul', coeff_X_pow]
    rcases lt_trichotomy j I with hlt|rfl|hgt
    · rw [if_neg hlt.not_ge, if_neg hlt.ne]
    · rw [if_pos le_rfl, Nat.sub_self, if_pos rfl, (Shift8.coeffPow (constant v) _).1]
    · rw [if_pos hgt.le, if_neg hgt.ne']
      let i : Fin n := ⟨j-I-1,by omega⟩
      have eq : i.val + 1 = j-I := by unfold i; simp; omega
      rw [← eq]
      exact h i (by unfold Free; omega)

def pad (a : Slots I e n → K) : Jet n :=
  fun i => if hi : Free I e i then a ⟨i,hi⟩ else 0

def root (hi : (I : K) ≠ 0) (a : Slots I e n → K) : Jet n :=
  (Equiv.ofBijective _ (bijection hi)).symm (pad a)

theorem rootPower (hi : (I : K) ≠ 0) (a : Slots I e n → K) :
    power I (root hi a) = pad a :=
  (Equiv.ofBijective _ (bijection hi)).apply_symm_apply _

def coordinates (hi : (I : K) ≠ 0) (he : e ≤ n+1) :
    Stab I e n ≃ (Slots I e n → K) where
  toFun v i := power I v.val i.val
  invFun a := ⟨root hi a, (criterion he _).mpr (by
    intro i h
    rw [rootPower, pad, dif_neg h])⟩
  left_inv v := by
    apply Subtype.ext
    apply (bijection hi).1
    change power I (root hi (fun i : Slots I e n => power I v.val i.val)) = _
    rw [rootPower]
    funext i
    unfold pad
    split
    · rfl
    next h => exact ((criterion he _).mp v.property i h).symm
  right_inv a := by
    funext i
    change power I (root hi a) i.val = a i
    rw [rootPower, pad, dif_pos i.property]

theorem count (hi : (I : K) ≠ 0) (he : e ≤ n+1) :
    Fintype.card (Stab I e n) = 3 ^ Fintype.card (Slots I e n) := by
  rw [Fintype.card_congr (coordinates hi he), Fintype.card_fun, ZMod.card]

def singleton (d : Slots I e n) : Slots I e n → K :=
  fun i => if i = d then 1 else 0

def generator (hi : (I : K) ≠ 0) (he : e ≤ n+1) (d : Slots I e n) : Stab I e n :=
  (coordinates hi he).symm (singleton d)

theorem generatorPower (hi : (I : K) ≠ 0) (he : e ≤ n+1) (d : Slots I e n) (i : Fin n) :
    power I (generator hi he d).val i = if i = d.val then 1 else 0 := by
  change power I (root hi (singleton d)) i = _
  rw [rootPower,pad]
  split
  next h => simp [singleton,Subtype.ext_iff]
  next h =>
    rw [if_neg (show i ≠ d.val from fun heq => h (heq.symm ▸ d.property))]

theorem firstChange (hi : (I : K) ≠ 0) (he : e ≤ n+1) (d : Slots I e n) :
    let u := unit (generator hi he d).val
    X^(d.val.val+1) ∣ u-1 ∧ u.coeff (d.val.val+1) * I = 1 := by
  let u := unit (generator hi he d).val
  have h0 : u.coeff 0 = 1 := constant _
  have h1 : (1:P).coeff 0 = 1 := by simp
  have h : X^(d.val.val+1) ∣ u-1 := by
    apply reflect hi h0 h1
    rw [one_pow]
    apply X_pow_dvd_iff.mpr
    intro j hj
    rw [coeff_sub,sub_eq_zero]
    cases j with
    | zero => rw [(Shift8.coeffPow h0 I).1, h1]
    | succ j =>
      let i : Fin n := ⟨j,by omega⟩
      have hn : i ≠ d.val := by intro eq; have := congrArg Fin.val eq; unfold i at this; simp at this; omega
      change power I (generator hi he d).val i = _
      rw [generatorPower,if_neg hn,coeff_one,if_neg (Nat.succ_ne_zero _)]
  refine ⟨h,?_⟩
  have hz := (changeAt I h1 h0 h1 h).2
  simp only [err, one_comp,mul_one,one_pow,sub_self,coeff_zero,sub_zero,coeff_sub,
    coeff_one, if_neg (Nat.succ_ne_zero d.val.val)] at hz
  exact hz.symm.trans ((generatorPower hi he d d.val).trans (if_pos rfl))

end Stabilizer10

#print axioms Stabilizer10.entry
#print axioms Stabilizer10.reflect
#print axioms Stabilizer10.bijection
#print axioms Stabilizer10.criterion
#print axioms Stabilizer10.rootPower
#print axioms Stabilizer10.coordinates
#print axioms Stabilizer10.count
#print axioms Stabilizer10.generatorPower
#print axioms Stabilizer10.firstChange
